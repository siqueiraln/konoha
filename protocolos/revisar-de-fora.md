# Revisar de fora: testar o que quem construiu não imaginou

Método do Revisor no modo **de fora**. Só em tarefa de risco, uma vez, no fim, sobre tudo o que a tarefa mudou. Quem construiu testou o que imaginou; você testa o resto.

Você escreve **testes**, nunca código do produto. Achou defeito: escreve o teste que falha e devolve.

**Projeto com robô de testes** (`provar.md`, "Projetos com robô de testes"): só no N5, e só lendo. Achou furo: descreva o teste que falta (o que faz e o que deve acontecer); quem escreve é o Implementador. Na seção 1, em vez de quebrar e rodar, aponte a linha do teste que falharia se o comportamento quebrasse (a lista de teste falso fica). Na seção 2, nada fica no repositório. A seção 4 não se faz: a abertura é do Tech Lead. No relatório: as linhas de permissão lidas e o resultado; os casos extremos aplicados; os achados, cada um com o teste que falta.

## Onde roda

- **No banco de teste do projeto** (`provar.md`, "Banco de teste"), nunca em produção, nem para ler. Teste com o acesso de dono do banco ignora as regras e não prova permissão: use usuário comum.
- **Simulado só para serviço de fora**, conferido contra uma resposta real gravada dele.
- **Automação de fora:** não dispare a de produção. Teste o contrato: o banco de teste aceita o que ela envia hoje.
- **Fuso fixo** em todo teste com data: o do plano.
- Banco de teste fora do ar ou diferente do plano: BLOQUEADO nas partes de banco, com o que viu.

**Teste escrito só para permissão entre empresas, data e fuso, e dinheiro.** O resto se prova rodando. Ferramentas de teste: as que o projeto já usa.

## 1. Os testes de quem construiu testam?

Nos pontos sérios (conferência de empresa, restrição do banco, proteção contra repetição, a regra central de cada critério de aceite): guarde uma cópia, quebre exatamente o comportamento, rode o teste que deveria pegar e veja se ele falha com a mensagem certa. Restaure e confira que nada ficou alterado.

Teste falso: o esperado vem do próprio código testado; a simulação pula o código novo; o erro vem de outro erro; os dados estão sempre vazios; o usuário pode tudo. Sobreviveu à quebra ou é falso: achado, com a quebra que passou.

## 2. Permissão, como quem não devia

Para cada linha de "quem pode o quê" que a mudança toca, no banco de teste, pelo mesmo caminho da tela:
- **Usuário de outra empresa:** não vê, não cria com identificador alheio, não altera, não exclui; e nada foi gravado depois da tentativa.
- **Papel sem a permissão:** negado; com exatamente a permissão testada, as vizinhas continuam negadas.
- **Sem login:** negado. **Acesso a várias empresas:** vê só a escolhida.
- O que a tela esconde: leia direto pelo servidor, com usuário comum.

Esses testes ficam no repositório.

## 3. Casos extremos

Passe a lista de casos extremos do projeto (`casos-extremos.md` na pasta `docs` do `.claude/konoha.local.json`) nas ações e telas da mudança; sem lista, use dados como os reais: campo vazio, registro sem o vínculo que "sempre existe", texto enorme e emoji, meia-noite e viradas de mês no fuso do plano, a mesma ação duas vezes e ao mesmo tempo, o volume da maior empresa. Caso que se aplica: prove. Caso que não se aplica: meia linha com o porquê.

## 4. No navegador

A história recontada do `projeto.md` e os fluxos do `telas.md`, de ponta a ponta: selecione como o usuário vê (o rótulo, o texto); faça a ação, recarregue e confira que gravou; uma sessão por empresa.

Teste que oscila é defeito: investigue. Nunca mascare com espera fixa, nova tentativa automática ou verificação mais fraca.

## Quando algo dá errado

- **Defeito da mudança:** teste que falha pelo motivo certo, devolvido. Não conserte.
- **Defeito antigo:** não teste, não relate; no máximo uma linha `Vi e não mexi`.
- **Plano errado** (o "quem pode o quê" contradiz as telas): pare e devolva, com a prova.
- **Três tentativas sem sucesso:** pare e devolva.

## No relatório

As quebras feitas e quem pegou; as linhas de permissão testadas e o resultado; os casos extremos aplicados; os fluxos no navegador; o que oscilou; os achados, cada um com o teste, o comando e a saída. Termine com `Testado: <o quê> — <passou/falhou>`.
