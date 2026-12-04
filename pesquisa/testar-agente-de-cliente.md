# Pesquisa: Como equipes que mantêm agentes de IA de atendimento no WhatsApp para vários clientes testam uma mudança no agente sem que a mensagem chegue a pessoas reais, sem gastar o crédito de IA do cliente e sem que o teste fique muito diferente do agente de verdade?

**Tipo:** técnica (como outros resolveram) · **Para decidir:** se a regra nova da Strong está certa ("a IA de um cliente se prova numa cópia dela no número de teste, e não no WhatsApp oficial do cliente") · **Pedido por:** Naruto · **Data:** 2026-12-04

## Resposta curta

Metade da regra bate com o que todos fazem: ninguém prova mudança de agente no canal oficial do cliente (*quase certo*). A palavra "cópia" é a parte fraca: quem resolveu prova **o próprio agente**, trocando só o canal e simulando ou desviando o que sai para fora; onde existe cópia, ela é refeita sempre a partir de uma fonte só, num sentido só (*provável*). E a Strong já tem o caminho "o próprio agente, canal trocado" para quem roda no motor padrão: o vínculo no número de teste.

**O que muda a decisão:**
1. [fato] Intercom, Vapi, Sierra, HighLevel, respond.io e Kommo testam o agente num simulador da própria plataforma, sem passar pelo canal. Kommo e respond.io testam dentro do construtor do próprio agente, com a configuração dele; nenhum dos seis descreve uma cópia mantida à parte.
2. [fato] Onde há cópia (Voiceflow, Botpress, n8n), ela fica igual porque se muda num lugar só e a cópia é sobrescrita inteira; só número, senhas e chaves são próprios de cada lado. O n8n diz: não edite a produção.
3. [fato] A Strong já faz isso: com o vínculo, quem testa fala pelo número de teste com o agente real do cliente, a IA é paga pela Strong (conferido no banco hoje) e o aviso à equipe vai para o celular de quem testa (5 desviados de 30/11 a 03/12). O plano de 30/11 já dizia: "A cópia na Capelli prova a cópia".
4. [dedução, provável] A clínica não cabe no vínculo: a IA dela mora em fluxos próprios do n8n, com o texto dentro dos nós e a chave de IA dela, e não tem vínculo. Para ela, a cópia é o único caminho hoje, e só fica fiel e de graça para ela se nascer do fluxo real com o número **e a chave** trocados. As provas de 24/11 a 03/12 usaram a chave dela (~R$ 186).
5. [fato] Nenhum simulador é igual ao real nas ações para fora: o Kommo não dispara automação nem transferência no teste, e o respond.io não roda automação nem follow-up e só simula a transferência; e o que roda, roda de verdade (no respond.io, agendamento de teste é agendamento real; no Vapi, a bateria montada à mão chama tudo de verdade até alguém simular cada ferramenta).

**Atenção:** num cliente com vínculo ativo, um aviso de reunião de teste chegou a duas pessoas reais em 03/12, e não verifiquei por onde saiu (se foi pelo vínculo, o desvio tem furo). O desvio da Strong deixa de fora o envio do lead ao sistema do cliente (Kommo, C2S) e a agenda externa da clínica, e a clínica usa Kommo. A uazapi não tem modo de teste: lá o número de teste é um chip comum, e a proteção vem do caminho, não do canal.

**Quem já resolveu:** Intercom (a simulação roda o procedimento real, as integrações devolvem uma resposta de teste salva e nenhuma conversa é criada; só a "prévia" toca o real). Sierra (cada versão publicada é um retrato fechado de código, textos, modelo e conhecimento; testes contra integrações simuladas barram a publicação). De outra área: Rails troca o destinatário de todo e-mail no ambiente de teste, no último passo antes de enviar; LaunchDarkly liga uma versão para pessoas escolhidas pela identificação delas (o mesmo que o vínculo por telefone).

**O que não se encaixa no nosso caso:** esses simuladores vêm prontos na plataforma, e no n8n a Strong teria de montar o seu. O n8n com ambientes e promoção exige plano Business ou Enterprise (não conferi o da Strong). No Kommo o teste gasta o crédito da própria conta, porque lá quem testa é o dono da conta; aqui quem testa é a Strong, e a conta é do cliente. "Modo sombra" (rodar a versão nova em conversas reais sem responder) dobra o gasto de IA e exige desligar toda ação que grava ou envia.

