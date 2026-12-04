"""Testes da trava. Rode depois de qualquer mudança em proteger-banco.py:

    python testar-trava.py

Sai com código 1 se algum caso falhar. Caso novo que escapou da trava vira linha aqui.
"""

import importlib.util
import pathlib
import sys

caminho = pathlib.Path(__file__).with_name("proteger-banco.py")
especificacao = importlib.util.spec_from_file_location("trava", caminho)
trava = importlib.util.module_from_spec(especificacao)
especificacao.loader.exec_module(trava)

LIVRE, PERGUNTA, NEGA = None, "ask", "deny"
# Segura: não passa sozinho. Vai ao dono com as quatro respostas (ask) ou volta ao agente
# pedindo o que falta para o dono julgar (deny). Desde 04/12/2026 o grave sem ficha volta
# ao agente; os casos de CASOS_FICHA conferem quando vai ao dono e o que a caixa diz.
SEGURA = "segura"

CASOS = [
    # Supabase: leitura
    ("mcp__supabase__execute_sql", {"query": "select id, updated_at from contatos where nome = 'drop table x' limit 5"}, LIVRE),
    ("mcp__supabase__execute_sql", {"query": "select * from pg_policies -- update aqui é comentário"}, LIVRE),
    ("mcp__supabase__execute_sql", {"query": "with x as (select 1) select * from x"}, LIVRE),
    ("mcp__supabase__list_tables", {}, LIVRE),
    # Supabase: gravação
    # Produção (14/10): o que só acrescenta ou ajusta passa; o que apaga, muda tudo ou abre acesso pergunta
    ("mcp__supabase__execute_sql", {"query": "UPDATE contatos SET nome = 1"}, SEGURA),
    ("mcp__supabase__execute_sql", {"query": "with d as (delete from x returning *) select * from d"}, SEGURA),
    ("mcp__supabase__execute_sql", {"query": "select cron.schedule('a','* * * * *','select 1')"}, SEGURA),
    ("mcp__supabase__execute_sql", {"query": "DO $$ BEGIN PERFORM 1; END $$"}, SEGURA),
    ("mcp__supabase__execute_sql", {"query": "select 1; drop table contatos"}, SEGURA),
    ("mcp__claude_ai_Supabase__execute_sql", {"query": "insert into x values (1)"}, LIVRE),
    ("mcp__claude_ai_Supabase__apply_migration", {"name": "x", "query": "create table t()"}, LIVRE),
    ("mcp__supabase__deploy_edge_function", {}, LIVRE),
    ("mcp__supabase__deploy_edge_function", {"name": "aberta", "verify_jwt": False}, SEGURA),
    ("mcp__supabase__execute_sql", {"query": "update contatos set nome = 'x' where id = 5"}, LIVRE),
    ("mcp__supabase__execute_sql", {"query": "insert into x select * from y where a = 1"}, LIVRE),
    ("mcp__supabase__apply_migration", {"name": "x", "query": "alter table x add column y text; create index on x (y);"}, LIVRE),
    ("mcp__supabase__apply_migration", {"name": "x", "query": "create policy p on x for select to authenticated using (company_id = minha_empresa())"}, LIVRE),
    ("mcp__supabase__apply_migration", {"name": "x", "query": "alter table x drop column y"}, SEGURA),
    ("mcp__supabase__apply_migration", {"name": "x", "query": "grant select on public.x to anon"}, SEGURA),
    ("mcp__supabase__apply_migration", {"name": "x", "query": "create table t(); DO $$ BEGIN EXECUTE 'drop table y'; END $$"}, SEGURA),
    ("mcp__supabase__execute_sql", {"query": "truncate x"}, SEGURA),
    ("mcp__supabase__execute_sql", {"query": "delete from customers where id = 1"}, SEGURA),
    # Empresa de teste: apagar só nela passa
    ("mcp__supabase__execute_sql", {"query": "delete from customers where company_id = '11111111-1111-1111-1111-111111111111'"}, LIVRE),
    ("mcp__supabase__execute_sql", {"query": "DELETE FROM customers WHERE company_id='11111111-1111-1111-1111-111111111111' AND created_at > now() - interval '1 day'"}, LIVRE),
    ("mcp__supabase__execute_sql", {"query": "delete from customers where company_id = '11111111-1111-1111-1111-111111111111' or true"}, SEGURA),
    ("mcp__supabase__execute_sql", {"query": "delete from customers where company_id = '22222222-2222-2222-2222-222222222222'"}, SEGURA),
    ("mcp__supabase__execute_sql", {"query": "delete from customers where company_id = '11111111-1111-1111-1111-111111111111'; delete from customers where id = 9"}, SEGURA),
    # EXPLAIN sem ANALYZE só descreve o plano (15/10): passa; com ANALYZE executa: pergunta
    ("mcp__supabase__execute_sql", {"query": "explain update public.customer_stage_history set from_stage_id = null where from_stage_id = '00000000-0000-0000-0000-000000000000'"}, LIVRE),
    ("mcp__supabase__execute_sql", {"query": "EXPLAIN (COSTS OFF) DELETE FROM x WHERE id = 1"}, LIVRE),
    ("mcp__supabase__execute_sql", {"query": "explain select public.funcao_teste_que_grava(1)"}, LIVRE),
    ("mcp__supabase__execute_sql", {"query": "explain analyze delete from x"}, SEGURA),
    ("mcp__supabase__execute_sql", {"query": "EXPLAIN (ANALYZE, BUFFERS) update x set a = 1"}, SEGURA),
    ("mcp__supabase__execute_sql", {"query": "explain analyse delete from x"}, SEGURA),
    ("mcp__supabase__execute_sql", {"query": "explain select 1; delete from x"}, SEGURA),
    # Texto e comentário não escondem comando
    ("mcp__supabase__execute_sql", {"query": "insert into x values ('a--b'); drop table y"}, SEGURA),
    ("mcp__supabase__execute_sql", {"query": "insert into x values ('a'';drop table y')"}, LIVRE),
    ("mcp__supabase__execute_sql", {"query": "insert into x values (1) /* ; */ ; drop table y"}, SEGURA),
    # Supabase: terminal
    ("Bash", {"command": "npx supabase db push"}, SEGURA),
    ("Bash", {"command": "supabase db reset"}, LIVRE),
    ("Bash", {"command": "supabase db reset --linked"}, SEGURA),
    ("Bash", {"command": "psql $DATABASE_URL -c 'select 1'"}, LIVRE),  # psql que só lê: a trava vê o SQL (04/12)
    ("Bash", {"command": "npm run test"}, LIVRE),
    # Conector da conta com código no lugar do nome (aponta para a produção)
    ("mcp__1abde08f-964c-4aaf-8c6b-e0270e889ade__apply_migration", {"name": "x", "query": "drop function if exists agent_stage_counts(uuid)"}, SEGURA),
    ("mcp__1abde08f-964c-4aaf-8c6b-e0270e889ade__apply_migration", {"name": "x", "query": "alter table x add column y text"}, LIVRE),
    ("mcp__1abde08f-964c-4aaf-8c6b-e0270e889ade__execute_sql", {"query": "delete from contatos"}, SEGURA),
    ("mcp__1abde08f-964c-4aaf-8c6b-e0270e889ade__execute_sql", {"query": "select 1"}, LIVRE),
    ("mcp__1abde08f-964c-4aaf-8c6b-e0270e889ade__pause_project", {"project_id": "abc"}, SEGURA),
    ("mcp__1abde08f-964c-4aaf-8c6b-e0270e889ade__list_tables", {}, LIVRE),
    ("mcp__a7e36a6c-afd8-4b55-ab79-69e6574304eb__save_issue", {"title": "x"}, LIVRE),
    # n8n: MCP
    ("mcp__n8n__search_workflows", {}, LIVRE),
    ("mcp__claude_ai_n8n__get_workflow_details", {}, LIVRE),
    ("mcp__n8n__get_workflow_versions_diff", {}, LIVRE),
    ("mcp__n8n__validate_workflow", {}, LIVRE),
    ("mcp__n8n-docs__searchDocumentation", {"query": "error trigger"}, LIVRE),
    ("mcp__n8n-docs__getPage", {"url": "https://docs.n8n.io/"}, LIVRE),
    ("mcp__n8n__execute_workflow", {}, SEGURA),
    ("mcp__n8n__publish_workflow", {}, SEGURA),
    ("mcp__n8n__test_workflow", {}, SEGURA),
    ("mcp__n8n__delete_data_table_rows", {}, SEGURA),
    # n8n: terminal
    ("Bash", {"command": 'curl -s -H "X-N8N-API-KEY: $N8N_API_KEY" https://app.automacao.exemplo.com.br/api/v1/workflows/abc'}, LIVRE),
    ("Bash", {"command": 'curl -X PUT -H "X-N8N-API-KEY: $N8N_API_KEY" https://app.automacao.exemplo.com.br/api/v1/workflows/abc -d @w.json'}, SEGURA),
    ("Bash", {"command": 'curl -s -X POST https://app.automacao.exemplo.com.br/api/v1/workflows/abc/activate -H "X-N8N-API-KEY: k"'}, SEGURA),
    ("Bash", {"command": "curl https://app.automacao.exemplo.com.br/webhook/enviozap"}, SEGURA),
    ("PowerShell", {"command": "Invoke-RestMethod -Uri https://n8n.cliente.com/api/v1/executions/5/retry -Method Post"}, SEGURA),
    ("Bash", {"command": "n8n-cli workflow list"}, LIVRE),
    ("Bash", {"command": "n8n-cli workflow update abc --file w.json"}, SEGURA),
    ("Bash", {"command": "npm run dev -- --data x"}, LIVRE),
    # Alarmes falsos reais (28/09): não podem pedir confirmação
    ("Bash", {"command": "docker exec supabase_db_lembretes-local psql -U postgres -At -c \"select count(*) from public.whatsapp_instances\""}, LIVRE),
    ("Bash", {"command": "psql postgresql://postgres:postgres@127.0.0.1:54322/postgres -c 'delete from x'"}, LIVRE),
    ("Bash", {"command": 'S="C:/Users/x/Temp/claude/C--Users-dono-Projetos-meu-projeto/4cacbeb6"; grep -rn "N8N" "$S" | head -d 5'}, LIVRE),
    ("Bash", {"command": 'cd wt-lembretes; F=supabase/tests/x.sql; grep -F "n8n" "$F"'}, LIVRE),
    ("Bash", {"command": 'K="sb_publishable_chave_de_exemplo"; curl -s -X POST "https://abcdefghijklmnopqrst.supabase.co/graphql/v1" -H "apikey: $K" -d "{}"'}, LIVRE),
    ("Bash", {"command": 'cd "$(mktemp -d)"; curl -s -H "X-N8N-API-KEY: $N8N_API_KEY" "https://app.automacao.exemplo.com.br/api/v1/executions/1?includeData=true" -o e.json; python -c "import json; print(1)" -d'}, LIVRE),
    ("Bash", {"command": 'M="$LOCALAPPDATA/meu-projeto/n8n-mirror"; grep -l "abc" "$M"/*.json | while read f; do python -c "import json"; done'}, LIVRE),
    ("Bash", {"command": 'cat >> docs/plano.md <<EOF\nO workflow do n8n vai executar o update e delete da fila.\nEOF'}, LIVRE),
    ("mcp__supabase__execute_sql", {"query": "set statement_timeout='110s'; with v as (select company_id, count(*) n from chat_conversa group by 1) select * from v"}, LIVRE),
    ("mcp__supabase__execute_sql", {"query": "begin; set local role anon; select count(*) from follow_ups; rollback;"}, LIVRE),
    ("mcp__supabase__execute_sql", {"query": "select set_config('request.jwt.claims', '{\"sub\":\"abc\"}', true); select count(*) from follow_ups"}, LIVRE),
    # bloco DO que só confere e cancela passa; o que grava, pergunta
    ("mcp__supabase__apply_migration", {"name": "x", "query": "begin; do $guarda$ begin if md5(pg_get_functiondef('public.f()'::regprocedure)) <> 'abc' then raise exception 'mudou'; end if; end $guarda$; alter table contatos add column apelido text; commit;"}, LIVRE),
    ("mcp__supabase__apply_migration", {"name": "x", "query": "do $$ begin if exists (select 1 from contatos) then delete from contatos; end if; end $$;"}, SEGURA),
    ("mcp__supabase__apply_migration", {"name": "x", "query": "do $$ begin execute 'drop table contatos'; end $$;"}, SEGURA),
    # teste como usuário que grava: no projeto com espelho, vai para o espelho
    ("mcp__supabase__execute_sql", {"query": "begin; set local role authenticated; delete from follow_ups where id = 1; rollback;"}, NEGA),
    ("mcp__supabase-espelho__execute_sql", {"query": "begin; set local role authenticated; delete from follow_ups where id = 1; rollback;"}, LIVRE),
    ("mcp__supabase__execute_sql", {"query": "create or replace function pg_temp.j(t text) returns jsonb language sql as $$ select t::jsonb $$; select pg_temp.j('{}')"}, LIVRE),
    ("Bash", {"command": "which python psql docker 2>&1"}, LIVRE),
    ("Bash", {"command": 'echo "psql=${PIPESTATUS[1]}"'}, LIVRE),
    # ...e os perigosos parecidos continuam presos
    ("Bash", {"command": "psql \\\n  -h db.abcdefghijklmnopqrst.supabase.co -U postgres -c 'select 1'"}, LIVRE),  # psql que só lê: a trava vê o SQL (04/12)
    ("Bash", {"command": "PGPASSWORD=x psql -h db.abc.supabase.co -c 'drop table x'"}, SEGURA),
    ("Bash", {"command": "psql \"$DATABASE_URL\" -c 'select 1'"}, LIVRE),  # psql que só lê: a trava vê o SQL (04/12)
    ("Bash", {"command": "cd x && psql -h db.abcdefghijklmnopqrst.supabase.co -U postgres -c 'delete from x'"}, SEGURA),
    ("Bash", {"command": "npx supabase functions deploy followup-motor"}, SEGURA),
    ("Bash", {"command": "cd wt && npx supabase migration up --linked"}, SEGURA),
    ("Bash", {"command": 'curl -s "https://app.automacao.exemplo.com.br/webhook/enviozap?to=5582"'}, SEGURA),
    ("Bash", {"command": 'curl -s -X POST -H "X-N8N-API-KEY: $K" "$N8N_URL/api/v1/workflows/abc/activate"'}, SEGURA),
    ("Bash", {"command": "npx n8n-cli workflow activate abc"}, SEGURA),
    ("mcp__supabase__execute_sql", {"query": "set statement_timeout='60s'; delete from follow_ups where id = 1"}, SEGURA),
    ("mcp__supabase__execute_sql", {"query": "set local role service_role; select 1"}, SEGURA),
    ("mcp__supabase__execute_sql", {"query": "select set_config('role', 'service_role', true)"}, SEGURA),
    ("mcp__supabase__execute_sql", {"query": "begin; insert into x values (1); commit;"}, LIVRE),
    ("mcp__supabase__execute_sql", {"query": "create or replace function public.x() returns int language sql as $$ select 1 $$"}, LIVRE),    # Furos fechados em 29/09 (função que grava, API do Supabase, scripts)
    ("mcp__supabase__execute_sql", {"query": "select public.funcao_teste_que_grava(1)"}, SEGURA),
    ("mcp__supabase__execute_sql", {"query": "select public.funcao_teste_que_le(1)"}, LIVRE),
    ("mcp__supabase__execute_sql", {"query": "select count(*), now() from contatos"}, LIVRE),
    ("Bash", {"command": "curl -X POST https://abc.supabase.co/rest/v1/contatos -H 'apikey: x' -d '{}'"}, SEGURA),
    ("Bash", {"command": "curl -X DELETE 'https://abc.supabase.co/rest/v1/contatos?id=eq.1'"}, SEGURA),
    ("Bash", {"command": "curl -s 'https://abc.supabase.co/rest/v1/contatos?select=id' -H 'apikey: x'"}, LIVRE),
    ("Bash", {"command": "curl -X POST http://127.0.0.1:54321/rest/v1/contatos -d '{}'"}, LIVRE),
    ("Bash", {"command": "curl -X POST \"$SUPABASE_URL/functions/v1/followup-motor\" -d '{}'"}, SEGURA),
    ("Bash", {"command": "python -c \"import requests; requests.delete('https://abc.supabase.co/rest/v1/x')\""}, SEGURA),
    ("Bash", {"command": "node _script_teste_grava.js"}, SEGURA),
    ("Bash", {"command": "node _script_teste_le.js"}, LIVRE),
    ("Bash", {"command": "node scripts/nao-existe.js"}, LIVRE),
    # Espelho (13/10): no projeto espelho o agente muda o banco sem perguntar; produção continua igual
    ("mcp__supabase-espelho__execute_sql", {"query": "delete from contatos"}, LIVRE),
    ("mcp__supabase-espelho__execute_sql", {"query": "select public.funcao_teste_que_grava(1)"}, LIVRE),
    ("mcp__supabase-espelho__apply_migration", {"name": "x", "query": "drop table t"}, LIVRE),
    ("mcp__supabase-espelho__deploy_edge_function", {"name": "aberta"}, LIVRE),
    ("mcp__supabase-espelho__list_tables", {}, LIVRE),
    ("mcp__supabase-espelho__create_branch", {}, SEGURA),
    ("mcp__supabase-espelho__reset_branch", {}, SEGURA),
    ("mcp__claude_ai_Supabase__apply_migration", {"project_id": "espelhoespelhoespelho", "name": "x", "query": "create table t()"}, LIVRE),
    ("mcp__claude_ai_Supabase__execute_sql", {"project_id": "espelhoespelhoespelho", "query": "insert into x values (1)"}, LIVRE),
    ("mcp__claude_ai_Supabase__apply_migration", {"project_id": "producaoproducaoprod", "name": "x", "query": "drop table t"}, SEGURA),
    ("mcp__claude_ai_Supabase__execute_sql", {"project_id": "producaoproducaoprod", "query": "delete from x where a = 1"}, SEGURA),
    ("mcp__supabase__execute_sql", {"query": "update contatos set nome = 'espelhoespelhoespelho'"}, SEGURA),
    ("mcp__supabase-espelho2__apply_migration", {"name": "x", "query": "drop table t"}, SEGURA),
    ("Bash", {"command": "npx supabase db push --db-url postgresql://postgres.espelhoespelhoespelho:x@aws-0.pooler.supabase.com:5432/postgres"}, SEGURA),
    # Conector da conta que aparece com um código no lugar do nome: é banco do mesmo jeito
    ("mcp__1abde08f-964c-4aaf-8c6b-e0270e889ade__execute_sql", {"project_id": "producaoproducaoprod", "query": "update x set a = 1"}, SEGURA),
    ("mcp__1abde08f-964c-4aaf-8c6b-e0270e889ade__execute_sql", {"project_id": "producaoproducaoprod", "query": "select 1"}, LIVRE),
    ("mcp__1abde08f-964c-4aaf-8c6b-e0270e889ade__apply_migration", {"project_id": "producaoproducaoprod", "name": "x", "query": "drop table t"}, SEGURA),
    ("mcp__1abde08f-964c-4aaf-8c6b-e0270e889ade__deploy_edge_function", {"project_id": "producaoproducaoprod", "name": "aberta", "verify_jwt": False}, SEGURA),
    ("mcp__1abde08f-964c-4aaf-8c6b-e0270e889ade__apply_migration", {"project_id": "espelhoespelhoespelho", "name": "x", "query": "drop table t"}, LIVRE),
    ("mcp__3e4cee0e-6ef0-45e7-8596-851789b32e6e__create_project", {"name": "site"}, LIVRE),
    ("mcp__3e4cee0e-6ef0-45e7-8596-851789b32e6e__pause_project", {}, LIVRE),
]

