"""Trava do banco e do n8n: leitura livre; na produção, só o que apaga pergunta.

O dono aprova consequência, nunca comando (decisão de 04/12/2026). Toda pergunta
que vai a ele diz, na própria caixa, o que muda, em quais dados e de quem, quantos
registros e se volta atrás (consequencia.py). A trava calcula o que consegue; o
resto o agente escreve na ficha (linhas `-- DONO` ou `# DONO` no começo do
comando). Sem as quatro respostas a pergunta não vai ao dono: a trava devolve ao
agente ("deny") dizendo o que falta. Nada que hoje é segurado passa sozinho.

Gancho PreToolUse do Claude Code. Recebe a chamada de ferramenta em JSON pela
entrada padrão e responde (onde abaixo diz PERGUNTA, leia: vai ao dono com a ficha):
- produção, execute_sql e apply_migration: PASSA o que só acrescenta ou ajusta
  (inserir, mudar linhas com filtro, criar tabela, coluna, função, regra de
  acesso fechada) e o que apaga só dentro de uma empresa de teste (campo
  empresa_teste do `.claude/konoha.local.json`, `id` ou `ids`). PERGUNTA, em português, o que apaga
  dado ou estrutura, muda todas as linhas, abre acesso, ou a trava não sabe
  traduzir (bloco DO, select que grava). Decisão do dono em 14/10/2026: ele não
  lê SQL, então o "pode" dele só vale onde ele consegue julgar ("apaga isto");
- deploy_edge_function e publicar pelo comando oficial: PASSA se a função exige
  login como o projeto declara; PERGUNTA se não;
- outras ferramentas do Supabase que alteram algo (branches, pausar, restaurar):
  PERGUNTA;
- terminal: comando que altera o Supabase remoto: PERGUNTA; psql fora do banco
  local e SQL pela API do Supabase (/database/query): a trava lê o SQL do próprio
  comando (aspas, heredoc, arquivo .sql citado) e aplica a mesma regra do
  execute_sql; SQL que ela não vê inteiro (montado em script, arquivo de antes)
  PERGUNTA; psql no banco local (Docker, localhost) passa;
- MCP do n8n: ferramentas de leitura passam; qualquer outra (executar, publicar,
  criar, editar, testar, apagar) PERGUNTA;
- n8n pelo terminal: só olha o trecho do comando que chama um endereço de n8n;
  leitura passa; escrita, chamada de webhook e comandos de escrita da CLI do n8n
  PERGUNTAM;
- select que chama função do banco que grava (achada nas migrations do projeto),
  gravação pela API do Supabase e script que grava no Supabase: PERGUNTA. Exceção:
  envio ou abertura de conversa cujo destino a trava reconhece como de teste
  (campo envio_teste, destino_teste.py) PASSA: o envio de teste não chega a
  ninguém, e o dono não aprova teste (04/12/2026). Destino que ela não reconhece
  (número de cliente, conversa por coluna ou variável) continua PERGUNTANDO, e a
  devolução ao agente diz como deixar o teste reconhecível;
- toda pergunta traz, em português, o efeito (frase do agente, ✍️), o que a trava
  conferiu no comando (⚠️ no grave, traduzir.py), de quem, quantos e se volta
  atrás. O dono não lê SQL: a caixa é o que ele avalia, e ela cobre a conversa;
- projeto ESPELHO (campo banco_espelho do `.claude/konoha.local.json`: cópia da
  estrutura de produção, sem dado de cliente): consulta que grava, migration e
  publicar função pelas ferramentas do Supabase passam sem perguntar. É lá que os
  agentes mudam e testam o banco. Pelo terminal, o espelho pergunta como produção;
- ferramenta de banco de qualquer servidor MCP (execute_sql, apply_migration,
  deploy_edge_function) é tratada como Supabase, mesmo sem "supabase" no nome
  (o conector da conta aparece com um código no lugar do nome em algumas conversas);
  no conector com código, as outras ações do Supabase que alteram também;
- o gancho só roda se o `matcher` do ~/.claude/settings.json pegar o nome da
  ferramenta. O matcher certo está em MATCHER abaixo; o testar-trava.py confere
  que o instalado pega todo nome que a trava trata (furo de 15/10/2026: o conector
  com código e o n8n ficavam de fora e iam à produção sem a trava);
- qualquer outra coisa: não interfere.

Buracos que continuam: `npm run <script>` (a trava não vê o que roda), função
criada fora das migrations, script que usa endereço local como reserva. A ficha
é escrita pelo agente: a trava exige número em "registros", mas não confere se
é verdade (por isso a volta atrás calculada por ela aparece mesmo quando o
agente diz outra coisa).

Se este arquivo quebrar, a trava deixa de funcionar em silêncio. Depois de
qualquer mudança, rode `python testar-trava.py` nesta pasta.
"""