---

## Anexo

Todas as páginas da web foram lidas por ferramenta que resume (não no texto inteiro). Por isso, nada abaixo vem entre aspas das páginas de fornecedor: é paráfrase. Aspas só nos arquivos da Strong, conferidos.

### 1. As pistas do pedido, uma a uma

| Pista | Resultado |
|---|---|
| Número de teste ou sandbox do WhatsApp | Confirmada só para a API oficial: a Meta cria um número de teste que conversa com até 5 números cadastrados. A 360dialog tem sandbox com 1 destino e 25 mensagens. A uazapi não documenta nada parecido. Ver seção 5. |
| Modo sombra e *replay* | Existem e estão documentados (LangSmith, Arize). Servem para comparar versões em conversas reais sem enviar, mas exigem desligar toda ação que grava e dobram o gasto de IA. Ver seção 4. |
| *Feature flag* por número | O padrão existe (LaunchDarkly: versão por pessoa, pela identificação dela). O vínculo da Strong já é isso. A divisão de tráfego do Voiceflow não é por pessoa, é por porcentagem. |
| Como as plataformas testam | Simulador dentro da plataforma, sobre o próprio agente. Ver seção 2. |
| Manter a cópia igual ao real | Fonte única e promoção num sentido só, com canal, senhas e chaves próprios de cada lado. Ver seção 3. |

### 2. Simulador da plataforma (o próprio agente, sem passar pelo canal)

| Quem | Como testa | O que acontece com ações para fora | Quem paga | Fonte |
|---|---|---|---|---|
| Intercom Fin | Simulação: uma IA faz o papel do cliente e outra julga; roda em segundo plano, sem criar conversa | Na simulação as integrações nunca são chamadas; devolvem a resposta de teste salva (vazio, se ninguém salvou). Só a "prévia" chama sistemas reais e pode agir sobre o cliente escolhido | Cota mensal de simulações no plano (250 a 12.500) | Ajuda Intercom, artigos 12599517 e 14077180 (sem data); Evals lançado em 05/11/2026 |
| Vapi | Simulações em chat (mais rápidas e baratas) ou voz, com critérios de sucesso | Simular uma ferramenta é por ferramenta; bateria montada à mão começa sem nada simulado (tudo real); a gerada pelo Vapi já simula o que sai para fora; transferência externa encerra a simulação sem discar | Não encontrado (página de preço separada, não aberta) | docs.vapi.ai, simulations-overview e simulations-advanced (sem data) |
| Sierra | Simulações geradas dos procedimentos e de conversas antigas; uma IA juiz; podem barrar a publicação como teste automático | Testes rodam contra integrações simuladas | Não encontrado | Blog Sierra, 03/06/2024 e 19/08/2025 |
| HighLevel (agências, várias contas de cliente) | "Teste seu agente" no construtor; mensagens simuladas, não vão ao contato | Não diz | Não diz | Ajuda HighLevel, artigo 155000009354, alterado em 27/10/2026 |
| respond.io (WhatsApp) | Aba de chat no próprio construtor do agente; contato simulado, fora da caixa de entrada | Agendamento de teste é real e pode mandar e-mail de confirmação; registros no HubSpot são criados de verdade; automações e follow-up não rodam; transferência é simulada. Pelo resumo da ferramenta (não conferi no texto), a página manda conferir o comportamento real publicando e usando um contato de teste | Cada chamada de integração gasta 1 crédito, igual ao real | Ajuda respond.io, publicada em 30/11/2026 |
| Kommo (CRM com WhatsApp) | Prévia no construtor, com as fontes, ações e ajustes configurados | Não dispara automação nem transferência; transferência encerra a prévia | O teste gasta o crédito de IA da própria conta, com limite de prévias | Ajuda Kommo, publicada em 30/11/2026 |

- [dedução, provável] O padrão de mercado é: o mesmo agente, um simulador no lugar do canal, ações para fora simuladas ou bloqueadas, e no fim uma conversa real com um contato de teste. A partir das seis linhas acima.
- [dedução, provável] O ponto em que o teste mais difere do real é sempre o mesmo: transferência, follow-up, automação e integrações. A partir de respond.io, Kommo, Vapi e Intercom.

