# Spec 01: Dividir a conta

- Funcionalidade: [001-dividir-conta](../../funcionalidade.md)
- Repositório: teste-bases
- Histórias cobertas: H1, H2, H3, H4
- Criada em: 2026-12-24

## Objetivo

A pessoa informa o total da conta, a gorjeta em porcentagem e o número de pessoas e vê quanto cada uma paga, com a soma das partes igual ao total com gorjeta. Se digitar algo que não vale, vê o que corrigir.

## Decisões do usuário

Valem P1 a P7 de [sabatina.md da funcionalidade](../../sabatina.md) e estas, respondidas em 2026-12-24:

- **D1**: uma spec só, 01-dividir-conta.
- **D2**: total e gorjeta aceitam vírgula ou ponto como separador decimal (101,50 ou 101.50).
- **D3**: separador de milhar no total, como 1.234, é recusado com mensagem; o usuário digita 1234.
- **D4**: total com mais de duas casas decimais, como 101,505, é recusado com mensagem, sem arredondar.
- **P8**: valores a partir de mil reais aparecem sem separador de milhar, como `R$ 1234,56`.
- **P9**: total ou gorjeta com símbolo, como `R$ 100` ou `10%`, são recusados com mensagem que pede só o número.

P8 e P9 estão em [sabatina.md desta spec](sabatina.md).

## Requisitos

### Cálculo

- **R1**: o sistema deve receber três valores, nesta ordem: total da conta sem gorjeta, gorjeta em porcentagem e número de pessoas.
- **R2**: o sistema deve calcular a gorjeta sobre o total informado e arredondá-la para o centavo mais próximo, com meio centavo para cima.
- **R3**: o sistema deve dividir o total com gorjeta em uma parte por pessoa, com soma exatamente igual ao total com gorjeta e diferença de no máximo 1 centavo entre a maior e a menor parte.
- **R4**: quando a divisão não fecha em centavos exatos, o sistema deve atribuir as partes 1 centavo maiores às primeiras pessoas da lista.

### Saída

- **R5**: o sistema deve mostrar, nesta ordem, a lista das partes numerada a partir de 1, o valor da gorjeta e o total com gorjeta, inclusive quando as partes são iguais ou a gorjeta é zero.
- **R6**: o sistema deve mostrar todo valor com "R$", espaço, vírgula, duas casas decimais e sem separador de milhar, como `R$ 33,67` e `R$ 1234,56`.

### Entrada

- **R7**: o sistema deve aceitar vírgula ou ponto como separador decimal no total e na gorjeta, com o mesmo resultado.
- **R8**: o sistema deve aceitar gorjeta a partir de zero, sem teto e com qualquer quantidade de casas decimais.
- **R9**: o sistema deve recusar total que não seja um número escrito só com algarismos e, se houver centavos, um separador seguido de uma ou duas casas. Isso inclui valor vazio, separador de milhar, mais de duas casas e símbolos, como `R$ 100`.
- **R10**: o sistema deve recusar total igual ou menor que zero.
- **R11**: o sistema deve recusar gorjeta vazia ou que não seja um número escrito só com algarismos e, se houver casas decimais, um separador. Isso inclui símbolos, como `10%`.
- **R12**: o sistema deve recusar gorjeta negativa.
- **R13**: o sistema deve recusar número de pessoas vazio, não inteiro ou menor que 1.
- **R14**: quando a quantidade de valores informados não é três, o sistema deve mostrar como usar a ferramenta, com um exemplo.
- **R15**: ao recusar uma entrada, o sistema deve mostrar a mensagem da tabela abaixo, não mostrar nenhuma divisão e terminar sinalizando erro. Se houver mais de um problema, mostra o primeiro, na ordem total, gorjeta, pessoas.

### Mensagens

`<valor>` é o que a pessoa digitou.

| Situação | Mensagem |
| --- | --- |
| R9 | `Total inválido: "<valor>". Digite só o número, sem separador de milhar e com até duas casas decimais, como 1234,50.` |
| R10 | `Total inválido: "<valor>". Precisa ser maior que zero.` |
| R11 | `Gorjeta inválida: "<valor>". Digite só o número da porcentagem, como 10 ou 12,5.` |
| R12 | `Gorjeta inválida: "<valor>". Precisa ser zero ou maior.` |
| R13 | `Número de pessoas inválido: "<valor>". Digite um número inteiro, de 1 em diante.` |

## Cenários de aceite

Cada entrada aparece como total / gorjeta / pessoas.

### Cálculo e saída

