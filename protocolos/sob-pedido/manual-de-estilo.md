# Manual de estilo (só quando o dono pediu)

Método do Designer para criar o manual de estilo de um produto ou extrair o padrão de um que já existe. Sem pedido do dono, o projeto sem manual segue as regras de tela do jeito do dono e a tela vizinha.

## Produto novo

Crie o `DESIGN.md` no formato de `~/.claude/empresa-agentes/modelos/partida/design.md` e os tokens em `design/tokens.tokens.json` (Design Tokens 2025.10, tema claro e escuro).

1. **Identidade:** quem usa, em que situação, que sensação passa, com o que **não** deve parecer. O óbvio pelo material, afirme e siga. Valor sem base no material: o padrão mais neutro, registrado como suposição.
2. **Tokens:** cores, fontes, espaçamentos, cantos, elevação. Todo par de texto e fundo passa WCAG 2.2 AA, calculado, não a olho.
3. **Regras de partida:** as do modelo entram como proposta, e o dono confirma. Dali em diante são do produto, e só o manual dele vale.
4. **Regras do produto:** uma a três por seção, com nome ("A Regra do X."), como proibição ou obrigação.
5. **Mapa de componentes:** vazio no começo.

**Pronto quando** todas as seções do modelo estão preenchidas, todo par de cores passa no contraste e nenhum valor fica solto fora do arquivo de tokens.

## Produto que já existe: extrair o padrão

Produto construído onde a mesma peça aparece de jeitos diferentes.

1. **Inventário:** para cada tipo de peça (botão, tabela, filtro, formulário, modal, aviso de erro, estado vazio), todas as versões, com `arquivo:linha` e screenshot. Produto grande: uma chamada por tipo de peça.
2. **Escolha:** por tipo, a versão mais usada no produto; empate, a que o dono apontar; se nenhuma serve, a correção mínima na melhor.
3. **Escreva o `DESIGN.md`:** versões escolhidas no mapa; tokens só do que se repete (valor usado uma vez é candidato a erro).
4. **Lista de alinhamento:** as telas com versão diferente da escolhida e o que muda em cada uma. **Não é projeto de reforma:** cada tela se alinha quando alguém mexer nela por outro motivo.

**Conformidade** (o design system existe, as telas não seguem): pule os passos 2 e 3; o inventário acha as telas que fogem e a lista diz o que muda. Versão que se repete e não está no design system: devolva como proposta, não acrescente.

**Pronto quando** cada tipo de peça tem uma versão no mapa e cada versão divergente está na lista de alinhamento.
