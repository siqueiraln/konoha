"""Testes da trava de testes no PC (sem-teste-local.py).

    python testar-sem-teste.py            casos fixos
    python testar-sem-teste.py --replay   também roda nas chamadas reais de hoje (todas as pastas)
"""
from __future__ import annotations

import glob
import importlib.util
import json
import os
import sys
import time
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8")
AQUI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("trava", os.path.join(AQUI, "sem-teste-local.py"))
trava = importlib.util.module_from_spec(spec)
spec.loader.exec_module(trava)

BARRA = [
    "npx vitest run --dir src --changed",
    "npx vitest run src/app/logistica/notas/NotasLogisticaClient.test.tsx",
    "cd C:/x && npx tsc --noEmit",
    "npx tsc --noEmit -p tsconfig.json 2>&1 | head -50",
    "npm test",
    "npm run test -- --run",
    "npm run lint",
    "npm run typecheck",
    "npx playwright test",
    "npx playwright screenshot http://localhost:3100 a.png",
    "node_modules/.bin/vitest run",
    "node_modules\\.bin\\tsc --noEmit",
    "pnpm vitest run",
    "npx next lint",
    "npx eslint src/app",
    "vitest run --dir src",
    "git stash && npx vitest run && git stash pop",
    "npx --yes tsc --noEmit",
]
PASSA = [
    "npm run build",
    "npx next build",
    "npx next start -p 3100",
    "npm run build && npx next start -p 3100",
    "git log --oneline -5",
    "grep -rn vitest package.json",
    "cat vitest.config.ts",
    "rg tsc docs/",
    "git commit -m 'remove vitest flag do teste'",
    "npm ci",
    "npm install",
    "ls node_modules/.bin",
    "Select-String -Path package.json -Pattern playwright",
    "echo 'rode npx vitest depois'",
    "git commit -m \"Fechamento: tsc 0; vitest ok; npx tsc --noEmit limpo\"",
    "cat >> andamento.md <<'EOF'\n- Linha de base: tsc 0; vitest 630 arquivos\n- `npx vitest run` ok\nEOF",
    "cd \"C:/Users/lucas/Projetos/salubi-hub\" && git status",
]
BARRA += [
    "cd \"C:/Users/lucas/Projetos/salubi-hub\" && npx vitest run --changed",
    "cat > nota.md <<'EOF'\ntexto\nEOF\nnpx tsc --noEmit",
]


def chamada(cmd: str) -> dict:
    return {"tool_name": "Bash", "tool_input": {"command": cmd}}


def casos() -> bool:
    ok = True
    for c in BARRA:
        if trava.decidir(chamada(c), {}) != "deny":
            print("FALHOU (devia barrar):", c); ok = False
    for c in PASSA:
        if trava.decidir(chamada(c), {}) is not None:
            print("FALHOU (devia passar):", c); ok = False
    if trava.decidir(chamada("npx vitest run"), {"CLAUDE_CODE_REMOTE": "true"}) is not None:
        print("FALHOU: na nuvem devia passar"); ok = False
    if trava.decidir({"tool_name": "Read", "tool_input": {"command": "npx vitest"}}, {}) is not None:
        print("FALHOU: outra ferramenta devia passar"); ok = False
    total = len(BARRA) + len(PASSA) + 2
    print(f"casos: {'todos passaram' if ok else 'FALHAS acima'} ({total})")
    return ok


def replay() -> None:
    inicio = time.mktime(time.strptime(time.strftime("%Y-%m-%d"), "%Y-%m-%d"))
    base = os.path.expanduser("~/.claude/projects")
    barrados, exemplos, total = Counter(), {}, 0
    for f in glob.glob(base + "/**/*.jsonl", recursive=True):
        try:
            if os.path.getmtime(f) < inicio:
                continue
        except OSError:
            continue
        for linha in open(f, encoding="utf-8", errors="ignore"):
            try:
                e = json.loads(linha)
            except Exception:
                continue
            for b in (e.get("message") or {}).get("content") or []:
                if isinstance(b, dict) and b.get("type") == "tool_use" and b.get("name") in ("Bash", "PowerShell"):
                    total += 1
                    cmd = (b.get("input") or {}).get("command") or ""
                    if trava.barrar(cmd):
                        chave = " ".join(cmd.split())[:70]
                        barrados[chave.split()[0] if chave else ""] += 1
                        exemplos.setdefault(chave, 0)
                        exemplos[chave] += 1
    print(f"replay de hoje: {total} comandos de terminal, {sum(barrados.values())} barrados")
    for c, n in sorted(exemplos.items(), key=lambda x: -x[1])[:40]:
        print(f"  {n:4} {c}")


if __name__ == "__main__":
    bom = casos()
    if "--replay" in sys.argv:
        replay()
    sys.exit(0 if bom else 1)