import json
import os
import re
import sys

MATCHER = (
    r"^mcp__.*([Ss]upabase|[Nn]8[Nn]|__(execute_sql|apply_migration|deploy_edge_function|"
    r"create_branch|delete_branch|merge_branch|reset_branch|rebase_branch|restore_project|"
    r"pause_project|create_project|update_storage_config|create_storage_bucket|delete_storage_bucket)$)"
    r"|^Bash$|^PowerShell$"
)

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import consequencia  # noqa: E402
import destino_teste  # noqa: E402
import projeto  # noqa: E402
import traduzir  # noqa: E402

# ---------------------------------------------------------------- comum


HEREDOC = re.compile(r"<<-?\s*['\"]?(\w+)['\"]?[^\n]*\n.*?\n\s*\1\b|@(['\"])\r?\n.*?\r?\n\2@", re.S)


def _quebrar(texto: str):
    """Quebra por && || ; | e fim de linha fora de aspas (um "a|b" dentro de um grep não é cano)."""
    partes, atual, aspas, i = [], "", None, 0
    while i < len(texto):
        c = texto[i]
        if aspas:
            atual += c
            if c == aspas and not (aspas == '"' and texto[i - 1] == "\\"):
                aspas = None
        elif c in "'\"":
            aspas = c
            atual += c
        elif texto.startswith("&&", i) or texto.startswith("||", i):
            partes.append(atual)
            atual = ""
            i += 1
        elif c in ";\n|":
            partes.append(atual)
            atual = ""
        else:
            atual += c
        i += 1
    if aspas:  # aspa sem par: volta ao corte simples, que quebra a mais (mais seguro que juntar tudo)
        return re.split(r"&&|\|\||;|\n|\|", texto)
    partes.append(atual)
    return partes


def trechos(comando: str):
    """Quebra o comando nos pedaços que o terminal roda separados.

    Fora de heredoc, respeita aspas. Dentro de heredoc (script ou SQL escrito na hora),
    cada linha é um trecho, porque o script pode ser rodado logo depois.
    """
    comando = re.sub(r"\\\r?\n", " ", comando)
    partes, ultimo = [], 0
    for m in HEREDOC.finditer(comando):
        partes += _quebrar(comando[ultimo:m.start()])
        partes += m.group(0).split("\n")
        ultimo = m.end()
    partes += _quebrar(comando[ultimo:])
    return [trecho for trecho in partes if trecho.strip()]


# ---------------------------------------------------------------- Supabase

ESCRITA_SQL = [
    r"\b(insert|update|delete|merge|upsert|truncate|create|alter|drop|grant|revoke)\b",
    r"\b(copy|call|vacuum|reindex|cluster|refresh|listen|notify|prepare|execute|discard|import|into)\b",
    r"\bcomment\s+on\b",
    r"\bsecurity\s+label\b",
    r"(^|;)\s*(do|set|reset|lock|begin|commit|rollback|savepoint|release|start)\b",
    r"\bset\s+(role|session|local)\b",
    r"\b(set_config|setval|nextval|pg_notify|pg_terminate_backend|pg_cancel_backend|pg_reload_conf|pg_switch_wal|lo_import|lo_unlink|dblink\w*)\s*\(",
    r"\bpg_advisory\w*\s*\(",
    r"\bcron\s*\.\s*(schedule|unschedule|alter_job)\b",
    r"\bnet\s*\.\s*http_\w+",
    r"\bvault\s*\.\s*(create|update)_secret\b",
]

