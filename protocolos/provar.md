# Provar: para quem constrói e para quem confere

Lido pelo Implementador e pelo Revisor. Ninguém mais precisa.

## Quanto testar

**Uma conferência ao vivo, uma vez, no fim da tarefa**, feita pelo Tech Lead depois que a produção recebeu a mudança: a tela aberta, a ação feita de verdade, a linha conferida no banco. Ninguém prova fatia por fatia.

- **Teste escrito só para** permissão entre empresas, data e fuso, dinheiro. Um por regra, pelo Implementador.
- Ninguém testa o plano.
- Falhou na conferência do fim: corrija e reconfira só isso. Três tentativas sem sucesso: pare e leve na entrega.
- Quem conferiu reconfere só o que devolveu. Trava a entrega só o que a mudança criou e impede o combinado de funcionar.

Ao terminar: `Testado: <o quê> — <passou/falhou>`.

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
