# Provar: para quem constrói e para quem confere

Lido pelo Implementador e pelo Revisor. Em projeto com robô de testes, também pelo Tech Lead e pelo Designer: lá vale a última seção.

## Quanto testar

**Uma conferência ao vivo, uma vez, no fim da tarefa**, feita pelo Tech Lead depois que a produção recebeu a mudança: a tela aberta, a ação feita de verdade, a linha conferida no banco. Ninguém prova fatia por fatia.

- **Teste escrito só para** permissão entre empresas, data e fuso, dinheiro. Um por regra, pelo Implementador.
- Ninguém testa o plano.
- Falhou na conferência do fim: corrija e reconfira só isso. Três tentativas sem sucesso: pare e leve na entrega.
- Quem conferiu reconfere só o que devolveu. Trava a entrega só o que a mudança criou e impede o combinado de funcionar.

Ao terminar: `Testado: <o quê> — <passou/falhou>`.

**Teto de provas da semana.** O número está no jeito do dono (`~/konoha-dono/jeito.md`, no repositório privado dele). Prova que faria passar dele é freio (`comunicacao.md`, seção 1), dito antes de rodar. Quem mede é o Tech Lead, antes de lançar prova grande: `python ~/.claude/empresa-agentes/ferramentas/uso-da-semana.py --teto <o número>` (estimativa; mostra só números).

## Na máquina do dono: nada roda

O computador do dono não roda teste, checagem de tipos nem navegador automático (Playwright). **Uma exceção, por tarefa, no fim:** o Tech Lead monta o site uma vez, liga o servidor, faz a conferência ao vivo no navegador do app e desliga o servidor. Construtor, Revisor e Designer não montam o site no PC. A checagem automática do GitHub no PR confere o que ela confere. **Na máquina da nuvem** (variável `CLAUDE_CODE_REMOTE=true`): os testes que a mudança afeta e uma checagem de tipos, uma vez por entrega; nunca a bateria inteira.

## Banco de teste: o que o projeto declara

Onde se muda e se prova o que toca banco é decisão de cada projeto. Antes de tocar em banco, leia o que o projeto diz: o campo `banco_espelho` do `.claude/konoha.local.json`, quando existe, a parte de testar do `CLAUDE.md` do projeto e o `banco-de-teste.md` da pasta `docs` do `.claude/konoha.local.json`, se existir.

- Não se cria banco local.
- **Projeto que declara banco de teste:** toda mudança de banco passa por ele antes da produção, com o mesmo conteúdo do arquivo do repositório. Lá se prova à vontade. A conexão dele caiu: pare e devolva numa linha, para o dono reconectar; nunca troque por outra conexão nem teste na produção.
- **Projeto que não declara:** durante a construção, a produção só se lê; nada se grava nem se prova lá, nem dentro de transação desfeita. A mudança vai à produção uma vez, no fim, pelo Tech Lead, e a conferência do fim é a prova.
- Dado de teste com identificadores novos, apagado ao terminar. O que você aplicou e não vai para produção, desfaça.

## Quanto escrever no código

- **SQL:** sem comentário; no máximo uma linha no topo dizendo o que faz.
- **Código:** comentário só onde o porquê não é óbvio, em uma linha. Nunca o que o código mostra nem histórico.

## Projetos com robô de testes (campo `conferencia` no `.claude/konoha.local.json`)

Vale só onde o `.claude/konoha.local.json` tem `"conferencia": "robo"`: o GitHub roda os testes no PR e a bateria inteira à noite, e o PR tem prévia com o link comentado pelo robô. Lá, esta seção substitui "Quanto testar", a exceção do Tech Lead em "Na máquina do dono" e as pistas do `dono.md`. Os outros projetos seguem as seções de cima.

### Níveis

O nível sai dos arquivos da mudança (`git diff --name-status origin/<principal>...HEAD`), não da opinião de quem confere. Vale o mais alto em que ela cai; o que o nível não pede, ninguém faz.

