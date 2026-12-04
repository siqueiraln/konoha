"""Envio de teste: a trava reconhece quando uma função do banco que grava só fala com teste.

Decisão do dono, 04/12/2026: "se for pra eu autorizar envios enquanto você tá testando
também não vai funcionar". O perigo é o teste chegar a uma pessoa real (WhatsApp enviado
não volta); envio para o número de teste não tem perigo. Então a chamada passa sem
perguntar quando cada argumento que decide o destino é um dado de teste escrito no
`.claude/konoha.local.json` do projeto:

    "envio_teste": {
      "instancias": ["<id do canal de teste que envia>"],
      "numeros": ["<número de teste, só dígitos>"],
      "conversas": ["<id de conversa já aberta entre teste e teste>"],
      "funcoes": {
        "<função que abre conversa>": ["instancias", "numeros"],
        "<função que envia>": ["conversas"]
      }
    }

Em "funcoes", cada posição diz em qual lista o argumento daquela posição tem de estar
(null: aquela posição não decide destino). Vale texto entre aspas (com ou sem ::tipo) ou
`(<outra função da lista>(...)->>'campo')`, quando essa outra chamada também é de teste:
assim "abrir a conversa com o número de teste e enviar nela" passa num comando só.
Qualquer outra forma (coluna, variável, argumento com nome, função fora da lista) a trava
não reconhece, e a chamada vai ao dono como antes.

Empresa de teste não basta para envio: uma conversa da empresa de teste pode ter do
outro lado o número de um cliente (visto na semana de 04/12).
"""

import re

LISTAS = ("instancias", "numeros", "conversas")


def config(cfg: dict) -> dict:
    envio = cfg.get("envio_teste")
    return envio if isinstance(envio, dict) and isinstance(envio.get("funcoes"), dict) else {}


def _mascarar(sql: str) -> str:
    """O mesmo SQL com o miolo dos textos, comentários e corpos $$ trocado por espaço (posições iguais)."""
    saida, i, n = list(sql), 0, len(sql)

    def apagar(a, b):
        for k in range(a, min(b, n)):
            if saida[k] != "\n":
                saida[k] = " "

    while i < n:
        if sql[i] == "'":
            j = i + 1
            while j < n and not (sql[j] == "'" and sql[j + 1:j + 2] != "'"):
                j += 2 if sql[j] == "'" else 1
            apagar(i + 1, j)
            i = j + 1
        elif m := re.match(r"\$(\w*)\$", sql[i:]):
            fim = sql.find(m.group(0), i + len(m.group(0)))
            fim = n if fim < 0 else fim + len(m.group(0))
            apagar(i, fim)
            i = fim
        elif sql.startswith("--", i):
            fim = sql.find("\n", i)
            fim = n if fim < 0 else fim
            apagar(i, fim)
            i = fim
        elif sql.startswith("/*", i):
            fim = sql.find("*/", i + 2)
            fim = n if fim < 0 else fim + 2
            apagar(i, fim)
            i = fim
        else:
            i += 1
    return "".join(saida)


def _fecha(mascara: str, abre: int) -> int:
    """Posição do ")" que fecha o "(" em `abre`, ou -1."""
    nivel = 0
    for k in range(abre, len(mascara)):
        if mascara[k] == "(":
            nivel += 1
        elif mascara[k] == ")":
            nivel -= 1
            if nivel == 0:
                return k
    return -1


def _argumentos(sql: str, mascara: str, abre: int, fecha: int):
    args, ini, nivel = [], abre + 1, 0
    for k in range(abre + 1, fecha):
        c = mascara[k]
        if c == "(":
            nivel += 1
        elif c == ")":
            nivel -= 1
        elif c == "," and nivel == 0:
            args.append(sql[ini:k].strip())
            ini = k + 1
    args.append(sql[ini:fecha].strip())
    return [] if args == [""] else args


def _chamadas(sql: str, nome: str):
    """(início, fim, argumentos) de cada chamada a `nome` fora de textos e comentários."""
    mascara = _mascarar(sql)
    for m in re.finditer(r"(?<![\w.])(?:public\s*\.\s*)?" + re.escape(nome) + r"\s*\(", mascara, re.I):
        abre = m.end() - 1
        fecha = _fecha(mascara, abre)
        if fecha < 0:
            yield m.start(), len(sql), None
            continue
        yield m.start(), fecha + 1, _argumentos(sql, mascara, abre, fecha)


