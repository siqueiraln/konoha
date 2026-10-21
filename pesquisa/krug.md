# Pesquisa: Quais são as técnicas documentadas de Steve Krug para deixar uma tela fácil de entender sem esforço (que ela se explique sozinha) e para descobrir onde quem usa trava, e como cada uma é feita, passo a passo?

**Tipo:** técnica (método de trabalho de uma pessoa real) · **Para decidir:** o que ensinar a um agente de IA designer para deixar telas de painel administrativo claras e para testar uma tela com uma pessoa de verdade, de forma barata · **Pedido por:** Tech Lead (conversa principal) · **Data:** 2026-10-21

## Resposta curta

Krug documenta dois blocos. **Clareza:** a 1ª lei (*Don't make me think*), a leitura por varredura (scanning/satisficing), o *Billboard Design* (5 regras visuais), a 2ª lei (escolhas sem pensar + ajuda curta, na hora, impossível de não ver) e a 3ª lei (cortar palavras). **Achar onde trava:** o teste de usabilidade "faça você mesmo" do *Rocket Surgery Made Easy* (uma manhã por mês, ~3 pessoas, roteiro lido, pensar em voz alta, frases neutras, observadores anotam os 3 piores problemas, reunião no mesmo dia, consertar com a menor mudança possível). O passo a passo do **teste** está *quase certo*: li o roteiro, as listas e os folhetos oficiais gratuitos inteiros. O passo a passo da **clareza** está só *provável*: dos capítulos de clareza, só um (cap. 4, escolhas sem pensar) está aberto inteiro. Dos outros li só a abertura (prévia da O'Reilly) e o índice. A distinção "evidente por si / autoexplicativa" eu **não** consegui conferir na fonte primária.

## Edições (conferido)

