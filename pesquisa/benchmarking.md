# Pesquisa: Como Robert C. Camp (benchmarking na Xerox) e outros autores com obra documentada ensinam a achar quem já resolveu um problema igual ou parecido (inclusive em outra área) e trazer como fizeram, em vez de reinventar, e como cada técnica é feita, passo a passo?

**Tipo:** técnica (método de trabalho de pessoas reais) · **Para decidir:** como o pesquisador deve trazer, junto com os fatos, quem já resolveu e como · **Pedido por:** Tech Lead · **Data:** 2026-10-21

## Resposta curta
- **Camp (Xerox), quase certo:** o livro é *Benchmarking: The Search for Industry Best Practices that Lead to Superior Performance*, ASQC Quality Press, 1989. O método tem 10 passos. Os 5 primeiros pesam mais: decidir o que comparar; decidir com quem; usar todas as fontes; medir a distância entre o seu jeito e as melhores práticas; refazer metas. O último passo, "recalibrar", é repetir o ciclo.
- **"Como fizeram", não só o resultado (Camp, entrevista de 1993):** comparar **práticas** antes de números. Quebre o seu processo em passos, escreva o que se faz e como se faz em cada um, e compare passo a passo. O número (ex.: pedidos separados por dia) só confirma que você achou alguém bom.
- **Achar a referência (Camp):** lista de 40 a 60 empresas de vários setores; pesquisa em fonte pública para cortar para cerca de 6; confirmar com especialistas e com a própria empresa. Mais de 80% do benchmarking da Xerox era fora do setor. Exemplo: para erro em fatura, a Xerox foi estudar bancos e cartões de crédito.
- **L.L. Bean:** a Xerox comparou o armazém dela com o da L.L. Bean, uma vendedora por catálogo de outro setor. A HBR de 1987 (Camp é coautor) diz que a produtividade da logística passou de 3 a 5% para 10% ao ano. **Detalhe do "como" (rota de separação) só em fonte secundária.**
- **Outros autores com fonte primária:** Hickey (coluna "o que outros fizeram" na matriz de decisão), Altshuller/TRIZ (problemas diferentes caem em poucas contradições típicas, com soluções já usadas em outro ramo), Pólya ("problema parecido já resolvido"), padrões de projeto (Alexander → software) e Desvio Positivo (quem, com os mesmos recursos, já resolve).
- **Ressalva:** não li o livro de Camp, que é empréstimo com login no Internet Archive. O passo a passo vem da entrevista dele de 1993, do resumo HBR e do sumário do livro.

---

## Achados

### 1. Benchmarking de Camp (Xerox)

**Nome e o que resolve.** [fato] Camp define benchmarking como o processo contínuo de medir produtos, serviços e práticas contra a concorrência ou contra empresas de ponta. Dentro da Xerox, a palavra quer dizer achar e implantar as melhores práticas. Ele diz que a Xerox começou por crise e que a usa como fonte de ideias melhores para a melhoria contínua. Fonte: entrevista de Joe Flower com Camp, *The Healthcare Forum Journal*, jan-fev 1993, vol. 36, nº 1, seção "Camp", https://people.well.com/user/bbear/camp.html

