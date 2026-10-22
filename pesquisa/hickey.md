# Pesquisa: O que Rich Hickey ensina, de forma documentada, para distinguir o simples do fácil ao escolher uma solução de software, e como aplicar isso passo a passo antes de construir?

**Tipo:** técnica (método de trabalho de uma pessoa real) · **Para decidir:** como ensinar o agente Arquiteto a avaliar soluções para o dono de um CRM (Supabase, React, n8n) que não é programador · **Pedido por:** Tech Lead · **Data:** 2026-10-21

## Resposta curta

Hickey separa duas perguntas que costumam ser misturadas. **Simples** quer dizer "não entrelaçado": dá para verificar olhando se uma peça está amarrada a outra. **Fácil** quer dizer "perto de mim": já instalado, já conhecido, dentro do que eu já sei fazer. Por isso é sempre relativo a quem fala. A escolha deve ser julgada pelo **artefato** (o sistema rodando, mudado e consertado por anos), não pela **construção** (o conforto de quem escreve hoje). Quem escolhe só pelo fácil começa rápido e vai ficando lento, até cada ciclo virar refazer o que já foi feito.

O passo a passo para antes de construir não está em "Simple Made Easy" (2011). Está em "Hammock Driven Development" (2010) e, mais detalhado, em "Design in Practice" (2023): descrever a situação sem dizer qual é o problema; diagnosticar o problema por trás do pedido; escrever o problema numa frase; listar o que o usuário quer conseguir, sem dizer como; montar uma **matriz de decisão**. A matriz põe na primeira coluna o "não fazer nada / o que já existe", nas outras as alternativas, critérios escolhidos para aquele problema e cores para o julgamento. Por fim, dormir sobre a decisão antes de codar.

**Confiança:** *quase certo* para "Simple Made Easy" e "Design in Practice" (duas fontes cada: transcrição de terceiro + notas oficiais do InfoQ, ou + slides oficiais). *Provável* para a redação exata de "Hammock Driven Development" (uma transcrição de terceiro, que não conferi assistindo ao vídeo).

**Como ler os minutos:** vêm da transcrição de terceiro (repositório `matthiasn/talk-transcripts` no GitHub, feita por voluntários, **não é oficial**). No "Simple Made Easy" conferi os minutos contra as notas com minuto do InfoQ, que hospeda o vídeo oficialmente, e batem com até 1 minuto de diferença. Nas outras palestras conferi só que a duração do vídeo oficial bate com o fim da transcrição. **Não assisti aos vídeos.**

Nota de formato: este relatório traz **uma** citação literal (seção 8, passo 2, conferida contra os slides oficiais). O resto é paráfrase com o endereço exato (minuto ou página). Aspas fora dela marcam títulos, termos ou traduções minhas, não as palavras dele.

---

## As fontes principais (conferidas)

