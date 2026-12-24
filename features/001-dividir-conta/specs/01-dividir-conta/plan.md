# Plano da spec 01: Dividir a conta

- Spec: [spec.md](spec.md)
- Data: 2026-12-24

## Resumo

Um script de um arquivo, `dividir_conta.py`, na raiz. Uma função pura faz a conta em centavos inteiros; `main` lê os três valores, mostra o resultado ou a mensagem de erro. Cabe em um PR: um arquivo de código, um de teste e o README.

Chamada, com total, gorjeta e pessoas nesta ordem:

```bash
python3 dividir_conta.py 101,50 10 3
```

## Contexto técnico

- Linguagem e versão: Python 3.12 ou mais novo
- Frameworks e bibliotecas relevantes: só a biblioteca padrão (`re`, `sys`, `fractions`)
- Armazenamento: nenhum
- Testes: `unittest`, em `test_dividir_conta.py` na raiz, onde `python3 -m unittest` os descobre sem configuração
- Código existente: nenhum para reaproveitar

## Checagem da constituição

| Princípio | Situação |
| --- | --- |
| 1. Só a biblioteca padrão | atende |
| 2. Dinheiro é inteiro | atende: total, gorjeta e partes são `int` em centavos; `Fraction` guarda só a porcentagem, que não é dinheiro; não há `float` |
| 3. Regra nova chega com teste | atende: em `tarefas.md`, cada teste vem antes do código |

## Interface

- `dividir(total, percentual, pessoas) -> (gorjeta, partes)`: `total`, `gorjeta` e cada item de `partes` em centavos (`int`); `percentual` é `Fraction`. Supõe valores já validados.
- `main(argv) -> int`: recebe os argumentos sem o nome do script. Sucesso: divisão na saída padrão e retorno 0. Recusa: mensagem só na saída de erro e retorno 2.

Leitura dos valores e formatação são funções internas, testadas por `main`.

## Decisões

- **Argumentos posicionais lidos de `sys.argv`**: três valores obrigatórios, em ordem fixa. Alternativa descartada: `argparse`, porque, testado no Python 3.12, ele toma `-5,5` por uma opção e responde `the following arguments are required`, em inglês, em vez da mensagem de R12. Contornar isso custaria mais código que contar três argumentos.
- **Posicionais, não opções nomeadas** (`--total 100 --gorjeta 10`): alternativa descartada porque alonga a digitação na mesa. O custo é decorar a ordem; a mensagem de uso (R14) a mostra.
- **Gorjeta com conta inteira**: com `n = percentual.numerator` e `d = 100 * percentual.denominator`, a gorjeta é `(2 * total * n + d) // (2 * d)`, que arredonda meio centavo para cima. Alternativas descartadas: `round()`, que arredonda o meio para o par; `Decimal`, cujo contexto padrão corta em 28 dígitos e poria dinheiro fora de inteiro.
- **Partes com `divmod`**: `base, sobra = divmod(total + gorjeta, pessoas)`; as `sobra` primeiras partes valem `base + 1`.
- **Validar o texto antes de converter**: `re.fullmatch` com `[0-9]`, sinal de menos opcional e o separador; o total aceita uma ou duas casas. Alternativa descartada: converter e conferir se há centavos inteiros, porque `1.000` viraria R$ 1,00 e `101,500` passaria, contra D3 e D4. Não usar `\d`, que aceita algarismos de outros alfabetos.
- **Converter o total pelo número inteiro, não por partes**: trocar vírgula por ponto e usar `Fraction(texto) * 100`, que já é inteiro após a validação, e guardar como `int`. Somar reais e centavos em separado perderia o sinal de `-0,50`, que viraria R$ 0,50.
- **Formato antes da faixa**: cada valor passa primeiro pela checagem de formato e depois pela de faixa, na ordem total, gorjeta, pessoas (R15).
- **Um arquivo só**: alternativa descartada: pacote com módulos de cálculo, leitura e saída, porque não há segundo chamador que justifique a separação.

Mensagem de uso (R14), na saída de erro:

```text
Uso: python3 dividir_conta.py TOTAL GORJETA PESSOAS
Exemplo: python3 dividir_conta.py 101,50 10 3
```

## Arquivos

- `dividir_conta.py`: criar, com `dividir`, `main` e a chamada por linha de comando
- `test_dividir_conta.py`: criar, com os testes de A1 a A21
- `README.md`: alterar, com a forma de usar e sem a frase "Ainda não há código"

## Contratos

Nenhum: a spec não consome nem expõe interface para outro repositório.

## Riscos

- P8 e P9 sem resposta: afetam só a formatação do milhar e a leitura de símbolos. As tarefas que dependem delas estão marcadas; as demais podem seguir.
- Entrada absurda: um número de pessoas na casa dos bilhões pode esgotar a memória, e números com mais de 4300 algarismos param com erro do Python. Aceito sem limite, porque o usuário não pediu teto e o caso não ocorre em uma mesa de restaurante.
- No terminal, `R$ 100` sem aspas chega como dois argumentos e cai na mensagem de uso, não na de R9. O teste de A21 passa o valor como um argumento só.
