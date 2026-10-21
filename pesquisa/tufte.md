# Pesquisa: Quais são as técnicas documentadas de Edward Tufte para mostrar números e dados com clareza numa tela, e como cada uma é feita, passo a passo?

**Tipo:** técnica (método de trabalho de uma pessoa real) · **Para decidir:** o que ensinar a um agente de IA designer sobre mostrar números em painéis administrativos (números soltos, listas, tabelas, gráficos pequenos) · **Pedido por:** Tech Lead (conversa principal) · **Data:** 2026-10-21

## Resposta curta

Tufte documenta, com passo a passo e exemplo, estas técnicas que valem para número solto, lista, tabela e gráfico pequeno: **(1)** pôr o número no contexto que o compara (a sequência da glicose: número → histórico → faixa normal → destaque do último valor); **(2)** tinta-dado: apagar o que não é dado; **(3)** tirar o lixo de gráfico (vibração, grade escura, "pato"); **(4)** camadas e separação, com o efeito 1 + 1 = 3; **(5)** a menor diferença eficaz; **(6)** sparklines; **(7)** para poucos números, tabela e não gráfico, e tabela feita para comparar; **(8)** densidade de dados, informação lado a lado no espaço e não empilhada no tempo, e tela sem "entulho administrativo"; **(9)** slopegraph; **(10)** regras para painel de acompanhamento (primeiro a tarefa de pensamento, depois a qualidade do dado, sem metáfora de cabine). Confiança: **quase certo** nos itens 1, 2, 3, 4, 6, 7, 8, 9 e 10, porque li o texto dele no site oficial ou nas páginas dos livros que ele mesmo publicou lá. **Provável** em pequenos múltiplos e na menor diferença eficaz: só achei a definição em terceiros e em referências dele de passagem. A frase "comparado com o quê?" **não foi conferida** na página do livro (só em terceiros); a ideia, sim, está no texto dele.

## De onde veio cada coisa (livro vs. material gratuito)

