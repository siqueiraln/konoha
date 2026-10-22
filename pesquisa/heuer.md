# Pesquisa: Técnicas documentadas da análise de inteligência (Heuer, Kent, conclusão primeiro) para filtrar muita informação e entregar ao decisor só o que importa, sem perder o relevante nem se enganar

**Tipo:** técnica (método de trabalho de pessoas reais) · **Para decidir:** como o agente pesquisador filtra o que leva ao dono · **Pedido por:** Tech Lead · **Data:** 2026-10-21

## Resposta curta e o que mais importa (leia só isto se tiver pouco tempo)

1. **O filtro tem nome: diagnosticidade.** Uma informação só vale para a decisão se muda a chance relativa entre as explicações possíveis. Se ela combina com todas, não diz nada, por mais que pareça forte; vai para uma lista separada, não para a conclusão. (Heuer 1999, cap. 4 p. 45 e cap. 8 pp. 101-103.) **Quase certo.**
2. **Como aplicar: Análise de Hipóteses Concorrentes (ACH), 8 passos.** Listar todas as explicações razoáveis, cruzar cada informação com cada uma numa tabela, cortar o que não diferencia, tentar **derrubar** cada hipótese em vez de provar a preferida, testar o que acontece se a informação-chave estiver errada, relatar todas com a chance de cada uma, e dizer de antemão o que faria mudar de ideia. (Heuer cap. 8 p. 97; Tradecraft Primer 2009 pp. 14-15.) **Quase certo.**
3. **A mais provável é a que tem menos contra, não a que tem mais a favor.** Uma prova contra pode derrubar; muitas a favor não provam. (Heuer cap. 8 p. 108; checklist p. 176.) **Quase certo.**
4. **Mais informação não deixa a análise mais certa, só mais confiante.** O analista usa poucos fatores e acha que usa muitos. (Heuer cap. 5 pp. 51-59.) **Quase certo.**
5. **Malícia documentada:** dar peso ao que falta e devia estar lá (o cachorro que não latiu), desconfiar de informação vívida, de informação toda coerente vinda de amostra pequena ou repetida, e anotar cada surpresa. (Heuer cap. 8 p. 99; cap. 10 pp. 115-126; cap. 6 pp. 73-74.) **Quase certo.**
6. **Certeza em palavras:** Kent (1964) criou cinco faixas com números; o padrão oficial atual dos EUA (ICD 203, 2015) tem sete, de 1-5% a 95-99%, e proíbe misturar *confiança* e *chance* na mesma frase. Heuer manda pôr o número entre parênteses depois da palavra. **Quase certo.**
7. **Conclusão primeiro:** o ICD 203 exige a mensagem principal no começo; o manual de redação da Força Aérea (Tongue and Quill, 2015) descreve BLUF e BLIND (conclusão, impacto, próximos passos, detalhes por último). Detalhe e o que foi descartado vão por último ou em lista à parte. **Quase certo** (duas fontes oficiais abertas).
8. **Lacunas:** não abri o texto oficial do AR 25-50 do Exército (site fora do ar para mim); não li o livro de Heuer com Pherson (pago).

---

## As fontes primárias, conferidas

- [fato] **Psychology of Intelligence Analysis**, Richards J. Heuer, Jr., Center for the Study of Intelligence, Central Intelligence Agency, 1999, ISBN 1 929667-00-0. A página de rosto diz *Originally published in 1999* e que os textos são do autor, não posição oficial da CIA. PDF oficial completo (214 páginas de arquivo): https://www.cia.gov/resources/csi/static/Pyschology-of-Intelligence-Analysis.pdf (o nome do arquivo está grafado *Pyschology* no próprio site). Página do livro: https://cia.gov/resources/csi/books-monographs/psychology-of-intelligence-analysis-2 . Sumário (p. iii do PDF): Parte I Mecanismo mental (caps. 1-3), Parte II Ferramentas para pensar (cap. 4 Estratégias de julgamento p. 31; cap. 5 Você precisa mesmo de mais informação? p. 51; cap. 6 Mente aberta p. 65; cap. 7 Estruturar problemas p. 85; cap. 8 Análise de Hipóteses Concorrentes p. 95), Parte III Vieses (caps. 9-13, pp. 111-172), Parte IV Conclusões (cap. 14 p. 173).
- [fato] **Words of Estimative Probability**, Sherman Kent, *Studies in Intelligence* vol. 8, nº 4. Página: https://www.cia.gov/resources/csi/studies-in-intelligence/archives/vol-8-no-4/words-of-estimative-probability ; PDF: https://www.cia.gov/resources/csi/static/Words-of-Estimative-Probability.pdf (carimbo *Approved for release, CIA Historical Review Program, 22 Sept 93*; rodapé *Posted: May 08, 2007*). A página e o PDF **não mostram a estação/ano**.
  - [dedução, provável] publicado em 1964 (outono): o texto fala em *quase catorze anos* de experiência no escritório de estimativas criado em 1950 e usa como exemplo um prazo de *novembro de 1965*. O *Fall 1964* aparece num documento da sala de leitura da CIA que só vi no resultado da busca (o link abriu a página inicial).
