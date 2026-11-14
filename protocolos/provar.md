# Provar: para quem constrói e para quem confere

Lido pelo Implementador, pelo Testes e pelo Revisor. Ninguém mais precisa.

## Quanto testar

**O que pega bug é rodar a coisa de verdade, uma vez:** tela aberta, banco de teste, a linha gravada.

- **Teste escrito só para** permissão entre empresas, data e fuso, dinheiro. Um por regra, pelo Implementador. O resto se prova rodando.
- Teste antes do código não é obrigação. Ninguém testa o plano.
- Passou, pare. Não repita o que passou. Falhou: corrija e reteste só isso. Três tentativas sem sucesso: pare e devolva.
- A pista (rápida, normal ou completa) vem escrita na instrução do Tech Lead e diz quem confere. Não escolha outra.
- Quem conferiu reconfere só o que devolveu. Trava a entrega só o que a mudança criou e impede o combinado de funcionar.

Ao terminar: `Testado: <o quê> — <passou/falhou>`.

## Na máquina: só o que a mudança toca

A máquina do dono é uma só. Rode só os testes que a mudança afeta, pelos comandos do projeto; nunca a bateria inteira. Verificação de tipos, uma vez por entrega. Projeto sem verificação automática é decisão do dono: não se relata.

## Banco de teste: o que o projeto declara

Onde se muda e se prova o que toca banco é decisão de cada projeto. Antes de tocar em banco, leia o que o projeto diz: o campo `banco_espelho` do `.claude/konoha.local.json`, quando existe, a parte de testar do `CLAUDE.md` do projeto e o `banco-de-teste.md` da pasta `docs` do `.claude/konoha.local.json`, se existir.

- Não se cria banco local.
- **Projeto que declara banco de teste:** toda mudança de banco passa por ele antes da produção, com o mesmo conteúdo do arquivo do repositório. A conexão dele caiu: pare e devolva numa linha, para o dono reconectar; nunca troque por outra conexão nem teste na produção.
- **Projeto que não declara:** prove como o manual dele manda; se ele não diz, devolva BLOQUEADO ("sem banco de teste").
- Dado de teste com identificadores novos, apagado ao terminar. O que você aplicou e não vai para produção, desfaça.

## Quanto escrever no código

- **SQL:** sem comentário; no máximo uma linha no topo dizendo o que faz.
- **Código:** comentário só onde o porquê não é óbvio, em uma linha. Nunca o que o código mostra nem histórico.