- [fato] **Páginas de livro abertas oficialmente pelo próprio Tufte.** O post *Chartjunk* (29/01/2015) publica 49 imagens de páginas: *VDQI* p. 106–121 (cap. 5 inteiro), *Envisioning Information* p. 52–65 (cap. 3 inteiro, "Layering and Separation"), *Visual Explanations* p. 88–89 e 146–150, *Beautiful Evidence* p. 158–159 e 170–179. Li todas as imagens, uma a uma, no navegador. https://www.edwardtufte.com/notebook/chartjunk/
- [fato] O post *Sparklines History by Tufte: 1324 to now* (22/09/2016) publica imagens de *VDQI* p. 93, 133, 134, 135 e 167. Li essas cinco. https://www.edwardtufte.com/notebook/sparklines-history-by-tufte-1324-to-now/
- [fato] O capítulo de sparklines de *Beautiful Evidence* (p. 46–63) está reproduzido em texto no post *Sparkline theory and practice* (27/05/2004, atualizado depois). https://www.edwardtufte.com/notebook/sparkline-theory-and-practice-edward-tufte/
- [fato] *Seeing with Fresh Eyes* tem as p. 80–119 abertas em PDF ("open source"), linkado na página do livro: https://www.edwardtufte.com/wp-content/uploads/2026/08/ET-Truth-Matters-Evidence-and-Conclusions-open-source.pdf. Tratam de credibilidade da evidência; usei só dois trechos.
- [fato] O ensaio *The Cognitive Style of PowerPoint* é vendido (e-book de 32 páginas, US$ 5 na data de hoje): https://www.edwardtufte.com/?p=579. **Sem acesso ao texto completo.** Parte do conteúdo aparece em *Beautiful Evidence* p. 158–159 e 170–179, que li pelas imagens acima.
- [fato] O fórum "Ask E.T." hoje se chama **ET Notebooks** (https://www.edwardtufte.com/notes-sketches/). Cada post traz autor e data. Separei as falas do Tufte das de outros participantes.
- **Sem acesso:** o resto dos cinco livros. Não usei cópia pirata nem empréstimo com conta (archive.org).

## Edições (conferido)

- [fato] Pela loja oficial: *The Visual Display of Quantitative Information* (*VDQI*), 1983, 2ª edição 2001, 197 p.; *Envisioning Information*, 1990, 126 p.; *Visual Explanations*, "1996", 159 p.; *Beautiful Evidence*, 2006, 214 p.; *Seeing with Fresh Eyes: Meaning, Space, Data, Truth*, 2020, 176 p. Fonte: https://www.edwardtufte.com/books/
- [fato] **Divergência no próprio site:** a loja dá *Visual Explanations* como 1996, mas o post *Chartjunk* do próprio Tufte (2015) cita "(1997)". A Mediamatic registra publicação em fevereiro de 1997: https://www.mediamatic.net/en/page/12619/visual-explanations (só no resultado da busca). [dedução, provável] Copyright de 1997. O 1996 da loja deve ser erro ou data de impressão.
- [dedução, provável] As imagens de *VDQI* são da 2ª edição (2001), porque a p. 111 cita o Excel. As de *Visual Explanations* são de uma reimpressão revista, porque a p. 146 mostra "November 2004".

---

## Técnicas

### T1. "Comparado com o quê?": o número solto só ganha sentido no contexto

*Vale para: número solto, linha de lista, tabela.*

1. **O que resolve:** o número sem referência, que não diz se é bom, ruim, normal ou se mudou.
2. **Passo a passo, como ele descreve** (abertura do capítulo de sparklines, *Beautiful Evidence* p. 46 em diante, no post de 2004):
   - [fato] Ele parte de um caso: a exibição de dado mais comum é um substantivo com um número, como a glicose atual de um paciente no prontuário.
   - [fato] Passo 1, comparar com as medições anteriores da mesma pessoa: uma linha com as últimas 80 leituras.
   - [fato] Passo 2, dar escala a essa linha, porque uma linha sem escala fica "desquantificada". O mínimo é o valor do ponto mais à direita (o mais recente) escrito ao lado, com a mesma cor de destaque no ponto e no número.
   - [fato] Passo 3, mostrar a faixa normal como uma faixa cinza. O que passa acima ou abaixo dela está alto ou baixo, e a tarefa vira detectar rápido os desvios para fora da faixa.
   - [fato] Passo 4, multiplicar o formato em pilha (outras variáveis do prontuário) para comparar em paralelo.
   - Fonte: https://www.edwardtufte.com/notebook/sparkline-theory-and-practice-edward-tufte/ (post de 27/05/2004, texto do capítulo de *Beautiful Evidence*). A única citação literal deste relatório, conferida palavra por palavra nessa página: "Placed in the relevant context, a single number gains meaning."
   - [fato] Para poucos dados, ele recomenda uma tabela no estilo das páginas de esporte: os nomes, dois períodos e a diferença entre eles, ordenada pela mudança. Fonte: comentário do Tufte de 11/04/2005 em https://www.edwardtufte.com/notebook/the-magical-number-seven-plus-or-minus-two-not-relevant-for-design/ (lido por ferramenta de resumo).
   - [fato] Sem informação nenhuma, a referência mais difícil de bater é a média (ou mediana) ou a "persistência" (supor que amanhã será como hoje). Para descrever, olhe médias, variâncias e desvios em relação à persistência. Fonte: comentário de 21/12/2006 em https://www.edwardtufte.com/notebook/advice-for-effective-analytical-reasoning/ e de 18/11/2006 em https://www.edwardtufte.com/notebook/grand-truths-about-human-behavior/ (lidos por ferramenta de resumo).
   - [fato] Em tabela, a ideia analítica é fazer comparações. O número de comparações possíveis cresce com o quadrado do número de células, por isso a tabela grande e única vale mais que muitas tabelas pequenas. *Beautiful Evidence* p. 178 (imagem no post *Chartjunk*).
3. **Exemplo dele:** a glicose (acima). E a taxa de câmbio do euro numa tabela, com sparkline e cores ligando a linha aos números: vermelho no valor mais antigo e no mais novo, azul na mínima e na máxima do ano (mesmo post).
4. **Armadilhas que ele aponta:**
   - [fato] Tabela que mostra só o nível atual ou a mudança recente reforça o viés de recência (dar peso demais ao que aconteceu por último). Um histórico longo ao lado do número reduz esse viés (post de sparklines; também *Making better inferences*, 01/09/2013, https://www.edwardtufte.com/notebook/making-better-inferences-from-statistical-graphics-edward-tufte/).
   - [fato] Resumo com poucos números ("1,4 / 1,5 / 1,8", um por trimestre) esconde a história: dois trimestres a mais mudam a leitura, e o dado diário mostra volatilidade e saltos de fim de trimestre. Ele chama isso de resumo "escolhido a dedo" que evita mostrar o dado. *Seeing with Fresh Eyes*, página 21 do PDF aberto (p. 100 do livro, [dedução] contando a partir da p. 80), seção *Glib, cherry-picked, biased summaries avoid showing the data*.
   - [fato] Número único e chamativo (como no *Harper's Index*) deve levar o leitor a perguntar "não é mais complicado que isso?" e precisa vir com a fonte. Comentário do Tufte de 24/03/2003 em https://www.edwardtufte.com/notebook/single-number-semi-tables-for-news-illustrations/ (lido por ferramenta de resumo).
5. **Fonte da frase "Compared to what?":** *Envisioning Information*, p. 67, capítulo de pequenos múltiplos, **segundo a Wikipedia** (https://en.wikipedia.org/wiki/Small_multiple). **Não conferi na página do livro** (o link de lá vai para o archive.org, que pede conta). [fato] A ideia está no texto dele que li: *Beautiful Evidence* p. 159 diz que a tarefa analítica fundamental com dados estatísticos é comparar, e que comparar funciona melhor com a evidência lado a lado no espaço, dentro do alcance do olho.

### T2. Proporção tinta-dado (data-ink)

*Vale para: gráfico pequeno, tabela, qualquer elemento visual.*

1. **O que resolve:** a tinta (ou o pixel) gasta com o que não é dado.
2. **Passo a passo:**
   - [fato] O princípio-mãe vem antes: "acima de tudo, mostre os dados". *VDQI* p. 93.
   - [fato] Definição: tinta-dado é o núcleo do gráfico que não se pode apagar, a tinta não redundante que muda quando os números mudam. A proporção tinta-dado é a tinta-dado dividida pela tinta total. Equivale a 1,0 menos a parte do gráfico que se pode apagar sem perder informação. *VDQI* p. 93, imagem em https://www.edwardtufte.com/notebook/sparklines-history-by-tufte-1324-to-now/
   - [fato] Na prática, isso vira duas perguntas para cada elemento: ele muda com o dado? Dá para apagar sem perder informação? (Paráfrase da definição acima.)
   - [fato] Depois de apagar, a moldura pode virar dado: no "dot-dash-plot", os eixos do gráfico de dispersão são trocados pelos tracinhos da distribuição de cada variável. *VDQI* p. 133–135.
   - [fato] Sparklines têm proporção tinta-dado (ou dado-pixel) igual a 1,0: sem moldura, sem marcas de escala, sem acessórios. Tiram a escala das palavras e números ao redor (post de 2016, acima).
3. **Exemplo dele:** oito trilhas de um eletroencefalograma em que nada pode ser apagado sem perder informação. *VDQI* p. 93.
4. **Armadilhas:**
   - [fato] Em gráfico com muito dado, o lixo, o espaço desperdiçado e a tinta redundante custam ainda mais. *VDQI* p. 167.
   - [fato] Ao comentar um painel com gráfico de barras e fundo colorido, ele disse: a barra gasta espaço (cabem pelo menos 100 números onde hoje está 1); quem lê tabela de esporte ou de finanças não precisa de barra para entender um número; fundo colorido, moldura e caixa acrescentam pouco; evite molduras, porque a posição dos números, palavras e gráficos já cria a grade. Comentário do Tufte no post de sparklines, em resposta a Nicolas Bissantz (data da resposta não visível no texto extraído).
5. **Fonte:** *VDQI* p. 93 (cabeçalho "Data-Ink") e p. 133–135 (cabeçalho "Data-Ink Maximization"). Li só essas páginas. Número e título dos capítulos não conferidos.

### T3. Lixo de gráfico (chartjunk): vibração, grade e "pato"

*Vale para: gráfico pequeno, tabela com linhas, cartões de painel.*

1. **O que resolve:** a decoração que não diz nada novo e atrapalha a leitura.
2. **Passo a passo** (*VDQI* cap. 5, p. 107–121, lido inteiro pelas imagens):
   - [fato] Definição: a "decoração de interior" do gráfico gasta muita tinta sem dizer nada novo. Qualquer que seja o motivo, é tinta que não é dado, ou tinta redundante, e muitas vezes é lixo. Quase sempre não é arte: é acessório de rotina (grade carregada, marcas de escala em excesso, representação redundante de dado simples, restos do programa que desenhou). p. 107.
   - [fato] **Vibração:** padrões de listras e hachuras fazem o olho "tremer" (efeito moiré). Troque hachura por tons de cinza e rotule as áreas com palavras, não com padrões. p. 108–111.
   - [fato] **Grade:** deve ficar apagada ou sumir, para não competir com o dado. Grade escura é lixo. Quando o gráfico serve de tabela de consulta, a grade ajuda, mas deve ficar abaixo do dado: cinza e com traço fino. p. 112–116 (exemplos: a pirâmide etária da França e o horário de trens de Marey, em versão escura, afinada e cinza).
   - [fato] **"Pato":** quando a forma decorativa toma o gráfico e o estilo vale mais que a informação. Inclui a perspectiva falsa (3D) em dado de duas dimensões. p. 116–119.
   - [fato] **Poucos números:** se a informação é feita de poucos números e muitas palavras, não faça gráfico; conte a história numa tabela. Na p. 121 ele refaz um gráfico de barras hachurado como tabela de duas colunas, ordenada pelo número de artigos. p. 120–121.
   - [fato] Teste rápido para achar lixo visual: perguntar se os efeitos visuais mais fortes da tela mostram conteúdo relevante. Post de sparklines, seção "Unintentional optical clutter".
3. **Exemplos dele:** gráfico de algodão do *Instituto de Expansão Commercial, Brasil: Graphicos Economicos-Estatisticos* (Rio de Janeiro, 1929), p. 108; pirâmides 3D do *New England Journal of Medicine* (1994), p. 109; gráfico da *American Education* dos anos 1970, que ele chama de talvez o pior já impresso, p. 118.
4. **Armadilhas:**
   - [fato] O lixo não salva dado fraco: o gráfico vale pelo conteúdo bem mostrado. Hachura e perspectiva falsa não tornam três barras interessantes, e o lixo pode transformar o tedioso em desastre. p. 121.
   - [fato] Programas de computador multiplicam o lixo (moiré "instantâneo"). p. 111, 120.
   - [fato] Em *Beautiful Evidence*, os gráficos-modelo do PowerPoint têm 12 números em média, e uma tabela de sobrevida a câncer vira 6 slides "caóticos" que ocupam 2,9 vezes a área da tabela. Para conjuntos pequenos, uma tabela simples mostra melhor que um gráfico. p. 159, 174 (nota 20) e 175.
5. **Fonte:** *VDQI* cap. 5 ("Chartjunk: Vibrations, Grids, and Ducks"), p. 107–121; *Beautiful Evidence* p. 158–159 e 170–179. Imagens oficiais em https://www.edwardtufte.com/notebook/chartjunk/ (post de 29/01/2015).

### T4. Camadas e separação, e o efeito 1 + 1 = 3

*Vale para: tela inteira, tabela, lista, gráfico com anotação.*

1. **O que resolve:** a confusão de uma tela em que tudo tem o mesmo peso visual. Para ele, confusão e bagunça são falhas de projeto, não do dado. p. 53.
2. **Passo a passo** (*Envisioning Information* cap. 3, p. 53–65, lido inteiro pelas imagens):
   - [fato] Separe a informação em camadas visuais. O que importa é a *relação* entre as camadas, em proporção ao conteúdo. p. 53–54.
   - [fato] Diferencie as camadas por forma, valor (claro/escuro), tamanho e, sobretudo, cor. Um mapa em que tudo tem o mesmo nível visual "não comunica". p. 58.
   - [fato] Rebaixe o que é menos importante. No horário de trem refeito, a grade some, linhas de pontinhos (que leem como cinza) separam os grupos "sem barricada" e a informação de menor importância fica de lado. p. 54–55.
   - [fato] Tabelas: cite Tschichold. Menos fios; fio vertical só quando o espaço entre colunas é tão estreito que causa erro de leitura; tabela sem fio vertical fica melhor; fio fino é melhor que grosso. p. 55.
   - [fato] Cor forte em pequenas áreas, fundo calmo (cinza, neutro). Pela regra de Imhof, cor forte só se usa com moderação, sobre fundo apagado. p. 58, 63.
   - [fato] **1 + 1 = 3:** duas linhas pretas criam uma terceira coisa, o caminho branco entre elas, que é ruído. O ruído cresce com o contraste entre figura e fundo. No fundo branco, usar cores mais claras diminui esse efeito. Evite cercar palavras com caixas, porque elas ativam o branco entre palavra e caixa. p. 61–62.
   - [fato] Ele propõe usar a sequência como guia de edição: reconhecer o 1 + 1 = 3 e tirar o que vira ruído (a "subtração de peso"). p. 60–61.
3. **Exemplos dele:** o horário da New Jersey Transit refeito (p. 54–55); os sinais de manobra de avião refeitos com cinza e pequenos toques de cor intensa (p. 63); o gráfico "multi-janela" em que as linhas duplas da grade ocupam 18% da área e o redesenho sem grade (p. 64; também *VDQI* p. 114).
4. **Armadilhas:**
   - [fato] "Aprisionar o dado": grade estilizada, caixinhas em volta das palavras e destaques ritmados, vazios de conteúdo, viram o único sinal de que algo foi "projetado". p. 64.
   - [fato] A informação é feita de "diferenças que fazem diferença". Não diferenciar as camadas gera telas confusas, "cheias de desinformação". p. 65.
   - [fato] Para destacar trechos de um sparkline ("bandeiras de importância"): a cor deve ser modesta, só o bastante para dar o sinal, e o dado tem de continuar visível por cima. Nada de semáforo vermelho-amarelo-verde berrante. Ele manda ver o cap. 3 de *Envisioning Information* e o cap. 4 de *Visual Explanations*. Comentário do Tufte no post de sparklines.
5. **Fonte:** *Envisioning Information* (1990), cap. 3 "Layering and Separation", p. 53–65, imagens em https://www.edwardtufte.com/notebook/chartjunk/

### T5. A menor diferença eficaz

*Vale para: destaque, cor de status, peso de linha, fios de tabela.*

1. **O que resolve:** o contraste visual maior do que a diferença no dado, que grita e tira a atenção.
2. **Passo a passo:** **não encontrado em fonte primária aberta.** [fato] O próprio Tufte cita o tema como "*Visual Explanations*, chapter 4 on the smallest effective difference", ao lado do cap. 3 de *Envisioning Information*, como teoria para sinalizar destaques (comentário no post de sparklines). O capítulo não está aberto.
   - Em terceiros (só no resultado da busca, não aberto): a formulação "deixe toda distinção visual o mais sutil possível, mas ainda clara e eficaz", com *Visual Explanations* p. 73 (https://serc.carleton.edu/resources/973.html, https://websites.umich.edu/~mmmc/516/notes/TuftePrinciples.pdf).
3. **Exemplo dele:** [fato] a aplicação mais próxima que li é o cap. 3 de *Envisioning Information*: grade cinza em vez de preta (p. 59), fio fino em vez de grosso (p. 55) e cor forte só em áreas pequenas (p. 63).
4. **Armadilhas:** [fato] semáforo berrante (comentário acima). [fato] Em outro post, ele pede um contorno cinza a cerca de 40% de preto, fino o bastante para não distorcer o sinal, e diz que testar só na tela pode enganar. Comentários do Tufte de 10/02/2006 e 08/03/2006 em https://www.edwardtufte.com/notebook/traffic-light-colors/ (lido por ferramenta de resumo).
5. **Fonte:** *Visual Explanations*, cap. 4 (número do capítulo dado pelo próprio Tufte; página não conferida). Confiança no passo a passo: *provável*.

### T6. Sparklines

*Vale para: linha de lista, célula de tabela, número solto com histórico.*

1. **O que resolve:** dar histórico e contexto a um número no espaço de uma palavra.
2. **Passo a passo** (todos [fato], do post de sparklines, texto de *Beautiful Evidence* p. 46–63):
   - Definição: gráfico pequeno, intenso, simples, do tamanho de uma palavra e com a resolução da tipografia. Vai onde cabe uma palavra ou número: frase, tabela, título, mapa, planilha.
   - Ligue a linha ao número: o valor mais recente escrito à direita, com a mesma cor de destaque. Na tabela do euro, vermelho no primeiro e no último valor, azul na mínima e na máxima.
   - Mostre a faixa normal como faixa cinza.
   - Escala: padronize conforme o conteúdo (faixa de preço, valor corrigido pela inflação, variação percentual, variação sobre uma referência). Várias sparklines podem descrever o mesmo item, como várias colunas.
   - Proporção (largura ÷ altura): use a maior altura razoável dentro do tamanho de palavra e ajuste a largura até as inclinações ficarem em média perto de 45° (perfil "ondulado", nem pontudo nem chato), pela regra de William Cleveland. Exemplos dele: 5:1 em finanças, 20:1 numa temporada de beisebol, 300:1 em cromossomo. Com várias sparklines, tire a média entre elas para usar uma proporção só.
   - Contra a bagunça: linhas muito próximas vibram, e o pior caso é linha e espaço do mesmo tamanho com contraste forte. Diminua o peso da linha e o contraste com o fundo. Imprima em uma cor (ou duas). Sem moldura forte, porque o branco entre molduras vira o elemento mais visível.
   - Muitas de uma vez: para monitorar processos, cerca de 500 sparklines numa folha A3, "lado a lado no espaço e não empilhadas no tempo".
   - Valor muito fora da faixa: o logaritmo ajuda em dado assimétrico, e às vezes se usa escala quebrada. Comentário dele, em resposta a Sean Gerety, no mesmo post.
   - [fato] Para fazer: comece grande e encolha muito (o "princípio de encolher"; os alunos dele faziam o gráfico no Excel e reduziam de 3 a 5 vezes). Post de 2016 e *VDQI* p. 167.
3. **Exemplo dele:** glicose (80 leituras com faixa normal); tabela de fundos mútuos do *New York Times* (10/08/2003), refeita com sparklines: área só 21% maior e cerca de 5.000 números a mais; tabela do euro com cerca de 14.000 números lidos com 1 ou 2 dígitos, contra 24 números com 5 dígitos.
4. **Armadilhas:**
   - [fato] Linha sem escala nem número fica "desquantificada".
   - [fato] Ele escreve que telas de computador têm cerca de 10% da resolução do papel e que, para trabalho sério, sparklines devem ser impressas. [dedução] É afirmação de 2004 sobre telas da época. A página não diz se ele revisou.
   - [fato] "Simplificar" para o usuário menos experiente dá um produto fraco. A clareza pode vir de aumentar a resolução do desenho comum, como faz a sparkline. Comentário de 12/01/2007 em https://www.edwardtufte.com/notebook/monitoring-complex-processes/ (lido por ferramenta de resumo).
5. **Fonte:** *Beautiful Evidence* (2006), p. 46–63, reproduzido em https://www.edwardtufte.com/notebook/sparkline-theory-and-practice-edward-tufte/ (post de 27/05/2004); história em https://www.edwardtufte.com/notebook/sparklines-history-by-tufte-1324-to-now/ (22/09/2016).

### T7. Tabela no lugar de gráfico para poucos números, e tabela bem feita

*Vale para: lista, tabela, cartão com poucos números.*

1. **O que resolve:** gráfico gasto com dois ou três números, e tabela mal montada.
2. **Passo a passo:**
   - [fato] As coisas simples pertencem a tabelas ou ao texto. O gráfico serve para dar noção de conjuntos grandes e complexos. *VDQI* p. 167.
   - [fato] Poucos números e muitas palavras: tabela, ordenada pelo número que importa. *VDQI* p. 120–121.
   - [fato] Em tabela, o objetivo é comparar. Ponha tudo numa tabela só, para as comparações caberem no olho. *Beautiful Evidence* p. 178.
   - [fato] Erros que ele aponta numa tabela-modelo: números sem alinhamento, rótulos de linha e coluna malfeitos, unidade de medida ausente. *Beautiful Evidence* p. 178.
   - [fato] Fios: ver T4 (Tschichold, *Envisioning Information* p. 55).
   - [fato] Para painel executivo, ele indica as páginas de esporte, tempo e finanças do jornal: tabelas densas, de desenho simples, que o leitor percorre escolhendo o que ler. Comentários de 31/03/2006 em https://www.edwardtufte.com/notebook/executive-decision-support-systems/ (lido por ferramenta de resumo).
   - [fato] Tabela e gráfico podem trabalhar juntos: a tabela para quem quer o número exato, o gráfico para mostrar as inclinações. Resposta dele a Jose Silva no post de slopegraphs (citado em T9).
3. **Exemplo dele:** a tabela de sobrevida a câncer (196 números, 57 palavras), com 5, 10, 15 e 20 anos e o erro padrão. *Beautiful Evidence* p. 174.
4. **Armadilhas:** [fato] quebrar uma tabela em várias telas ou slides corta as comparações. A tabela de mortalidade de Graunt (1662) viraria 155 slides, com cerca de 6 em cada 1.000 comparações possíveis. *Beautiful Evidence* p. 178.
5. **Fonte:** páginas citadas, imagens oficiais em https://www.edwardtufte.com/notebook/chartjunk/ e no post de 2016.

### T8. Densidade de dados, "lado a lado no espaço" e tela sem entulho administrativo

*Vale para: tela inteira de painel.*

1. **O que resolve:** telas ralas, que obrigam a lembrar o que estava na tela anterior, e telas tomadas por comando, moldura e navegação.
2. **Passo a passo:**
   - [fato] Princípio: maximizar a densidade de dados e o tamanho da matriz de dados, dentro do razoável, aproveitando a resolução máxima do meio. Quanto mais dado, menor a marca (pontos menores, linhas mais finas). *VDQI* p. 167.
   - [fato] Mostrar a evidência lado a lado no espaço, não empilhada no tempo (tela após tela). A memória falha ao comparar coisas que não estão juntas no olho. *Beautiful Evidence* p. 159; posts de 26/07/2006 e 17/04/2008 (https://www.edwardtufte.com/notebook/retina-communicates-to-brain-at-10-million-bits-per-second-implications-for-evidence-displays/, https://www.edwardtufte.com/notebook/resolution-and-dimensional-compression/, só os trechos).
   - [fato] Medir a tela, em três medidas: a parte do espaço dedicada ao conteúdo, à administração do computador e a nada; a densidade de texto (comparável com material impresso); e quantos comandos ficam disponíveis de imediato (mais é melhor, se mostrados com clareza e discrição). *Visual Explanations* p. 150.
   - [fato] "A informação vira a interface": no quiosque de museu que ele desenhou, cerca de 90% da tela é conteúdo, com 45 opções de uma vez em vez de uma árvore de escolhas. *Visual Explanations* p. 146.
   - [fato] Sobre o celular (2008): eliminar o "entulho administrativo" que ocupa a tela e distribuir a informação lado a lado. Post de 21/01/2008, https://www.edwardtufte.com/notebook/iphone-interface-design/ (só os trechos).
3. **Exemplo dele:** a tela "Yearbook", em que só 18% do espaço é informação e 82% é administração ou nada (*Visual Explanations* p. 149); as 500 sparklines numa folha A3 (T6).
4. **Armadilhas:**
   - [fato] A arquitetura da informação copiando o organograma de quem fez, e a interface como sequência de escolhas binárias (árvore de decisão). *Visual Explanations* p. 148.
   - [fato] A regra dos "7 ± 2 itens" é leitura errada do artigo de George Miller (memória de itens soltos) e não vale como regra de quantos itens cabem numa tela. Post de 20/04/2003 em https://www.edwardtufte.com/notebook/the-magical-number-seven-plus-or-minus-two-not-relevant-for-design/ (lido por ferramenta de resumo).
5. **Fonte:** *VDQI* p. 167 (cabeçalho "High-resolution data graphics"; número do capítulo não conferido); *Visual Explanations* p. 146–150; *Beautiful Evidence* p. 159.

### T9. Slopegraph (antes/depois para uma lista de nomes)

*Vale para: lista em que cada item tem um valor em dois ou mais momentos.*

1. **O que resolve:** comparar a mudança de muitos itens ao mesmo tempo.
2. **Passo a passo** (todos [fato], do post de 01/06/2011, https://www.edwardtufte.com/notebook/slopegraphs-for-comparing-gradients-slopegraph-theory-and-practice/):
   - Uma lista de nomes numa escala, com o valor no momento 1 à esquerda e no momento 2 à direita, ligados por uma linha. Lido de cima para baixo, é um ranking. Lido na horizontal, mostra a mudança de cada item. Lido pelas linhas, quem tem inclinação fora do padrão se destaca.
   - Os detalhes que ele exige: linhas cinza finas que não batem nas palavras e números; tipografia refinada (Gill Sans); nomes espaçados com cuidado; cada linha feita à parte e depois ordenada pelo primeiro valor; cor discreta e opcional só para destacar poucas linhas; uma caixa de documentação com fonte, link para os dados e o responsável.
3. **Exemplo dele:** a arrecadação de impostos de 15 países em 1970 e 1979 (*VDQI* p. 158–159); a sobrevida a câncer (*Beautiful Evidence* p. 174 e 176, que li pela imagem).
4. **Armadilhas:** [fato] um gráfico não faz todas as funções. A tabela é ruim para comparar inclinações e o slopegraph perde o erro padrão; a resposta é usar os dois. Resposta do Tufte a Jose Silva no mesmo post.
5. **Fonte:** post acima; *Beautiful Evidence* p. 176.

### T10. Painel de acompanhamento ("dashboard"): as regras dele

*Vale para: painel administrativo inteiro.*

1. **O que resolve:** painel que imita cabine de avião e não ajuda a decidir.
2. **Passo a passo** (texto dele de 27/08/2001, "Ideas for monitoring business and other processes", republicado em 2003 e 2011):
   - [fato] Perguntar antes de tudo que tarefas de pensamento a tela deve apoiar.
   - [fato] Embutir checagens de qualidade do dado, contra o "amostrar para agradar".
   - [fato] Evitar metáforas de cabine (controle de missão, cockpit, dashboard). Usar tabelas e gráficos simples, de alta resolução e bem rotulados, com anotação e detalhe de campo.
   - [fato] Usar sparklines.
   - [fato] Observar como o dado é coletado e conversar com quem mede.
   - [fato] Lembrar que medir governa o processo.
   - [fato] Desconfiar da coleta excessiva.
   - [fato] Achar, medir e mostrar a evidência certa, sabendo que ela muda de trimestre a trimestre.
   - Fontes: https://www.edwardtufte.com/notebook/executive-decision-support-systems/, https://www.edwardtufte.com/notebook/executive-dashboards/ (comentário de 11/07/2003) e https://www.edwardtufte.com/notebook/the-us-patent-and-trademark-office-creates-a-really-stupid-interface/ (14/10/2011). Os três lidos por ferramenta de resumo, com o mesmo conteúdo nos três.
   - [fato] Cada gráfico deve ter uma caixa de documentação: de onde vem o dado, quem fez, e se foi definido antes ou achado depois. Post de 01/09/2013 (T1).
3. **Exemplo dele:** a interface médica de *Visual Explanations* p. 110–111 e a "supertabela" de *VDQI* p. 179, citadas por ele como modelos (não li essas páginas).
4. **Armadilhas:** [fato] o painel do USPTO (escritório de patentes dos EUA), que ele chama de uma das piores interfaces já feitas (post de 2011); e a tela de baixa resolução e decorativa que finge mostrar estatística (comentário de 11/07/2003).
5. **Fonte:** posts acima.

### Pequenos múltiplos (fonte fraca)

- [fato] O próprio Tufte usa o termo. Em *VDQI* p. 167, encolher o gráfico repetidas vezes "leva" ao pequeno múltiplo. Em 2016, ele cita um pequeno múltiplo de 9 países (*VDQI* p. 48) e o amplia para 31 países, ordenados por um índice: https://www.edwardtufte.com/notebook/time-series-that-move-through-xy-space/ (18/02/2016, só os trechos). A loja oficial lista "small multiples" entre os temas de *Envisioning Information*.
- **Passo a passo:** **não encontrado em fonte primária aberta.** Terceiros (só no resultado da busca) resumem: manter o desenho constante e variar só o dado, com a mesma escala e os mesmos eixos, citando *Envisioning Information* p. 67 (https://publish.uwo.ca/~pazner/180/lecture6.html, https://en.wikipedia.org/wiki/Small_multiple). Confiança: *provável*.

### Linha de base e escala

- [fato] A escala não precisa começar no zero: escolha a referência que mostra o dado. Use zero se ele cair naturalmente na faixa, mas não gaste altura para descer até lá. Para dar contexto, mostre mais dado na horizontal (mais tempo), não espaço vazio na vertical. Comentário do Tufte de 18/10/2001 em https://www.edwardtufte.com/notebook/baseline-for-amount-scale/ (lido por ferramenta de resumo).

## Onde procurei e não achei

- edwardtufte.com, busca interna por "compared to what", "smallest effective difference" e "small multiples": nenhuma página com a frase "Compared to what?" nem com o passo a passo da menor diferença eficaz ou dos pequenos múltiplos.
- `notebook/table-and-timetable-design-and-typography/` (21/08/2015): mostra *Envisioning Information* p. 104–105 em imagem; não abri as imagens.
- `notebook/formatting-for-financial-scorecards-and-detailed-reports/`, `amount-of-info-on-one-page/`, `how-do-you-avoid-information-overload/`: sem resposta do Tufte.
- *The Cognitive Style of PowerPoint*: pago; li só o que está em *Beautiful Evidence* p. 158–159 e 170–179.
- Entrevistas e palestras com data e minuto: não procurei. Parei ao ter fonte primária para todas as técnicas, menos as duas marcadas como *provável*.
- Curso online (https://www.edwardtufte.com/online-course/): não aberto.

## Fora da pergunta

- [fato] Um exemplo brasileiro aparece no capítulo de lixo de gráfico: gráfico de tecidos de algodão do *Instituto de Expansão Commercial*, Rio de Janeiro, 1929. *VDQI* p. 108.
- [fato] O PDF aberto de *Seeing with Fresh Eyes* (p. 80–119) traz um método de "olhar a coleta do dado no momento da medida" (página 5 do PDF, p. 84 do livro pela mesma conta). Toca a qualidade do número, não a forma de mostrá-lo.

## Perguntas que ficaram para outra pesquisa

- O texto exato de *Envisioning Information* p. 67 (pequenos múltiplos, "Compared to what?") e de *Visual Explanations* cap. 4 (menor diferença eficaz). Exige o livro físico ou outra fonte aberta oficial.
- O que Tufte disse sobre telas de alta resolução depois de 2008: a frase "tela tem ~10% da resolução do papel" é de 2004.
- O que Tufte recomenda especificamente para porcentagens e metas ("70% contra meta de 60%"): não achei texto dele sobre meta/plano contra realizado. Num comentário em *Executive dashboards*, outro participante (Paul Grande) notou que sparklines não mostram plano contra realizado; não achei resposta do Tufte sobre isso.

---

## Páginas que abri e li

Lidas por mim, texto ou imagem, palavra por palavra:
- https://www.edwardtufte.com/notebook/sparkline-theory-and-practice-edward-tufte/ (corpo do capítulo e comentários do Tufte sobre bandeiras, molduras e valores fora da faixa)
- https://www.edwardtufte.com/notebook/chartjunk/ e as 49 imagens: *VDQI* p. 107–121, *Envisioning Information* p. 52–65, *Visual Explanations* p. 88–89 e 146–150, *Beautiful Evidence* p. 158–159 e 170–179
- https://www.edwardtufte.com/notebook/sparklines-history-by-tufte-1324-to-now/ (introdução) e as imagens de *VDQI* p. 93, 133, 134, 135 e 167
- https://www.edwardtufte.com/notebook/slopegraphs-for-comparing-gradients-slopegraph-theory-and-practice/ (texto principal e a resposta a Jose Silva)
- PDF *ET Truth Matters* (*Seeing with Fresh Eyes* p. 80–119), extraído em texto; li os títulos e dois trechos (páginas 5 e 21 do PDF)

Lidas por ferramenta que resume a página (conteúdo conferido entre posts, mas não palavra por palavra):
- https://www.edwardtufte.com/notebook/the-us-patent-and-trademark-office-creates-a-really-stupid-interface/
- https://www.edwardtufte.com/notebook/executive-dashboards/
- https://www.edwardtufte.com/notebook/executive-decision-support-systems/
- https://www.edwardtufte.com/notebook/single-number-semi-tables-for-news-illustrations/
- https://www.edwardtufte.com/notebook/formatting-for-financial-scorecards-and-detailed-reports/
- https://www.edwardtufte.com/notebook/table-and-timetable-design-and-typography/
- https://www.edwardtufte.com/notebook/grand-truths-about-human-behavior/
- https://www.edwardtufte.com/notebook/advice-for-effective-analytical-reasoning/
- https://www.edwardtufte.com/notebook/amount-of-info-on-one-page/
- https://www.edwardtufte.com/notebook/traffic-light-colors/
- https://www.edwardtufte.com/notebook/monitoring-complex-processes/
- https://www.edwardtufte.com/notebook/making-better-inferences-from-statistical-graphics-edward-tufte/
- https://www.edwardtufte.com/notebook/how-do-you-avoid-information-overload/
- https://www.edwardtufte.com/notebook/the-magical-number-seven-plus-or-minus-two-not-relevant-for-design/
- https://www.edwardtufte.com/notebook/baseline-for-amount-scale/
- https://www.edwardtufte.com/books/ e as páginas de cada livro (*VDQI*, *Envisioning Information*, *Visual Explanations*, *Beautiful Evidence*, *Seeing with Fresh Eyes*), mais https://www.edwardtufte.com/?p=579
- https://www.edwardtufte.com/notes-sketches/ (índice dos posts)
- https://en.wikipedia.org/wiki/Small_multiple (terceiro; só para achar a página citada)

Abertas, mas li só os trechos com as palavras buscadas:
- https://www.edwardtufte.com/notebook/iphone-interface-design/
- https://www.edwardtufte.com/notebook/resolution-and-dimensional-compression/
- https://www.edwardtufte.com/notebook/retina-communicates-to-brain-at-10-million-bits-per-second-implications-for-evidence-displays/
- https://www.edwardtufte.com/notebook/time-series-that-move-through-xy-space/

## Só vi no resultado da busca

- https://www.mediamatic.net/en/page/12619/visual-explanations (data de *Visual Explanations*)
- https://serc.carleton.edu/resources/973.html e https://websites.umich.edu/~mmmc/516/notes/TuftePrinciples.pdf (menor diferença eficaz, p. 73)
- https://publish.uwo.ca/~pazner/180/lecture6.html (pequenos múltiplos, p. 67)
- https://people.eecs.berkeley.edu/~ddgarcia/tufte.html (resumo do curso)
- https://archive.org/details/envisioninginfor0000tuft/page/67 (precisa de conta; não aberto)