# Os mesmos pedidos num projeto SEM espelho registrado: tudo como produção.
CASOS_SEM_ESPELHO = [
    ("mcp__supabase-espelho__execute_sql", {"query": "delete from contatos"}, SEGURA),
    ("mcp__supabase-espelho__apply_migration", {"name": "x", "query": "drop table t"}, SEGURA),
    ("mcp__claude_ai_Supabase__apply_migration", {"project_id": "espelhoespelhoespelho", "name": "x", "query": "drop table t"}, SEGURA),
    ("mcp__supabase__execute_sql", {"query": "delete from customers where company_id = '11111111-1111-1111-1111-111111111111'"}, SEGURA),
]


FICHA = (
    "-- DONO muda: apaga as 2 conversas de teste que ficaram presas\n"
    "-- DONO dados: conversas da empresa de teste; nenhum cliente\n"
    "-- DONO registros: 2 conversas\n"
    "-- DONO volta: não; são só dados de teste\n"
)

# O dono aprova consequência, nunca comando (04/12/2026): a caixa só abre com o que muda, de quem,
# quantos e se volta atrás; o que falta volta ao agente. (ferramenta, entrada, decisão, trechos que
# o texto tem de ter)
CASOS_FICHA = [
    ("mcp__supabase__execute_sql", {"query": "delete from conversas where id in (1, 2)"}, NEGA,
     ["Falta: o que muda, em quais dados, de quem, quantos registros", "-- DONO registros"]),
    ("mcp__supabase__execute_sql", {"query": FICHA + "delete from conversas where id in (1, 2)"}, PERGUNTA,
     ["apaga as 2 conversas de teste", "⚠️ apaga linhas da tabela conversas", "Quantos registros: 2 conversas",
      "Volta atrás: não: só restaurando um backup", "O agente diz: não; são só dados de teste", "✍️"]),
    ("mcp__supabase__execute_sql", {"query": FICHA.replace("2 conversas", "algumas") + "delete from conversas where id = 1"}, NEGA,
     ["Falta: quantos registros"]),
    ("mcp__supabase__execute_sql", {"query": FICHA + "create table _copia_conversas as select * from conversas where id in (1, 2); "
                                             "delete from conversas where id in (1, 2)"}, PERGUNTA,
     ["Volta atrás: sim: as linhas ficam copiadas antes em _copia_conversas"]),
    ("mcp__supabase__execute_sql", {"query": "DO $$ BEGIN PERFORM 1; END $$"}, NEGA, ["a trava não traduz"]),
    ("mcp__supabase__pause_project", {"project_id": "x"}, PERGUNTA,
     ["DESLIGA o projeto", "Em quais dados, de quem: todas as empresas", "Volta atrás: sim"]),
    ("mcp__supabase__deploy_edge_function", {"name": "aberta", "verify_jwt": False}, NEGA, ["Falta: o que muda", "fica ABERTA"]),
    ("Bash", {"command": "curl -s -X POST https://api.supabase.com/v1/projects/abc/database/query -d '{\"query\":\"select count(*) from x\"}'"},
     LIVRE, []),
    ("Bash", {"command": "curl -s -X POST https://api.supabase.com/v1/projects/abc/database/query -d '{\"query\":\"delete from x where id = 1\"}'"},
     NEGA, ["apaga linhas da tabela x"]),
    ("Bash", {"command": "node -e \"fetch('https://api.supabase.com/v1/projects/abc/database/query',{method:'POST',body:JSON.stringify({query:q})})\""},
     NEGA, ["não vê inteiro"]),
    ("Bash", {"command": "# DONO muda: aplica as 2 mudanças novas do relatório\n# DONO dados: a estrutura, igual para todas as empresas\n"
                         "# DONO registros: nenhuma linha muda\n# DONO volta: sim, pelo roteiro de volta\nnpx supabase db push"}, PERGUNTA,
     ["aplica as 2 mudanças novas do relatório ✍️"]),
    # texto que cita comando não é comando (furos de alarme falso de 04/12)
    ("Bash", {"command": "gh pr create --body-file - <<'EOF'\nDepois rode npx supabase functions deploy x e npx supabase db push.\nEOF"}, LIVRE, []),
    ("Bash", {"command": "grep -iE \"supabase-conta|psql|db url\" memory/supabase.md"}, LIVRE, []),
    ("Bash", {"command": "curl -s -G https://api.supabase.com/v1/projects/abc/analytics/endpoints/logs --data-urlencode \"sql=select 1\""}, LIVRE, []),
    # gravação pela API que passava sem trava (04/12): reiniciar o banco por script
    ("Bash", {"command": "python -c \"import urllib.request; urllib.request.urlopen(urllib.request.Request("
                         "'https://api.supabase.com/v1/projects/abc/restart', data=b'', method='POST'))\""}, NEGA, []),
]