LITERAL = re.compile(r"^'((?:[^']|'')*)'(?:\s*::\s*\w+)?$")
ANINHADA = re.compile(r"^\(*\s*(?:public\s*\.\s*)?(\w+)\s*\((.*)\)\s*->>?\s*'\w+'\s*\)*(?:\s*::\s*\w+)?$", re.S)


def _valor_de_teste(arg: str, lista: str, envio: dict, profundidade: int) -> bool:
    arg = arg.strip()
    if m := LITERAL.match(arg):
        valor = m.group(1).replace("''", "'").strip().lower()
        permitidos = [str(v).strip().lower() for v in envio.get(lista) or []]
        if lista == "numeros":
            digitos = re.sub(r"\D", "", valor.split("@")[0])
            return bool(digitos) and digitos in [re.sub(r"\D", "", p) for p in permitidos]
        return valor in permitidos
    m = ANINHADA.match(arg)
    if m and profundidade < 2:
        interna = m.group(1).lower()
        funcoes = {k.lower(): v for k, v in envio["funcoes"].items()}
        if interna in funcoes:
            chamadas = list(_chamadas(arg, interna))
            return bool(chamadas) and all(
                args is not None and _chamada_de_teste(args, funcoes[interna], envio, profundidade + 1)
                for _, _, args in chamadas
            )
    return False


def _chamada_de_teste(args, posicoes, envio, profundidade=0) -> bool:
    if not isinstance(posicoes, list) or not any(posicoes):
        return False
    if any(re.match(r"\w+\s*(=>|:=)", a) for a in args):  # argumento com nome: a posição não vale
        return False
    for i, lista in enumerate(posicoes):
        if not lista:
            continue
        if lista not in LISTAS or i >= len(args) or not _valor_de_teste(args[i], lista, envio, profundidade):
            return False
    return True


def so_teste(sql: str, funcoes_que_gravam, cfg: dict) -> bool:
    """Toda chamada às funções que gravam neste SQL fala só com teste?"""
    envio = config(cfg)
    if not envio or not funcoes_que_gravam:
        return False
    posicoes = {k.lower(): v for k, v in envio["funcoes"].items()}
    for nome in funcoes_que_gravam:
        curto = nome.lower().split(".")[-1]
        if curto not in posicoes:
            return False
        chamadas = list(_chamadas(sql, curto))
        if not chamadas:
            return False
        for _, _, args in chamadas:
            if args is None or not _chamada_de_teste(args, posicoes[curto], envio):
                return False
    return True


def como_reconhecer(funcoes_que_gravam, cfg: dict) -> str:
    """O que volta ao agente quando um envio não é reconhecido como teste."""
    envio = config(cfg)
    if not envio:
        return ""
    posicoes = {k.lower(): v for k, v in envio["funcoes"].items()}
    if not any(n.lower().split(".")[-1] in posicoes for n in funcoes_que_gravam):
        return ""
    abre = next((n for n, p in envio["funcoes"].items() if isinstance(p, list) and "numeros" in p), None)
    envia = next((n for n, p in envio["funcoes"].items() if isinstance(p, list) and "conversas" in p), None)
    jeito = ""
    if abre and envia:
        jeito = (f" Para enviar, abra a conversa com o número de teste no mesmo comando: "
                 f"select {envia}(({abre}('<canal de teste>', '<número de teste>')->>'conversa_id')::uuid, ...).")
    return (
        "Se isto é teste, deixe o destino reconhecível e a trava deixa passar sem perguntar ao dono: "
        "o canal, o número e a conversa de teste estão em envio_teste, no .claude/konoha.local.json; "
        "escreva o valor entre aspas no próprio comando (coluna, variável ou consulta a trava não reconhece)."
        + jeito
        + " Para apagar ou mudar dado de teste, filtre pelo company_id da empresa de teste. "
        "Se o destino é uma pessoa ou empresa de verdade, preencha a ficha: isso é do dono."
    )
