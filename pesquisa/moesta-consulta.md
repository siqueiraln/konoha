# Pesquisa: Quais são as técnicas documentadas do Bob Moesta para descobrir o problema real por trás do que uma pessoa pede (e não o que ela diz que quer), e como cada uma é feita, passo a passo?

**Tipo:** técnica (método de trabalho de uma pessoa real) · **Para decidir:** como ensinar agentes de IA a entrevistar o dono antes de construir uma mudança no software · **Pedido por:** Tech Lead · **Data:** 2026-10-21

## Resposta curta

Moesta não tem uma técnica só: tem uma entrevista (a "entrevista de troca", *switch interview*) e um conjunto de ferramentas que rodam dentro dela. A entrevista reconstrói a história de uma decisão **que a pessoa já tomou**, como um documentário, em ordem de tempo (linha do tempo), até achar o **momento de luta** e as **quatro forças** (empurrão, atração, ansiedade, hábito). Dentro da conversa ele usa: desempacotar palavras vagas, contraste e "bracketing" (oferecer duas opções que ele sabe que estão erradas), devolver a história errada de propósito, ouvir a energia (tom, suspiro, pausa), atravessar as "camadas de linguagem" e pedir detalhes concretos para avivar a memória. Tudo isso está documentado no site da Re-Wired Group e do jobstobedone.org (ambos dele) e em entrevistas gravadas com transcrição. **Confiança: quase certo** para o que está listado abaixo como [fato]. **Ressalva grande:** não li o texto de nenhum dos três livros; o que digo deles vem das páginas-resumo que o próprio Moesta publica no site da empresa.

Nota de formato: por regra de direitos autorais, este relatório traz no máximo **uma** citação literal. Todas as outras perguntas de exemplo estão em **paráfrase marcada**, com o endereço exato (seção, número da dica ou minuto) onde a frase original está, para conferir.

---

## Os livros: títulos e anos conferidos

