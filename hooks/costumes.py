"""Costumes: como algo já foi feito aqui chega na hora de fazer de novo, sem o agente lembrar de procurar.

Medição de 04/12/2026 (relatório `costumes.md` do dono): bot e agente perguntavam ao dono, ou
tentavam o caminho que já tinha falhado, em coisas já resolvidas antes (abrir a prévia da Vercel,
como testar a IA de um cliente, onde está a chave). O "como fazer" existia, mas morava onde quem
ia agir não lia: no `CLAUDE.md` de um repositório, na memória de outro bot, em lugar nenhum.

Onde mora: `~/konoha-dono/costumes/` (privado: tem caminho, nome de variável de chave e cliente).
Um arquivo por projeto (`<repo>.md`, o nome do repositório) e `geral.md` para o que vale em todos.
Cada costume é uma seção:

    ## Abrir a prévia da Vercel
    Gatilho: prévia|preview|vercel\\.app
    Sinal: vercel\\.com/sso-api
    Quando: ...
    Faça assim: ...
    Chave: onde está (nunca o valor)
    Aprendido: data e de onde veio

`Gatilho:` é casado (expressão regular, sem diferença de maiúscula) com o pedido; `Sinal:` com
o que uma ferramenta recebeu e devolveu. As duas linhas não vão no texto entregue.

Entrega (gancho do Claude Code; o Codex aceita o mesmo formato onde tem o evento):
- UserPromptSubmit: o pedido casa com um `Gatilho:` -> o costume entra junto do pedido.
- SubagentStart: a instrução que o subagente recebeu (lida da conversa de quem chamou) casa com
  um `Gatilho:` -> o costume entra no começo do subagente (a memória da conversa principal não
  chega a ele).
- PostToolUse: o comando ou a resposta casa com um `Sinal:` (o erro conhecido, por exemplo a
  prévia mandando para o login da Vercel) -> o costume entra logo depois daquele resultado.
- PostToolUseFailure: o mesmo, quando a ferramenta falha (o Claude Code não dispara o PostToolUse
  nesse caso): o `Sinal:` é procurado no comando e no texto do erro.
Cada costume chega uma vez por conversa (e por subagente). No máximo 3 por vez.
O texto é fato ("já se fez assim"), nunca ordem de sistema. Nada é gravado fora da pasta
temporária (o registro do que já foi entregue). Qualquer erro vira silêncio.

Projeto: o repositório da conversa (pasta principal, como no na-hora.py): `geral.md` mais o
`<repo>.md`. Fora de repositório (a pasta de um bot): todos os arquivos, com o projeto no título.

Captura (rotina da madrugada, não gancho):
    python costumes.py varrer [--horas 24]
lê as conversas do Claude Code e do Codex das últimas horas e lista os trechos em que o dono
ensinou ou cobrou ("você já fez isso", "faz assim"), em que o agente perguntou ao dono como
fazer, ou em que o agente acertou depois de várias tentativas. Valor de chave sai mascarado.
Quem escreve o costume, curto, é a rotina da madrugada que lê essa lista (ver o relatório).

Rodar à mão:
    echo '{"hook_event_name":"UserPromptSubmit","prompt":"abre a prévia","cwd":"."}' | python costumes.py
A pasta do dono pode ser trocada pela variável KONOHA_DONO (para teste).
"""

import glob
import json
import os
import re
import sys
import tempfile
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

MAX_POR_VEZ = 3
TETO_COSTUME = 1800  # caracteres de cada costume entregue
TETO_TOTAL = 5000  # o limite do Claude Code é 10.000
CAMPOS_OCULTOS = ("gatilho:", "sinal:")


def pasta_dono() -> str:
    return os.environ.get("KONOHA_DONO") or os.path.join(os.path.expanduser("~"), "konoha-dono")


def caminho(p: str) -> str:
    return p.replace("\\", "/")


def repo(cwd: str):
    try:
        import importlib

        na_hora = importlib.import_module("na-hora")
        return na_hora.repo(cwd)
    except Exception:
        return None


# ---------- leitura dos costumes ----------


def _regex(texto: str):
    texto = texto.strip()
    if not texto:
        return None
    try:
        return re.compile(texto, re.I)
    except re.error:
        return None