- [fato] **A Tradecraft Primer: Structured Analytic Techniques for Improving Intelligence Analysis**, capa: *Prepared by the US Government, March 2009*. A página da CIA atribui a *um analista da Diretoria de Inteligência da CIA*, sem nome. PDF: https://www.cia.gov/resources/csi/static/955180a45afe3f5013772c313b16face/Tradecraft-Primer-apr09.pdf ; página: https://www.cia.gov/resources/csi/books-monographs/a-tradecraft-primer . 45 páginas de arquivo. Três grupos: diagnósticas (Checagem de premissas, Checagem de qualidade da informação, Indicadores, ACH), contrárias (Advogado do diabo, Time A/Time B, Alto impacto/baixa probabilidade, E se?) e imaginativas (Brainstorming, De fora para dentro, Red team, Futuros alternativos).
- [fato] **ICD 203, Analytic Standards**, Diretor de Inteligência Nacional dos EUA, assinada por James R. Clapper em 2 de janeiro de 2015 (substitui a de 21/06/2007), com emendas técnicas, uma assinada em 21 de janeiro de 2022. PDF: https://archive.dni.gov/files/documents/ICD/ICD-203.pdf (o endereço dni.gov redireciona para lá).
- [fato] **The Tongue and Quill, AFH 33-337**, Força Aérea dos EUA, 27 de maio de 2015, com a Mudança 1 de 19 de novembro de 2015, 370 páginas, *By order of the Secretary of the Air Force*. PDF na gráfica oficial do governo: https://www.govinfo.gov/content/pkg/GOVPUB-D301-PURL-gpo67301/pdf/GOVPUB-D301-PURL-gpo67301.pdf
- [fato] **Structured Analytic Techniques for Intelligence Analysis**, Randolph H. Pherson e Richards J. Heuer, 3ª edição, CQ Press (SAGE), dezembro de 2019, 384 páginas. Capítulos: 1 Introdução, 2 O papel das técnicas estruturadas, 3 Escolher a técnica certa, 4 Colaboração, 5 Organizar-se, 6 Exploração, 7 Diagnósticas, 8 Reenquadramento, 9 Previsão, 10 Apoio à decisão, 11 Futuro. Fonte: https://www.sagepub.com/en-us/cab/structured-analytic-techniques-for-intelligence-analysis/book255432 . **Não li o conteúdo** (livro pago).

Nota de leitura: a extração de texto dos PDFs da CIA perde as ligaduras *Th*, *fi*, *fl*, *ff* (sai *Te* por *The*, *frst* por *first*). Quem for citar Heuer palavra por palavra precisa conferir na página do PDF, não no texto extraído.

Nota de formato: por regra de direitos autorais, este relatório tem uma só citação literal (Kent, técnica 12). O resto é paráfrase com a página exata.

---

## As técnicas

### 1. Diagnosticidade da evidência

**O que resolve:** decidir o que é relevante para a decisão no meio de muita informação. Informação que parece forte mas combina com todas as explicações não ajuda a escolher.

**Passo a passo (como descrito):**
1. Ter na mesa mais de uma explicação possível (sem isso não há como medir).
2. Para cada informação, perguntar se ela é coerente, incoerente ou indiferente a cada explicação.
3. Se é coerente com todas, ela não tem valor diagnóstico: sai da análise principal.
4. As poucas que diferenciam devem guiar o julgamento, e são justamente essas que precisam ser reconferidas (precisão e outras leituras possíveis).
5. Refinamento opcional: para cada célula, perguntar qual a chance de eu estar vendo isto se esta hipótese for verdadeira; acrescentar notas de importância da informação e de quão fácil seria forjá-la ou escondê-la.

- [fato] Definição e analogia: febre alta diz ao médico que o paciente está doente, mas pouco diz sobre qual doença, porque combina com muitas. Heuer cap. 4, *Failure To Consider Diagnosticity of Evidence*, p. 45; repetido no cap. 8, passo 3, pp. 101-102.
- [fato] Experiência comum relatada: a maior parte da evidência a favor da hipótese preferida não ajuda, porque também combina com as outras. Cap. 8, p. 102.
- [fato] **Exemplo do texto:** tabela hipotética sobre se o Iraque retaliaria o bombardeio americano de 1993. A declaração pública de Saddam (E1) combina com todas as hipóteses, então não diz nada (ele poderia dizer que não retalia e retaliar, ou o contrário); já o aumento das transmissões de rádio de agentes (E4) é mais provável se houver retaliação, então diferencia. Cap. 8, Figura 15 e pp. 100-102. O próprio Heuer avisa que a tabela é inventada para ilustrar.
- [fato] Primer 2009, p. 15, nota 5: a evidência que serve a uma só hipótese tem valor diagnóstico; a que serve a várias ou a todas pode ser julgada sem importância para decidir qual é a mais provável. O primer também diz que o primeiro obstáculo do analista é identificar a informação relevante e diagnóstica no volume crescente de dados ambíguos (Introdução, p. 1).
- **Armadilhas apontadas:** a maioria dos analistas não conhece o conceito (cap. 4 p. 45; cap. 8 p. 101); a análise intuitiva raramente pergunta se a evidência-chave também combina com outras explicações (cap. 8, resumo, p. 108).

### 2. Análise de Hipóteses Concorrentes (ACH)

**O que resolve:** o hábito de escolher a primeira resposta que parece boa e depois juntar só o que a apoia (Heuer chama de *satisficing*, cap. 4 p. 44 e cap. 8 p. 95). Também deixa um registro de como se chegou à conclusão.

