# Pesquisas da Konoha: onde procurar antes de propor

Antes de propor um jeito de fazer, leia o que já temos (`protocolos/comunicacao.md`, seção 3). Aqui ficam só as pesquisas de método, que valem para qualquer projeto e não citam cliente. Pesquisa de um projeto fica no projeto, em `docs/pesquisas/` (ou na pasta `docs` do `.claude/konoha.local.json`).

Pesquisa nova de método entra nesta pasta com uma linha aqui: o assunto e quando ler.

| Arquivo | Assunto | Leia quando |
|---|---|---|
| `benchmarking.md` | Robert Camp: achar quem já resolveu, inclusive em outra área | for procurar como outros resolveram algo |
| `heuer.md` | análise de inteligência: filtrar informação para quem decide | for resumir muita informação para o dono |
| `minto.md` | Princípio da Pirâmide: a resposta primeiro | for escrever relatório ou recomendação |
| `moesta-consulta.md` | Bob Moesta: o problema real por trás do pedido | o pedido for vago ou de coisa nova grande |
| `hickey.md` | Rich Hickey: simples x fácil | for escolher entre soluções |
| `ousterhout.md` | John Ousterhout: complexidade e onde a mudança mexe | for desenhar uma mudança |
| `fowler.md` | Martin Fowler: trocar um sistema antigo aos poucos | for sair de uma ferramenta (n8n, por exemplo) |
| `krug.md` | Steve Krug: tela que se explica e teste com gente | for pensar ou testar uma tela |
| `tufte.md` | Edward Tufte: números e dados na tela | a tela mostrar números |
| `refactoring-ui.md` | Refactoring UI: tela crua que vira boa | for melhorar a aparência de uma tela |
| `referencias-de-telas.md` | Mobbin e alternativas para ver telas reais | o designer precisar de referência visual |
| `aprovacao-que-se-julga.md` | aprovação humana que a pessoa consegue julgar: efeito calculado, "não sei" com nome, cansaço de aprovar | for mexer na trava ou em qualquer pergunta de "pode?" ao dono |
| `mudanca-que-volta-atras.md` | tornar reversível mudança destrutiva no banco (cópia antes, PITR do Supabase, n8n e funções) | for decidir se algo grave pode passar por ser reversível |
| `testar-agente-de-cliente.md` | provar mudança no agente de IA de um cliente sem chegar a gente real nem gastar o crédito dele (trocar só o canal; cópia só nascida do real) | for provar ou montar prova de agente de IA de cliente |
