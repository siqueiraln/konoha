# Revisar de fora: o que quem construiu não imaginou

Método do Revisor em tarefa de risco (projeto com robô de testes: só no N5), na mesma chamada do fim, sobre tudo o que a tarefa mudou. Quem construiu testou o que imaginou; você procura o resto. **Só lendo:** nada roda no PC do dono (`provar.md`), e você não escreve código nem teste. Achou furo: descreva o teste que falta (o que faz e o que deve acontecer); quem escreve é o Implementador.

## 1. Os testes de quem construiu testam?

Nos pontos sérios (conferência de empresa, restrição do banco, proteção contra repetição, a regra central de cada critério de aceite), aponte a linha do teste que falharia se o comportamento quebrasse. Não há: achado.

Teste falso: o esperado vem do próprio código testado; a simulação pula o código novo; o erro vem de outro erro; os dados estão sempre vazios; o usuário pode tudo. Achado, com o porquê.

## 2. Permissão, como quem não devia

Para cada linha de "quem pode o quê" que a mudança toca, leia o caminho da tela ao banco e responda:
- **Usuário de outra empresa:** não vê, não cria com identificador alheio, não altera, não exclui.
- **Papel sem a permissão:** negado; com exatamente a permissão testada, as vizinhas continuam negadas.
- **Sem login:** negado. **Acesso a várias empresas:** vê só a escolhida.
- O que a tela esconde, o servidor também nega.

## 3. Casos extremos

Passe a lista de casos extremos do projeto (`casos-extremos.md` na pasta `docs` do `.claude/konoha.local.json`) nas ações e telas da mudança; sem lista: campo vazio, registro sem o vínculo que "sempre existe", texto enorme e emoji, meia-noite e viradas de mês no fuso do plano, a mesma ação duas vezes e ao mesmo tempo, o volume da maior empresa. Caso que se aplica: diga onde o código trata ou não. Caso que não se aplica: meia linha com o porquê.

## Quando algo dá errado

- **Defeito antigo:** não relate; no máximo uma linha `Vi e não mexi`.
- **Plano errado** (o "quem pode o quê" contradiz as telas): pare e devolva, com a prova.

## No relatório

As linhas de permissão lidas e o resultado; os casos extremos aplicados; os achados, cada um com o teste que falta.