**O livro, conferido:**
- [fato] *Benchmarking: The Search for Industry Best Practices that Lead to Superior Performance*, Robert C. Camp (nascido em 1935), Milwaukee: ASQC Quality Press / White Plains (ou Nova York): Quality Resources, 1989, xv + 299 páginas, ISBN 0-87389-058-2. Bibliografia nas p. 289-291. Fontes: Open Library https://openlibrary.org/isbn/0873890582.json ; catálogo da Universidade Tomas Bata https://vufind.katalog.k.utb.cz/Record/32314/Details ; metadados do Internet Archive https://archive.org/metadata/benchmarkingsear00camp (o exemplar digitalizado é da 6ª tiragem e só sai por empréstimo com login).
- [fato] Sumário do livro, segundo anúncio de livreiro (não é a editora): Introdução; Por que fazer benchmarking; O que comparar; Identificar empresas para comparar (parceiros); Métodos de coleta de dados; Determinar a distância competitiva atual; Projetar o desempenho futuro; Comunicar os achados; Estabelecer metas por função; Desenvolver planos de ação; Implantar ações e acompanhar o progresso; Recalibrar; Além do benchmarking. Fonte: https://www.ebay.com/p/803294
- [dedução, provável] Os capítulos 3 a 12 desse sumário são os 10 passos, um por capítulo. Base: a contagem bate com os "10 passos" que Camp cita na entrevista de 1993, e o último capítulo, "Recalibrar", é o último passo segundo ele (mesma entrevista, seção "Benchmarking as change agent").
- [fato] Camp publicou depois *Business Process Benchmarking: Finding and Implementing Best Practices* (1995). Não abri. Fonte: busca no Internet Archive, https://archive.org/advancedsearch.php?q=creator%3A%28Camp%2C+Robert%29+AND+title%3Abenchmarking&fl%5B%5D=identifier&fl%5B%5D=title&fl%5B%5D=year&rows=50&output=json

**Passo a passo, como Camp descreve** (entrevista de 1993, seções "Steps", "Finding Partners", "Compare equivalent things", "Benchmark practices first", "Implement, then go one better"):
1. [fato] **Quando fazer.** Os sinais são reclamação de cliente, problema de custo ou um indicador financeiro ruim, como despesa administrativa alta. Seção "Camp".
2. [fato] **O que comparar.** Produtos, serviços e práticas, mas **práticas primeiro**, porque prática é o que se implanta num processo para mudá-lo. Ele separa três níveis: processo (o caixa da loja), passo (registrar o item) e prática (ler o código de barras). Outras práticas para o mesmo passo seriam anotar a lápis ou usar a caixa registradora antiga. Seção "Benchmark practices first".
3. [fato] **Antes de olhar fora, escrever o próprio processo.** Documente como você faz hoje e use isso como base de comparação. Mesma seção.
4. [fato] **Afinar o objetivo.** No caso da fatura, o objetivo começou como "melhorar o faturamento" e virou "reduzir erros nos documentos". A pergunta passou a ser: quem tem os documentos com menos erros? Bancos, cartões de crédito, empresas de energia. Seção "Four types".
5. [fato] **Com quem comparar.** O time inclui quem executa ou é dono do processo. Com o conhecimento do time, uma tempestade de ideias e conversa com clientes, monta-se uma lista de 40 a 60 empresas de vários setores. Uma pesquisa em fontes secundárias corta a lista para cerca de 6. Seção "Finding Partners".
6. [fato] **Sinais de que a empresa é boa:** números mensuráveis, ou menções públicas de que ela se orgulha daquele processo. Exemplo de Camp: um relatório anual dizia ter o melhor processamento de pedidos do setor. Mesma seção.
7. [fato] **Confirmar (triangular).** No caso da separação de pedidos num armazém, a Xerox levou a lista a especialistas em movimentação de materiais e consultores e perguntou quais eram bons candidatos. Depois perguntou à própria empresa um indicador geral, como pedidos separados por dia. Uma diferença grande é sinal de que se está no caminho certo. Mesma seção.
8. [fato] **Não esperar achar "o melhor".** Basta achar diferença significativa; só se sabe se era o melhor depois de fazer a jornada. Mesma seção.
9. [fato] **Fontes.** Muito está em domínio público. Camp estima que cerca de 98% do que se quer saber já está disponível e cita mais de 5.000 bases de dados eletrônicas (em 1993). Visita não é obrigatória. Seção "Site visits as teaching method".
10. [fato] **Visita, só com preparação.** A visita confirma o material já levantado e muda o ponto de vista de quem vai. Ver a pessoa usando o processo é o que muda o comportamento. Mesma seção.
11. [fato] **Comparar coisas equivalentes.** Quebre os dois processos em passos elementares, com o que é feito e como em cada passo, até dar para comparar um a um. Depois ajuste as diferenças com um método de normalização. Seção "Compare equivalent things".
12. [fato] **Medir a distância e refazer metas** (passos 4 e 5). Somar as melhores práticas achadas dá a imagem de como a organização vai ficar depois de implantá-las, e serve para convencer as pessoas a mudar. Seções "Steps" e "Benchmarking as change agent".
13. [fato] **Implantar e "ir um passo além".** Entregue a prática a quem é dono do processo e peça que ele a melhore, não só a copie. Seção "Implement, then go one better".
14. [fato] **Recalibrar.** O último dos 10 passos é recomeçar a rodada, porque a definição fala em processo contínuo. Seção "Benchmarking as change agent".
- [fato] Camp diz que os 3 primeiros passos são os que mais pesam e os 2 seguintes, quase tanto. Lembra que a Alcoa conta 9 passos, a AT&T 12 e a IBM 5 fases, mas que, lado a lado, eles se parecem muito. Seção "Steps".

