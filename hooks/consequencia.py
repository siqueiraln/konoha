"""A caixa de aprovação do dono: consequência, nunca comando (decisão do dono, 04/12/2026).

Usado por proteger-banco.py. Toda pergunta que vai ao dono diz, na própria caixa:
- o que muda;
- em quais dados e de quem;
- quantos registros;
- se volta atrás.

A trava preenche o que consegue saber sozinha (traduzir.py). O que ela não sabe
(quantos registros, de quem são os dados, ou tudo, quando ela não traduz o comando),
o agente escreve na FICHA, no começo do próprio comando:

    -- DONO muda: <o efeito, em palavras de quem usa o sistema>      (SQL)
    # DONO dados: <quais dados e de quem>                             (terminal)
    # DONO registros: <número contado antes>
    # DONO volta: <sim, como | não>
    # DONO por quê: <opcional>

Sem os quatro itens, nada vai ao dono: a trava devolve ao agente dizendo o que falta.
O que o agente escreveu aparece marcado com ✍️ (a trava não conferiu); o que a trava
calculou aparece sem marca e vem primeiro. A pesquisa de 04/12 (aprovacao-que-se-julga.md)
mostrou que o texto do próprio agente pode convencer: por isso a trava não troca a
tradução dela pela do agente, só completa, e a volta atrás calculada por ela aparece
mesmo quando o agente diz outra coisa.
"""

import json
import os
import re

CAMPOS = ("muda", "dados", "registros", "volta")
NOMES = {
    "muda": "O que muda",
    "dados": "Em quais dados, de quem",
    "registros": "Quantos registros",
    "volta": "Volta atrás",
    "porque": "Por quê",
}
_CHAVES = [
    (r"o que muda|muda", "muda"),
    (r"em quais dados|dados|de quem|para quem", "dados"),
    (r"quantos registros|quantos|registros|linhas", "registros"),
    (r"volta atr[aá]s|volta|desfaz", "volta"),
    (r"por qu[eê]|motivo", "porque"),
]
FICHA = re.compile(
    r"^[ \t]*(?:--|#|//|/\*|\*)?[ \t]*DONO[ \t]+(" + "|".join(c for c, _ in _CHAVES) + r")[ \t]*:[ \t]*(.+?)[ \t]*(?:\*/)?[ \t]*$",
    re.IGNORECASE | re.MULTILINE,
)


def ler_ficha(*textos) -> dict:
    """Os itens da ficha achados nos textos (comando, SQL, mensagem do agente)."""
    ficha = {}
    for texto in textos:
        for m in FICHA.finditer(texto or ""):
            rotulo = m.group(1).lower()
            chave = next(k for padrao, k in _CHAVES if re.fullmatch(padrao, rotulo))
            valor = m.group(2).strip().strip("'\"")
            if len(valor) >= 3 and chave not in ficha:
                ficha[chave] = valor[:700]
    if "registros" in ficha and not re.search(r"\d|nenhum|nenhuma|zero|todas|todos", ficha["registros"], re.I):
        del ficha["registros"]  # número contado, não "alguns" nem "poucos"
    return ficha


def texto_da_mensagem(transcricao: str) -> str:
    """O texto que o agente escreveu na mesma resposta da chamada (para ferramenta sem campo de texto, como o n8n)."""
    try:
        with open(transcricao, "rb") as f:
            f.seek(0, os.SEEK_END)
            f.seek(max(0, f.tell() - 400_000))
            linhas = f.read().decode("utf-8", "ignore").splitlines()
    except (OSError, TypeError):
        return ""
    textos = []
    for linha in reversed(linhas):
        try:
            reg = json.loads(linha)
        except ValueError:
            continue
        if reg.get("type") == "user":
            break
        if reg.get("type") == "assistant":
            for b in (reg.get("message") or {}).get("content") or []:
                if isinstance(b, dict) and b.get("type") == "text":
                    textos.append(b.get("text", ""))
    return "\n".join(reversed(textos))