# Ajustes de sessão que não gravam nada. São tirados do SQL antes da checagem.
AJUSTES_SEM_ESCRITA = [
    r"\bset\s+(local\s+)?(statement_timeout|lock_timeout|idle_in_transaction_session_timeout|search_path|work_mem)\s*(=|to)\s*[^;]*",
    r"\bset\s+(local\s+)?role\s+(anon|authenticated)\b",
    r"\bset\s+(local\s+)?\"?request\.jwt\.[\w.]+\"?\s*(=|to)\s*[^;]*",
    r"\bset_config\s*\(\s*'request\.jwt\.[\w.]+'\s*,\s*'(?:[^']|'')*'\s*,\s*(true|false)\s*\)",
    r"\bset_config\s*\(\s*'role'\s*,\s*'(anon|authenticated)'\s*,\s*(true|false)\s*\)",
    r"\bcreate\s+(or\s+replace\s+)?function\s+pg_temp\.",
    r"(^|;)\s*(begin|commit|rollback|start\s+transaction)\s*(?=;|$)",
]

FERRAMENTAS_SUPABASE_QUE_ALTERAM = re.compile(
    r"__(apply_migration|deploy_edge_function|create_branch|delete_branch|merge_branch|"
    r"reset_branch|rebase_branch|restore_project|pause_project|create_project|"
    r"update_storage_config|create_storage_bucket|delete_storage_bucket)$"
)

# Prova de permissão fingindo ser usuário. Em projeto com espelho, isso é teste e não roda
# na produção (30/10/2026: era a maior parte das perguntas ao dono, com o espelho desconectado).
TESTE_COMO_USUARIO = re.compile(
    r"\bset\s+(local\s+)?role\s+(authenticated|anon)\b|request\.jwt\.", re.IGNORECASE
)

# Ferramentas de banco: valem pelo nome da ação, venham do servidor que vierem.
FERRAMENTAS_DE_BANCO = ("__execute_sql", "__apply_migration", "__deploy_edge_function")


# Conector da conta com código no lugar do nome (mcp__1abde08f-...__): as ações do
# Supabase que alteram valem por ele também.
SERVIDOR_COM_CODIGO = re.compile(r"^mcp__[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}__")


def ferramenta_supabase(ferramenta: str, entrada: dict | None = None) -> bool:
    entrada = entrada or {}
    return ferramenta.startswith("mcp__") and (
        "supabase" in ferramenta.lower()
        or ferramenta.endswith(FERRAMENTAS_DE_BANCO)
        # outros conectores com código (Vercel) têm ações de mesmo nome; as do Supabase
        # dizem o projeto ou a organização
        or bool(
            SERVIDOR_COM_CODIGO.match(ferramenta)
            and FERRAMENTAS_SUPABASE_QUE_ALTERAM.search(ferramenta)
            and ("project_id" in entrada or "organization_id" in entrada)
        )
    )


def alvo_e_espelho(ferramenta: str, entrada: dict, cwd: str) -> bool:
    """A chamada vai para o projeto espelho do `.claude/konoha.local.json`?

    Campo `banco_espelho`: {"ref": "<código do projeto>", "mcp": "<nome do servidor MCP ligado só nele>"}.
    Vale o nome do servidor (ferramentas `mcp__<mcp>__*`) ou o `project_id` da chamada,
    quando a ferramenta é do conector da conta e escolhe o projeto a cada chamada.
    """
    espelho = projeto.config(cwd).get("banco_espelho")
    if not isinstance(espelho, dict):
        return False
    mcp, ref = espelho.get("mcp"), espelho.get("ref")
    if mcp and ferramenta.startswith(f"mcp__{mcp}__"):
        return True
    return bool(ref) and entrada.get("project_id") == ref