**Os quatro tipos** [fato, mesma entrevista, seção "Four types"]:
- **Interno:** comparar unidades da própria empresa. A Xerox tinha 65 distritos de vendas nos EUA; alguns rendiam e outros não.
- **Competitivo:** comparar com o mesmo setor. No começo, com concorrente direto, a Xerox usava intermediários e dados mascarados.
- **Não concorrente:** outro setor que tem o mesmo processo. Exemplo de Camp: a internação de hospital comparada com o check-in de rede de hotéis.
- **Processo genérico:** pegar um processo isolado (faturamento, correspondência, expedição, lavanderia) e perguntar quem o faz melhor, de qualquer setor. Para erros de fatura, a Xerox foi estudar Citibank e American Express.
- [fato] Mais de 80% do benchmarking da Xerox era feito fora do setor, segundo Camp, porque dentro do setor não se aprende nada que deixe a empresa à frente dos outros. Mesma seção.

**Exemplos do autor:**
- [fato] **Xerox × L.L. Bean, armazém.** O resumo oficial do artigo da HBR diz: a unidade de Logística e Distribuição da Xerox ganhava só 3 a 5% de produtividade por ano. Ela comparou armazém e distribuição com atividades parecidas de outros setores, achou na L.L. Bean a melhor operação de armazenagem e movimentação de materiais e, estudando a Bean e outras não concorrentes, passou a ganhar 10% ao ano. Fonte: Tucker, Zivan e Camp, "How to Measure Yourself Against the Best", *Harvard Business Review*, 01/01/1987, produto 87112, 4 páginas, https://store.hbr.org/product/how-to-measure-yourself-against-the-best/87112 (só o resumo está aberto).
- [fato] Camp levou o benchmarking à logística da Xerox em 1981. Desde então, a produtividade anual da logística passou de 2 a 3% para mais de 10% e ficou assim até meados dos anos 1980. Fonte: introdução da entrevista de 1993 (texto do entrevistador).
- [fato] **Xerox × L.L. Bean, garantia ("ir um passo além").** A Xerox viu como melhor prática a garantia de dinheiro de volta da L.L. Bean. Ofereceu o mesmo aos clientes, que responderam que não queriam o dinheiro, queriam a máquina funcionando. O time então criou outra garantia: por três anos depois da compra, a Xerox troca a máquina por conta dela até o cliente ficar satisfeito. Fonte: entrevista de 1993, seção "Implement, then go one better".
- [fato] **Código de barras.** Foi testado e posto em uso no varejo de supermercado cerca de 12 anos antes da entrevista. Bancos de sangue e bibliotecas o adotaram antes de grandes indústrias. Camp diz que quem fizesse benchmarking teria pego esse ganho uma década antes. Seção "Site visits as teaching method".
- [fato] **Início na fábrica, 1979-1980.** A Xerox comprou máquinas concorrentes, desmontou e mandou um time à Fuji-Xerox. Descobriu que os japoneses vendiam pelo preço que a Xerox gastava para fabricar, e que a vantagem não vinha de mão de obra barata nem de subsídio, vinha do processo de fabricação. Fonte: introdução da entrevista de 1993 (texto do entrevistador) e seção "Camp".
- Detalhe do "como" no armazém da Bean: ver "Só vi no resultado da busca" (fonte secundária).

