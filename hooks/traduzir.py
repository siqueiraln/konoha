"""Tradução para o dono e os furos que a trava não enxergava.

Usado por proteger-banco.py. Três partes:
- resumo_migration / resumo_funcao: dizem em português o que uma mudança em
  produção faz, com ⚠️ no que apaga dados ou abre acesso. É o que o dono lê
  na pergunta de autorização; ele não lê SQL.
- funcoes_que_gravam: acha, nas migrations do projeto, as funções do banco que
  gravam algo. Um "select funcao()" parece leitura, mas altera produção.
- http_supabase_grava / script_grava_supabase: gravação pela API do Supabase e
  scripts (Python, Node...) que gravam no Supabase.
"""

import glob
import json
import os
import re

# ---------------------------------------------------------------- limpeza


def _limpar(sql: str) -> str:
    """Tira comentários, corpos entre $$ e textos entre aspas simples; tira aspas de nomes."""
    sql = re.sub(r"--[^\n]*", " ", sql or "")
    sql = re.sub(r"/\*.*?\*/", " ", sql, flags=re.S)
    sql = re.sub(r"\$(\w*)\$.*?\$\1\$", " $corpo$ ", sql, flags=re.S)
    sql = re.sub(r"'(?:[^']|'')*'", " '' ", sql)
    sql = sql.replace('"', "")
    return re.sub(r"\s+", " ", sql).strip().lower()


def _nome(n: str) -> str:
    n = n.strip().rstrip(",;(")
    return n[7:] if n.startswith("public.") else n


def _partes(texto: str):
    """Quebra por vírgula fora de parênteses (ações de um ALTER TABLE)."""
    partes, nivel, atual = [], 0, ""
    for ch in texto:
        nivel += ch == "("
        nivel -= ch == ")"
        if ch == "," and nivel == 0:
            partes.append(atual.strip())
            atual = ""
        else:
            atual += ch
    if atual.strip():
        partes.append(atual.strip())
    return partes


PAPEIS = {
    "anon": "quem não está logado",
    "public": "todo mundo",
    "authenticated": "usuários logados",
    "service_role": "o próprio sistema",
    "postgres": "o administrador",
}


def _papeis(texto: str) -> str:
    nomes = [p.strip() for p in texto.split(",") if p.strip()]
    return ", ".join(PAPEIS.get(n, n) for n in nomes)


def _objeto(texto: str) -> str:
    """'function public.f(uuid, text)' -> 'a função f'; 'table public.x' -> 'a tabela x'."""
    texto = re.sub(r"\(.*?\)", "", texto).strip()
    if m := re.match(r"(?:all )?(function|functions|table|tables|sequence|sequences|schema) (?:in schema )?(.+)", texto):
        tipo = {"function": "a função", "functions": "as funções", "table": "a tabela", "tables": "as tabelas",
                "sequence": "a sequência", "sequences": "as sequências", "schema": "o esquema"}[m.group(1)]
        return f"{tipo} {', '.join(_nome(n) for n in m.group(2).split(','))}"
    return f"a tabela {', '.join(_nome(n) for n in texto.split(','))}"


def _com_a(objeto: str) -> str:
    """'a função f' -> 'à função f'; 'o esquema x' -> 'ao esquema x'."""
    artigo, resto = objeto.split(" ", 1)
    return {"a": "à", "as": "às", "o": "ao", "os": "aos"}.get(artigo, artigo) + " " + resto


IE = r"(?:if (?:not )?exists )?"
N = r"([\w.]+)"
PAPEIS_ABERTOS = ("anon", "public")

# ---------------------------------------------------------------- migration


def _alter_table(t: str, acoes: str):
    linhas = []
    for a in _partes(acoes):
        if m := re.match(r"drop (?:column )?" + IE + N, a):
            if not a.startswith("drop constraint"):
                linhas.append(f"⚠️ APAGA a coluna {m.group(1)} da tabela {t} (os dados dela somem)")
                continue
        if a.startswith("drop constraint"):
            linhas.append(f"tira uma regra de validação da tabela {t}")
        elif a.startswith("add constraint") or re.match(r"add (primary key|unique|foreign key|check)", a):
            linhas.append(f"acrescenta uma regra de validação na tabela {t}")
        elif m := re.match(r"add (?:column )?" + IE + N, a):
            linhas.append(f"acrescenta a coluna {m.group(1)} na tabela {t}")
        elif m := re.match(r"alter (?:column )?" + N + r" (?:set data )?type", a):
            linhas.append(f"⚠️ muda o tipo da coluna {m.group(1)} na tabela {t} (pode perder ou converter dados)")
        elif m := re.match(r"alter (?:column )?" + N, a):
            linhas.append(f"ajusta a coluna {m.group(1)} na tabela {t}")
        elif m := re.match(r"rename (?:column )?" + N + r" to " + N, a):
            if m.group(1) == "to":
                continue
            linhas.append(f"⚠️ renomeia a coluna {m.group(1)} para {m.group(2)} na tabela {t} (o que usa o nome velho quebra)")
        elif m := re.match(r"rename to " + N, a):
            linhas.append(f"⚠️ renomeia a tabela {t} para {_nome(m.group(1))} (o que usa o nome velho quebra)")
        elif "disable row level security" in a:
            linhas.append(f"⚠️ DESLIGA a proteção por empresa da tabela {t} (qualquer usuário logado passa a ver tudo)")
        elif "enable row level security" in a or "force row level security" in a:
            linhas.append(f"liga a proteção por empresa na tabela {t}")
        else:
            linhas.append(f"muda a tabela {t}")
    return linhas


