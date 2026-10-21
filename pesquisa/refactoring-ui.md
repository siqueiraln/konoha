# Pesquisa: Quais são as técnicas documentadas de Steve Schoger e Adam Wathan (Refactoring UI) para transformar uma tela feita por programador, que funciona mas parece crua, numa tela boa, e como cada uma é feita, passo a passo?

**Tipo:** técnica (método de trabalho de pessoas reais) · **Para decidir:** o que ensinar a um agente de IA designer que melhora telas de painel administrativo · **Pedido por:** Tech Lead · **Data da pesquisa:** 2026-10-21

## Resposta curta

As técnicas existem, estão bem documentadas no material gratuito e quase todas vêm com passo a passo e um antes e depois. Isso é **quase certo**. O núcleo: hierarquia feita com cor e peso em vez de tamanho; tirar o destaque do que está em volta em vez de aumentar o principal; links sem cor quando quase tudo é link; ações em pirâmide (uma principal, poucas secundárias, as terciárias com cara de link); rótulo como último recurso; menos bordas; paleta de cinzas fixa; ícones no tamanho em que foram desenhados; mudanças pequenas e repetidas, uma por vez.

Do livro pago só li o sumário e três capítulos que eles mesmos abriram no site (com a nota de que são adaptados do livro). O resto vem de 2 artigos no Medium e 8 vídeos de redesign do Steve, lidos pela legenda automática.

## Sobre as fontes (ler antes)