def casos_de_ficha() -> int:
    falhas = 0
    for ferramenta, entrada, esperado, trechos in CASOS_FICHA:
        r = trava.decidir({"tool_name": ferramenta, "tool_input": entrada, "cwd": ""})
        obtido, texto = (r[0], r[1]) if r else (None, "")
        faltando = [t for t in trechos if t not in texto]
        if obtido != esperado or faltando:
            falhas += 1
            print(f"FALHOU ficha: {ferramenta} {str(entrada)[:80]} -> {obtido}, faltou {faltando}\n{texto}")
    print(f"{len(CASOS_FICHA) - falhas}/{len(CASOS_FICHA)} caixas e devoluções certas")
    return falhas


PASTA_TESTE = pathlib.Path(__file__).with_name("_pasta_teste")


def montar_pasta_teste():
    """Projeto falso: uma função que grava, uma que lê e dois scripts."""
    (PASTA_TESTE / "supabase" / "migrations").mkdir(parents=True, exist_ok=True)
    (PASTA_TESTE / ".claude").mkdir(exist_ok=True)
    (PASTA_TESTE / ".claude" / "konoha.json").write_text(
        '{"n8n_hosts": ["automacao.exemplo.com.br"], "publicar_funcao": "npm run publicar:funcao -- {nome}", '
        '"banco_espelho": {"ref": "espelhoespelhoespelho", "mcp": "supabase-espelho"}, '
        '"empresa_teste": {"nome": "Empresa de teste", "id": "11111111-1111-1111-1111-111111111111"}}',
        encoding="utf-8",
    )
    (PASTA_TESTE / "supabase" / "config.toml").write_text(
        'project_id = "abcdefghijklmnopqrst"\n\n[functions.aberta]\nverify_jwt = false\n\n[functions.fechada]\nverify_jwt = true\n',
        encoding="utf-8",
    )
    (PASTA_TESTE / "supabase" / "migrations" / "0001_teste.sql").write_text(
        "create or replace function public.funcao_teste_que_grava(x int) returns void language plpgsql as $$\n"
        "begin delete from contatos where id = x; end $$;\n"
        "create function public.funcao_teste_que_le(x int) returns int language sql stable as $f$ select 1 $f$;\n",
        encoding="utf-8",
    )
    (PASTA_TESTE / "_script_teste_grava.js").write_text(
        "const s = createClient(process.env.SUPABASE_URL, process.env.SUPABASE_SERVICE_ROLE_KEY);\n"
        "await s.from('contatos').delete().eq('id', 1);\n", encoding="utf-8")
    (PASTA_TESTE / "_script_teste_le.js").write_text(
        "const s = createClient(process.env.SUPABASE_URL, k);\n"
        "await s.from('contatos').select('*');\n", encoding="utf-8")


