import re
import sys
from fractions import Fraction

TOTAL_RE = re.compile(r"-?[0-9]+(?:[.,][0-9]{1,2})?")
GORJETA_RE = re.compile(r"-?[0-9]+(?:[.,][0-9]+)?")
PESSOAS_RE = re.compile(r"-?[0-9]+")
MSG_TOTAL_FORMATO = (
    'Total inválido: "{valor}". Digite só o número, sem separador de '
    "milhar e com até duas casas decimais, como 1234,50."
)
MSG_TOTAL_POSITIVO = 'Total inválido: "{valor}". Precisa ser maior que zero.'
MSG_GORJETA_FORMATO = (
    'Gorjeta inválida: "{valor}". Digite só o número da porcentagem, '
    "como 10 ou 12,5."
)
MSG_GORJETA_NEGATIVA = (
    'Gorjeta inválida: "{valor}". Precisa ser zero ou maior.'
)
MSG_PESSOAS = (
    'Número de pessoas inválido: "{valor}". '
    "Digite um número inteiro, de 1 em diante."
)
MSG_USO = (
    "Uso: python3 dividir_conta.py TOTAL GORJETA PESSOAS\n"
    "Exemplo: python3 dividir_conta.py 101,50 10 3"
)


def dividir(total, percentual, pessoas):
    n = percentual.numerator
    d = 100 * percentual.denominator
    gorjeta = (2 * total * n + d) // (2 * d)
    base, sobra = divmod(total + gorjeta, pessoas)
    partes = [base + 1] * sobra + [base] * (pessoas - sobra)
    return gorjeta, partes


def _formatar(centavos):
    return f"R$ {centavos // 100},{centavos % 100:02d}"


def _ler_total(texto):
    if not TOTAL_RE.fullmatch(texto):
        return None, MSG_TOTAL_FORMATO.format(valor=texto)
    centavos = Fraction(texto.replace(",", ".")) * 100
    if centavos <= 0:
        return None, MSG_TOTAL_POSITIVO.format(valor=texto)
    return int(centavos), None


def _ler_gorjeta(texto):
    if not GORJETA_RE.fullmatch(texto):
        return None, MSG_GORJETA_FORMATO.format(valor=texto)
    percentual = Fraction(texto.replace(",", "."))
    if percentual < 0:
        return None, MSG_GORJETA_NEGATIVA.format(valor=texto)
    return percentual, None


def _ler_pessoas(texto):
    if not PESSOAS_RE.fullmatch(texto):
        return None, MSG_PESSOAS.format(valor=texto)
    pessoas = int(texto)
    if pessoas < 1:
        return None, MSG_PESSOAS.format(valor=texto)
    return pessoas, None


def main(argv):
    if len(argv) != 3:
        print(MSG_USO, file=sys.stderr)
        return 2
    total, erro = _ler_total(argv[0])
    if erro:
        print(erro, file=sys.stderr)
        return 2
    percentual, erro = _ler_gorjeta(argv[1])
    if erro:
        print(erro, file=sys.stderr)
        return 2
    pessoas, erro = _ler_pessoas(argv[2])
    if erro:
        print(erro, file=sys.stderr)
        return 2
    gorjeta, partes = dividir(total, percentual, pessoas)
    for numero, parte in enumerate(partes, 1):
        print(f"{numero}. {_formatar(parte)}")
    print(f"Gorjeta: {_formatar(gorjeta)}")
    print(f"Total com gorjeta: {_formatar(total + gorjeta)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