def _comando(s: str):
    """Uma linha em português para um comando SQL, ou None para ignorar."""
    if re.match(r"(begin|commit|rollback|set |reset |comment on|notify pgrst|select pg_notify)", s) or s in ("", "end"):
        return None
    if "cron.unschedule" in s:
        return "tira uma tarefa automática agendada"
    if "cron.schedule" in s:
        return "agenda uma tarefa automática no banco"
    if m := re.match(r"drop table " + IE + r"(.+?)(?: cascade| restrict)?$", s):
        nomes = ", ".join(_nome(n) for n in m.group(1).split(","))
        return f"⚠️ APAGA a tabela {nomes} inteira, com todos os dados"
    if m := re.match(r"truncate (?:table )?(?:only )?" + N, s):
        return f"⚠️ APAGA todos os dados da tabela {_nome(m.group(1))}"
    if m := re.match(r"delete from (?:only )?" + N + r"(.*)", s):
        t = _nome(m.group(1))
        return f"⚠️ apaga linhas da tabela {t} (com filtro)" if " where " in m.group(2) + " " else f"⚠️ APAGA TODAS as linhas da tabela {t}"
    if m := re.match(r"update (?:only )?" + N + r" (?:as \w+ )?set (.*)", s):
        t = _nome(m.group(1))
        return f"muda dados de algumas linhas da tabela {t} (com filtro)" if " where " in m.group(2) else f"⚠️ MUDA TODAS as linhas da tabela {t}"
    if m := re.match(r"insert into " + N, s):
        return f"acrescenta linhas na tabela {_nome(m.group(1))}"
    if m := re.match(r"alter table " + IE + r"(?:only )?" + N + r" (.*)", s):
        return _alter_table(_nome(m.group(1)), m.group(2))
    if m := re.match(r"create (?:unlogged )?table " + IE + N, s):
        return f"cria a tabela {_nome(m.group(1))}"
    if m := re.match(r"create (?:unique )?index (?:concurrently )?" + IE + r"(?:[\w.]+ )?on (?:only )?" + N, s):
        return f"cria um índice na tabela {_nome(m.group(1))} (deixa as buscas mais rápidas)"
    if s.startswith("drop index"):
        return "apaga um índice (as buscas podem ficar mais lentas)"
    if m := re.match(r"create (?:or replace )?function " + N, s):
        return f"cria ou troca a função {_nome(m.group(1))} do banco"
    if m := re.match(r"drop function " + IE + N, s):
        return f"⚠️ apaga a função {_nome(m.group(1))} do banco (o que chama ela quebra)"
    if m := re.match(r"create (?:or replace )?(?:materialized )?view " + IE + N, s):
        return f"cria ou troca a visão {_nome(m.group(1))}"
    if m := re.match(r"drop (?:materialized )?view " + IE + N, s):
        return f"⚠️ apaga a visão {_nome(m.group(1))}"
    if m := re.match(r"create policy " + N + r" on " + N + r"(.*)", s):
        resto = m.group(3)
        # Restritiva só fecha acesso. Permissiva abre para todos com "true" ou, para papel aberto, sem filtro.
        aberta = not re.search(r"\bas restrictive\b", resto) and (
            re.search(r"(using|with check) \(\s*true\s*\)", resto)
            or (
                any(re.search(rf"\bto [^;]*\b{p}\b", resto) for p in PAPEIS_ABERTOS)
                and not re.search(r"\b(using|with check) \(", resto)
            )
        )
        texto = f"cria uma regra de acesso na tabela {_nome(m.group(2))}"
        return ("⚠️ " + texto + " que vale para qualquer um") if aberta else ("🔐 " + texto)
    if m := re.match(r"drop policy " + IE + N + r" on " + N, s):
        return f"⚠️ apaga uma regra de acesso da tabela {_nome(m.group(2))} (pode abrir ou fechar o acesso)"
    if m := re.match(r"alter policy " + N + r" on " + N, s):
        return f"🔐 muda uma regra de acesso da tabela {_nome(m.group(2))}"
    if m := re.match(r"grant (.+?) on (.+?) to (.+)", s):
        quem = m.group(3)
        texto = f"deixa {_papeis(quem)} usar {_objeto(m.group(2))}"
        aberto = any(re.search(rf"\b{p}\b", quem) for p in PAPEIS_ABERTOS)
        return ("⚠️ " + texto) if aberto else ("🔐 " + texto)
    if m := re.match(r"revoke (.+?) on (.+?) from (.+)", s):
        return f"🔐 tira de {_papeis(m.group(3))} o acesso {_com_a(_objeto(m.group(2)))}"
    if m := re.match(r"create (?:or replace )?(?:constraint )?trigger " + N + r" .*? on " + N, s):
        return f"cria um gatilho automático na tabela {_nome(m.group(2))}"
    if m := re.match(r"drop trigger " + IE + N + r" on " + N, s):
        return f"apaga um gatilho automático da tabela {_nome(m.group(2))}"
    if m := re.match(r"create (type|schema|extension|sequence) " + IE + N, s):
        tipos = {"type": "o tipo", "schema": "o esquema", "extension": "a extensão", "sequence": "a sequência"}
        return f"cria {tipos[m.group(1)]} {_nome(m.group(2))}"
    if m := re.match(r"drop (type|schema|extension|sequence) " + IE + N, s):
        return f"⚠️ apaga {m.group(1)} {_nome(m.group(2))}"
    if m := re.match(r"alter (function|type|view|sequence) " + N, s):
        return f"ajusta {m.group(1)} {_nome(m.group(2))}"
    if s.startswith("select") and (nomes := re.findall(r"\bpublic\.(\w+)\s*\(", s)):
        return "roda a função " + ", ".join(dict.fromkeys(nomes)) + " do banco, que pode gravar dados (a trava não vê o que ela faz por dentro)"
    if s.startswith("with") and (dentro := _gravacoes_no_with(s)):
        return dentro
    if s.startswith("select") or s.startswith("do "):
        return "roda um comando do banco (a trava não traduz o que ele faz)"
    return f"outro comando que a trava não traduz: {' '.join(s.split()[:3])}"


