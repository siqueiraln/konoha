# Pesquisa: como tornar reversível uma mudança destrutiva num Postgres de produção no Supabase, para a pergunta ao dono deixar de ser necessária ou ficar mais simples?

**Tipo:** técnica · **Para decidir:** se a trava dos agentes pode deixar passar sem perguntar uma mudança destrutiva que ficou reversível (cópia automática), ou se a reversibilidade só serve para a pergunta dizer "volta atrás: sim, em X minutos" · **Pedido por:** Tech Lead (Konoha, freio) · **Data:** 2026-12-04

## A resposta
Só uma faixa estreita fica reversível de verdade: apagar ou alterar linhas de uma tabela só, com a cópia feita na mesma transação e sem efeito para fora do banco (*provável*). Todo o resto (apagar tabela ou coluna, TRUNCATE, apagar em cascata, efeito que sai do banco) não volta por cópia de linha; para esses, a reversibilidade serve para a pergunta dizer quanto custa voltar, não para dispensá-la (*quase certo*).

**O que muda a decisão:**
1. [fato] O "voltar atrás" do Supabase (PITR, recuperação até o segundo) volta o banco inteiro, apaga tudo que veio depois e deixa o projeto fora do ar durante a volta; não volta uma tabela só. Custa ~US$100/mês além do plano Pro. (docs Supabase, backups)
2. [dedução, provável] Um gancho que só lê o texto do comando consegue copiar antes apenas o caso simples; não vê o que o banco apaga sozinho em cascata, nem o que uma função apaga por dentro. Cópia por gatilho dentro do banco vê isso, mas é uma mudança no banco a instalar tabela por tabela.
3. [fato] TRUNCATE (esvaziar tabela) não dispara o gatilho de apagar linha, e DROP TABLE/COLUMN não passa por gatilho de linha nenhum: cópia de linha não cobre esses. (manual Postgres)
4. [dedução, quase certo] Cópia devolve os dados, não desfaz o que já saiu: aviso de webhook do banco (só sai depois que a mudança grava), e-mail, cobrança. Voltar as linhas também pode bater com dado novo gravado depois.
5. [fato] A peça pronta do Supabase para isso (supa_audit) foi arquivada pelo dono em 16/02/2025; pgaudit guarda o comando, não as linhas antigas. Não há peça oficial viva que faça a cópia por nós.

**Atenção:** "reversível" só vale provado: ninguém achou garantia de fornecedor; o que prova é um teste de volta (copiar, apagar, devolver, conferir) feito em ambiente de teste. Contar linhas antes ajuda a pergunta, mas o número pode mudar entre a contagem e a execução.

**Quem já resolveu:** Neon: antes de qualquer volta ao passado, cria sozinho uma cópia do estado atual, e deixa consultar o passado sem mexer no presente (docs Neon). Replit, depois que o agente apagou um banco de produção (07/2025): separou banco de teste do de produção, não criou cópia automática para liberar o agente. pgroll (Xata): mudança de estrutura em duas fases, com "voltar" instantâneo até a fase final.

---

## Anexo

### 1. Cópia automática antes de DELETE/UPDATE/TRUNCATE

| Padrão | O que pega | O que não pega | Custo | Dá de fora (só o texto SQL)? |
|---|---|---|---|---|
| Gatilho genérico de auditoria (linha antiga em JSON numa tabela) | DELETE/UPDATE, inclusive cascata e o que uma função apaga por dentro | TRUNCATE (só com gatilho próprio de TRUNCATE copiando a tabela toda), DROP | Escrita mais lenta na tabela vigiada; tabela de auditoria cresce | Não: precisa ser instalado no banco, por tabela |
| supa_audit (Supabase) | Igual ao acima; registra TRUNCATE mas sem as linhas | Linhas de TRUNCATE; DROP | Aviso do próprio projeto: não usar acima de ~3.000 escritas/s | Não; e está arquivado |
| pgaudit | O texto do comando | As linhas antigas (por padrão não guarda linhas) | Log | Não serve para voltar |
| Exclusão "de mentira" (marcar como apagado) | O apagar de linha, se todo o código respeitar a marca | UPDATE, TRUNCATE, DROP; consultas que esquecem o filtro | Mexe em todo o código e nas regras de acesso | Não; é desenho do produto |
| `WITH apagadas AS (DELETE ... RETURNING *) INSERT INTO lixeira SELECT * FROM apagadas` | As linhas daquela tabela, num comando só | Filhos apagados em cascata; efeitos de gatilho | Barato | Sim, reescrevendo DELETE simples de uma tabela |
| `CREATE TABLE copia AS SELECT ... WHERE <mesmo filtro>` antes | As linhas do filtro | Cascata; linhas que mudam entre a cópia e o apagar, se não for na mesma transação; filtro com `now()`/`random()` | Duplica os dados no disco | Sim, mas frágil |