# Só quando o programa que roda é o supabase (ou pg_restore/pg_dump), não o texto de um PR ou
# documento que cita o comando (04/12/2026: "gh pr create" com o roteiro no corpo perguntava).
_PROGRAMA = r"^\s*[({]?\s*(?:(?:do|then|else)\s+)?(?:\w+=\S*\s+)*(?:sudo\s+)?(?:npx\s+(?:-y\s+)?|\S*[/\\])?"
TERMINAL_SUPABASE_QUE_ALTERA = re.compile(
    _PROGRAMA + r"supabase(?:\.exe)?\s+(db\s+push|migration\s+(up|repair|squash)|functions\s+(deploy|delete)|"
    r"secrets\s+(set|unset)|link\b|branches\s+(create|delete))"
    r"|" + _PROGRAMA + r"supabase(?:\.exe)?\b[^\n]*(--linked|--db-url)\b"
    r"|" + _PROGRAMA + r"(pg_restore\b|pg_dump\b[^\n]*--clean)",
    re.IGNORECASE,
)

# psql sendo o programa que roda (não "which psql", nem o nome dentro de um texto).
PSQL = re.compile(
    r"^\s*[({]?\s*(\w+=\S*\s+)*(sudo\s+)?psql(\.exe)?(\s|$)|\bdocker\s+exec\b[^\n]*\bpsql\b",
    re.IGNORECASE,
)
BANCO_LOCAL = re.compile(r"docker\s+exec|localhost|127\.0\.0\.1|:54322\b|supabase_db_", re.IGNORECASE)


def terminal_supabase_altera(comando: str):
    """"cli" (comando do Supabase que altera o remoto), "psql" (psql fora do banco local) ou None."""
    tipo = None
    for trecho in trechos(comando):
        if TERMINAL_SUPABASE_QUE_ALTERA.search(trecho):
            return "cli"
        if PSQL.search(trecho) and not BANCO_LOCAL.search(trecho):
            tipo = "psql"
    return tipo


# ---------------------------------------------------------------- n8n

# Endereços de instâncias n8n que não têm "n8n" no nome vêm do projeto:
# campo n8n_hosts do `.claude/konoha.local.json` (projeto.py).

N8N_LEITURA_MCP = re.compile(r"__(search_|get_|list_|validate_|explore_)\w*$")

# Servidores MCP só de documentação pública: nunca alteram nada.
MCP_SO_DOCUMENTACAO = ("mcp__n8n-docs__",)

def endereco_n8n(hosts=()):
    return re.compile(
        r"https?://[^\s\"']*(" + "|".join(["n8n"] + [re.escape(h) for h in hosts]) + r")[^\s\"']*"
        r"|\$\{?N8N_\w*(URL|HOST)",
        re.IGNORECASE,
    )

CLIENTE_HTTP = re.compile(
    r"\b(curl|wget|Invoke-RestMethod|Invoke-WebRequest|irm|iwr)\b|\brequests\.\w+\s*\(|\bfetch\s*\(",
    re.IGNORECASE,
)

WEBHOOK_N8N = re.compile(
    r"/(webhook|webhook-test|webhook-waiting|form|form-test|mcp|mcp-server)/",
    re.IGNORECASE,
)

ESCRITA_HTTP = re.compile(
    r"(-X|--request)\s*['\"]?(POST|PUT|PATCH|DELETE)\b"
    r"|\s(-d|--data\S*|-F|--form|--json|-T|--upload-file)\b"
    r"|--method[= ]\s*['\"]?(POST|PUT|PATCH|DELETE)"
    r"|-Method\s+['\"]?(Post|Put|Patch|Delete)\b|\s-Body\b"
    r"|\brequests\.(post|put|patch|delete)\b"
    r"|method\s*:\s*['\"](POST|PUT|PATCH|DELETE)",
    re.IGNORECASE,
)

CLI_N8N_ESCRITA = re.compile(
    r"^\s*(npx\s+(-y\s+)?)?(@n8n/)?n8n(-cli)?\s+[^\n]*\b(create|update|delete|activate|deactivate|"
    r"publish|unpublish|execute|run|retry|stop|import|transfer|archive)\b"
    r"|^\s*(npx\s+)?n8n\s+(import|update|execute)\s*:",
    re.IGNORECASE,
)


