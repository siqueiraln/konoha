"""Limpeza do que já foi juntado: pastas de trabalho, branches locais e do GitHub.

Pedido do dono: PR juntado não deixa lixo para trás. Só apaga o que tem certeza
de estar na versão principal e sem trabalho pendente:

- **Branch de PR juntado seu** (gh pr list --state merged --author @me), cuja
  ponta é exatamente a que foi juntada: apaga a pasta de trabalho dela (se
  estiver limpa), a branch local e a branch no GitHub.
- **Branch de PR seu fechado sem juntar** (--state closed), ponta igual à do
  PR: o trabalho foi refeito noutro PR ou desistido. Apaga pasta limpa, branch
  local e branch no GitHub. (Em 01/10/2026 seis PRs do Chat foram fechados e
  refeitos num só; as seis pastas ficaram.)
- **Pasta de trabalho de fatia já na principal** (branch sem PR, conteúdo
  todo contido em origin/main, pasta parada há mais de 1 dia): apaga a pasta,
  a branch local e, se a branch estiver no GitHub com a mesma ponta, a do
  GitHub. Fatia que acabou de ser criada da principal fica.
- **Branch local antiga já contida na principal** (sem pasta, ponta mais velha
  que 7 dias): apaga só a local. Branch recém-criada da principal fica.
- **Pasta de trabalho sem branch** (detached) limpa, contida na principal e
  parada há mais de 1 dia: apaga a pasta.
- Nunca: a pasta principal, a pasta onde a conversa está, pasta com qualquer
  arquivo alterado ou novo (fora sobras de ferramenta: deno.lock, supabase/.temp), branch com commit que não está na principal (fora
  PR seu juntado ou fechado), branch de outra pessoa no GitHub.

Antes de limpar, **põe a pasta principal em dia com o GitHub** (em 15/11/2026 a
do CRM estava 1.588 mudanças atrás e a designer lia um manual de estilo velho,
porque os agentes trabalham em pastas separadas e ninguém atualiza a principal).
Só avança, nunca junta nem descarta: a pasta tem de estar na `main`, sem commit
que o GitHub não tenha, e nenhum arquivo que a atualização traz ou muda pode
ter versão local (alterado, solto ou ignorado pelo git). Fora disso não mexe
e anota o motivo no registro.

Modos:
    python limpeza-git.py [--simular]   na pasta do projeto: atualiza e limpa agora e conta o que fez
    (gancho SessionStart)               lança a limpeza em segundo plano e volta na hora;
                                        só em projetos com `.claude/konoha.local.json`
Registro em ~/.claude/empresa-agentes-estado/limpeza-git.log.
Depois de qualquer mudança, rode `python testar-limpeza.py`.
"""

import json
import os
import subprocess
import sys
import time
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import projeto  # noqa: E402

ESTADO = os.environ.get("KONOHA_ESTADO") or os.path.join(os.path.expanduser("~"), ".claude", "empresa-agentes-estado")
DIAS_BRANCH_ANTIGA = 7
# Windows: sem isto, cada git/gh chamado em segundo plano abre uma janela de terminal por um instante.
SEM_JANELA = 0x08000000 if os.name == "nt" else 0  # CREATE_NO_WINDOW
HORAS_PASTA_PARADA = 24


def git(pasta, *args, timeout=30):
    r = subprocess.run(["git", "-C", pasta, *args], capture_output=True, text=True, encoding="utf-8",
                       errors="ignore", timeout=timeout, stdin=subprocess.DEVNULL, creationflags=SEM_JANELA)
    return r.returncode, r.stdout.strip()


def registrar(texto):
    try:
        os.makedirs(ESTADO, exist_ok=True)
        with open(os.path.join(ESTADO, "limpeza-git.log"), "a", encoding="utf-8") as f:
            f.write(f"{datetime.now().isoformat(timespec='seconds')} {texto}\n")
    except Exception:
        pass


def prs_seus(pasta, estado):
    """{branch: ponta} dos seus PRs no estado dado ("merged" ou "closed"); {} se o gh não responder."""
    try:
        r = subprocess.run(["gh", "pr", "list", "--state", estado, "--author", "@me", "--limit", "200",
                            "--json", "headRefName,headRefOid"], cwd=pasta, capture_output=True, text=True,
                           encoding="utf-8", timeout=30, stdin=subprocess.DEVNULL, creationflags=SEM_JANELA)
        return {p["headRefName"]: p["headRefOid"] for p in json.loads(r.stdout or "[]")}
    except Exception:
        return {}