- [fato] *Don't Make Me Think*, 1ª edição: 2000. 2ª: 2006 segundo o próprio Krug. 3ª, "Revisited": copyright 2014, prefácio assinado em novembro de 2013, New Riders, ISBN 978-0-321-96551-6. Fonte: prefácio *About this edition*, p. vii–xi, e página de copyright na amostra oficial da editora, https://ptgmedia.pearsoncmg.com/images/9780321965516/samplepages/0321965515.pdf (aberta em 2026-10-21).
- [fato] A O'Reilly data a 2ª edição em "August 2005": https://www.oreilly.com/library/view/dont-make-me/0321344758/ch01.html. [dedução, provável] Saiu no fim de 2005 com copyright 2006. A fonte mais próxima da origem (o prefácio do autor) diz 2006.
- [fato] 4ª edição, *Don't Make Me Think, rev 4: A Common Sense Approach to UX Research and Design*: a InformIT (editora) dá lançamento estimado em 30/11/2026, copyright 2027, 224 páginas. **Ainda não saiu** na data desta pesquisa. Novidades do sumário: cap. 11 *Usability testing on a dollar a day*, cap. 12 *DIY Usability Testing*, cap. 13 *DIY Debriefing*, cap. 14 *Quant vs. Qual*, cap. 15 *UX, say hello to AI*. https://www.informit.com/store/dont-make-me-think-rev-4-a-common-sense-approach-to-9780135958728
- [fato] O site do Krug se contradiz. A página inicial diz que a 4ª edição "finalmente vem" e entra em pré-venda na Amazon "ainda este ano" (https://sensible.com/). A página do livro diz que ele talvez faça outra edição um dia, mas não logo (https://sensible.com/dont-make-me-think/). [dedução, provável] A página do livro está desatualizada. A página da editora é a mais recente.
- [fato] *Rocket Surgery Made Easy*: New Riders, copyright 2010, 168 páginas (https://sensible.com/rocket-surgery-made-easy/). A editora lista publicação em 8/12/2009 (https://www.informit.com/store/rocket-surgery-made-easy-the-do-it-yourself-guide-to-9780321657299). Edição única.

## Vale para tela de software, não só site?

- [fato] Krug diz que o método do teste serve para quase tudo que as pessoas usam: aplicações web e software de computador são citados como candidatos óbvios. Diz também que dá para trocar "seu site" por "seu produto" em todo o livro. Fonte: *Rocket Surgery*, *Opening remarks*, FAQ, p. 11, capítulo de amostra oficial https://sensible.com/downloads/rsme-samplechapter.pdf
- [fato] O prefácio da 3ª edição diz que o livro trata de projetar qualquer coisa com que as pessoas interagem (forno de micro-ondas, app, caixa eletrônico). Fonte: p. xi, amostra Pearson acima.

---

## Parte A: deixar a tela clara sem esforço

### A1. Primeira lei: *Don't make me think!*

1. **O que resolve:** a tela que obriga a pessoa a parar e decifrar.
2. **Passo a passo:**
   - [fato] Na abertura do cap. 1, Krug põe essa lei acima de regras como "no máximo dois cliques", "fale a língua do usuário" e "seja consistente". Ela é o critério de desempate para decidir se algo funciona. Fonte: prévia O'Reilly da 2ª ed., cap. 1, https://www.oreilly.com/library/view/dont-make-me/0321344758/ch01.html (só a abertura está aberta).
   - [fato] Na entrevista de 2020, Krug diz que cada elemento deve deixar óbvio o que é, o que faz e o que acontece ao clicar. A pessoa deve gastar o pensamento no conteúdo, não na interface. Fonte: Built In, Jeff Link, 07/04/2020, https://builtin.com/design-ux/simplicity-ux-steve-krug-interview
   - [fato] O índice da 3ª ed. mostra que o cap. 1 trata de nomes (p. 14) e de deixar claro o que é clicável (p. 15). Fonte: índice, p. 197–199, amostra Pearson. O texto dessas páginas não está aberto.
   - **Evidente por si / autoexplicativa:** **não conferido na fonte primária.** Resumos de terceiros dizem que Krug quer a página evidente por si e, quando não dá (algo original ou muito complexo), aceita "autoexplicativa", que pede só um pouco de pensamento. Vi isso só em terceiros: https://www.cardinalpath.com/blog/the-usability-mindset-part-4-self-explanatory-is-not-good-enough/amp e https://digitalcommunications.wp.st-andrews.ac.uk/2021/11/03/dont-make-me-think/ (só no resultado da busca, não abertos). Rebaixado para *provável*.
3. **Exemplo dele:**
   - [fato] Rótulos ambíguos, como um botão "compartilhar" que não diz o que será compartilhado (Built In, 2020).
   - [fato] Hipmunk (ordenação padrão de voos) e Uber (status da corrida) como interfaces que tiram a dúvida de quem usa (Built In, 2020).
4. **Armadilhas:**
   - [fato] Quem projeta não consegue julgar a própria tela, porque já sabe como ela deveria funcionar (Built In, 2020).
   - [fato] O índice da 3ª ed. registra o "mito do usuário médio" nas p. 18 e 108. Só o índice; o conteúdo não foi lido.
5. **Fonte:** *Don't Make Me Think*, cap. 1 (*Don't make me think! / Krug's First Law of Usability*, p. 10 na 3ª ed.). Só a abertura (2ª ed.) e o índice (3ª ed.) estavam abertos.

### A2. Como as pessoas usam de verdade: varredura, "satisficing", "muddling through"

1. **O que resolve:** telas escritas como se a pessoa fosse ler tudo.
2. **Passo a passo (premissa, não roteiro):** [fato] Krug diz que achamos que as pessoas leem cada página com atenção e pesam as opções. Na prática elas passam o olho, varrem parte do texto e clicam na primeira coisa que parece servir. Fonte: prévia O'Reilly, 2ª ed., cap. 2, https://www.oreilly.com/library/view/dont-make-me/0321344758/ch02.html (só a abertura). [fato] Em 2020 ele chama isso de "muddling through" (ir se virando): as pessoas vão rápido, prestam pouca atenção, sabem menos do que o projetista supõe e se distraem fácil (Built In, 2020).
3. **Exemplo:** não encontrado em fonte aberta.
4. **Armadilhas:** [fato] O índice da 3ª ed. traz "satisficing, 24–25" e "muddling through, 25–27". Conteúdo não aberto.
5. **Fonte:** DMMT cap. 2 (*How we really use the Web*, p. 20 na 3ª ed.).

### A3. *Billboard Design 101*: projetar para quem varre, não para quem lê

1. **O que resolve:** a pessoa "passando em alta velocidade" pela tela não vê nem entende o que importa.
2. **Passo a passo (as cinco coisas que ele lista):** [fato]
   1. criar uma hierarquia visual clara em cada página;
   2. aproveitar as convenções;
   3. dividir a página em áreas bem definidas;
   4. deixar óbvio o que é clicável;
   5. minimizar o ruído.

   Fonte: prévia O'Reilly, 2ª ed., cap. 3, https://www.oreilly.com/library/view/dont-make-me/0321344758/ch03.html (a lista aparece inteira; o detalhamento de cada item não).
3. **Exemplo:** [fato] a epígrafe são os anúncios de estrada da Burma-Shave (c. 1935), base da metáfora do "outdoor". Mesma fonte.
4. **Armadilhas:** [fato] O índice da 3ª ed. traz "reinventing the wheel, 31", "visual noise, 38", "Home page cluttered, 39", "conventions, 29–33" e "visual hierarchy, 33–36". Só o índice.
5. **Fonte:** DMMT cap. 3 (p. 28 na 3ª ed.). Abertura e índice abertos; corpo não.

### A4. Segunda lei: escolhas sem pensar (*Animal, Vegetable, or Mineral?*). Capítulo lido inteiro

1. **O que resolve:** opção, rótulo ou pergunta que faz a pessoa hesitar ("qual destes sou eu?") e seguir sem confiança.
2. **Passo a passo, como ele descreve:** [fato, amostra oficial lida inteira]
   - Medir **quão difícil é cada clique** (quanto pensamento e quanta incerteza ele pede), não **quantos** cliques são. Muitos cliques não incomodam se cada um é indolor e a pessoa continua confiante de que está no caminho certo, seguindo o "cheiro da informação" (p. 43).
   - Regra prática dele: três cliques sem pensar e sem ambiguidade equivalem a um clique que exige pensamento (p. 43).
   - Fazer cada escolha funcionar como a primeira pergunta do jogo de 20 perguntas: aceita a premissa, responder não exige pensamento (p. 44).
   - Não jogar todos os detalhes de uma vez: primeiro uma escolha simples, depois uma tela só com as perguntas daquela escolha (p. 46).
   - Quando a escolha difícil é inevitável, dar só a ajuda necessária, e nada além. A ajuda funciona melhor quando é **curta** (o mínimo que ajuda), **na hora** (aparece exatamente quando precisa) e **impossível de não ver** (formatada para ser notada). Formas citadas: dica ao lado do campo, link "O que é isto?", tooltip (p. 47).
3. **Exemplos dele:**
   - [fato] Sites de fabricantes com a escolha de topo "Home / Office": ele não sabia qual era o caso dele, escolheu sem confiança e na página seguinte teve de pensar mais (p. 44).
   - [fato] As caixas de correio "Stamped Mail / Metered Mail" diante de um cartão-resposta (p. 44).
   - [fato] A tela da revista Quirk's com três colunas (assinante sem conta online / membro online / nenhum dos dois). A pergunta da pessoa passa de "como respondo?" para "quanto quero mesmo este artigo?" (p. 45).
   - [fato] O New York Times: primeiro "entrar" ou "ver opções", depois só o que é relevante (p. 46).
   - [fato] A pintura "LOOK RIGHT" com seta no meio-fio das ruas de Londres: curta, na hora, impossível de não ver (p. 47).
4. **Armadilhas que ele aponta:**
   - [fato] Formulários são onde mais aparecem perguntas difíceis de responder. Ele indica o capítulo *Making Questions Easy to Answer* do livro de Caroline Jarrett, *Forms that Work* (p. 46).
   - [fato] Exceções à regra dos cliques: caminho que a pessoa percorre de novo e de novo, ou páginas lentas. Aí menos cliques passa a valer mais (p. 43, nota 2).
5. **Fonte:** DMMT Revisited (3ª ed., 2014), cap. 4, p. 42–47. Amostra oficial gratuita: https://sensible.com/downloads/DMMT-Revisited-sample-chapter.pdf (também na amostra Pearson acima).

### A5. Terceira lei: *Omit needless words*

1. **O que resolve:** excesso de texto que afoga o que importa.
2. **Passo a passo:** [fato] A lei manda tirar metade das palavras de cada página e depois metade do que sobrou. Ela parte da regra 17 de E. B. White (*The Elements of Style*), a de omitir palavras desnecessárias. Fonte: prévia O'Reilly, 2ª ed., cap. 5, https://www.oreilly.com/library/view/dont-make-me/0321344758/ch05.html (só a abertura).
3. **Exemplo:** [fato] O índice da 3ª ed. aponta dois alvos: o "happy talk" (texto de boas-vindas que não diz nada, p. 50) e as instruções (eliminar instruções, p. 51–52). O texto dessas páginas não está aberto. Não encontrado em fonte primária aberta.
4. **Armadilhas:** não encontrado em fonte aberta.
5. **Fonte:** DMMT cap. 5 (p. 48 na 3ª ed.). Abertura (2ª ed.) e índice (3ª ed.).

### A6. Nome da página e *trunk test* (navegação)

- [fato] Só o índice da 3ª ed.: "page name, importance of, 74–76", "matching what user clicked, 76", "trunk test, 82–83", "street signs, 64, 74". Fonte: amostra Pearson, p. 199–200.
- [fato] A abertura do cap. 6 diz que as pessoas não usam o site se não conseguem se achar nele, e começa a cena de alguém entrando numa loja para comprar uma motosserra. Fonte: prévia O'Reilly, 2ª ed., cap. 6, https://www.oreilly.com/library/view/dont-make-me/0321344758/ch06.html
- **Passo a passo do *trunk test*: não encontrado em fonte primária aberta.** Só vi descrição de terceiros no resultado da busca.

### A7. Parar a discussão de gosto e testar (*The Farmer and the Cowman Should Be Friends*)

- [fato] A abertura do cap. 8 diz que times deixados por conta própria decidem mal as questões de usabilidade e gastam tempo repetindo as mesmas discussões. Fonte: prévia O'Reilly, 2ª ed., https://www.oreilly.com/library/view/dont-make-me/0321344758/ch08.html. O resto do capítulo não está aberto. O sumário da 3ª ed. diz que o capítulo trata de por que a maioria das discussões sobre usabilidade é perda de tempo e como evitá-las (p. v).

---

## Parte B: descobrir onde quem usa trava (teste "faça você mesmo")

### B1. O que é o teste (e o que não é)

1. **O que resolve:** saber onde as pessoas se confundem, em vez de supor.
2. **Definição:** [fato] Observar pessoas tentando usar o que você está construindo, com a intenção de (a) deixar mais fácil de usar ou (b) provar que é fácil. Fonte: prévia O'Reilly do *Rocket Surgery*, cap. 1, https://www.oreilly.com/library/view/rocket-surgery-made/9780321702821/ch1.html
3. **Não é grupo focal:** [fato] O teste observa o que a pessoa **faz**. O grupo focal colhe o que ela **diz** (opiniões, experiências, reações a ideias). Krug avisa que, numa empresa, vão confundir os dois. Quem assiste a um teste costuma entender a diferença. Fonte: post de 22/03/2022, https://sensible.com/you-say-potato-i-say-focus-group/
4. **Armadilha:** [fato] Ele diz que o método serve para deixar as coisas *mais fáceis*, não *à prova de erro*. Não serve para sistemas em que alguém pode se ferir (painel de reator, controle de tráfego aéreo). Fonte: *Opening remarks*, p. 8, amostra oficial.

### B2. Ritmo: *A morning a month, that's all we ask*

1. **O que resolve:** o teste que nunca acontece porque parece uma produção enorme (o "Big Honkin' Test").
2. **Passo a passo:**
   - [fato] Ele propõe um plano que cabe em empresa grande ou de uma pessoa só e permite testar várias vezes ao longo do projeto. Fonte: prévia O'Reilly, RSME cap. 3, https://www.oreilly.com/library/view/rocket-surgery-made/9780321702821/ch3.html (só a abertura).
   - [fato] Em 2020: três pessoas, uma vez por mês. Ele baixou o "cerca de cinco" de Jakob Nielsen para dois ou três, para o time continuar testando (Built In, 07/04/2020).
   - [fato] Formato documentado no folheto oficial: três sessões de cerca de 50 minutos com 10 minutos de intervalo, e a reunião de conclusão no almoço do mesmo dia. Fonte: *Instructions for Observers*, https://sensible.com/downloads/instructions-for-observers.pdf
   - [fato] Cronograma da lista oficial:
     - **3 semanas antes:** decidir o que testar (site, wireframe, protótipo); listar tarefas; decidir o perfil; divulgar a vaga; reservar sala de teste e sala de observação.
     - **2 semanas antes:** colher opinião do time sobre as tarefas; providenciar o incentivo; triar e agendar participantes; convidar observadores.
     - **1 semana antes:** mandar instruções aos participantes; ter um participante reserva; instalar e testar a gravação de tela e o compartilhamento.
     - **1–2 dias antes:** reconfirmar participantes; terminar os cenários; **fazer um teste-piloto dos cenários**; preparar logins e dados de exemplo; imprimir os folhetos.
     - **No dia:** testar a gravação; desligar notificações; criar favoritos.
     - **Antes de cada sessão:** recarregar os dados de exemplo; limpar o histórico; abrir uma página neutra.
     - **Depois de cada sessão:** salvar a gravação; anotar impressões.

     Fonte: https://sensible.com/downloads/checklists.pdf
3. **Exemplo:** o vídeo de demonstração oficial, https://youtu.be/1UCDUOB_aS8 (não assistido; ver "Onde procurei").
4. **Armadilha:** [fato] O motivo nº 1 para não testar é achar que precisa ser grande (RSME cap. 3, abertura).
5. **Fonte:** RSME cap. 3, p. 22. Lista *Usability Testing Checklists*, © 2010.

### B3. O que testar e quando: começar cedo

- [fato] As pessoas acham que só dá para testar com algo funcionando. Krug diz que os profissionais concordam que se deve começar o mais cedo possível. A epígrafe brinca com clientes que pedem para esperar "um esboço melhor num guardanapo maior". Fonte: prévia O'Reilly, RSME cap. 4, https://www.oreilly.com/library/view/rocket-surgery-made/9780321702821/ch4.html (só a abertura).
- [fato] A lista oficial põe "site, wireframes, protótipo" como objetos testáveis (checklists.pdf).

### B4. Quem chamar: *Recruit loosely and grade on a curve*

1. **O que resolve:** travar o teste à espera do participante "perfeito".
2. **Passo a passo:**
   - [fato] Krug abre o capítulo com a sua "primeira lei do teste de usabilidade": "Testing with one user is 100% better than testing with none." (citação conferida palavra por palavra na prévia O'Reilly, RSME cap. 5, https://www.oreilly.com/library/view/rocket-surgery-made/9780321702821/ch5.html).
   - [fato] Recrutar de forma frouxa: pessoas parecidas com o público e, por rodada, uma fora do público. "Corrigir na curva" ao avaliar o que viu (Built In, 2020).
   - [fato] O maxim aparece como exemplo dos "maxims" do livro; a lista completa deles fica no cap. 16. Fonte: *Opening remarks*, p. 9, amostra oficial.
3. **Armadilha:** [fato] Ele chama o recrutamento de parte chata e pouco glamorosa, a que menos tem a ver com usabilidade (RSME cap. 5, abertura).
4. **Fonte:** RSME cap. 5, p. 38.

### B5. Tarefas e cenários: *Find some things for them to do*

1. **Passo a passo:** [fato] São duas etapas: (1) escolher as **tarefas** (o que você quer que a pessoa tente fazer); (2) transformar cada tarefa num **cenário**, um pequeno roteiro com o contexto de que a pessoa precisa para fazê-la. Fonte: prévia O'Reilly, RSME cap. 6, https://www.oreilly.com/library/view/rocket-surgery-made/9780321702821/ch6.html
2. [fato] Na sessão, cada cenário vai impresso numa folha separada, entregue e lido em voz alta (roteiro e checklists.pdf). Os cenários passam por um piloto 1–2 dias antes (checklists.pdf).
3. **Exemplos de bons cenários:** não encontrado em fonte aberta.

### B6. Conduzir a sessão: o roteiro oficial (lido inteiro)

1. **O que resolve:** o facilitador que ajuda, induz ou explica e assim esconde o problema.
2. **Passo a passo (roteiro para web, © 2010; para app, © 2013, arquivo de 2020):**
   1. **Preparar:** navegador numa página neutra (Google). No app, o celular na tela inicial.
   2. **Instruções, lidas do papel:**
      - estamos testando o site/app, não você; você não tem como errar;
      - pense em voz alta: diga o que está olhando, o que tenta fazer, o que está pensando;
      - não se preocupe em nos magoar; queremos a reação honesta;
      - talvez eu não responda às suas perguntas durante o teste, porque queremos ver como as pessoas se saem sem ninguém ao lado; respondo no fim;
      - pedido de permissão para gravar tela e voz (o formulário é assinado enquanto a gravação começa).
   3. **Perguntas rápidas de contexto:** profissão, quanto usa internet ou celular, que sites ou apps usa, favoritos.
   4. **Tour da página inicial / primeira tela:** a pessoa diz o que entende da tela (o que chama a atenção, de quem é, o que dá para fazer ali, para que serve). Pode rolar, mas **não clicar**. No máximo 3–4 minutos (web) ou 2–3 (app).
   5. **Tarefas:** ler cada cenário em voz alta e entregar impresso. Pedir que não use a busca. Deixar seguir **até não estar rendendo nada ou a pessoa ficar muito frustrada**. Repetir até acabar o tempo.
   6. **Sondagem:** perguntar aos observadores se têm perguntas, fazê-las, depois aprofundar o que quiser.
   7. **Encerrar:** perguntas da pessoa, incentivo, parar e salvar a gravação, agradecer.

   Fontes: https://sensible.com/downloads/test-script-web.pdf · https://sensible.com/downloads/test-script-mobile-11-20.pdf
3. **Frases neutras do facilitador ("coisas que um terapeuta diria")**, em paráfrase. [fato] Fonte: https://sensible.com/downloads/things-a-therapist-would-say.pdf (© 2010)

   | Quando acontece | O que dizer |
   |---|---|
   | Não sabe o que a pessoa pensa | Perguntar o que ela está pensando, olhando ou fazendo |
   | Ela se surpreende ("Hum") | Perguntar se era isso que ela esperava |
   | Ela pede uma dica | Perguntar o que faria em casa, ou se o facilitador não estivesse ali, e pedir que tente |
   | Comentário sem causa clara | Perguntar se algo em particular a fez pensar aquilo |
   | Teme não estar ajudando | Tranquilizar: isso é exatamente o que precisamos |
   | Pergunta como algo funciona | Devolver ("o que você acha?") ou adiar a resposta para o fim |
   | Desviou da tarefa | Perguntar o que ela está tentando fazer agora |

   Também pode dizer:
   - "ok", "aham" (sinal de que entendeu, não de que concorda);
   - parafrasear o que a pessoa disse, para conferir;
   - narrar para os observadores a que parte da tela ela se refere.
4. **Armadilhas:**
   - [fato] Responder à pergunta durante o teste estraga o que se quer ver: o uso sem ajuda (roteiro e folha de frases).
   - [fato] Reconhecer, não aplaudir: o "ok" deve ser neutro, sem entusiasmo (folha de frases, p. 2).
5. **Fonte:** RSME cap. 8, *Mind reading made easy* (p. 62), cujas linhas iniciais confirmam o tema (prévia O'Reilly ch8). O corpo do capítulo não está aberto; o roteiro e a folha de frases, sim.

### B7. Observadores: *Make it a spectator sport*

1. **Passo a passo:** [fato]
   - Observadores numa sala separada veem a tela compartilhada.
   - Anotam os pontos em que a pessoa se confundiu ou não conseguiu terminar.
   - No intervalo de cada sessão, escrevem os **3 problemas mais sérios** daquela sessão numa folha própria.
   - Anotam perguntas para o fim.
   - Ficam o máximo possível (cada sessão ensina algo diferente).
   - Não conversam paralelo ("como num cinema").
   - Um "monitor de corredor" distribui folhetos, cuida do som e da imagem, corta conversa fora do assunto e lembra todos de listar os 3 problemas.

   Fontes: https://sensible.com/downloads/instructions-for-observers.pdf · https://sensible.com/downloads/hall-monitor-guide.pdf
2. **Fonte:** RSME cap. 9 (p. 90). Os folhetos estão abertos; o capítulo não.

### B8. Reunião de conclusão: *Debriefing 101*

- [fato] O objetivo, segundo o folheto dos observadores: comparar anotações e decidir quais problemas consertar **no mês seguinte**, no almoço do mesmo dia.
- [fato] Em 2020 Krug descreve a reunião como triagem: consertar já os piores problemas conhecidos, em vez de esperar um redesenho que deixa o problema caro vivo por um ano ou mais (Built In, 2020).
- [fato] A prévia do cap. 10 só mostra que a reunião tem um objetivo bem definido; o resto está fechado. https://www.oreilly.com/library/view/rocket-surgery-made/9780321702821/ch10.html
- O passo a passo da reunião (como ordenar a lista): **não encontrado em fonte aberta.**

### B9. Consertar: *The least you can do™*

- [fato] A pergunta que ele manda fazer sempre ao decidir o conserto, em paráfrase: qual é a menor e mais simples mudança que provavelmente impede as pessoas de terem o problema observado. Fonte: prévia O'Reilly, RSME cap. 11, https://www.oreilly.com/library/view/rocket-surgery-made/9780321702821/ch11.html
- [fato] Subtítulo do capítulo: fazer menos é muitas vezes o melhor jeito de consertar (sumário, https://sensible.com/downloads/rsme-toc.pdf).
- [fato] Os caps. 12 (*The usual suspects*, problemas que aparecem sempre) e 13 (*Making sure life actually improves*) existem. Só as aberturas estão visíveis; os problemas típicos não estão listados no trecho aberto.

### B10. Teste remoto

- [fato] Definição: em vez de trazer a pessoa, você vai até ela eletronicamente. A tela vem por compartilhamento e a conversa por telefone ou VOIP. Fonte: prévia O'Reilly, RSME cap. 14 (*Teleportation made easy*), https://www.oreilly.com/library/view/rocket-surgery-made/9780321702821/ch14.html
- [fato] Em 2020: o compartilhamento de tela facilita e amplia quem dá para recrutar. A pessoa compartilha a tela, faz as tarefas e pensa em voz alta. Também existe o remoto **não moderado**: a pessoa faz sozinha, gravada, e o time assiste depois (Built In, 2020).
- [fato] A página de downloads diz que ele está fazendo versões dos roteiros adaptadas para o teste remoto. Não há data, e elas não estão publicadas lá. https://sensible.com/download-files/

---

## Onde procurei e não achei

- **Texto do cap. 1 (evidente por si / autoexplicativa), corpo dos caps. 2, 3, 5, 6 (*trunk test*) e 9 de DMMT:** a O'Reilly só abre o primeiro parágrafo de cada capítulo. Não há outra amostra oficial além do cap. 4. Não usei cópias piratas que apareceram na busca (eclass.uth.gr, elib.ictu.edu.vn, louper.io, everybodystreet.com).
- **Corpo dos capítulos do *Rocket Surgery*** (como montar a reunião de conclusão, problemas típicos, exemplos de cenários): só as aberturas na O'Reilly. A amostra oficial é a introdução (*Call me Ishmael*).
- **Vídeo de demonstração** (https://youtu.be/1UCDUOB_aS8): a página do YouTube só deu o título ("Usability Test Demo by Steve Krug"). Não assisti; seria preciso baixar o vídeo para analisar, e não pedi permissão para isso. Sem data e sem minuto.
- **Podcasts citados pelo próprio Krug** (Brendan Jarvis, 76 min; Lou Rosenfeld, 42 min): não ouvi. Não achei transcrição. Sem minuto citado.
- **Formulário de consentimento** (permission-form.pdf) e **Guia do Instrutor**: não abertos (fora do foco).
- **Entrevista Creative Bloq / .net** (https://www.creativebloq.com/netmag/steve-krug-diy-usability-testing-6116958): abri, mas o texto do artigo não carregou. Não usei.
- **Entrevista na Peachpit** (article.aspx?p=1223085): a página abriu outra listagem, sem Krug. Não usei.
- **Palestra com data e minuto:** não encontrei gravação de palestra dele com transcrição. Só um relato de terceiro (abaixo).

## Fora da pergunta

- [fato] Relato de terceiro (Kate Saunderson, blog do governo escocês, 18/06/2015) de uma sessão do Krug na GDS, com teste ao vivo no site NHS Choices (cenário: catapora de criança). Cinco dicas: testar se conseguem usar, não se gostam; não travar por recrutamento perfeito; cerca de 3 pessoas por rodada; aceitar o artificial do teste; preferir ajustes pequenos a redesenhos. https://blogs.gov.scot/digital/2015/06/18/5-tips-usability-testing-steve-krug/ (terceiro: só aponta; bate com as fontes primárias acima).
- [fato] Um resultado de busca (página gomakethings.com sobre o vídeo de demonstração) trazia, segundo o resumo da ferramenta, um texto embutido pedindo ao leitor para escrever letras de música. Não abri a página nem segui o pedido.
- [fato] O site do Krug cobra cerca de US$ 15 mil por dia de oficina interna remota (https://sensible.com/all-the-faq-lists-from-my-site, página de 26/10/2020).

## Perguntas que ficaram para outra pesquisa

1. A 4ª edição (lançamento estimado 30/11/2026) muda o método? Ela tem capítulos novos: *DIY Usability Testing*, *DIY Debriefing*, *Quant vs. Qual* e IA. Só dá para responder depois que sair, ou com amostra da editora.
2. O que Krug mostra no vídeo de demonstração oficial, minuto a minuto? Exige autorização para baixar e analisar o vídeo.
3. Qual é o texto exato da distinção "evidente por si / autoexplicativa" (DMMT cap. 1) e o passo a passo do *trunk test* (cap. 6)? Exige acesso ao livro (exemplar ou assinatura O'Reilly).

---

## Páginas que abri e li

- https://sensible.com/ (página inicial)
- https://sensible.com/download-files/
- https://sensible.com/dont-make-me-think/
- https://sensible.com/rocket-surgery-made-easy/
- https://sensible.com/all-the-faq-lists-from-my-site
- https://sensible.com/category/usability-testing/
- https://sensible.com/you-say-potato-i-say-focus-group/
- https://sensible.com/downloads/DMMT-Revisited-sample-chapter.pdf (cap. 4 inteiro)
- https://sensible.com/downloads/DMMT-Revisited-TableOfContents.pdf
- https://sensible.com/downloads/rsme-toc.pdf
- https://sensible.com/downloads/rsme-samplechapter.pdf (*Call me Ishmael*, p. 2–11)
- https://sensible.com/downloads/test-script-web.pdf
- https://sensible.com/downloads/test-script-mobile-11-20.pdf
- https://sensible.com/downloads/checklists.pdf
- https://sensible.com/downloads/things-a-therapist-would-say.pdf
- https://sensible.com/downloads/instructions-for-observers.pdf
- https://sensible.com/downloads/hall-monitor-guide.pdf
- https://ptgmedia.pearsoncmg.com/images/9780321965516/samplepages/0321965515.pdf (amostra Pearson: copyright, dedicatórias, prefácio, sumário, cap. 4, índice)
- https://www.oreilly.com/library/view/dont-make-me/0321344758/ch01.html (prévia; também ch02, ch03, ch05, ch06, ch07, ch08, ch09)
- https://www.oreilly.com/library/view/rocket-surgery-made/9780321702821/ch1.html (prévia; também ch3, ch4, ch5, ch6, ch8, ch10, ch11, ch12, ch14)
- https://builtin.com/design-ux/simplicity-ux-steve-krug-interview (07/04/2020)
- https://blogs.gov.scot/digital/2015/06/18/5-tips-usability-testing-steve-krug/ (terceiro)
- https://www.informit.com/store/rocket-surgery-made-easy-the-do-it-yourself-guide-to-9780321657299
- https://www.informit.com/store/dont-make-me-think-rev-4-a-common-sense-approach-to-9780135958728
- https://www.youtube.com/watch?v=1UCDUOB_aS8 (só o título carregou)

## Só vi no resultado da busca

- https://en.wikipedia.org/wiki/Don%27t_Make_Me_Think
- https://archive.org/details/dontmakemethinkr0000krug
- https://www.proquest.com/docview/1548711864
- https://oreilly.com/library/view/dont-make-me/0321344758
- https://www.cardinalpath.com/blog/the-usability-mindset-part-4-self-explanatory-is-not-good-enough/amp
- https://digitalcommunications.wp.st-andrews.ac.uk/2021/11/03/dont-make-me-think/
- https://fergusonreport.com/articles/fr00908.htm
- https://www.freecodecamp.org/news/the-well-kept-secret-behind-great-ux-usability-testing-b788178a64c3/
- https://github.com/pete21/book-notes/blob/master/rocket-surgery-made-easy.markdown
- https://concepts.dsebastien.net/concept/guerrilla-usability-testing/
- https://www.effortmark.co.uk/?p=1977
- https://gomakethings.com/articles/usability-testing-demo/
- https://sketchplanations.com/happy-talk-must-die
- https://uxplanet.org/dont-make-me-think-20-wise-thoughts-about-usability-from-steve-krug-876b563f1d63
- https://braveux.podbean.com/
- https://www.ecampus.com/dont-make-me-think-rev-4-common-sense/bk/9780135958728
- https://www.creativebloq.com/netmag/steve-krug-diy-usability-testing-6116958 (aberta, mas o texto não carregou)