def casos_de_traducao() -> int:
    """O que o dono lê na pergunta: o grave aparece e vem marcado."""
    falhas = 0
    exemplos = [
        ("drop table public.contatos", True, "APAGA a tabela contatos inteira"),
        ("alter table contatos drop column telefone", True, "APAGA a coluna telefone da tabela contatos"),
        ("alter table contatos add column apelido text", False, "acrescenta a coluna apelido na tabela contatos"),
        ("delete from follow_ups", True, "APAGA TODAS as linhas da tabela follow_ups"),
        ("delete from follow_ups where id = 1", True, "apaga linhas da tabela follow_ups (com filtro)"),
        ("alter table x disable row level security", True, "DESLIGA a proteção por empresa"),
        ("create policy p on x for select to anon using (true)", True, "vale para qualquer um"),
        ("create table public.novas (id uuid primary key); create index on novas (id);", False, "cria a tabela novas"),
        ("create or replace function public.f() returns int language sql as $$ delete from x $$", False, "cria ou troca a função f"),
        ("grant select on public.x to anon", True, "deixa quem não está logado usar a tabela x"),
        ("select public.mensageria_virar('36b0cad8-bac9-4ed8-b5ae-07174b29f97e'::uuid, false);", False, "roda a função mensageria_virar do banco, que pode gravar dados"),
        ("revoke execute on function public.f(uuid, text) from public, anon, authenticated", False, "tira de todo mundo, quem não está logado, usuários logados o acesso à função f"),
    ]
    for sql, grave_esperado, trecho in exemplos:
        texto, grave = trava.traduzir.resumo_migration(sql, "teste")
        if grave != grave_esperado or trecho not in texto:
            falhas += 1
            print(f"FALHOU tradução: {sql!r} -> grave={grave}\n{texto}")
    texto, grave = trava.traduzir.resumo_funcao({"name": "webhook-x", "verify_jwt": False})
    if not grave or "ABERTA" not in texto:
        falhas += 1
        print("FALHOU tradução: função aberta sem login")
    print(f"{len(exemplos) + 1 - falhas}/{len(exemplos) + 1} traduções certas")
    return falhas