def prs_juntados(pasta):
    return prs_seus(pasta, "merged")


def prs_fechados(pasta):
    """PRs seus fechados sem juntar (o gh separa 'closed' de 'merged')."""
    return prs_seus(pasta, "closed")


def pastas_de_trabalho(pasta):
    _, saida = git(pasta, "worktree", "list", "--porcelain")
    itens, atual = [], {}
    for linha in saida.splitlines() + [""]:
        if not linha.strip():
            if atual:
                itens.append(atual)
            atual = {}
        elif linha.startswith("worktree "):
            atual["caminho"] = linha[9:]
        elif linha.startswith("HEAD "):
            atual["ponta"] = linha[5:]
        elif linha.startswith("branch refs/heads/"):
            atual["branch"] = linha[18:]
    return itens


def contida_na_principal(pasta, ponta):
    return git(pasta, "merge-base", "--is-ancestor", ponta, "origin/main")[0] == 0


# Sobras de ferramenta que aparecem sozinhas depois de rodar testes/CLI e não são trabalho de ninguém.
SOBRAS = ("deno.lock", "supabase/functions/deno.lock", "supabase/.temp/")


def e_sobra(linha):
    caminho = linha[3:].strip().strip('"')
    return any(caminho == s or caminho.startswith(s) for s in SOBRAS)


def limpa(caminho):
    """Sem arquivo alterado ou novo, fora as sobras de ferramenta (em 10/10/2026, 9 das 16 pastas que
    sobraram no CRM estavam "sujas" só por um deno.lock)."""
    cod, saida = git(caminho, "status", "--porcelain")
    return cod == 0 and all(e_sobra(l) for l in saida.splitlines())


def mesma_pasta(a, b):
    return os.path.normcase(os.path.abspath(a)).rstrip("\\/") == os.path.normcase(os.path.abspath(b)).rstrip("\\/")


def dentro(filho, pai):
    f, p = os.path.normcase(os.path.abspath(filho)), os.path.normcase(os.path.abspath(pai))
    return f == p or f.startswith(p.rstrip("\\/") + os.sep)


PR_JUNTADO = "PR juntado"
PR_FECHADO = "PR fechado sem juntar"
FATIA = "fatia já na principal"
FORCAR = (PR_JUNTADO, PR_FECHADO)  # a branch pode ter commit fora da principal; o PR é a prova de que acabou


def parada(caminho, agora):
    try:
        return (agora - os.path.getmtime(caminho)) / 3600 > HORAS_PASTA_PARADA
    except OSError:
        return False