def ler_costumes(cwd: str, todos: bool = False) -> list:
    """Lista de {titulo, projeto, arquivo, gatilho, sinal, texto} dos arquivos que valem nesta pasta (ou de todos)."""
    pasta = os.path.join(pasta_dono(), "costumes")
    if not os.path.isdir(pasta):
        return []
    nome = None if todos else repo(cwd)
    if nome:
        arquivos = [os.path.join(pasta, "geral.md"), os.path.join(pasta, nome + ".md")]
    else:
        arquivos = sorted(glob.glob(os.path.join(pasta, "*.md")))
    costumes = []
    for arq in arquivos:
        base = os.path.basename(arq)[:-3]
        if base.upper() == "LEIA-ME":
            continue
        try:
            with open(arq, encoding="utf-8") as f:
                conteudo = f.read()
        except OSError:
            continue
        for bloco in re.split(r"(?m)^## ", conteudo)[1:]:
            linhas = bloco.strip().splitlines()
            if not linhas:
                continue
            titulo = linhas[0].strip()
            gatilho = sinal = None
            corpo = []
            for linha in linhas[1:]:
                baixa = linha.strip().lower()
                if baixa.startswith("gatilho:"):
                    gatilho = _regex(linha.split(":", 1)[1])
                elif baixa.startswith("sinal:"):
                    sinal = _regex(linha.split(":", 1)[1])
                else:
                    corpo.append(linha)
            texto = "\n".join(corpo).strip()
            if len(texto) > TETO_COSTUME:
                texto = texto[:TETO_COSTUME].rsplit("\n", 1)[0] + f"\n[... continua em {caminho(arq)}]"
            costumes.append(
                {"titulo": titulo, "projeto": base, "arquivo": caminho(arq), "gatilho": gatilho, "sinal": sinal, "texto": texto}
            )
    return costumes


# ---------- o que já foi entregue nesta conversa ----------


def _arquivo_estado(entrada: dict) -> str:
    sessao = re.sub(r"[^A-Za-z0-9_-]", "", str(entrada.get("session_id") or "sem-sessao"))[:80]
    agente = re.sub(r"[^A-Za-z0-9_-]", "", str(entrada.get("agent_id") or ""))[:80]
    pasta = os.path.join(tempfile.gettempdir(), "konoha-costumes")
    os.makedirs(pasta, exist_ok=True)
    return os.path.join(pasta, sessao + ("-" + agente if agente else "") + ".json")


def _limpar_estado_velho():
    pasta = os.path.join(tempfile.gettempdir(), "konoha-costumes")
    limite = time.time() - 3 * 86400
    for arq in glob.glob(os.path.join(pasta, "*.json")):
        try:
            if os.path.getmtime(arq) < limite:
                os.remove(arq)
        except OSError:
            pass


def ja_entregues(entrada: dict) -> set:
    try:
        with open(_arquivo_estado(entrada), encoding="utf-8") as f:
            return set(json.load(f))
    except (OSError, ValueError):
        return set()


def marcar(entrada: dict, chaves: set):
    try:
        with open(_arquivo_estado(entrada), "w", encoding="utf-8") as f:
            json.dump(sorted(chaves), f)
    except OSError:
        pass


# ---------- casar e montar o texto ----------


def escolher(costumes: list, texto: str, campo: str, entregues: set) -> list:
    if not texto:
        return []
    achados = []
    for c in costumes:
        rx = c[campo]
        chave = c["projeto"] + "/" + c["titulo"]
        if rx and chave not in entregues and rx.search(texto):
            achados.append(c)
    return achados[:MAX_POR_VEZ]


def montar(achados: list, momento: str) -> str:
    partes = []
    total = 0
    for c in achados:
        bloco = f"[Costume registrado, `{c['arquivo']}` ({c['projeto']}): {c['titulo']}]\n{c['texto']}"
        if total + len(bloco) > TETO_TOTAL:
            break
        partes.append(bloco)
        total += len(bloco)
    if not partes:
        return ""
    return f"[{momento}: como isto já foi feito aqui antes]\n\n" + "\n\n".join(partes)


