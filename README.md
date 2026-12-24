# teste-bases

Projeto de teste do time de agentes do [apm-base](https://github.com/ton06/apm-base).

O produto é uma ferramenta de linha de comando, em Python, para dividir a conta do restaurante entre amigos.

## Usar

Informe, nesta ordem, o total da conta sem gorjeta, a gorjeta em porcentagem e o número de pessoas:

```bash
python3 dividir_conta.py 101,50 10 3
```

A saída mostra a lista numerada das partes, o valor da gorjeta e o total com gorjeta. Total e gorjeta aceitam vírgula ou ponto como separador decimal.

## Preparar os agentes

Os arquivos dos agentes não ficam no git. Depois de clonar, com o `apm` instalado, rode na raiz:

```bash
apm install && apm compile && apm install
```

Sem o `apm` na máquina, instale-o em um ambiente próprio e use `~/.local/apm/bin/apm` no lugar de `apm`:

```bash
python3 -m venv ~/.local/apm && ~/.local/apm/bin/pip install apm-cli
```

## Testes

```bash
python3 -m unittest
```
