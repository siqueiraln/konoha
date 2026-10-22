# Pesquisa: técnicas de John Ousterhout (A Philosophy of Software Design) para enxergar e reduzir complexidade

**Tipo:** técnica (método de trabalho de uma pessoa real) · **Para decidir:** como ensinar o agente Arquiteto a avaliar, antes de construir, onde mais uma mudança mexe e se a solução está ficando complexa · **Pedido por:** Tech Lead · **Data:** 2026-10-21

## Resposta curta

Ousterhout não tem um "processo" fechado. Ele dá um **diagnóstico** (3 sintomas e 2 causas de complexidade), **princípios de desenho** (módulos profundos, esconder informação, módulo um pouco geral, puxar a complexidade para baixo, eliminar casos de erro, "design it twice"), uma **lista de sinais de alerta** (red flags) para conferir e um **ciclo de prática** (dois desenhos, escolher, codar, procurar sinais de alerta, revisar, revisão por outros). Para "mexer num lugar quebra outro" as peças centrais são o sintoma *amplificação de mudança*, a causa *dependências* e o sinal *vazamento de informação / decomposição temporal*. Confiança: **quase certo** quanto ao que está aqui, porque vem quase todo das notas de aula dele em Stanford. O passo a passo detalhado de "design it twice" e o capítulo novo "Decide What Matters" estão no livro e no extrato gratuito que **não abri** (ver "Onde procurei e não achei").

**Como li as fontes:** as páginas HTML passaram por um extrator automático que resume o conteúdo. Os dois PDFs de slides (aposd.pdf e wrapup.pdf de 2024) eu li direto, página por página. Tudo o que está abaixo é paráfrase. A única citação literal foi conferida no slide.

**De onde veio cada coisa:** nada veio do texto do livro. Tudo veio de material gratuito: a página do livro em Stanford, as notas e slides do curso CS 190 (Winter 2018 e Winter 2024), a discussão pública com Robert Martin no GitHub (set/2024 a fev/2025) e o resumo de uma entrevista em podcast (abril/2025). A palestra no Google (2018) só foi confirmada como existente: **não tenho os minutos**.

---

## Edições do livro