**Passo a passo (Heuer cap. 8, quadro *Step-by-Step Outline*, p. 97; detalhe pp. 96-108):**
1. **Identificar as hipóteses possíveis**, de preferência com pessoas de visões diferentes. Primeiro levantar todas, mesmo as remotas, e só depois julgar. Ao descartar, separar a hipótese **refutada** (há prova contra) da só **não comprovada** (não há prova a favor): a não comprovada fica viva. Não há número certo; mais de sete fica difícil de manejar, então agrupar (pp. 97-98).
2. **Listar evidências e argumentos a favor e contra cada uma**, no sentido amplo: incluir as próprias premissas e deduções, porque elas costumam decidir o julgamento final. Para cada hipótese, perguntar o que eu deveria estar vendo (ou não vendo) se ela fosse verdadeira e, se não estou vendo, por quê (p. 99).
3. **Montar a tabela**: hipóteses no topo, evidências na lateral. Percorrer **linha por linha** (uma evidência contra todas as hipóteses), marcando coerente, incoerente ou não se aplica. Heuer diz que este é talvez o passo mais importante e o que mais foge do jeito intuitivo (pp. 100-102).
4. **Refinar a tabela**: reescrever, juntar ou criar hipóteses; incluir fatores que estão pesando na sua cabeça mas não estão na tabela; **tirar** o que não diferencia e **guardar numa lista separada** como registro do que foi considerado (p. 103).
5. **Tirar conclusões provisórias** percorrendo **coluna por coluna** (uma hipótese contra toda a evidência), tentando rejeitar hipóteses. Olhar os *menos*: a hipótese com menos evidência contra é provavelmente a mais provável. Os *mais* valem muito menos, porque é fácil juntar uma longa lista coerente com quase qualquer hipótese razoável (pp. 103-105).
6. **Testar a sensibilidade**: voltar às poucas premissas ou evidências que decidem o resultado e perguntar e se estiverem erradas, enganosas ou tiverem outra leitura? Se houver chance de engano deliberado, olhar as fontes da evidência-chave e se pôr no lugar de quem planejaria o engano (motivo, oportunidade, meios). Pode ser hora de voltar à fonte original em vez de confiar na interpretação de outro (pp. 105-106).
7. **Relatar as conclusões com a chance relativa de todas as hipóteses**, não só da mais provável, porque o decisor pode precisar de plano de contingência. Todo argumento escrito fica incompleto se não diz que alternativas foram consideradas e por que caíram (pp. 106-107).
8. **Definir marcos para observar adiante**: o que, se aparecer, indicaria que as coisas tomam outro rumo. Dizer antes o que faria você mudar de ideia dificulta racionalizar depois (pp. 107-108).

- [fato] Versão resumida do primer 2009, pp. 14-15: mesmos passos, com dois acréscimos: perguntar que evidência não está aparecendo mas deveria, se a hipótese fosse verdadeira (e se pode ser ocultação), e monitorar indicadores coerentes e incoerentes com todas as hipóteses.
- [fato] **Exemplos do texto:** (a) tabela do Iraque, 1993 (Figura 15, p. 101); (b) teste nuclear da Índia em 1998: a comunidade de inteligência disse que não havia indício de teste próximo; com ACH, uma das hipóteses teria sido *a Índia vai testar e esconder os preparativos*, o que obrigaria a avaliar motivo, oportunidade e meios para esconder (pp. 108-109); (c) primer, p. 15: tabela sobre o ataque com sarin no metrô de Tóquio (1995), com quatro hipóteses (seita excêntrica, terrorista, movimento político, grupo criminoso) e pontuação de incoerência.
- **Armadilhas apontadas:**
  - A tabela não decide por você: se o resultado contraria sua opinião, é porque falta na tabela algo que pesa na sua cabeça; ponha lá (p. 105).
  - Contar *menos* é só uma ordenação grosseira; evidências têm pesos diferentes (p. 104).
  - Quem faz o procedimento costuma descobrir que o julgamento se apoia em pouquíssimos fatores, não na massa de informação (p. 105).
  - Não garante a resposta certa: depende de julgamento falível sobre informação incompleta; garante um processo adequado e um rastro auditável (p. 109).
  - Costuma deixar o analista **menos** confiante, porque mostra a incerteza real (pp. 109-110).
  - Os oito passos inteiros podem ser desnecessários com prática, exceto em temas muito controversos (p. 109).
  - O texto corrido (o formato dominante dos relatórios) não favorece comparar hipóteses; analistas temem que o leitor se apegue a uma alternativa rejeitada. Heuer diz que mesmo assim é preciso incluir (p. 107).

### 3. Procurar o que desmente, não o que confirma

**O que resolve:** a tendência natural de dar mais peso ao que confirma a crença que já se tem.

**Passo a passo:** dentro da ACH (passo 5) e como regra geral: começar pela evidência ou dedução que permite **rejeitar** hipóteses; aceitar provisoriamente só o que não se consegue refutar. Ao achar que já sabe a resposta, perguntar o que faria você mudar de ideia e ir buscar exatamente essa informação.

- [fato] Heuer cap. 4, *Failure To Reject Hypotheses*, pp. 46-48: nenhuma quantidade de evidência coerente prova uma hipótese, mas uma só incoerente pode refutá-la.
- [fato] **Exemplo do texto:** experimento de Wason com a sequência 2-4-6: os participantes testavam só exemplos que confirmavam a regra que imaginavam (números pares crescentes) e erravam; a regra certa era quaisquer três números crescentes (cap. 4, pp. 47-48).
- [fato] Checklist do analista, cap. 14: durante a coleta, se você acha que já sabe a resposta, pergunte o que te faria mudar de ideia e procure isso (p. 175); concentrar-se em argumentos contra cada hipótese (p. 175); a mais provável é a com menos evidência contra (p. 176).
- **Armadilhas apontadas:** a evidência de inteligência raramente permite refutação limpa, porque quase sempre há explicação para a evidência incoerente (enganos, fontes ruins), o que enfraquece a estratégia na prática (cap. 4, p. 48).

### 4. Ausência de evidência (o cachorro que não latiu)