def linhas_migration(sql: str):
    """Uma linha em português por comando, sem repetir, o grave primeiro."""
    linhas = []
    for s in _limpar(sql).split(";"):
        r = _comando(s.strip())
        if r:
            linhas.extend(r if isinstance(r, list) else [r])
    unicas = list(dict.fromkeys(linhas))
    # Apagar e criar de novo no mesmo SQL é trocar, não apagar (04/12/2026: o ⚠️ assustava à toa).
    recriadas = {m.group(1) for l in unicas if (m := re.match(r"cria ou troca a (?:função|visão) ([\w.]+)", l))}
    unicas = [
        f"troca a função {m.group(1)} (apaga e cria de novo no mesmo passo)"
        if (m := re.match(r"⚠️ apaga a (?:função|visão) ([\w.]+)", l)) and m.group(1) in recriadas else l
        for l in unicas
    ]
    # O registro de qual migration já rodou não é dado de ninguém.
    unicas = [l for l in unicas if "schema_migrations" not in l] or unicas
    # o grave primeiro, para não se perder no meio
    return [l for l in unicas if l.startswith("⚠️")] + [l for l in unicas if not l.startswith("⚠️")]


def _gravacoes_no_with(s: str):
    """Traduz cada insert/update/delete de um "with ... as (...)", cortado no fim do próprio parêntese."""
    linhas = []
    for m in re.finditer(r"\b(insert into|update (?:only )?[\w.]+ (?:as \w+ )?set|delete from)\b", s):
        nivel, fim = 0, len(s)
        for i in range(m.start(), len(s)):
            nivel += s[i] == "("
            nivel -= s[i] == ")"
            if nivel < 0:
                fim = i
                break
        r = _comando(s[m.start():fim].strip())
        if r and "não traduz" not in str(r):
            linhas.extend(r if isinstance(r, list) else [r])
    return linhas


VOLTA_BACKUP = (
    "só restaurando um backup do banco inteiro, se o plano tiver: o sistema para enquanto volta "
    "e perde o que foi gravado depois"
)


def copia_antes(sql: str):
    """Tabelas cujas linhas o próprio SQL copia antes de apagar ou mudar (create table .. as select / insert into .. select)."""
    limpo = _limpar(sql)
    copiadas = {}
    for m in re.finditer(r"(?:create (?:unlogged )?table " + IE + r"([\w.]+) as select .*? from (?:only )?([\w.]+)"
                         r"|insert into ([\w.]+) select .*? from (?:only )?([\w.]+))", limpo):
        destino, origem = (m.group(1), m.group(2)) if m.group(1) else (m.group(3), m.group(4))
        if re.search(r"\b(delete from|update) (?:only )?" + re.escape(origem) + r"\b", limpo[m.end():]):
            copiadas[_nome(origem)] = _nome(destino)
    return copiadas


def _nao_traduz(linha: str) -> bool:
    return any(t in linha for t in ("não traduz", "não vê", "pode gravar dados"))


def sabido_sql(sql: str, linhas):
    """O que a trava sabe sozinha: se volta atrás e, quando não mexe em linha, registros e dados."""
    if not linhas or any(_nao_traduz(l) for l in linhas):
        return {}
    copias = copia_antes(sql)
    voltas, mexe_em_linha = [], False
    for l in linhas:
        tabela = re.search(r"tabela ([\w.]+)", l)
        tabela = tabela.group(1) if tabela else ""
        if re.search(r"apaga linhas|APAGA TODAS|APAGA todos os dados|MUDA TODAS|muda dados", l):
            mexe_em_linha = True
            if tabela in copias:
                voltas.append(f"sim: as linhas ficam copiadas antes em {copias[tabela]}; dá para devolver "
                              "(o que já saiu do banco, como mensagem enviada, não volta)")
            elif "muda dados" in l or "MUDA TODAS" in l:
                voltas.append("não sozinho: os valores antigos se perdem; " + VOLTA_BACKUP)
            else:
                voltas.append("não: " + VOLTA_BACKUP)
        elif re.search(r"APAGA a tabela|APAGA a coluna|muda o tipo da coluna", l):
            mexe_em_linha = True
            voltas.append("não: " + VOLTA_BACKUP)
        elif "acrescenta linhas" in l:
            mexe_em_linha = True
            voltas.append("sim: apagando as linhas acrescentadas")
        elif re.search(r"regra de acesso|usar |o acesso|proteção por empresa", l):
            voltas.append("sim: desfazendo a permissão, em minutos (o que alguém viu enquanto estava aberto não volta)")
        elif re.search(r"apaga (a função|a visão|um índice|um gatilho|type|schema|extension|sequence)|renomeia", l):
            voltas.append("sim: recriando a partir das migrations do projeto, em minutos (o que quebrar até lá fica quebrado)")
        elif "tarefa automática" in l:
            voltas.append("sim: tirando ou recolocando a tarefa (o que ela já fez não volta)")
        else:
            voltas.append("sim: desfazendo a mudança de estrutura")
    nao = [v for v in voltas if v.startswith("não")]
    sabido = {"volta": nao[0] if nao else voltas[0]}
    if not mexe_em_linha:
        acesso = [re.search(r"(?:tabela|função|funções|tabelas) ([\w.]+)", l) for l in linhas
                  if re.search(r"regra de acesso|usar |o acesso|proteção por empresa", l)]
        so_acesso = len(acesso) == len(linhas)
        if acesso:
            nomes = ", ".join(dict.fromkeys(m.group(1) for m in acesso if m))
            sabido["registros"] = "nenhuma linha de dado muda; o acesso novo vale para todas as linhas de " + (nomes or "cada tabela citada")
            sabido["dados"] = ("" if so_acesso else "a estrutura do sistema, a mesma para todas as empresas, e ") +                 f"quem pode ver ou mexer em {nomes or 'as tabelas citadas'}"
        else:
            sabido["registros"] = "nenhuma linha de dado muda (só a estrutura)"
            sabido["dados"] = "a estrutura do sistema, a mesma para todas as empresas"
    return sabido