### 3. Cópia mantida igual: ambientes e promoção

| Quem | Como mantém a cópia igual | O que é próprio de cada lado | Fonte |
|---|---|---|---|
| Voiceflow | Um "ambiente" é uma cópia da configuração do agente no mesmo projeto, criado por clonagem. Publicar um não publica o outro. Juntar substitui o conteúdo do principal pelo da cópia (não mistura mudanças) | Valores das senhas; números de telefone (do projeto, atribuídos a um ambiente) | Docs Voiceflow, environments/overview (sem data; só no resultado da busca: lançado em abril de 2026) |
| Botpress | Recomenda um robô separado para desenvolvimento, homologação e produção; "Copiar para o robô" sobrescreve fluxos e variáveis do destino; a página cita o uso para manter robôs de vários clientes iguais e separados | Integrações já configuradas no destino ficam como estão | Docs Botpress, copy-to-bot (sem data) |
| n8n | Edita-se no n8n de desenvolvimento, envia-se ao Git, puxa-se na produção; a página diz para não editar a produção e enviar dela | Valores de credenciais e de variáveis nunca viajam; cada lado põe os seus | Docs n8n, push-and-pull-changes (sem data). Exige Business ou Enterprise (auto-hospedado) |

- [dedução, provável] O que impede a cópia de divergir não é cuidado, é a regra do sentido único: muda-se num lugar e o outro é sobrescrito, nunca os dois à mão. A partir das três linhas.
- [dedução, possível] Com fluxos do n8n duplicados à mão (seção 6), a Strong está no caso que essas ferramentas evitam.

### 4. Rodar a versão nova sem enviar

- [fato] LangSmith ("backtesting"): pega conversas reais da produção, transforma num conjunto de teste, roda a versão nova e compara com o que a antiga respondeu, com as mesmas notas automáticas. A página não diz se as ferramentas são simuladas; no exemplo, a versão nova chama a ferramenta de busca de verdade. Docs LangChain, run-backtests-new-agent (sem data).
- [fato] Arize (modo sombra): a versão nova roda ao lado da atual com as mesmas mensagens e só a atual responde; agente que executa ações reais em sombra não é sombra, é uma segunda produção; toda gravação, pagamento, e-mail e chamado precisa ser simulado; o gasto de IA nessa fatia dobra; duas rodadas da mesma versão já dão respostas diferentes, então é preciso medir essa diferença antes. Glossário Arize (sem data).
- [dedução, possível] A Strong guarda as conversas (banco e histórico do n8n), então um *replay* da clínica é possível em tese; o custo é desligar, nos fluxos, cada nó que grava ou envia. Não medi quantos são.

### 5. Número e canal de teste dos provedores

- [fato] Meta (API oficial): ao começar, a Meta cria uma conta e um número de teste; esse número só troca mensagens e ligações com até 5 números cadastrados. Página de sandbox de ligações da Meta (sem data). [só no resultado da busca] O guia de início diz que, com esses recursos de teste, não se paga pelas mensagens.
- [fato] 360dialog: sandbox com um destino fixo (o próprio número), no máximo 25 mensagens, sem modelos próprios nem mídia. Docs 360dialog, sandbox (sem data).
- [fato] Twilio: credenciais de teste não cobram, não ligam para número real e não mudam a conta; números "mágicos" simulam erros. Docs Twilio, test-credentials, alterada em 15/09/2026. Não serve para conversar com o agente: só valida chamadas à API.
- [fato] uazapi: a documentação não fala de modo de teste, número de teste nem envio simulado. docs.uazapi.com, lida em 04/12/2026.
- [dedução, provável] Com a uazapi, "número de teste" é um chip comum, que manda mensagem para qualquer um. O que protege é o caminho (quem pode falar com ele e para onde vão os avisos), não o canal.

### 6. O que a Strong já tem (código, documentos e banco, só leitura)