def casos_de_publicacao() -> int:
    """Publicar função: passa quando bate com o declarado; pergunta, em português, quando não bate."""
    falhas = 0
    exemplos = [
        ("npm run publicar:funcao -- aberta", "exige login: não", False),
        ("npm run publicar:funcao -- fechada", "exige login: sim", False),
        ("npm run publicar:funcao -- nova", "NÃO declara se esta função exige login", True),
        ("npx supabase functions deploy aberta --project-ref x", "não é o comando oficial", True),
        ("npx supabase functions deploy aberta --project-ref x", "COM exigir login", True),
        ("npx supabase functions deploy fechada --no-verify-jwt", "SEM exigir login", True),
    ]
    for comando, trecho, grave in exemplos:
        r = trava.decidir({"tool_name": "PowerShell", "tool_input": {"command": comando}, "cwd": str(PASTA_TESTE)})
        texto = trava.traduzir.publicacao_funcao(comando, str(PASTA_TESTE), "npm run publicar:funcao -- {nome}") or ""
        if (r is not None) != grave or (r and r[0] != "deny") or trecho not in texto or (("GRAVE" in texto) != grave):
            falhas += 1
            print(f"FALHOU publicação: {comando!r} -> {r}")
    print(f"{len(exemplos) - falhas}/{len(exemplos)} publicações certas")
    return falhas