def resumo_migration(sql: str, nome: str = ""):
    """Devolve (texto para o dono, grave)."""
    unicas = linhas_migration(sql)
    grave = any(l.startswith("⚠️") for l in unicas)
    mostrar = unicas if len(unicas) <= 14 else unicas[:13] + [f"... e mais {len(unicas) - 13} itens"]
    corpo = "\n".join("• " + l for l in mostrar) or "• (nenhum comando reconhecido)"
    titulo = f"Mudança no banco de PRODUÇÃO{f' ({nome})' if nome else ''}:"
    fecho = (
        "⚠️ TEM ITEM GRAVE (apaga dados, apaga coisa usada ou abre acesso). Só aprove se o Tech Lead "
        "explicou, logo acima, em português, por que precisa e como volta atrás."
        if grave
        else "Roda uma função do banco que pode gravar dados. Aprove se bate com o que o Tech Lead disse que ia fazer."
        if any("pode gravar dados" in l for l in unicas)
        else "Nada aqui apaga dados. Aprove se bate com o que o Tech Lead disse que ia fazer."
    )
    return f"🔒 {titulo}\n{corpo}\n\n{fecho}", grave


def resumo_funcao(entrada: dict):
    nome = entrada.get("name") or "(sem nome)"
    linhas = [f"• publica uma versão nova da função {nome} no ar; a anterior para de rodar na hora"]
    grave = entrada.get("verify_jwt") is False
    if grave:
        linhas.insert(0, "• ⚠️ a função fica ABERTA, sem exigir login (só pode se ela confere quem chama de outro jeito)")
    fecho = (
        "⚠️ TEM ITEM GRAVE. Só aprove se o Tech Lead explicou, logo acima, por que a função fica aberta."
        if grave
        else "Aprove se bate com o que o Tech Lead disse que ia publicar."
    )
    return "🔒 Publicação no ar (função do Supabase):\n" + "\n".join(linhas) + "\n\n" + fecho, grave


# ---------------------------------------------------------------- funções do banco que gravam

GRAVA_NO_CORPO = re.compile(
    r"\b(insert\s+into|update\s+[\w.\"]+\s+set|delete\s+from|truncate|merge\s+into|net\.http_\w+|"
    r"cron\.(schedule|unschedule)|pg_notify|nextval|setval|set_config)\b",
    re.I,
)
DEF_FUNCAO = re.compile(
    r"create\s+(?:or\s+replace\s+)?function\s+([\w.\"]+)\s*\((.*?)\bas\s+(\$\w*\$)(.*?)\3",
    re.I | re.S,
)
_cache = {}


def _pasta_migrations(cwd: str):
    atual = os.path.abspath(cwd or ".")
    for _ in range(8):
        candidata = os.path.join(atual, "supabase", "migrations")
        if os.path.isdir(candidata):
            return candidata
        pai = os.path.dirname(atual)
        if pai == atual:
            break
        atual = pai
    return None


def funcoes_que_gravam(cwd: str) -> set:
    pasta = _pasta_migrations(cwd)
    if not pasta:
        return set()
    arquivos = sorted(glob.glob(os.path.join(pasta, "*.sql")))
    chave = (pasta, len(arquivos), max((os.path.getmtime(a) for a in arquivos), default=0))
    if chave in _cache:
        return _cache[chave]
    corpos = {}
    for arquivo in arquivos:  # a definição mais nova vence
        try:
            texto = open(arquivo, encoding="utf-8", errors="ignore").read()
        except OSError:
            continue
        for m in DEF_FUNCAO.finditer(texto):
            corpos[_nome(m.group(1).replace('"', "").lower())] = m.group(4)
    grava = {n for n, c in corpos.items() if GRAVA_NO_CORPO.search(c)}
    # Quem chama uma função que grava, também grava. Os nomes chamados saem de cada corpo uma vez
    # só: o jeito antigo (uma busca por par de funções) levava 91 s num projeto com 1.102
    # migrations, e o gancho tem 10 s; estourava e deixava passar sem conferir (04/12/2026).
    chama = {n: {_nome(x.lower()) for x in re.findall(r"\b([\w.]+)\s*\(", c)} for n, c in corpos.items()}
    for _ in range(3):
        novas = {n for n, chamadas in chama.items() if n not in grava and chamadas & grava}
        if not novas:
            break
        grava |= novas
    _cache[chave] = grava
    return grava


