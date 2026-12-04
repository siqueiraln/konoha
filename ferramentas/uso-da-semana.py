"""Quanto cada conta do Claude usou desde o último sábado às 19h (Brasília), e quanto disso foi prova.

Para que serve: o teto de provas da semana (o número mora no jeito do dono, `~/konoha-dono/jeito.md`)
só pode ser cumprido se alguém mede. Passou do teto, é freio (protocolos/comunicacao.md, seção 1).

O que mede: o "peso" de uso de cada conversa, somando os tokens de cada resposta pelo
preço relativo (entrada 1; escrita de cache 1,25; leitura de cache 0,1; saída 5).
Não é a porcentagem do painel do Claude: serve para comparar partes da mesma semana.

O que é prova é ESTIMATIVA por palavras-chave, com as regras da medição de 04/12:
subagente revisor; designer conferindo tela pronta; ajudante cuja descrição fala em
provar, testar, verificar, conferir, prints, placar ou frases; conversa cuja tarefa é
check vermelho, frases novas, QA visual ou bancada de testes. Prova feita dentro de uma
conversa de obra não entra (o número é um piso).

Imprime só números agregados por conta. Nunca imprime texto de conversa.

Uso:
    python uso-da-semana.py                 # mede
    python uso-da-semana.py --teto 15       # e diz se a prova passou de 15% de alguma conta
    python uso-da-semana.py --raiz <pasta>  # outra pasta de conversas (padrão: ~/.claude/projects)

Lê, sem gravar nada: as conversas do Claude Code (.jsonl) e o banco de sessões do Orca
(para saber de que conta é cada conversa; sem ele, tudo cai em "sem-conta").
"""
import argparse
import datetime as dt
import glob
import json
import os
import re
import sqlite3
import sys
import unicodedata
from collections import defaultdict

# Mesmas regras da medição de 04/12 (testes-custo/medicao-semana-2026-12-04.md).
CONVERSA_DE_PROVA = re.compile(
    r"ci failed|ci falhou|teste quebrou|check_run|checks? (vermelho|falh)"
    r"|frases novas|frases que ninguem|teste da ia "
    r"|qa|qa/|playwright|verificacao visual"
    r"|montar e provar|preparar e testar|bancada de testes"
)
SUBAGENTE_DE_PROVA = re.compile(
    r"prova|provar|testar|teste|bancada|conferir|verificar|verifica|qa|qa/|playwright|prints|placar|frases"
)
DESIGNER_CONFERE = re.compile(r"verific|conferi|prints|tela pronta|telas prontas|acabamento|conferencia")


def normalizar(s):
    s = s or ""
    try:
        s = s.encode("cp1252").decode("utf-8")  # conserta acento quebrado
    except Exception:
        pass
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()


def desde_sabado_19h(agora=None):
    """Último sábado 19h em Brasília (UTC-3), em UTC, no formato dos registros."""
    agora = agora or dt.datetime.now(dt.timezone.utc)
    brasilia = agora - dt.timedelta(hours=3)
    dias = (brasilia.weekday() - 5) % 7  # sábado = 5
    sab = (brasilia - dt.timedelta(days=dias)).replace(hour=19, minute=0, second=0, microsecond=0)
    if sab > brasilia:
        sab -= dt.timedelta(days=7)
    inicio_utc = sab + dt.timedelta(hours=3)
    return inicio_utc, inicio_utc.strftime("%Y-%m-%dT%H:%M:%S")


def mapa_de_contas():
    """sessão -> 8 primeiros caracteres da conta (perfil do Orca), lido do banco do Orca."""
    caminho = os.path.join(os.environ.get("APPDATA", ""), "orca", "agent-session-domain.db")
    mapa = {}
    if not os.path.exists(caminho):
        return mapa
    try:
        con = sqlite3.connect("file:" + caminho.replace("\\", "/") + "?mode=ro", uri=True)
        for sid, rj in con.execute("select session_id, record_json from agent_session_records"):
            try:
                d = json.loads(rj)
            except Exception:
                continue
            if d.get("provider") != "claude":
                continue
            contas = set(re.findall(r'"accountId":"([0-9a-f-]{36})"', rj))
            contas |= set(re.findall(r"claude-profiles[\\/]+([0-9a-f-]{36})", rj))
            conta = sorted(contas)[0][:8] if contas else "padrao"
            for elo in d.get("providerHandleChain") or []:
                h = (elo.get("handle") or {}).get("sessionId")
                if h:
                    mapa[h] = conta
            mapa[sid] = conta
    except Exception:
        pass
    return mapa


def texto(conteudo):
    if isinstance(conteudo, str):
        return conteudo
    if isinstance(conteudo, list):
        return " ".join(p.get("text", "") for p in conteudo if isinstance(p, dict) and p.get("type") == "text")
    return ""