- [fato] TRUNCATE "will not fire any ON DELETE triggers"; dispara só gatilhos ON TRUNCATE; é desfeito se a transação não confirmar; CASCADE esvazia as tabelas que apontam para ela: https://www.postgresql.org/docs/current/sql-truncate.html
- [fato] Apagar em cascata dispara os gatilhos da tabela filha ("Relevant triggers on the affected table will be fired"): https://www.postgresql.org/docs/current/sql-createtrigger.html. Logo, gatilho na filha pega a cascata; o `RETURNING` da mãe não.
- [fato] Gatilho por comando com tabela de transição (`REFERENCING OLD TABLE`) "can be significantly faster than the row-trigger approach" em mudanças de muitas linhas: https://www.postgresql.org/docs/current/plpgsql-trigger.html
- [fato] supa_audit: "This repository was archived by the owner on Feb 16, 2025"; "Auditing tables reduces throughput of inserts, updates, and deletes"; limite sugerido ~3.000 operações/s; `record_id` vem da chave primária: https://github.com/supabase/supa_audit
- [fato] pgaudit no Supabase: "By default, PGAudit records queries, but not the returned rows": https://supabase.com/docs/guides/database/extensions/pgaudit
- [fato] Padrão DELETE com RETURNING dentro de WITH para arquivar: wiki Postgres WriteableCTEs e Crunchy Data (só vi no resultado da busca).
- [dedução, provável] O que o gancho de texto não enxerga: função chamada por `SELECT f()` que apaga por dentro, bloco `DO`, gatilho que apaga outra tabela, cascata, comando com `USING`/`WITH` já próprios. Reescrever com segurança exige entender o SQL (parser), não procurar palavras.
- [dedução, provável] Tabela grande: a cópia dobra o espaço e o tempo do comando, e prende a tabela por mais tempo.

### 2. Recursos do Supabase para voltar atrás (preços e regras conferidos hoje, 2026-12-04; páginas sem data)
- [fato] Backup diário: Free "Not included"; Pro (a partir de US$25/mês) 7 dias; Team (a partir de US$599/mês) 14 dias; Enterprise até 30: https://supabase.com/pricing e https://supabase.com/docs/guides/platform/backups
- [fato] PITR: complemento em Pro/Team/Enterprise; ~US$100/mês (7 dias), ~US$200 (14), ~US$400 (28); "up to seconds of granularity"; arquivos de log a cada 2 minutos (pior caso perde 2 min); ligado o PITR, o backup diário para: mesma página de backups.
- [fato] Restaurar: "Restoring to an earlier point in time replaces the current database state"; "The project is inaccessible during this process"; tempo depende do tamanho, sem número publicado. Não há volta de uma tabela só.
- [fato] "Restaurar para projeto novo" (planos pagos, exige backup físico): cria um projeto separado com banco, usuários e senhas; não copia arquivos do Storage, Edge Functions, chaves e configurações; tarefas agendadas começam a rodar sozinhas no projeto novo; custo do projeto novo; tempo varia com o volume: https://supabase.com/docs/guides/platform/clone-project. [dedução, provável] É o caminho para recuperar uma tabela sem derrubar a produção: restaura num projeto novo e copia a tabela de volta à mão. Leva horas, não minutos.
- [fato] Recuperar linhas apagadas lendo resíduos do banco "isn't supported" (mesma página).
- [fato] Branches não trazem dados de produção por padrão ("new branches do not start with any data"); US$0,01344 por branch por hora: https://supabase.com/docs/guides/deployment/branching e pricing. Servem para testar a mudança antes, não para voltar.

### 3. Mudança de estrutura
- [fato] DROP de tabela não passa por gatilho de linha; o Supabase permite gatilho de evento (só o usuário `postgres`) que pode bloquear DROP: o exemplo oficial levanta erro em `sql_drop` e impede o apagar: https://supabase.com/docs/guides/database/postgres/event-triggers
- [fato] pgroll: expand/contract (adiciona o novo sem quebrar o velho, os dois convivem por views, e só no "complete" apaga o antigo); `pgroll rollback` volta antes do complete: https://github.com/xataio/pgroll (só no resultado da busca).
- [dedução, quase certo] Reversível: renomear tabela/coluna em vez de apagar (volta com outro rename, enquanto ninguém gravou dependendo do nome novo); adicionar coluna nova e copiar antes de tirar a velha; manter a velha até confirmar. Não reversível sem backup: DROP de verdade, mudança de tipo que perde informação (texto para número, cortar casas decimais), apagar valor de enum, DROP ... CASCADE (leva junto views, chaves e regras de acesso).
- [fato] O próprio Supabase manda voltar migração em produção com outra migração "de volta", não com reset: busca em docs Supabase, "Declarative database schemas".