def funcoes_chamadas_que_gravam(sql: str, cwd: str):
    limpo = _limpar(sql)
    chamadas = {_nome(n) for n in re.findall(r"\b([\w.]+)\s*\(", limpo)}
    if not chamadas:
        return []
    return sorted(chamadas & funcoes_que_gravam(cwd))


# ---------------------------------------------------------------- HTTP e scripts

ENDERECO_SUPABASE = re.compile(
    r"https?://[\w-]+\.supabase\.co\b|api\.supabase\.com|\$\{?(?:VITE_|NEXT_PUBLIC_)?SUPABASE_URL",
    re.I,
)
LOCAL = re.compile(r"localhost|127\.0\.0\.1|:5432[1-4]\b", re.I)
RODA_SCRIPT = re.compile(
    r"^\s*(?:\w+=\S*\s+)*(?:npx\s+(?:-y\s+)?)?"
    r"(?:node|python3?|py|tsx|ts-node|bun(?:\s+run)?|deno\s+run(?:\s+-\S+)*)\s+(?:-\S+\s+)*"
    r"([^\s-][^\s]*\.(?:js|mjs|cjs|ts|mts|py))\b",
    re.I,
)
CODIGO_INLINE = re.compile(r"\b(?:python3?|py|node)\s+(?:-c|-e)\s+(\"(?:[^\"\\]|\\.)*\"|'[^']*')", re.I)
SUPABASE_NO_CODIGO = re.compile(r"supabase\.co|service_role|SERVICE_ROLE|SUPABASE_URL|createClient|create_client", re.I)
GRAVA_NO_CODIGO = re.compile(
    r"\.(insert|update|upsert|delete|rpc)\s*\(|requests\.(post|put|patch|delete)\s*\(|"
    r"method\s*[:=]\s*['\"](POST|PUT|PATCH|DELETE)|\b(insert\s+into|delete\s+from|truncate)\b|\bupdate\s+\w+\s+set\b",
    re.I,
)


def http_supabase_grava(trecho: str, cliente_http, escrita_http) -> bool:
    # POST que só lê: consulta graphql sem "mutation" e login de teste
    if "/graphql/v1" in trecho and "mutation" not in trecho.lower():
        return False
    if "/auth/v1/token" in trecho:
        return False
    # -G manda os dados no endereço, como leitura (consulta aos registros de acesso, por exemplo)
    if re.search(r"\s(-G|--get)\b", trecho) and not re.search(r"(-X|--request)\s*['\"]?(POST|PUT|PATCH|DELETE)", trecho, re.I):
        return False
    return bool(
        cliente_http.search(trecho)
        and ENDERECO_SUPABASE.search(trecho)
        and not LOCAL.search(trecho)
        and escrita_http.search(trecho)
    )


def script_grava_supabase(trecho: str, cwd: str):
    """Devolve o nome do script (ou 'código na linha') se ele grava no Supabase; senão None."""
    if LOCAL.search(trecho):
        return None
    codigos = []
    if m := CODIGO_INLINE.search(trecho):
        codigos.append(("código na linha de comando", m.group(1)))
    if m := RODA_SCRIPT.search(trecho):
        caminho = os.path.join(cwd or ".", m.group(1))
        try:
            codigos.append((m.group(1), open(caminho, encoding="utf-8", errors="ignore").read(200_000)))
        except OSError:
            pass
    for nome, codigo in codigos:
        if SUPABASE_NO_CODIGO.search(codigo) and GRAVA_NO_CODIGO.search(codigo) and not re.search(
            r"localhost|127\.0\.0\.1", codigo
        ):
            return nome
    return None


# ---------------------------------------------------------------- publicar função


def _config_toml(cwd: str):
    atual = os.path.abspath(cwd or ".")
    for _ in range(8):
        caminho = os.path.join(atual, "supabase", "config.toml")
        if os.path.isfile(caminho):
            return caminho
        pai = os.path.dirname(atual)
        if pai == atual:
            break
        atual = pai
    return None


def login_declarado(nome: str, cwd: str):
    """True/False conforme o verify_jwt de [functions.<nome>] no config.toml; None se não declarado."""
    caminho = _config_toml(cwd)
    if not caminho:
        return None
    try:
        texto = open(caminho, encoding="utf-8", errors="ignore").read()
    except OSError:
        return None
    bloco = re.search(r"^\[functions\." + re.escape(nome) + r"\]\s*$(.*?)(?=^\[|\Z)", texto, re.M | re.S)
    if not bloco:
        return None
    valor = re.search(r"^\s*verify_jwt\s*=\s*(true|false)", bloco.group(1), re.M)
    return None if not valor else valor.group(1) == "true"