def n8n_terminal_altera(comando: str, hosts=()) -> bool:
    endereco = endereco_n8n(hosts)
    for trecho in trechos(comando):
        if CLI_N8N_ESCRITA.search(trecho):
            return True
        if CLIENTE_HTTP.search(trecho) and endereco.search(trecho):
            if WEBHOOK_N8N.search(trecho) or ESCRITA_HTTP.search(trecho):
                return True
    return False


# ---------------------------------------------------------------- SQL

def limpar_sql(sql: str) -> str:
    """Tira comentários, ajustes de sessão e textos entre aspas, para não confundir texto com comando."""
    sql = re.sub(r"--[^\n]*", " ", sql)
    sql = re.sub(r"/\*.*?\*/", " ", sql, flags=re.S)
    for padrao in AJUSTES_SEM_ESCRITA:
        sql = re.sub(padrao, " ", sql, flags=re.IGNORECASE)
    sql = re.sub(r"\$(\w*)\$.*?\$\1\$", " '' ", sql, flags=re.S)
    sql = re.sub(r"'(?:[^']|'')*'", " '' ", sql)
    sql = re.sub(r'"(?:[^"]|"")*"', " x ", sql)
    return sql.lower()


def sql_grava(sql: str) -> bool:
    limpo = limpar_sql(sql)
    return any(re.search(padrao, limpo) for padrao in ESCRITA_SQL)


def comandos(sql: str):
    """Quebra o SQL nos comandos, por ";" fora de textos e de corpos $$. Tira comentários fora de textos."""
    partes, atual, i, n = [], "", 0, len(sql or "")
    while i < n:
        c = sql[i]
        if c == "'":
            j = i + 1
            while j < n and not (sql[j] == "'" and sql[j + 1:j + 2] != "'"):
                j += 2 if sql[j] == "'" else 1
            atual += sql[i:j + 1]
            i = j + 1
        elif m := re.match(r"\$(\w*)\$", sql[i:]):
            fim = sql.find(m.group(0), i + len(m.group(0)))
            fim = n if fim < 0 else fim + len(m.group(0))
            atual += sql[i:fim]
            i = fim
        elif sql.startswith("--", i):
            fim = sql.find("\n", i)
            i = n if fim < 0 else fim
        elif sql.startswith("/*", i):
            fim = sql.find("*/", i + 2)
            i = n if fim < 0 else fim + 2
        elif c == ";":
            partes.append(atual)
            atual, i = "", i + 1
        else:
            atual += c
            i += 1
    partes.append(atual)
    return [p.strip() for p in partes if p.strip()]


def empresas_teste(cfg: dict):
    """Os ids das empresas de teste: `empresa_teste.id` (o jeito antigo) e `empresa_teste.ids`."""
    empresa = cfg.get("empresa_teste") or {}
    if not isinstance(empresa, dict):
        return []
    ids = [empresa.get("id")] + list(empresa.get("ids") or [])
    return [str(i).strip().lower() for i in ids if i and str(i).strip()]


def so_empresa_teste(bruto: str, limpo: str, empresas) -> bool:
    """Apagar ou mudar linhas filtrando só por uma empresa de teste, sem "or" que alargue o filtro."""
    if isinstance(empresas, str):
        empresas = [empresas]
    if not re.match(r"(delete|update)\b", limpo) or " or " in f" {limpo} ":
        return False
    return any(re.search(r"\bcompany_id\s*=\s*'" + re.escape(e.lower()) + "'", bruto.lower()) for e in empresas)


def so_explain(sql: str) -> bool:
    """Tudo é EXPLAIN sem ANALYZE: o banco só descreve o plano e não executa nada (autorizado pelo dono em 15/10/2026)."""
    limpos = [l for l in (traduzir._limpar(c) for c in comandos(sql)) if l]
    return bool(limpos) and all(
        re.match(r"explain\b", l) and not re.search(r"\banaly[sz]e\b", l) for l in limpos
    )


