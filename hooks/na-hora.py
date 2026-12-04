"""O que o dono já decidiu chega na hora em que vale, sem depender de o agente lembrar de procurar.

Pesquisa `memoria-que-se-usa.md` (04/12/2026): o que fica guardado para "ler se precisar"
é ignorado perto de metade das vezes; um índice curto sempre carregado resolve; e a
memória da conversa principal não chega aos subagentes. Este gancho entrega o índice
no começo e os ponteiros de cada trabalho ao subagente que vai fazê-lo.

Gancho do Claude Code (e do Codex, que aceita o mesmo formato) para dois momentos:
- SessionStart (abrir, retomar, /clear, depois de resumir a conversa): entrega o índice
  do repositório privado do dono (`~/konoha-dono/LEIA-ME.md`), o caminho da página do
  projeto e o índice das pesquisas de método da Konoha (`pesquisa/LEIA-ME.md`).
- SubagentStart: entrega ao subagente os ponteiros do trabalho dele (PONTEIROS abaixo):
  ao designer, os veredictos de tela do dono para o projeto; a quem planeja ou propõe,
  o índice de pesquisas e o `jeito.md`. O matcher do settings.json limita a quem
  está em PONTEIROS (MATCHER abaixo).

O texto é escrito como fato ("os veredictos do dono estão em..."), nunca como ordem de
sistema: ordem fora de hora pode acionar a defesa contra invasão e o Claude passa a
mostrar o texto ao dono em vez de usá-lo (manual de ganchos, "Add context for Claude").
Nada do conteúdo do repositório do dono mora aqui: só caminhos. Sem a pasta
`~/konoha-dono`, o gancho entrega só o que é da Konoha. Qualquer erro vira silêncio.

O projeto é o nome da pasta principal do repositório git onde a conversa está (numa
pasta de trabalho separada, a do repositório principal): `~/noxapp` -> `noxapp`.
A pasta do dono pode ser trocada pela variável KONOHA_DONO (para teste).

Rodar à mão: echo '{"hook_event_name":"SessionStart","cwd":"."}' | python na-hora.py
"""

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import projeto  # noqa: E402

KONOHA = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PESQUISA = os.path.join(KONOHA, "pesquisa", "LEIA-ME.md")
TETO = 3500  # caracteres de cada índice entregue inteiro; o limite do Claude Code é 10.000 no total

# Quem recebe o quê ao começar. "jeito", "pesquisa", "veredictos", "pagina" são as chaves de ponteiros().
PONTEIROS = {
    "ux-ui-designer": ["veredictos", "jeito", "pesquisa"],
    "planejador": ["pesquisa", "jeito", "pagina"],
}
MATCHER = "^(" + "|".join(PONTEIROS) + ")$"


def pasta_dono() -> str:
    return os.environ.get("KONOHA_DONO") or os.path.join(os.path.expanduser("~"), "konoha-dono")


def caminho(p: str) -> str:
    return p.replace("\\", "/")


def ler(p: str) -> str:
    try:
        with open(p, encoding="utf-8") as f:
            texto = f.read().strip()
    except OSError:
        return ""
    if len(texto) > TETO:
        texto = texto[:TETO].rsplit("\n", 1)[0] + f"\n[... continua em {caminho(p)}]"
    return texto


def repo(cwd: str):
    """Nome da pasta principal do repositório git que contém `cwd`, ou None fora de repositório."""
    atual = os.path.abspath(cwd or ".")
    for _ in range(12):
        git = os.path.join(atual, ".git")
        if os.path.isdir(git):
            return os.path.basename(atual)
        if os.path.isfile(git):
            principal = projeto._pasta_principal(atual)
            return os.path.basename(principal or atual)
        pai = os.path.dirname(atual)
        if pai == atual:
            return None
        atual = pai
    return None