def instrucao_do_subagente(entrada: dict) -> str:
    """A instrução do subagente que acabou de começar: a última chamada de Agent/Task na conversa de quem chamou."""
    caminho_conversa = entrada.get("transcript_path") or ""
    tipo = entrada.get("agent_type") or ""
    try:
        tamanho = os.path.getsize(caminho_conversa)
        with open(caminho_conversa, "rb") as f:
            f.seek(max(0, tamanho - 3_000_000))
            linhas = f.read().decode("utf-8", "replace").splitlines()
    except OSError:
        return ""
    for linha in reversed(linhas):
        if '"tool_use"' not in linha:
            continue
        try:
            d = json.loads(linha)
        except ValueError:
            continue
        conteudo = (d.get("message") or {}).get("content")
        if not isinstance(conteudo, list):
            continue
        for b in reversed(conteudo):
            if not (isinstance(b, dict) and b.get("type") == "tool_use" and b.get("name") in ("Agent", "Task")):
                continue
            ent = b.get("input") or {}
            if tipo and ent.get("subagent_type") and ent.get("subagent_type") != tipo:
                continue
            return f"{ent.get('description', '')}\n{ent.get('prompt', '')}"
    return ""


def _texto(valor) -> str:
    if isinstance(valor, str):
        return valor
    try:
        return json.dumps(valor, ensure_ascii=False)
    except (TypeError, ValueError):
        return str(valor)


def entregar(entrada: dict) -> str:
    evento = entrada.get("hook_event_name")
    costumes = ler_costumes(entrada.get("cwd", ""))
    if not costumes:
        return ""
    entregues = ja_entregues(entrada)
    if evento == "UserPromptSubmit":
        achados = escolher(costumes, _sem_avisos(entrada.get("prompt", "")), "gatilho", entregues)
        momento = "Entregue junto deste pedido"
    elif evento == "SubagentStart":
        achados = escolher(costumes, instrucao_do_subagente(entrada), "gatilho", entregues)
        momento = "Entregue no começo deste trabalho"
    elif evento == "PostToolUse":
        visto = _texto(entrada.get("tool_input"))[:20000] + "\n" + _texto(entrada.get("tool_response"))[:20000]
        achados = escolher(costumes, visto, "sinal", entregues)
        momento = "Entregue depois deste resultado"
    elif evento == "PostToolUseFailure":
        # O erro é texto com quebras de linha; a resposta do PostToolUse costuma vir em JSON, numa linha só.
        # Vai nas duas formas, para o mesmo `Sinal:` casar nos dois eventos.
        erro = _texto(entrada.get("error") or "")[:20000]
        visto = _texto(entrada.get("tool_input"))[:20000] + "\n" + erro + "\n" + json.dumps(erro, ensure_ascii=False)
        achados = escolher(costumes, visto, "sinal", entregues)
        momento = "Entregue depois desta falha"
    else:
        return ""
    texto = montar(achados, momento)
    if texto:
        marcar(entrada, entregues | {c["projeto"] + "/" + c["titulo"] for c in achados})
    return texto


# ---------- varredura para a captura (rotina da madrugada) ----------

DONO_ENSINA = re.compile(
    r"j[aá] (fez|fizemos|testou|fizeram|tinha feito|resolveu|usou|sabe)\b|j[aá] te (falei|disse|expliquei|ensinei|mandei|passei)"
    r"|voc[eê] j[aá] (fez|sabe|tem)|toda vez|como se nunca|lembra que|de novo isso|faz assim|o jeito [eé]|"
    r"sempre (que|pergunta|esquece|tenta)|n[aã]o precisa (me )?perguntar|por que (voc[eê]|vc) (pergunt|tent)",
    re.I,
)
AGENTE_PERGUNTA = re.compile(
    r"(como|onde|qual|quer que eu|posso|prefere)\b[^?]{0,160}\b(test\w*|prova\w*|chave|token|senha|acesso|login|pr[eé]via|credencia\w*)[^?]{0,120}\?",
    re.I,
)
ERRO = re.compile(
    r"exit code [1-9]|\b(401|403|404|500|502)\b|unauthori[sz]ed|forbidden|not found|could not resolve|"
    r"permission denied|authentication (required|failed)|sso-api|ENOTFOUND|ECONNREFUSED|invalid token|traceback",
    re.I,
)
SEGREDO = re.compile(r"eyJ[\w-]{10,}\.[\w-]{10,}\.[\w-]{5,}|\b(sk|pk|rk|ghp|gho|xox[abp])[-_][\w-]{12,}|\b[A-Za-z0-9_\-]{32,}\b")
ORCA_PREAMBULO = ("[Orca", "────", "[Your SOUL", "[Your MEMORY", "Name this chat", "<", "[Image", "Caveat", "[Request interrupted", "This session is being continued")