**O que resolve:** o que falta não aparece no relatório e por isso some do raciocínio (*longe dos olhos, longe da mente*).

**Passo a passo:**
1. Para cada hipótese, listar o que teria de estar acontecendo e deveria deixar rastro.
2. Se o rastro não aparece, perguntar por quê: não aconteceu, não é observável, está sendo escondido, ou ninguém procurou?
3. Nomear explicitamente as variáveis sobre as quais falta informação, considerar hipóteses sobre o estado delas e **baixar a confiança** de acordo.
4. Perguntar se a falta é normal ou se ela própria é sinal de algo incomum.
5. Antes de escrever *não há evidência de que...*, perguntar: se fosse verdade, eu realisticamente veria evidência?

- [fato] Heuer cap. 8, passo 2, p. 99 (o que o adversário **não** fez para se preparar pode importar mais do que o que fez; referência a Sherlock Holmes); cap. 10, *Absence of Evidence*, pp. 119-120; cap. 8, p. 109 (a pergunta antes de *não há evidência*).
- [fato] **Exemplo do texto:** mecânicos experientes recebiam uma árvore de causas de *carro que não pega* com três ramos removidos; a categoria *outros problemas* subiu só metade do que deveria; em não mecânicos o efeito foi maior (cap. 10, pp. 119-120).
- [fato] Primer 2009, quadro de vieses, p. 2: é difícil julgar o impacto da informação que falta, mesmo quando se sabe da lacuna.
- **Armadilha apontada:** rejeitar a hipótese de engano só por não ver evidência dele; se o engano é bem feito, não se espera achar evidência fácil (cap. 8, p. 98; checklist p. 174).

### 5. Saber que mais informação não ajuda (e que tipo ajuda)

**O que resolve:** a sensação de que juntar mais dados deixa a conclusão melhor.

**Passo a passo (os quatro tipos de informação nova, cap. 5 pp. 57-59):** classificar o que chega em:
1. Mais detalhe sobre variáveis que já estão na análise (a maior parte do que chega): não muda a precisão, só aumenta a confiança.
2. Variáveis novas: em geral não melhoram a previsão, salvo quando preenchem uma lacuna conhecida.
3. Novo valor de uma variável que já importa (ex.: o cavalo vai carregar 106 libras, não 110): muda a precisão quando a variável é crítica.
4. Informação sobre **quais variáveis importam e como se relacionam** (o modelo mental): é o que mais afeta a precisão.

- [fato] Achados de pesquisa resumidos por Heuer (cap. 5, p. 52): com o mínimo necessário, mais informação geralmente não melhora a precisão, mas aumenta a confiança até o excesso; especialistas não sabem bem quais informações de fato usam e usam muito menos do que pensam.
- [fato] **Exemplo do texto:** apostadores profissionais de corrida de cavalos escolhiam 5, 10, 20 e 40 informações; a precisão não subiu com mais dados, a confiança subiu (cap. 5, pp. 53-55).
- [fato] Avaliação de Heuer: os tipos 1 e 2 têm impacto quase nulo na precisão mas são a maior parte da matéria-prima, e aumentam a confiança porque a conclusão parece apoiada por muitos dados (cap. 5, p. 59).
- **Armadilha apontada:** os achados não devem ser aceitos sem ressalva; há casos em que mais informação melhora a análise, e informação **contraditória** pode reduzir a confiança (cap. 5, p. 52).

### 6. Checagem de premissas (e análise de sensibilidade)

**O que resolve:** análises erradas costumam errar por uma premissa não questionada, não por informação errada. Como não dá para questionar tudo, é preciso achar as premissas-pino.

**Passo a passo (Primer 2009, pp. 7-9, quatro passos):**
1. Escrever qual é a linha de análise atual, à vista de todos.
2. Listar todas as premissas, ditas e não ditas, que precisam ser verdadeiras para a linha valer.
3. Desafiar cada uma: por que ela tem de ser verdadeira e se vale em todas as condições.
4. Ficar só com as que precisam ser verdadeiras para sustentar a linha, e dizer em que condições ou diante de que informação elas cairiam.
Perguntas de apoio listadas no primer (p. 9): quanta confiança há na premissa e por quê; o que a derrubaria; é premissa ou incerteza; já foi verdade e deixou de ser; se cair, muda a conclusão?

- [fato] Versão de Heuer: análise de sensibilidade informal; quão sensível é o julgamento final a mudanças nas variáveis principais; as premissas que decidem são as que se questionam; se o analista não consegue imaginar nada que o faria mudar de ideia, a mentalidade pode estar entrincheirada; procurar quem discorda, não quem concorda (cap. 6, pp. 69-70). ICD 203 exige declarar as premissas que sustentam o argumento ou cobrem lacunas e dizer o que acontece se estiverem erradas (seção D.6.e.(3)).
- [fato] **Exemplo do texto:** atirador de Washington, 2002: a hipótese de trabalho era homem branco, sozinho, com treino militar, numa van branca; o primer decompõe em premissas e avalia cada uma (a van branca era *possível*, com mais de 70 mil vans brancas registradas na região) e conclui que a checagem teria evitado restringir os suspeitos a um grupo que não incluía o autor real (pp. 8). Também a tabela *Premissas estratégicas não questionadas*, de 1941 a 2003 (p. 3).
- **Armadilha apontada:** premissas escondidas são das coisas mais difíceis de identificar, porque são tidas como verdade sem perceber (primer, p. 7); informação que contradiz uma premissa não declarada *se perde no ruído* (primer, p. 8).

### 7. Checagem da qualidade da informação