def ponteiros(cwd: str) -> dict:
    """Uma frase de fato por chave, só do que existe na pasta do dono (vazio sem ela)."""
    dono = pasta_dono()
    nome = repo(cwd)
    frases = {}
    if not os.path.isdir(dono):
        return frases
    jeito = os.path.join(dono, "jeito.md")
    if os.path.isfile(jeito):
        frases["jeito"] = f"O jeito do dono, que vale em todos os projetos, está em `{caminho(jeito)}`."
    if nome:
        pagina = os.path.join(dono, "projetos", nome + ".md")
        if os.path.isfile(pagina):
            frases["pagina"] = f"A página do dono para o projeto `{nome}` está em `{caminho(pagina)}`."
        vered = os.path.join(dono, "projetos", nome + "-veredictos-de-tela.md")
        if os.path.isfile(vered):
            frases["veredictos"] = (
                f"Os veredictos de tela do dono para o projeto `{nome}` estão em `{caminho(vered)}`: "
                "é com eles que a tela pronta é comparada, lado a lado."
            )
        else:
            frases["veredictos"] = (
                f"O dono ainda não tem veredicto de tela registrado para o projeto `{nome}` "
                f"(o arquivo seria `{caminho(vered)}`)."
            )
    else:  # conversa fora de repositório (a pasta de um bot): diz onde fica e quais projetos já têm
        pasta = os.path.join(dono, "projetos")
        try:
            nomes = sorted(os.listdir(pasta))
        except OSError:
            nomes = []
        sufixo = "-veredictos-de-tela.md"
        com_vered = [n[: -len(sufixo)] for n in nomes if n.endswith(sufixo)]
        com_pagina = [n[:-3] for n in nomes if n.endswith(".md") and not n.endswith(sufixo)]
        molde = caminho(os.path.join(pasta, "<repo>"))
        frases["pagina"] = (
            f"As páginas do dono ficam em `{molde}.md`, uma por projeto (`<repo>` é o nome do repositório); "
            f"hoje há: {', '.join(com_pagina) or 'nenhuma'}."
        )
        frases["veredictos"] = (
            f"Os veredictos de tela do dono ficam em `{molde}{sufixo}`, um arquivo por projeto, e é com eles que "
            f"a tela pronta é comparada, lado a lado; hoje há: {', '.join(com_vered) or 'nenhum'}."
        )
    return frases


def abertura(cwd: str) -> str:
    dono = pasta_dono()
    partes = []
    indice = ler(os.path.join(dono, "LEIA-ME.md"))
    if indice:
        partes.append(
            f"[Repositório privado do dono, `{caminho(dono)}`: índice entregue no começo da conversa]\n{indice}"
        )
        frases = ponteiros(cwd)
        extra = [frases[k] for k in ("jeito", "pagina") if k in frases]
        if extra:
            partes.append(" ".join(extra))
    pesquisa = ler(PESQUISA)
    if pesquisa:
        partes.append(f"[Pesquisas de método da Konoha, `{caminho(PESQUISA)}`]\n{pesquisa}")
    return "\n\n".join(partes)


def subagente(agente: str, cwd: str) -> str:
    chaves = PONTEIROS.get(agente)
    if not chaves:
        return ""
    frases = ponteiros(cwd)
    linhas = [frases[k] for k in chaves if k in frases and k != "pesquisa"]
    texto = "\n".join("- " + l for l in linhas)
    if "pesquisa" in chaves:  # o índice é curto: vai inteiro, para não depender de abrir mais um arquivo
        indice = ler(PESQUISA)
        if indice:
            texto += f"\n\n[Pesquisas de método da Konoha, `{caminho(PESQUISA)}`]\n{indice}"
    texto = texto.strip()
    return "[Entregue no começo deste trabalho]\n" + texto if texto else ""


def main():
    try:
        entrada = json.load(sys.stdin)
    except Exception:
        return
    if not isinstance(entrada, dict):
        return
    evento = entrada.get("hook_event_name")
    try:
        if evento == "SessionStart":
            texto = abertura(entrada.get("cwd", ""))
        elif evento == "SubagentStart":
            texto = subagente(entrada.get("agent_type", ""), entrada.get("cwd", ""))
        else:
            return
    except Exception:
        return
    if texto:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": evento, "additionalContext": texto}}))


if __name__ == "__main__":
    main()