- **A1** (R1, R3, R4, R5, R6): Dado 100 / 1 / 3, quando a pessoa pede a divisão, então a saída é exatamente:

  ```text
  1. R$ 33,67
  2. R$ 33,67
  3. R$ 33,66
  Gorjeta: R$ 1,00
  Total com gorjeta: R$ 101,00
  ```

- **A2** (R3, R5, R8): Dado 100 / 0 / 4, quando pede a divisão, então vê quatro partes numeradas de R$ 25,00, gorjeta R$ 0,00 e total com gorjeta R$ 100,00.
- **A3** (R4): Dado 100 / 0 / 3, quando pede a divisão, então as partes são R$ 33,34, R$ 33,33 e R$ 33,33, nessa ordem.
- **A4** (R2, R8): Dado 33,33 / 12,5 / 2, quando pede a divisão, então a gorjeta é R$ 4,17, o total com gorjeta é R$ 37,50 e cada parte é R$ 18,75.
- **A5** (R2, meio centavo): Dado 0,05 / 10 / 1, quando pede a divisão, então a gorjeta é R$ 0,01 e o total com gorjeta é R$ 0,06.
- **A6** (R2, abaixo de meio centavo): Dado 0,04 / 10 / 1, quando pede a divisão, então a gorjeta é R$ 0,00 e o total com gorjeta é R$ 0,04.
- **A7** (R3, R4, mais pessoas que centavos): Dado 0,02 / 0 / 3, quando pede a divisão, então as partes são R$ 0,01, R$ 0,01 e R$ 0,00.
- **A8** (R3, R4): Dado uma faixa de totais, gorjetas e números de pessoas, com e sem sobra de centavos, quando cada combinação é dividida, então há uma parte por pessoa, a soma é igual ao total com gorjeta, a diferença entre a maior e a menor é de no máximo 1 centavo e nenhuma parte é maior que a anterior.
- **A9** (R6): Dado 1234,56 / 0 / 1, quando pede a divisão, então a parte aparece como `R$ 1234,56`.

### Entrada aceita

- **A10** (R7): Dado 101,50 / 12,5 / 2 e 101.50 / 12.5 / 2, quando pede cada divisão, então as duas saídas são idênticas.
- **A11** (R7): Dado 101,5 / 10 / 2, quando pede a divisão, então o total é lido como R$ 101,50: gorjeta R$ 10,15, total com gorjeta R$ 111,65 e partes R$ 55,83 e R$ 55,82.
- **A12** (R8): Dado 100 / 150 / 2, quando pede a divisão, então a gorjeta é R$ 150,00 e cada parte é R$ 125,00.
- **A13** (R8): Dado 100 / 1.234 / 1, quando pede a divisão, então a gorjeta é lida como 1,234% e vale R$ 1,23.

### Entrada recusada

Em todos, a pessoa vê a mensagem da situação, nenhuma divisão aparece e a execução sinaliza erro (R15).

- **A14** (R9, R15): Dado gorjeta 10, 3 pessoas e cada um destes totais: vazio, `abc`, `1.234`, `1.000`, `1.234,56`, `101,505`, `101,500`, `100,` e `,50`, quando pede a divisão, então vê a mensagem de R9 com o valor digitado.
- **A15** (R10, R15): Dado gorjeta 10, 3 pessoas e cada um destes totais: `0`, `0,00`, `-5` e `-0,50`, quando pede a divisão, então vê a mensagem de R10.
- **A16** (R11, R15): Dado total 100, 3 pessoas e cada uma destas gorjetas: vazia, `abc` e `1,2,3`, quando pede a divisão, então vê a mensagem de R11.
- **A17** (R12, R15): Dado total 100, 3 pessoas e cada uma destas gorjetas: `-5` e `-5,5`, quando pede a divisão, então vê a mensagem de R12.
- **A18** (R13, R15): Dado total 100, gorjeta 10 e cada um destes números de pessoas: vazio, `abc`, `0`, `-1`, `2,5` e `3,0`, quando pede a divisão, então vê a mensagem de R13.
- **A19** (R14, R15): Dado nenhum valor, dois valores ou quatro valores, quando chama a ferramenta, então vê como usar, com um exemplo.
- **A20** (R15): Dado `abc` / -5 / 0, quando pede a divisão, então vê só a mensagem de R9.
- **A21** (R9, R11, R15): Dado o total `R$ 100` ou a gorjeta `10%`, com os outros valores válidos, quando pede a divisão, então vê a mensagem de R9 ou de R11, respectivamente.

## Dependências externas

Nenhuma.

## Fora do escopo desta spec

- Nomes das pessoas, partes desiguais, histórico de contas e outras moedas (P6).
- Perguntar os valores um a um: ninguém pediu; os três entram na chamada.
