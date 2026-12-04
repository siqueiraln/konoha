# Memória escrita: o que o próximo agente precisa e não descobre no código

Lido pelo Implementador quando a fatia torna falso algo que está escrito, ou ensina algo que precisa sobreviver. Documento velho mente com cara de verdade: escreva pouco e confira tudo.

## O que se documenta

**Só o que não se descobre olhando o código:** o porquê de uma escolha (e a alternativa descartada), regras de negócio com o termo do `CONTEXT.md`, armadilhas, convenções que nenhuma configuração impõe, e onde as coisas moram.

**Como se faz algo neste ambiente** (o comando que funciona, onde está a chave, como abrir a prévia, como testar) não é documento do projeto: é costume, uma seção em `~/konoha-dono/costumes/<repo>.md` (ou `geral.md`), no formato de `costumes/LEIA-ME.md` de lá. O gancho `hooks/costumes.py` entrega na hora.

**Não documente:** o que o código, as configurações ou as pastas já dizem (aponte para o arquivo); "como funciona hoje" passo a passo; histórico ("antes era X"), que fica no git; situação ("no ar", "esperando"), que fica no quadro de tarefas.

Regra que dá problema se ignorada precisa de garantia no código. O documento diz que ela existe, por quê e qual garantia a sustenta. Regra importante sem garantia: uma linha no seu relatório.

## Como escrever

- **Ponteiro forte:** a linha no índice diz o que é e quando ler. "Veja docs/" é defeito.
- **Uma informação num lugar só.** Títulos estáveis, para endereçar `docs/x.md#secao`.
- **Diga o que fazer**, não só o que é proibido.
- **Carimbo** no topo de documento de módulo ou regra: `Conferido contra o código em <AAAA-MM-DD> (commit <hash curto>).`
- **Toda afirmação é conferida** contra a fonte antes de gravar: `arquivo:linha` ou teste; números medidos agora; "todas" e "nenhuma" só se mediu o conjunto inteiro. Escreva do que se vê, não da intenção de quem pediu.
- Dado de cliente e material bruto nunca vão para documento versionado.

## Na fatia

Tudo vai **no mesmo trabalho da mudança**, escrito como se ela já estivesse no ar.

1. **O que a fatia tornou falso?** Busque pelos nomes e termos que mudaram nos documentos, no `CONTEXT.md`, no manual de estilo e no índice. Corrija a frase.
2. **O que a fatia ensinou** que precisa sobreviver: decisão do plano, armadilha achada, peça nova para o mapa de componentes. Uma linha no lugar certo, com ponteiro no índice se o documento é novo.
3. O projeto diz como quer a documentação (`CLAUDE.md`, `CLAUDE.local.md`)? Vale o que ele diz, inclusive "não crie documento novo".