- [fato] Vínculo: telefone de quem testa + número de teste → empresa e agente do cliente; o resto da cadeia é o de produção. `docs/superpowers/specs/2026-08-31-instancia-teste-multiempresa-design.md`, seções 2 e 3.
- [fato] Esse desenho de 31/08 descartou a empresa espelho: "Testaria só o texto da IA — a parte que menos quebra." (mesmo arquivo, linha 102), e escolheu a base real do cliente porque "O que quebra em implantação é o acoplamento (etapa, campo personalizado, agendamento, funil), e nada disso aparece em sandbox" (linha 91).
- [fato] O plano de 30/11 sobre o número de teste: "A cópia na Capelli prova a cópia; o erro que estiver na configuração do cliente só aparece com lead de verdade." `docs/projetos/numero-de-teste-nas-configuracoes/plano.md:27` (também :22).
- [fato] Quem paga a IA no teste: a rodada de teste usa a chave da "empresa pagadora" do número de teste. `supabase/migrations/20261127170000_ia_langgraph_chave_da_rodada.sql:39-48`; "quem paga continua sendo a Strong" em `docs/projetos/testes-bancada-capelli/projeto.md:43`.
- [fato, conferido ao vivo] Banco de produção, consulta só de leitura em 04/12/2026: 1 número de teste ativo, da empresa de teste, pagadora STRONG SALES GROUP, 18 vínculos ativos em 5 empresas clientes; a clínica não está entre elas. A tabela de avisos desviados tem 5 linhas, de 30/11 a 03/12.
- [fato] O desvio de avisos e da agenda Google vale para todo aviso à equipe que nasce de um contato de vínculo; "Ficam fora: avisos da empresa como um todo (saldo, queda, bloqueio, relatório), envio do lead a sistemas do cliente (C2S, Enviar das automações, Kommo) e a agenda externa da clínica." `docs/adr/0259-teste-nao-avisa-gente-de-verdade.md:11-12,18`.
- [fato] Na clínica, o texto que a IA segue mora dentro do nó de cada fluxo do n8n, e mudar o agente na tela do CRM não muda o que a IA faz; a integração com o Kommo passa por um fluxo do n8n. Memória do bot Strong, `~/.orca/bots/strong/memory/dashstrongsalesia.md:12` (decisão do dono de 25/11). Não conferi no n8n ao vivo.
- [fato] As baterias de teste da clínica usam a credencial de IA dela no n8n, e o custo caiu no extrato dela (~R$ 186 de 24/11 a 03/12). `~/.orca/bots/strong/MEMORY.md:23`.
- [fato] Já há cópias à mão: em outro cliente, "fluxo n8n duplicado à mão" por clínica (`memory/dashstrongsalesia.md:9`); em 02/12, "testes em cópia rodando" no n8n (`memory/dashstrongsalesia.md:37`).
- [fato] Os envios de prova da clínica saíram do número de teste para o WhatsApp oficial dela (API oficial), e não o contrário. `~/.orca/bots/naruto/konoha-freio/envio-de-teste.md`, seção "Atenção".
- [dedução, provável] Por isso a regra junta dois casos diferentes: cliente no motor padrão (o vínculo já testa o agente real, sem custo para o cliente e com aviso desviado) e cliente com fluxos próprios no n8n (o vínculo não alcança; sobra a cópia). A partir dos fatos acima.

### Onde procurei e não achei

- Modo de teste ou sandbox da uazapi: documentação oficial e busca; nada.
- Se a simulação da Intercom, do Vapi e da Sierra roda sobre o agente publicado ou uma cópia: as páginas não dizem.
- Preço das simulações do Vapi e da Sierra: não abri a página de preço do Vapi; a Sierra não publica.
- Equipe ou agência que mantenha agentes de WhatsApp de vários clientes em n8n e descreva como testa: não achei relato de primeira mão; só os artigos de ajuda das plataformas acima.
- O que o próprio n8n oferece para testar um fluxo sem enviar (dados fixados, execução manual): não pesquisei.
- Validade de 90 dias e regras de remoção de destino do número de teste da Meta: só em blog de terceiro; não confirmei.

### Fora da pergunta

- [fato] O aviso de reunião de teste que chegou a duas pessoas reais em 03/12 foi num cliente que tem vínculos ativos no número de teste (banco, 04/12; `konoha-freio/spec-envio-de-teste.md:11`). Não investiguei o caminho.

### Perguntas que ficaram para outra pesquisa