def planejar(pasta, cwd, juntados, fechados=None):
    """Lista de ações [(tipo, alvo, motivo)] sem executar nada."""
    fechados = fechados or {}
    acoes = []
    fatias = set()  # branches cuja pasta sai por ser fatia já na principal
    pastas = pastas_de_trabalho(pasta)
    if not pastas:
        return acoes
    principal = pastas[0]["caminho"]
    em_uso = {}
    for p in pastas:
        if p.get("branch"):
            em_uso[p["branch"]] = p
    agora = time.time()

    for p in pastas[1:]:
        caminho, branch, ponta = p["caminho"], p.get("branch"), p.get("ponta", "")
        if mesma_pasta(caminho, principal) or dentro(cwd, caminho) or not os.path.isdir(caminho):
            continue
        if not limpa(caminho):
            continue
        if branch and juntados.get(branch) == ponta:
            acoes.append(("pasta", caminho, f"{PR_JUNTADO} ({branch})"))
        elif branch and fechados.get(branch) == ponta:
            acoes.append(("pasta", caminho, f"{PR_FECHADO} ({branch})"))
        elif branch and branch not in ("main", "master") and contida_na_principal(pasta, ponta) and parada(caminho, agora):
            acoes.append(("pasta", caminho, f"{FATIA} ({branch})"))
            fatias.add(branch)
        elif not branch and contida_na_principal(pasta, ponta) and parada(caminho, agora):
            acoes.append(("pasta", caminho, "sem branch, já contida na principal"))

    removidas = {a[1] for a in acoes if a[0] == "pasta"}
    _, saida = git(pasta, "for-each-ref", "--format=%(refname:short) %(objectname) %(committerdate:unix)", "refs/heads")
    for linha in saida.splitlines():
        nome, ponta, data = (linha.split(" ") + ["", "", "0"])[:3]
        if nome in ("main", "master"):
            continue
        uso = em_uso.get(nome)
        if uso and uso["caminho"] not in removidas:
            continue  # aberta numa pasta que fica
        if juntados.get(nome) == ponta:
            acoes.append(("branch", nome, PR_JUNTADO))
        elif fechados.get(nome) == ponta:
            acoes.append(("branch", nome, PR_FECHADO))
        elif nome in fatias:
            acoes.append(("branch", nome, FATIA))
        elif contida_na_principal(pasta, ponta) and agora - int(data or 0) > DIAS_BRANCH_ANTIGA * 86400:
            acoes.append(("branch", nome, "antiga e já contida na principal"))

    _, saida = git(pasta, "for-each-ref", "--format=%(refname:short) %(objectname)", "refs/remotes/origin")
    for linha in saida.splitlines():
        nome, ponta = (linha.split(" ") + [""])[:2]
        curto = nome[len("origin/"):] if nome.startswith("origin/") else nome
        if curto in ("HEAD", "main", "master", "origin"):
            continue
        if juntados.get(curto) == ponta:
            acoes.append(("github", curto, PR_JUNTADO))
        elif fechados.get(curto) == ponta:
            acoes.append(("github", curto, PR_FECHADO))
        elif curto in fatias and contida_na_principal(pasta, ponta):
            acoes.append(("github", curto, FATIA))
    return acoes


def executar(pasta, acoes):
    feitas = []
    for tipo, alvo, motivo in acoes:
        if tipo == "pasta":
            # confere de novo na hora: só sobras de ferramenta dentro; o --force é para o git aceitar apagá-las
            cod, _ = (git(pasta, "worktree", "remove", "--force", alvo) if limpa(alvo) else (1, "pasta mudou"))
        elif tipo == "branch":
            # `-d` compara com a main LOCAL, que costuma estar atrasada (351 commits em 10/10/2026) e recusa.
            # A prova de que acabou é estar em origin/main: confere de novo na hora e apaga com -D.
            _, ponta = git(pasta, "rev-parse", "--verify", f"refs/heads/{alvo}")
            seguro = motivo in FORCAR or (ponta and contida_na_principal(pasta, ponta))
            cod, _ = git(pasta, "branch", "-D", alvo) if seguro else (1, "branch mudou")
        else:
            cod, _ = git(pasta, "push", "origin", "--delete", alvo, timeout=60)
        registrar(f"{'ok ' if cod == 0 else 'ERRO'} {tipo} {alvo} ({motivo})")
        if cod == 0:
            feitas.append((tipo, alvo, motivo))
    git(pasta, "worktree", "prune")
    return feitas


def caminhos(pasta, *args):
    """Lista de caminhos de um comando git, sem aspas nem escape (nomes com acento ou espaço)."""
    _, saida = git(pasta, "-c", "core.quotepath=false", *args, "-z", timeout=60)
    return [c for c in saida.split("\0") if c]


