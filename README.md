<p align="center">
  <img src="assets/konoha-inc.webp" alt="A equipe da Konoha Inc. reunida no escritório" width="100%">
</p>

<h1 align="center">🍥 Konoha Inc.</h1>

<p align="center">
  <b>Uma empresa de desenvolvimento de software feita de agentes do Claude Code.</b><br>
  O dono fala com uma pessoa só. A vila inteira trabalha por trás.
</p>

---

## A ideia

Numa conversa única, com um pedido de várias camadas, o agente se perde e entrega tudo "meia bomba". A Konoha resolve isso do jeito que uma empresa de verdade resolve: **cada um faz uma coisa, bem feita, e alguém coordena.**

- O dono não é programador. Ele decide **o quê** e **se vai para o ar**. O resto é com a vila.
- **Uma coisa por vez na mesa do dono.** Os agentes trabalham muito nos bastidores; o que chega até ele é pouco, na hora certa, com o mapa de onde estamos.
- **Nada é aceito pelo relato.** Todo "pronto" é conferido contra a mudança real.
- **Sempre termina em PR.** Ninguém publica direto; o Tech Lead junta quando a prova passou, salvo onde o projeto diz outra coisa.

## A vila

| | Quem | Papel | O que faz |
|---|---|---|---|
| 🍥 | **Naruto Uzumaki** | Tech Lead · Hokage | A única porta de entrada do dono. Fecha o combinado, manda planejar, construir e conferir, e confere cada entrega. Não planeja nem constrói. |
| 🦌 | **Shikamaru Nara** | Planejador | Escreve o plano a partir do combinado: o problema como história real, o que fica de fora e o desenho técnico, do mesmo autor. |
| 🕶️ | **Kento Nanami** | Implementador | Constrói uma fatia por vez e prova rodando antes de dizer pronto. Hora extra, não. |
| 📖 | **Woo Jinchul** | Revisor | O olhar de fora, com a cabeça limpa, uma vez, no fim. Lê o que ficou pronto; em tarefa de risco, olha também como quem não devia poder. |
| 🎨 | **Mei Hatsume** | Designer | Como as telas funcionam e parecem, dentro do manual de estilo de cada projeto. |
| 📜 | **Julius Novachrono** | Pesquisador | Traz fatos com fonte, sem opinar. Uma pergunta por chamada. |

A vila só traz método. O que é certo em tela, banco e integração é do manual de cada projeto.

## Como um pedido anda

```mermaid
flowchart LR
    D([Dono]) -->|pedido| N[Naruto<br/>investiga]
    N --> S[Shikamaru<br/>plano]
    N --> M[Mei<br/>telas]
    S --> R1{{rodada de decisões<br/>com recomendação}}
    M --> R1
    R1 -->|um fechado só| K[Nanami<br/>fatias verticais]
    K --> F[fim: produção, conferência<br/>e Woo Jinchul, uma vez]
    F -->|PR e entrega| D
    J[Julius<br/>pesquisa] -.fatos.-> N
```

Pedido dentro do normal vai direto, sem "fechado?". Depois do "fechado", o decidido não volta ao dono até a entrega. Fato o agente acha; o que passa do normal (custo, resultado, consequência) é o freio: vai ao dono uma vez, antes de gastar, com a recomendação.

Conserto pontual pula o documento. Pergunta vai direto ao Pesquisador. Emergência corre por fora da fila.

## O que tem aqui