def publicacao_funcao(trecho: str, cwd: str, oficial: str = ""):
    """Se o trecho publica uma função, devolve o texto da pergunta ao dono; senão None."""
    prefixo = oficial.split("{nome}")[0].strip() if oficial else ""
    nome, pelo_oficial, sem_login_na_linha = None, False, False
    if prefixo and prefixo in trecho:
        resto = trecho.split(prefixo, 1)[1].split()
        nome, pelo_oficial = (resto[0] if resto else "(sem nome)"), True
    else:
        # só o comando de verdade, não o texto de um PR ou documento que cita o comando
        m = re.search(
            r"^\s*(?:(?:do|then)\s+)?(?:\w+=\S*\s+)*(?:npx\s+(?:-y\s+)?|\S*/)?supabase(?:\.exe)?\s+functions\s+deploy\s+([\w-]+)(?=\s|$)",
            trecho, re.I,
        )
        if not m:
            return None
        nome = m.group(1)
        sem_login_na_linha = "--no-verify-jwt" in trecho
    declarado = login_declarado(nome, cwd)
    linhas = [f"• publica no ar uma versão nova da função {nome}; a anterior para de rodar na hora"]
    if declarado is None:
        linhas.insert(0, "• ⚠️ o projeto NÃO declara se esta função exige login: se entrar no ar sem exigir, qualquer pessoa na internet consegue chamá-la")
    elif not pelo_oficial and sem_login_na_linha != (not declarado):
        linhas.insert(0, "• ⚠️ o comando publica " + ("SEM" if sem_login_na_linha else "COM") + " exigir login, e o projeto declara o contrário")
    else:
        linhas.append("• exige login: " + ("sim" if declarado else "não") + " (como está declarado no projeto)")
    if prefixo and not pelo_oficial:
        linhas.insert(0, f"• ⚠️ não é o comando oficial do projeto ({prefixo} <nome>): peça ao Tech Lead para usar o oficial")
    grave = any("⚠️" in l for l in linhas)
    fecho = (
        "⚠️ TEM ITEM GRAVE. Na dúvida, diga não e peça ao Tech Lead para refazer pelo comando oficial."
        if grave
        else "Aprove se bate com o que o Tech Lead disse que ia publicar."
    )
    return "🔒 Publicação no ar (função do Supabase):\n" + "\n".join(linhas) + "\n\n" + fecho


# ---------------------------------------------------------------- SQL que vai pelo terminal ou pela API

SQL_INICIO = re.compile(
    r"^\s*(?:--[^\n]*\n\s*)*(begin|select|with|insert|update|delete|create|alter|drop|truncate|grant|revoke|do|"
    r"explain|set|comment|values|table|call|copy|refresh|vacuum|merge|reindex|lock)\b",
    re.I,
)
GRAVA_ESCONDIDO = re.compile(
    r"\b(insert\s+into|update\s+[\w.\"]+\s+set|delete\s+from|truncate\s|drop\s+(table|column|schema|function|policy|view)|"
    r"alter\s+table|grant\s+\w+|revoke\s+\w+|create\s+(table|policy|function|or\s+replace)|do\s+\$)",
    re.I,
)
LE_DE_ARQUIVO = re.compile(r"readFileSync|read_text|\bopen\(|\$\(\s*cat\b|Get-Content|\s-f\s|--file", re.I)
DADOS_DE_ARQUIVO = re.compile(r"(?:-d|--data(?:-binary|-raw)?|-T|--upload-file)\s*['\"]?@['\"]?([^\s'\"]+)", re.I)
ARQUIVO_SQL = re.compile(r"[^\s'\"=<>|;&()]+\.sql\b", re.I)


def _pastas(comando: str, cwd: str):
    pastas = [cwd or "."]
    for m in re.finditer(r"\bcd\s+(?:\"([^\"]+)\"|'([^']+)'|(\S+))", comando):
        p = m.group(1) or m.group(2) or m.group(3)
        if "$" in p:
            continue
        p = re.sub(r"^/([a-z])/", lambda x: x.group(1).upper() + ":/", p)
        pastas.append(p if os.path.isabs(p) else os.path.join(cwd or ".", p))
    return pastas


def sql_no_terminal(comando: str, cwd: str):
    """(SQL achado no comando, completo). Completo só quando todo o SQL está à vista da trava.

    Lê heredocs, textos entre aspas, JSON {"query": ...} e arquivos .sql citados. Arquivo de
    dados (curl -d @x) só vale se o próprio comando o criou (> x). Se o SQL vem de algo que a
    trava não lê (arquivo de antes, script que monta o SQL), ou há texto com cara de gravação
    que não parece SQL, não é completo: a trava não sabe o que roda.
    """
    textos = []
    for m in re.finditer(r"<<-?\s*['\"]?(\w+)['\"]?[^\n]*\n(.*?)\n\s*\1\b", comando, re.S):
        textos.append(m.group(2))
    for m in re.finditer(r"@(['\"])\r?\n(.*?)\r?\n\1@", comando, re.S):
        textos.append(m.group(2))
    for m in re.finditer(r"'([^']*)'|\"((?:[^\"\\]|\\.)*)\"", comando, re.S):
        textos.append(m.group(1) if m.group(1) is not None else (m.group(2) or "").replace('\\"', '"'))
    for m in re.finditer(r"\\?\"query\\?\"\s*:\s*\\?\"(.*?)(?:\\?\"\s*\}|$)", comando, re.S):
        textos.append(m.group(1).replace('\\"', '"'))
    completo = True
    for arquivo in DADOS_DE_ARQUIVO.findall(comando):
        if not re.search(r">\s*['\"]?" + re.escape(arquivo) + r"['\"]?(\s|$|;|&)", comando):
            completo = False  # arquivo de dados que não nasceu neste comando
    lidos = 0
    for nome in ARQUIVO_SQL.findall(comando):
        if "$" in nome or "*" in nome:
            completo = False
            continue
        for pasta in ([""] if os.path.isabs(nome) else _pastas(comando, cwd)):
            try:
                textos.append(open(os.path.join(pasta, nome), encoding="utf-8", errors="ignore").read(500_000))
                lidos += 1
                break
            except OSError:
                pass
        else:
            completo = False
    if LE_DE_ARQUIVO.search(comando) and not lidos:
        completo = False  # lê de algum arquivo, e nenhum .sql citado foi achado
    # Script que chama a API por dentro (heredoc, node -e, python -c): só vale se ele só repassa
    # o arquivo .sql que recebe; se monta o SQL no código, a trava não vê o que roda.
    scripts = [m.group(2) for m in re.finditer(r"<<-?\s*['\"]?(\w+)['\"]?[^\n]*\n(.*?)\n\s*\1\b", comando, re.S)]
    scripts += [m.group(2) for m in re.finditer(r"\b(node|python3?|py)\s+(?:-I\s+)?(?:-X\s+\S+\s+)?(?:-e|-c)\s+('[^']*'|\"(?:[^\"\\]|\\.)*\")", comando)]
    for codigo in scripts:
        if "/database/query" in codigo or "api.supabase.com" in codigo:
            repassa = re.search(r"(readFileSync|open)\(\s*(process\.argv|sys\.argv)\[\d\]", codigo) and lidos
            if not repassa or "`" in codigo:
                completo = False
    sqls = []
    for t in textos:
        t = t.strip()
        if t.startswith("{"):
            try:
                t = str(json.loads(t).get("query") or "")
            except (ValueError, AttributeError):
                pass
        if SQL_INICIO.match(t):
            sqls.append(t)
        elif GRAVA_ESCONDIDO.search(t) and not any(t in s for s in sqls):
            completo = False  # algo grava e não dá para separar o SQL
    return sqls, bool(sqls) and completo