def mascarar(texto: str) -> str:
    return SEGREDO.sub("‹…›", texto)


def _sem_avisos(texto: str) -> str:
    """O pedido sem os avisos do Orca em volta (lista de conversas, itens) e sem as linhas citadas (`> ...`).

    Sem isto, uma palavra num aviso do Orca disparava costume fora de hora (04/12: "áudios" na lista de conversas).
    """
    if "<task-notification>" in texto or texto.lstrip().startswith("[SYSTEM NOTIFICATION"):
        return ""  # aviso de tarefa em segundo plano: não é pedido de ninguém
    if texto.startswith("[Orca") and ">>>" in texto:
        texto = texto.rsplit(">>>", 1)[1].strip()
    while texto.startswith("[Orca") and "]" in texto:
        texto = texto.split("]", 1)[1].strip()
    return chr(10).join(l for l in texto.splitlines() if not l.lstrip().startswith(">"))


def _fala_do_dono(texto: str) -> str:
    """Só o que o dono escreveu: sem os avisos do Orca em volta e sem as linhas que citam o bot (`> ...`)."""
    if texto.startswith("[Orca") and ">>>" in texto:
        texto = texto.rsplit(">>>", 1)[1].strip()
    while texto.startswith("[Orca") and "]" in texto:  # aviso do Orca sem o bloco <<< >>>
        texto = texto.split("]", 1)[1].strip()
    if not texto or texto.startswith(ORCA_PREAMBULO) or "You are working inside Orca" in texto[:300]:
        return ""
    return "\n".join(l for l in texto.splitlines() if not l.lstrip().startswith(">")).strip()


def _eventos_claude(arq: str):
    """(papel, texto, linha) de uma conversa do Claude Code: dono, ia, uso, res."""
    with open(arq, encoding="utf-8", errors="replace") as f:
        for n, linha in enumerate(f, 1):
            try:
                d = json.loads(linha)
            except ValueError:
                continue
            if d.get("type") not in ("user", "assistant") or d.get("isSidechain"):
                continue
            conteudo = (d.get("message") or {}).get("content")
            blocos = [{"type": "text", "text": conteudo}] if isinstance(conteudo, str) else conteudo
            if not isinstance(blocos, list):
                continue
            for b in blocos:
                if not isinstance(b, dict):
                    continue
                if b.get("type") == "text":
                    yield ("dono" if d["type"] == "user" else "ia"), b.get("text", ""), n
                elif b.get("type") == "tool_use":
                    yield "uso", _texto(b.get("input"))[:600], n
                elif b.get("type") == "tool_result":
                    yield "res", _texto(b.get("content"))[:1500], n


def _eventos_codex(arq: str):
    with open(arq, encoding="utf-8", errors="replace") as f:
        for n, linha in enumerate(f, 1):
            try:
                d = json.loads(linha)
            except ValueError:
                continue
            if d.get("type") != "response_item":
                continue
            p = d.get("payload") or {}
            t = p.get("type")
            if t == "message" and p.get("role") in ("user", "assistant"):
                texto = " ".join(c.get("text", "") for c in p.get("content") or [] if isinstance(c, dict))
                yield ("dono" if p["role"] == "user" else "ia"), texto, n
            elif t in ("function_call", "custom_tool_call", "local_shell_call"):
                yield "uso", _texto(p.get("arguments") or p.get("input") or p.get("action"))[:600], n
            elif t in ("function_call_output", "custom_tool_call_output"):
                yield "res", _texto(p.get("output"))[:1500], n


