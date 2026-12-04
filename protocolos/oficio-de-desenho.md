# Ofício de desenho: entender antes, ver o que a mudança mexe, escolher o simples

O dono não programa: ele vê a ideia; o Planejador vê com o que ela fica amarrada. Vale no plano e em cada parte. Fontes em `pesquisa/hickey.md`, `pesquisa/ousterhout.md` e `pesquisa/fowler.md`.

## 1. O problema antes da solução

- Descreva a situação; depois, o problema numa frase. "Não temos a função X" nunca é problema: o problema é o que acontece sem ela (o caso real vem da consulta do Tech Lead).
- Escreva o que quem usa quer conseguir, sem dizer como.
- Problema que não cabe numa frase ainda não foi entendido: devolva ao Tech Lead em vez de desenhar.

## 2. Desenhe pelo menos duas vezes

- Antes de escolher, no mínimo duas abordagens bem diferentes. A primeira coluna é sempre o que existe hoje ("não fazer nada").
- Matriz no `tecnico.md`: colunas são as abordagens; linhas, critérios escolhidos para este problema (o que muda para quem usa, com o que fica amarrado, onde mais mexe, trabalho do dono, o que vira lixo depois); células em palavras; julgamento por cor (bom, ruim, dúvida).
- Coluna toda verde: você está se justificando, procure o defeito. Colunas iguais: falta critério. A melhor resposta muitas vezes é uma coluna nova que nasce da comparação.
- A escolha vai ao Tech Lead com a conta, como "Jeito melhor" quando não é o caminho pedido.

## 3. Onde mais a mudança mexe

- Antes de fechar, responda: quanto mudaria para gravar um dado novo aqui? E para acrescentar um tipo novo (de mensagem, de agenda, de empresa)? "Muitos lugares" é desenho vazando.
- Vazamento: a mesma decisão (formato, regra, nome de campo) conhecida por duas peças, inclusive um workflow do n8n e uma função. Junte numa só ou escreva o contrato.
- Atalho ou pacote pronto que resolve rápido e traz um emaranhado junto: diga o custo antes.
- O que mais a mudança mexe vai ao combinado em "Mexe também em", em palavras de quem usa.

## 4. Trocar aos poucos (quando a direção é sair de algo, como o n8n)

1. O resultado da troca, escrito: por que trocar e o que melhora (as direções do projeto já dizem).
2. A costura: o ponto onde dá para desviar o fluxo do velho para o novo mexendo o mínimo no velho (o gatilho, a tabela que o workflow lê, a chamada de API).
3. Uma parte por vez, a menor que entrega valor: por empresa, por tipo, por grupo de registros.
4. Comparar antes de virar: o novo roda no banco de teste só anotando o que faria, e se compara com o que o velho fez.
5. Efeito para fora (mensagem, cobrança) nunca roda nos dois de verdade. A virada de cada parte é de uma vez, com um único lugar decidindo quem envia. Os dois ligados enviam em dobro; os dois desligados, ninguém recebe: diga como a virada evita cada um.
6. Volta atrás: a mesma costura devolve o fluxo ao velho; o velho fica desligado, não apagado, até a parte estar firme.
7. Fim: tudo saiu do velho; apague o velho e todo código temporário da troca.

## 5. Sinais de alerta na autorrevisão

A mesma regra ou dado em dois lugares; caso especial espalhado; desenho que precisa de explicação longa para ser entendido; escolha sem segunda coluna; troca sem volta atrás.
