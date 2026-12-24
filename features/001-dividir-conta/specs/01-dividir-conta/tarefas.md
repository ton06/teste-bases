# Tarefas da spec 01: Dividir a conta

- Plano: [plan.md](plan.md)

Formato: `- [ ] T01 [P] (R1, A1) descrição — caminho/do/arquivo`.
`[P]` marca tarefa paralelizável. Marque `[x]` ao concluir.

## Comportamento: calcular a divisão

- [x] T01 (R2, A4, A5, A6) Teste: `dividir` arredonda a gorjeta ao centavo, com meio centavo para cima — `test_dividir_conta.py`
- [x] T02 (R2) Implementação: cálculo da gorjeta em `dividir` — `dividir_conta.py`
- [x] T03 (R3, R4, A3, A7, A8) Teste: partes de `dividir` nos casos com sobra, com mais pessoas que centavos e na faixa de combinações de A8 — `test_dividir_conta.py`
- [x] T04 (R3, R4) Implementação: partes com `divmod` — `dividir_conta.py`

## Comportamento: mostrar o resultado

- [x] T05 (R1, R5, R6, A1, A2) Teste: `main` mostra a saída exata, com retorno 0 e saída de erro vazia; A1 também roda o script como comando — `test_dividir_conta.py`
- [x] T06 (R1, R5, R6) Implementação: `main`, formatação dos valores e chamada por linha de comando — `dividir_conta.py`
- [x] T07 (R6, A9) Teste: valor a partir de mil reais aparece sem separador de milhar — `test_dividir_conta.py`
- [x] T08 (R6) Implementação: ajustar a formatação, só se T07 falhar — `dividir_conta.py`

## Comportamento: ler os números

- [x] T09 (R7, R8, A10, A11, A12, A13) Teste: vírgula e ponto, uma casa decimal, gorjeta acima de 100 e com três casas — `test_dividir_conta.py`
- [x] T10 (R7, R8) Implementação: leitura do total e da gorjeta — `dividir_conta.py`

## Comportamento: recusar entrada inválida

Todo teste desta parte confere a mensagem exata na saída de erro, a saída padrão vazia e o retorno 2.

- [x] T11 (R9, R10, R15, A14, A15) Teste: totais recusados — `test_dividir_conta.py`
- [x] T12 (R9, R10, R15) Implementação: validação do total — `dividir_conta.py`
- [x] T13 (R11, R12, R15, A16, A17) Teste: gorjetas recusadas — `test_dividir_conta.py`
- [x] T14 (R11, R12, R15) Implementação: validação da gorjeta — `dividir_conta.py`
- [x] T15 (R13, R15, A18, A20) Teste: números de pessoas recusados e só o primeiro problema mostrado — `test_dividir_conta.py`
- [x] T16 (R13, R15) Implementação: validação do número de pessoas — `dividir_conta.py`
- [x] T17 (R14, R15, A19) Teste: zero, dois e quatro argumentos mostram o uso — `test_dividir_conta.py`
- [x] T18 (R14, R15) Implementação: conferir a quantidade de argumentos — `dividir_conta.py`
- [x] T19 (R9, R11, R15, A21) Teste: total `R$ 100` e gorjeta `10%` são recusados — `test_dividir_conta.py`
- [x] T20 (R9, R11) Implementação: ajustar a leitura, só se T19 falhar — `dividir_conta.py`
- [x] T23 (R12, R15) Teste: 100 / -5 / 0 mostra só a mensagem de R12, porque a gorjeta é checada antes do número de pessoas — `test_dividir_conta.py`
- [x] T24 (R15) Teste: execução como comando com entrada recusada retorna 2, mostra a mensagem na saída de erro e não escreve na saída padrão — `test_dividir_conta.py`

## Fechamento

- [x] T21 [P] (R1) Documentar o uso e remover "Ainda não há código" — `README.md`
- [ ] T22 Rodar `python3 -m unittest` e os demais portões da constituição: revisão por quem não implementou; nenhum segredo, endereço interno ou dado pessoal no git