**O que resolve:** julgamentos ancorados em informação fraca, e ressalvas antigas que são esquecidas com o tempo. Ter muitas fontes não substitui ter informação boa examinada.

**Passo a passo (Primer 2009, pp. 10-11):** guardar a informação por tipo de fonte e data, com notas de pontos fortes e fracos; então: revisar todas as fontes quanto à precisão; identificar as que parecem mais críticas ou convincentes; conferir se a informação crítica tem confirmação suficiente e forte; reexaminar o que foi descartado antes à luz de fatos novos; marcar informação que foi retirada e rever as análises que dependiam dela; ver se a informação ambígua foi interpretada e ressalvada direito; dizer o nível de confiança em cada fonte.

- [fato] **Exemplo do texto:** citações das comissões sobre as armas do Iraque: excesso de confiança numa só fonte ambígua e em indícios de imagem ambíguos (primer, p. 11).
- [fato] ICD 203 (D.6.e.(1)) exige descrever qualidade e credibilidade das fontes (precisão, completude, possível engano, idade da informação, acesso, motivação, viés) e recomenda um resumo das fontes dizendo quais são as mais importantes para os julgamentos-chave.
- **Armadilhas apontadas por Heuer (cap. 10, pp. 122-124):** diante de informação de precisão incerta, a pessoa decide sim ou não e depois a trata como 100% certa ou a ignora (estratégia do *melhor palpite*), o que gera excesso de confiança; exemplo numérico: se o relato é 75% verdadeiro e, sendo verdadeiro, o evento tem 75% de chance, a chance real é 56%, não 75% (p. 123). E saber que a fonte pode estar manipulando não reduz o impacto da informação na cabeça do analista (p. 124).

### 8. Vieses na avaliação da evidência (o que Heuer descreve)

**O que resolve:** dar a cada informação o peso que ela merece como evidência, não o peso que ela tem na nossa cabeça.

**Os vieses e o antídoto que ele aponta (cap. 10, *Biases in Evaluation of Evidence*, pp. 115-126; resumo no Primer 2009, p. 2):**
- [fato] **Vividez** (pp. 116-119): informação vista, ouvida, pessoal, concreta pesa mais do que dado estatístico com mais valor. Antídoto: pouco peso a anedota e caso pessoal, a menos que se saiba que são típicos; nenhum peso se houver dado agregado melhor. Exemplo: médicos continuavam fumando conforme a distância da especialidade em relação ao pulmão; radiologistas, que viam radiografias todo dia, fumavam menos (p. 118).
- [fato] **Ausência de evidência** (pp. 119-120): ver técnica 4.
- [fato] **Sensibilidade excessiva à coerência** (pp. 120-122): informação toda coerente dá ilusão de validade, mas pode ser coerente porque é repetida (vários relatos derivados de um mesmo, que valem como um), ou porque a amostra é pequena ou enviesada (*lei dos pequenos números*). Antídoto: perguntar quão representativa é a evidência; se não dá para saber, a confiança deve ser baixa, por mais coerente que seja.
- [fato] **Evidência de precisão incerta** (pp. 122-124): ver técnica 7.
- [fato] **Impressão que persiste depois que a prova cai** (pp. 124-126): a explicação causal que a pessoa montou continua na cabeça mesmo depois que a evidência original é desmentida (*sino que tocou não destoca*, paráfrase de p. 125). Exemplo: fonte que se descobre controlada pelo adversário; é fácil racionalizar e manter as impressões que ela criou (pp. 125-126).
- [fato] Outros vieses do livro, só nomeados aqui: causalidade (preferir explicação causal ao acaso, supor direção centralizada, atribuir comportamento ao caráter e não à situação; cap. 11) e probabilidade (disponibilidade, ancoragem, cenário com muitos passos, taxa-base; cap. 12). O primer acrescenta excesso de confiança, especialmente em especialistas (p. 2).
- **Armadilha apontada:** os vieses persistem mesmo quando a pessoa sabe deles; Heuer compara a ilusões de ótica, que continuam enganando mesmo depois de conhecidas (cap. 9, p. 112).

### 9. Levar a surpresa a sério (quando mudar de ideia)

**O que resolve:** as pessoas mudam de opinião devagar demais.

**Passo a passo:** anotar cada fato inesperado; perguntar se ele combina com alguma hipótese alternativa; tratar um padrão de pequenas surpresas como primeiro sinal de que o entendimento está incompleto ou errado. Quando um indicador concreto contradiz uma premissa de fundo, subir o nível de alerta em vez de manter a premissa.

- [fato] Heuer cap. 6, *Recognizing When To Change Your Mind*, pp. 73-75; checklist, *Ongoing Monitoring*, p. 177.
- [fato] **Exemplo do texto:** estudo de Ben-Zvi sobre cinco ataques-surpresa (1941, 1973, entre outros): quando premissa estratégica e indicador tático divergiam, a premissa sempre venceu e nunca foi reavaliada (pp. 74-75). Também gerentes seniores bem-sucedidos que tratam a surpresa como amiga em vez de explicá-la (p. 73-74).
- **Armadilha apontada:** uma surpresa isolada é fácil de descartar (p. 74).

### 10. Indicadores ou marcos de mudança

**O que resolve:** a conclusão é provisória; o decisor precisa saber o que observar para perceber que ela caiu. Também tira a briga do pessoal quando há opiniões divididas.

**Passo a passo (Primer 2009, p. 12):** identificar hipóteses ou cenários concorrentes; fazer listas separadas do que se esperaria ver em cada um; rever as listas periodicamente para ver quais mudaram; apontar a hipótese mais provável pelo número de indicadores que mudaram. Útil fazer duas listas por hipótese: sinais de que está acontecendo e de que não está.