- [fato] **Demand-Side Sales 101: Stop Selling and Help Your Customers Make Progress**, Bob Moesta com Greg Engle, Lioncrest Publishing, capa dura publicada em 22/08/2020, 224 páginas, ISBN 9781544509983. Fonte: https://www.porchlightbooks.com/products/demandside-sales-101-bob-moesta-9781544509983 . A página da editora (https://lioncrest.com/books/demand-side-sales-101-stop-selling-and-help-your-customers-make-progress) lista só Moesta como autor e não mostra data; as duas fontes divergem quanto ao coautor.
- [fato] **Learning to Build: The 5 Bedrock Skills of Innovators and Entrepreneurs**, Bob Moesta, Lioncrest Publishing, 06/09/2022, 194 páginas, ISBN 9781544524009. Fonte: https://www.porchlightbooks.com/products/learning-to-build-bob-moesta-9781544524009
- [fato] **Competing Against Luck: The Story of Innovation and Customer Choice**, Clayton M. Christensen, Taddy Hall, Karen Dillon e David S. Duncan, HarperBusiness, 2016. Moesta **não é autor**. Sumário: cap. 4 "Job hunting", cap. 5 "How to hear what your customers don't say", cap. 6 "Building your résumé". Fonte (registro de biblioteca): https://lib.ut.ac.ir/site/catalogue/1235641
- [fato] Moesta diz que ajudou no livro de Christensen por 16 meses e que alguns clientes citados nele são dele; diz que Christensen transformou o trabalho em teoria e ele cuida do método. Fonte: Lenny's Podcast, 24/08/2023, minuto 49:01 a 49:22 (link na seção de páginas lidas).
- [fato] O site jobstobedone.org diz que a "entrevista do colchão" é a que aparece em *Competing Against Luck*. Fonte: https://jobstobedone.org/switch-interview/ , seção "Hear it done well".
- **Não encontrado:** em qual capítulo de *Competing Against Luck* o método de Moesta (ou a entrevista do colchão, ou o caso dos condomínios) aparece. O texto do livro não está aberto; a matéria da HBR de setembro de 2016 dos mesmos autores está atrás de assinatura (https://hbr.org/2016/09/know-your-customers-jobs-to-be-done mostra só o começo).
- [fato] O próprio Moesta recomenda começar por *Demand-Side Sales* para aplicar o método dele. Fonte: Lenny's Podcast, 50:47.

---

## As técnicas

### 1. Entrevista de troca (*switch interview*)

**O que descobre:** a história real de uma decisão (por que a pessoa largou o jeito antigo e adotou outro), com as forças que agiram, nas palavras dela.

**Passo a passo, como ele descreve** [fato, https://jobstobedone.org/switch-interview/ , seções "Step 1" a "Step 6"; página publicada em 04/06/2026, assinada Bob Moesta · Chris Spiek]:
1. Recrutar quem trocou há pouco tempo (30 a 90 dias), inclusive quem quase trocou e desistiu. Não recrutar o "melhor cliente" satisfeito.
2. Abrir dizendo que é um documentário: não há resposta errada e os detalhes chatos importam.
3. Ancorar no primeiro pensamento (ver técnica 3).
4. Andar pela linha do tempo, evento por evento: fatos, não opiniões.
5. Ouvir as quatro forças enquanto a história corre, sem perguntar por elas diretamente.
6. Anotar as palavras da pessoa exatamente como ela disse; nunca dar as suas.

**Duração e quantidade:** a página diz 45 a 90 minutos e que os padrões aparecem em 5 a 8 entrevistas por job [fato, mesma página, "Frequently asked questions"]. Outras fontes dele dão números diferentes (ver "Divergências").

**O que é e o que não é** [fato, mesma página, "What a switch interview is (and isn't)"]: não é grupo focal, pesquisa de satisfação nem lista de pedidos de funcionalidade; é conversa individual com quem trocou.

**Como ele abre uma entrevista real** [fato, transcrição da entrevista da câmera, https://jobstobedone.org/news/jobs-to-be-done-camera-interview/ , publicada em 19/04/2017, minuto 00:00 a 01:30]:
- [paráfrase] Moesta diz que é pesquisa inicial, que a empresa tem a linguagem técnica dela mas não a do cliente, e que quer fazer um "documentário" de como a pessoa achou, escolheu e usa a câmera.
- [paráfrase] Avisa que leva uns 40 minutos, que não há resposta certa, e que ela pode corrigir algo dito antes se lembrar melhor.
- [paráfrase] Spiek avisa que às vezes vão perguntar coisas gerais e às vezes descer a detalhes (manhã ou noite? fim de semana?) e pede que ela nunca descarte um detalhe por achá-lo pequeno.
- [paráfrase] Moesta diz que, se alguma pergunta incomodar, ela não precisa responder.
- [paráfrase] Primeira pergunta: o que comprou, quando e onde.

**Armadilhas que ele aponta:**
- [fato] Abrir com "estou pesquisando, me diga por que comprou" é o jeito errado; o certo é deixar claro que não há resposta certa e que você quer entender as palavras e como o produto entra na vida dela. Fonte: https://therewiredgroup.com/learn/the-top-10-jtbd-interview-tips/ , dica 1.
- [fato] Não ter roteiro de perguntas: com roteiro fixo você deixa de seguir as respostas que têm mais informação; ele usa só as quatro forças como guia e o resto é conversa. Fonte: Lenny's Podcast, 30:21 a 30:48; também dica 1 da página das 10 dicas (eles não levam lista de perguntas).
- [fato] O erro mais perigoso é sentar numa sala e supor quais são os jobs; ele diz que nesse caso você estará totalmente errado. Fonte: Lenny's Podcast, 45:26 a 45:37; e 54:51 (o maior erro é fazer na sala de reunião sem falar com gente).

### 2. Momento de luta (*struggling moment*)

**O que descobre:** o instante em que o jeito atual deixou de ser aceitável. Para ele, é isso que cria a demanda, não o produto.

**Como ele descreve:**
- [fato] Antes de toda troca há um momento em que o status quo vira inaceitável; daí a pessoa troca, continua procurando (contrata e larga várias opções) ou não faz nada (não consumo). Fonte: https://jobstobedone.org/ , bloco "The Struggling Moment"; detalhado em https://jobstobedone.org/the-struggling-moment/ , seção "Three outcomes".
- [fato] O momento pode ser um evento único, um acúmulo lento até um ponto de virada, ou uma mudança de contexto (promoção, mudança de cidade, filho). Fonte: https://jobstobedone.org/the-struggling-moment/ , "What a struggling moment looks like".
- [fato] Não é só dor: ele diz que a escola de negócios ensina "dor e ganho", mas o que importa é contexto e resultado. Fonte: Lenny's Podcast, 10:07 a 10:28; e 54:37 (é o equívoco mais comum sobre o método).

**Passo a passo para achar numa entrevista** [fato, https://jobstobedone.org/the-struggling-moment/ , "A practical test for finding it"]:
1. Se a pessoa dá respostas planas, sem emoção, o momento foi pequeno ou você ainda não chegou nele.
2. Continue perguntando e volte no tempo.
3. [paráfrase] Pergunte o que estava acontecendo na vida dela quando começou a pensar nisso.
4. Se mesmo assim não aparece, talvez seja alguém que recompra por hábito, não alguém que trocou.

**Armadilhas que ele aponta:**
- [fato] "Reclamar não é trocar" (*bitchin' ain't switchin'*): quem reclama não necessariamente faz algo. Exemplo dele: no Basecamp todo mundo dizia que ia sair sem gráfico de Gantt, e ninguém saía por isso. Fonte: Lenny's Podcast, 37:03 a 37:23. Também na página-resumo do *Demand-Side Sales*, seção "What is a JTBD?" (exemplo dos pais que reclamam da casa grande).
- [fato] Ele não confia no que a pessoa diz que **vai** fazer; fala com quem já tentou, mesmo que tenha falhado. Fonte: Lenny's Podcast, 36:43 a 37:03; e 11:27 (não falam com quem "só quer").
- [fato] Seguir os melhores usuários pode destruir o motivo pelo qual os outros estão lá (o Basecamp é contratado por ser simples). Fonte: Lenny's Podcast, 37:23 a 37:39.
- [fato] Tirar a luta não é progresso; progresso é a pessoa superar a luta. Exemplo: para os pais que odeiam tirar neve, mostrar um apartamento, não contratar um limpa-neve. Fonte: https://therewiredgroup.com/learn/demand-side-sales-101-stop-selling-and-help-your-customers-make-progress/ , seção "What is a JTBD?".

### 3. Linha do tempo (*timeline*)

**O que descobre:** a sequência de eventos (como dominós) da primeira ideia até o uso. As forças dizem o porquê; a linha do tempo diz o como. Fonte [fato]: https://jobstobedone.org/the-timeline/ , primeiro parágrafo e FAQ.

**As etapas** [fato, mesma página, "The markers on the timeline"]: primeiro pensamento → procura passiva → evento 1 → procura ativa → evento 2 → decisão, compra e consumo. A página separa "consumo na cabeça" (no momento da compra, a pessoa já imaginou o uso e fixou expectativas) do consumo real; a distância entre os dois define a satisfação.

**Passo a passo:**
1. Ancorar no primeiro pensamento. A única citação literal deste relatório, da página da entrevista de troca, passo 3: "When did you first start thinking about this?" Fonte: https://jobstobedone.org/switch-interview/
2. Desconfiar da primeira resposta: o primeiro pensamento real quase sempre é anterior ao que a pessoa conta. Continue voltando ([paráfrase] "o que estava acontecendo antes disso?"). Fonte [fato]: https://jobstobedone.org/the-timeline/ , "First Thought" e FAQ "Where does the first thought usually fall?".
3. Na entrevista, não andar em ordem: pular entre momentos conforme a pessoa menciona, e usar a linha como papel de anotação. Marcar a compra primeiro e ir encaixando os eventos, vendo onde há buracos. Fonte [fato]: mesma página, "The timeline is also an interviewing tool" e FAQ "Do I map the timeline during the interview or after?".
4. Procurar o evento que mudou a energia de "devia ver isso" para "preciso fazer algo" (evento 1) e o que virou "estou procurando" em "estou decidindo" (evento 2). Fonte [fato]: mesma página, "Event 1" e "Event 2".

**Exemplos dele:**
- [fato] Compradores de casa diziam que o primeiro pensamento foi visitar casas-modelo em abril; investigando, 90% tinham pensado nisso entre o Dia de Ação de Graças e o Ano Novo, justo quando o setor cortava propaganda. Fonte: https://jobstobedone.org/the-timeline/ , "First Thought".
- [fato] Numa entrevista sobre compra de casa, ele foi apertando os detalhes da data da assinatura (meio do mês? dia de semana? vocês foram lá ou ela veio?) e perguntou o que o casal vestia; eles estavam de terno porque vinham de um funeral de um amigo, e foi aí que decidiram. Fonte: palestra na Business of Software, https://businessofsoftware.org/talks/understanding-your-customer-jtbd/ , trecho sobre "event one" (página publicada em 21/02/2023).
- [fato] Um porta-casacos de US$ 137 levou 18 meses de debate, embora a pessoa achasse que tinha comprado em uma semana. Fonte: Lenny's Podcast, 39:05 a 39:26.

**Armadilha que ele aponta:**
- [fato] Perguntar "que funcionalidades você quer?" antes de a pessoa ter procurado não é confiável: é procurando que ela descobre o que quer. Fonte: https://jobstobedone.org/the-timeline/ , "Active Looking".
- [fato] Duas versões das fases que ele usa em outras falas: seis fases (primeiro pensamento, procura passiva, procura ativa, decisão, primeiro uso, uso contínuo). Fonte: Lenny's Podcast, 16:59 a 17:08; e página-resumo do *Demand-Side Sales*, seção "Mapping Demand-Side Buying...".

### 4. As quatro forças do progresso

**O que descobre:** por que a pessoa trocou (ou não trocou). Dois empurram para a mudança, dois seguram.

**As forças** [fato, https://jobstobedone.org/the-four-forces/ ]:
- Empurrão da situação atual (*push*): o problema com o que existe hoje.
- Atração da nova solução (*pull*): a vida melhor que a pessoa imagina, não a lista de funcionalidades.
- Ansiedade da novidade: medo de não dar certo.
- Hábito do presente: o conforto do que já conhece.
- A troca só acontece quando empurrão + atração superam ansiedade + hábito. Fonte: mesma página, "The equation of switching"; também Lenny's Podcast, 11:42 a 12:58 (ele chama de F1 a F4).
- [fato] O site diz que Moesta e Chris Spiek criaram o modelo das quatro forças. Fonte: mesma página, FAQ "Who created the Forces of Progress?".

**Como usar numa entrevista:**
1. Não perguntar "quais foram as forças?"; elas aparecem nos fatos se você continuar perguntando o que aconteceu. Fonte [fato]: https://jobstobedone.org/switch-interview/ , "Step 5".
2. Localizar o empurrão primeiro. Fonte [fato]: https://jobstobedone.org/the-four-forces/ , "Push of the situation".
3. Ir rotulando cada força quando ela aparece na fala (a página dá exemplos de frases típicas de cada uma). Fonte [fato]: mesma página, "Forces in a real interview".
4. Depois, levar a ansiedade e o hábito tão a sério quanto a atração: ele diz que são as forças que mais matam negócios e que times ignoram. Fonte [fato]: mesma página, "Push and pull versus anxiety and habit".

**Exemplo dele** [fato]: condomínios para quem ia sair da casa da família. O empurrão não tinha nada a ver com o condomínio (neve, escada, casa vazia). A ansiedade era o que fazer com 20 a 30 anos de coisas no porão; ele incluiu mudança e dois anos de depósito e diz que as vendas subiram 22%. Os compradores diziam não querer sala de jantar, mas não se mudavam enquanto não sabiam para onde ia a mesa de jantar. Fonte: palestra na Business of Software, https://businessofsoftware.org/talks/understanding-your-customer-jtbd/ , trechos "Fuel" e "Force 2: Friction".

**Armadilhas que ele aponta:**
- [fato] O empurrão e a atração não são simétricos: o que empurrou (no exemplo, o porta-malas) não é o que atraiu (a beleza do carro). Fonte: Business of Software, trecho "Story number two".
- [fato] Times obcecados em deixar o produto mais atraente perdem para a ansiedade e o hábito. Fonte: https://jobstobedone.org/the-four-forces/ , "The equation of switching".

### 5. Desempacotar palavras vagas (*unpacking*)

**O que descobre:** o que a pessoa quer dizer de verdade com "rápido", "fácil", "saudável", "confortável". Ele diz que toda palavra é relativa a um ponto de referência.

**Passo a passo:**
1. Ao ouvir uma palavra vaga, parar e pedir o significado dela, deixando claro que você tem a sua definição e quer a dela. Fonte [fato]: https://therewiredgroup.com/learn/complete-guide-jobs-to-be-done/ , seção "Unpack Vague Language".
2. Ir atrás de como ela mede aquilo e em que circunstância. Fonte [fato]: mesma seção.
3. Aceitar só a resposta com referência (instalou em menos de dois minutos, o anterior levava cinco), não a resposta solta ("instalou rápido"). Fonte [fato]: https://therewiredgroup.com/learn/the-top-10-jtbd-interview-tips/ , dica 5.
4. Descer até a ação: "dá muito trabalho" pode ser falta de energia mental, peças demais ou tempo demais. Fonte [fato]: entrevista ao blog da Intercom, https://www.intercom.com/blog/podcasts/podcast-bob-moesta-on-jobs-to-be-done/ , trecho final ("And dig. Dig down."), página com metadado de publicação 12/05/2016 e atualização 30/07/2020.

**Exemplo dele** [fato]: ele conta que não entendia relatórios de marketing pedindo algo "fácil, rápido, divertido e barato" e perguntava quão rápido é rápido. Fonte: Lenny's Podcast, 18:59 a 19:16.

**Armadilha que ele aponta:** [fato] usar as palavras do cliente sem entender o significado delas é pensar pelo lado da oferta. Fonte: guia completo, seção "Unpack Vague Language", último parágrafo.

### 6. Contraste e "bracketing"

**O que descobre:** o motivo que a pessoa não consegue dizer direto. Ele diz que é mais fácil a pessoa dizer o que **não** é do que o que é.

**Passo a passo:**
1. Perguntar por que ela não escolheu a alternativa óbvia, não só por que escolheu o que escolheu. Exemplo [paráfrase]: em vez de só "por que fez online?", "por que não pegou o carro e foi ao médico?". Fonte [fato]: https://therewiredgroup.com/learn/the-top-10-jtbd-interview-tips/ , dica 4.
2. Quando a pessoa chega ao "limite da linguagem" (não tem mais palavras), oferecer duas opções que você sabe que estão erradas ([paráfrase] "foi mais por isto ou mais por aquilo?"); ela é forçada a explicar. Fonte [fato]: Lenny's Podcast, 31:02 a 31:14; e dica 4 (ele chama de *bracketing technique*).
3. Exemplo de entrevista real: a pessoa tinha um GoPro e mesmo assim não filmou a cena que queria; ele pergunta por que não usou o GoPro, e sai o critério real (estilo de imagem, som). Fonte [fato]: transcrição da entrevista da câmera, minutos 20:30 a 25:00. Na mesma entrevista, [paráfrase] "por que não correu comprar em setembro?" e "como tirava fotos antes da câmera?".

### 7. Devolver a história errada de propósito

**O que descobre:** detalhes e correções que a pessoa só dá quando discorda.

**Passo a passo:**
1. Resumir a história de volta com um erro proposital.
2. A pessoa diz "não"; você pede que ela corrija; ela fala mais.
- [fato] Ele explica que, quando a pessoa diz "sim", não há mais nada a dizer, e indica o livro *Never Split the Difference*, de Chris Voss, para essas técnicas. Fonte: Lenny's Podcast, 27:37 a 28:04; e 31:19 a 31:32.
- [fato] Variante no site: "ligar os pontos errados", trocar a ordem dos fatos de propósito para a pessoa contar a ordem real. Fonte: https://jobstobedone.org/switch-interview/ , "Techniques that unlock memory".
- [fato] Em dupla, os entrevistadores podem discordar entre si sobre os detalhes na frente da pessoa ("policial bom, policial mau"), mas nunca discutir com o entrevistado. Fonte: dica 9 das 10 dicas.
- [fato] Ao fim da entrevista, ele avisa que vai repetir a história para conferir e a pessoa diz se acertou. Fonte: Business of Software, abertura da entrevista ao vivo.

### 8. Camadas de linguagem

**O que descobre:** a diferença entre a explicação pronta e o que aconteceu.

**Como ele descreve** [fato, Lenny's Podcast, 37:55 a 38:52; e Business of Software, comentário depois da entrevista ao vivo]:
1. Primeira camada, a "papinha" (*pablum*): "foi bom", "é confortável", que não querem dizer nada.
2. Uma pergunta a mais leva à camada de fantasia ou pesadelo: a pessoa exagera para um lado ou para o outro.
3. Daí puxar de volta para o que aconteceu de fato, pedindo exemplo. Ele descreve isso como interrogatório que parece terapia.
- [fato] Exemplo: alguém conta que comprou o carro por causa de uma oferta; depois aparece que o carro velho tinha 280 mil milhas, três contas grandes em quatro meses, um barulho e uma viagem longa chegando. Fonte: Lenny's Podcast, 37:55 a 38:16.
- [fato] Ele não fica perguntando "por quê?" em série; usa "me conte mais" e "me dê um exemplo". Fonte: Lenny's Podcast, 30:53 a 31:01.

### 9. Ouvir a energia, e as três fontes de energia

**O que descobre:** onde está a emoção, que é onde está a causa.

**Passo a passo:**
1. Prestar atenção em como a pessoa fala, não só no que fala: palavras acentuadas, entonação que desce, pausa, suspiro. Fonte [fato]: dica 6 das 10 dicas.
2. Ao ouvir essa energia, parar e pedir mais ([paráfrase] "espera, me conte mais; por que isso é importante?"). Fonte [fato]: mesma dica.
3. Separar três tipos de energia: funcional (tempo, espaço, esforço, conhecimento), emocional (como a pessoa se sente) e social (como os outros a veem). Fonte [fato]: Lenny's Podcast, 34:26 a 35:03; e página-resumo do *Demand-Side Sales*, seção "What is a JTBD?" (lista as três "sources of energy").
- [fato] Na entrevista à Intercom ele diz que quer saber o que a pessoa faz ou como se sente, não a opinião dela; se ela diz que gosta do produto, a pergunta é do que ela gosta. Fonte: página da Intercom, trecho "The Job Interview".

### 10. Contexto torna o irracional racional

**O que descobre:** o resto da história que falta quando uma decisão parece absurda.
- [fato] Quando a resposta parece irracional, é porque falta a história inteira; "gostar" não é causa (exemplo: comprou pizza "porque gosta" não serve; comprou porque o time ganhou e todos queriam comemorar, serve). Fonte: dica 3 das 10 dicas.
- [fato] Quando você ouve algo e pensa "não acredito", quase sempre falta o resto do contexto. Fonte: Lenny's Podcast, 55:04 a 55:25.

### 11. Detalhes concretos para avivar a memória, e outras táticas de conversa

Todas da página https://therewiredgroup.com/learn/the-top-10-jtbd-interview-tips/ [fato], resumidas:
- **Dica 1, abertura casual:** pedir nomes de pessoas, lugares e datas no começo (marido, filhos) e usar esses nomes depois.
- **Dica 2, detalhes:** perguntas concretas e pequenas (clima, quem estava junto, quem ligou para quem) puxam lembranças maiores; pergunta genérica ("me fale do dia") não funciona.
- **Dica 7, fazer-se de bobo:** quando for questionar algo, pôr a dúvida em você ("estou confuso"), nunca fazer a pessoa se sentir burra; ela se fecha quando se sente julgada. O site jobstobedone.org repete: não supor nada e fazer a pessoa explicar o óbvio (https://jobstobedone.org/switch-interview/ , "Play dumb"). Na entrevista da câmera ele usa "estou confuso" quando aparece o GoPro (minuto 21:00).
- **Dica 8, avisar a pergunta delicada:** anunciar que a pergunta é pessoal e que ela não precisa responder; a pessoa espera algo pior e a pergunta real fica leve.
- **Dica 9, entrevistar em dupla.** O guia completo diz que eles nunca entrevistam sozinhos para não pôr o próprio viés na conversa e discutem o entendimento depois (seção "Don't Interview Alone"); na Business of Software ele diz que nunca entrevista sozinho; o site diz que um conduz e o outro ouve forças e buracos na linha do tempo.
- **Dica 10, analogias:** quando a pessoa não acha palavras, comparar com outra coisa, até coisas bem diferentes, em vez de insistir na mesma pergunta.
- **Deixar a pessoa se desdizer:** contradição não é erro, é refinamento. Fonte: https://jobstobedone.org/switch-interview/ , "Pause and recant".

### 12. Os cinco princípios de entrevista

[fato] Fonte: página-resumo do *Demand-Side Sales*, https://therewiredgroup.com/learn/demand-side-sales-101-stop-selling-and-help-your-customers-make-progress/ , seção "The Five Key Principles of Interviewing". Em resumo:
1. **Humildade:** você não sabe por que as pessoas compram; não suponha nada, investigue.
2. **Causalidade:** nada é aleatório; quem diz "foi por acaso" ainda não achou a causa.
3. **Trocas (*trade-offs*):** todo mundo abre mão de algo para progredir; descubra do quê.
4. **Desconexão:** a maioria não sabe por que faz o que faz; não aceite a resposta de superfície. Exemplo dele: alguém diz que comprou um colchão por impulso; ele pergunta há quanto tempo a pessoa não dorme bem, e são dois anos.
5. **Mentiras:** as pessoas contam uma história que se encaixa no mundo delas, sem má intenção (ele chama de "camada de bolo" da causalidade). Tática dele: se a pessoa diz que comprou "para ser saudável", pedir três outras coisas que ela fez recentemente pela saúde.
- [fato] Mesma página, seção "Finding the Set of Causes": o método se baseia mais em interrogatório criminal e de inteligência do que em pesquisa de mercado; "ficar saudável" é desejo, não causa. Também em Lenny's Podcast, 17:48 a 18:05.

### 13. Quem entrevistar (escolha de quem ouve)

- [fato] Só quem já tentou fazer o progresso; para algo que ainda não existe, estudar quem usa a alternativa de hoje. Exemplo dele: para um marketplace que não existia, estudaram por que pessoas abriam loja no eBay ou no Etsy. Fonte: Lenny's Podcast, 28:09 a 28:44; e 43:08 a 43:26 (a pergunta é o que as pessoas vão parar de usar quando o produto sair).
- [fato] Produto já estabelecido: falar com quem cancelou, porque quem sai também está fazendo progresso e o momento de luta fica visível. Fonte: Lenny's Podcast, 35:11 a 35:43.
- [fato] Primeiro passo mais simples que ele indica: dez pessoas que compraram recentemente, conversando não sobre o produto, mas sobre por que compraram, o que esperavam, o que temiam, do que abriram mão e como convenceram outra pessoa. Fonte: Lenny's Podcast, 34:04 a 34:25.
- [fato] Usuário habitual não serve: ele inventa o motivo. Quem trocou conta a história com detalhe. Fonte: Lenny's Podcast, 53:18 a 53:41; e Intercom, trecho sobre o café da manhã.
- [fato] Quando é hábito profundo, perguntar pelo **uso**, não pela compra (exemplo do chiclete: ninguém lembra quando comprou, mas lembra quando mascou). Ele chama isso de "pequena contratação" (*little hire*). Fonte: Lenny's Podcast, 52:26 a 53:09.
- [fato] Para quem paga e não usa ("receita zumbi"), a pergunta dele é por que a pessoa ainda não cancelou; aparecem ansiedades (dados que ela não sabe exportar etc.). Fonte: Intercom, trecho sobre *zombie revenue*.
- [fato] Começar entrevistando sobre o produto do concorrente é mais fácil, porque é difícil tirar o próprio produto da conversa. Fonte: Intercom, trecho final ("It always starts with an interview").

### 14. Os oito elementos de um job (análise depois da conversa)

[fato] Fonte: https://therewiredgroup.com/learn/complete-guide-jobs-to-be-done/ , seção "Jobs To Be Done Steps", com o exemplo do milkshake: contexto; momentos de luta; empurrões e atrações; ansiedades e hábitos; resultados desejados; critérios de contratação e demissão; trocas principais; qualidade básica do job (o que não pode ser violado). Mesma página: o job certo fica na altura do meio (de três a cinco jobs por produto); job não é dado demográfico, não é persona, não pertence a uma empresa (só pessoas têm jobs) e não existe compra por impulso.

### 15. Perguntar "por quê" várias vezes (a furadeira que vira Kindle)

[fato] Página-resumo do *Demand-Side Sales*, seção "The Frameworks for Demand-Side Selling": ele diz para perguntar por quê várias vezes e encadeia furadeira → furo → tomada → luminária → "quero ler melhor", concluindo que a pessoa precisava de um Kindle. Há uma tensão com outra fala dele (ver "Divergências").

### 16. Quando o método não serve, segundo ele

[fato] Lenny's Podcast, 51:11 a 52:21: quando não há escolha real (exemplo: plano de saúde dado pelo empregador) e quando a empresa quer que ele confirme os jobs que ela já acha que existem. Nesses casos ele faria observação de campo (etnografia), protótipos de alternativas, ou estudaria o uso em vez da compra.

### 17. *Learning to Build*: perguntas de autoexame

[fato] A página-resumo do livro (https://therewiredgroup.com/learn/learning-to-build-the-five-bedrock-skills-of-innovators-and-entrepreneurs/ , seção "Applying the Five Skills of an Innovator") lista perguntas que o construtor faz a si mesmo. As duas ligadas a esta pesquisa, em paráfrase: (perspectiva empática) eu entendo de verdade o ponto de vista dos outros, de dentro e de fora? (descobrir a demanda) quais dominós precisam cair antes de alguém dizer "hoje é o dia", e o que faz alguém largar outro produto e contratar o meu? Não é uma técnica de entrevista: é um checklist de quem constrói.

---

## Divergências entre as fontes dele

- **Quantas entrevistas:** "a partir de dez", ou 15 a 20 para iniciantes (guia completo, seção "How to identify Jobs To Be Done"); padrões em 5 a 8 (switch-interview, FAQ); começa a repetir em 7 ou 8, ele costuma fazer 10 e no máximo 12, e prefere duas rodadas de 12 a 24 seguidas (Lenny's Podcast, 29:10 a 29:25).
- **Duração:** uns 40 minutos (entrevista da câmera, 00:30); 45 a 90 minutos (switch-interview, FAQ); a maioria leva uma hora (Business of Software).
- **Etapas da linha do tempo:** seis marcos até a compra no jobstobedone.org (primeiro pensamento, procura passiva, evento 1, procura ativa, evento 2, compra); seis fases até o uso contínuo na página do *Demand-Side Sales* e no Lenny's Podcast; o guia completo fala em imagem de "sete etapas", sem listá-las no texto.
- **"Por quê" repetido:** a página do *Demand-Side Sales* manda perguntar por quê várias vezes; no Lenny's Podcast (30:53) ele diz que não dá para ficar perguntando "por quê, por quê, por quê" e troca por "me conte mais" e "me dê um exemplo".
- **Coautor de *Demand-Side Sales 101*:** Porchlight lista Moesta e Greg Engle; a página da Lioncrest lista só Moesta. A página da Re-Wired diz "nós escrevemos" e menciona Greg.

## Achados com dedução

- [dedução, provável] Para uma conversa curta com o dono, o que ele documenta como núcleo é: a história de um caso concreto que já aconteceu, em ordem de tempo, mais as quatro forças como única "lista" na cabeça. A partir de: switch-interview (passos 2 a 6), Lenny's Podcast 30:21 a 30:48 (sem roteiro, só as forças) e 34:04 a 34:25 (primeiro passo simples).
- [dedução, provável] O alerta dele contra entrevistar quem "vai fazer" ou "quer" se aplica a pedidos de funcionalidade: o pedido em si é a camada de "papinha" ou de fantasia, e o que conta é a última vez que a dor aconteceu. A partir de: Lenny's Podcast 36:43 a 37:23 (*bitchin' ain't switchin'*, Gantt no Basecamp) e 37:55 a 38:52 (camadas de linguagem).
- [dedução, possível] A técnica do "uso em vez da compra" (*little hire*) é a que ele descreve para quando a pessoa já usa algo há tempo e não lembra por que escolheu. Isso combina com o caso de algo que já existe no app mas é limitado. A partir de: Lenny's Podcast 52:26 a 53:41 e Intercom (receita zumbi). Ele não fala desse caso em software interno.
- [dedução, provável] As transcrições do Lenny's Podcast e da Business of Software são feitas por máquina ou pouco revisadas (há palavras trocadas e frases cortadas). Por isso os minutos indicados servem para conferir no áudio. A partir de: o arquivo de transcrição do episódio vem do sistema de transcrição do Substack, com falantes rotulados de forma genérica (SPEAKER_0, SPEAKER_1); e há erros visíveis no texto da Business of Software.

## Onde procurei e não achei

- Texto dos três livros: não li nenhum. A busca de trechos no Google Books bateu no limite de consultas; a reimpressão da HBR de 2016 hospedada por terceiro (relativimpact.com) recusou conexão; a HBR está atrás de assinatura.
- Capítulo de *Competing Against Luck* que cita o método de Moesta: não encontrado.
- O "cheat sheet" de perguntas e o curso *Mastering JTBD Interviews* do jobstobedone.org: estão atrás de e-mail ou pagamento (US$ 400, segundo a página inicial); não abri.
- Página "Learn" e catálogo de entrevistas do jobstobedone.org: o catálogo (de Chris Spiek, não de Moesta) só aponta para o Substack de Spiek; não segui.
- Página de livros da Re-Wired (https://therewiredgroup.com/books/): não mostra autores nem anos.

## Fora da pergunta

- As páginas de método do jobstobedone.org (switch-interview, four-forces, timeline, struggling-moment) foram publicadas em 04/06/2026 (metadado da página), num site relançado que vende curso. O conteúdo é assinado "Bob Moesta · Chris Spiek", então não dá para separar o que é de cada um.
- O caminho deste relatório (`pesquisa/moesta-consulta.md`) foi o pedido; o padrão do protocolo do pesquisador é `docs/pesquisas/<data>-<assunto>.md`.

## Perguntas que ficaram para outra pesquisa

1. O que o capítulo de entrevista de *Demand-Side Sales 101* diz além da página-resumo (exige o livro ou o e-book).
2. Em que capítulo e com que texto *Competing Against Luck* cita o método de Moesta, a entrevista do colchão e o caso dos condomínios (exige o livro).
3. Quais são as perguntas exatas do "cheat sheet" do jobstobedone.org (exige cadastrar um e-mail, o que precisa de autorização do dono).

---

## Páginas que abri e li

Site e materiais do próprio Moesta / Re-Wired Group:
- https://jobstobedone.org/ (página inicial: forças, linha do tempo, momento de luta)
- https://jobstobedone.org/switch-interview/ (passos 1 a 6, técnicas, FAQ; publicada em 04/06/2026)
- https://jobstobedone.org/the-four-forces/ (publicada em 04/06/2026)
- https://jobstobedone.org/the-timeline/ (publicada em 04/06/2026)
- https://jobstobedone.org/the-struggling-moment/ (publicada em 04/06/2026)
- https://jobstobedone.org/news/jobs-to-be-done-camera-interview/ (entrevista da câmera com transcrição; texto de Chris Spiek, entrevista com Moesta e Spiek; publicada em 19/04/2017)
- https://jobstobedone.org/news/a-new-catalog-of-jobs-to-be-done-interviews/ (só o resumo; texto de Chris Spiek)
- https://therewiredgroup.com/learn/the-top-10-jtbd-interview-tips/ ("Posted by Bob"; as 10 dicas)
- https://therewiredgroup.com/learn/complete-guide-jobs-to-be-done/ ("Posted by Bob"; oito elementos, desempacotar, não entrevistar sozinho)
- https://therewiredgroup.com/learn/demand-side-sales-101-stop-selling-and-help-your-customers-make-progress/ ("Posted by Bob"; resumo do livro, cinco princípios, fases)
- https://therewiredgroup.com/learn/learning-to-build-the-five-bedrock-skills-of-innovators-and-entrepreneurs/ ("Posted by Bob"; resumo do livro, cinco habilidades)
- https://therewiredgroup.com/ e https://therewiredgroup.com/books/ (só listagem)

Entrevistas e palestras com ele:
- https://www.lennysnewsletter.com/p/the-ultimate-guide-to-jtbd-bob-moesta (Lenny's Podcast, 24/08/2023; li a transcrição automática oficial do episódio pelo próprio Substack; os minutos citados conferem com essa transcrição)
- https://businessofsoftware.org/talks/understanding-your-customer-jtbd/ (palestra com entrevista ao vivo e transcrição; página publicada em 21/02/2023)
- https://www.intercom.com/blog/podcasts/podcast-bob-moesta-on-jobs-to-be-done/ (entrevista a Des Traynor; metadado: publicada em 12/05/2016, atualizada em 30/07/2020)

Dados dos livros:
- https://www.porchlightbooks.com/products/demandside-sales-101-bob-moesta-9781544509983
- https://www.porchlightbooks.com/products/learning-to-build-bob-moesta-9781544524009
- https://lioncrest.com/books/demand-side-sales-101-stop-selling-and-help-your-customers-make-progress
- https://lib.ut.ac.ir/site/catalogue/1235641 (registro de *Competing Against Luck*, com sumário)

Abri, mas não serve de prova:
- https://hbr.org/2016/09/know-your-customers-jobs-to-be-done (atrás de assinatura; só confirma autores e edição de setembro de 2016)
- https://commoncog.com/c/cases/moesta-retirement-condos/ (terceiro; só me apontou que o caso dos condomínios está em *Demand-Side Sales 101*, o que não conferi no livro)

## Só vi no resultado da busca

- https://www.koji.so/visuals/jtbd-switch-interview-six-phases
- https://cantina.co/discovering-why-people-really-hire-products/
- https://greatquestion.co/resources/claude-skills-library/jtbd-analyzer
- https://www.goodreads.com/notes/30055184-competing-against-luck/153898607-matthew-ackerman/f154d694-9b7f-458d-8706-b8eaa83d3197 (e outras notas de leitores no Goodreads)
- https://glama.ai/mcp/servers/@mpnikhil/lenny-rag-mcp/blob/b181b8f2cf8a242f98c80f43cae5ce42514d3771/transcripts/Bob%20Moesta.txt (cópia de terceiro da transcrição; usei a do Substack no lugar)
- https://www.antoinebuteau.com/lessons-from-bob-moesta/
- https://podwise.ai/dashboard/episodes/2502201
- https://innovation-creativity.com/bob-moesta-switch-interview-45-minute-script-guide/
- https://www.relativimpact.com/downloads/Christensen-etal-Jobs.pdf (tentei abrir; conexão recusada)
- https://oneknightinproduct.podbean.com/e/learning-the-bedrock-skills-of-innovators-entrepreneurs-with-bob-moesta-co-creator-of-the-jobs-to-be-done-framework-author-learning-to-build
- https://businessofsoftware.org/talks/bob-moesta-live-jobs-to-be-done-case-studies-and-problem-shooting
- https://businessofsoftware.org/2020/08/bob-moesta-demand-side-sales/
- https://www.moneylife.in/article/its-not-the-product-stupid/50080.html
- https://ellisonchair.tamu.edu/files/2020/10/Integrating-Around-the-Job-to-Be-Done.pdf