**Armadilhas que Camp aponta** (entrevista de 1993):
- [fato] **"industrial tourism"**: visitar empresa famosa sem preparação, pela fama ou pelo lugar. Seção "Site visits as teaching method".
- [fato] **Defesa diante do concorrente direto.** O gerente levado ao armazém da Kodak do outro lado da rua se defende ("já tentamos isso há dez anos"). Levado a um armazém de autopeças, não se sente ameaçado e pode mudar. Seção "Four types".
- [fato] **Usar a diferença como desculpa** ("lá dá porque não tem sindicato") para nem considerar a prática. Seção "Compare equivalent things".
- [fato] **Comparar coisas que não são equivalentes.** Internação de hospital é mais complexa que check-in de hotel; por isso, comparar passo a passo. Mesma seção.
- [fato] **Implantar práticas ótimas numa organização que vai na direção errada**, por isso funciona melhor dentro de um programa de qualidade. Seção "Camp".
- [fato] **Visão de túnel** de quem está há anos no cargo e não costuma olhar para fora. Seção "Site visits as teaching method".
- [fato] **Arrogância.** A participação de mercado da Xerox caiu de 80% para 18% e a empresa quase quebrou. Seção "Benchmarking in healthcare".
- [fato] **Mandar alguém fazer benchmarking sem ao menos um dia de treino**, ou não ter um responsável (parcial ou integral). Seção "Getting Started".
- [fato] **Tratar como esforço único.** Por isso o último passo é recalibrar. Seção "Benchmarking as change agent".

**Como começar quando o setor não troca informação** [fato]: escolha um problema comum a todos, que não ameace ninguém. As petrolíferas começaram por segurança e saúde ambiental. Seção "Benchmarking in healthcare".

### 2. Regras de contato com quem você estuda (APQC)

**O que resolve:** como pedir a outra empresa que mostre como faz. [fato] Camp cita o International Benchmarking Clearinghouse da APQC, em Houston, como lugar de consórcios que dividem o custo de estudos (entrevista de 1993, seção "Making it more efficient").

**Passo a passo (código de conduta).** [fato] Os princípios, em cópia arquivada do texto da APQC (sem data na página): legalidade (nada de combinar preço nem usar segredo comercial indevidamente); troca (oferecer o mesmo tipo e nível de informação que pede); sigilo; uso (só para melhorar a própria operação, nunca para vender); contato pela pessoa que a empresa indicar; permissão antes de passar nomes adiante; preparação (questionário e pauta enviados antes da visita); conclusão (cumprir o que prometeu); tratar o parceiro como ele quer ser tratado. Fonte: https://archives.njit.edu/vhlib/cccc-materials/cccc-old-content/apqc/code.html

**Armadilha.** [fato] Um autor da APQC conta que, em mais de 18 anos, um dos erros mais comuns que viu foi a empresa se concentrar no dado que quer coletar e ignorar essas regras: não pedir o que não está disposto a dar e mandar as perguntas pensadas antes da conversa. Fonte: APQC, "Benchmarking Basics: Know the Rules of the Game", 28/08/2014, https://www.apqc.org/blog/benchmarking-basics-know-rules-game

### 3. Hickey: a coluna "o que outros fizeram" na matriz de decisão

**O que resolve:** obriga a pôr lado a lado o que existe hoje, o que outros fizeram na mesma situação e as suas ideias, antes de escolher.