- [fato] Heuer cap. 8, passo 8, pp. 107-108. ICD 203 pede indicadores que, se detectados, mudariam os julgamentos ou a incerteza (D.6.e.(2), (3) e (4)).
- [fato] **Exemplo do texto:** tabela de indicadores de instabilidade política num país, com gatilhos (eleição contestada, alta de preço de comida ou energia, morte de figura-chave) (primer, p. 13).

### 11. Técnicas contrárias: advogado do diabo e alto impacto/baixa probabilidade

**O que resolve:** desconfiar do consenso e do que *todo mundo já sabe*, e não deixar passar o improvável que, se acontecer, custa caro.

**Advogado do diabo (Primer 2009, pp. 17-18):** resumir a conclusão dominante, as premissas e a evidência; escolher as premissas mais frágeis; revisar a informação procurando validade duvidosa, sinais de engano ou lacunas grandes; destacar o que apoia uma alternativa ou contradiz a linha atual; apresentar ao grupo; rotular o produto como exercício de advogado do diabo para o leitor não confundir com a posição oficial.
- [fato] Resultado possível segundo o primer: a linha atual está sólida; ou continua a mais forte mas precisa de mais análise em pontos; ou tem falhas e precisa mudar ou ganhar mais ressalvas (p. 17). Quando um grupo trabalha muito tempo no mesmo tema, é prudente supor que existe uma mentalidade forte (p. 17).

**Alto impacto/baixa probabilidade (Primer 2009, p. 22):** definir claramente o desfecho de alto impacto; montar um ou mais caminhos plausíveis até ele; inserir gatilhos possíveis; levantar ideias com pessoas de experiências variadas; para cada caminho, listar os sinais observáveis; listar o que desviaria o desfecho ruim.
- [fato] **Exemplos do texto:** avaliação do Departamento de Estado de 27/11/1941 dando 5 contra 1 que não haveria guerra com o Japão até 15 de dezembro; e o resumo presidencial de 6/08/2001 sobre a Al-Qaeda nos EUA (p. 23).
- [fato] Heuer, sobre o advogado do diabo, remete a Jervis para os pontos fortes e fracos e diz que a técnica tem história controversa na comunidade (cap. 6, p. 73 e nota 73).

### 12. Palavras de probabilidade estimativa (Kent) e como dizer a certeza

**O que resolve:** palavras como *possível* e *provável* são lidas com números muito diferentes por quem escreve e por quem lê; o decisor entende o que já pensava.

**Passo a passo (Kent, *Words of Estimative Probability*):**
1. Separar três tipos de afirmação: fato (conhecível e conhecido), julgamento sobre algo conhecível mas não sabido com precisão, e estimativa sobre algo que ninguém pode saber ainda (exemplo do campo de pouso: comprimento da pista é fato; *quase certamente militar* é julgamento; *provavelmente vão ampliar* é estimativa sobre o incognoscível). O texto deve deixar claro o que é conhecimento certo e o que é julgamento.
2. Isolar exatamente a coisa que precisa ser estimada e avisar o leitor que aquele trecho é o crítico (a *estimativa de estômago*).
3. Pensar em chances e escolher uma palavra de uma das cinco faixas: quase certo (93%, mais ou menos 6), provável (75%, mais ou menos 12), chances quase iguais (50%, mais ou menos 10), provavelmente não (30%, mais ou menos 10), quase certamente não (7%, mais ou menos 5). Fora disso, 100% é certeza e 0% impossibilidade.
4. Reservar *possível* para o que é importante, nem certo nem impossível, e cuja chance não dá para estimar; **nunca** pôr adjetivo nele (*possibilidade séria*, *bem possível*).
5. Fechar o julgamento de modo inconfundível e assumido. Citação conferida: "Let the judgment be unmistakable and let it be unmistakably ours." (Kent, parágrafo final do texto principal.)