| Nível | Gatilho (qualquer um basta) | Conferência, e nada além |
|---|---|---|
| **N1** | Todo arquivo em `docs/**`, `*.md`, `CONTEXT.md` ou `.claude/**`; ou `git diff -w --ignore-blank-lines` do código sai vazio. | O robô roda o que já roda. Nenhum agente confere. O Tech Lead junta. |
| **N2** | Código do app (`src/**`, `public/**`, estilos, `tailwind.config.*`) e nenhum gatilho de N3 a N5. | O robô roda os testes ligados aos arquivos mudados. A abertura na prévia (abaixo). |
| **N3** | O combinado ("O que você vai ver no fim") cria tela, aba, painel ou janela que não existe hoje; ou o diff **acrescenta** (status `A`) arquivo de rota ou página (`src/pages/*.tsx`, `src/app/**/page.tsx`). | N2, mais o Designer no Modo 4, uma rodada: 2 prints (1440×900 e 360×740) por aba e estado, o que quebra, o que fere o manual e o padrão, e o lado a lado com os veredictos do dono, sem nota (`ux-ui-designer.md`, Modo 4). O Tech Lead olha os prints antes de aceitar. |
| **N4** | O diff toca `supabase/migrations/**`, `supabase/functions/**` ou outra pasta de código que roda no servidor; ou a instrução traz roteiro de n8n. | N2, ou N3 se há tela nova. A migration passa antes pelo banco de teste do projeto. Na abertura, o Tech Lead confere a linha que a ação gravou, no banco para onde a prévia aponta, uma vez. O Revisor no modo leitura, uma chamada. |
| **N5** | (a) Migration com `create policy`, `alter policy`, `drop policy`, `row level security`, `security definer`, `grant ` ou `revoke `; (b) diff com `at time zone`, `timezone`, `America/Sao_Paulo`, `toZonedTime`, `formatInTimeZone` ou `date_trunc`; (c) o plano (sem plano, o combinado) cria ou muda regra de valor, cobrança ou limite, de quem pode o quê entre empresas, ou de conta com data e hora; (d) migration com `delete from`, `truncate`, `drop table` ou `drop column` (só liga a parte de segurança do Revisor, sem teste escrito). | N4, mais um teste escrito por regra de (a) a (c), pelo Implementador, que passa a rodar no robô a cada mudança. O Revisor, na mesma chamada, lê também `revisar-seguranca.md` e `revisar-de-fora.md`, só lendo. |

- O Tech Lead escolhe o nível pela tabela, do combinado e dos arquivos que o plano prevê, e o escreve na instrução com o gatilho: `Conferência: N4 (supabase/migrations)`. Depois do último commit, confere o diff contra a tabela; vale o maior dos dois, e só se faz o passo que o nível novo acrescenta.
- Ninguém sobe de nível sozinho. Achou que precisa: `Acho que pede N<x>: <gatilho da tabela> em <arquivo>`, no relatório. Gatilho fora da tabela não sobe.
- Proibido em qualquer nível: print ou tamanho a mais, segunda rodada sem bloqueante, teste ou tipos no PC ou na máquina da nuvem, montar o site no PC, quebrar código de propósito para ver se o teste pega, reconferir o que passou.
- Falhou: volta a quem construiu, e reconfere-se só o passo que falhou. Três tentativas sem sucesso: pare e leve na entrega.

### A abertura na prévia (N2 a N5)

- O relatório do Implementador traz `Abertura: <rota> → <abas ou seções mexidas> → <ação principal do combinado>`.
- O Tech Lead, pelo navegador do app, na prévia do PR: abre a rota; entra em **cada aba ou seção da lista**, não só na tela; faz a ação principal uma vez; confere o console sem erro e o elemento da mudança presente. Pergunta pontual ao navegador; print só quando ela não responde, no máximo um por aba. A ação que grava usa só a empresa de teste.
- **A prévia não abre para o agente** (pede login na hospedagem): a abertura fica para o dono, no celular, e vai na entrega numa linha: `Abrir na prévia: <link> → <rota> → <abas> → <ação>`. Nunca se monta o site no PC para compensar. Em N3, sem prévia não há rodada do designer: o PR não se junta, e a entrega diz isso.

### O robô e a quarentena

- Ninguém espera o robô nem lê o resultado durante a construção. Na hora de juntar, um comando, sem ler a saída: `gh pr checks <n> --watch --fail-fast > /dev/null; echo $?`. Vermelho: leia só o nome dos que falharam. Vermelho novo volta ao Implementador, com o nome do teste.
- **Quarentena** (`tests/quarentena*.txt`, ou a que o `CLAUDE.md` do projeto nomeia): testes antigos que já falhavam. Não seguram a junção e viram `Vi e não mexi`, como o que já falhava na última bateria da noite. Ninguém conserta nem tira linha da quarentena sem o dono pedir.
- **Bateria da noite:** na primeira tarefa do dia no projeto, o Tech Lead olha `gh run list --workflow <o da noite, no CLAUDE.md do projeto> --event schedule --limit 1`. Vermelho novo, fora da quarentena, vira tarefa de conserto na fila do dono.

### Na máquina do dono, nada

Nem a montagem do site no fim: a tela se abre na prévia do PR. Nem teste na máquina da nuvem: o GitHub roda. A trava `sem-teste-local` continua como está.
