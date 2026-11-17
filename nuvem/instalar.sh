#!/usr/bin/env bash
# Põe a Konoha dentro de uma máquina da nuvem do Claude Code (claude.ai/code).
#
# Por que existe: a nuvem NÃO lê ~/.claude/agents nem os ganchos de ~/.claude/settings.json.
# Ela só lê o que está na pasta do projeto (.claude/agents, .claude/settings.json) e o
# ~/.claude/CLAUDE.md. Então este script:
#   1. liga ~/.claude/empresa-agentes a esta pasta da Konoha (os agentes leem os protocolos por lá);
#   2. copia os agentes para <projeto>/.claude/agents, sem commit e escondidos do git;
#   3. acrescenta, só na cópia daquela máquina, a trava do banco e "agent": "tech-lead"
#      no <projeto>/.claude/settings.json, e esconde a mudança do git (skip-worktree);
#   4. copia o konoha.local.json do projeto, se vier em KONOHA_PROJETO_JSON.
# Nada é enviado: o repositório de quem é dono do projeto não muda.
#
# Uso:  bash instalar.sh <pasta do projeto>        (sem pasta: procura repositórios git em /home e /root)
set -euo pipefail

KONOHA="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
mkdir -p "$HOME/.claude"
ALVO="$HOME/.claude/empresa-agentes"
if [ -L "$ALVO" ] || [ ! -e "$ALVO" ]; then
  ln -sfn "$KONOHA" "$ALVO"
elif [ "$(cd "$ALVO" && pwd -P)" != "$(cd "$KONOHA" && pwd -P)" ]; then
  echo "konoha: $ALVO já existe e não é atalho para esta Konoha; não mexi"
fi

instalar_em() {
  local proj="$1"
  [ -d "$proj/.git" ] || { echo "konoha: $proj não é repositório git, pulei"; return 0; }
  mkdir -p "$proj/.claude/agents"
  cp "$KONOHA"/agentes/*.md "$proj/.claude/agents/"
  local exclude="$proj/.git/info/exclude"
  mkdir -p "$(dirname "$exclude")"
  for f in "$KONOHA"/agentes/*.md; do
    linha=".claude/agents/$(basename "$f")"
    grep -qxF "$linha" "$exclude" 2>/dev/null || echo "$linha" >> "$exclude"
  done
  if [ -n "${KONOHA_PROJETO_JSON:-}" ]; then
    printf '%s\n' "$KONOHA_PROJETO_JSON" > "$proj/.claude/konoha.local.json"
    grep -qxF ".claude/konoha.local.json" "$exclude" || echo ".claude/konoha.local.json" >> "$exclude"
  fi
  python3 - "$proj/.claude/settings.json" "$KONOHA" <<'PY'
import json, os, sys
caminho, konoha = sys.argv[1], sys.argv[2]
try:
    d = json.load(open(caminho, encoding="utf-8"))
except Exception:
    d = {}
d["agent"] = "tech-lead"
pre = d.setdefault("hooks", {}).setdefault("PreToolUse", [])
sys.path.insert(0, os.path.join(konoha, "hooks"))
from importlib.machinery import SourceFileLoader
trava = SourceFileLoader("trava", os.path.join(konoha, "hooks", "proteger-banco.py")).load_module()
cmd = f'python3 "{konoha}/hooks/proteger-banco.py"'
if not any(h.get("command") == cmd for g in pre for h in g.get("hooks", [])):
    pre.append({"matcher": trava.MATCHER, "hooks": [{"type": "command", "command": cmd, "timeout": 10}]})
json.dump(d, open(caminho, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
PY
  if git -C "$proj" ls-files --error-unmatch .claude/settings.json >/dev/null 2>&1; then
    git -C "$proj" update-index --skip-worktree .claude/settings.json
  else
    grep -qxF ".claude/settings.json" "$exclude" || echo ".claude/settings.json" >> "$exclude"
  fi
  echo "konoha: instalada em $proj"
}

if [ $# -ge 1 ]; then
  instalar_em "$1"
else
  achou=0
  while IFS= read -r g; do instalar_em "$(dirname "$g")"; achou=1; done \
    < <(find /home /root /workspace /workspaces -maxdepth 4 -name .git -type d 2>/dev/null | grep -v "$KONOHA")
  [ "$achou" = 1 ] || echo "konoha: nenhum repositório achado agora; a sessão roda este script no começo (ver CLAUDE.md)"
fi
