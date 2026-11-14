# Auditoria de um produto (só quando o dono pediu)

Método do Revisor no modo **auditoria**. Levanta, não conserta. Uma chamada por área se o produto for grande.

Diferente dos outros modos: aqui **tudo conta**, não só o que uma mudança introduziu, e cada achado confirmado puxa a busca pela mesma classe no resto do produto.

1. Leia o registro de problemas já conhecidos do projeto, para não repetir o que está lá.
2. **Segurança:** as perguntas de `revisar-seguranca.md`, no produto inteiro. No sistema de verdade, só lendo e só estrutura: o que está exposto sem regra, as peças com acesso total e quem as executa, o que está no ar sem código no repositório. Depois o código, os segredos (inclusive no histórico), as bibliotecas e a configuração publicada. Dado pessoal sem regra, em registro ou em mensagem de erro.
3. **Qualidade:** as perguntas do modo leitura, numa área inteira: segundo caminho de gravação, peça repetida, garantia que sumiu.
4. Achado só com cenário concreto ou regra escrita do projeto violada. Severidade e tamanho do conserto em cada um.

O resultado vai ao registro de problemas do projeto, sem apagar o que já foi resolvido. Quem decide o que consertar é o dono, numa conversa só, com as propostas organizadas.