def do_so_confere(bruto: str, cwd: str) -> bool:
    """Bloco DO que só lê e cancela com RAISE se algo não bate (guarda no começo da migration)."""
    m = re.match(r"\s*do\s+(?:language\s+plpgsql\s+)?\$(\w*)\$(.*)\$\1\$\s*(?:language\s+plpgsql\s*)?$", bruto, re.S | re.I)
    if not m:
        return False
    corpo = re.sub(r"\b(begin|end\s+if|end|if|then|elsif|else|declare|raise\s+(exception|notice)|not|exists|perform)\b", " ", m.group(2), flags=re.I)
    corpo = re.sub(r"\b\w+\s+(text|int|integer|bigint|boolean|record|uuid)\s*;", " ", corpo, flags=re.I)
    corpo = re.sub(r":=", " ", corpo)
    return not sql_grava(corpo) and not traduzir.funcoes_chamadas_que_gravam(corpo, cwd)


def mudanca_comum(sql: str, cwd: str) -> bool:
    """Só acrescenta ou ajusta, ou só apaga na empresa de teste? Então não precisa do dono."""
    empresa = empresas_teste(projeto.config(cwd))
    algum = False
    for bruto in comandos(sql):
        sessao = bruto
        for padrao in AJUSTES_SEM_ESCRITA:
            sessao = re.sub(padrao, " ", sessao, flags=re.IGNORECASE)
        limpo = traduzir._limpar(sessao)
        if not limpo:
            continue
        if do_so_confere(bruto, cwd):
            continue
        if re.match(r"(set|reset|do|call|copy|lock|execute|prepare|security label)\b", limpo):
            return False
        if re.match(r"(select|with|values|table|explain)\b", limpo):
            if sql_grava(bruto) or traduzir.funcoes_chamadas_que_gravam(bruto, cwd):
                return False
            continue
        linha = traduzir._comando(limpo)
        if linha is None:
            continue
        for texto in linha if isinstance(linha, list) else [linha]:
            if "não traduz" in texto or "tarefa automática" in texto:
                return False
            if texto.startswith("⚠️") and not (empresa and so_empresa_teste(bruto, limpo, empresa)):
                return False
        algum = True
    return algum


# ---------------------------------------------------------------- decisão

FECHO_GRAVE = "⚠️ Apaga dado, muda tudo, para o sistema ou abre acesso. Diga não se algum número ou nome não bate com o que você pediu."
FECHO = "Diga não se não bate com o que você pediu."
PUBLICAR_SABIDO = {
    "dados": "todo mundo que usa essa função no sistema",
    "registros": "nenhuma linha de dado muda ao publicar",
    "volta": "sim: publicando de novo a versão anterior, que está no git (minutos)",
}
NO_COMANDO = "no começo do comando"
NO_SQL = "no começo do SQL (comentário de SQL)"
NA_MENSAGEM = "na sua mensagem, logo antes de chamar a ferramenta (ela não tem campo de texto)"


def _caixa(titulo, linhas, sabido, textos, onde=NO_COMANDO, muda_da_trava=False, extra=""):
    grave = any(l.startswith("⚠️") for l in linhas)
    return consequencia.decidir(titulo, linhas, sabido, textos, FECHO_GRAVE if grave else FECHO, onde,
                                extra=extra, muda_da_trava=muda_da_trava)


