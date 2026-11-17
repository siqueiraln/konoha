"""Trava de testes no PC do dono: teste, tipos, lint e navegador automático não rodam lá.

Gancho PreToolUse do Claude Code (Bash e PowerShell). Pedido do dono em 17/11/2026,
depois de um dia com ~600 rodadas na máquina dele (vitest, tsc, build, playwright):
"eu já tinha dito pra não rodar mais testes locais".

- No PC: NEGA vitest, jest, playwright, tsc, eslint, `next lint` e os atalhos
  `npm test`, `npm run test/lint/typecheck/check`. O motivo volta ao agente.
- Montar o site (`npm run build`, `next build`) e ligar o servidor (`next start`)
  PASSAM: o Tech Lead monta uma vez no fim da tarefa para a conferência ao vivo
  (`protocolos/provar.md`).
- Na máquina da nuvem (variável CLAUDE_CODE_REMOTE=true): não interfere.
- Só olha o comando que é EXECUTADO: procurar a palavra num arquivo (grep, cat,
  git log) passa.
  Texto entre aspas e corpo de heredoc (mensagem de commit, nota escrita em
  arquivo, script Python) não conta.
- Limite conhecido: um script (Python, Node) que chama vitest por dentro passa.
"""
from __future__ import annotations

import json
import os
import re
import sys

FERRAMENTAS = ("vitest", "jest", "playwright", "tsc", "eslint")

# Início de um comando: começo da linha, ou depois de ; & | ( ou de um prefixo que executa.
_INICIO = r"(?:^|[;&|(\n]\s*|\b(?:npx|bunx|pnpx)\s+(?:--?\S+\s+)*|\b(?:pnpm|yarn|npm)\s+(?:exec\s+)?(?:--?\S+\s+)*)"
_BIN = r"(?:[^\s;&|]*node_modules[\\/]\.bin[\\/])?"
PADROES = [
    re.compile(_INICIO + _BIN + r"(?:" + "|".join(FERRAMENTAS) + r")(?:\.cmd|\.exe)?(?=\s|$|[;&|)])", re.I),
    re.compile(r"\b(?:npm|pnpm|yarn|bun)\s+(?:run\s+)?(?:test|lint|typecheck|type-check|check)(?::\S*)?(?=\s|$|[;&|)])", re.I),
    re.compile(r"\bnext\s+lint\b", re.I),
]

MOTIVO = (
    "Barrado pela trava de testes: no PC do dono não roda teste, checagem de tipos, "
    "lint nem navegador automático (pedido do dono, 17/11/2026; protocolos/provar.md). "
    "A verificação automática do GitHub confere no PR, e na nuvem os testes afetados rodam. "
    "Montar o site uma vez no fim (npm run build + next start) é do Tech Lead e passa."
)


_HEREDOC = re.compile(r"<<-?\s*(['\"]?)(\w+)\1[^\n]*\n.*?\n\s*\2\b", re.S)
_ASPAS = re.compile(r"'[^']*'|\"(?:\\.|[^\"\\])*\"|@'.*?'@|@\".*?\"@", re.S)


def so_o_que_executa(comando: str) -> str:
    """Tira texto que não é executado pelo terminal: corpo de heredoc e trechos entre aspas."""
    sem_heredoc = _HEREDOC.sub(" ", comando)
    return _ASPAS.sub(" ", sem_heredoc)


def barrar(comando: str) -> bool:
    limpo = so_o_que_executa(comando)
    return any(p.search(limpo) for p in PADROES)


def decidir(entrada: dict, ambiente: dict | None = None) -> str | None:
    ambiente = os.environ if ambiente is None else ambiente
    if str(ambiente.get("CLAUDE_CODE_REMOTE", "")).lower() == "true":
        return None
    if entrada.get("tool_name") not in ("Bash", "PowerShell"):
        return None
    comando = (entrada.get("tool_input") or {}).get("command") or ""
    return "deny" if barrar(comando) else None


def main() -> None:
    try:
        entrada = json.load(sys.stdin)
    except Exception:
        return
    if decidir(entrada) == "deny":
        print(json.dumps({
            "hookSpecificOutput": {
                "hookEventName": "PreToolUse",
                "permissionDecision": "deny",
                "permissionDecisionReason": MOTIVO,
            }
        }, ensure_ascii=True))


if __name__ == "__main__":
    main()
