# Pesquisa: Como Martin Fowler documenta a troca gradual de um sistema antigo por um novo (Strangler Fig e técnicas ligadas), e como cada passo é feito?

**Tipo:** técnica (método de trabalho de uma pessoa real) · **Para decidir:** como ensinar o agente Arquiteto a planejar cada troca de automação do n8n para código do projeto · **Pedido por:** Tech Lead · **Data da pesquisa:** 2026-10-21

## Resposta curta

O Fowler escreveu o nome e a ideia (bliki de 2004, renomeado em 2019, reescrito em 22/08/2024). O método detalhado não é dele: está em "Patterns of Legacy Displacement", de **Ian Cartwright, Rob Horn e James Lewis** (Thoughtworks), publicado no site dele a partir de 20/07/2021, com a última revisão em 05/03/2024. O método tem quatro atividades: definir o resultado que se quer, quebrar o problema em partes, entregar as partes e mudar a organização. A troca anda por **costuras** (pontos onde dá para desviar o fluxo sem mexer no velho), usa **código temporário** que é jogado fora no fim, passa **um subconjunto de cada vez** (por produto, cliente ou ID) e se protege com **rodar os dois em paralelo e comparar**. Para voltar atrás, a mesma costura manda o fluxo de volta ao velho.

Confiança: **quase certo** quanto ao que os textos dizem e às datas, porque li as páginas, e datas e autoria saem do HTML baixado. Ressalva: sete dos padrões listados são **rascunhos curtos** ("stub"), sem data e sem passo a passo, entre eles Dark Launching e Canary Release na versão da série. O passo a passo dessas duas técnicas vem dos verbetes antigos do bliki.

---

## Achados por técnica

Convenção: "CHL" = Ian Cartwright, Rob Horn e James Lewis. Tudo é paráfrase, salvo a única citação marcada. Os endereços abaixo são os que abri.

### 1. Strangler Fig Application (a figueira estranguladora)

1. **O que resolve.** [fato] Resolve a reescrita de um sistema crítico de uma vez só, com data de virada, que costuma falhar. Os motivos: demora, o negócio continua pedindo coisas novas no meio do caminho, o comportamento atual é difícil de documentar e boa parte dele nem é mais desejada. A saída é crescer o sistema novo em volta do velho e mover o comportamento aos poucos. Fonte: https://martinfowler.com/bliki/StranglerFigApplication.html (Martin Fowler, 22/08/2024).
2. **Passo a passo.** [fato] O texto de 2024 adota as quatro atividades de CHL, que não precisam ser feitas em sequência:
   - (a) definir o resultado que se quer e alinhar os interessados, revendo isso de tempos em tempos;
   - (b) decidir como quebrar o problema em partes, achando as costuras e separando as necessidades de negócio que o sistema atende;
   - (c) entregar as partes, que são pequenas e por isso levam pouco risco e trazem valor cedo, e esse valor paga o resto;
   - (d) mudar a organização (cultura, liderança, práticas, desenho das equipes, citando a Lei de Conway), senão o sistema novo apodrece igual ao velho.

   Fonte: a mesma página.
3. **Exemplo.** [fato] A versão de 2004 cita um projeto de Chris Stevenson (artigo apresentado na XP 2004) que entregou valor ao negócio antes de "estrangular" o velho. Ela também diz que a estratégia fundamental é a Event Interception, junto com a Asset Capture. Fonte: https://martinfowler.com/bliki/OriginalStranglerFigApplication.html (Martin Fowler, 29/06/2004).
4. **Armadilhas.** [fato]
   - O código temporário costuma enfrentar resistência por ir para o lixo; o texto defende que ele se paga em risco menor e valor mais cedo.
   - Sem mudar a organização, o problema volta.
   - A troca não fica fácil, só fica gradual e visível.

   Na versão de 2004, o Fowler diz duvidar que o caminho gradual custe mais, porque ciclos curtos evitam funcionalidade desnecessária. Ele também diz que um sistema novo deve ser desenhado para ser "estrangulado" no futuro. Fontes: as duas páginas acima.
5. **Fonte e datas.** [fato]
   - Original de 29/06/2004.
   - Revisão de 29/04/2019: troca de nome e de endereço de "Strangler Application" para "Strangler Fig Application", para reduzir a conotação violenta. Essa revisão está registrada na página de 2004.
   - Texto novo de 22/08/2024. A página de 2024 não mostra lista de revisões.
   - O endereço antigo `bliki/StranglerApplication.html` responde com redirecionamento 301 para o novo (conferi com `curl -I`).

### 2. Asset Capture (captura por ativo): ordem das partes e volta atrás