def _metodo(trecho: str) -> str:
    m = re.search(r"(?:-X|--request|-Method|--method)[= ]\s*['\"]?(\w+)", trecho, re.I)
    if m:
        return m.group(1).upper()
    if re.search(r"\s(-d|--data\S*|-F|--form|--json|-Body)\b", trecho):
        return "POST"
    return "GET"


def api_supabase(trecho: str):
    """Gravação pela API do Supabase em português: (linhas, sabido). Sem tradução: ([], {})."""
    metodo = _metodo(trecho)
    if m := re.search(r"/functions/v1/([\w-]+)", trecho):
        return ([f"dispara agora a função {m.group(1)} no ar; ela roda de verdade (pode gravar dados ou mandar mensagens)"],
                {"volta": "não: o que a função fizer já terá sido feito"})
    if "/config/auth" in trecho:
        return (["⚠️ muda a configuração de login do sistema (cadastro, e-mails, endereços de entrada)"],
                {"registros": "nenhuma linha de dado muda", "dados": "o login de todos os usuários do projeto",
                 "volta": "sim, voltando a configuração anterior, se ela estiver anotada (a trava não guarda)"})
    if "/auth/v1/admin" in trecho:
        return (["⚠️ mexe nos usuários do login (cria, apaga ou gera link de entrada na conta de alguém)"], {})
    if m := re.search(r"/storage/v1/object/(?:\w+/)?([\w-]+)", trecho):
        apaga = metodo == "DELETE"
        return ([("⚠️ apaga arquivos" if apaga else "sobe ou troca arquivos") + f" no armazenamento ({m.group(1)})"],
                {"volta": "não: o arquivo apagado some" if apaga else "sim: apagando o arquivo enviado (se trocou um que existia, o antigo se perde)"})
    if m := re.search(r"/rest/v1/rpc/(\w+)", trecho):
        return ([f"roda a função {m.group(1)} do banco pela internet (a trava não vê o que ela faz por dentro)"], {})
    if m := re.search(r"/rest/v1/(\w+)", trecho):
        t = m.group(1)
        filtro = "?" in trecho.split(f"/rest/v1/{t}", 1)[1][:2]
        if metodo == "DELETE":
            return ([f"⚠️ apaga linhas da tabela {t}" + (" (com filtro)" if filtro else " (sem filtro: pode ser TODAS)")],
                    {"volta": "não: " + VOLTA_BACKUP})
        if metodo in ("PATCH", "PUT"):
            return ([f"muda dados de linhas da tabela {t}"], {"volta": "não sozinho: os valores antigos se perdem; " + VOLTA_BACKUP})
        return ([f"acrescenta linhas na tabela {t}"], {"volta": "sim: apagando as linhas acrescentadas"})
    return ([], {})


def n8n_terminal(trecho: str):
    """Escrita no n8n pelo terminal em português: (linhas, sabido). Sem tradução: ([], {})."""
    metodo = _metodo(trecho)
    if m := re.search(r"/(webhook|webhook-test|form|form-test)/([\w/-]+)", trecho):
        return ([f"dispara agora o workflow do endereço {m.group(2)}; ele roda de verdade (manda mensagens, grava dados)"],
                {"volta": "não: o que o workflow fizer já terá sido feito"})
    if m := re.search(r"/workflows/(\w+)/(activate|deactivate)", trecho):
        if m.group(2) == "activate":
            return ([f"liga o workflow {m.group(1)}: ele passa a rodar sozinho"],
                    {"volta": "sim: desligando de novo (o que ele fizer até lá não volta)"})
        return ([f"⚠️ desliga o workflow {m.group(1)}: ele para de rodar"],
                {"volta": "sim: ligando de novo (o que ele deixou de fazer enquanto parado não volta sozinho)",
                 "registros": "nenhum dado muda; o que o workflow faria deixa de acontecer"})
    if m := re.search(r"/workflows/(\w+)", trecho):
        if metodo == "DELETE":
            return ([f"⚠️ APAGA o workflow {m.group(1)}"], {"volta": "não, a não ser que haja uma cópia do workflow guardada"})
        if metodo in ("PUT", "PATCH", "POST"):
            return ([f"troca o desenho do workflow {m.group(1)} no ar"],
                    {"volta": "sim: o n8n guarda as versões anteriores (no plano grátis, só das últimas 24 horas)"})
    if m := re.search(r"/executions/(\w+)/retry", trecho):
        return ([f"roda de novo a execução {m.group(1)} do n8n, de verdade"], {"volta": "não: o que ela fizer já terá sido feito"})
    return ([], {})