- [fato] **"Simple Made Easy"**, Strange Loop 2011. Vídeo no canal oficial "Strange Loop Conference" no YouTube (https://www.youtube.com/watch?v=SxdOUGdseq4), enviado em 02/09/2021, 61 min 38 s. Também está no InfoQ (https://www.infoq.com/presentations/Simple-Made-Easy/), duração 1:01:26, com a data 20/10/2011 ao lado de "Recorded at" e notas com minuto. O InfoQ não tem transcrição. A transcrição de terceiro diz "Sept 2011" (https://github.com/matthiasn/talk-transcripts/blob/master/Hickey_Rich/SimpleMadeEasy.md). As datas divergem: o evento foi em setembro de 2011 (ver "Só vi no resultado da busca") e 20/10/2011 deve ser a publicação no InfoQ. [dedução, provável]
- [fato] **"Hammock Driven Development"** (o slide de abertura também diz "Step Away from the Computer"), Clojure/Conj, outubro de 2010. Vídeo no canal oficial ClojureTV (https://www.youtube.com/watch?v=f84n5oFoZBc), enviado em 16/12/2012, 39 min 49 s. Transcrição de terceiro: https://github.com/matthiasn/talk-transcripts/blob/master/Hickey_Rich/HammockDrivenDev.md (termina em 39:37).
- [fato] **"Design in Practice"**, Clojure/Conj 2023 (abril de 2023). Vídeo no canal ClojureTV (https://www.youtube.com/watch?v=c5QF2HjHLSE), enviado em 12/05/2023, 60 min 45 s. **Slides oficiais** em PDF: https://download.clojure.org/presentations/DesignInPractice.pdf . Transcrição de terceiro com o texto dos slides: https://github.com/matthiasn/talk-transcripts/blob/master/Hickey_Rich/DesignInPractice.md
- [fato] **"Simplicity Matters"**, keynote da RailsConf 2012. Vídeo no canal Confreaks (https://www.youtube.com/watch?v=rI8tNMsozo0), enviado em 01/05/2012, 36 min 53 s. Não conferi se a Confreaks é a gravadora oficial do evento. Transcrição de terceiro: https://github.com/matthiasn/talk-transcripts/blob/master/Hickey_Rich/SimplicityMatters.md (avisa que os primeiros 50 s do vídeo são vinheta).
- [fato] **"The Language of the System"**, Clojure/Conj 2012 (novembro de 2012). ClojureTV (https://www.youtube.com/watch?v=ROor6_NGIWU), enviado em 28/02/2013. Transcrição: https://github.com/matthiasn/talk-transcripts/blob/master/Hickey_Rich/LanguageSystem.md
- [fato] **"Spec-ulation"**, Clojure/Conj 2016 (dezembro de 2016). ClojureTV (https://www.youtube.com/watch?v=oyLBGkS5ICk), enviado em 01/12/2016. Transcrição: https://github.com/matthiasn/talk-transcripts/blob/master/Hickey_Rich/Spec_ulation.md
- [fato] **"A History of Clojure"**, Rich Hickey, *Proc. ACM Program. Lang.* 4, HOPL, artigo 71, junho de 2020, 46 páginas, DOI 10.1145/3386321 (metadados conferidos na Crossref: publicado em 12/06/2020). O link oficial em https://clojure.org/about/history (https://download.clojure.org/papers/clojure-hopl-iv-final.pdf) hoje redireciona para a ACM, que me bloqueou com uma verificação anti-robô (não tentei passar). Li a cópia do mesmo endereço oficial guardada no Internet Archive em 04/06/2020: https://web.archive.org/web/20200604182156/https://download.clojure.org/papers/clojure-hopl-iv-final.pdf

---

## As ideias e técnicas

### 1. Simples × fácil

**O que resolve:** a conversa sobre tecnologia fica sem critério porque as pessoas dizem "simples" quando querem dizer "eu já conheço".

**Como ele descreve:**
- [fato] *Simples* vem de raízes que significam "uma dobra / uma trança". O contrário, *complexo*, quer dizer "trançado junto". Pensar no software como dobrado junto ou não é o ponto central da palestra. Fonte: Simple Made Easy, transcrição 00:01:21; notas do InfoQ 2:02 e 2:30.
- [fato] Simples não é "ter uma coisa só" nem "interface com uma operação só". Contar peças é diferente de ver entrelaçamento. O que importa é não haver entrelaçamento. Fonte: transcrição 00:03:19 a 00:05:16; InfoQ 4:12.
- [fato] Simples é **objetivo**: dá para ir olhar se há ligações. Fonte: transcrição antes de 00:05:16; InfoQ 4:49.
- [fato] *Fácil* vem de "estar perto" e tem três sentidos: (a) perto fisicamente (instalado, à mão); (b) perto do que eu já conheço (familiar); (c) perto da minha capacidade de entender. Fácil é **relativo**: fácil para quem? Fonte: transcrição 00:05:16 a ~00:08:44; InfoQ 5:16, 5:58, 8:17, 8:44.
- [fato] Os dois primeiros sentidos dependem de nós (instalar, estudar). O terceiro não: ninguém fica muito mais inteligente, então o jeito de trazer a coisa para perto é simplificá-la. Fonte: transcrição 00:22:35; InfoQ 22:35 e 23:19.

**Exemplo dele:** [fato] parênteses do Lisp. Não estão "à mão" (editor sem suporte) nem são familiares, e isso a pessoa resolve. Mas também não são simples, porque o mesmo símbolo serve para chamada, agrupamento e estrutura de dados. Esse acúmulo de funções é culpa de quem desenhou a linguagem. Fonte: transcrição 00:24:48.

**Armadilhas que ele aponta:**
- [fato] Querer que tudo seja familiar impede aprender algo novo. Fonte: transcrição ~00:07:03; InfoQ 7:03.
- [fato] O mercado e os empregadores também valorizam os dois primeiros sentidos de fácil porque isso torna o programador substituível. Fonte: transcrição 00:09:06 a 00:11:36; InfoQ 10:06.

### 2. "Complect" (entrelaçar) × compor

**O que resolve:** dá nome ao que torna um sistema difícil de entender e mudar.

**Como ele descreve:**
- [fato] Hickey recupera o verbo arcaico *complect*: entrelaçar, trançar, emaranhar. É daí que vem a complexidade, e o melhor é não fazer desde o começo. *Compor* é o oposto: pôr coisas lado a lado. Fonte: Simple Made Easy 00:31:36 e 00:33:07; InfoQ 31:36 e 33:08. Repetido em Simplicity Matters 0:16:10.
- [fato] Separar em módulos não garante simplicidade. Módulos que não se chamam podem continuar entrelaçados, porque um presume coisas sobre o outro. O que importa é o que cada parte "pode saber" da outra: só a abstração combinada. Partição e camadas são **possíveis** com peças simples, mas não as tornam simples. Fonte: Simple Made Easy 00:33:35 a 00:35:38; InfoQ 33:08 e 34:30.
- [fato] Ele pede para criar um "radar de entrelaçamento": olhar o software procurando ligações entre coisas que poderiam ser independentes. Fonte: Simple Made Easy 00:58:14.

**Exemplo dele:** [fato] o mesmo conjunto de tiras, uma vez solto e uma vez trançado. O conteúdo é igual e só a segunda figura é difícil de entender. Fonte: 00:31:36. [fato] Em Simplicity Matters, uma lista em que a ordem tem significado (profundidade, largura, altura) amarra cada item ao seguinte e se espalha por todo lugar que a usa. Inserir um campo no meio (nome, e-mail → nome, telefone, e-mail) quebra quem usava. Um conjunto (set), onde a ordem não importa, evita isso. Fonte: Simplicity Matters 0:23:59 e 0:24:59.

**Armadilha:** [fato] não se deixar enganar pela organização do código (classes separadas que "conversam bonito"). Na prática, uma pode presumir algo escondido da outra. Fonte: Simple Made Easy ~00:34:31.

### 3. Construção × artefato (julgar pelo que roda, não pelo que se digita)

**O que resolve:** tira da avaliação o conforto de quem escreve hoje e põe o que importa a longo prazo.

**Como ele descreve:**
- [fato] Programamos com construções (linguagens, bibliotecas), mas o que entregamos é o artefato: o programa que roda por muito tempo e recebe coisas novas. Desempenho, confiabilidade e capacidade de mudar são do artefato. Deve-se avaliar as construções pelo artefato que produzem, não por quantos caracteres se digitou. Fonte: Simple Made Easy 00:09:06 a 00:12:14; InfoQ 9:05, 9:36 e 11:36.
- [fato] As perguntas do longo prazo, na paráfrase dele: faz o que deve? tem qualidade? dá para confiar? dá para consertar? dá para mudar quando vier requisito novo? Fonte: InfoQ 11:36; transcrição ~00:11:36.
- [fato] Complexidade **incidental** é a que veio da ferramenta escolhida, não do problema que o usuário pediu. Ele brinca que "incidental" é latim para "culpa sua". Fonte: Simple Made Easy 00:19:36; InfoQ 19:35.
- [fato] Como só conseguimos "malabarizar" poucas coisas ao mesmo tempo, é preciso decidir quantas delas serão complexidade do problema e quantas incidental. Fonte: Simple Made Easy 00:22:35 a 00:24:48; InfoQ 24:24.

**Exemplo dele:** [fato] o castelo de tricô contra o castelo de Lego. Testes e ferramentas de refatoração não tornam o castelo de tricô mais fácil de mudar que o de Lego. Fonte: Simple Made Easy 00:19:36 a 00:21:30.

**Armadilhas:**
- [fato] "Programação de guard-rail": todo defeito encontrado em produção passou nos testes e no verificador de tipos. Testes e tipos são rede de proteção, não dizem para onde ir. Mudar exige raciocinar sobre o programa (raciocínio informal, não prova). Fonte: Simple Made Easy 00:14:07 e 00:15:32; InfoQ 14:35, 15:45 e 16:08. Repetido no fechamento (00:58:14).
- [fato] Velocidade: quem foca no fácil corre mais no começo e vai ficando lento, até cada ciclo ser gasto refazendo. Quem foca no simples também pode começar rápido, mas precisa pensar antes. Fonte: Simple Made Easy 00:17:14; InfoQ 17:35, 18:08 e 18:50.
- [fato] Em Simplicity Matters, "o software que já escrevemos" é o elefante na sala, que passa a dominar o que dá para fazer depois de certo tamanho. A agilidade que vem de um sistema simples ("agilidade de arquitetura") vale mais que qualquer processo. Fonte: Simplicity Matters 0:07:31 e 0:09:33.
- [fato] Ele critica o princípio do Manifesto Ágil que define simplicidade como maximizar o trabalho não feito, porque mede pelo esforço de quem faz e não por quanto o resultado está entrelaçado. Instalar um pacote pronto que é um emaranhado ("gem install hairball") reduz o trabalho hoje e não há como tirá-lo depois. Simplificar dá trabalho, e o retorno é mudar mais com menos esforço no longo prazo. Fonte: Simplicity Matters 0:14:21 e 0:22:02.

### 4. A lista do que entrelaça e do que é mais simples

**O que resolve:** uma tabela de consulta para reconhecer peças que trazem complexidade.

**Como ele descreve:** [fato] slide "What's in your Toolkit?", com as colunas complexidade e simplicidade. Ele avisa que a coluna da direita é "mais simples", não "puramente simples", e que não rotulou as colunas como ruim e bom. Fonte: Simple Made Easy 00:28:50; InfoQ 28:50.

[fato] O que cada item entrelaça (slide "The Complexity Toolkit", 00:39:28; InfoQ 39:27) e a alternativa mais simples (00:28:50 e "The Simplicity Toolkit", 00:42:55; InfoQ 43:50):

| Complexo | O que ele entrelaça, segundo Hickey | Mais simples |
|---|---|---|
| Estado (variável que muda) | tudo o que toca; mistura valor e tempo | valores (imutáveis) |
| Objetos | estado, identidade e valor | valores |
| Métodos | função e estado (e às vezes espaço de nomes) | funções e namespaces |
| Variáveis / vars | valor e tempo | referências gerenciadas (também complexas, mas menos) |
| Herança | tipos entre si | polimorfismo "à la carte" (protocolos, type classes) |
| Switch / pattern matching | vários pares "quem faz / o que acontece", num lugar só e fechado | polimorfismo à la carte |
| Sintaxe | significado e ordem | dados |
| Laços imperativos, fold | o que fazer e como fazer (fold: a ordem) | funções de conjunto |
| Atores | o que será feito e quem fará | filas |
| ORM (mapeamento objeto-relacional) | ele só exclama, sem detalhar | manipulação declarativa de dados (SQL, LINQ, Datalog) |
| Condicionais espalhadas | as regras com a estrutura do programa | regras (sistema declarativo de regras) |
| Inconsistência (ex.: consistência eventual) | obriga a pensar em coisas separadas ao mesmo tempo | transações e valores |

- [fato] Sobre estado: um método que devolve resultados diferentes para os mesmos argumentos "vaza" a complexidade para quem o chama, e esconder a variável lá dentro não resolve. Só se contém o estado atrás de uma interface realmente funcional (mesma entrada, mesma saída). Ele frisa que o tema não é concorrência, é conseguir entender o programa. Fonte: Simple Made Easy 00:35:38; InfoQ 35:40.
- [fato] Sobre informação: dados devem ficar como dados (mapas, conjuntos), não embrulhados em objetos ou em mapeamento objeto-relacional. Isso amarra a lógica à representação e impede ferramentas genéricas. Fonte: Simple Made Easy 00:56:10; InfoQ 56:06 e 57:00.
- [fato] Primeiro passo prático: escolher as peças mais simples disponíveis. Há motivos para sair dessa lista, mas não há motivo para não começar por ela. Fonte: Simple Made Easy 00:42:55 a 00:47:21.
- [fato] Complexidade de **ambiente** (programas disputando memória e CPU) é inerente e não é culpa do programador. Ele diz não ter solução pronta para ela. Fonte: Simple Made Easy 00:47:21; InfoQ 47:22.

### 5. Desenhar peças simples: quem, o quê, quando, onde, por quê, como

**O que resolve:** como separar uma peça nova que você mesmo vai construir.

**Passo a passo, como ele descreve** (Simple Made Easy 00:49:20 a 00:56:10; InfoQ 49:17 a 56:06):
1. [fato] Para cada coisa que vai decidir, pergunte qual é o aspecto "quem", "o quê", "quando", "onde", "por quê" e "como". Isso ajuda a desmontar. Abstrair é afastar-se dos detalhes físicos, não esconder coisas. E a atitude é "não sei e não quero saber" do que é da outra parte. Fonte: 00:49:20.
2. [fato] **O quê:** as operações, dadas como conjuntos pequenos de funções com nome. São especificações, não implementações, e devem ser bem menores do que se costuma fazer. Não misturar com o "como". Fonte: 00:50:39.
3. [fato] **Quem:** os dados e entidades. Montar componentes recebendo as subpartes como argumento, não fixá-las por dentro. Ter mais subcomponentes do que o habitual, e achar cinco componentes num trabalho é bom sinal. Fonte: 00:52:41.
4. [fato] **Como:** a implementação, ligada ao resto por polimorfismo, cada uma como uma "ilha". Fonte: 00:53:45.
5. [fato] **Quando e onde:** se A chama B diretamente, A precisa saber onde B está e quando chamá-lo. A fila elimina isso. Fonte: 00:54:40.
6. [fato] **Por quê:** as políticas e regras. Costumam ficar espalhadas pelo programa, o que impede mostrá-las ao cliente. Melhor juntá-las fora, num sistema declarativo ou de regras. Fonte: 00:55:34.

**Armadilha:** [fato] simplificar costuma resultar em **mais** peças. Ele prefere muitas peças retas e soltas a poucas amarradas num nó, porque as soltas são mais fáceis de mudar. Fonte: Simple Made Easy 00:59:53; InfoQ 59:53.

### 6. Simplificar o que já existe (desembaraçar)

- [fato] Às vezes é preciso simplificar o problema ou o código de outra pessoa. O trabalho é desembaraçar: seguir para onde cada fio vai e rotular tudo. Ele diz que isso é assunto para outra palestra e não detalha. Fonte: Simple Made Easy 00:57:24; InfoQ 57:20.
- Não encontrado: uma palestra ou texto dele dedicado ao passo a passo de simplificar um sistema existente (procurei na lista de transcrições do repositório citado; nenhum título trata disso).

### 7. Hammock Driven Development (pensar no problema antes de resolver)

**O que resolve:** os maiores problemas de software são de concepção errada (não entender o que se está fazendo), e esses não são pegos por testes nem por tipos. O lugar mais barato de corrigir um defeito é no desenho. Fonte: HDD 02:55.

**Passo a passo, como ele descreve:**
1. [fato] **Diga o problema** em voz alta ou por escrito ("estou resolvendo este problema, que é..."). Ele viu muito sistema em que ninguém nunca escreveu isso. Fonte: HDD 10:38.
2. [fato] **Entenda o problema:** o que você sabe (fatos, requisitos, restrições, contexto); o que você sabe que não sabe; e procure **outras soluções para problemas parecidos**. Escreva tudo. Fonte: HDD 11:45.
3. [fato] **Seja crítico:** procure defeitos e custos na **sua** solução. Se a folha não tem pontos de interrogação, faltou um passo. Fonte: HDD 14:17.
4. [fato] **Mais entrada:** leia sobre o tema de forma ampla e específica, artigos inclusive. Desmonte as soluções dos outros (na sua cabeça). Fonte: HDD 16:12.
5. [fato] **Troca (tradeoff) de verdade:** só existe se você comparou pelo menos duas soluções e escreveu o bom e o ruim de cada. Chamar de "tradeoff" as partes ruins da sua solução não é tradeoff. Fonte: HDD 18:07.
6. [fato] **Foco**, longe do computador. Fonte: HDD 18:55.
7. [fato] A **mente acordada** é boa em analisar e criticar, mas fica presa na melhor opção local. A **mente de fundo** (o sono, principalmente) faz as conexões e a estratégia, como as abstrações. Pensar muito durante o dia é o que "agenda" o problema para ela. Fonte: HDD 21:10, 23:37 e 25:48.
8. [fato] **Carregar o problema:** como só cabem cerca de 7±2 coisas na cabeça, escreva todas as partes e percorra a lista várias vezes. Depois feche os olhos e recorde sem nada à frente ("tempo de olho da mente"). Fonte: HDD 28:19.
9. [fato] **Espere:** durma sobre a decisão pelo menos uma noite, se for importante. Se travar, alterne com outro projeto em vez de ficar parado. Fonte: HDD 32:22.
10. [fato] **Capture** a ideia que vier ao acordar, mesmo que seja de outro projeto. Fonte: HDD 35:22.
11. [fato] **Experimente:** analise mais ou escreva o código para testar a ideia. Uma resposta pequena é um bom sinal. Ele diz que não está defendendo o modelo cascata. Fonte: HDD 36:02.
12. [fato] **Você vai errar:** quando os fatos mudarem, refaça a análise e mude de ideia sem se desculpar. Fonte: HDD 38:04.

**Exemplo dele:** [fato] "Precisamos de um banco NoSQL" como resposta a um problema, sem dizer quais características do problema levam até ela. Fonte: HDD 11:45 e 14:17.

**Armadilhas que ele aponta:**
- [fato] Lista de funcionalidades, mesmo vinda do cliente, não garante que resolve o problema. É preciso cavar até o problema e reconciliá-lo com o pedido. Contornar um problema não é resolvê-lo. Fonte: HDD 05:16 a 08:36.
- [fato] Ele chama a palestra de relato de experiência, sem método nem ciência. Fonte: HDD 00:59 a 01:01. [fato] Em 2023 ele próprio diz que as palestras anteriores deixaram a prática "subespecificada" e que não se trata de pedir duas semanas de "tempo de rede" no começo. Fonte: Design in Practice, transcrição 0:00:26 (slide "Objective - Demystify Design", página 2 dos slides oficiais).

### 8. Design in Practice: as fases e a matriz de decisão

**O que resolve:** transforma o "pensar antes" em atividades concretas, que geram algo visível e cabem como tarefas no gerenciador de projetos. O progresso do desenho é medido por quanto o entendimento aumentou e pelas decisões tomadas com o porquê, não por uma lista de verificação. Fonte: Design in Practice 0:00:26 e 0:18:48; slides oficiais, páginas ~2 e ~15.

**Ferramentas de base:**
- [fato] Escrever faz parte de pensar (não é arquivo para a posteridade). Usar palavras precisas, sem apelidos de projeto, porque um apelido não fica "errado" quando você muda de ideia. Manter um **glossário** num lugar só. Fonte: 0:03:28, 0:04:48 e 0:08:38.
- [fato] **As quatro perguntas** (do professor jesuíta dele), usadas em toda fase: onde você está, para onde vai, o que você sabe, o que precisa saber. Desenvolvedores costumam responder só as duas primeiras, que são as da reunião diária, e pulam o porquê. Fonte: 0:13:33 e 0:14:59.
- [fato] **Método socrático:** examinar a ideia sem paixão. Você não é a sua ideia. Fonte: 0:11:36.
- [fato] Toda tarefa grande tem quatro partes: título, descrição, problema e abordagem. Fonte: 0:16:42 e 0:18:12.

**Passo a passo (as fases, slide "Phases", 0:21:30; página ~16 dos slides oficiais, conferido):**
1. [fato] **Descrever** a situação: relatos, pedidos, erros, contexto, num parágrafo. **Não** dizer qual é o problema. Afirmação que já embute a causa vira "fulano diz que...". Exemplo dele: anotar "o paciente tem dor de cabeça", não "tem um tumor". Fonte: 0:22:46 e 0:23:55; página ~18.
2. [fato] **Diagnosticar.** Para defeitos: mais de uma hipótese, testadas uma de cada vez. A lógica serve para descartar. Preferir a hipótese que mais reduz o espaço do problema (reproduzir num pedaço pequeno). Antes de rodar o experimento, monte a tabela onde o resultado vai entrar e pergunte se, preenchida, ela responderia à dúvida. Fonte: 0:24:51, 0:26:14 e 0:28:48. Para pedidos de funcionalidade: ir do pedido até o problema, perguntando qual é a intenção do usuário (não o como) e o que está no caminho dele. Fonte: 0:30:00. Citação literal conferida no slide oficial (página ~23): **"'we don't have feature X' is never a valid problem statement"**. Exemplo dele: a tela sensível ao toque no carro, que ninguém pediu para ajustar o ventilador dirigindo.
3. [fato] **Delimitar:** escrever o problema de forma sucinta, como objetivo do usuário não atendido + causa. Sem sintomas e sem remédio. Trocar o título da tarefa de sintoma para problema e revisar a frase quando o entendimento mudar. Ele diz que esse é o artefato mais importante. Fonte: 0:31:36 e 0:32:16; página ~24.
4. [fato] **Direção (estratégia):** abordagens de alto nível, por exemplo dentro ou fora do processo, biblioteca ou aplicação, comprar ou construir, modificar ou acrescentar, automático ou manual (dar ao usuário uma ferramenta para ele mesmo fazer). Saem desta fase: os casos de uso, a matriz de decisão estratégica, o escopo e a abordagem escrita na tarefa principal. Fonte: 0:34:20.
   - [fato] **Casos de uso**: só o que o usuário quer conseguir, sem o como. O problema fica na célula A1, e a coluna "como" fica em branco até haver solução. Fonte: 0:36:53 e 0:37:51.
5. [fato] **Matriz de decisão** (ele chama de coração da palestra; 0:39:08 a 0:52:02; páginas ~29 a ~40 dos slides):
   - Usar planilha compartilhada, não texto corrido, porque o texto põe tudo em fila e dificulta o contraste.
   - **A1**: a decisão a tomar e para qual problema.
   - **Colunas = abordagens.** Se você está mudando algo que já existe, a primeira coluna é o que existe hoje, o "não fazer nada" (slide oficial, página ~33, conferido). Depois, o que outros fizeram na mesma situação e as suas primeiras ideias. Não é "ir às compras": a melhor resposta muitas vezes é uma coluna nova, que nasce da comparação.
   - **Linhas = critérios** (meios de julgar, não características): servir ao problema (vindo dos casos de uso), custos (tempo, esforço, dinheiro), riscos, compatibilidade, complexidade etc. Escolhidos para cada problema, nunca de uma lista fixa, e ordenados pelo que mais diferencia as opções.
   - **Células:** como aquela abordagem atende àquele critério, em palavras (não sim/não nem nota). Sem julgamento no texto. O julgamento vai só na **cor de fundo**: sem cor = neutro; amarelo = algum problema; vermelho = bloqueia ou não resolve; verde = particularmente bom (página ~35, conferido).
   - Pôr "?" em qualquer lugar onde houver dúvida.
   - **Dicas do que evitar** (slide "DM: Tips", página ~38, conferido): coluna toda verde (sinal de que você está se justificando); colunas que não se diferenciam (falta um critério); linhas exaustivas ou de modelo; link como conteúdo principal da célula; comentários escondidos; critérios escritos como pergunta (atrapalha procurar os "?"). Fonte: 0:49:14.
   - **Exemplo dele:** [fato] como deixar novatos usarem funções matemáticas do Java em Clojure. As colunas eram: não fazer nada (melhorar o acesso à documentação), importação estática, gerar o código automaticamente a partir do Java (a que escolheram) e escrever à mão. Fonte: 0:56:48.
6. [fato] **Desenho (tática):** as mesmas matrizes, mais leves (ele fala em exercícios de 15 minutos), para cada decisão de implementação. Também diagramas, preencher a coluna "como" dos casos de uso e, se a implementação mostrar obstáculos, reduzir o escopo ou voltar de fase **dizendo que voltou**. Fonte: 0:53:18 e 0:55:25.
   - [fato] **Diagramas:** desenhe o problema, não só a solução (por exemplo, um "?" onde ainda não se sabe como uma informação chega de um lugar a outro). Fonte: 0:57:35.
7. [fato] **Construir:** quem chegou aqui sabe por que faz, sabe como e confia que vai funcionar. Ele afirma que o resultado sai menor e mais geral. Dica: não construir no mesmo dia em que teve a ideia (slide oficial, página ~45, conferido). Fonte: 0:58:24.
- [fato] **Decidir** (de fato, decidir o escopo: fazer ou não, cortar os 20% que nenhuma abordagem cobre) pode acontecer em qualquer fase. Fonte: 0:21:30.

**Armadilhas:**
- [fato] "Iterativo" quer dizer "refazer". Ele prefere "incremental". Ter uma ordem não é ser cascata. Fonte: 0:19:23.
- [fato] Não transformar as técnicas em lista obrigatória (fazer o design de Hickey marcando itens): use o que fizer o entendimento avançar. Fonte: 0:18:48.

### 9. Separar as funções dentro de um sistema de várias partes (The Language of the System)

Relevante para integrações (ex.: n8n ligando banco e serviços externos), por dedução minha. Os fatos:
- [fato] Ao montar sistemas, manter separados **transformar**, **mover**, **rotear** e **lembrar** (guardar). Cada um tem uso legítimo, mas juntos numa peça só deixam de ser fáceis de entender e de combinar. Fonte: The Language of the System 00:29:11.
- [fato] Fila desacopla duas coisas: quem envia não precisa saber quem recebe, nem se o recebedor está no ar. Mensagem direta exige as duas. Fonte: 00:32:10.
- [fato] Serviços simples fazem uma coisa só. O risco é querer que façam "um pouco mais", o que quebra a simplicidade (ex.: fila que passa a cuidar de durabilidade, ZooKeeper usado como banco). Fonte: 00:46:17.
- [fato] Entre serviços, o que trafega deve ser dado. Ao escolher um formato, compare critérios como extensibilidade e autodescrição. Ele cita que JSON não é extensível. Fonte: 00:12:16.

### 10. Mudar sem quebrar: crescer × quebrar (Spec-ulation)

- [fato] "Mudança" não diz nada. Ou a coisa **cresceu** (passou a entregar mais, a exigir menos, ou corrigiu algo sem mudar o que entrega e exige), ou **quebrou** (passou a exigir mais, a entregar menos, ou usou o mesmo nome para outra coisa). Fonte: Spec-ulation 0:22:11, 0:24:14 e 0:25:55.
- [fato] Acrescentar a uma coleção é crescer; remover é sempre quebrar. Fonte: 0:27:56 (título do slide).
- [fato] No artigo HOPL, ele diz que tratou mudança que quebra como extremamente ruim e a evitou com rigor no Clojure, para ser uma ferramenta estável para profissionais. Fonte: A History of Clojure, páginas 71:27 e 71:36.

### 11. O que o texto HOPL (2020) acrescenta

- [fato] Ele chama o trabalho típico de "sistemas de informação": adquirir, transformar, guardar, analisar e mostrar fatos sobre atividade humana, com toda a irregularidade dela. Exemplo dele: a regra de exceção de um agendador de músicas ("twofer Tuesdays"), e ele diz que exceções assim estão em toda parte. Fonte: A History of Clojure, página 71:2.
- [fato] Ele diz que o problema número um enfrentado pelos programadores era a complexidade da programação imperativa e com estado, e que os sistemas grandes ficavam cada vez mais difíceis de mudar. Fonte: páginas 71:2 e 71:3.
- [fato] Lição que tirou dos bancos de dados: o modelo principal de informação não deve morar dentro de um programa aplicativo; a informação dura mais que qualquer programa; as construções da linguagem não estão no centro do desenho do sistema. Fonte: página 71:4.
- [fato] Ele passou os dois primeiros anos formando a justificativa (o "porquê") antes da versão pública e considera isso parte importante do trabalho. Fonte: página 71:4.
- [fato] Ele confessa ter defendido tipos estáticos nos anos 90 sem olhar os custos (tradeoffs) deles. Fonte: página 71:2.

---

## Achados de dedução (ligação com o pedido)

- [dedução, provável] O que o dono descreve ("solução rápida que depois sai cara de manter") corresponde ao que Hickey chama de escolher pelo fácil (à mão, familiar) e não pelo simples. A partir de: Simple Made Easy 00:17:14 (o gráfico de velocidade) e Simplicity Matters 0:22:02 ("gem install hairball").
- [dedução, possível] Para a integração com o Google Agenda que ficou difícil de entender, as ferramentas do próprio Hickey que se aplicam são três: a pergunta "o que está entrelaçado com o quê" (seções 2 e 4), a separação transformar/mover/rotear/lembrar (seção 9) e a matriz com a coluna "o que existe hoje" (seção 8). Não verifiquei a integração. Isto só aponta qual técnica dele trata de cada aspecto.
- [dedução, quase certo] Para escolher entre soluções, a técnica mais operacional que ele documenta é a matriz de decisão de "Design in Practice". "Simple Made Easy" dá o critério (entrelaçamento) e o vocabulário, mas não um procedimento passo a passo para escolher. A partir de: Simple Made Easy 00:49:20 (ele diz que não sabe explicar totalmente como se faz, que é o trabalho de desenhar) e Design in Practice 0:00:26 (ele diz que as palestras antigas deixaram a prática subespecificada).

## Onde procurei e não achei

- ACM Digital Library (https://dl.acm.org/doi/10.1145/3386321): bloqueio anti-robô; não tentei contornar. Li a cópia do Internet Archive do PDF oficial.
- Transcrição oficial de qualquer uma das palestras: não encontrei. O InfoQ não oferece. As transcrições usadas são de voluntários.
- Conferência dos minutos assistindo aos vídeos: não feita. Conferi só a duração e, no Simple Made Easy, as notas com minuto do InfoQ.
- Palestra ou texto de Hickey com o passo a passo de "simplificar um sistema existente": não encontrado (ele diz que seria outra palestra, Simple Made Easy 00:57:24).
- Critério numérico ou fórmula de Hickey para medir simplicidade: não encontrado. Ele trata o tema como sensibilidade ("radar") e como verificação de ligações, sem números.

## Fora da pergunta

- [fato] Em Design in Practice (0:28:48), Hickey indica a palestra de Stuart Halloway "Debugging with the Scientific Method" (novembro de 2015) para o método científico aplicado a defeitos. Não abri.
- [fato] Ele recomenda dois livros: *How to Solve It*, de Pólya (HDD 08:36), e *The Socratic Method: A Practitioner's Handbook*, de Farnsworth (Design in Practice 0:11:36). Não abri.

## Perguntas que ficaram para outra pesquisa

1. Como está montada hoje a integração com o Google Agenda no Konoha (o que fala com o quê, onde mora cada regra), em mapa de sistema atual, para depois aplicar a lista do que entrelaça?
2. O que Stuart Halloway ensina em "Debugging with the Scientific Method" (2015), passo a passo?

---

## Páginas que abri e li

- https://www.infoq.com/presentations/Simple-Made-Easy/ (página e notas com minuto)
- https://raw.githubusercontent.com/matthiasn/talk-transcripts/master/Hickey_Rich/SimpleMadeEasy.md (inteira) e a página do GitHub https://github.com/matthiasn/talk-transcripts/blob/master/Hickey_Rich/SimpleMadeEasy.md
- https://raw.githubusercontent.com/matthiasn/talk-transcripts/master/Hickey_Rich/HammockDrivenDev.md (inteira)
- https://raw.githubusercontent.com/matthiasn/talk-transcripts/master/Hickey_Rich/DesignInPractice.md (inteira)
- https://download.clojure.org/presentations/DesignInPractice.pdf (texto extraído; conferi os slides citados)
- https://raw.githubusercontent.com/matthiasn/talk-transcripts/master/Hickey_Rich/SimplicityMatters.md (trechos 0:07:31 a 0:26:05)
- https://raw.githubusercontent.com/matthiasn/talk-transcripts/master/Hickey_Rich/LanguageSystem.md (trechos 00:12:16, 00:29:11 a 00:32:10, 00:46:17)
- https://raw.githubusercontent.com/matthiasn/talk-transcripts/master/Hickey_Rich/Spec_ulation.md (trecho 0:22:11 a 0:27:56)
- Cabeçalhos de https://raw.githubusercontent.com/matthiasn/talk-transcripts/master/Hickey_Rich/ProblemSolving.md (só o cabeçalho; não li o conteúdo)
- https://api.github.com/repos/matthiasn/talk-transcripts/contents/Hickey_Rich (lista de transcrições)
- https://clojure.org/about/history
- https://web.archive.org/web/20200604182156/https://download.clojure.org/papers/clojure-hopl-iv-final.pdf (texto extraído; li as páginas 71:2 a 71:4, 71:27, 71:36 e 71:42 e procurei termos no resto)
- https://api.crossref.org/works/10.1145/3386321 (metadados)
- Metadados (canal, data de envio, duração) das páginas do YouTube: https://www.youtube.com/watch?v=SxdOUGdseq4 , https://www.youtube.com/watch?v=f84n5oFoZBc , https://www.youtube.com/watch?v=c5QF2HjHLSE , https://www.youtube.com/watch?v=rI8tNMsozo0 , https://www.youtube.com/watch?v=ROor6_NGIWU , https://www.youtube.com/watch?v=oyLBGkS5ICk (não assisti aos vídeos)

## Só vi no resultado da busca

- Datas da Strange Loop 2011 (18 a 20 de setembro de 2011, St. Louis), em anúncios na lista do Google Groups: https://groups.google.com/g/strange-loop/c/lvmSXCBMI9c e https://groups.google.com/g/strange-loop/c/eOWtB03uIrE
- https://en.wikipedia.org/wiki/Rich_Hickey
- https://dl.acm.org/doi/10.1145/3386321 (abri, mas parou na verificação anti-robô; não li o conteúdo)