1. **O que resolve.** [fato] Como cortar a troca: muitos sistemas cuidam de um conjunto de "ativos" (funcionários na folha, contratos de leasing, negociações). Escolhe-se um subconjunto desses ativos para começar no sistema novo. Fonte: https://martinfowler.com/bliki/AssetCapture.html (Martin Fowler, 29/06/2004).
2. **Passo a passo.** [fato]
   - (a) Escolher os primeiros ativos. Os melhores costumam ser os simples, que andam rápido, ou os que o sistema velho atende especialmente mal.
   - (b) Criar um mecanismo de migrar o ativo do velho para o novo **e de volta**.
   - (c) Usar Event Interception para pegar só os eventos dos ativos capturados.
   - (d) Garantir que o velho **deixe de receber** eventos dos ativos que não são mais dele, por exemplo com um roteador por conteúdo.
3. **Exemplo.** [fato] Uma folha de pagamento nova que não sabe lidar com funcionário afastado por doença: com a migração nos dois sentidos, o funcionário volta para o sistema velho quando adoece.
4. **Armadilhas.** [fato] O Fowler diz que a migração reversa parece desnecessária, mas reduz risco. O arrependimento dele foi não ter capturado em pedaços menores, e o que travava era justamente não ter a migração nos dois sentidos.
5. **Fonte.** A mesma página (Fowler, 29/06/2004).

### 3. Event Interception (interceptação de eventos)

1. **O que resolve.** [fato] Permite ligar o novo ao velho mexendo o mínimo no velho: usa pontos de integração que já existem (fila de mensagens, API HTTP, conexão SQL, job em lote) como costura para interceptar eventos e mandar parte deles ao componente novo, **com ou sem duplicação**. Fonte: https://martinfowler.com/articles/patterns-legacy-displacement/event-interception.html (CHL, 05/03/2024).
2. **Passo a passo e mecanismos.** [fato] Os mecanismos descritos:
   - mensageria (Wire Tap, Message Router, Content-Based Router);
   - proxy reverso por host, caminho ou cabeçalho;
   - API gateway com Branch by Abstraction;
   - script injetado no modelo de página (progressive enhancement);
   - gatilho de banco antes do commit, que grava numa tabela de eventos e deixa a escrita seguir ou a aborta;
   - gatilho depois do commit, que só avisa;
   - CDC (leitura do log de transações), que o texto diz não ser interceptação propriamente.
3. **Exemplo.** [fato] No estudo de caso de extração de um domínio, a troca anda em quatro estágios:
   - (1) **lançamento escondido** dos serviços novos, sem nenhum consumidor, com o histórico migrado de uma vez e a sincronização por CDC, conferindo até 100% de paridade com o banco velho e corrigindo as divergências sem impacto no negócio;
   - (2) desviar **só as leituras** para o serviço novo, enquanto as escritas continuam no velho;
   - (3) desviar **as escritas**, e o serviço novo vira o "dono do dado" (System of Record), com relatórios e outros consumidores migrados;
   - (4) mover as regras de negócio para o serviço novo.

   O segundo exemplo é um script na loja velha que mostrava um carrossel de imagens novas quando havia imagens aprovadas.
4. **Armadilhas.** [fato]
   - Interceptar no banco já é tarde, porque o dado chegou.
   - Mudar o comportamento de escrita existente exige muito cuidado, pois pode estar "breaking a vital implicit contract" (citação conferida palavra por palavra no HTML da página).
   - O interceptador é mais uma peça para construir e operar.
   - A alternativa de alterar quem chama, sem interceptador, passa para quem chama o contrato, o tratamento de erro, o log, o monitoramento e os alertas.
   - Também há a "integração cadeira giratória" (o usuário faz parte no velho e parte no novo): é rápida, mas piora a experiência.

   [fato] A página **não trata** de processamento em dobro quando os dois sistemas pegam o mesmo evento, nem de ordem de eventos, nem de procedimento de volta atrás. Procurei por esses termos no texto e não estão lá.
5. **Fonte.** A mesma página (CHL; data única: 05/03/2024). O endereço antigo `bliki/EventInterception.html` responde com 301 para ela (conferi com `curl -I`).

### 4. Legacy Seam (costura)

1. **O que resolve.** [fato] Achar e criar costuras, que são pontos onde se muda o comportamento sem editar ali. Com uma costura dá para isolar para teste, pôr sondas para observar e desviar o fluxo para módulos novos. O termo é de Michael Feathers. Fonte: https://martinfowler.com/bliki/LegacySeam.html (Martin Fowler, 04/01/2024).
2. **Passo a passo.** [fato] Introduzir a costura (passar a função como parâmetro, usar um localizador de serviço ou, em TypeScript/JavaScript, uma variável de módulo trocável) e usar o "ponto de habilitação", o lugar onde se decide qual comportamento vale.
3. **Exemplo.** [fato] Um cálculo de preço que chama um serviço externo de frete. A costura em volta dessa chamada permite trocá-la. O texto diz que a costura poderia mandar clientes de alto valor para outra calculadora de frete.
4. **Armadilhas.** [fato] Pôr costuras num sistema antigo pode levar meses. O melhor mecanismo depende da linguagem e do estilo do sistema.
5. **Fonte.** A mesma página.