def ler_conversa(arquivo, desde):
    """Devolve (peso desde o sábado, trecho da tarefa normalizado). O trecho não sai daqui."""
    peso = 0.0
    tarefa = None
    with open(arquivo, encoding="utf-8", errors="ignore") as fh:
        for linha in fh:
            try:
                d = json.loads(linha)
            except Exception:
                continue
            tipo = d.get("type")
            if tipo == "user" and tarefa is None:
                c = (d.get("message") or {}).get("content")
                eh_resultado = isinstance(c, list) and any(
                    isinstance(p, dict) and p.get("type") == "tool_result" for p in c
                )
                if not eh_resultado:
                    t = normalizar(texto(c))
                    if t:
                        i = t.find("=== task ===")
                        tarefa = t[i + 12 : i + 1500] if i >= 0 else t[:1500]
            if tipo == "assistant" and d.get("timestamp", "") >= desde:
                u = (d.get("message") or {}).get("usage") or {}
                peso += (
                    u.get("input_tokens", 0)
                    + 1.25 * u.get("cache_creation_input_tokens", 0)
                    + 0.1 * u.get("cache_read_input_tokens", 0)
                    + 5 * u.get("output_tokens", 0)
                )
    return peso, tarefa or ""


def e_prova(subagente, tipo_agente, descricao, tarefa, mae_e_prova):
    if not subagente:
        return bool(CONVERSA_DE_PROVA.search(tarefa))
    desc = normalizar(descricao)
    if tipo_agente == "revisor":
        return True
    if tipo_agente == "ux-ui-designer":
        return bool(DESIGNER_CONFERE.search(desc))
    if SUBAGENTE_DE_PROVA.search(desc):
        return True
    return mae_e_prova  # ajudante sem descrição de prova herda a conversa que o chamou


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--raiz", default=os.path.join(os.path.expanduser("~"), ".claude", "projects"))
    ap.add_argument("--teto", type=float, help="teto de prova, em %% da conta (o número do dono)")
    args = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")

    inicio, desde = desde_sabado_19h()
    corte = inicio.timestamp() - 3600
    contas = mapa_de_contas()

    registros = []
    for arq in glob.glob(os.path.join(args.raiz, "**", "*.jsonl"), recursive=True):
        try:
            if os.path.getmtime(arq) < corte:
                continue
            peso, tarefa = ler_conversa(arq, desde)
        except Exception:
            continue
        if peso == 0:
            continue
        partes = os.path.relpath(arq, args.raiz).split(os.sep)
        subagente = "subagents" in partes
        sessao = partes[1] if subagente and len(partes) > 1 else os.path.basename(arq)[:-6]
        tipo_agente = descricao = None
        if subagente:
            meta = arq[:-6] + ".meta.json"
            if os.path.exists(meta):
                try:
                    m = json.load(open(meta, encoding="utf-8"))
                    tipo_agente, descricao = m.get("agentType"), m.get("description")
                except Exception:
                    pass
        registros.append((sessao, subagente, tipo_agente, descricao, tarefa, peso))

    mae_prova = {r[0]: e_prova(False, None, None, r[4], False) for r in registros if not r[1]}
    total = defaultdict(float)
    prova = defaultdict(float)
    n_prova = defaultdict(int)
    for sessao, subagente, tipo_agente, descricao, tarefa, peso in registros:
        conta = contas.get(sessao, "sem-conta")
        total[conta] += peso
        if e_prova(subagente, tipo_agente, descricao, tarefa, mae_prova.get(sessao, False)):
            prova[conta] += peso
            n_prova[conta] += 1

    soma = sum(total.values())
    print(f"Desde sábado 19h (Brasília) = {desde} UTC")
    if not soma:
        print("Nenhum uso encontrado.")
        return
    print(f"{'conta':10s} {'% do uso':>9s} {'prova % da conta':>17s} {'conversas de prova':>19s}")
    passou = []
    for conta, v in sorted(total.items(), key=lambda x: -x[1]):
        p = 100 * prova[conta] / v
        print(f"{conta:10s} {100 * v / soma:8.1f}% {p:16.1f}% {n_prova[conta]:19d}")
        if args.teto is not None and p > args.teto:
            passou.append(conta)
    p_total = 100 * sum(prova.values()) / soma
    print(f"{'todas':10s} {100.0:8.1f}% {p_total:16.1f}% {sum(n_prova.values()):19d}")
    print("Prova é estimativa por palavras-chave (piso). Peso relativo, não a % do painel do Claude.")
    if args.teto is not None:
        if passou:
            print(f"PASSOU do teto de {args.teto:g}%: {', '.join(passou)}. É freio.")
        else:
            print(f"Dentro do teto de {args.teto:g}% em todas as contas.")


if __name__ == "__main__":
    main()
