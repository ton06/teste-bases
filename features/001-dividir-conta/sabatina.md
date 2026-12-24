# Sabatina: dividir a conta do restaurante

- Data de início: 2026-12-24
- Status: concluída
- Data de conclusão: 2026-12-24

## Decisões

- P1: o total informado não inclui a gorjeta; a ferramenta soma a gorjeta por cima e divide o resultado.
- P2: quando a divisão não fecha em centavos exatos, as primeiras pessoas da lista pagam 1 centavo a mais, até a soma fechar.
- P3: a saída mostra a parte de cada pessoa em lista numerada, o valor da gorjeta e o total com gorjeta.
- P4: os valores são exibidos no formato `R$ 33,67`: "R$", vírgula e duas casas decimais.
- P5: gorjeta sem teto, aceita a partir de zero; entra como entrada inválida: total igual ou menor que zero, gorjeta negativa, menos de 1 pessoa.
- P6: ficam fora desta versão: nomes das pessoas na saída, partes desiguais, histórico de contas e moedas que não o real.
- P7: a gorjeta é arredondada para o centavo mais próximo, com meio centavo para cima; porcentagens com casas decimais, como 12,5, são aceitas.

## Rodada 1

❓ **P1** - **O que significa o total informado**: o valor que você informa é o da conta antes da gorjeta, com a porcentagem aplicada por cima dele? Ou o total já vem com a gorjeta embutida, e a porcentagem serve só para separar o quanto foi de gorjeta?

Opções:

- a) total sem gorjeta: a ferramenta soma a gorjeta por cima e divide o resultado;
- b) total já com gorjeta: a porcentagem apenas separa os valores para exibição.

➡ Recomendação: a. "Informo o total, a gorjeta em porcentagem e o número de pessoas" lê naturalmente como gorjeta acrescentada por cima do valor da conta; se ela já estivesse embutida, a porcentagem seria redundante para o cálculo.

**Resposta:** Sim, em 2026-12-24 — aceita a recomendação, opção (a).

---

❓ **P2** - **Centavos que sobram**: quando a divisão não fecha em centavos exatos, quem paga o centavo a mais? Exemplo: total com gorjeta de R$ 101,00 para 3 pessoas dá R$ 33,67, R$ 33,67 e R$ 33,66.

Opções:

- a) as primeiras pessoas da lista pagam 1¢ a mais, até a soma fechar exata;
- b) a última pessoa da lista paga toda a sobra sozinha;
- c) outra regra que você definir.

➡ Recomendação: a. Espalha a diferença no menor número de pessoas, sempre a mesma regra, e a lista fica previsível.

**Resposta:** Sim, em 2026-12-24 — aceita a recomendação, opção (a).

---

❓ **P3** - **O que a saída mostra**: além da parte de cada um, mostro também o valor da gorjeta e o total com gorjeta?

Opções:

- a) só a parte de cada pessoa;
- b) parte de cada pessoa em lista numerada, valor da gorjeta e total com gorjeta.

➡ Recomendação: b. O pedido inclui conferir que a soma das partes fecha; ver gorjeta e total com gorjeta permite a conferência na mesma saída. A lista numerada vale também quando todos pagam igual, para existir um único comportamento.

**Resposta:** Sim, em 2026-12-24 — aceita a recomendação, opção (b).

---

❓ **P4** - **Formato dos valores**: como mostro dinheiro na saída?

Opções:

- a) reais com "R$" e vírgula, duas casas decimais: R$ 33,67;
- b) reais com ponto decimal: 33.67;
- c) só centavos, sem formatação: 3367.

➡ Recomendação: a. Em português, "R$" e vírgula evitam leitura errada de valor; duas casas cobrem centavos.

**Resposta:** Sim, em 2026-12-24 — aceita a recomendação, opção (a).

---

❓ **P5** - **Teto da gorjeta**: aceito qualquer porcentagem de gorjeta maior ou igual a zero, inclusive acima de 100%, ou rejeito valores acima de um teto por parecerem erro de digitação?

Opções:

- a) sem teto: qualquer gorjeta maior ou igual a zero é aceita;
- b) rejeitar acima de 100%;
- c) outro teto que você definir.

➡ Recomendação: a. A ferramenta não julga a gorjeta, e um erro de digitação aparece no total com gorjeta exibido. Negativos e vazios seguem como entrada inválida: total maior que zero, gorjeta maior ou igual a zero, número de pessoas maior ou igual a 1.

**Resposta:** Sim, em 2026-12-24 — aceita a recomendação, opção (a).

---

❓ **P6** - **O que fica de fora**: confirmo que ficam de fora desta versão: nomes das pessoas na saída, partes desiguais (quem comeu mais paga mais), histórico de contas e moedas que não o real?

Opções:

- a) tudo isso fica fora: partes sempre iguais, sempre em reais;
- b) algo entra: dizer o quê.

➡ Recomendação: a. O pedido é a divisão igual de uma conta em reais; o resto vira funcionalidade própria, com sabatina própria.

**Resposta:** Sim, em 2026-12-24 — aceita a recomendação, opção (a).

---

❓ **P7** - **Arredondamento da gorjeta**: como arredondar a gorjeta quando ela não dá centavos exatos? Exemplo: 12,5% de R$ 33,33 dá R$ 4,16625.

_Pergunta acrescentada pela condução antes das respostas da rodada 1._

Opções:

- a) para o centavo mais próximo, com meio centavo para cima (R$ 4,17), aceitando porcentagens como 12,5;
- b) sempre para baixo (R$ 4,16), também aceitando porcentagens como 12,5;
- c) só porcentagens inteiras, definindo também o arredondamento.

➡ Recomendação: a. É o arredondamento usual de dinheiro em reais e a sobra máxima é de meio centavo por conta, não penalizando nem garçom nem cliente; porcentagens com casas decimais existem (12,5%) e proibi-las criaria uma regra a mais para o usuário decorar.

**Resposta:** Sim, em 2026-12-24 — aceita a recomendação, opção (a).

---

Encerrada em 2026-12-24: o usuário aceitou todas as recomendações da rodada e não restou pergunta em aberto. As decisões vão para `funcionalidade.md`.