# Nomes reais que a trava precisa ver (o gancho só roda se o matcher pegar o nome).
NOMES_REAIS = [
    "mcp__1abde08f-964c-4aaf-8c6b-e0270e889ade__execute_sql",
    "mcp__1abde08f-964c-4aaf-8c6b-e0270e889ade__apply_migration",
    "mcp__1abde08f-964c-4aaf-8c6b-e0270e889ade__deploy_edge_function",
    "mcp__1abde08f-964c-4aaf-8c6b-e0270e889ade__delete_branch",
    "mcp__supabase-espelho__execute_sql",
    "mcp__claude_ai_Supabase__apply_migration",
    "mcp__n8n__execute_workflow",
    "mcp__claude_ai_n8n__publish_workflow",
    "Bash",
    "PowerShell",
]


def casos_do_matcher() -> int:
    """O gancho instalado no ~/.claude/settings.json pega todo nome que a trava trata?"""
    import json
    import re

    config = pathlib.Path.home() / ".claude" / "settings.json"
    try:
        entradas = json.loads(config.read_text(encoding="utf-8")).get("hooks", {}).get("PreToolUse", [])
    except (OSError, ValueError) as erro:
        print(f"FALHOU matcher: não li {config} ({erro})")
        return 1
    instalados = [
        e.get("matcher", "") for e in entradas
        if any("proteger-banco.py" in (h.get("command") or "") for h in e.get("hooks", []))
    ]
    if not instalados:
        print("FALHOU matcher: a trava não está registrada em PreToolUse do ~/.claude/settings.json")
        return 1
    falhas = 0
    if trava.MATCHER not in instalados:
        falhas += 1
        print(f"FALHOU matcher: o instalado ({instalados}) é diferente do certo (MATCHER em proteger-banco.py)")
    nomes = set(NOMES_REAIS) | {f for f, _, esperado in CASOS + CASOS_SEM_ESPELHO if esperado is not LIVRE}
    for nome in sorted(nomes):
        if not any(re.search(m, nome) for m in instalados):
            falhas += 1
            print(f"FALHOU matcher: a trava nunca roda para {nome} (o gancho instalado não pega esse nome)")
    print(f"{len(nomes) + 1 - falhas}/{len(nomes) + 1} conferências do matcher certas")
    return falhas