- [fato] **O livro:** *Refactoring UI*, de Adam Wathan e Steve Schoger. É um PDF de 218 páginas com 50 capítulos, vendido em refactoringui.com a US$ 99 (Essentials) ou US$ 149 (Complete Package) (https://www.refactoringui.com/, lido em 2026-10-21). A página não dá a data de lançamento.
- [fato] **Ano: dezembro de 2018.** Quatro indícios independentes:
  - O Goodreads registra publicação em 11 dez. 2018 (https://www.goodreads.com/en/book/show/43190966-refactoring-ui).
  - O episódio 103 do Full Stack Radio, de 5 dez. 2018, ainda fala do livro como lançamento por vir (https://fullstackradio.com/103).
  - Os tweets de leitores no site oficial são de 10 e 11 dez. 2018. Calculei a data a partir do número de cada tweet, p.ex. `twitter.com/petersuhm/status/1072104828401266688`.
  - A resenha de Ben Nadel foi publicada em 17 dez. 2018 (https://www.bennadel.com/blog/3547-refactoring-ui-by-adam-wathan-and-steve-schoger.htm).
  Confiança: quase certo.
- [fato] **O artigo do Medium não é só do Steve.** "7 Practical Tips for Cheating at Design" é assinado por "Adam Wathan & Steve Schoger" na publicação Refactoring UI e saiu em 20 fev. 2018 (https://medium.com/refactoring-ui/7-practical-tips-for-cheating-at-design-40c736799886). A publicação tem um segundo artigo: "Redesigning Laravel.io", de 4 out. 2017 (https://medium.com/refactoring-ui/redesigning-laravel-io-c47ac495dff0). O Medium recusou o acesso direto (erro 403). Li os dois pelo leitor `r.jina.ai`, que devolve o texto da própria página com data e autoria.
- [fato] **O que veio do livro:**
  1. O sumário completo, com os 50 títulos de capítulo e a página de cada um (https://www.refactoringui.com/).
  2. Três capítulos que o site abre com a nota de que foram adaptados do livro e da série de vídeos: https://refactoringui.com/previews/building-your-color-palette, https://refactoringui.com/previews/labels-are-a-last-resort e https://refactoringui.com/previews/line-height-is-proportional. Achei os três endereços pelo arquivo da Wayback Machine; os três respondem hoje.
  3. O exemplo "Use fewer borders", que aparece na página de venda.
- [fato] **O que ficou sem acesso:** o resto do livro; os "dois capítulos grátis" (o botão do site pede e-mail e não preenchi formulário); os três vídeos pagos, entre eles "Building a data-focused dashboard" (17:20); e o áudio dos episódios 74 e 103 do Full Stack Radio (não baixei nem transcrevi os MP3).
- [fato] **Vídeos:** li as legendas automáticas em inglês, baixadas com yt-dlp. Não assisti às imagens: os antes e depois abaixo vêm da narração do Steve. Os minutos são o início do trecho de 30 s da legenda em que a fala aparece (precisão de cerca de 30 s).

---

## Técnicas

Cada técnica segue a mesma ordem: (1) o que resolve, (2) passo a passo, (3) exemplo deles, (4) armadilhas, (5) fonte. Tudo é **[fato]** com fonte, salvo o que vier marcado como **[dedução]**.

### 1. Hierarquia com cor e peso, não só com tamanho

1. **Resolve:** a página em que tudo parece igual, ou em que o importante foi resolvido só aumentando a letra.
2. **Passo a passo:**
   - Em vez de aumentar o que importa, deixe mais pesado; em vez de diminuir o secundário, deixe mais claro.
   - Use 2 ou 3 cores de texto: escura (não preta) para o principal, cinza para o secundário (ex.: data) e cinza mais claro para o acessório (ex.: rodapé).
   - Use 2 pesos: normal (400 ou 500) e destaque (600 ou 700).
3. **Exemplo:** antes, o importante maior e o secundário menor; depois, o importante em negrito e o secundário em cinza.
4. **Armadilhas:**
   - Peso abaixo de 400 em interface: só serve para título grande, porque é difícil de ler em tamanho pequeno. Para tirar o destaque, use cor mais clara ou letra menor.
   - Quando um texto cresce, ele ganha contraste e rouba atenção. Compense com um cinza mais claro, ainda acessível (vídeo Transistor, ~4:31 a 5:00).
   - Em 2026, num painel escuro, o Steve trocou o número da métrica de negrito para peso normal, porque o negrito parecia pesado (~26:00), e trocou peso médio por normal no escuro, porque ficava turvo (~44:30).
5. **Fonte:** Medium "7 Practical Tips", dica 1 (20 fev. 2018); vídeo "Refactoring UI: Transistor" (15 ago. 2019), https://www.youtube.com/watch?v=ZT4WRRhacWk; vídeo "Designing a dashboard with AI" (9 abr. 2026), https://www.youtube.com/watch?v=lQCWuOT5ENQ. Capítulos do livro "Size isn't everything" (p. 32) e "Balance weight and contrast" (p. 48): só o título, conteúdo não lido.

### 2. Tirar o destaque para destacar (agir no que está em volta)

1. **Resolve:** o item ativo ou principal que não se distingue, e a tentação de criar mais uma cor ou mais um negrito.
2. **Passo a passo:**
   - Em vez de escurecer ou engrossar o item ativo, clareie os inativos.
   - Use a diferença para o estado de passar o mouse: o item inativo escurece sob o cursor.
3. **Exemplo:** no Laravel.io, o menu tinha o item ativo em verde com fundo cheio. Primeiro virou texto verde com borda inferior de 2 px, que ficou difícil de ler. Depois, texto escuro igual aos outros, que ficou sem diferença. No fim, os inativos ficaram em cinza claro.
   - Na lista lateral de tags, tiraram o fundo e as bordas e puseram o texto direto no fundo da página. O selecionado deixou de ser escuro invertido e virou fundo um pouco mais claro com negrito.
   - No sistema interno da Resolute, as notas já postadas ficaram em destaque porque o campo de criar nota foi escondido atrás de um botão, que abre no lugar ao ser clicado (o vídeo chama de "progressive disclosure", ~9:30).
4. **Armadilha:** no menu do Laravel.io, a borda de destaque parecia solta no espaço. Resolveram com uma borda sutil embaixo do menu inteiro, que ancora a borda colorida.
5. **Fonte:** Medium "Redesigning Laravel.io" (4 out. 2017), seções "Restyling the Nav Bar" e "De-emphasizing the tag list"; vídeo "Refactoring UI: Resolute" (26 abr. 2018), https://www.youtube.com/watch?v=BMHUKij1yUE, ~9:30. Capítulo "De-emphasize to emphasize" (p. 39): só o título.

### 3. O título da página não precisa ser o maior texto

1. **Resolve:** o título padrão do framework (h1 enorme) que compete com o conteúdo que importa.
2. **Passo a passo:**
   - Escolha o tamanho pela prioridade do conteúdo, não pela tag HTML.
   - Diminua o título e o espaço em volta dele.
   - Se o tamanho já marca o título, tire o negrito.
3. **Exemplo:**
   - No Laravel.io, o título "Forum" caiu de 39 px para 24 px, com menos espaço vertical.
   - O artigo cita o painel do Baremetrics: o título da página tem 16 px, o mesmo tamanho do rótulo da métrica, e os números de receita têm 42 px.
   - Na Resolute, o título passou de negrito para peso normal (~13:30).
   - No painel de 2026, o título foi removido porque repetia o menu lateral (~14:31).
4. **Armadilha:** o título lateral "Tags" encolheu de 26 px para 12 px e ficou pequeno demais para parecer título. Corrigiram com negrito, caixa alta e espaço entre letras.
5. **Fonte:** Medium "Redesigning Laravel.io", seções "Reducing the Page Title Size" e "The Tags Sidebar"; vídeos Resolute e "Designing a dashboard with AI". Capítulo "Separate visual hierarchy from document hierarchy" (p. 46): só o título.

### 4. Nem todo link precisa de cor

1. **Resolve:** a tela em que quase tudo é link e todos são da cor de link, pesados e brigando entre si.
2. **Passo a passo:**
   - Em telas cheias de links, use o texto normal mais pesado no lugar da cor (o exemplo citado é o YouTube).
   - Nos títulos da lista: cinza escuro em negrito. No texto de prévia: cinza mais claro, peso normal.
   - Para um link secundário ("mostrar mais"), use texto escuro em negrito sobre um fundo cinza sutil, em vez de azul (Resolute, ~5:30).
   - Quando a marca é inacessível sobre branco, use uma versão mais escura da cor da marca (Resolute, ~7:01).
   - Título que é link externo: acrescente o ícone de "link externo" para mostrar que dá para clicar (Transistor, ~7:30 a 8:00).
3. **Exemplo:** antes, a lista de tópicos do Laravel.io tinha links verdes por toda parte; depois, títulos escuros em negrito e prévias em cinza.
4. **Armadilha:** a regra não vale para link no meio de um parágrafo. Ali o link precisa se destacar, e é por isso que o framework colore links por padrão.
5. **Fonte:** Medium "Redesigning Laravel.io", seção "The Thread List"; vídeos Resolute e Transistor. Capítulo "Not every link needs a color" (p. 109): só o título.

### 5. Ações em pirâmide: hierarquia antes de semântica

1. **Resolve:** a tela com vários botões do mesmo peso, ou coloridos pelo significado (verde é positivo, vermelho é apagar).
2. **Passo a passo:**
   - Classifique cada ação. A maioria das páginas tem uma ação principal, poucas secundárias e algumas terciárias, raramente usadas. Única citação literal deste relatório: "Every action on a page sits somewhere in a pyramid of importance."
   - Principal: óbvia, com fundo sólido e alto contraste.
   - Secundária: clara mas discreta, com contorno ou fundo de baixo contraste.
   - Terciária: fácil de achar mas sem chamar atenção, normalmente com estilo de link.
   - Ação destrutiva que não é a principal recebe tratamento secundário ou terciário. O vermelho grande e forte fica para quando ela é a principal, como numa janela de confirmação.
3. **Exemplo:**
   - Na Transistor, o "Disconnect" vermelho virou cinza suave, com peso maior e ícone, e foi para a ponta direita, longe do título, para evitar clique por engano. Ganhou uma borda leve para não ficar solto (~8:31 a 9:01).
   - Ainda na Transistor, o "Save" verde perdia para o botão de enviar imagem, que chamava mais atenção. A ação principal ganhou cinza escuro, porque a cor da marca era amarela, associada a aviso, e o botão de imagem passou a secundário invertido, com fundo cinza suave (~11:30 a 12:00).
   - No Bad About, ele deixa uma única ação principal por página, porque várias confundem; o "Sign in" virou secundário, com borda de 1 px (~8:31).
   - No Laravel.io, o menu verde roubava atenção porque era da mesma cor do botão principal "Create Thread". O menu ficou branco.
4. **Armadilhas:**
   - O leque de estilos semânticos do Bootstrap empurra para a escolha pelo significado.
   - Na Transistor, ele não fechou a posição do botão de enviar formulário: um teste antigo dizia que o lugar não importa, desde que seja sempre o mesmo, e alguém apontou um problema de acessibilidade no botão alinhado à direita. No vídeo, deixou à esquerda e disse que precisava pesquisar mais (~14:31 a 15:31).
5. **Fonte:** Medium "7 Practical Tips", dica 7; vídeos Transistor e "Refactoring UI: Bad About" (10 abr. 2018), https://www.youtube.com/watch?v=S6-q5BheEYU; Medium "Redesigning Laravel.io". Capítulo "Semantics are secondary" (p. 52): só o título.

### 6. Rótulo é último recurso (dados na tela)

1. **Resolve:** dados mostrados como `rótulo: valor`, todos com o mesmo destaque, sem hierarquia. É o caso de métrica difícil de ler.
2. **Passo a passo (capítulo aberto do livro):**
   - Veja se o formato já diz o que é o dado (e-mail, telefone, preço) ou se o contexto diz (o departamento embaixo do nome numa lista de funcionários). Nesses casos, tire o rótulo.
   - Quando não der, junte rótulo e valor numa frase: `12 left in stock` em vez de `In stock: 12`; `3 bedrooms` em vez de `Bedrooms: 3` (exemplos de dado do capítulo).
   - Quando o rótulo for necessário (vários dados parecidos que precisam ser comparados rápido, como num painel), trate-o como apoio: menor, com menos contraste, mais leve, ou uma mistura disso.
   - Quando a pessoa procura pelo rótulo (ficha técnica), destaque o rótulo, mas sem apagar o valor: basta o rótulo um pouco mais escuro que o valor.
3. **Exemplo (vídeos):**
   - Numa tabela de planos da WSS, cada célula repetia o rótulo. O rótulo foi para uma coluna própria e saiu das células; o vídeo diz que esse erro é comum em tabela de preços (~8:31).
   - No painel de 2026, a métrica perdeu o ícone decorativo e a seta de tendência virou "+" e "−" no próprio texto. O rótulo passou de caixa alta para minúscula, e a legenda do gráfico entrou no seletor, com quadradinhos de 4×4 px (~24:00 a 25:30 e ~37:01 a 37:30).
4. **Armadilha:** no caso da ficha técnica, apagar demais o valor. Ele continua sendo informação importante.
5. **Fonte:** https://refactoringui.com/previews/labels-are-a-last-resort (adaptado do livro, cap. "Labels are a last resort", p. 41); vídeo "Refactoring UI: WSS" (15 mai. 2018), https://www.youtube.com/watch?v=ZJj7uNdzPpM; vídeo "Designing a dashboard with AI".

### 7. Menos bordas

1. **Resolve:** a tela carregada e poluída por bordas.
2. **Passo a passo:** antes de pôr uma borda para separar, tente:
   - (a) uma sombra (box shadow);
   - (b) dois fundos levemente diferentes; se já houver fundo diferente e borda, tente tirar a borda;
   - (c) mais espaço entre os grupos.
3. **Exemplo:**
   - Na Transistor, um painel tinha borda e sombra. A borda saiu, porque sombra mais fundo levemente mais escuro já bastam. A parte de baixo ganhou fundo quase branco (~9:31 a 10:01).
   - No Laravel.io, quando cada cartão passou a ter um fundo só, os cartões puderam colar uns nos outros com a borda compartilhada: cabe mais informação e a lista vira um bloco único.
   - No WP Pusher, os campos ficaram cinza sobre branco, sem borda (~2:01).
   - No painel de 2026, os cartões saíram e entraram divisórias de 1 px em branco com 10% de opacidade. O espaçamento ficou dentro de cada célula, para a divisória vertical encostar nas linhas de cima e de baixo (~7:31 a 8:31 e ~27:00).
4. **Armadilha (o outro lado):** borda também serve para ancorar o que está solto, sem precisar de caixa.
   - Na Resolute, um botão alinhado à direita parecia flutuar e ganhou uma linha na largura do formulário inteiro (~8:30).
   - No menu do Laravel.io, a borda embaixo do menu inteiro ancorou a borda de destaque.
5. **Fonte:** Medium "7 Practical Tips", dica 4; https://www.refactoringui.com/ (exemplo da página de venda); vídeos Transistor, "Refactoring UI: WP Pusher Checkout Page" (21 mar. 2018, https://www.youtube.com/watch?v=5gdYHlYAKDY), Resolute e "Designing a dashboard with AI"; Medium "Redesigning Laravel.io", seção "Collapsing borders". Capítulo "Use fewer borders" (p. 206).

### 8. Separar seções pela cor do fundo da página

1. **Resolve:** as seções sem distinção entre si.
2. **Passo a passo:** escureça levemente o fundo da página e deixe as áreas de conteúdo em branco.
3. **Exemplo:**
   - No Laravel.io, o fundo ficou um pouco mais escuro e as seções brancas passaram a se destacar.
   - No Bad About, a lista de posts era cinza sobre branco e ficava apagada. Inverteram para página cinza e posts brancos, e a borda virou sombra (~6:00).
   - Na WSS, a tabela tinha perdido o contorno quando a foto de fundo saiu; ganhou fundo quase branco na página e uma sombra sutil (~6:31).
4. **Armadilhas:** nenhuma específica citada.
5. **Fonte:** Medium "Redesigning Laravel.io", seção "Changing the site background color"; vídeos Bad About e WSS.

### 9. Coluna lateral e navegação como conteúdo secundário

1. **Resolve:** a coluna lateral que compete com o conteúdo principal, e o menu lateral em que tudo tem o mesmo peso.
2. **Passo a passo:**
   - Tire o fundo e as bordas da lista lateral e ponha os itens direto sobre o fundo da página. O selecionado ganha fundo levemente mais claro e negrito (Laravel.io).
   - Se o público gosta de densidade, compacte: menos espaço entre itens e menos preenchimento no selecionado (Laravel.io).
   - No menu lateral da Resolute (~11:01 a 13:00):
     - aumente o texto e o espaço entre itens;
     - deixe os ícones mais leves que o texto;
     - marque o ativo com borda de 4 px à esquerda, fundo branco e ícone na cor da marca;
     - ponha uma borda à direita, para conter o menu e centralizar o miolo;
     - separe com uma divisória os links usados com frequência dos usados raramente.
   - Navegação por âncoras: um menu vertical fixo com um link por seção e a contagem de itens de cada uma. O ativo ganha fundo claro e um toque de cor à esquerda; os outros ficam mais claros (Bad About, ~9:31 a 10:00).
   - Em 2026: ícones inativos do menu em cinza 500 e ativo em branco (~54:33); barra superior e lateral na mesma cor do fundo (~10:30); menu lateral recolhido abaixo de 1024 px de largura (~56:30).
3. **Exemplo:** no Laravel.io, o botão "Create Thread" parecia desalinhado, mesmo encostado no topo da lista. A causa: a coluna lateral não tinha preenchimento e a lista tinha. Desceram a coluna. Depois inverteram as colunas só para testar e ficaram com a versão invertida, porque o botão ficou mais longe e a lista virou o foco.
4. **Armadilha:** uma tela usada todo dia pela equipe não deve mudar de estrutura; ali a mudança é só cosmética (Resolute, ~0:30).
5. **Fonte:** Medium "Redesigning Laravel.io", seções "The Tags Sidebar" e "Reversing the Layout"; vídeos Resolute, Bad About e "Designing a dashboard with AI".

### 10. Tabelas e comparação de dados

1. **Resolve:** a tabela difícil de varrer com os olhos e de comparar.
2. **Passo a passo:**
   - **WSS (~7:31 a 9:01):**
     - colunas independentes viram tabela com uma célula por dado, para as linhas de colunas diferentes ficarem alinhadas;
     - preenchimento generoso nas linhas, cerca de 60 px de altura por célula;
     - rótulo numa coluna própria, em vez de repetido;
     - títulos de seção numa linha própria, com fundo cinza sutil, sem bordas horizontais e mais baixa;
     - letra e largura máxima menores.
   - **Resolute (~3:30 a 7:01):**
     - informação que era quase uma tabela vira tabela de verdade, com uma coluna para as notas;
     - o autor da nota fica em texto mais claro;
     - borda de 2 px embaixo do cabeçalho;
     - etiqueta em forma de pílula só para grupos de etiquetas; para uma por linha, não;
     - o "X" que sugeria apagar (quando o item só é arquivado) virou caixa de marcar;
     - gravidade em texto vermelho, negrito e um pontinho vermelho;
     - o mesmo formato de data em toda a tela;
     - o botão de criar fica junto da lista quando a lista é curta.
   - **Painel de 2026 (~43:00 a 50:31):**
     - sem preenchimento externo, para as colunas das pontas alinharem com o resto da página;
     - cabeçalho sem caixa alta e em peso normal;
     - fonte monoespaçada um tamanho menor (11 px), porque ela parece maior que a comum;
     - etiquetas sem borda, só com fundo sutil e texto menor que o resto, porque a etiqueta já ocupa área;
     - etiqueta de status trocada por pontinho colorido quando isso comunica o mesmo.
3. **Exemplo:** na WSS, antes, as colunas de planos desalinhavam quando um item quebrava em duas linhas; depois, tabela com células, coluna de rótulos e linhas de seção.
4. **Armadilha (celular):** a tabela não cabe. Ele pesou abas (Shopify), colunas empilhadas (Slack, que daria rolagem demais) e escolheu rolagem horizontal, com pista visual de que dá para rolar (texto esmaecido ou cortado num ponto bom). Disse que faria um protótipo para sentir o uso (~12:30 a 13:30).
5. **Fonte:** vídeos WSS, Resolute e "Designing a dashboard with AI". O episódio 103 do Full Stack Radio tem a pergunta "How do you make complex tables look good, and how do you make them work on mobile?" (https://fullstackradio.com/103), mas não ouvi a resposta.

### 11. Rolagem: tirar a altura fixa e a rolagem dentro de rolagem

1. **Resolve:** a barra de rolagem estranha dentro de uma área de altura fixa, e o rolar que salta de ponto em ponto.
2. **Passo a passo:**
   - Tire o efeito de rolagem que pula de seção em seção.
   - Tire a altura máxima da tabela, para tudo, cabeçalho incluído, ficar numa página só com uma rolagem.
   - Junte as abas que levam a uma seção da página com as que trocam a vista, porque quem usa espera que aba troque a vista.
   - Depois disso, tire o texto de ajuda que só existia por causa da altura fixa.
3. **Exemplo:** na página de planos da WSS, antes, a tabela tinha altura fixa para caber na tela e criava uma barra de rolagem interna; depois, página única com uma só rolagem.
4. **Armadilha:** o efeito de rolagem pode funcionar numa página de marketing, mas não numa página de trabalho como essa.
5. **Fonte:** vídeo WSS, ~0:30 a 1:00 e ~7:31.

### 12. Espaço, largura e densidade

1. **Resolve:** a tela apertada, os campos longos demais e o conteúdo esticado em monitor grande.
2. **Passo a passo:**
   - **Largura:** limite a largura máxima (960 a 1024 px na Transistor, ~1:30; 960 px centralizado na Resolute, porque a tela é usada em monitores grandes, ~1:00).
   - **Formulário longo em duas colunas:** o título da seção ocupa 1/3 e os campos 2/3. O espaço livre recebe texto explicativo. A ideia veio do painel do Shopify (Resolute, ~1:31).
   - **Letra base de 16 px;** ao aumentar a letra, aumente também margens e preenchimento (Transistor, ~1:30 a 2:00).
   - **Campos e botões com 40 a 48 px de altura** (Transistor, ~10:31).
   - **Entre um campo e o rótulo seguinte,** cerca de metade da altura do campo: campo de 40 px, margem de 24 px (Resolute, ~3:01).
   - **Preenchimento horizontal maior que o vertical** nas seções (WP Pusher, ~7:31).
   - **Grade de 12 colunas:** navegação com 1/4 e conteúdo com 3/4; dentro do post, 2/3 e 1/3 (Bad About, ~9:00).
3. **Exemplo:** no Bad About, o painel do post ficou mais largo e ganhou espaço vertical generoso. A altura total caiu, porque o título parou de quebrar em várias linhas; depois tiraram o espaço entre os painéis (~5:02).
4. **Armadilha:** densidade depende do público. No Laravel.io, para desenvolvedores, eles reduziram o espaço de propósito, citando o Hacker News.
5. **Fonte:** vídeos Transistor, Resolute, WP Pusher e Bad About; Medium "Redesigning Laravel.io". Capítulos "Start with too much white space" (p. 56), "Establish a spacing and sizing system" (p. 60), "You don't have to fill the whole screen" (p. 65) e "Avoid ambiguous spacing" (p. 83): só o título.

### 13. Cor: paleta definida antes, cinzas fixos

1. **Resolve:** os 35 azuis quase iguais, os cinzas que mudam conforme o fundo, a cor clara demais para ler.
2. **Passo a passo (capítulo aberto do livro):**
   - A paleta tem três grupos: cinzas (8 a 10 tons), cor principal (5 a 10 tons) e cores de destaque, como vermelho, amarelo e verde para estados, também com vários tons.
   - Não use preto puro; comece num cinza bem escuro.
   - Não gere tons na hora com funções do tipo "lighten" ou "darken"; defina os tons antes.
   - Para montar uma escala:
     - escolha o tom base (um que funcione como fundo de botão);
     - escolha o mais escuro (texto) e o mais claro (fundo tingido), testando os dois num alerta;
     - chame-os de 900, 500 e 100;
     - preencha 700 e 300, depois 800, 600, 400 e 200.
   - Confie no olho, não nos números, mas evite criar tons novos.
3. **Exemplo:**
   - Na Transistor, alguns cinzas eram cores fixas e outros eram transparência, então o mesmo cinza parecia diferente em fundos diferentes. Trocou por uma paleta fixa de 9 a 10 cinzas (~2:31 a 3:31).
   - No Bad About, bastaram 3 cinzas: texto principal, texto secundário e ícones. Usou cinza neutro em vez de azulado, porque a marca é laranja (~11:30).
   - No WP Pusher, os cinzas ganharam um pouco da cor da marca, mais forte nos tons escuros (~9:00).
   - Em 2026, trocou os cinzas azulados por cinzas neutros e tirou o índigo, padrão de IA (~4:30). Usou variações de vermelho e verde, como rosa no lugar do vermelho, e voltou atrás no verde-limão por ficar parecido com o amarelo (~29:30 a 31:01).
4. **Armadilhas:**
   - **Texto cinza sobre fundo colorido** fica ruim. O efeito do cinza no branco é só contraste reduzido. Sobre cor, use branco com menos opacidade, ou escolha à mão uma cor do mesmo matiz do fundo, ajustando saturação e luminosidade.
   - **Contraste:** confira com uma ferramenta.
     - No Laravel.io, o verde claro não passava na regra de acessibilidade (WCAG 2.0) e foi escurecido.
     - No Bad About, o botão laranja com texto branco reprovava; virou um tom mais claro com texto escuro (~7:30).
     - Na Transistor, alertas com fundo escuro e texto branco viraram fundo suave com texto escuro (~13:30).
5. **Fonte:** https://refactoringui.com/previews/building-your-color-palette (adaptado do livro, caps. "You need more colors than you think" e "Define your shades up front", p. 123 e 129); Medium "7 Practical Tips", dica 2; vídeos Transistor, Bad About, WP Pusher e "Designing a dashboard with AI"; Medium "Redesigning Laravel.io".

### 14. Tipografia

1. **Resolve:** texto difícil de ler, tamanhos aleatórios, caixa alta ilegível.
2. **Passo a passo:**
   - **Entrelinha proporcional (capítulo aberto do livro):** texto estreito usa cerca de 1,5; texto largo pode precisar de até 2. Letra pequena pede entrelinha maior; título grande pode usar 1.
   - **Caixa alta:** aumente o espaço entre as letras (Laravel.io; Bad About, ~3:30). Em 2026, no painel, ele preferiu minúsculas nos rótulos, por achar caixa alta difícil de ler (~25:01).
   - **Largura de leitura:** 70 a 80 caracteres por linha (Tuple, ~1:31).
   - **Menu:** não use negrito para marcar o item ativo, porque o texto muda de largura ao trocar de página. Use só a cor (Transistor, ~4:00).
   - **Tamanhos da escala:** evite tamanhos soltos como 12,5 px ou 13 px (painel de 2026, ~20:32 e ~41:30).
   - **Sistema interno:** use as fontes do próprio sistema operacional, que não precisam ser baixadas (Resolute, ~15:30).
3. **Exemplo:** o título "Tags" de 12 px ficou legível como título com negrito, caixa alta e espaço entre letras (Laravel.io).
4. **Armadilha:** ao trocar de fonte, os tamanhos e pesos não se transferem; é preciso reajustar (WSS, ~11:00; WP Pusher, ~10:01).
5. **Fonte:** https://refactoringui.com/previews/line-height-is-proportional (adaptado do livro, cap. p. 105); Medium "Redesigning Laravel.io"; vídeos Bad About, "Refactoring UI: Tuple" (13 jun. 2018, https://www.youtube.com/watch?v=RC9cYdbQ-_c), Transistor, Resolute, WSS e "Designing a dashboard with AI". Capítulos "Establish a type scale" (p. 88), "Keep your line length in check" (p. 99) e "Use letter-spacing effectively" (p. 115): só o título.

### 15. Ícones no tamanho em que foram desenhados, e mais leves que o texto

1. **Resolve:** o ícone ampliado que fica grosseiro e o ícone que pesa mais que o texto ao lado.
2. **Passo a passo:**
   - Ícone desenhado para 16 a 24 px não deve ser ampliado 3 ou 4 vezes. Mantenha o tamanho e ponha o ícone dentro de uma forma (um círculo) com cor de fundo.
   - Em 2026, ele pediu os ícones no quadro de 16×16 px para os quais foram desenhados (~5:31).
   - Ícone sólido ao lado de texto: deixe-o mais claro que o texto, e de tamanho visual parecido (Bad About, ~1:30; Resolute, ~12:01; painel de 2026, ~54:33).
   - Ícone decorativo que não ajuda: tire (métricas do painel de 2026, ~24:00).
3. **Exemplo:** na Transistor, o ícone da seção foi para dentro de um círculo e o texto ganhou um recuo, para todo o texto alinhar numa mesma linha vertical (~6:00 a 6:30).
4. **Armadilha:** ícones simples ampliados parecem amadores, segundo ele (WSS, ~4:00).
5. **Fonte:** Medium "7 Practical Tips", dica 5; vídeos WSS, Transistor, Bad About, Resolute e "Designing a dashboard with AI". Capítulo "Everything has an intended size" (p. 181): só o título.

### 16. Sombras com deslocamento vertical, em duas camadas

1. **Resolve:** a sombra borrada, sem direção de luz.
2. **Passo a passo:**
   - Em vez de muito borrão e espalhamento, desloque a sombra para baixo, como uma luz que vem de cima. Vale também para sombra interna em campos.
   - Para uma sombra mais natural, use duas camadas: uma maior e mais borrada, outra curta e escura. É a técnica que ele aponta no Stripe.
3. **Exemplo:** no WP Pusher, o cartão do formulário trocou a borda por uma sombra de duas camadas (~9:30 a 10:01).
4. **Armadilha:** no painel de 2026 e no vídeo com Claude Code, ele aponta que sombra junto com borda de cor sólida fica turva e prefere borda com transparência ("Designing with Claude Code", 20 mar. 2026, https://www.youtube.com/watch?v=lkKGQVHrXzE, ~5:31).
5. **Fonte:** Medium "7 Practical Tips", dica 3; vídeo WP Pusher. Capítulos "Emulate a light source" (p. 150) e "Shadows can have two parts" (p. 163): só o título.

### 17. Bordas de destaque para dar cor a uma tela sem graça

1. **Resolve:** a tela sem personalidade, para quem não sabe ilustrar.
2. **Passo a passo:** ponha um retângulo colorido:
   - na lateral de um alerta;
   - embaixo ou ao lado do item ativo do menu;
   - no topo da página inteira;
   - no topo dos painéis (Resolute: 4 px, no lugar de uma barra pesada, ~2:01).
3. **Exemplo:** na Resolute, a barra de título dos painéis saiu, e a separação ficou por conta de uma borda de 4 px na cor da marca.
4. **Armadilha:** para escolher cor sem se perder, eles recomendam limitar as opções, por exemplo com a busca por cor do Dribbble.
5. **Fonte:** Medium "7 Practical Tips", dica 6; vídeos Resolute e Tuple (~3:00). Capítulo "Add color with accent borders" (p. 195).

### 18. O importante primeiro: metadados para baixo, mais leves

1. **Resolve:** o cartão ou a linha em que o metadado compete com o título.
2. **Passo a passo:**
   - Leve o bloco de metadados do topo para baixo.
   - Tire o fundo cinza do bloco.
   - Diminua a letra alguns pixels e clareie a cor.
   - Aproxime as etiquetas do título, para o olho não pular de canto a canto.
   - Inverta as etiquetas escuras para claras.
   - Tire o fundo escuro da contagem de comentários e ponha um ícone.
   - Troque o avatar padrão por um mais discreto.
   - Junte nome e data com um ponto separador, embaixo do conteúdo (Bad About, ~1:30; Resolute, ~10:32).
3. **Exemplo:** na lista de tópicos do Laravel.io, antes, um cabeçalho cinza no topo de cada cartão com quem respondeu e as etiquetas; depois, o título em cima e os metadados embaixo, discretos.
4. **Armadilha:** ao tirar o fundo do bloco, o texto "respondeu há x minutos" passou a competir com a prévia. Resolveram diminuindo e clareando esse texto.
5. **Fonte:** Medium "Redesigning Laravel.io", seções "Putting important content first" até "A more subtle default avatar"; vídeos Bad About e Resolute.

### 19. Agrupar o que trabalha junto e separar o que só parece junto

1. **Resolve:** os elementos vizinhos que dão a impressão errada de serem uma coisa só, e os blocos que deviam ser um só.
2. **Passo a passo:**
   - **Laravel.io:** o campo de busca, logo acima do botão "Create Thread", parecia ser o título do novo tópico. A busca foi para o cabeçalho e ganhou ícone de lupa.
   - **WSS (~3:02 a 4:00 e ~6:01):**
     - os cartões eram de dois grupos: atalhos e opções com prazo, estas as mais importantes;
     - o vídeo os junta numa faixa com duas linhas, com os atalhos sem destaque (sem ícone, letra menor);
     - os links do menu que pertenciam à escola, mas pareciam globais, mudaram de lugar.
   - **Painel de 2026:**
     - o seletor de datas personalizado foi para o mesmo contêiner dos períodos fixos, com uma pequena divisória (~19:03);
     - o indicador "ao vivo" entrou no menu de ambiente, e a etiqueta separada saiu (~22:31).
3. **Exemplo:** os descritos acima.
4. **Armadilhas:** nenhuma específica citada.
5. **Fonte:** Medium "Redesigning Laravel.io", seção "Relocating the Search Field"; vídeos WSS e "Designing a dashboard with AI".

### 20. Como começar e como iterar (processo)

1. **Resolve:** não saber por onde começar, ou refazer tudo do zero.
2. **Passo a passo, como aparece no material gratuito:**
   - **Mudança pequena e cosmética, sem reinventar.** No Laravel.io, pouco mais de 20 ajustes pequenos e repetidos, sem refazer a marca nem o site. Na Resolute, nada estrutural, porque a equipe usa a tela todo dia (~0:30).
   - **Redesenhar o estado atual antes de mexer.** Ele refaz a tela atual na ferramenta de design (Sketch) e compara antes e depois no fim (WSS, ~1:00; WP Pusher, ~0:32). Em 2026, pediu ao Claude Code que guardasse a versão antiga numa página "/old" para comparar no fim (~3:33).
   - **Primeiro as mudanças globais que não quebram nada,** depois de cima para baixo. Considere que a tela usa um modelo compartilhado com outras (Transistor, ~1:01; painel de 2026, ~9:31).
   - **Resolver o pedaço mais complexo primeiro** e levar as mudanças aos parecidos (Transistor, ~5:30; Resolute, ~3:30).
   - **Isolar um item,** tirá-lo da tela para ajustar sem distração e devolvê-lo depois (Bad About, ~0:31).
   - **Uma coisa por vez** (painel de 2026, ~28:30).
   - **Testar alternativas lado a lado** com as cores que já existem antes de criar uma nova; inverter o layout só para ver e decidir pelo olho (Laravel.io).
   - **Inspiração em exemplos reais,** como galerias de páginas (pages.xyz), Fonts In Use e o Dribbble filtrado por cor (WP Pusher, ~4:30; Bad About, ~12:32; Tuple, ~3:31).
   - **Responsivo por último,** comparando opções (WSS, ~11:00 em diante; painel de 2026, ~56:00).
3. **Exemplo:** o Laravel.io inteiro é o caso: 20 e poucos passos, cada um com o motivo.
4. **Armadilhas:**
   - Não existe um único design certo; muitas vezes é escolher o que parece melhor (Laravel.io).
   - No painel de 2026, ele lista os sinais de tela feita por IA que corrigiu: cinzas muito saturados, contêineres para tudo e o índigo (~60:02).
5. **Fonte:** Medium "Redesigning Laravel.io"; vídeos citados. Capítulos de "Starting from Scratch": "Start with a feature, not a layout" (p. 7), "Detail comes later" (p. 10), "Don't design too much" (p. 13), "Choose a personality" (p. 17) e "Limit your choices" (p. 24). Só o título; o conteúdo do livro sobre começar não foi lido. Uma resenha no Goodreads atribui ao livro a ideia de começar com espaço demais e ir tirando, mas é um terceiro e não conferi no livro.

---

## Achados soltos que valem registro

- [fato] Os três vídeos pagos do pacote são "Designing a complex form interface" (11:13), "Building a data-focused dashboard" (17:20) e "Styling a text-focused landing page" (12:08) (https://www.refactoringui.com/). Não tive acesso.
- [fato] O blog da Tailwind Labs (https://tailwindcss.com/blog) lista só lançamentos de produto: versões do Tailwind, Headless UI, Heroicons, Catalyst, Tailwind Plus. Nenhum post de técnica de design.
- [dedução, provável] As técnicas acima foram ensinadas em telas parecidas com painel administrativo nestes casos: o sistema interno da Resolute (formulários, tabelas, menu lateral, notas), a página de integrações da Transistor (painel de app), a tabela de planos da WSS (inclusive a rolagem interna), a lista com coluna lateral do Laravel.io (muitos links) e o painel de 2026. Base: as descrições dos próprios vídeos e artigos citados acima.

## Onde procurei e não achei

- Medium, acesso direto: erro 403. Li pelo leitor r.jina.ai.
- Twitter "Design Tips" (https://twitter.com/i/moments/994601867987619840): a página diz que o conteúdo não existe mais.
- Os "dois capítulos grátis" do site: o botão pede e-mail. Não preenchi.
- O conteúdo dos capítulos pagos (fora os três abertos): não encontrado aberto em fonte oficial.
- Gravações das palestras na SmashingConf SF 2019 e na CSS Day 2019: achei só as páginas do evento, sem vídeo aberto.
- Áudio dos episódios 74 (12 out. 2017, "Tactical Design Advice for Developers") e 103 (5 dez. 2018) do Full Stack Radio: não transcrito. Não existe transcrição no feed nem na página.
- Página "launch-details" do site, no arquivo da Wayback: 404.

## Fora da pergunta

- [fato] Steve Schoger e Adam Wathan têm hoje um produto chamado **ui.sh**, descrito como skills para agentes de programação: Claude Code, Codex, Cursor e outros. A skill `design` diz guiar layout, hierarquia, cor, espaço, tipografia e componentes, e conferir o resultado em vários tamanhos de tela. A instalação é `npx @uidotsh/install design --token=[token]`, e o acesso é por convite (https://ui.sh/ e https://ui.sh/skills/design). O vídeo de 9 abr. 2026 termina indicando o ui.sh para pedir convite (~60:31). Não li o conteúdo das regras.
- [fato] Vários resultados de busca apontam para PDFs do livro em sites sem relação com os autores (por exemplo `partnernews.mambu.com/...Refactoring Ui Book.pdf`). Não abri nenhum.

## Perguntas que ficaram para outra pesquisa

1. O que dizem os capítulos pagos que mais pesam para painel: "Start with a feature, not a layout", "Don't design too much", "Semantics are secondary", "Avoid ambiguous spacing", "Establish a spacing and sizing system" e "Not every link needs a color"? Exige comprar o livro, ou que o dono autorize informar um e-mail para os dois capítulos grátis.
2. O que o vídeo pago "Building a data-focused dashboard" (17:20) ensina? Exige a compra.
3. O que Steve responde no Full Stack Radio 103 sobre tabelas complexas e sobre várias ações secundárias numa página? Exige baixar o MP3 (media.transistor.fm/38996a81/88e6cbc2.mp3) e transcrever, com autorização para o download.
4. O que as regras da skill `design` do ui.sh contêm? Acesso por convite.

---

## Páginas que abri e li

- https://www.refactoringui.com/ (página de venda: sumário, pacotes, exemplo "Use fewer borders"; HTML baixado e lido inteiro)
- https://refactoringui.com/previews/building-your-color-palette
- https://refactoringui.com/previews/labels-are-a-last-resort
- https://refactoringui.com/previews/line-height-is-proportional
- https://medium.com/refactoring-ui/7-practical-tips-for-cheating-at-design-40c736799886 (pelo leitor r.jina.ai)
- https://medium.com/refactoring-ui/redesigning-laravel-io-c47ac495dff0 (pelo leitor r.jina.ai)
- https://medium.com/refactoring-ui e https://medium.com/@refactoringui (lista dos artigos: são só os dois acima)
- Legendas automáticas completas, com data de publicação tirada dos dados do vídeo:
  - https://www.youtube.com/watch?v=ZJj7uNdzPpM (WSS, 15 mai. 2018)
  - https://www.youtube.com/watch?v=BMHUKij1yUE (Resolute, 26 abr. 2018)
  - https://www.youtube.com/watch?v=ZT4WRRhacWk (Transistor, 15 ago. 2019)
  - https://www.youtube.com/watch?v=S6-q5BheEYU (Bad About, 10 abr. 2018)
  - https://www.youtube.com/watch?v=5gdYHlYAKDY (WP Pusher, 21 mar. 2018)
  - https://www.youtube.com/watch?v=RC9cYdbQ-_c (Tuple, 13 jun. 2018)
  - https://www.youtube.com/watch?v=lQCWuOT5ENQ ("Designing a dashboard with AI", 9 abr. 2026)
- Legenda lida em parte (busca por trechos de dicas): https://www.youtube.com/watch?v=lkKGQVHrXzE ("Designing with Claude Code", 20 mar. 2026)
- Lista de vídeos do canal: https://www.youtube.com/@steveschoger/videos (8 vídeos)
- https://www.goodreads.com/en/book/show/43190966-refactoring-ui (data e autores)
- https://fullstackradio.com/103 (página do episódio, sem áudio) e o feed https://feeds.transistor.fm/full-stack-radio (datas dos episódios 74 e 103)
- https://www.bennadel.com/blog/3547-refactoring-ui-by-adam-wathan-and-steve-schoger.htm (só a data de publicação)
- https://tailwindcss.com/blog (lista de posts)
- https://ui.sh/ e https://ui.sh/skills/design
- Índice da Wayback Machine para refactoringui.com (lista de endereços arquivados)

## Só vi no resultado da busca

- https://smashingconf.com/sf-2019/speakers/steve-schoger/ (palestra "Refactoring UI: Practical Interface Solutions That Go A Long Way")
- https://www.sitepoint.com/premium/tech-talks/css-day-2019/refactoring-ui/
- https://fullstackradio.com/74
- https://www.vice.com/en/article/refactoring-ui-fixes-bad-websites
- https://www.genbeta.com/multimedia/este-youtuber-arregla-webs-mal-disenadas-desarrolladores-aprendan-ui
- https://digitalsynopsis.com/design/refactoring-ui-ux-design-tips/
- https://poweroverthepixel.dctc.edu/7-practical-tips-for-cheating-at-design-refactoring-ui-medium/
- https://simon-frey.com/links/category/design/7-practical-tips-for-cheating-at-design
- https://refactoringui.gumroad.com/l/LsTNA
- https://www.dev.to/ladybugpodcast/design-for-developers
- https://v1.tailwindcss.com/resources