def sql_em_producao(sql: str, cwd: str, titulo: str, textos, onde=NO_SQL):
    """A mesma regra para o SQL do conector, do psql e da API do Supabase.

    Leitura e mudança comum passam. O resto vai ao dono só com as quatro respostas
    (o que muda, de quem, quantos, se volta atrás); o que a trava não sabe, o agente escreve.
    """
    if so_explain(sql):
        return None
    grava = sql_grava(sql)
    funcoes = traduzir.funcoes_chamadas_que_gravam(sql, cwd)
    if not grava and not funcoes:
        return None
    if grava and mudanca_comum(sql, cwd):
        return None
    cfg = projeto.config(cwd)
    if not grava and destino_teste.so_teste(sql, funcoes, cfg):
        return None  # envio ou conversa só entre dados de teste: não chega a ninguém (dono, 04/12/2026)
    if grava and projeto.config(cwd).get("banco_espelho") and TESTE_COMO_USUARIO.search(sql):
        return (
            "deny",
            "Teste fingindo ser usuário que grava vai no ESPELHO, não na produção. Se a conexão "
            "do espelho caiu, pare e avise o dono numa linha para reconectar; não teste na produção.",
        )
    linhas = traduzir.linhas_migration(sql)
    if funcoes:
        linhas = [l for l in linhas if "roda um comando do banco" not in l and "pode gravar dados" not in l]
        linhas.append("roda " + ", ".join(funcoes) + ", função do banco que GRAVA dados (parece consulta; "
                      "a trava não vê o que ela faz por dentro)")
    return _caixa(titulo, linhas, traduzir.sabido_sql(sql, linhas), textos, onde,
                  extra=destino_teste.como_reconhecer(funcoes, cfg))


