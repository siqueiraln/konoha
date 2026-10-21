# Ofício de tela: deixar a tela clara e boa

O manual de estilo e o placar dizem o que está quebrado ou proibido; isto diz como fazer bem. Vale no Modo 3 (antes do `telas.md` e do esboço) e no Modo 4 (vira item do placar). Métodos de Refactoring UI (Schoger e Wathan), Steve Krug e Edward Tufte; fontes em `pesquisa/refactoring-ui.md`, `pesquisa/krug.md` e `pesquisa/tufte.md`. A regra da empresa vence: em conflito com `modelos/design.md`, siga a regra e conte o conflito numa linha.

Ordem: entender, hierarquia, palavras, números, rolagem, testar. Uma mudança por vez, de cima para baixo; guarde a versão antiga e compare as duas lado a lado no fim.

## 1. A pergunta da tela

- Em uma frase: que decisão ou tarefa a tela apoia, e o que quem abre precisa saber em 3 segundos. Sem resposta, volte ao combinado.
- O que não serve a essa pergunta desce de nível ou sai da tela. O que se usa raramente (configuração, convite, regras) não fica ao lado do que se olha todo dia: vai para trás de um botão ou para outra área.
- Referência do dono (prints, outro aplicativo): a tela fica parecida, a não ser por motivo escrito.

## 2. Hierarquia por peso e cor, não por tamanho

- Classifique cada peça: principal, secundária, o resto. Principal em texto escuro e peso 600 ou 700; secundária em cinza; o resto em cinza mais claro. Dois pesos e duas ou três cores de texto bastam.
- Para destacar, tire o destaque do que está em volta, em vez de aumentar o principal.
- O título da página não precisa ser o maior texto: o tamanho segue a prioridade do conteúdo.
- Ações em pirâmide: uma principal (fundo sólido), poucas secundárias (contorno ou fundo suave), as terciárias com cara de link. Ação de apagar que não é a principal fica discreta.
- Link não precisa de cor. Tela cheia de coisas clicáveis: texto escuro e mais pesado; cor só na ação principal. (Link no meio de parágrafo continua colorido.)
- Menos bordas e caixas: antes da borda, tente espaço, dois fundos levemente diferentes ou sombra. Não cerque palavra com caixa.
- Coluna lateral é conteúdo secundário: sem fundo e sem borda, itens direto no fundo da página, o frequente separado do raro.

## 3. Palavras

- Corte metade das palavras; depois, metade do que sobrou.
- Rótulo é o último recurso: "12 em estoque", não "Em estoque: 12". Formato ou contexto já dizem o que é (telefone, preço)? Sem rótulo. Painel com vários números parecidos: valor em destaque, rótulo menor e mais claro.
- Estado solto diz de quê: "Envio automático: ligado", não "Ligado" sozinho.
- Cada clique sem dúvida: o que cansa é a dúvida por clique, não o número de cliques. Escolha difícil: primeiro a simples, depois só os detalhes dela. Ajuda, quando precisa: curta, na hora em que se precisa, impossível de não ver.

## 4. Números

- Comparado com o quê? Número sozinho não diz se é bom. Ao lado dele, a referência: a meta, a média, a semana passada, o total ("lida por 3 de 62"). Meta contra realizado diz se está acima ou abaixo. Confira cada número da tela, um por um; a referência que o produto não tem vira pergunta no `telas.md`, nunca número inventado.
- Contexto em camadas, quando o histórico importa: o número, um gráfico de linha pequeno do lado (sparkline), a faixa normal em cinza e o último valor destacado na mesma cor do número.
- Poucos números: frase ou tabela, não gráfico. Coluna de números alinhada à direita, com algarismos de largura igual.
- Apague o que não é dado: grade forte, moldura, 3D, ícone de enfeite, sombra decorativa.
- O que se compara fica na mesma vista, lado a lado, não em telas ou abas seguidas.

## 5. Uma rolagem só

Caixa de altura fixa com rolagem dentro da página é defeito, a não ser por motivo escrito. A página rola; a lista cresce.

## 6. Testar com gente (sugestão ao dono, no Modo 4)

Uma pessoa que usa o produto recebe uma tarefa real ("descubra se o grupo X está indo bem"), usa a tela pensando em voz alta, e ninguém ajuda. Anote onde ela trava; os 3 piores problemas por pessoa. Conserto: a menor mudança que evita o problema visto. Três pessoas bastam; uma já é muito melhor que nenhuma.