**Passo a passo:**
- [fato] No slide "DM Columns: Approaches", a ordem das colunas é: se você está mudando algo que já existe, a primeira coluna é o jeito atual; depois, colunas com o que outros fizeram na mesma situação; depois, as suas primeiras ideias. Fonte: transcrição de "Design in Practice" (Clojure/Conj 2023), por volta de 0:41:50, https://github.com/matthiasn/talk-transcripts/blob/master/Hickey_Rich/DesignInPractice.md ; vídeo https://www.youtube.com/watch?v=c5QF2HjHLSE ; slides oficiais https://download.clojure.org/presentations/DesignInPractice.pdf
- [fato] Nesse trecho ele diz que pensar no que outras pessoas fazem vem de "Hammock Driven Development". Em HDD (2010), um dos passos para entender o problema é procurar outras soluções para problemas parecidos, e outro é ler muito e desmontar as soluções dos outros. Fonte: mesma transcrição, logo após o slide; detalhe e minutos em `pesquisa/hickey.md` (HDD 11:45 e 16:12).
- Matriz completa (critérios, cores, dicas): `C:\Users\lucas\Projetos\konoha\pesquisa\hickey.md`, seção 8.

**Exemplo dele.** [fato] Para deixar novatos usarem as funções matemáticas do Java em Clojure, as colunas foram: não fazer nada (melhorar o acesso à documentação), importação estática, gerar o código automaticamente a partir do Java (a escolhida) e escrever à mão. Fonte: transcrição, por volta de 0:56:48.

**Armadilha.** [fato] Ele insiste que a matriz não é ir às compras: não se trata de pôr o que fazemos, o que os outros fazem e a minha ideia e escolher um. O valor está em examinar as diferenças, e muitas vezes a resposta é uma coluna nova que nasce da comparação. Fonte: transcrição, entre 0:41:50 e 0:43:23.

### 4. Altshuller (TRIZ): o problema parecido já resolvido em outro ramo

**O que resolve:** chegar à solução procurando entre técnicas já usadas em outros ramos, em vez de tentativa e erro.