def instrucao(faltam, viu, onde="no começo do comando", extra=""):
    """O que volta ao agente quando falta algo para o dono julgar."""
    viu_txt = ("\nA trava entendeu só isto:\n" + "\n".join("• " + l for l in viu) + "\n") if viu else "\n"
    prefixo = "-- DONO" if "SQL" in onde else "# DONO"
    return (
        "Ainda não vai ao dono: ele aprova consequência, nunca comando, e a caixa dele precisa dizer "
        "o que muda, em quais dados e de quem, quantos registros e se volta atrás. Falta: "
        + ", ".join(NOMES[c].lower() for c in faltam) + "." + viu_txt
        + f"Escreva {onde}, uma linha por item, em palavras de quem usa o sistema (sem nome de tabela, "
        "função ou código):\n"
        f"{prefixo} muda: <o efeito para quem usa o sistema: o que passa a acontecer ou deixa de existir>\n"
        f"{prefixo} dados: <quais dados e de quem, pelo nome: a empresa ou o cliente, ou \"só teste\">\n"
        f"{prefixo} registros: <número contado antes, com select count(*) do mesmo filtro>\n"
        f"{prefixo} volta: <sim, como e em quanto tempo | não>\n"
        f"{prefixo} por quê: <uma frase, opcional>\n"
        "Melhor ainda, se der: um caminho que a trava traduz sozinha (SQL simples pelo execute_sql, "
        "ou psql -c com o SQL no próprio comando). Para apagar ou mudar linhas, copie antes no mesmo "
        "SQL (create table _copia_<tabela>_<data> as select * from <tabela> where <mesmo filtro>): aí "
        "a resposta de volta atrás passa a ser sim. Não mande SQL nem comando para o dono ler ou rodar."
        + (("\n" + extra) if extra else "")
    )


def decidir(titulo, linhas_trava, sabido, textos, fecho="", onde="no começo do comando", extra="", muda_da_trava=False):
    """("ask", caixa) quando os quatro itens existem; senão ("deny", o que falta, para o agente).

    linhas_trava: o que a trava traduziu. Vai na caixa como conferência, embaixo da frase do
    agente: a tradução da trava fala de tabela e coluna, e o dono julga pelo efeito no negócio
    (prova de 04/12: só com a tradução da trava, 3 de 10 caixas ainda não davam para decidir).
    muda_da_trava: a tradução já é o efeito em palavras do negócio (publicar função, desligar
    o projeto); aí a frase do agente não é exigida.
    sabido: itens que a trava calculou sozinha ({"volta": ..., "registros": ...}).
    textos: onde procurar a ficha do agente.
    """
    ficha = ler_ficha(*textos)
    itens = {}
    for c in CAMPOS:
        if sabido.get(c):
            itens[c] = (sabido[c], False)
        elif ficha.get(c):
            itens[c] = (ficha[c], True)
    if muda_da_trava and "muda" not in itens and linhas_trava and not any(_nao_traduz(l) for l in linhas_trava):
        itens["muda"] = ("\n" + "\n".join("• " + l for l in _curtas(linhas_trava)), False)
    faltam = [c for c in CAMPOS if c not in itens]
    if faltam:
        return ("deny", instrucao(faltam, linhas_trava, onde, extra))

    partes = [f"🔒 {titulo}"]
    muda, do_agente = itens["muda"]
    if do_agente:
        partes.append(f"{NOMES['muda']}: {muda} ✍️")
        vistas = [l for l in linhas_trava if not _nao_traduz(l)]
        if vistas:
            partes.append("A trava conferiu no comando:\n" + "\n".join("• " + l for l in _curtas(vistas)))
    else:
        partes.append(f"{NOMES['muda']}:{muda}" if muda.startswith("\n") else f"{NOMES['muda']}: {muda}")
    for c in ("dados", "registros", "volta"):
        valor, do_agente = itens[c]
        partes.append(f"{NOMES[c]}: {valor}" + (" ✍️" if do_agente else ""))
        if c == "volta" and not do_agente and ficha.get("volta") and ficha["volta"] != valor:
            partes.append(f"   O agente diz: {ficha['volta']} ✍️")
    if ficha.get("porque"):
        partes.append(f"{NOMES['porque']}: {ficha['porque']} ✍️")
    rodape = []
    if any(v[1] for v in itens.values()) or ficha.get("porque"):
        rodape.append("✍️ = escrito pelo agente; a trava não conferiu.")
    if fecho:
        rodape.append(fecho)
    return ("ask", "\n".join(partes) + ("\n\n" + "\n".join(rodape) if rodape else ""))


def _curtas(linhas, teto=8):
    """O grave inteiro; o resto, se for muito, vira uma contagem (lista longa ninguém lê)."""
    if len(linhas) <= teto:
        return linhas
    graves = [l for l in linhas if l.startswith("⚠️")]
    if not graves:
        return linhas[: teto - 1] + [f"e mais {len(linhas) - teto + 1} ajustes parecidos, nenhum grave"]
    resto = len(linhas) - len(graves)
    return graves + ([f"e mais {resto} ajustes que a trava não marcou como graves"] if resto else [])


def _nao_traduz(linha: str) -> bool:
    return any(t in linha for t in ("não traduz", "não vê", "pode gravar dados"))