- [fato] **Exemplo do texto:** NIE 29-51, março de 1951, sobre invasão da Iugoslávia: o texto dizia que o ataque devia ser considerado uma *possibilidade séria*; Kent pensava em 65 contra 35 a favor do ataque; o chefe do Planejamento do Departamento de Estado tinha entendido chance bem menor; entre os membros do próprio conselho, as leituras iam de 20 a 80 até 80 a 20.
- [fato] Nota aos leitores no próprio texto: *improvável* quer dizer cerca de 1 em 4 de **acontecer**, que é o jeito importante de ler para o decisor.
- **Armadilhas apontadas por Kent:** os *poetas* (colegas que preferem o efeito retórico e acham a precisão uma falsa exatidão) e o fato de que muitos leitores também são *poetas* e não percebem a precisão; o crescimento de sinônimos; dobrar verbo e advérbio (*acreditamos ser provável*), que matematicamente multiplicaria as chances; palavras de esquiva que tiram a responsabilidade do autor (*aparentemente*, *sugere*, *indica*, e sobretudo *segundo relatos* sem avaliação); quando não dá para estimar, dizer quais são os *se* ou chamar de premissa para planejamento, não de estimativa; e o caso dos 30%: escrever *improvável* para algo importante com 30% de chance soa mais negativo do que se quer (nota 13). Kent também relata que não conseguiu que a tabela fosse adotada.
- [dedução, quase certo] As faixas de Kent têm buracos (por exemplo, nada entre 12% e 20%, nem entre 60% e 63%): é a conta direta dos *mais ou menos* da tabela dele.
- [fato] **Heuer** (cap. 12, *Expression of Uncertainty*, pp. 152-156): expressões verbais são cascas vazias que o leitor preenche com o que já pensa; exercício de treino: sublinhar cada expressão de incerteza num relatório e escrever em cima o número que se acha que o autor quis dizer; um analista quis dizer 30% com *pode ser rompido em uma semana* e a coautora entendeu 80%; experimento com 23 oficiais da OTAN mostrou grande dispersão, exceto em *melhor que meio a meio* (Figura 18, com as faixas de Kent sombreadas). Antídoto: pôr entre parênteses, depois da palavra, uma razão de chances (menos de 1 em 4) ou uma faixa (5 a 20%); Heuer prefere razão de chances porque é mais intuitiva (p. 156). Armadilha extra: *neste momento* encolhe o prazo e baixa a chance, mas não a necessidade de precaução; 5% ao mês vira cerca de 60% em um ano (p. 156).
- [fato] Heuer também diz que *provavelmente verdadeiro* pode significar de 55% a 85%, deixando de 15% a 45% de chance de a decisão estar errada (cap. 8, p. 107).
- [fato] **Padrão oficial atual (ICD 203, 2015, D.6.e.(2)):** sete faixas, com duas listas de palavras equivalentes: quase nenhuma chance/remoto (1-5%), muito improvável (5-20%), improvável (20-45%), chance quase igual (45-55%), provável (55-80%), muito provável (80-95%), quase certo (95-99%). Regras: não misturar palavras das duas listas (ou avisar que são equivalentes); **não** pôr nível de confiança (*alta confiança*) e grau de chance na mesma frase; explicar a causa da incerteza e como ela afeta a análise; indicar o que mudaria a incerteza.
- [dedução, quase certo] As três tabelas (Kent 1964, Heuer 1999, ICD 2015) não batem entre si: *provável* é 63-87% em Kent, 55-85% no exemplo de Heuer e 55-80% no ICD 203. Quem adotar uma precisa escolher qual.

### 13. A conclusão primeiro (BLUF) e o julgamento-chave

**O que resolve:** o decisor lê pouco; a mensagem principal precisa estar onde ele vai ler, e o resto organizado para ele achar se quiser.

**Passo a passo, como descrito:**
1. **Saber a conclusão antes de escrever:** escrever uma frase de propósito, a única que você manteria se só pudesse manter uma (Tongue and Quill, cap. 3, p. 17). Se a pesquisa mudar a direção, mude a frase, não os dados (p. 53-54).
2. **Pôr no começo:** a introdução deve dizer claramente a conclusão; poucas preliminares; manter BLUF em mente (pp. 66-67). O ICD 203 exige a mensagem analítica principal logo no começo e, havendo vários julgamentos, uma mensagem principal tirada do conjunto (D.6.e.(6)).
3. **Para mensagens curtas ao chefe, o formato BLIND:** conclusão (*bottom line*), impacto na organização, próximos passos, detalhes que sustentam a conclusão. A ideia, segundo o manual, é dar substância suficiente para agir sem entregar tudo o que você sabe. BLUF é a versão sem estrutura fixa depois da conclusão (Tongue and Quill, cap. 12, p. 137).
4. **Cada parágrafo com uma ideia na primeira frase** (Tongue and Quill, cap. 7, p. 70).
5. **No julgamento-chave, dizer também:** a chance de cada alternativa e por que as outras caíram (Heuer cap. 8 passo 7, p. 106-107; checklist p. 176-177); a palavra de chance com número entre parênteses (checklist p. 177); as premissas de que a conclusão depende (Heuer p. 106; ICD 203 D.6.e.(3)); se o julgamento mudou ou não em relação ao anterior, e por quê (ICD 203 D.6.e.(7)); separar informação de premissa e de julgamento (ICD 203 D.6.e.(3)).
6. **Não fugir do julgamento difícil** para não errar: o ICD 203 pede apresentar todos os julgamentos úteis ao cliente e que a mensagem recebida seja a que o analista quis mandar, com chance, prazo e natureza do desfecho (D.6.e.(8)).

- **Armadilha apontada:** com público hostil, dar a conclusão primeiro pode fechar a porta antes do argumento; o manual sugere a ordem inversa nesse caso (Tongue and Quill, p. 54).
- [fato] Heuer: antes de começar, confirmar que a pergunta é a certa; o decisor pode não ter pensado bem no que precisa, ou a pergunta pode ter sido distorcida no caminho; não hesitar em sugerir algo um pouco diferente do que foi pedido (checklist, *Defining the Problem*, p. 174).

### 14. O que sai do texto principal (o *anexo*)

Nenhuma das fontes usa a palavra *anexo* como regra geral. O que elas mandam tirar do corpo e guardar à parte:
- [fato] Evidências e premissas sem valor diagnóstico: saem da tabela e vão para uma lista separada, como registro do que foi considerado (Heuer cap. 8, passo 4, p. 103).
- [fato] A tabela da ACH serve de registro resumido e trilha auditável de como se chegou à conclusão, e mostra o ponto exato de discordância se alguém discordar (Heuer cap. 8, pp. 105 e 109).
- [fato] Detalhes de apoio vão por último, depois da conclusão, impacto e próximos passos (BLIND, Tongue and Quill, p. 137).
- [fato] Resumo das fontes com pontos fortes e fracos, dizendo quais pesam nos julgamentos-chave (ICD 203, D.6.e.(1)).
- [fato] Tabelas baseadas em premissas levam o aviso grudado nelas, para não circularem separadas da ressalva (Kent, seção *To Estimate or Not*: tabelas impressas com aviso em vermelho).
- [fato] As hipóteses mais fracas continuam sendo relatadas, para serem monitoradas (Primer 2009, p. 15); o que fica fora do corpo é o detalhe, não a existência da alternativa (Heuer, p. 107).

