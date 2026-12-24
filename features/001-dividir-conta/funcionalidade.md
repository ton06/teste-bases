# Funcionalidade 001: Dividir a conta do restaurante

- Repositório canônico: teste-bases
- Status: concluída
- Criada em: 2026-12-24

## Problema

Na mesa do restaurante, dividir a conta virou conta de cabeça: somar a gorjeta por cima do total, repartir por todos e ainda lidar com centavos que não fecham. Quem faz na mão erra, apresenta partes cuja soma não bate com o total e a conferência vira discussão. Se nada for feito, a divisão continua de cabeça ou na calculadora do celular, sem garantia de que a soma das partes fecha com o total.

## Quem usa

- Pessoa em mesa de restaurante: na hora de pagar, informa o total da conta, a gorjeta em porcentagem e o número de pessoas na linha de comando, para saber quanto cada um paga sem recalcular na mão.

## Histórias de usuário

Em ordem de prioridade. O identificador `H1`, `H2`... é citado pelas specs.

- **H1** (prioridade 1): como pessoa em mesa de restaurante, quero informar o total da conta, a gorjeta em porcentagem e o número de pessoas e ver quanto cada um paga, para fechar a conta sem conta de cabeça.
- **H2** (prioridade 2): como pessoa que paga, quero que a soma das partes seja exatamente o total com gorjeta, para confiar no resultado sem conferir na mão.
- **H3** (prioridade 3): como pessoa que paga, quero ver o valor da gorjeta e o total com gorjeta junto com as partes, para conferir tudo na mesma saída.
- **H4** (prioridade 4): como pessoa que digita errado, quero uma mensagem clara quando o que informei não vale, para corrigir na hora.

## Critérios de sucesso

Mensuráveis e sem tecnologia.

- **C1**: em 100% dos casos, inclusive quando a divisão não fecha em centavos exatos, a soma das partes mostradas é exatamente igual ao total com gorjeta.
- **C2**: a diferença entre a maior e a menor parte mostradas é de no máximo 1 centavo.
- **C3**: todos os valores são mostrados no formato `R$ 33,67`: "R$", vírgula e duas casas decimais.
- **C4**: entrada fora do combinado — total igual ou menor que zero, gorjeta negativa, número de pessoas menor que 1, valor vazio — é recusada com mensagem que diz o que corrigir, em 100% dos casos.

## Fora do escopo

- Nomes das pessoas na saída: ninguém pediu; a lista numerada basta.
- Partes desiguais (quem comeu mais paga mais): funcionalidade própria, com sabatina própria.
- Histórico de contas: o uso é pontual, no momento do pagamento.
- Moedas que não o real: o pedido é em reais.

## Specs

| Spec | Repositório | Status | Depende de | Link |
| --- | --- | --- | --- | --- |
| 01-dividir-conta (H1, H2, H3, H4) | teste-bases | pronta | | [PR #1](https://github.com/ton06/teste-bases/pull/1) |

A spec 01 cobre C1 a C4 e precisa trazer por inteiro estas decisões de `sabatina.md`:

- P2: as primeiras pessoas da lista pagam 1 centavo a mais, até a soma fechar.
- P5: gorjeta sem teto, aceita a partir de zero.
- P7: gorjeta arredondada para o centavo mais próximo, com meio centavo para cima; porcentagens com casas decimais, como 12,5, são aceitas.