- Por onde saiu o aviso de reunião de teste de 03/12: pelo vínculo (furo no desvio) ou por outro caminho?
- Os fluxos próprios da clínica no n8n podem receber o número e a chave como parâmetro (uma fonte só), ou precisam ser copiados?
- Qual é o plano do n8n da Strong, e ele permite ambientes com promoção?
- Uma prova da clínica, pelo caminho que for, empurra o lead para o Kommo dela?

### Páginas que abri e li · Só vi no resultado da busca

Abri e li (todas resumidas por ferramenta):
- https://www.intercom.com/help/en/articles/14077180-evals-vs-simulations-vs-batch-tests-vs-previews : o que cada teste da Fin faz e qual toca o real.
- https://intercom.com/help/en/articles/12599517-run-simulations-for-fin-procedures : simulação sem chamar sistema externo; cota mensal; critérios.
- https://www.intercom.com/changes/en/162626-fin-evals-test-every-change-to-fin-before-it-reaches-customers : Evals, 05/11/2026.
- https://docs.vapi.ai/observability/simulations-overview.md : chat x voz; critérios.
- https://docs.vapi.ai/observability/simulations-advanced.md : simulação de ferramenta, uma por uma; bateria à mão sem simulação.
- https://sierra.ai/blog/agent-development-life-cycle : versão como retrato fechado; integrações simuladas (03/06/2024).
- https://sierra.ai/blog/simulations-the-secret-behind-every-great-agent : simulações barrando publicação (19/08/2025).
- https://help.gohighlevel.com/support/solutions/articles/155000009354-how-to-test-outbound-conversations-in-conversation-ai : teste simulado, não vai ao contato (27/10/2026).
- https://respond.io/help/ai-agents/how-to-test-ai-agents : teste no construtor; integrações reais; crédito (30/11/2026).
- https://support.kommo.com/docs/testing-the-ai-agent : prévia gasta crédito da conta; sem automação nem transferência (30/11/2026).
- https://www.voiceflow.com/docs/documentation/deploy/environments/overview.md : ambientes como cópias; juntar substitui; segredos e números por ambiente.
- https://www.voiceflow.com/docs/courses/migrate-to-environments.md : migração do modelo antigo (sem data).
- https://botpress.com/docs/studio/concepts/copy-to-bot : copiar para o robô; robôs separados por ambiente e por cliente.
- https://docs.n8n.io/administer/use-source-control-and-environments.md : planos que têm ambientes.
- https://docs.n8n.io/administer/use-source-control-and-environments/push-and-pull-changes.md : credenciais e variáveis não viajam; não editar a produção.
- https://docs.langchain.com/langsmith/run-backtests-new-agent.md : replay de conversas de produção.
- https://arize.com/glossary/shadow-testing-llms-agents/ : modo sombra, ações simuladas, gasto dobrado.
- https://developers.facebook.com/documentation/business-messaging/whatsapp/calling/sandbox : número de teste, até 5 destinos.
- https://developers.facebook.com/documentation/business-messaging/whatsapp/business-phone-numbers/phone-numbers.md : número de teste criado automaticamente.
- https://developers.facebook.com/documentation/business-messaging/whatsapp/get-started.md e https://developers.facebook.com/docs/whatsapp/cloud-api/get-started/ : não mostraram os limites do número de teste ao serem lidas.
- https://docs.360dialog.com/docs/get-started/sandbox.md : sandbox com 1 destino e 25 mensagens.
- https://www.twilio.com/docs/iam/test-credentials : credenciais de teste (15/09/2026).
- https://docs.uazapi.com/ : sem modo de teste.
- https://guides.rubyonrails.org/action_mailer_basics.html : interceptador que troca o destinatário no ambiente de teste.
- https://launchdarkly.com/docs/home/flags/individual-targeting : versão por pessoa.

Só vi no resultado da busca:
- Guia de início da API oficial da Meta: mensagens grátis com o número de teste, até 5 destinos.
- Curso do Voiceflow: ambientes lançados em abril de 2026.
- whapi.cloud e wati.io: número de teste da Meta grátis por 90 dias; destino cadastrado não sai da lista (blogs de terceiros, não confirmados).
- Botpress (Discord): versões guardadas a cada publicação (relato de usuário).
