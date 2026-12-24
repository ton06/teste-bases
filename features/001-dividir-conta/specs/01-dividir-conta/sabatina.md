# Sabatina: spec 01-dividir-conta

- Data de início: 2026-12-24
- Status: concluída
- Data de conclusão: 2026-12-24

A numeração continua a de [sabatina.md da funcionalidade](../../sabatina.md) (P1 a P7), para que cada `P` identifique uma única pergunta.

## Decisões

Respondidas "Sim" pelo usuário em 2026-12-24, junto com a divisão em specs:

- D1: uma spec só, 01-dividir-conta.
- D2: total e gorjeta aceitam vírgula ou ponto como separador decimal (101,50 ou 101.50).
- D3: separador de milhar no total, como 1.234, é recusado com mensagem; o usuário digita 1234.
- D4: total com mais de duas casas decimais, como 101,505, é recusado com mensagem, sem arredondar.

Respondidas na rodada 1:

- P8: valores a partir de mil reais aparecem sem separador de milhar, como `R$ 1234,56`.
- P9: total ou gorjeta com símbolo, como `R$ 100` ou `10%`, são recusados com mensagem que pede só o número.

## Rodada 1

❓ **P8** - **Milhar na saída**: valores a partir de mil reais aparecem sem separador de milhar? P4 fixou "R$", vírgula e duas casas, mas não falou de milhar.

Opções:

- a) sem separador: `R$ 1234,56`;
- b) com ponto: `R$ 1.234,56`.

➡ Recomendação: a. Segue P4 ao pé da letra e combina com D3: o valor mostrado pode ser digitado de volta. A opção b é mais fácil de ler em contas altas, mas mostra um formato que a própria ferramenta recusa.

**Resposta:** "Siga com as recomendações", em 2026-12-24 — aceita a recomendação, opção (a).

---

❓ **P9** - **Símbolos na entrada**: total ou gorjeta digitados com símbolo, como `R$ 100` ou `10%`, são recusados com mensagem?

Opções:

- a) recusar, com mensagem que pede só o número;
- b) aceitar, ignorando `R$` e `%`.

➡ Recomendação: a. Uma única forma de digitar, e a mensagem mostra como corrigir. A opção b poupa uma tentativa a quem digita `10%`, mas acrescenta regras de leitura que ninguém pediu.

**Resposta:** "Siga com as recomendações", em 2026-12-24 — aceita a recomendação, opção (a).

---

Encerrada em 2026-12-24: o usuário aceitou as duas recomendações da rodada. As decisões vão para `spec.md`.