- [fato] A 2ª edição saiu em **julho de 2021**. Mudou pouco: entrou o capítulo novo "Decide What Matters", o capítulo 6 ("General-Purpose Modules are Deeper") foi refeito e entraram comparações com *Clean Code* em dois capítulos. O próprio autor diz que, para quem tem a 1ª edição, talvez não valha comprar a 2ª. Fonte: https://web.stanford.edu/~ouster/cgi-bin/aposd.php (página atualizada em 26/02/2025).
- [fato] Ele deixou de graça um PDF com os dois capítulos novos e as comparações com *Clean Code*: https://web.stanford.edu/~ouster/cgi-bin/aposd2ndEdExtract.pdf (13,9 MB, modificado em 16/11/2021, conferido por cabeçalho HTTP, **não aberto**).
- [fato] Traduções: alemã (O'Reilly, out/2021) e chinesa (nov/2024). Fonte: a mesma página de Stanford.
- [dedução, provável] 1ª edição: 2018, Yaknyam Press, ISBN 978-1732102200. As listagens de livraria divergem no dia (6/abr ou 17/ago de 2018). Só vi isso em resultados de busca e não abri as páginas. A descrição do podcast do Google diz que, na palestra de agosto de 2018, ele "acabara de publicar" a 1ª edição.
- [dedução, provável] Numeração dos capítulos citada abaixo (ex.: cap. 11 "Design It Twice", cap. 8 "Pull Complexity Downwards"): veio de anotações de leitores, não do sumário oficial. Não achei o sumário em fonte primária aberta.

---

## As técnicas

### 1. Diagnóstico: 3 sintomas e 2 causas de complexidade

**O que resolve:** dar nome ao problema antes de discutir a solução. Complexidade, para ele, é tudo na *estrutura* do sistema que torna difícil entender ou mudar o sistema.

**Passo a passo (como ele descreve):**
1. Meça a complexidade *aparente*, a que o desenvolvedor sente no momento de mexer, e no caso comum. Ela não acompanha o tamanho nem o número de funções. **Quem julga é quem lê o código, não quem escreveu.** [fato] Notas "The Nature of Complexity", CS 190 Winter 2018: https://web.stanford.edu/~ouster/cgi-bin/cs190-winter18/lecture.php?topic=complexity
2. Procure os três sintomas [fato, mesma fonte]:
   - **Amplificação de mudança (change amplification):** uma mudança simples exige mexer em muitos lugares.
   - **Carga cognitiva:** é preciso saber muita coisa para fazer a mudança.
   - **Desconhecidos desconhecidos (unknown unknowns):** a informação necessária é difícil de achar, ou você nem sabe que precisa dela.
3. Ache as duas causas [fato, mesma fonte]:
   - **Dependências:** código acoplado; mudar um pedaço obriga a mudar o outro.
   - **Obscuridade:** não está claro como funciona nem por quê. O oposto é "óbvio": o primeiro palpite do leitor sobre o comportamento está certo.
4. Remédio: reduzir dependências com desenho em módulos e deixar estrutura e comportamento óbvios [fato, mesma fonte]. Nos slides de 2024 ele resume que o objetivo geral é reduzir complexidade, com as duas causas como subitens [fato, slide 1 de https://web.stanford.edu/~ouster/cs190-winter24/slides/wrapup.pdf, lido direto].

**Exemplo dele:** as notas de 2018 não trazem exemplo. Na aula de abertura de 2024, os sintomas aparecem como: não entender como o sistema funciona, dificuldade de corrigir defeitos e de adicionar funções, **mudanças com efeito imprevisível** e alto custo de manutenção. [fato] https://web.stanford.edu/~ouster/cs190-winter24/lectures/intro

**Armadilhas que ele aponta:**
- Complexidade é **incremental**: nenhuma coisa sozinha complica o sistema; ela se acumula de muitas pequenas dependências e obscuridades e, depois que aparece, é difícil tirar. Daí a postura de **"tolerância zero"**: tudo importa. [fato] notas de 2018 acima; slide 1 do wrapup de 2024 ("Complexity is incremental: zero tolerance", lido direto).
- Se o leitor acha o código complicado, ele provavelmente é; o autor não deve culpar o leitor. [fato] discussão com Robert Martin, seção "John's Rewrite of PrimeGenerator": https://github.com/johnousterhout/aposd-vs-clean-code/blob/main/README.md
- [dedução, quase certo] Dos três sintomas, o que corresponde a "mexer num lugar e ter que mexer em outro" é a amplificação de mudança; "mexer num lugar e quebrar outro sem saber" corresponde aos desconhecidos desconhecidos. A partir das definições da nota de 2018.

---

### 2. Programação estratégica x tática

**O que resolve:** a origem da complexidade no comportamento do time. Quem só quer "fazer funcionar agora" acumula complexidade.

**Passo a passo:**
1. Reconheça o modo **tático**: o objetivo é fazer a próxima função ou correção funcionar; atalho e gambiarra valem se entregam rápido. Resultado: desenho ruim e complexidade alta. "Funcionar não basta." [fato] notas "Working Isn't Good Enough", CS 190 Winter 2018: https://web.stanford.edu/~ouster/cgi-bin/cs190-winter18/lecture.php?topic=working
2. Adote o modo **estratégico**: o objetivo principal é um bom desenho; um teste-chave é a facilidade de o código evoluir; o meio são pequenos investimentos contínuos. [fato, mesma fonte]
3. Quanto investir: o máximo que der; estimativa grosseira de **10 a 20% a mais** de esforço, que se paga em **6 a 12 meses** (com ponto de interrogação nas notas, ou seja, ele mesmo marca a incerteza). [fato, mesma fonte]
4. Os programas evoluem sempre, porque não dá para desenhar tudo de uma vez nem acertar de primeira, e os requisitos mudam. Por isso o desenho é contínuo, não uma fase. [fato] mesma fonte; e aula de abertura 2024: https://web.stanford.edu/~ouster/cs190-winter24/lectures/intro

**Exemplo dele:** o "tactical tornado", o programador que entrega rápido e deixa um rastro de bagunça que outros limpam [fato] notas de 2018 acima. Em entrevista de 2025 ele compara as ferramentas de IA que escrevem código a "tactical tornadoes" e diz que, com a IA escrevendo mais código, o desenho pode importar mais [fato, mas só pelo **resumo do apresentador**, não por transcrição; capítulos 07:20 e 11:59]: The Pragmatic Engineer, 09/04/2025, https://newsletter.pragmaticengineer.com/p/the-philosophy-of-software-design

**Armadilhas que ele aponta:**
- A aula de 2024 diz que "dívida técnica" é outro nome para programação tática. [fato] https://web.stanford.edu/~ouster/cs190-winter24/lectures/aposd
- Desenho de menos também é risco; os erros vão acontecer de qualquer jeito, então é preciso continuar procurando problemas. [fato] aula de abertura 2024 acima.
- Pensar só num pedaço pequeno por vez (por exemplo, um teste por vez no TDD) desencoraja o pensamento estratégico. Ele propõe desenhar primeiro e testar em blocos maiores ("bundling"). [fato] discussão com Robert Martin, seção sobre TDD, mesma URL do GitHub.

---

### 3. Módulos profundos (deep modules)

**O que resolve:** cada módulo cobra um custo (a interface que o usuário precisa aprender); o módulo profundo devolve muita função por esse custo.

**Passo a passo:**
1. Separe **interface** (tudo o que os outros módulos precisam saber) de **implementação** (o código que cumpre a promessa). A interface tem uma parte formal (assinaturas) e uma informal (comportamento, efeitos colaterais, restrições de uso), e a parte informal só se documenta em comentário. [fato] notas "Modular Design", CS 190 Winter 2018: https://web.stanford.edu/~ouster/cgi-bin/cs190-winter18/lecture.php?topic=modularDesign
2. Teste: a interface deve ser **muito mais simples** que a implementação. Se uma mudança só toca a implementação, nenhum outro módulo deve ser afetado. [fato, mesma fonte]
3. Compare função entregue x interface: módulo **profundo** = interface pequena e muita função escondida; módulo **raso** = interface complexa e/ou pouca função, que mal compensa em relação a escrever o código direto. [fato, mesma fonte]
4. Interface simples importa mais que implementação simples. Tamanho importa menos que profundidade; classes de cerca de 200 a 2000 linhas estão bem. [fato, mesma fonte]

**Exemplo dele:** as chamadas de arquivo do Unix (open, read, write, seek, close) são o módulo profundo: poucas chamadas escondendo uma implementação enorme. A lista ligada é o exemplo de classe rasa, e a biblioteca de entrada e saída do Java o de excesso de classes. [fato, mesma fonte]

**Armadilhas que ele aponta:**
- Ensinar que "classe deve ser pequena" produz classes rasas; no extremo vira **"classitis"**. [fato, mesma fonte]
- Decompor demais: métodos rasos não reduzem o que o programador precisa saber. Métodos **emaranhados** (para entender um é preciso ler o outro) são sinal de alerta, e a sugestão dele é juntá-los. [fato] discussão com Robert Martin, seção "Method Length", URL do GitHub acima.
- Crítica de terceiro (só aponta onde olhar, não é fonte): Eric Normand argumenta que a metáfora do retângulo (largura = interface, área = função) não se sustenta matematicamente. https://ericnormand.me/issues/purelyfunctional-tv-newsletter-412-module-depth-is-bogus (só vi no resultado da busca).

---

### 4. Esconder informação e achar vazamentos (information hiding / leakage / decomposição temporal)

**O que resolve:** é o remédio direto para "mudar um lugar obriga a mudar outro". Ele chama isso de a ideia mais importante do desenho de software.

**Passo a passo:**
1. Para cada módulo, diga **qual conhecimento ou decisão de desenho ele guarda só para si** e que quase não aparece na interface. A ideia vem de David Parnas (anos 1970). Ganhos: interface mais simples e mais profunda, e liberdade para mudar a implementação sem afetar outras classes. [fato] notas "Modular Design" 2018, URL acima.
2. Procure **vazamento**: um detalhe de implementação que escapou e do qual outros módulos passaram a depender. Tudo o que está na interface já vazou. Existe também o vazamento **pela porta dos fundos**, por canais que não aparecem na interface. Usar classes e variáveis privadas não garante esconder nada. [fato, mesma fonte]
3. Ao achar vazamento: localize onde o conhecimento está espalhado e **concentre num lugar só**. Muitas vezes uma classe um pouco maior esconde melhor. [fato, mesma fonte]
4. Desconfie da **decomposição temporal**: estruturar o código pela ordem em que as coisas acontecem (passo 1, passo 2, passo 3), o que espalha o mesmo conhecimento por vários passos. [fato, mesma fonte]

**Exemplos dele:** nas revisões de projeto dos alunos (Raft, 2024), a camada de rede vazava conceitos do Raft (como o identificador de servidor) e a persistência expunha detalhes do Raft (termo, voto) na interface. [fato] https://web.stanford.edu/~ouster/cs190-winter24/lectures/raftReview1-2024

**A pergunta de revisão que ele usa** (o teste mais direto de "quanto se espalha"): ao revisar a persistência, *quanto teria de mudar para gravar um dado novo?* E, na comunicação: *o que seria preciso para acrescentar um novo tipo de pedido?* [fato] roteiro do Code Review 1, CS 190 Winter 2024: https://web.stanford.edu/~ouster/cs190-winter24/lectures/codeReview1

**Armadilhas que ele aponta:**
- "Conhecer um detalhe não quer dizer que o desenho deve depender dele." [fato, paráfrase] raftReview1-2024 acima.
- Nos slides de sinais de alerta, "vazamento de informação" tem dois subitens: dependências e métodos/classes conjugados (conjoined). [fato] slide 2 de https://web.stanford.edu/~ouster/cs190-winter24/slides/wrapup.pdf (lido direto).

---

### 5. Módulo "um pouco geral" (general-purpose modules are deeper)

**O que resolve:** soluções feitas sob medida para o caso de hoje criam muitas funções rasas e espalham o caso especial pelo sistema.

**Passo a passo:**
1. Faça a classe **"um pouco geral"**: as capacidades atendem à necessidade de hoje, mas a interface é geral o bastante para outros usos. [fato] notas "Modular Design" 2018, URL acima.
2. Faça três perguntas [fato, mesma fonte]:
   - Qual é a interface mais simples que cobre todas as necessidades atuais?
   - Em quantas situações este método vai ser usado?
   - A interface é fácil de usar para a necessidade atual?
3. Desenhe em torno do que é frequente; ache o que é comum a tarefas variadas. Funções raras podem ter interface própria, mas não podem atrapalhar o caminho comum. [fato, mesma fonte]
4. Adie a especialização para as camadas mais altas da aplicação. [fato] raftReview1-2024 acima. Nos slides de 2024 isto vira o lema: "Pull complexity downward, push specialization upward" (citação literal conferida no slide 1 de https://web.stanford.edu/~ouster/cs190-winter24/slides/wrapup.pdf).

**Exemplo dele:** o editor de texto. A versão especializada tem uma função por ação da tela (inserir caractere no cursor, backspace, apagar no cursor, apagar seleção...). A versão geral tem duas (inserir texto numa posição, apagar entre duas posições). [fato] slide 2 de https://web.stanford.edu/~ouster/cs190-winter24/slides/aposd.pdf (lido direto). Nos projetos dos alunos: o servidor Raft trazia a máquina de estados do shell "soldada" dentro, o que o especializava; no projeto 2 ele pede um servidor que rode qualquer máquina de estados que receba e devolva texto, com o shell como uma instância separada. [fato] raftReview1-2024.

**Armadilhas que ele aponta:**
- Não exagerar na generalidade e não construir funções específicas que ainda não são necessárias, porque dá para adicionar depois. Quando a função nova ou a arquitetura melhor se tornar necessária, faça direito em vez de contornar. [fato] notas 2018, seção sobre quanto planejar à frente.
- O capítulo 6 foi refeito na 2ª edição para dar mais peso a isto [fato, página do livro]; o conteúdo refeito **não li** (está no extrato não aberto).

---

### 6. Camada diferente, abstração diferente

**O que resolve:** camadas que só repassam chamadas aumentam a interface sem esconder nada.

**Passo a passo:**
1. Cada camada deve oferecer uma abstração diferente das camadas de cima e de baixo. [fato] notas "Modular Design" 2018.
2. Procure **métodos de repasse** (pass-through), que só encaminham a chamada sem acrescentar abstração. São sinal de alerta. [fato, mesma fonte; e slide 2 do wrapup 2024]

**Exemplo dele:** a entrada e saída independente de dispositivo do Unix: todos os dispositivos com nome de arquivo e o mesmo conjunto de operações, mais uma única chamada extra (ioctl) para o que é específico do dispositivo. Exemplo ruim: a entrada e saída do Java. [fato] notas 2018.

**Armadilha:** camadas finas demais custam caro. Na palestra do Google ele fala de camadas e desempenho [dedução, possível: só pelo resumo de terceiro em lilys.ai, que não é fonte].

---

### 7. Puxar a complexidade para baixo ("princípio do mártir")

**O que resolve:** quem escreve o módulo absorve o trabalho difícil para que os muitos usuários do módulo não precisem.

**Passo a passo:**
1. Encare o problema difícil, resolva por completo e torne o resultado fácil de usar. É melhor poucos desenvolvedores sofrerem do que milhares de usuários. [fato] notas "Modular Design" 2018.
2. Resolva em vez de empurrar: trate as condições de erro em vez de jogar a exceção para cima. [fato, mesma fonte]
3. Minimize **"constantes vodu"** (parâmetros de configuração que ninguém sabe ajustar): se você não consegue achar o valor certo, usuário e administrador também não vão conseguir. [fato, mesma fonte]

**Exemplo dele:** nenhum exemplo concreto nas notas abertas além da regra das constantes.

**Armadilha:** o slide pareia o princípio com "empurrar a especialização para cima" (técnica 5). Ou seja, puxar complexidade para baixo não é empurrar casos especiais para baixo. [fato] slide 1 do wrapup 2024 (lido direto).

---

### 8. Definir os erros fora da existência (e outras formas de reduzir o tratamento de exceção)

**O que resolve:** exceções são grande parte do código, interrompem o fluxo normal, são difíceis de testar e o tratamento delas pode não funcionar quando precisa.

**Passo a passo (objetivo: reduzir o número de lugares que tratam exceção):** [fato] notas "Exception Handling", CS 190 Winter 2018: https://web.stanford.edu/~ouster/cgi-bin/cs190-winter18/lecture.php?topic=exceptions
1. **Definir o erro fora da existência:** redesenhar a operação para que a condição de erro deixe de existir.
2. **Mascarar:** recuperar automaticamente, sem avisar quem chamou.
3. **Agregar:** *promover* uma exceção a outra que já tem tratamento (no RAMCloud, muitas viram "servidor caiu"); *adiar* o aviso para um ponto onde outras exceções já podem ocorrer; *agrupar* por forma de tratamento e tratar cada grupo num lugar só. Ganho: menos casos, e os tratamentos que sobram rodam mais e por isso ficam testados.
4. **Derrubar o programa** (crash) quando não há saída viável (ex.: falta de memória).
5. Se não der para mascarar, escolha como avisar pelo que quem chama vai fazer: se quase sempre se importa, valor de retorno; se quase nunca consegue se recuperar, exceção não verificada. Dê informação específica.

**Exemplos dele:** apagar variável inexistente no Tcl, apagar arquivo no Windows (comparado ao Unix na palestra) e os limites do `substring` do Java. [fato] notas 2018. Nos alunos de 2024: decida como o erro provavelmente será tratado antes de escolher a resposta; trate entrada externa (arquivo, mensagem de rede, argumentos) como não confiável; registre no log com o máximo de detalhe, de preferência onde o erro ocorre. [fato] raftReview1-2024.

**Armadilhas que ele aponta:**
- Uso defensivo em excesso (lançar exceção para tudo que é suspeito) e conveniência (lançar em vez de resolver) produzem exceções que ninguém sabe tratar. [fato] notas 2018.
- Aplicar com juízo, porque é fácil levar longe demais. [fato] https://web.stanford.edu/~ouster/cs190-winter24/lectures/aposd
- Promover exceção pode ficar ineficiente quando a exceção é frequente. [fato] notas 2018.

---

### 9. "Design it twice" (desenhar duas vezes antes de escolher)

**O que resolve:** a primeira ideia raramente é a melhor; comparar alternativas antes de construir.

**Passo a passo (o que achei em material dele):**
1. Espere que pareça difícil no começo. [fato] notas "Modular Design" 2018, seção de como aplicar.
2. **Faça dois desenhos e compare.** [fato, mesma fonte]
3. Escolha um e escreva o código. [fato, mesma fonte]
4. Procure sinais de alerta (técnica 11). [fato, mesma fonte]
5. Revise o código. [fato, mesma fonte]
6. Use revisão por outras pessoas. [fato, mesma fonte]

**Como ele aplica em sala:**
- Exercício de redesenhar a interface de sockets (2024): em grupo, (1) conhecer as chamadas existentes, (2) discutir do que gostam e do que não gostam pelo uso real, (3) redesenhar, com o grupo definindo o que é "melhor", preferindo mudança radical a ajuste pequeno, de preferência **duas alternativas**, e listar **pontos fortes e fracos de cada uma**, (4) apresentar. Não há fórmula de pontuação: a comparação é pela lista de prós e contras. [fato] https://web.stanford.edu/~ouster/cs190-winter24/lectures/socketsExercise
- Exercício de desenho da classe HTTP (2018): antes de escrever qualquer corpo de método, entregar (a) uma lista curta do que a classe esconde e do que quem chama vê, (b) a interface de cada método público, com as exceções que pode lançar, (c) as variáveis internas principais. O primeiro passo é identificar o que é comum a todos os servidores e o que muda de um para outro. [fato] https://web.stanford.edu/~ouster/cgi-bin/cs190-winter18/lecture.php?topic=httpExercise
- Na revisão de código, o time que apresenta deve explicar **os desenhos alternativos que considerou e como escolheu**, e dizer o que acha fraco antes que os revisores digam. [fato] https://web.stanford.edu/~ouster/cs190-winter24/lectures/codeReview1

**Exemplo dele:** na entrevista de 2025 ele conta que, na interface do Tk, o segundo desenho saiu melhor que o primeiro [fato, só pelo **resumo do apresentador**, capítulo 19:56 "Why not to go with your first idea"]: https://newsletter.pragmaticengineer.com/p/the-philosophy-of-software-design

**Armadilhas:** o capítulo do livro dedicado ao tema (cap. 11, numeração de terceiros) **não li**. Não encontrei em fonte gratuita aberta as armadilhas que ele aponta especificamente para esta técnica.

---

### 10. Escrever os comentários antes do código (comentário como ferramenta de desenho)

**O que resolve:** mostra cedo se a interface está complexa: se é difícil descrever, o desenho tem problema.

**Passo a passo:** [fato] notas "Writing Comments", CS 190 Winter 2018: https://web.stanford.edu/~ouster/cgi-bin/cs190-winter18/lecture.php?topic=comments
1. Escreva o comentário da classe e o cabeçalho de cada método (assinatura e comentário) **antes** dos corpos.
2. Use isso para focar na abstração, ajustar as interfaces e dividir a função entre métodos.
3. Desenhe as interfaces para que a documentação seja a mais simples possível.
4. Revise os comentários enquanto escreve e testa o código.
5. Separe a documentação de interface (o que quem usa precisa saber) da de implementação (como funciona por dentro).

**Exemplo dele:** não há exemplo concreto nas notas abertas.

**Armadilhas que ele aponta:** comentário que repete o código; informação não óbvia sem documentação; desculpas como "o código se documenta sozinho" e "comentário fica desatualizado" [fato, mesma fonte]. Sinais de alerta correlatos: a implementação contamina a documentação de interface, e a documentação precisa ser longa para ficar completa [fato, slide 2 do wrapup 2024, lido direto]. Para ele, faltar comentário custa de 10 a 100 vezes mais que ter comentário errado [fato, discussão com Robert Martin, seção "Comments"].

---

### 11. Lista de sinais de alerta (red flags) e roteiro de revisão

**O que resolve:** permite criticar o próprio trabalho e o dos outros sem fórmula; ele diz que não há receita garantida, só princípios e sinais.

**A lista dos slides de 2024** [fato, slide 2 de https://web.stanford.edu/~ouster/cs190-winter24/slides/wrapup.pdf, lido direto]: especialização desnecessária; classes rasas; vazamento de informação (dependências; métodos/classes conjugados); decomposição temporal; métodos de repasse; código duplicado; casos especiais; inconsistências; comentário que repete o código; implementação contaminando a documentação de interface; documentação que precisa ser longa para ser completa; nomes vagos; código não óbvio.

**Roteiro de revisão (2024)** [fato, https://web.stanford.edu/~ouster/cs190-winter24/lectures/codeReview1]:
1. Comece pela lista de sinais de alerta do livro e acrescente os seus. Para cada sinal achado, proponha a mudança de desenho que o elimina.
2. **Compreensão:** dá para achar e entender o código relevante? A documentação daria o necessário para modificá-lo? Imagine um leitor que nunca viu a aplicação.
3. **Decomposição:** as classes têm interface simples que esconde informação? As interfaces são gerais? Está claro que função pertence a cada classe? Outra divisão seria melhor?
4. **Simplicidade:** o código é simples e óbvio? Aponte as partes mais complicadas.
5. Perguntas de "espalhamento" por tema: quanto mudaria para gravar um dado novo; quanto o tratamento de exceção acrescenta de complexidade e se dá para reduzir os lugares que tratam exceção; se o comportamento sob as falhas previsíveis é fácil de verificar.
6. Sem inventar problema para bater número: 10 a 20 comentários que importem.

**Armadilha:** críticas ao código, não à pessoa [fato, aula de abertura 2024].

---

### 12. Decidir o que importa ("Decide What Matters", 2ª edição)

**O que resolve:** separar o que é importante do que não é e concentrar o esforço no importante. [fato] descrição na página do livro: https://web.stanford.edu/~ouster/cgi-bin/aposd.php
**Passo a passo, exemplo, armadilhas:** **não encontrado** em material aberto. O capítulo está no extrato gratuito que não abri. Pistas próximas: "What matters" aparece como tópico de discussão na aula de 2024 [fato, lectures/aposd] e, nas notas de 2018, "desenhe em torno do que é frequente; o raro não pode atrapalhar o caminho comum" [fato, modularDesign].

---

## Onde procurei e não achei

- **Extrato gratuito da 2ª edição** (https://web.stanford.edu/~ouster/cgi-bin/aposd2ndEdExtract.pdf, 13,9 MB): o leitor de páginas recusou pelo tamanho. Não baixei porque baixar arquivo pede autorização explícita. Contém "Decide What Matters", o cap. 6 refeito e as comparações com *Clean Code*. **É a fonte primária gratuita que mais falta.**
- **Palestra no Google (2018), com minutos:** confirmei que existe (vídeo https://youtu.be/bmSAYlu0NcY, título "A Philosophy of Software Design | John Ousterhout | Talks at Google"; o podcast do Google diz agosto de 2018 e a republicou como episódio 485 em 27/09/2024). **Não tenho a transcrição nem os minutos:** a página do YouTube não trouxe a descrição e um site de transcrição deu 403. Não baixei o vídeo (também pediria autorização). Um resumo de terceiro (lilys.ai) lista a ordem dos assuntos (classes profundas e Unix, eliminar erros, tático x estratégico com 10–20%, camadas, perguntas), mas sem minutos e sem valor de fonte.
- **Slides do Platform Lab 2017** (link do blog de Dave Cheney): o domínio não resolveu.
- **Página do CS 190 Winter 2025:** 404.
- **Sumário oficial do livro:** a O'Reilly deu 403; os números de capítulo vêm de anotações de leitores.
- **Texto do livro (cap. 11 "Design It Twice" e demais):** não há versão aberta oficialmente além do extrato. Não usei cópia pirata (apareceu um PDF suspeito num domínio .edu.ph nos resultados e não abri).
- **Armadilhas específicas de "design it twice":** não encontrado em material aberto.

## Fora da pergunta

- [fato] Ousterhout admite que a descrição do TDD na edição atual do livro é imprecisa e diz que vai corrigi-la na próxima edição. Fonte: discussão com Robert Martin no GitHub, seção "Test-Driven Development". Indica que pode sair uma 3ª edição; não procurei data.
- [fato] Ele não tem experiência pessoal com TDD; as críticas dele se apoiam no risco do modo tático e em relatos de desenvolvedores em quem confia. Mesma fonte.

## Perguntas que ficaram para outra pesquisa

1. Autoriza baixar o extrato gratuito da 2ª edição (aposd2ndEdExtract.pdf, 13,9 MB, servido por web.stanford.edu) para ler "Decide What Matters" e o cap. 6 refeito?
2. Autoriza baixar só a legenda (ou o vídeo) da palestra no Google, https://youtu.be/bmSAYlu0NcY, cerca de 1h01, para marcar os minutos de cada técnica?
3. Existe 3ª edição anunciada, e com que data?

---

## Páginas que abri e li

Material do próprio Ousterhout:
- https://web.stanford.edu/~ouster/cgi-bin/aposd.php (página do livro)
- https://web.stanford.edu/~ouster/cs190-winter24/ (curso 2024)
- https://web.stanford.edu/~ouster/cs190-winter24/lectures/intro
- https://web.stanford.edu/~ouster/cs190-winter24/lectures/aposd
- https://web.stanford.edu/~ouster/cs190-winter24/slides/aposd.pdf (lido direto, 2 slides)
- https://web.stanford.edu/~ouster/cs190-winter24/lectures/codeReview1
- https://web.stanford.edu/~ouster/cs190-winter24/lectures/raftReview1-2024
- https://web.stanford.edu/~ouster/cs190-winter24/lectures/socketsExercise
- https://web.stanford.edu/~ouster/cs190-winter24/lectures/wrapup
- https://web.stanford.edu/~ouster/cs190-winter24/slides/wrapup.pdf (lido direto, 3 slides)
- https://web.stanford.edu/~ouster/cgi-bin/cs190-winter18/index.php
- https://web.stanford.edu/~ouster/cgi-bin/cs190-winter18/lectures.php
- https://web.stanford.edu/~ouster/cgi-bin/cs190-winter18/lecture.php?topic=complexity
- https://web.stanford.edu/~ouster/cgi-bin/cs190-winter18/lecture.php?topic=working
- https://web.stanford.edu/~ouster/cgi-bin/cs190-winter18/lecture.php?topic=modularDesign
- https://web.stanford.edu/~ouster/cgi-bin/cs190-winter18/lecture.php?topic=exceptions
- https://web.stanford.edu/~ouster/cgi-bin/cs190-winter18/lecture.php?topic=comments
- https://web.stanford.edu/~ouster/cgi-bin/cs190-winter18/lecture.php?topic=httpExercise
- https://web.stanford.edu/~ouster/cgi-bin/cs190-winter18/lecture.php?topic=wrapup
- https://github.com/johnousterhout/aposd-vs-clean-code/blob/main/README.md (discussão com Robert Martin, set/2024 a fev/2025; lida inteira em duas partes)

Entrevistas e descrições (com data):
- https://talksatgoogle.libsyn.com/ep485-john-ousterhout-a-philosophy-of-software-design (27/09/2024; palestra original de agosto/2018)
- https://newsletter.pragmaticengineer.com/p/the-philosophy-of-software-design (09/04/2025; só resumo do apresentador e lista de capítulos com minutos, sem transcrição)
- https://www.youtube.com/watch?v=bmSAYlu0NcY (só confirmou o título)

Terceiros, usados só como ponteiro:
- https://dave.cheney.net/2018/09/16/internets-of-interest-2-john-ousterhout-discusses-a-philosophy-of-software-design (deu o link do curso de 2018)
- https://lilys.ai/de/notes/google-designer-20251220/a-philosophy-of-software-design (resumo da palestra, sem minutos)

Tentei abrir e falhou: aposd2ndEdExtract.pdf (tamanho; só o cabeçalho HTTP), platformlab.stanford.edu (domínio não resolve), youtubetotranscript.com (403), oreilly.com (403), cs190-winter25 (404).

## Só vi no resultado da busca

- https://wiki.tcl-lang.org/page/A+Philosophy+of+Software+Design (data 2018-07-20 da palestra; 2ª edição em julho/2021)
- https://podwise.ai/episodes/1973435
- https://web.stanford.edu/~ouster/cs190-winter22 e https://web.stanford.edu/~ouster/cs190-winter23/
- https://web.stanford.edu/~ouster/cs190-winter22/lectures/aposd
- https://www.abebooks.com/9781732102217/Philosophy-Software-Design-2nd-Edition-173210221X/plp
- https://bookrastinating.com/book/75583/editions
- https://www.bol.com/nl/nl/p/a-philosophy-of-software-design/9300000187410062/
- https://upcarta.onrender.com/resources/112296-a-philosophy-of-software-design
- https://ericnormand.me/issues/purelyfunctional-tv-newsletter-412-module-depth-is-bogus
- https://quotefancy.com/quote/3754519/John-Ousterhout-Designing-software-is-hard-so-it-s-unlikely-that-your-first-thoughts
- https://lemmy.amethyst.name/post/848633 e https://scrapbox.io/entropy/A_Philosophy_Of_Software_Design (numeração de capítulos)
- https://dev.to/danlebrero/book-notes-a-philosophy-of-software-design-cna
