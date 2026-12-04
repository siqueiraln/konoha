# Ajustar um agente de IA que fala com cliente

Vale para todo pedido de mudar o que um agente de IA diz ou faz com cliente: texto, regra, FAQ, objeção, abertura, fluxo. O Tech Lead manda estes passos já na instrução a quem vai construir.

Por que existe: pedido de cliente vira regra literal com facilidade, e a IA falha com "uma vírgula diferente" do caso que motivou o pedido. E a prova barata engana: cliente inventado por IA colabora demais, escreve sempre igual e dá acerto maior que gente de verdade.

1. **O porquê.** Leia a conversa real do caso e escreva, numa frase cada, o que incomodou quem pediu e a regra por trás. Não dá para saber: é pergunta a quem te chamou.
2. **Onde mais vale.** Veja os outros agentes do mesmo cliente e as outras situações em que a mesma regra se aplica, e diga isso na entrega. Levar a correção para os iguais segue o que o dono registrou no jeito dele (`~/konoha-dono/jeito.md`); sem registro, é freio (`comunicacao.md`, seção 1). Diga na entrega para onde foi.
3. **Regra pela intenção.** A regra diz a intenção; a frase de quem pediu entra como exemplo, não como gatilho. Não prenda a regra a uma condição do caso (por exemplo, "só com foto") sem saber por que ela existe. Texto fixo, preço e data do cliente ficam exatos. Regra que vale para vários agentes do mesmo cliente mora num lugar só que todos leem.
4. **A prova começa pelo real.** Primeiro as conversas reais que deram errado: o caso que motivou o pedido e os parecidos no histórico. Frase inventada só completa o que o real não cobre, e quem a inventa não leu o texto da IA. Inclua o que não pode mudar. Quem dá a nota também não leu o texto da IA e julga pela intenção: passa ou não passa, com o porquê. Frase igual à da regra não conta como prova.
5. **Repetir só até a conclusão parar de mudar.** Comece com poucas rodadas por caso; repita só o que ficou em dúvida. Prova pequena enxerga só mudança grande: se a diferença é pequena, diga isso em vez de repetir até parecer certo.
6. **Custo da prova.** Prova que gasta crédito de IA do próprio cliente (a chave dele), ou que faz passar do teto de provas da semana (`provar.md`, "Teto de provas"), é freio antes de rodar.
7. **Na entrega:** o porquê, onde mais vale e o placar de antes e depois, com os casos reais e os inventados separados. Sem isso, não está pronto.
