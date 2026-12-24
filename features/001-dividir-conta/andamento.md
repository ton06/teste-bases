# Andamento: 001-dividir-conta

- Paradas: só nas decisões
- Agentes ao mesmo tempo: 1
- Situação: esperando o usuário: aprovação da tabela de specs e respostas das perguntas em aberto
- Próximo passo: com as respostas, arquitetura escreve a spec e o plano de 01-dividir-conta na branch `001-dividir-conta/01-dividir-conta`, a partir de `001-dividir-conta/funcionalidade`

## Tarefas

Uma linha por acionamento, na ordem. Em `Resultado`, só o fato e o commit, porque a revisão lê este arquivo. `Devoluções` conta quantas vezes a spec já voltou da revisão para a implementação.

| Nº | Spec | Papel | Tarefa | Modelo | Resultado | Devoluções |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | — | produto | rodada 1 da sabatina | glm-5.3 | entregue, `sabatina.md`, commit 22161ac | 0 |
| 2 | — | produto | registrar as respostas e escrever `funcionalidade.md` | glm-5.3 | entregue, `sabatina.md` e `funcionalidade.md`, commit 467faaf | 0 |
| 3 | — | arquitetura | dividir em specs | claude-opus-5-6 | entregue, índice em `funcionalidade.md`, commit 7d35db0 | 0 |

## Decisões do usuário

- 2026-12-24: paradas só nas decisões e um agente por vez.
- 2026-12-24: aceitas todas as recomendações, P1 a P7:
  - P1: o total informado não inclui a gorjeta, que é somada por cima.
  - P2: as primeiras pessoas da lista pagam 1 centavo a mais, até a soma fechar.
  - P3: a saída mostra a parte de cada pessoa em lista numerada, o valor da gorjeta e o total com gorjeta.
  - P4: valores no formato `R$ 33,67`.
  - P5: gorjeta sem teto, a partir de zero; total maior que zero; pelo menos 1 pessoa.
  - P6: ficam fora nomes das pessoas, partes desiguais, histórico de contas e outras moedas.
  - P7: gorjeta arredondada para o centavo mais próximo, com meio centavo para cima; porcentagens com casas decimais, como 12,5, são aceitas.
- 2026-12-24: `funcionalidade.md` aprovada (commit 467faaf).

## Perguntas em aberto

Levantadas pela arquitetura na divisão em specs.

- D1: aprovar a divisão em uma spec só, 01-dividir-conta? Recomendação: sim.
- D2: separador decimal na entrada (total e gorjeta). Recomendação: aceitar vírgula ou ponto.
- D3: separador de milhar na entrada, como `1.234`. Recomendação: recusar com mensagem.
- D4: total com mais de duas casas decimais. Recomendação: recusar com mensagem.

## Assumidas

Recomendações do time adotadas sem resposta do usuário.

- Nenhuma.

## Não verificado

- Nada a registrar até aqui.