def decidir(chamada: dict):
    """Devolve (decisão, motivo), ou None quando a trava não interfere.

    "ask" leva a caixa ao dono, sempre com as quatro respostas. "deny" volta ao agente
    (falta algo para o dono julgar, ou o caminho é outro); o dono não vê.
    """
    ferramenta = chamada.get("tool_name", "")
    entrada = chamada.get("tool_input", {}) or {}
    cwd = chamada.get("cwd", "")
    mensagem = consequencia.texto_da_mensagem(chamada.get("transcript_path", "")) if chamada.get("transcript_path") else ""

    if ferramenta_supabase(ferramenta, entrada):
        no_espelho = alvo_e_espelho(ferramenta, entrada, cwd)
        if no_espelho and ferramenta.endswith(FERRAMENTAS_DE_BANCO):
            return None
        if ferramenta.endswith("__execute_sql"):
            sql = entrada.get("query", "")
            return sql_em_producao(sql, cwd, "Banco de PRODUÇÃO", [sql, mensagem])
        if ferramenta.endswith("__apply_migration"):
            sql = entrada.get("query", "")
            if mudanca_comum(sql, cwd):
                return None
            nome = entrada.get("name", "")
            linhas = traduzir.linhas_migration(sql) or ["(nenhum comando reconhecido)"]
            return _caixa(f"Mudança no banco de PRODUÇÃO{f' ({nome})' if nome else ''}", linhas,
                          traduzir.sabido_sql(sql, linhas), [sql, mensagem], NO_SQL)
        if ferramenta.endswith("__deploy_edge_function"):
            texto, grave = traduzir.resumo_funcao(entrada)
            if not grave:
                return None
            linhas = [l[2:] for l in texto.splitlines() if l.startswith("• ")]
            return _caixa("Publicação no ar (função do Supabase)", linhas, PUBLICAR_SABIDO, [mensagem], NA_MENSAGEM)
        if FERRAMENTAS_SUPABASE_QUE_ALTERAM.search(ferramenta):
            acao = ferramenta.rsplit("__", 1)[-1]
            if no_espelho:
                onde = "no projeto ESPELHO (não é produção)"
            elif "supabase" in ferramenta.lower():
                onde = "no Supabase de PRODUÇÃO"
            else:
                onde = "num serviço conectado (Supabase de PRODUÇÃO ou outro)"
            linhas, sabido = traduzir.acao_supabase(acao)
            return _caixa(f"Mudança {onde}", linhas, sabido, [mensagem], NA_MENSAGEM, acao in traduzir.ACOES_SUPABASE)
        return None

    if ferramenta.startswith(MCP_SO_DOCUMENTACAO):
        return None

    if ferramenta.startswith("mcp__") and "n8n" in ferramenta.lower():
        if not N8N_LEITURA_MCP.search(ferramenta):
            linhas, sabido = traduzir.n8n_mcp(ferramenta, entrada)
            return _caixa("n8n (automação no ar)", linhas, sabido, [mensagem], NA_MENSAGEM)
        return None

    if ferramenta in ("Bash", "PowerShell"):
        comando = entrada.get("command", "")
        textos = [comando, mensagem]
        oficial = projeto.config(cwd).get("publicar_funcao") or ""
        for trecho in trechos(comando):
            pergunta = traduzir.publicacao_funcao(trecho, cwd, oficial)
            if pergunta and "GRAVE" in pergunta:
                linhas = [l[2:] for l in pergunta.splitlines() if l.startswith("• ")]
                return _caixa("Publicação no ar (função do Supabase)", linhas, PUBLICAR_SABIDO, textos)
        tipo = terminal_supabase_altera(comando)
        if tipo == "psql":
            sqls, completo = traduzir.sql_no_terminal(comando, cwd)
            if completo:
                resultado = sql_em_producao(";\n".join(sqls), cwd, "Banco de PRODUÇÃO, pelo terminal", textos, NO_COMANDO)
                if resultado:
                    return resultado
            else:
                return _caixa("Banco de PRODUÇÃO, pelo terminal",
                              ["psql na produção com SQL que a trava não vê inteiro (vem de arquivo ou script)"], {}, textos)
        elif tipo == "cli":
            return _caixa("Supabase de PRODUÇÃO, pelo terminal",
                          ["comando do Supabase pelo terminal (a trava não traduz o que ele faz)"], {}, textos)
        for trecho in trechos(comando):
            if traduzir.http_supabase_grava(trecho, CLIENTE_HTTP, ESCRITA_HTTP):
                if "/database/query" in trecho:
                    sqls, completo = traduzir.sql_no_terminal(comando, cwd)
                    if not completo:
                        return _caixa("Banco de PRODUÇÃO, pela API",
                                      ["SQL mandado pela API do Supabase, que a trava não vê inteiro (vem de arquivo ou script)"],
                                      {}, textos, NO_COMANDO)
                    resultado = sql_em_producao(";\n".join(sqls), cwd, "Banco de PRODUÇÃO, pela API", textos, NO_COMANDO)
                    if resultado:
                        return resultado
                    continue
                linhas, sabido = traduzir.api_supabase(trecho)
                return _caixa("Supabase de PRODUÇÃO, pela internet (API)",
                              linhas or ["grava no Supabase pela internet (a trava não traduz)"], sabido, textos)
            script = traduzir.script_grava_supabase(trecho, cwd)
            if script:
                return _caixa("Supabase, por um script",
                              [f"roda o script {script}, que grava no Supabase (a trava não vê o que ele muda)"], {}, textos)
        if n8n_terminal_altera(comando, projeto.config(cwd).get("n8n_hosts") or ()):
            linhas, sabido = [], {}
            for trecho in trechos(comando):
                linhas, sabido = traduzir.n8n_terminal(trecho)
                if linhas:
                    break
            return _caixa("n8n (automação no ar)", linhas or ["mexe no n8n pelo terminal (a trava não traduz o que muda)"],
                          sabido, textos)
    return None


NA_NUVEM = (
    "Na máquina da nuvem ninguém responde a pergunta, então este passo fica para o dono "
    "aprovar quando voltar (decisão do dono, 17/11/2026). Não procure outro caminho: "
    "termine todo o resto e ponha na entrega o que este passo faz, quantas linhas, por quê "
    "e como volta. Motivo da trava: "
)


def na_nuvem(resultado, ambiente=None):
    """Na nuvem (CLAUDE_CODE_REMOTE=true) não há quem responda: o que perguntaria vira bloqueio."""
    ambiente = os.environ if ambiente is None else ambiente
    if resultado and resultado[0] == "ask" and str(ambiente.get("CLAUDE_CODE_REMOTE", "")).lower() == "true":
        return ("deny", NA_NUVEM + resultado[1])
    return resultado


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        chamada = json.load(sys.stdin)
    except Exception:
        return
    resultado = na_nuvem(decidir(chamada))
    if resultado:
        decisao, motivo = resultado
        print(json.dumps({
            "hookSpecificOutput": {
                "hookEventName": "PreToolUse",
                "permissionDecision": decisao,
                "permissionDecisionReason": motivo,
            }
        }, ensure_ascii=False))


if __name__ == "__main__":
    main()