**Passo a passo, como ele descreve** (Altshuller, *Как научиться изобретать* [Como aprender a inventar], Tambov: Editora de Livros, 1961, p. 53-70; texto no site do fundo oficial, https://www.altshuller.ru/triz/triz58.asp):
1. [fato] **Fase de análise:** reduzir a tarefa até a exigência concreta e à **contradição técnica** que a trava (melhorar uma característica piora outra).
2. [fato] **Fase operacional:** procurar sistematicamente um jeito de eliminar as condições que causam a contradição, usando técnicas **já conhecidas na técnica, mas desconhecidas para aquela tarefa ou aquele ramo**.
3. [fato] Testar as técnicas em ordem, da mais simples e frequente para a mais complexa e rara. Em geral uma delas resolve.
- [fato] O raciocínio dele: tarefas de invenção há incontáveis, mas contradições técnicas há relativamente poucas. Existem contradições típicas e técnicas típicas para eliminá-las. Mesma página.
- [fato] Em 1973, a lista de técnicas típicas e a tabela que liga cada contradição às técnicas recomendadas saem como anexo de *Алгоритм изобретения* [Algoritmo da invenção], Moscou: Moskovsky Rabochy, 1973. Ele diz que a lista é uma base que o inventor deve completar sozinho com publicações técnicas e de patentes novas. Fontes: https://www.altshuller.ru/triz/technique2.asp e https://www.altshuller.ru/triz/technique1.asp
- [fato] Em 1988 ele escreve que, para montar esse acervo, foram analisadas mais de 40 mil invenções e saíram 40 técnicas típicas (mais de 100 contando as variações). Fonte: Altshuller, coletânea *Нить в лабиринте* [O fio no labirinto], Petrozavodsk: Karelia, 1988, p. 165-230, https://www.altshuller.ru/triz/standards.asp

**Exemplo dele.** [fato] O problema dos cilindros de gás foi resolvido por uma técnica conhecida da engenharia química: deslocar o gás com líquido. Fonte: 1961, mesma página.

**Armadilha que ele aponta.** [fato] O inventor iniciante quer uma solução vistosa (eletrônica, isótopos radioativos) para uma contradição simples, e sai uma ideia possível mas inviável por ser complicada de construir. A fórmula dele para uma boa invenção é o máximo de efeito novo com o mínimo de custo de implantação. Fonte: 1961, mesma página.

**Aplicação a software e processos de empresa pequena.** [dedução, possível] Os textos de Altshuller que abri tratam de sistemas técnicos (máquinas, patentes). A parte transferível é o raciocínio de reduzir o problema a uma contradição e procurar quem, em outro ramo, já resolveu a mesma contradição. Não achei texto primário dele aplicando TRIZ a software ou gestão.

### 5. Pólya: "problema parecido já resolvido"

**O que resolve:** como montar o plano de solução sem começar do zero.

- [fato] O livro é *How to Solve It*, Princeton University Press, 1945; 2ª edição de 1957; edição Penguin de 1990. No dicionário de heurísticas, o sumário da Penguin traz os verbetes "Do you know a related problem?" (p. 89), "Have you seen it before?" (p. 99), "Here is a problem related to yours and solved before" (p. 100), "Analogy" (p. 39) e "Auxiliary problem" (p. 51). Fonte: amostra oficial da editora Penguin, https://cdn.penguin.co.uk/dam-assets/books/9780140124996/9780140124996-sample.pdf (folha de rosto e sumário).
- [fato] No prefácio dessa edição, Ian Stewart resume as 4 fases da lista de Pólya: entender o problema; usar a experiência de problemas parecidos para planejar o ataque; executar; perguntar se acredita na resposta. Stewart também alerta que a analogia é arma poderosa, mas exige experiência ampla para escolher a analogia certa. Fonte: mesma amostra, prefácio de Ian Stewart (p. xi e seguintes).
- **Passo a passo de cada verbete:** não encontrado em fonte primária aberta. A amostra da Penguin não traz a lista nem o dicionário.

### 6. Padrões de projeto (Alexander, levado ao software)

**O que resolve:** guardar soluções comprovadas para problemas recorrentes, num formato que outro possa reaproveitar.

- [fato] Para o Hillside Group (entidade sem fins lucrativos que organiza as conferências de padrões de software, as PLoP), padrão é uma solução comprovada para um problema num contexto, com três partes: o contexto (quando vale), as forças em jogo (o problema ou objetivo) e a solução que equilibra essas forças. Cada padrão registra uma solução reaproveitável, o que se sabe da prática que deu certo e as trocas envolvidas. Fonte: https://www.hillside.net/patterns/about-patterns
- [fato] Mesma página: Alexander usou padrões para registrar práticas de projeto bem-sucedidas na arquitetura, com foco em soluções comprovadas em vez de novas. Ele inspirou Kent Beck e Ward Cunningham a escrever uma pequena linguagem de padrões para interfaces em 1987. Em 1994, Gamma e colegas publicaram *Design Patterns*. A página também diz que o sucesso trouxe muita propaganda exagerada no começo.
- [fato] *A Pattern Language: Towns, Buildings, Construction*, Alexander, Ishikawa e Silverstein, com Jacobson, Fiksdahl-King e Angel, Oxford University Press, 1977, 1.141 páginas. Fonte: https://www.patternlanguage.com/
- [fato] Armadilha (Hillside, mesma página): uma linguagem de padrões sem uma sequência de uso tende a servir só para diagnóstico.

### 7. Desvio Positivo: quem, com os mesmos recursos, já resolve

**O que resolve:** achar a solução que já existe dentro da comunidade ou da organização, em quem enfrenta as mesmas barreiras e não tem recurso a mais.

**Passo a passo** [fato]. Fonte: Positive Deviance Initiative, *Basic Field Guide to the Positive Deviance Approach*, Tufts University, setembro de 2010, p. 6-9, https://static1.squarespace.com/static/5a1eeb26fe54ef288246a688/t/5a6eca16c83025f9bac2eeff/1517210135326/FINALguide10072010.pdf (link na página https://positivedeviance.org/get-started):
1. **Definir** o problema, as causas percebidas, as práticas comuns e o resultado desejado, com dados do tamanho do problema.
2. **Determinar** se há desviantes positivos: quem já tem o resultado desejado. **Critério de exclusão:** só quem enfrenta as mesmas ou piores barreiras e não tem recurso extra.
3. **Descobrir** a prática incomum por entrevista e observação. Aplicar de novo o critério de exclusão e separar o que é verdade mas inútil, porque depende de recurso que os outros não têm.
4. **Desenhar** atividades para que os outros pratiquem o comportamento descoberto.
5. **Acompanhar e avaliar** o tempo todo.
- [fato] O achado precisa dizer **como** a pessoa supera o problema, não só o que ela faz, e não pode depender de traço pessoal. Fonte: guia, p. 14, critério 5.
- [fato] Perguntas de entrevista do guia: como você conseguiu fazer isso; a maioria tem problema com isso, como você superou; pode mostrar como; conhece outras pessoas como você. Fonte: guia, p. 13.
- [fato] **Exemplo:** no Vietnã, no começo dos anos 1990, Jerry e Monique Sternin (Save the Children) aplicaram a ideia à desnutrição infantil. O piloto recuperou 93% das crianças e depois chegou a 5 milhões de famílias. Fonte: https://positivedeviance.org/background
- [dedução, possível] Na empresa pequena, isto equivale ao benchmarking interno de Camp (comparar unidades ou pessoas da própria casa), com o filtro extra de "mesmos recursos". O guia trata de mudança de comportamento em comunidades; não achei nele aplicação a software.

### Deduções que cruzam os autores
- [dedução, provável] Os cinco convergem em três movimentos: (a) descrever o próprio problema ou processo no nível de passo ou contradição antes de procurar fora (Camp, passo 3; Altshuller, fase de análise; Hickey, coluna do jeito atual); (b) procurar fora do próprio setor quem resolve a **mesma função** (Camp, processo genérico; Altshuller, técnica de outro ramo; Pólya, analogia); (c) trazer a prática, o "como", e adaptá-la ou melhorá-la, não copiar o resultado (Camp, "ir um passo além"; Hickey, "não é ir às compras"; Desvio Positivo, "como, não o quê"). Base: os achados das seções 1, 3, 4, 5 e 7.

## Divergências
- [fato] **Quantos passos tem o método de Camp:** ele diz 10 (entrevista de 1993). A Wikipédia, vista só no resultado da busca, fala em 12 etapas, e um guia de aquisições atribui a Camp uma versão de 12. A fonte mais próxima da origem é o próprio Camp: 10.
- [fato] **Quando começou:** Camp diz que a Xerox começou no fim de 1979 e início de 1980 e que o benchmarking só entrou no programa de qualidade em 1982 (seção "Camp"). A introdução do entrevistador diz que a alta direção o tornou padrão em 1981.
- [fato] **Tamanho do acervo de TRIZ:** Altshuller escreve "mais de 40 mil invenções" (1988). Artigos de terceiros falam em "mais de 2 milhões de patentes", e uma cronologia fala em 4 a 5 mil descrições em meados dos anos 1960. Vale a fala de Altshuller.

## Onde procurei e não achei
- Texto do livro de Camp de 1989: o Internet Archive tem o exemplar, mas só por empréstimo com login (não criei conta). A busca dentro do livro respondeu "item não disponível".
- Artigo completo da HBR de 1987: só o resumo está aberto.
- Entrevista de Camp à Emerald (página arquivada) e artigo "When only the best is good enough" (*Measuring Business Excellence*, vol. 1, nº 1, jan. 1997, p. 29-34, autora Marion Loveday): bloqueados (403) ou pagos.
- Série de Camp na revista *Quality Progress* (1989): não encontrada.
- Texto da Xerox sobre o caso L.L. Bean no site da própria Xerox: não encontrado.
- Página atual do código de conduta da APQC (apqc.org/bmkcode) e o blog da APQC sobre implantar benchmarking: bloqueados (403, verificação de navegador).
- Texto da lista e do dicionário de Pólya: não está aberto.
- Texto do capítulo 1 de *Design Patterns* (modelo de cada padrão, com a seção de usos conhecidos): não encontrado aberto.
- Altshuller aplicado a software ou a gestão, em texto dele: não encontrado.

## Fora da pergunta
- [fato] Camp diz que o benchmarking muda a cabeça de quem vai à visita: a pessoa aprende que outros fazem diferente. Ele trata isso como objetivo, não como efeito colateral. Fonte: entrevista de 1993, seção "Site visits as teaching method".

## Perguntas que ficaram para outra pesquisa
1. O que exatamente a Xerox trouxe do armazém da L.L. Bean (rota de separação, arrumação por giro, sistema): pede o capítulo do livro de Camp de 1989 ou o artigo completo da HBR de 1987.
2. Quais adaptações de TRIZ para negócios ou software têm fonte primária e resultado documentado.
3. Quais lugares abertos hoje reúnem "quem já resolveu" para software e processos de empresa pequena (catálogos de padrões, modelos prontos de n8n, repositórios abertos), com data.

---

## Páginas que abri e li
- https://people.well.com/user/bbear/camp.html (inteira; entrevista de Joe Flower com Camp, 1993)
- https://store.hbr.org/product/how-to-measure-yourself-against-the-best/87112 (resumo)
- https://openlibrary.org/isbn/0873890582.json
- https://vufind.katalog.k.utb.cz/Record/32314/Details
- https://archive.org/metadata/benchmarkingsear00camp
- https://archive.org/advancedsearch.php?q=creator%3A%28Camp%2C+Robert%29+AND+title%3Abenchmarking&fl%5B%5D=identifier&fl%5B%5D=title&fl%5B%5D=year&rows=50&output=json
- https://www.ebay.com/p/803294 (sumário e descrição)
- https://www.w-ilmu.intan.my/neuseal/Record/0000044883/Details (registro sem sumário)
- https://www.plant-maintenance.assetivity.com.au/books/0873890582.shtml (resenha, sem sumário)
- https://www.emerald.com/insight/content/doi/10.1108/eb025464/full/html (só a página de apresentação)
- https://archives.njit.edu/vhlib/cccc-materials/cccc-old-content/apqc/code.html
- https://www.apqc.org/blog/benchmarking-basics-know-rules-game
- https://raw.githubusercontent.com/matthiasn/talk-transcripts/master/Hickey_Rich/DesignInPractice.md (trechos de 0:41:05 a 0:43:23 e 0:56:48)
- https://www.altshuller.ru/triz/triz58.asp ; https://www.altshuller.ru/triz/technique1.asp ; https://www.altshuller.ru/triz/technique2.asp ; https://www.altshuller.ru/triz/standards.asp (trechos)
- https://cdn.penguin.co.uk/dam-assets/books/9780140124996/9780140124996-sample.pdf (folha de rosto, sumário, prefácio)
- https://en.wikipedia.org/wiki/How_to_Solve_It (só para saber onde procurar)
- https://www.hillside.net/patterns/about-patterns ; https://hillside.net/patterns/
- https://www.patternlanguage.com/
- https://positivedeviance.org/ ; https://positivedeviance.org/background ; https://positivedeviance.org/get-started
- Guia de campo do Desvio Positivo, PDF (inteiro)

## Só vi no resultado da busca
- Detalhe do armazém da L.L. Bean: um programa que punha os pedidos numa sequência para o separador andar o mínimo, citado num estudo de caso da ICMR (secundário). A página https://icmrindia.org/free%20resources/casestudies/xerox-benchmarking-6.htm deu 404 quando tentei abrir.
- Números de uma matéria em espanhol (revista Mercado, Argentina): eficiência 45% maior em dois meses e 60 funcionários despachando 33 mil pedidos por dia. Fonte única e secundária, não conferida.
- As fases de Camp como planejamento, análise, integração, ação e maturidade: texto das National Academies (https://nap.nationalacademies.org/read/22668/chapter/5), que não carregou ao abrir.
- A "regra de três" (um padrão só é padrão com três usos independentes), em relatório de oficina CHI 2003 (https://www.cs.kent.ac.uk/people/staff/saf/patterns/CHI2003WorkshopReport.doc): o resultado diz que é convenção de algumas coleções, não regra geral.
- As quatro fases da APQC (planejar, coletar, analisar, adaptar): páginas da APQC bloqueadas ao abrir.
- A Wikipédia atribui a Camp 12 etapas: https://en.wikipedia.org/wiki/Benchmarking