ACOES_N8N_MCP = {
    "execute": ("roda o workflow agora, de verdade (manda mensagens, grava dados)", "não: o que o workflow fizer já terá sido feito"),
    "test": ("roda o workflow agora, de verdade (manda mensagens, grava dados)", "não: o que o workflow fizer já terá sido feito"),
    "publish": ("publica o workflow: a versão nova passa a rodar no ar", "sim: publicando de novo a versão anterior (o n8n guarda versões; no plano grátis, só das últimas 24 horas)"),
    "activate": ("liga o workflow: ele passa a rodar sozinho", "sim: desligando de novo (o que ele fizer até lá não volta)"),
    "deactivate": ("⚠️ desliga o workflow: ele para de rodar", "sim: ligando de novo"),
    "unpublish": ("⚠️ tira o workflow do ar", "sim: publicando de novo"),
    "create": ("cria um workflow novo (desligado até ser publicado)", "sim: apagando o workflow criado"),
    "update": ("troca o desenho do workflow", "sim: o n8n guarda as versões anteriores (no plano grátis, só das últimas 24 horas)"),
    "delete": ("⚠️ APAGA dados ou o workflow no n8n", "não, a não ser que haja cópia guardada"),
    "archive": ("arquiva o workflow (ele para de rodar)", "sim: desarquivando"),
}


def n8n_mcp(ferramenta: str, entrada: dict):
    """Ação do n8n pelo conector em português: (linhas, sabido)."""
    acao = ferramenta.rsplit("__", 1)[-1].lower()
    alvo = entrada.get("workflowId") or entrada.get("workflow_id") or entrada.get("id") or entrada.get("name") or ""
    for chave, (texto, volta) in ACOES_N8N_MCP.items():
        if acao.startswith(chave) or f"_{chave}" in acao:
            sabido = {"volta": volta}
            if chave in ("publish", "activate", "create", "update", "archive", "unpublish", "deactivate"):
                sabido["registros"] = "nenhum dado muda na hora; muda o que o workflow faz daqui para frente"
            return ([texto + (f" ({alvo})" if alvo else "")], sabido)
    return ([f"faz \"{acao}\" no n8n" + (f" ({alvo})" if alvo else "") + " (a trava não traduz esta ação)"], {})


ACOES_SUPABASE = {
    "pause_project": ("⚠️ DESLIGA o projeto: o sistema sai do ar para todos", "todas as empresas e clientes do projeto",
                      "nenhuma linha some; o sistema fica fora do ar", "sim: religando o projeto (alguns minutos fora do ar)"),
    "restore_project": ("religa um projeto desligado", "o projeto inteiro", "nenhuma linha muda", "sim: desligando de novo"),
    "create_project": ("cria um projeto novo do Supabase (pode ter custo por mês)", "nenhum dado existente", "nenhuma linha muda",
                       "sim: apagando o projeto novo"),
    "create_branch": ("cria uma cópia de teste do banco (custa por hora enquanto existir)", "nenhum dado de cliente (a cópia é só da estrutura)",
                      "nenhuma linha muda na produção", "sim: apagando a cópia"),
    "delete_branch": ("⚠️ apaga uma cópia de teste do banco, com o que estiver nela", "a cópia de teste", "o que estiver na cópia",
                      "não: o que estava só na cópia some"),
    "merge_branch": ("⚠️ leva as mudanças da cópia de teste para a produção", "a estrutura da produção, de todas as empresas",
                     "a trava não sabe; depende das mudanças da cópia", "não sozinho: " + VOLTA_BACKUP),
    "reset_branch": ("⚠️ zera uma cópia de teste do banco", "a cópia de teste", "tudo o que estiver na cópia",
                     "não: o que estava na cópia some"),
    "rebase_branch": ("atualiza uma cópia de teste com as mudanças da produção", "a cópia de teste", "nenhuma linha da produção",
                      "não sozinho; mas só mexe na cópia"),
    "create_storage_bucket": ("cria uma pasta nova de arquivos", "nenhum dado existente", "nenhuma linha muda", "sim: apagando a pasta"),
    "delete_storage_bucket": ("⚠️ APAGA uma pasta de arquivos com tudo o que tem dentro", "os arquivos dessa pasta",
                              "todos os arquivos da pasta", "não: os arquivos somem"),
    "update_storage_config": ("muda a configuração do armazenamento de arquivos", "os arquivos de todas as empresas",
                              "nenhuma linha muda", "sim, voltando a configuração anterior, se estiver anotada"),
}


def acao_supabase(acao: str):
    """Ação do Supabase que não é SQL, em português: (linhas, sabido)."""
    if acao not in ACOES_SUPABASE:
        return ([f"faz \"{acao}\" no Supabase (a trava não traduz esta ação)"], {})
    muda, dados, registros, volta = ACOES_SUPABASE[acao]
    return ([muda], {"dados": dados, "registros": registros, "volta": volta})
