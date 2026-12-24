# Andamento: 001-dividir-conta

- Paradas: só nas decisões
- Agentes ao mesmo tempo: 1
- Situação: concluída com o merge do PR 1
- Próximo passo: nenhum; as três melhorias de teste em "Assumidas" ficam para quando o usuário pedir

## Tarefas

Uma linha por acionamento, na ordem. Em `Resultado`, só o fato e o commit, porque a revisão lê este arquivo. `Devoluções` conta quantas vezes a spec já voltou da revisão para a implementação.

| Nº | Spec | Papel | Tarefa | Modelo | Resultado | Devoluções |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | — | produto | rodada 1 da sabatina | glm-5.3 | entregue, `sabatina.md`, commit 22161ac | 0 |
| 2 | — | produto | registrar as respostas e escrever `funcionalidade.md` | glm-5.3 | entregue, `sabatina.md` e `funcionalidade.md`, commit 467faaf | 0 |
| 3 | — | arquitetura | dividir em specs | claude-opus-5-6 | entregue, índice em `funcionalidade.md`, commit 7d35db0 | 0 |
| 4 | 01-dividir-conta | arquitetura | escrever `spec.md`, `plan.md` e `tarefas.md` | claude-opus-5-6 | entregue, `specs/01-dividir-conta/`, commits ad60d33 e 9e78963 | 0 |
| 5 | 01-dividir-conta | arquitetura | registrar P8 e P9 e fechar a spec | claude-opus-5-6 | entregue, `specs/01-dividir-conta/`, commit 54ab0c2 | 0 |
| 6 | 01-dividir-conta | implementação | executar `tarefas.md` | deepseek-v4.1-flash | entregue, commit 7e25276 | 0 |
| 7 | 01-dividir-conta | revisão | revisar a spec implementada | claude-opus-5-6 | relatório entregue, sem commit | 0 |
| 8 | 01-dividir-conta | implementação | acrescentar dois testes de R15 | deepseek-v4.1-flash | entregue, commit 720abbf | 0 |
| 9 | 01-dividir-conta | revisão | revisar a spec implementada | claude-opus-5-6 | aprovada em b5a8f81, relatório sem commit | 0 |
| 10 | 01-dividir-conta | implementação | abrir o PR e fechar a spec | deepseek-v4.1-flash | PR 1 aberto e spec fechada, commits c70123d e 8b6d450; interrompida antes de corrigir a descrição | 0 |
| 11 | 01-dividir-conta | implementação | corrigir a descrição do PR 1 | deepseek-v4.1-flash | entregue, descrição editada no GitHub, sem commit | 0 |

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
- 2026-12-24: aceitas todas as recomendações da divisão, D1 a D4:
  - D1: uma spec só, 01-dividir-conta.
  - D2: total e gorjeta aceitam vírgula ou ponto como separador decimal.
  - D3: separador de milhar no total, como `1.234`, é recusado com mensagem.
  - D4: total com mais de duas casas decimais é recusado com mensagem.
- 2026-12-24: aceitas as recomendações de P8 e P9:
  - P8: valores a partir de mil reais aparecem sem separador de milhar, como `R$ 1234,56`.
  - P9: total ou gorjeta com símbolo, como `R$ 100` ou `10%`, são recusados com mensagem que pede só o número.
- 2026-12-24: aceita a recomendação de P10: `R$ 100 10 3` sem aspas, que chega como quatro valores, mostra a mensagem de uso como está no plano, sem linha extra.
- 2026-12-24: retomar o trabalho depois da interrupção, sem fazer nenhum merge.
- 2026-12-24: autorizado o merge do PR 1 na `main`. Não inclui apagar branches.

## Assumidas

Recomendações do time adotadas sem resposta do usuário.

- Acrescentar dois testes de R15 antes do PR: ordem entre gorjeta e pessoas, e código de saída do comando em uma recusa — motivo: recomendação da revisão, e a constituição pede teste para toda regra; onde está: `test_dividir_conta.py`.
- Abrir o PR sem três melhorias só de teste, sugeridas pela segunda revisão, que não bloqueiam: gorjeta com mais de três casas; algarismos de outros alfabetos; teste de recusa como comando em terminal sem UTF-8 — motivo: a revisão aprovou sem elas, e cada rodada pede nova revisão; onde está: `test_dividir_conta.py`.

## Não verificado

- Windows e macOS: ninguém rodou. Para conferir, rodar `python3 -m unittest` neles.
- Entradas gigantes: um total com 5000 algarismos termina em erro do Python, e bilhões de pessoas podem esgotar a memória. Risco aceito no plano.
- Saída interrompida, como `| head -1` em lista longa: mostra um erro do Python. A spec não trata disso.
- Testes escritos antes do código: não dá para confirmar pelo histórico, porque chegaram no mesmo commit.
