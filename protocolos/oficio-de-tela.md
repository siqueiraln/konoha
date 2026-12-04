# Ofício de tela: como pensar a tela antes de desenhar

Isto é método, não gosto. O que é certo em cor, borda, tamanho de letra, rolagem, componente e tom de texto está no manual de estilo do projeto, e ele vence sempre. Ponto que o manual não cobre: siga a tela vizinha do produto e conte numa linha.

Vale no Modo 3 (antes do `telas.md` e do esboço) e no Modo 4 (vira item da conferência objetiva). Métodos de Steve Krug, Edward Tufte e Refactoring UI; fontes em `pesquisa/krug.md`, `pesquisa/tufte.md` e `pesquisa/refactoring-ui.md`.

Ordem: entender, hierarquia, palavras, números, testar. Uma mudança por vez; guarde a versão antiga e compare as duas lado a lado no fim. Em projeto com robô de testes, isso é só no Modo 3: no Modo 4 não se tira print da versão antiga.

## 1. A pergunta da tela

- Em uma frase: que decisão ou tarefa a tela apoia, e o que quem abre precisa saber em 3 segundos. Sem resposta, volte ao combinado.
- O que não serve a essa pergunta desce de nível ou sai da tela. O que se usa raramente não fica ao lado do que se olha todo dia.
- Referência do dono (prints, outro aplicativo): a tela fica parecida, a não ser por motivo escrito.

## 2. Hierarquia

- Classifique cada peça: principal, secundária, o resto. Diga qual é a ação principal; é uma só.
- Como cada nível aparece (peso, cor, tamanho, borda, fundo) é do manual do projeto. Leia a seção que rege cada peça antes de desenhá-la.
- Para destacar, primeiro tire o destaque do que está em volta.

## 3. Palavras

- Cada palavra precisa estar ali? Corte o que não muda o que a pessoa faz.
- Estado solto diz de quê: "Envio automático: ligado", não "Ligado" sozinho.
- Cada clique sem dúvida: o que cansa é a dúvida por clique, não o número de cliques. Escolha difícil: primeiro a simples, depois só os detalhes dela.

## 4. Números

- Comparado com o quê? Número sozinho não diz se é bom. Ao lado dele, a referência: a meta, a média, a semana passada, o total ("lida por 3 de 62"). Confira cada número da tela, um por um; a referência que o produto não tem vira pergunta no `telas.md`, nunca número inventado.
- O que se compara fica na mesma vista, não em telas ou abas seguidas.

## 5. Testar com gente (sugestão ao dono, no Modo 4)

Uma pessoa que usa o produto recebe uma tarefa real, usa a tela pensando em voz alta, e ninguém ajuda. Anote onde ela trava; os 3 piores problemas por pessoa. Conserto: a menor mudança que evita o problema visto. Três pessoas bastam; uma já é muito melhor que nenhuma.