| Pasta | O quê |
|---|---|
| [`agentes/`](agentes) | Os seis agentes, um arquivo cada, no formato de subagente do Claude Code |
| [`protocolos/`](protocolos) | Como a empresa trabalha: comunicação, avisos ao dono, métodos de desenho e de tela, a referência do Tech Lead. Nenhuma regra de conteúdo: o que é certo em tela, banco e integração é do manual de cada projeto |
| [`pesquisa/`](pesquisa) | Como outros resolveram problemas de método, com índice em [`pesquisa/LEIA-ME.md`](pesquisa/LEIA-ME.md): o que se lê antes de propor um jeito de fazer |
| [`ferramentas/`](ferramentas) | O que mede, sem depender de lembrar: `uso-da-semana.py` diz quanto cada conta usou desde sábado 19h e quanto disso foi prova (para o teto de provas) |
| [`modelos/`](modelos) | Modelos de documento de projeto, PR e overclock |
| [`modelos/partida/`](modelos/partida) | Material de partida para produto novo sem manual (estilo, banco, casos extremos). Nenhum agente lê no dia a dia |
| [`hooks/`](hooks) | O que não depende de o agente lembrar (abaixo) |

## Regra escrita falha. Mecanismo segura.

A lição mais cara da vila: agente esquece regra, mesmo explícita. O que importa de verdade vira **gancho** do Claude Code, que roda sozinho:

- **🔒 Trava do banco** ([`proteger-banco.py`](hooks/proteger-banco.py)): leitura livre; na produção, o que só acrescenta ou ajusta passa, e o que apaga dado, muda tudo ou abre acesso pergunta ao dono, **em português**, com ⚠️ ([`traduzir.py`](hooks/traduzir.py)).
- **📋 Quadro do Linear** ([`quadro-linear.py`](hooks/quadro-linear.py)): toda conversa começa sabendo o que está andando e em qual outra conversa, e fica sabendo quando algo muda lá fora. Tarefa pega por uma conversa fica travada com o nome dela.
- **🗂️ Barra lateral** ([`barra-lateral.py`](hooks/barra-lateral.py)): a conversa com tarefa não termina a resposta com a barra desatualizada. Título com o assunto, grupo com o andamento, e `Sua vez` quando está esperando o dono.
- **🧹 Limpeza** ([`limpeza-git.py`](hooks/limpeza-git.py)): PR juntado não deixa pasta de trabalho nem branch para trás, no computador e no GitHub. Só apaga o que tem certeza de estar na versão principal e sem trabalho pendente. Antes, põe a pasta principal em dia com o GitHub: só avança, e não mexe se algum arquivo que a atualização traz tiver versão local.
- **📬 Na hora** ([`na-hora.py`](hooks/na-hora.py)): o que o dono já decidiu chega a quem vai usar, sem depender de lembrar de procurar. No começo da conversa, o índice do repositório privado do dono (`~/konoha-dono/LEIA-ME.md`) e o das pesquisas; ao designer, onde estão os veredictos de tela do projeto; ao planejador, o jeito do dono, a página do projeto e o índice das pesquisas (a memória da conversa principal não chega aos subagentes). Entrega caminhos, nunca o conteúdo do repositório do dono.
- **🧭 Costumes** ([`costumes.py`](hooks/costumes.py)): o que já se fez uma vez não se pergunta nem se redescobre. Cada "como se faz X aqui" (o comando, o caminho, onde está a chave, como testar) mora em `~/konoha-dono/costumes/` e chega na hora: junto do pedido que fala daquilo, no começo do subagente cuja instrução fala daquilo, e logo depois do resultado ou da falha que mostra o erro conhecido. A rotina da madrugada lê as conversas do dia (`costumes.py varrer`) e escreve os costumes novos.
- **🧪 Testes e replay**: cada gancho tem teste, e o [`replay-trava.py`](hooks/replay-trava.py) roda a trava nas chamadas reais das conversas antes de qualquer mudança, para ela não encher o dono de perguntas.

## Instalar

Os agentes são lidos de `~/.claude/agents`, e os protocolos de `~/.claude/empresa-agentes`. No Windows, sem permissão de administrador:

```powershell
cmd /c mklink /J "$env:USERPROFILE\.claude\agents" "<pasta do projeto>\agentes"
cmd /c mklink /J "$env:USERPROFILE\.claude\empresa-agentes" "<pasta do projeto>"
```

Depois, no projeto onde a vila vai trabalhar:

- `.claude/settings.local.json` (fora do git, é seu): `{ "agent": "tech-lead" }`
- `.claude/konoha.local.json` (no git do projeto): o que a vila precisa saber dele.