def atualizar_principal(principal, simular=False):
    """Avança a pasta principal até origin/main. Devolve (situação, texto); situação é
    "em dia", "atualizada", "atualizaria" ou "parada". Nunca junta, guarda nem descarta nada."""
    _, branch = git(principal, "branch", "--show-current")
    if branch != "main":
        return "parada", f"a pasta principal está em '{branch or 'sem branch'}', não na main"
    cod, alvo = git(principal, "rev-parse", "--verify", "-q", "origin/main")
    if cod != 0:
        return "parada", "não achei a main do GitHub"
    _, ponta = git(principal, "rev-parse", "HEAD")
    if ponta == alvo:
        return "em dia", "a pasta principal já está igual ao GitHub"
    if not contida_na_principal(principal, ponta):
        return "parada", "a pasta principal tem commit que o GitHub não tem"
    _, comum = git(principal, "rev-parse", "--path-format=absolute", "--git-dir")
    if any(os.path.exists(os.path.join(comum, m)) for m in ("MERGE_HEAD", "rebase-merge", "rebase-apply", "CHERRY_PICK_HEAD")):
        return "parada", "há uma operação do git pela metade na pasta principal"
    _, atras = git(principal, "rev-list", "--count", "HEAD..origin/main")
    mexidos = set(caminhos(principal, "diff", "--name-only", "--no-renames", "HEAD", "origin/main"))
    locais = set(caminhos(principal, "diff", "--name-only", "HEAD"))  # alterado aqui, preparado ou não
    choque = sorted(mexidos & locais)
    if choque:
        return "parada", f"{len(choque)} arquivo(s) alterado(s) aqui que o GitHub também mudou (ex.: {choque[0]})"
    # Arquivo que o GitHub acrescenta e já existe no disco: o git recusa se for solto, mas SOBRESCREVE se for ignorado.
    novos = caminhos(principal, "diff", "--name-only", "--no-renames", "--diff-filter=A", "HEAD", "origin/main")
    no_disco = sorted(c for c in novos if os.path.lexists(os.path.join(principal, c)))
    if no_disco:
        return "parada", f"{len(no_disco)} arquivo(s) local(is) no lugar de arquivo que o GitHub acrescenta (ex.: {no_disco[0]})"
    if simular:
        return "atualizaria", f"a pasta principal avançaria {atras} mudança(s) até o GitHub"
    cod, _ = git(principal, "merge", "--ff-only", "origin/main", timeout=300)
    if cod != 0:
        return "parada", "o git recusou avançar a pasta principal"
    return "atualizada", f"a pasta principal avançou {atras} mudança(s) até o GitHub"


def limpar(cwd, simular=False):
    cod, pasta = git(cwd, "rev-parse", "--show-toplevel")
    if cod != 0:
        return []
    _, comum = git(cwd, "rev-parse", "--path-format=absolute", "--git-common-dir")
    principal = os.path.dirname(comum) if comum else pasta
    git(principal, "fetch", "--prune", "origin", timeout=60)
    try:
        situacao, texto = atualizar_principal(principal, simular)
    except Exception as erro:
        situacao, texto = "parada", f"erro ao atualizar a pasta principal: {type(erro).__name__}: {erro}"
    if situacao != "em dia" and not simular:
        registrar(f"{'ok ' if situacao == 'atualizada' else 'NÃO'} atualizar {principal} ({texto})")
    limpar.atualizacao = texto
    acoes = planejar(principal, cwd, prs_juntados(principal), prs_fechados(principal))
    return acoes if simular else executar(principal, acoes)


def resumo(acoes):
    conta = {t: sum(1 for a in acoes if a[0] == t) for t in ("pasta", "branch", "github")}
    return f"{conta['pasta']} pastas de trabalho, {conta['branch']} branches locais, {conta['github']} branches no GitHub"


def main():
    if "--segundo-plano" in sys.argv:
        cwd = sys.argv[sys.argv.index("--segundo-plano") + 1]
        try:
            feitas = limpar(cwd)
            registrar(f"fim ({cwd}): {resumo(feitas)}")
        except Exception as erro:
            registrar(f"ERRO geral: {type(erro).__name__}: {erro}")
        return
    if sys.stdin.isatty() or "--simular" in sys.argv or "--agora" in sys.argv:
        simular = "--simular" in sys.argv
        acoes = limpar(os.getcwd(), simular=simular)
        for tipo, alvo, motivo in acoes:
            print(f"{'apagaria' if simular else 'apagado'}: {tipo} {alvo} ({motivo})")
        print(("Simulação: " if simular else "Limpo: ") + resumo(acoes))
        print("Pasta principal: " + getattr(limpar, "atualizacao", "não é um repositório git"))
        return
    try:  # gancho SessionStart: lança em segundo plano e volta na hora
        entrada = json.load(sys.stdin)
        cwd = entrada.get("cwd", "")
        if not isinstance(entrada, dict) or not projeto.config(cwd):
            return
        flags = SEM_JANELA | 0x00000200 if os.name == "nt" else 0  # CREATE_NO_WINDOW | NEW_PROCESS_GROUP
        subprocess.Popen([sys.executable, os.path.abspath(__file__), "--segundo-plano", cwd],
                         stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                         creationflags=flags, close_fds=True)
    except Exception:
        return


if __name__ == "__main__":
    main()