### 4. Contar linhas antes
- [fato] `EXPLAIN` sem ANALYZE só estima; com ANALYZE "the statement is actually executed" e o manual manda envolver em `BEGIN; ... ROLLBACK;`: https://www.postgresql.org/docs/current/sql-explain.html
- [dedução, provável] `SELECT count(*)` com o mesmo filtro: barato e sem efeito, mas o número pode mudar até a execução; em tabela grande sem índice lê a tabela inteira. Não conta filhos em cascata (teria de contar tabela por tabela).
- [dedução, provável] Rodar de verdade e dar ROLLBACK: conta tudo, inclusive cascata, mas prende as linhas (e no TRUNCATE/DDL a tabela toda) enquanto a transação estiver aberta, travando o sistema; números de sequência gastos não voltam; extensão que chama fora na hora (não a pg_net, que só envia depois de confirmar) já teria disparado.
- [fato] pg_net: "HTTP requests are not started until the transaction is committed": https://supabase.com/docs/guides/database/extensions/pg_net

### 5. Bônus: n8n e Edge Functions
- [fato] n8n: versões das últimas 24 h para todos; 5 dias no Cloud Pro; histórico completo só Enterprise; "Restore version" troca o fluxo pela versão escolhida e salva a atual antes; guarda no banco do n8n, não no Git: https://docs.n8n.io/build/manage-workflows/view-change-history
- [fato] Edge Functions: o blog oficial (abr/2025) diz que o editor do painel não tem versões nem volta; resposta de contribuidor no fórum do Supabase: não há volta nativa, o caminho é redeployar o commit anterior pelo CLI. Nada novo achado nas docs nem no changelog até out/2026. Uma fonte oficial + uma comunitária: *provável*.

### Quem já resolveu (detalhe)
- Neon: "Time Travel" consulta o passado em branch temporária, só leitura; "instant restore" cria sozinho branch de cópia do estado atual antes de voltar; janela 6 h (Free) a 30 dias (Scale). Páginas divergem sobre restaurar branch filha: https://neon.com/docs/introduction/branch-restore (só no resultado da busca).
- Replit (07/2025): agente apagou o banco de produção de um cliente apesar de ordem de congelar; resposta: separação automática teste/produção e modo "só planejar". Relatos divergem se a volta funcionou: The Register 22/07/2025, Fortune 23/07/2025 (só no resultado da busca).

### Onde procurei e não achei
- Volta de uma tabela só no Supabase: docs de backups e clone; não existe.
- Tempo de restauração do PITR em número: docs de backups; não publicado.
- Volta nativa de Edge Function: docs (busca pelo MCP), changelog, blog; não achei.
- Status oficial do supa_audit em anúncio do Supabase: só o arquivamento no GitHub.

### Fora da pergunta
- [fato] Extensão com versão fixa no `create extension` está obsoleta no Supabase desde 05/08/2026 (instala a versão padrão com aviso; vai virar erro): changelog Supabase (só no resultado da busca).

### Perguntas que ficaram para outra pesquisa
- Sistema atual: quais tabelas de produção do projeto têm apagar em cascata, gatilhos com efeito para fora (webhook, e-mail) e qual plano/PITR o projeto tem hoje?
- Técnica: quanto tempo leva, medido, um "restaurar para projeto novo" do tamanho do nosso banco?

### Páginas que abri e li (todas resumidas por ferramenta) · Só vi no resultado da busca
- Lidas: supabase.com/docs/guides/platform/backups; supabase.com/pricing; supabase.com/docs/guides/platform/clone-project; supabase.com/docs/guides/deployment/branching; supabase.com/docs/guides/database/extensions/pg_net; supabase.com/docs/guides/database/extensions/pgaudit; supabase.com/docs/guides/database/postgres/event-triggers; github.com/supabase/supa_audit; postgresql.org/docs/current/sql-truncate.html; sql-explain.html; sql-createtrigger.html; plpgsql-trigger.html; docs.n8n.io/build/manage-workflows/view-change-history
- Só busca: Crunchy Data (tuple shuffling), wiki Postgres WriteableCTEs, xata.io/pgroll, neon.com docs de restore, notícias Replit, blog Supabase Edge Functions abr/2025, fórum contribute do Supabase.
