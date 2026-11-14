# Revisar segurança: o jeito concreto de alguém ver, mudar ou apagar o que não devia

Método do Revisor nos modos **plano** e **segurança**. Só em tarefa de risco: dinheiro, dado de cliente, quem vê o quê entre empresas, apagar dados, ou quando o dono pediu cuidado.

Os dois maiores riscos, sempre: **uma empresa acessar dado de outra** e **peça com acesso total que não confere quem chama**. Comece por eles.

## O que conta como achado

Só vale com **(a) cenário concreto de ataque** (quem ataca, o que faz passo a passo, o que consegue, com o produto como está) ou **(b) regra de segurança escrita no projeto, violada** (índice no `CLAUDE.md` do projeto). O resto não entra.

Só conta o que a mudança introduz. Cada achado diz o **tamanho do conserto**: pequeno (até uns 30 minutos) ou grande, com estimativa.

- **Crítico:** acesso ou alteração de dado de outra empresa, ação sem login, segredo exposto, execução de código.
- **Alto:** o mesmo com condição menos comum, ou vazamento de informação sensível sem dar controle.
- **Médio:** enfraquece a defesa sem ataque direto. **Baixo:** higiene.

Crítico e Alto bloqueiam a entrega.

## As perguntas

Só as que a mudança toca. A técnica que responde a cada uma é a do projeto.

1. **Isolamento entre empresas:** toda leitura e toda gravação nova está presa à empresa de quem chama? Todo identificador recebido de fora é conferido contra essa empresa, inclusive na criação?
2. **Peça com acesso total:** confere quem chama? Tira a empresa do usuário, e não de um parâmetro? Uma guarda que nega só por acidente (valor vazio, erro) não conta.
3. **O que a tela esconde, o servidor também nega?**
4. **Segredos:** algum aparece no código, no histórico, no que vai para o navegador, em endereço, em registro, ou como valor padrão?
5. **Entradas de fora:** confere de onde veio? Aguenta a mesma entrada duas vezes? Todo limite da tela vale de novo no servidor?
6. **IA:** age com mais acesso do que o usuário que a acionou? Ação de alto impacto pede confirmação de uma pessoa?
7. **Ação destrutiva:** exige permissão e confirmação no servidor?

## No plano (modo plano)

Entrada: o `tecnico.md`, antes de construir. Confira no papel: a parte "quem pode o quê" cobre toda operação das telas e diz onde a empresa é conferida; toda peça com acesso total tem motivo e conferência de quem chama; entradas de fora têm verificação de origem e proteção contra repetição; segredo nunca no navegador; dado pessoal tem motivo e quem vê. Achado aqui volta ao Planejador, antes de qualquer obra.

## Na mudança (modo segurança)

Entrada: o `git diff` e o relatório do Implementador. Liste o que a mudança abre (tabelas, funções, rotas, entradas de fora, pacotes novos) e passe as perguntas que se aplicam. O código em volta você lê só para entender a mudança. Se a obra seguiu o plano já revisado sem abrir nada além dele, diga isso e termine.

## Emergência

Só **vazamento acontecendo agora**: segredo que qualquer usuário ou a internet lê neste momento, ou dado de cliente acessível agora, em produção, por quem não devia. Chave antiga em repositório privado não é emergência.

Na emergência: avise quem te chamou na hora (o que, onde, desde quando) e siga a revisão. Passo a passo para o dono: revogar e trocar o segredo primeiro, fechar o acesso, limpar o histórico depois. Se dado pessoal pode ter sido acessado, diga que pode ser incidente com comunicação à ANPD e aos titulares em 3 dias úteis (o dobro para empresa de pequeno porte); quem decide é o dono.

## No relatório

Cada achado: severidade; onde; o cenário ou a regra violada; o tamanho do conserto; a correção; o teste que prova o furo (o que faz e o que deve acontecer depois de corrigido). No fim, "conferi e está certo": o que foi olhado e passou. Zero achados vale, com essa lista.