def main() -> int:
    montar_pasta_teste()
    falhas = casos_de_traducao() + casos_de_publicacao() + casos_do_matcher() + casos_de_ficha()
    for ferramenta, entrada, esperado in CASOS:
        resultado = trava.decidir({"tool_name": ferramenta, "tool_input": entrada, "cwd": str(PASTA_TESTE)})
        obtido = resultado[0] if resultado else None
        if esperado == SEGURA and obtido in (PERGUNTA, NEGA):
            obtido = SEGURA
        if obtido != esperado:
            falhas += 1
            print(f"FALHOU: {ferramenta} {entrada} -> esperado {esperado}, obtido {obtido}")
    sem_projeto = str(pathlib.Path(__file__).resolve().anchor)
    for ferramenta, entrada, esperado in CASOS_SEM_ESPELHO:
        resultado = trava.decidir({"tool_name": ferramenta, "tool_input": entrada, "cwd": sem_projeto})
        obtido = resultado[0] if resultado else None
        if esperado == SEGURA and obtido in (PERGUNTA, NEGA):
            obtido = SEGURA
        if obtido != esperado:
            falhas += 1
            print(f"FALHOU (sem espelho): {ferramenta} {entrada} -> esperado {esperado}, obtido {obtido}")
    nuvem = {"CLAUDE_CODE_REMOTE": "true"}
    for res, amb, esperado in [
        (("ask", "apaga"), nuvem, "deny"), (("ask", "apaga"), {}, "ask"),
        (None, nuvem, None), (("deny", "x"), nuvem, "deny"),
    ]:
        r = trava.na_nuvem(res, amb)
        if (r[0] if r else None) != esperado:
            falhas += 1
            print(f"FALHOU (nuvem): {res} {amb} -> esperado {esperado}")
    total = len(CASOS) + len(CASOS_SEM_ESPELHO) + 4
    print(f"{total - falhas}/{total} casos passaram")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