### 5. Branch by Abstraction (ramificar por abstração)

1. **O que resolve.** [fato] Fazer uma troca grande aos poucos sem parar de publicar o sistema. Fonte: https://martinfowler.com/bliki/BranchByAbstraction.html (Martin Fowler, 07/01/2014). O termo é de Paul Hammant, que o credita a Stacy Curl.
2. **Passo a passo.** [fato]
   - (1) Criar uma camada de abstração entre um trecho do código cliente e o fornecedor atual.
   - (2) Mover aos poucos todo o código cliente para essa camada.
   - (3) Construir o fornecedor novo atrás da mesma camada e virar um trecho de cada vez.
   - (4) Quando ninguém mais usa o velho, apagá-lo, e opcionalmente apagar a camada.

   Numa nota, o texto diz que dá para usar Feature Flags e rodar o fornecedor novo em ambiente de teste, comparando com o velho.
3. **Exemplo.** [fato] Jez Humble trocou o mapeador do banco e o framework de tela da ferramenta "Go". O texto também cita Steve Smith, com uma variação que confere se as duas implementações dão o mesmo resultado.
4. **Armadilhas.** [fato] Às vezes não dá para virar só parte dos clientes e é preciso virar todos de uma vez. O sistema tem que compilar e rodar certo o tempo todo.
5. **Fonte.** A mesma página. [fato] O artigo principal de CHL diz que o exemplo da loja usou Branch by Abstraction "em escala de subsistema", com as filas e o JDBC como camada de abstração (https://martinfowler.com/articles/patterns-legacy-displacement/).

### 6. Parallel Change (expandir e contrair)

1. **O que resolve.** [fato] Mudar uma interface de forma incompatível sem quebrar quem a usa. Fonte: https://martinfowler.com/bliki/ParallelChange.html (**Danilo Sato**, 13/05/2014). O texto credita a primeira documentação a Joshua Kerievsky, em 2006.
2. **Passo a passo.** [fato]
   - **Expandir:** a interface passa a aceitar o velho e o novo.
   - **Migrar:** os clientes mudam aos poucos.
   - **Contrair:** remove-se o velho.

   Uma Feature Flag pode escolher a versão durante a migração.
3. **Exemplo.** [fato] Uma classe `Grid` passa de coordenadas `x,y` para uma classe `Coordinate`. O texto também aplica o padrão a mudança de banco (o período em que os dois esquemas convivem) e a deploy (canary e blue-green).
4. **Armadilhas.** [fato] Durante a migração há duas versões para manter e os clientes se confundem sobre qual é a nova. Se a contração não for feita, você fica pior do que começou, e é preciso disciplina para terminar.
5. **Fonte.** A mesma página.

### 7. Transitional Architecture (arquitetura de transição)

1. **O que resolve.** [fato] Fazer o velho e o novo conviverem enquanto o comportamento é dividido entre os dois. Isso exige software temporário, comparado a um andaime de obra, que tem que ser removido no fim. Fonte: https://martinfowler.com/articles/patterns-legacy-displacement/transitional-architecture.html (CHL, 28/03/2022).
2. **Passo a passo.** [fato]
   - Criar costuras: Event Interception para eventos, Branch by Abstraction para APIs.
   - Inserir o novo nos fluxos do velho com Legacy Mimic.
   - Trocar acesso direto ao banco por uma API onde der; senão, replicar o estado com mimic ou interceptação, nos dois sentidos se preciso.
   - Isolar o novo dos conceitos do velho com uma camada anticorrupção.
   - Comparar caminhos alternativos até a arquitetura alvo, com custo e benefício de cada um.
3. **Exemplo.** [fato] A troca do middleware da loja em cinco passos:
   - um Event Router;
   - o gerenciador novo, com tradutor, adaptador e mimics do banco e dos relatórios;
   - o middleware desligado quando 100% do tráfego desviou;
   - o roteador e o mimic dos relatórios removidos quando outros componentes assumiram;
   - o último adaptador removido.
4. **Armadilhas.** [fato]
   - Peça temporária esquecida complica a manutenção, então vale gastar um pouco a mais para facilitar a remoção.
   - Dado é a parte mais difícil.
   - Não julgar o temporário como sem valor: medir pelo ganho de tempo e de risco.
   - Considerar que a troca pode demorar mais que o previsto.

   [fato] O texto diz que interceptar permite migrar um subconjunto de clientes, o que reduz a chance e o tamanho do estrago, e que a interceptação torna fácil voltar ao estado anterior se surgir problema sério.
5. **Fonte.** A mesma página (data única: 28/03/2022).

### 8. Legacy Mimic (imitador do sistema velho)

1. **O que resolve.** [fato] O novo conversa com o velho de modo que o velho não perceba nenhuma mudança, cumprindo um contrato que muitas vezes é implícito. Fonte: https://martinfowler.com/articles/patterns-legacy-displacement/legacy-mimic.html (CHL, 12/01/2022).
2. **Passo a passo.** [fato]
   - Estudar a arquitetura atual, a alvo e os processos de negócio de hoje e de amanhã.
   - Achar as costuras.
   - Construir o imitador, que pode ser de dois tipos:
     - **o que provê serviço:** o código novo atrás da interface velha, e quem chama nem sabe;
     - **o que consome serviço:** o novo chama o velho pelas interfaces que já existem.
3. **Exemplo.** [fato] Na extração de Logística de um monolito, um interceptador consome os eventos do velho e um replicador copia métricas para o banco de relatórios velho, no esquema dele. Os dois são temporários. A camada anticorrupção diante do parceiro externo é permanente e não é imitador.
4. **Armadilhas.** [dedução, provável, a partir do texto] A página não tem seção de armadilhas. Ela insiste que os imitadores são temporários e que o contrato do velho costuma ser implícito, ou seja, difícil de descobrir por inteiro.
5. **Fonte.** A mesma página.

### 9. Dark Launching (lançamento escondido) e o rodar em paralelo

1. **O que resolve.** [fato] Chamar o comportamento novo a partir de usuários reais sem que eles percebam, para medir carga e desempenho antes de anunciar. Fonte: https://martinfowler.com/bliki/DarkLaunching.html (Martin Fowler, 29/04/2020).
2. **Passo a passo.** [fato]
   - Construir a função nova sem tela.
   - Fazer o fluxo real chamá-la sem mostrar o resultado.
   - Ligar e desligar com uma Feature Flag, desligando se o desempenho preocupar.
   - Ajustar até ficar aceitável.
   - Só então revelar.

   O mesmo verbete diz que o lançamento escondido também permite **rodar em paralelo** uma funcionalidade reimplementada: o velho e o novo são chamados, os resultados são comparados, e só uma resposta volta para a tela.
3. **Exemplo.** [fato] Recomendações de venda cruzada no checkout de uma loja.
4. **Armadilhas.** [fato]
   - O verbete diz que a técnica serve melhor para o que melhora uma interação existente; para o que depende de escolha do usuário, o caminho é o Canary Release.
   - O nome sofreu "difusão semântica" e há quem chame canary de "dark launch".
   - Na série de CHL, a página Dark Launching (https://martinfowler.com/articles/patterns-legacy-displacement/dark-launching.html) é um **rascunho curto, sem data**. Ela diz só que a técnica costuma exigir mudanças no sistema velho e que, por esconder a mudança do usuário, pode obrigar a reaproveitar a experiência velha, o que não serve quando se quer trocar o processo.
5. **Efeito colateral em dobro.** [fato] O caso de mainframe de **Alessio Ferri e Tom Coggrave** planejou um proxy que rodaria o velho e o novo em paralelo (Dual Run) e compararia as saídas. A análise apontou que o mainframe gerava efeitos colaterais, como eventos de cobrança, e que seria preciso mudar o código do mainframe para não duplicar e o cliente não ser cobrado duas vezes. O mesmo texto separa as regras de identidade, que não podiam rodar nos dois sistemas ao mesmo tempo sem divergir, e para elas planejou virada de uma vez. Fonte: https://martinfowler.com/articles/uncovering-mainframe-seams.html (Ferri e Coggrave, publicado em partes de 26/03/2024 a 10/04/2024). [fato] O próprio texto diz que o trabalho **não foi para produção** no período em que a Thoughtworks participou.
6. **Comparar resultados.** [fato]
   - No mesmo artigo: o "Incremental Dual Run" alimenta o velho e o novo com a mesma entrada e confere se as saídas são iguais ou estão dentro de uma tolerância.
   - O artigo pede comparação vista de fora (do ponto de vista do cliente) como mínimo, e também dos resultados intermediários.
   - Exige "paridade de resultado", que não é paridade de funcionalidade.
   - Avisa que rodar os dois em paralelo não economiza; custa.
   - Fonte complementar, não do site do Fowler: o Thoughtworks Technology Radar, técnica "Parallel run with reconciliation", anel Trial, outubro de 2020. Mesma entrada nos dois, o usuário recebe o resultado do velho, os dois são comparados; a ferramenta citada é o Scientist, do GitHub. Página: https://www.thoughtworks.com/radar/techniques/parallel-run-with-reconciliation.

### 10. Canary Release (liberação canário): desviar o tráfego aos poucos

1. **O que resolve.** [fato] Reduzir o risco de uma versão nova liberando para um subconjunto pequeno de usuários antes de todos. Fonte: https://martinfowler.com/bliki/CanaryRelease.html (**Danilo Sato**, 25/06/2014).
2. **Passo a passo.** [fato]
   - Publicar o novo numa parte da infraestrutura sem usuário.
   - Mandar alguns usuários escolhidos, por amostra aleatória, por funcionários primeiro ou por perfil.
   - Aumentar conforme a confiança cresce.
   - Desligar o velho quando todos foram desviados.

   **Voltar atrás** é simplesmente mandar os usuários de volta para o velho até corrigir. O verbete descreve o canário como uma aplicação do Parallel Change.
3. **Exemplo.** [fato] O Facebook usa vários canários, o primeiro só para funcionários.
4. **Armadilhas.** [fato]
   - Manter várias versões ao mesmo tempo, de preferência o menor número possível.
   - Mudança de banco precisa do Parallel Change.
   - Não misturar canário com teste A/B.
   - Na série de CHL (https://martinfowler.com/articles/patterns-legacy-displacement/canary-release.html, rascunho curto sem data): a experiência fica visivelmente diferente para quem foi desviado, sobretudo quando parte do caminho volta ao velho; integrações e relatórios precisam continuar dando números totais coerentes enquanto o fluxo muda.
5. **Fonte.** As duas páginas acima.

### 11. Divert the Flow (desviar o fluxo) e Critical Aggregator

1. **O que resolve.** [fato] O "agregador crítico" (relatórios e indicadores que puxam dado de todo lado) congela o velho, porque ninguém ousa mexer nele. Divert the Flow começa a troca por ele: constrói um agregador novo, desacoplado das fontes, e desliga o do velho. A alternativa é deixá-lo por último, alimentado por um Legacy Mimic. Fontes: https://martinfowler.com/articles/patterns-legacy-displacement/divert-the-flow.html (CHL, 20/01/2022) e https://martinfowler.com/articles/patterns-legacy-displacement/critical-aggregator.html (CHL, 19/01/2022).
2. **Passo a passo.** [fato]
   - Mapear as fontes até a origem real, inclusive o dado que hoje é descartado.
   - Entender o uso real, sem copiar todos os relatórios.
   - Registrar como as saídas são produzidas e criar com os usuários **exemplos trabalhados** (entrada conhecida, saída esperada), que mostram depois qual dos dois está certo.
   - Entregar um relatório de cada vez.
   - Injetar dados conhecidos em testes automáticos, no mínimo no sistema novo.
   - Virar por grupos de usuários, com um período de **rodar em paralelo** antes do corte final.
   - Monitorar e alertar: se a atualização chegou, se está dentro dos limites, se o resultado está dentro da tolerância.
   - Deixar o paralelo ligado por um tempo, com alerta quando o velho e o novo divergirem demais.
3. **Exemplo.** [fato] Um cálculo financeiro feito com uma exportação do velho mais uma planilha que ninguém entendia: refazer do zero foi mais fácil que decifrar. Relatórios por hora ficam possíveis, mas os totais do mês ainda precisam bater com os números de antes.
4. **Armadilhas.** [fato]
   - O velho tem defeitos não descobertos, então as saídas raramente batem.
   - Há ajustes manuais escondidos que a liderança desconhece.
   - Não reintroduzir gambiarras antigas: corrigir na fonte.
   - Alimentar o data warehouse velho prende o novo ao formato e à frequência do velho.
5. **Fonte.** As duas páginas acima.

### 12. Extract Product Lines (separar por linha de produto): a ordem das partes

1. **O que resolve.** [fato] Um sistema único que atende vários produtos fica genérico demais e caro de testar. Separar por produto permite trocar um de cada vez. Fonte: https://martinfowler.com/articles/patterns-legacy-displacement/extract-product-lines.html (CHL, 21/07/2021).
2. **Passo a passo.** [fato]
   - Identificar as linhas de produto e mapear as capacidades de cada uma.
   - Identificar o que é compartilhado e mantê-lo no mínimo.
   - Escolher a primeira linha.
   - Desenhar a arquitetura só para essa fatia fina.
   - Escolher a estratégia técnica de migração (desvio por URL, desvio na entrada com roteador de mensagens, arquitetura de transição).

   **Critério de ordem:** pegar **a segunda linha mais arriscada**. Ela precisa ser grande o bastante para prender a atenção e o dinheiro do negócio, mas não tão arriscada que um problema derrube a empresa.
3. **Exemplo.** [fato] Uma seguradora com Auto, Casa, Vida e Pet. Por receita, a ordem seria Auto, Casa, Vida, Pet; por número de clientes, o inverso. Escolheram Casa. Fizeram um beta com clientes voluntários e depois 1%, 5%, 10% e assim por diante, ao longo de semanas, até 100%.
4. **Armadilhas.** [fato]
   - Separar demais.
   - Compartilhar demais.
   - Entregar tudo de uma vez.
   - Produto que só pode ir ao ar com o conjunto completo de funções, o que exige beta e desvio gradual.
5. **Fonte.** A mesma página.

### 13. Feature Parity (paridade de funcionalidade): o que evitar

1. **O que resolve.** [fato] É a tentativa de refazer tudo igual em tecnologia nova para não incomodar o negócio. CHL a chamam de armadilha. O texto registra que a Thoughtworks pôs o padrão em "Hold" (evitar) no Radar. Fonte: https://martinfowler.com/articles/patterns-legacy-displacement/feature-parity.html (CHL, 27/07/2021).
2. **Quando serve.** [fato] Só em exceções: telas de usuário avançado muito otimizadas e comportamento definido por especificação estável. Nesses casos, o passo a passo é levantar o escopo, fazer arqueologia, medir o uso real, escrever testes como especificação executável e acompanhar o avanço por processo de negócio de ponta a ponta.
3. **Exemplo.** [fato]
   - Uma logística refez funções para tipos de pacote que o negócio já tinha decidido abandonar.
   - Um cálculo financeiro com especificação fixa foi trocado com sucesso.
4. **Armadilhas.** [fato]
   - Subestimar o levantamento.
   - Copiar funções sem uso, defeitos e gambiarras.
   - Escopo sem fim.
   - Fatiar por camada técnica.
5. **Fonte.** A mesma página.

### 14. Revert to Source (voltar à fonte)

1. **O que resolve.** [fato] Com o tempo, outros sistemas passam a pegar dado do velho em vez da origem, e o velho vira a "fonte" de fato. O dado chega com campos a menos e atrasado. Fonte: https://martinfowler.com/articles/patterns-legacy-displacement/revert-to-source.html (CHL, 07/07/2022).
2. **Passo a passo.** [fato]
   - Mapear os fluxos de dado até a origem, de cima para baixo ou de baixo para cima (como um rastreio com corante).
   - Ligar o novo direto na origem.
   - Se não der, interceptar o mais perto possível da origem.
   - Usar junto com rodar em paralelo e conciliação para conferir se o velho altera o dado.
3. **Exemplo.** [fato] Um varejista passou a ler o estoque das lojas direto dos caixas, quase em tempo real, em vez do lote noturno do mainframe.
4. **Armadilhas.** [fato]
   - Sobrecarregar a origem.
   - Alteração do dado no velho sem documentação.
   - Fluxos de ida e volta, quando a atualização ainda precisa passar pelo velho para disparar processos que dependem dela.
5. **Fonte.** A mesma página.

### 15. Stop the World cutover (parar tudo para virar) e Incremental Displacement

1. **O que dizem.** [fato] Os dois são rascunhos curtos, sem data, de CHL.
   - **Stop the World cutover:** parar o negócio, por exemplo num fim de semana, para virar tudo. Viram falhas grandes quando não houve ensaio da virada. A volta atrás tem que ser planejada. Há pico de carga quando o negócio volta. CHL preferem o caminho incremental. Fonte: https://martinfowler.com/articles/patterns-legacy-displacement/stop-the-world.html.
   - **Incremental Displacement:** construir desde o início do jeito que se vai continuar depois de no ar. Não é realista fazer uma grande entrega e só depois passar a entregar rápido. Fonte: https://martinfowler.com/articles/patterns-legacy-displacement/incremental-displacement.html.

### 16. O artigo principal da série

1. **O que é.** [fato] Fonte: https://martinfowler.com/articles/patterns-legacy-displacement/ (CHL). As revisões registradas na própria página:
   - 20/07/2021: publicação do artigo;
   - 21/07/2021: Extract Product Lines;
   - 27/07/2021: Feature Parity;
   - 12/01/2022: Legacy Mimic;
   - 19/01/2022: Critical Aggregator;
   - 20/01/2022: Divert the Flow;
   - 28/03/2022: Transitional Architecture;
   - 07/07/2022: Revert to Source;
   - 05/03/2024: Event Interception.
2. **O que diz sobre entregar.** [fato] O difícil é cortar do velho, conviver com ele e por fim substituí-lo. As estratégias citadas são rodar em paralelo, desviar na entrada e desviar o fluxo.
3. **Exemplo e o que ensina.** [fato] A troca do middleware da loja, em ordem:
   - primeiro um **refactoring sem mudança de comportamento**: o Event Router passa a ler a fila velha e a repassar a mensagem intacta para outra fila, e o middleware velho, por configuração, passa a ler dessa outra;
   - depois o sistema novo é construído, e um recurso na loja velha permite rodar o velho e o novo em paralelo;
   - a virada usa uma segunda costura, de negócio: o roteador manda por ID de produto e depois por tipo, cada vez mais produtos;
   - com todos os produtos no novo, o middleware é desligado.

   Surpresa: relatórios críticos pararam de bater porque um data warehouse lia o banco do middleware, e foi preciso mais imitadores. A lição registrada: tornar explícito quanto o negócio dá de valor à redução de risco, contra o custo da arquitetura de transição.

---

## Respostas transversais (o que os textos dizem sobre cada ponto pedido)

- **Ordem das partes.** [fato]
  - Começar pelo que traz valor cedo e paga o resto (Strangler Fig 2024).
  - Ativos simples ou os que o velho atende mal (Asset Capture 2004).
  - A segunda linha mais arriscada (Extract Product Lines 2021).
  - Ou começar pelo agregador crítico, em vez de deixá-lo por último (Divert the Flow 2022).
  - Primeiro uma costura técnica que não muda nada, depois a costura de negócio para a virada (artigo principal).

  [fato] O artigo principal não traz regra geral de ordem.
- **Rodar os dois e comparar.** [fato]
  - Mesma entrada, só uma resposta vale e as duas são comparadas (DarkLaunching 2020; Radar 2020).
  - Exemplos trabalhados e alerta de divergência (Divert the Flow).
  - Paridade de resultado com tolerância e comparação vista de fora (Ferri e Coggrave 2024).
  - Lançamento escondido até 100% de paridade antes de qualquer consumidor (Event Interception 2024).
- **Desviar aos poucos.** [fato]
  - Por ID e depois por tipo de produto (artigo principal).
  - 1%, 5%, 10% até 100% (Extract Product Lines).
  - Por grupo de usuários (Divert the Flow; Canary Release).
  - Leituras antes de escritas (Event Interception).
- **Quando desligar o velho.** [fato]
  - Quando 100% do fluxo saiu dele (artigo principal; Transitional Architecture; Canary Release).
  - Quando nenhum cliente usa mais a versão velha, e aí remover também a peça temporária (Branch by Abstraction; Parallel Change).

  [fato, pelo resumo da transcrição] No podcast parte 2, os autores dizem que sistemas velhos muitas vezes nunca são desligados porque não se combinou o critério de desligamento.
- **Voltar atrás.** [fato]
  - Migração do ativo nos dois sentidos (Asset Capture).
  - Mandar os usuários de volta ao velho (Canary Release).
  - A interceptação torna fácil voltar (Transitional Architecture).
  - Feature Flag para desligar (DarkLaunching).
  - Na virada de uma vez só, a volta atrás tem que ser planejada e ensaiada (Stop the World).
- **Dois ligados ou nenhum ligado.** [fato] O único texto do site que trata de efeito colateral em dobro durante o paralelo é o de Ferri e Coggrave (cobrança em dobro; foi preciso mudar o velho para não duplicar). A Asset Capture diz para garantir que o velho deixe de receber eventos dos ativos que já são do novo.

  [fato] Nenhum texto lido trata do caso "nenhum dos dois ligado".

  [dedução, provável] O "rodar em paralelo" descrito pelo Fowler pressupõe que só um resultado chegue ao usuário. Numa ação que já é o efeito (mandar mensagem), chamar o novo "às escondidas" executaria o efeito, a menos que a saída do novo seja desviada ou contida. Concluo isso a partir de DarkLaunching 2020, do Radar 2020 e do caso de cobrança de Ferri e Coggrave.

## Onde procurei e não achei

- Event Interception (2024): nada sobre processamento em dobro, ordem de eventos ou procedimento de volta atrás. Procurei esses termos no texto inteiro.
- Página Dark Launching da série: sem data, sem passo a passo, sem método de comparação. É rascunho curto.
- Página própria de "Parallel Run" no site do Fowler: não encontrada. Aparece só como citação em Divert the Flow, Revert to Source e no artigo principal; o resumo da ferramenta de leitura indicou que o termo em Divert the Flow liga para o Radar da Thoughtworks.
- Palestra ou entrevista em vídeo do próprio Fowler sobre Strangler Fig: não encontrada na busca.
- GOTO Copenhagen 2022, "Patterns of Legacy Displacement" (Cartwright e Horn): a página só dá o ano, não o dia.
- Regra geral de ordem das partes no artigo principal: não existe; há só critérios dentro de padrões específicos.

## Fora da pergunta

- [fato] As páginas curtas da série (Dark Launching, Canary Release, Stop the World, Incremental Displacement, Extract Value Streams) mostram um aviso de rascunho pedindo para não compartilhar nem linkar o endereço, embora o artigo principal ligue para elas. Visto no HTML baixado em 2026-10-21.
- [fato] O texto de 2024 do Strangler Fig não usa mais o termo "Strangler Fig Application" no título da página, que agora é "Strangler Fig". Visto no `<title>` do HTML.

## Perguntas que ficaram para outra pesquisa

1. Como o GitHub Scientist (citado pelo Radar) e ferramentas parecidas comparam o velho com o novo quando o código tem efeito colateral (envio, cobrança), e o que a documentação delas diz sobre isso?
2. O que a documentação do n8n diz sobre desativar um workflow com segurança (execuções em andamento, fila, gatilhos agendados) na hora da virada?
3. O que diz o artigo de Pete Hodgson sobre Feature Toggles (martinfowler.com/articles/feature-toggles.html, 09/10/2017) sobre chave de desligar e tempo de vida de chaves de transição? Só abri o cabeçalho.

---

## Páginas que abri e li

Baixei o HTML de todas e conferi datas e autoria no texto. Nas marcadas com (*), li também pela ferramenta de resumo.

- https://martinfowler.com/bliki/StranglerFigApplication.html (*): Fowler, 22/08/2024
- https://martinfowler.com/bliki/OriginalStranglerFigApplication.html: Fowler, 29/06/2004, revisão de 29/04/2019
- https://martinfowler.com/bliki/AssetCapture.html: Fowler, 29/06/2004
- https://martinfowler.com/bliki/LegacySeam.html: Fowler, 04/01/2024
- https://martinfowler.com/bliki/BranchByAbstraction.html: Fowler, 07/01/2014
- https://martinfowler.com/bliki/ParallelChange.html: Danilo Sato, 13/05/2014
- https://martinfowler.com/bliki/CanaryRelease.html: Danilo Sato, 25/06/2014
- https://martinfowler.com/bliki/DarkLaunching.html: Fowler, 29/04/2020
- https://martinfowler.com/articles/patterns-legacy-displacement/ (*): CHL, 20/07/2021, última revisão 05/03/2024
- https://martinfowler.com/articles/patterns-legacy-displacement/event-interception.html (*): CHL, 05/03/2024
- https://martinfowler.com/articles/patterns-legacy-displacement/transitional-architecture.html (*): CHL, 28/03/2022
- https://martinfowler.com/articles/patterns-legacy-displacement/legacy-mimic.html (*): CHL, 12/01/2022
- https://martinfowler.com/articles/patterns-legacy-displacement/divert-the-flow.html (*): CHL, 20/01/2022
- https://martinfowler.com/articles/patterns-legacy-displacement/critical-aggregator.html: CHL, 19/01/2022 (li o começo)
- https://martinfowler.com/articles/patterns-legacy-displacement/extract-product-lines.html (*): CHL, 21/07/2021
- https://martinfowler.com/articles/patterns-legacy-displacement/feature-parity.html (*): CHL, 27/07/2021
- https://martinfowler.com/articles/patterns-legacy-displacement/revert-to-source.html (*): CHL, 07/07/2022
- https://martinfowler.com/articles/patterns-legacy-displacement/dark-launching.html (*): CHL, rascunho sem data
- https://martinfowler.com/articles/patterns-legacy-displacement/canary-release.html: CHL, rascunho sem data
- https://martinfowler.com/articles/patterns-legacy-displacement/stop-the-world.html: CHL, rascunho sem data
- https://martinfowler.com/articles/patterns-legacy-displacement/incremental-displacement.html: CHL, rascunho sem data
- https://martinfowler.com/articles/patterns-legacy-displacement/extract-value-streams.html: CHL, rascunho sem data
- https://martinfowler.com/articles/uncovering-mainframe-seams.html: Alessio Ferri e Tom Coggrave, 26/03/2024 a 10/04/2024 (li as seções de princípios, interfaces externas e conclusão)
- https://martinfowler.com/articles/feature-toggles.html: Pete Hodgson, 09/10/2017 (só o cabeçalho)
- https://www.thoughtworks.com/radar/techniques/parallel-run-with-reconciliation (*): Thoughtworks Radar, outubro de 2020, anel Trial
- https://www.thoughtworks.com/insights/podcasts/technology-podcasts/patterns-legacy-displacement-pt1 (*): 02/06/2022, Rebecca Parsons com CHL (lido pelo resumo da ferramenta, não ouvi o áudio)
- https://www.thoughtworks.com/insights/podcasts/technology-podcasts/patterns-of-legacy-displacement-pt2 (*): 16/06/2022, os mesmos participantes (lido pelo resumo da ferramenta, não ouvi o áudio)
- https://gotopia.tech/sessions/2167/patterns-of-legacy-displacement (*): GOTO Copenhagen 2022, Cartwright e Horn (só a página da sessão; não vi o vídeo)

## Só vi no resultado da busca

- https://en.wikipedia.org/wiki/Strangler_fig_pattern
- https://www.devoxx.co.uk/talk?id=21369 (Rob Horn)
- https://conferences.isaqb.org/software-architecture-gathering/session/patterns-of-legacy-displacement/ (Rob Horn)
- https://speakerdeck.com/hpgrahsl/a-monolith-on-the-dissecting-table-the-strangler-fig-pattern-in-action-at-devoxx-poland-2023 (terceiro)
- https://www.kafka-summit.org/sessions/dissecting-our-legacy-the-strangler-fig-pattern-with-debezium-apache-kafka (terceiro)
- https://developer.confluent.io/courses/microservices/the-strangler-pattern/ (terceiro)
- https://www.thoughtworks.com/insights/articles/embracing-strangler-fig-pattern-legacy-modernization-part-one (Premanand Chandrasekaran; vi só como link dentro do bliki de 2024, não abri)