```json
{
  "linear_time": "Nome do time no Linear",
  "n8n_hosts": ["dominio-do-seu-n8n.com.br"],
  "docs": "docs/konoha",
  "publicar_funcao": "npm run publicar:funcao -- {nome}"
}
```

**A Konoha não guarda nada de cliente.** O que a vila aprende num projeto (casos reais, furos achados, lições com nome) fica na pasta `docs` do próprio projeto; aqui só entra o que vale para qualquer um.

Os ganchos entram em `~/.claude/settings.json` (veja o topo de cada arquivo em `hooks/`). O do Linear precisa da variável `LINEAR_API_KEY`. No Orca, cada perfil do Claude tem o seu: vale o `settings.json` da pasta em `CLAUDE_CONFIG_DIR` (`.../orca/claude-profiles/<id>/home/`), e a linha vai em cada perfil.

O `na-hora.py` entra em dois eventos, ao lado dos que já estão lá (o Claude Code roda todos):

```json
"SessionStart": [
  { "hooks": [ { "type": "command", "command": "python \"<pasta do projeto>/hooks/na-hora.py\"", "timeout": 10 } ] }
],
"SubagentStart": [
  { "matcher": "^(ux-ui-designer|planejador)$",
    "hooks": [ { "type": "command", "command": "python \"<pasta do projeto>/hooks/na-hora.py\"", "timeout": 10 } ] }
]
```

O `costumes.py` entra em quatro eventos (o `SubagentStart` sem matcher, para chegar a qualquer subagente; o `PostToolUseFailure` porque o `PostToolUse` só dispara quando a ferramenta dá certo):

```json
"UserPromptSubmit": [ { "hooks": [ { "type": "command", "command": "python \"<pasta do projeto>/hooks/costumes.py\"", "timeout": 10 } ] } ],
"SubagentStart":    [ { "hooks": [ { "type": "command", "command": "python \"<pasta do projeto>/hooks/costumes.py\"", "timeout": 10 } ] } ],
"PostToolUse":      [ { "matcher": "Bash|PowerShell|WebFetch|mcp__.*", "hooks": [ { "type": "command", "command": "python \"<pasta do projeto>/hooks/costumes.py\"", "timeout": 10 } ] } ],
"PostToolUseFailure": [ { "matcher": "Bash|PowerShell|WebFetch|mcp__.*", "hooks": [ { "type": "command", "command": "python \"<pasta do projeto>/hooks/costumes.py\"", "timeout": 10 } ] } ]
```

No Codex o formato é o mesmo, em `~/.codex/hooks.json` (ou `$CODEX_HOME/hooks.json`); gancho novo só roda depois de aprovado uma vez em `/hooks`.

## No Cursor

Os mesmos seis agentes já são subagentes. A conversa principal lê [`cursor/para-o-cursor.md`](cursor/para-o-cursor.md) e segue o Tech Lead. A ponte [`cursor/ganchos/ponte.py`](cursor/ganchos/ponte.py) liga as travas, o quadro e a limpeza aos ganchos do Cursor, sem segunda cópia da regra.

No `~/.cursor/hooks.json` (seu, fora do git):

```json
{
  "version": 1,
  "hooks": {
    "sessionStart": [
      { "command": "python \"<pasta do projeto>/cursor/ganchos/ponte.py\" sessao", "timeout": 20 }
    ],
    "beforeShellExecution": [
      { "command": "python \"<pasta do projeto>/cursor/ganchos/ponte.py\" shell", "timeout": 10 }
    ],
    "beforeMCPExecution": [
      { "command": "python \"<pasta do projeto>/cursor/ganchos/ponte.py\" mcp", "timeout": 10 }
    ]
  }
}
```

Conferir a ponte: `python cursor/ganchos/testar-ponte.py`.

---

<p align="center"><i>"Eu não volto atrás na minha palavra. Esse é o meu jeito ninja."</i></p>