def candidatos(arq: str, eventos, costumes: list) -> list:
    achados = []
    falhas = []  # (linha, comando) das tentativas que falharam desde o último acerto
    ultimo_uso = ("", 0)
    for papel, texto, n in eventos:
        if papel == "dono":
            fala = _fala_do_dono(texto.strip())
            if fala and len(fala) < 2000:
                m = DONO_ENSINA.search(fala)
                if m:
                    achados.append(("dono ensinou ou cobrou", n, fala[max(0, m.start() - 200): m.end() + 300]))
        elif papel == "ia":
            for m in AGENTE_PERGUNTA.finditer(texto):
                achados.append(("agente perguntou como", n, m.group(0)[-300:]))
                break
        elif papel == "uso":
            ultimo_uso = (texto, n)
        elif papel == "res":
            if ERRO.search(texto[:600]):
                falhas.append((ultimo_uso[1], ultimo_uso[0][:300], texto[:200]))
            elif len(falhas) >= 3:
                tentativas = "; ".join(f"l.{l}: {c[:120]}" for l, c, _ in falhas[-3:])
                achados.append(
                    ("acertou depois de %d tentativas" % len(falhas), ultimo_uso[1], f"falhas: {tentativas} | acerto: {ultimo_uso[0][:300]}")
                )
                falhas = []
            else:
                falhas = []
    saida = []
    for tipo, n, trecho in achados:
        trecho = mascarar(re.sub(r"\s+", " ", trecho))
        cobertos = [c["titulo"] for c in costumes if (c["gatilho"] and c["gatilho"].search(trecho)) or (c["sinal"] and c["sinal"].search(trecho))]
        saida.append({"arquivo": caminho(arq), "linha": n, "tipo": tipo, "trecho": trecho, "ja_ha_costume": cobertos})
    return saida


def varrer(horas: float) -> str:
    limite = time.time() - horas * 3600
    casa = os.path.expanduser("~")
    fontes = [(p, _eventos_claude) for p in glob.glob(os.path.join(casa, ".claude", "projects", "**", "*.jsonl"), recursive=True)]
    fontes += [(p, _eventos_codex) for p in glob.glob(os.path.join(casa, ".codex", "sessions", "**", "*.jsonl"), recursive=True)]
    costumes = ler_costumes("", todos=True)
    linhas = [f"# Candidatos a costume, conversas das últimas {horas:g} h ({time.strftime('%d/%m/%Y %H:%M')})", ""]
    total = 0
    for arq, leitor in sorted(fontes):
        if os.sep + "subagents" + os.sep in arq:
            continue
        try:
            if os.path.getmtime(arq) < limite:
                continue
            achados = candidatos(arq, leitor(arq), costumes)
        except OSError:
            continue
        if not achados:
            continue
        linhas.append(f"## {caminho(arq)}")
        for a in achados[:8]:
            coberto = f" (já há costume: {', '.join(a['ja_ha_costume'])})" if a["ja_ha_costume"] else ""
            linhas.append(f"- l.{a['linha']} · {a['tipo']}{coberto}: {a['trecho']}")
            total += 1
        linhas.append("")
    linhas.append(f"Total: {total} trechos.")
    return "\n".join(linhas)


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "varrer":
        sys.stdout.reconfigure(encoding="utf-8")
        horas = 24.0
        if "--horas" in sys.argv:
            try:
                horas = float(sys.argv[sys.argv.index("--horas") + 1])
            except (IndexError, ValueError):
                pass
        print(varrer(horas))
        return
    try:  # o Claude Code manda UTF-8; no Windows o stdin do Python não é UTF-8 por padrão
        entrada = json.loads(sys.stdin.buffer.read().decode("utf-8", "replace"))
    except Exception:
        return
    if not isinstance(entrada, dict):
        return
    try:
        _limpar_estado_velho()
        texto = entregar(entrada)
    except Exception:
        return
    if texto:
        sys.stdout.reconfigure(encoding="utf-8")
        print(json.dumps({"hookSpecificOutput": {"hookEventName": entrada.get("hook_event_name"), "additionalContext": texto}}, ensure_ascii=False))


if __name__ == "__main__":
    main()
