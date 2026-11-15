"""Testes do limpeza-git.py com repositórios de mentira. Rodar depois de qualquer mudança nele."""

import importlib.util
import os
import subprocess
import sys
import tempfile
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("limpeza", os.path.join(AQUI, "limpeza-git.py"))
L = importlib.util.module_from_spec(spec)
spec.loader.exec_module(L)


def g(pasta, *args):
    r = subprocess.run(["git", "-C", pasta, *args], capture_output=True, text=True)
    assert r.returncode == 0, (args, r.stderr)
    return r.stdout.strip()


def commit(pasta, arquivo, texto="x"):
    with open(os.path.join(pasta, arquivo), "w") as f:
        f.write(texto)
    g(pasta, "add", arquivo)
    g(pasta, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", arquivo)
    return g(pasta, "rev-parse", "HEAD")


base = tempfile.mkdtemp(prefix="konoha-limpeza-")
origem = os.path.join(base, "origem.git")
subprocess.run(["git", "init", "-q", "--bare", "-b", "main", origem], check=True)
repo = os.path.join(base, "repo")
subprocess.run(["git", "clone", "-q", origem, repo], check=True, capture_output=True)
g(repo, "checkout", "-q", "-b", "main")
commit(repo, "a.txt")
g(repo, "push", "-q", "origin", "main")

# 1. PR juntado (merge): branch com pasta de trabalho limpa, também no GitHub
wt1 = os.path.join(base, "wt-juntado")
g(repo, "worktree", "add", "-q", "-b", "feat/juntada", wt1)
ponta1 = commit(wt1, "b.txt")
g(wt1, "push", "-q", "origin", "feat/juntada")
g(repo, "merge", "-q", "--no-ff", "-m", "merge", "feat/juntada")
g(repo, "push", "-q", "origin", "main")

# 2. PR juntado mas a pasta tem arquivo novo não salvo: nada da branch sai
wt2 = os.path.join(base, "wt-suja")
g(repo, "worktree", "add", "-q", "-b", "feat/suja", wt2)
ponta2 = commit(wt2, "c.txt")
g(wt2, "push", "-q", "origin", "feat/suja")
g(repo, "merge", "-q", "--no-ff", "-m", "merge2", "feat/suja")
g(repo, "push", "-q", "origin", "main")
with open(os.path.join(wt2, "rascunho.txt"), "w") as f:
    f.write("trabalho não salvo")

# 3. PR juntado e depois ganhou commit novo: fica
wt3 = os.path.join(base, "wt-continuou")
g(repo, "worktree", "add", "-q", "-b", "feat/continuou", wt3)
ponta3_juntada = commit(wt3, "d.txt")
commit(wt3, "e.txt")

# 4. Branch nova, recém-criada da principal, sem commit: fica
g(repo, "branch", "feat/nova")

# 5. Trabalho em andamento sem PR: fica
wt5 = os.path.join(base, "wt-andando")
g(repo, "worktree", "add", "-q", "-b", "feat/andando", wt5)
commit(wt5, "f.txt")

# 6. Branch no GitHub de outra pessoa, juntada, sem PR seu: fica
g(repo, "push", "-q", "origin", "main:outra/pessoa")

# 7. PR juntado mas é a pasta onde a conversa está: a pasta fica
wt7 = os.path.join(base, "wt-da-conversa")
g(repo, "worktree", "add", "-q", "-b", "feat/conversa", wt7)
ponta7 = commit(wt7, "g.txt")

# 8. PR fechado sem juntar (refeito noutro PR): pasta limpa, branch local e do GitHub saem
wt8 = os.path.join(base, "wt-fechada")
g(repo, "worktree", "add", "-q", "-b", "feat/fechada", wt8)
ponta8 = commit(wt8, "h.txt")
g(wt8, "push", "-q", "origin", "feat/fechada")

# 9. Fatia sem PR, já toda na principal, pasta parada há 2 dias: pasta, branch e GitHub saem
wt9 = os.path.join(base, "wt-fatia-velha")
g(repo, "worktree", "add", "-q", "-b", "feat/fatia-velha", wt9)
commit(wt9, "i.txt")
g(wt9, "push", "-q", "origin", "feat/fatia-velha")
g(repo, "merge", "-q", "--no-ff", "-m", "merge9", "feat/fatia-velha")
g(repo, "push", "-q", "origin", "main")
antes = time.time() - 2 * 86400
os.utime(wt9, (antes, antes))

# 10. Fatia sem PR, já na principal, mas pasta mexida agora: fica
wt10 = os.path.join(base, "wt-fatia-nova")
g(repo, "worktree", "add", "-q", "-b", "feat/fatia-nova", wt10)
commit(wt10, "j.txt")
g(repo, "merge", "-q", "--no-ff", "-m", "merge10", "feat/fatia-nova")
g(repo, "push", "-q", "origin", "main")

# 11. Fatia parada, mas com commit que NÃO está na principal: fica
wt11 = os.path.join(base, "wt-fatia-pendente")
g(repo, "worktree", "add", "-q", "-b", "feat/fatia-pendente", wt11)
commit(wt11, "k.txt")
os.utime(wt11, (antes, antes))

# 12. PR juntado, pasta só com um deno.lock solto (sobra de ferramenta): sai
wt12 = os.path.join(base, "wt-sobra")
g(repo, "worktree", "add", "-q", "-b", "feat/sobra", wt12)
ponta12 = commit(wt12, "l.txt")
g(repo, "merge", "-q", "--no-ff", "-m", "merge12", "feat/sobra")
g(repo, "push", "-q", "origin", "main")
with open(os.path.join(wt12, "deno.lock"), "w") as f:
    f.write("{}")

g(repo, "fetch", "-q", "--prune", "origin")
juntados = {"feat/sobra": ponta12, "feat/juntada": ponta1, "feat/suja": ponta2, "feat/continuou": ponta3_juntada, "feat/conversa": ponta7}
fechados = {"feat/fechada": ponta8}
acoes = L.planejar(repo, wt7, juntados, fechados)
alvos = {(t, os.path.normcase(a) if t == "pasta" else a) for t, a, _ in acoes}

falhas = []


def caso(nome, cond):
    print(("ok   " if cond else "FALHA") + " " + nome)
    if not cond:
        falhas.append(nome)


nc = os.path.normcase
caso("PR juntado: apaga a pasta", ("pasta", nc(wt1)) in alvos)
caso("PR juntado: apaga a branch local", ("branch", "feat/juntada") in alvos)
caso("PR juntado: apaga a branch no GitHub", ("github", "feat/juntada") in alvos)
caso("pasta com arquivo não salvo: fica, e a branch dela também", ("pasta", nc(wt2)) not in alvos and ("branch", "feat/suja") not in alvos)
caso("branch no GitHub da pasta suja pode sair (o conteúdo já está na principal)", ("github", "feat/suja") in alvos)
caso("PR juntado que ganhou commit novo: fica", not any(a == "feat/continuou" or a == nc(wt3) for _, a in alvos))
caso("branch recém-criada da principal: fica", ("branch", "feat/nova") not in alvos)
caso("trabalho sem PR: fica", not any(a in ("feat/andando", nc(wt5)) for _, a in alvos))
caso("branch de outra pessoa no GitHub: fica", ("github", "outra/pessoa") not in alvos)
caso("pasta onde a conversa está: fica", ("pasta", nc(wt7)) not in alvos and ("branch", "feat/conversa") not in alvos)
caso("pasta principal nunca", ("pasta", nc(repo)) not in alvos)
caso("PR fechado sem juntar: apaga pasta, branch local e GitHub",
     ("pasta", nc(wt8)) in alvos and ("branch", "feat/fechada") in alvos and ("github", "feat/fechada") in alvos)
caso("fatia já na principal, parada: apaga pasta, branch local e GitHub",
     ("pasta", nc(wt9)) in alvos and ("branch", "feat/fatia-velha") in alvos and ("github", "feat/fatia-velha") in alvos)
caso("fatia já na principal, mexida agora: fica", not any(a in ("feat/fatia-nova", nc(wt10)) for _, a in alvos))
caso("fatia parada com commit fora da principal: fica", not any(a in ("feat/fatia-pendente", nc(wt11)) for _, a in alvos))

feitas = L.executar(repo, acoes)
caso("executa tudo o que planejou", len(feitas) == len(acoes))
caso("pasta apagada de verdade", not os.path.exists(wt1) and not os.path.exists(wt8) and not os.path.exists(wt9))
caso("fatia pendente continua lá", os.path.exists(os.path.join(wt11, "k.txt")))
caso("pasta só com deno.lock solto: saiu", not os.path.exists(wt12))
caso("trabalho não salvo continua lá", os.path.exists(os.path.join(wt2, "rascunho.txt")))


# --- Pasta principal em dia com o GitHub ---
origem2 = os.path.join(base, "origem2.git")
subprocess.run(["git", "init", "-q", "--bare", "-b", "main", origem2], check=True)
semente = os.path.join(base, "semente")
subprocess.run(["git", "clone", "-q", origem2, semente], check=True, capture_output=True)
g(semente, "checkout", "-q", "-b", "main")
with open(os.path.join(semente, ".gitignore"), "w") as f:
    f.write("ignorado.txt" + chr(10))
g(semente, "add", ".gitignore")
commit(semente, "manual.txt", "velho")
commit(semente, "outro.txt", "igual")
g(semente, "push", "-q", "origin", "main")
velha = g(semente, "rev-parse", "HEAD")
commit(semente, "manual.txt", "novo")
commit(semente, "chegou.txt", "do github")
with open(os.path.join(semente, "ignorado.txt"), "w") as f:
    f.write("do github")
g(semente, "add", "-f", "ignorado.txt")
g(semente, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "ignorado")
g(semente, "push", "-q", "origin", "main")
nova = g(semente, "rev-parse", "HEAD")


def atrasada(nome):
    """Uma pasta principal parada no ponto velho, com o GitHub já no ponto novo."""
    pasta = os.path.join(base, nome)
    subprocess.run(["git", "clone", "-q", origem2, pasta], check=True, capture_output=True)
    g(pasta, "reset", "-q", "--hard", velha)
    return pasta


def escreve(pasta, arquivo, texto):
    with open(os.path.join(pasta, arquivo), "w") as f:
        f.write(texto)


def le(pasta, arquivo):
    with open(os.path.join(pasta, arquivo)) as f:
        return f.read()


p = atrasada("p-limpa")
sit, _ = L.atualizar_principal(p, simular=True)
caso("atualizar, simulação: diz que avançaria e não mexe", sit == "atualizaria" and g(p, "rev-parse", "HEAD") == velha)
sit, _ = L.atualizar_principal(p)
caso("atualizar, pasta atrasada e limpa: avança até o GitHub", sit == "atualizada" and g(p, "rev-parse", "HEAD") == nova and le(p, "manual.txt") == "novo")
caso("atualizar, pasta já igual: em dia", L.atualizar_principal(p)[0] == "em dia")

p = atrasada("p-mudanca-ao-lado")
escreve(p, "outro.txt", "meu")
escreve(p, "rascunho.txt", "solto")
sit, _ = L.atualizar_principal(p)
caso("atualizar, mudança local em arquivo que o GitHub não tocou: avança e a mudança fica",
     sit == "atualizada" and g(p, "rev-parse", "HEAD") == nova and le(p, "outro.txt") == "meu" and le(p, "rascunho.txt") == "solto")

p = atrasada("p-choque")
escreve(p, "manual.txt", "meu")
sit, _ = L.atualizar_principal(p)
caso("atualizar, mudança local em arquivo que o GitHub mudou: não mexe",
     sit == "parada" and g(p, "rev-parse", "HEAD") == velha and le(p, "manual.txt") == "meu")

p = atrasada("p-preparado")
escreve(p, "manual.txt", "meu")
g(p, "add", "manual.txt")
sit, _ = L.atualizar_principal(p)
caso("atualizar, mudança preparada (git add) em arquivo que o GitHub mudou: não mexe",
     sit == "parada" and g(p, "rev-parse", "HEAD") == velha and le(p, "manual.txt") == "meu")

p = atrasada("p-solto")
escreve(p, "chegou.txt", "meu")
sit, _ = L.atualizar_principal(p)
caso("atualizar, arquivo solto no lugar de um que o GitHub acrescenta: não mexe",
     sit == "parada" and g(p, "rev-parse", "HEAD") == velha and le(p, "chegou.txt") == "meu")

p = atrasada("p-ignorado")
escreve(p, "ignorado.txt", "meu")
sit, _ = L.atualizar_principal(p)
caso("atualizar, arquivo ignorado no lugar de um que o GitHub acrescenta: não mexe (o git sobrescreveria)",
     sit == "parada" and g(p, "rev-parse", "HEAD") == velha and le(p, "ignorado.txt") == "meu")

p = atrasada("p-commit-local")
local = commit(p, "so-aqui.txt")
sit, _ = L.atualizar_principal(p)
caso("atualizar, commit local que o GitHub não tem: não mexe", sit == "parada" and g(p, "rev-parse", "HEAD") == local)

p = atrasada("p-outra-branch")
g(p, "checkout", "-q", "-b", "tarefa")
sit, _ = L.atualizar_principal(p)
caso("atualizar, pasta principal em outra branch: não mexe", sit == "parada" and g(p, "rev-parse", "HEAD") == velha)

p = atrasada("p-pelo-limpar")
L.ESTADO = os.path.join(base, "estado")
L.prs_seus = lambda pasta, estado: {}
L.limpar(p)
caso("atualizar roda dentro da limpeza e deixa registro",
     g(p, "rev-parse", "HEAD") == nova and "ok  atualizar" in open(os.path.join(L.ESTADO, "limpeza-git.log"), encoding="utf-8").read())

print(f"\n{'TODOS PASSARAM' if not falhas else str(len(falhas)) + ' FALHARAM'}")
sys.exit(1 if falhas else 0)