---

## Onde procurei e não achei

- **AR 25-50 (Exército dos EUA, *Preparing and Managing Correspondence*), texto oficial:** os endereços oficiais de armypubs.army.mil deram *página não encontrada*; a cópia em maine.gov e a do DTIC deram acesso negado. Pelos resultados de busca, a edição em vigor é de 10/10/2020 e o requisito de pôr a ideia principal no começo estaria no parágrafo de padrões de redação do Exército, mas **não conferi** o texto nem o número do parágrafo (os resultados divergem: 1-38 em blogs, 1-44 na edição de 2001).
- ***A Compendium of Analytic Tradecraft Notes* (CIA, anos 1990), notas sobre resumo e conclusões:** não encontrado nas buscas.
- **Origem e primeiro uso do termo *bottom line up front*:** não pesquisado a fundo; não encontrado em fonte primária.
- **Conteúdo do livro Pherson e Heuer (3ª ed., 2019):** pago, não lido; só o sumário da editora.
- **Escala oficial de confiança (alta, moderada, baixa):** o ICD 203 não a define (conferido no texto); a escala do Conselho Nacional de Inteligência só apareceu em resultado de busca.

## Fora da pergunta

- O PDF oficial do livro de Heuer está hospedado com o nome grafado errado (*Pyschology*): https://www.cia.gov/resources/csi/static/Pyschology-of-Intelligence-Analysis.pdf . Quem procurar pelo nome certo pode não achar.
- O ICD 203 tem regra de privacidade: dado pessoal identificável só entra no produto se servir a um propósito analítico específico (D.5).
- A extração automática de texto dos PDFs da CIA quebra ligaduras (ver nota no início); afeta qualquer agente que cite esses PDFs pelo texto extraído.

## Perguntas que ficaram para outra pesquisa

1. Qual é o texto exato e o parágrafo do AR 25-50 (edição em vigor) sobre pôr a conclusão no começo?
2. Que técnicas o livro de Pherson e Heuer (3ª ed., 2019) acrescenta às do primer de 2009 para *apoio à decisão* (cap. 10)?
3. Existe estudo medindo se as técnicas estruturadas (ACH em especial) de fato reduzem erro de julgamento, e com que resultado?

---

## Páginas que abri e li

- Heuer, *Psychology of Intelligence Analysis*, 1999, PDF completo extraído e lido nos trechos: rosto e sumário; cap. 4 pp. 44-49; cap. 5 pp. 51-59; cap. 6 pp. 69-75; cap. 8 inteiro pp. 95-110; cap. 10 pp. 115-126; cap. 12 pp. 152-156; cap. 14 checklist pp. 173-177. https://www.cia.gov/resources/csi/static/Pyschology-of-Intelligence-Analysis.pdf
- Kent, *Words of Estimative Probability*, PDF completo: https://www.cia.gov/resources/csi/static/Words-of-Estimative-Probability.pdf ; página da CIA (só título e autor, sem texto): https://www.cia.gov/resources/csi/studies-in-intelligence/archives/vol-8-no-4/words-of-estimative-probability
- *A Tradecraft Primer*, março de 2009, PDF completo: https://www.cia.gov/resources/csi/static/955180a45afe3f5013772c313b16face/Tradecraft-Primer-apr09.pdf ; página da CIA: https://www.cia.gov/resources/csi/books-monographs/a-tradecraft-primer
- ICD 203, 2015 com emendas de 2022, PDF completo: https://archive.dni.gov/files/documents/ICD/ICD-203.pdf
- *The Tongue and Quill*, AFH 33-337, 2015, trechos pp. 15-17, 52-54, 66-70, 136-137: https://www.govinfo.gov/content/pkg/GOVPUB-D301-PURL-gpo67301/pdf/GOVPUB-D301-PURL-gpo67301.pdf
- Página da editora do livro Pherson e Heuer: https://www.sagepub.com/en-us/cab/structured-analytic-techniques-for-intelligence-analysis/book255432
- Blog de Matt Ström-Awn sobre BLUF, aberto **só** para achar o link do AR 25-50 (não usado como fonte): https://mattstromawn.com/writing/bluf/

## Só vi no resultado da busca

- Página do livro de Heuer na CIA (descrição: artigos de 1978-86 reeditados): https://cia.gov/resources/csi/books-monographs/psychology-of-intelligence-analysis-2
- Documento da sala de leitura da CIA citando Kent como *Studies in Intelligence* vol. 8, nº 4, outono de 1964: https://www.cia.gov/readingroom/node/845361 (a versão para impressão que abri mostrou só a página inicial)
- AR 25-50, 10/10/2020, cópia em maine.gov (acesso negado): https://www.maine.gov/dvem/policies/documents/AR%2025-50%20(10%20October%202020).pdf ; links oficiais que deram 404: https://armypubs.army.mil/epubs/DR_pubs/DR_a/pdf/web/r25_50.pdf e https://armypubs.army.mil/epubs/DR_pubs/DR_a/ARN32225-AR_25-50-003-WEB-6.pdf ; edição de 2001 no DTIC (acesso negado): https://apps.dtic.mil/sti/pdfs/ADA402203.pdf
- Pesquisa do NIU/ODNI sobre níveis de confiança: https://www.dni.gov/files/documents/FOIA/DF-2024-00001-NIU_Research_Short.pdf
- Verbete da Wikipédia sobre AR 25-50 e sobre BLUF (só apontam onde procurar).
