import contextlib
import io
import subprocess
import sys
import unittest
from fractions import Fraction
from pathlib import Path

from dividir_conta import dividir, main


class TestDividirGorjeta(unittest.TestCase):
    def test_arredonda_gorjeta_para_o_centavo_mais_proximo(self):
        gorjeta, _ = dividir(3333, Fraction("12.5"), 2)
        self.assertEqual(gorjeta, 417)

    def test_meio_centavo_arredonda_para_cima(self):
        gorjeta, _ = dividir(5, Fraction(10), 1)
        self.assertEqual(gorjeta, 1)

    def test_abaixo_de_meio_centavo_arredonda_para_baixo(self):
        gorjeta, _ = dividir(4, Fraction(10), 1)
        self.assertEqual(gorjeta, 0)


class TestDividirPartes(unittest.TestCase):
    def test_sobra_de_um_centavo_vai_para_as_primeiras_pessoas(self):
        gorjeta, partes = dividir(10000, Fraction(0), 3)
        self.assertEqual(gorjeta, 0)
        self.assertEqual(partes, [3334, 3333, 3333])

    def test_mais_pessoas_que_centavos(self):
        gorjeta, partes = dividir(2, Fraction(0), 3)
        self.assertEqual(gorjeta, 0)
        self.assertEqual(partes, [1, 1, 0])

    def test_invariantes_em_varias_combinacoes(self):
        percentuais = [Fraction(0), Fraction(10), Fraction("12.5"), Fraction(150)]
        for total in [1, 2, 5, 100, 3333, 10000, 123456]:
            for percentual in percentuais:
                for pessoas in [1, 2, 3, 7, 100]:
                    with self.subTest(
                        total=total, percentual=percentual, pessoas=pessoas
                    ):
                        gorjeta, partes = dividir(total, percentual, pessoas)
                        self.assertEqual(len(partes), pessoas)
                        self.assertEqual(sum(partes), total + gorjeta)
                        self.assertLessEqual(max(partes) - min(partes), 1)
                        self.assertEqual(partes, sorted(partes, reverse=True))


def rodar(argv):
    saida = io.StringIO()
    erro = io.StringIO()
    with contextlib.redirect_stdout(saida), contextlib.redirect_stderr(erro):
        codigo = main(argv)
    return codigo, saida.getvalue(), erro.getvalue()


class TestSaida(unittest.TestCase):
    def test_a1_partes_com_sobra(self):
        codigo, saida, erro = rodar(["100", "1", "3"])
        self.assertEqual(codigo, 0)
        self.assertEqual(erro, "")
        self.assertEqual(
            saida,
            "1. R$ 33,67\n"
            "2. R$ 33,67\n"
            "3. R$ 33,66\n"
            "Gorjeta: R$ 1,00\n"
            "Total com gorjeta: R$ 101,00\n",
        )

    def test_a2_partes_iguais_e_gorjeta_zero(self):
        codigo, saida, erro = rodar(["100", "0", "4"])
        self.assertEqual(codigo, 0)
        self.assertEqual(erro, "")
        self.assertEqual(
            saida,
            "1. R$ 25,00\n"
            "2. R$ 25,00\n"
            "3. R$ 25,00\n"
            "4. R$ 25,00\n"
            "Gorjeta: R$ 0,00\n"
            "Total com gorjeta: R$ 100,00\n",
        )

    def test_a9_valor_a_partir_de_mil_sem_separador_de_milhar(self):
        codigo, saida, erro = rodar(["1234,56", "0", "1"])
        self.assertEqual(codigo, 0)
        self.assertEqual(erro, "")
        self.assertEqual(
            saida,
            "1. R$ 1234,56\n"
            "Gorjeta: R$ 0,00\n"
            "Total com gorjeta: R$ 1234,56\n",
        )

    def test_a1_como_comando(self):
        script = Path(__file__).with_name("dividir_conta.py")
        resultado = subprocess.run(
            [sys.executable, str(script), "100", "1", "3"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(resultado.returncode, 0)
        self.assertEqual(resultado.stderr, "")
        self.assertEqual(
            resultado.stdout,
            "1. R$ 33,67\n"
            "2. R$ 33,67\n"
            "3. R$ 33,66\n"
            "Gorjeta: R$ 1,00\n"
            "Total com gorjeta: R$ 101,00\n",
        )


class TestLeituraAceita(unittest.TestCase):
    def test_a10_virgula_e_ponto_dao_a_mesma_saida(self):
        _, saida_virgula, _ = rodar(["101,50", "12,5", "2"])
        _, saida_ponto, _ = rodar(["101.50", "12.5", "2"])
        self.assertEqual(saida_virgula, saida_ponto)

    def test_a11_uma_casa_decimal_no_total(self):
        codigo, saida, erro = rodar(["101,5", "10", "2"])
        self.assertEqual(codigo, 0)
        self.assertEqual(erro, "")
        self.assertEqual(
            saida,
            "1. R$ 55,83\n"
            "2. R$ 55,82\n"
            "Gorjeta: R$ 10,15\n"
            "Total com gorjeta: R$ 111,65\n",
        )

    def test_a12_gorjeta_acima_de_cem(self):
        codigo, saida, erro = rodar(["100", "150", "2"])
        self.assertEqual(codigo, 0)
        self.assertEqual(erro, "")
        self.assertEqual(
            saida,
            "1. R$ 125,00\n"
            "2. R$ 125,00\n"
            "Gorjeta: R$ 150,00\n"
            "Total com gorjeta: R$ 250,00\n",
        )

    def test_a13_gorjeta_com_tres_casas(self):
        codigo, saida, erro = rodar(["100", "1.234", "1"])
        self.assertEqual(codigo, 0)
        self.assertEqual(erro, "")
        self.assertEqual(
            saida,
            "1. R$ 101,23\n"
            "Gorjeta: R$ 1,23\n"
            "Total com gorjeta: R$ 101,23\n",
        )


MSG_TOTAL_FORMATO = (
    'Total inválido: "{valor}". Digite só o número, sem separador de '
    "milhar e com até duas casas decimais, como 1234,50.\n"
)
MSG_TOTAL_POSITIVO = 'Total inválido: "{valor}". Precisa ser maior que zero.\n'


class TestRecusaTotal(unittest.TestCase):
    def assert_recusa(self, argv, mensagem):
        codigo, saida, erro = rodar(argv)
        self.assertEqual(codigo, 2)
        self.assertEqual(saida, "")
        self.assertEqual(erro, mensagem)

    def test_a14_totais_com_formato_invalido(self):
        for valor in [
            "",
            "abc",
            "1.234",
            "1.000",
            "1.234,56",
            "101,505",
            "101,500",
            "100,",
            ",50",
        ]:
            with self.subTest(valor=valor):
                self.assert_recusa(
                    [valor, "10", "3"],
                    MSG_TOTAL_FORMATO.format(valor=valor),
                )

    def test_a15_totais_zero_ou_negativos(self):
        for valor in ["0", "0,00", "-5", "-0,50"]:
            with self.subTest(valor=valor):
                self.assert_recusa(
                    [valor, "10", "3"],
                    MSG_TOTAL_POSITIVO.format(valor=valor),
                )


MSG_GORJETA_FORMATO = (
    'Gorjeta inválida: "{valor}". Digite só o número da porcentagem, '
    "como 10 ou 12,5.\n"
)
MSG_GORJETA_NEGATIVA = (
    'Gorjeta inválida: "{valor}". Precisa ser zero ou maior.\n'
)


class TestRecusaGorjeta(unittest.TestCase):
    def assert_recusa(self, argv, mensagem):
        codigo, saida, erro = rodar(argv)
        self.assertEqual(codigo, 2)
        self.assertEqual(saida, "")
        self.assertEqual(erro, mensagem)

    def test_a16_gorjetas_com_formato_invalido(self):
        for valor in ["", "abc", "1,2,3"]:
            with self.subTest(valor=valor):
                self.assert_recusa(
                    ["100", valor, "3"],
                    MSG_GORJETA_FORMATO.format(valor=valor),
                )

    def test_a17_gorjetas_negativas(self):
        for valor in ["-5", "-5,5"]:
            with self.subTest(valor=valor):
                self.assert_recusa(
                    ["100", valor, "3"],
                    MSG_GORJETA_NEGATIVA.format(valor=valor),
                )

    def test_r15_gorjeta_checada_antes_do_numero_de_pessoas(self):
        self.assert_recusa(
            ["100", "-5", "0"],
            MSG_GORJETA_NEGATIVA.format(valor="-5"),
        )

    def test_r15_entrada_recusada_como_comando(self):
        script = Path(__file__).with_name("dividir_conta.py")
        resultado = subprocess.run(
            [sys.executable, str(script), "100", "-5", "0"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(resultado.returncode, 2)
        self.assertEqual(resultado.stdout, "")
        self.assertEqual(
            resultado.stderr,
            MSG_GORJETA_NEGATIVA.format(valor="-5"),
        )


MSG_PESSOAS = (
    'Número de pessoas inválido: "{valor}". '
    "Digite um número inteiro, de 1 em diante.\n"
)


class TestRecusaPessoas(unittest.TestCase):
    def assert_recusa(self, argv, mensagem):
        codigo, saida, erro = rodar(argv)
        self.assertEqual(codigo, 2)
        self.assertEqual(saida, "")
        self.assertEqual(erro, mensagem)

    def test_a18_numeros_de_pessoas_invalidos(self):
        for valor in ["", "abc", "0", "-1", "2,5", "3,0"]:
            with self.subTest(valor=valor):
                self.assert_recusa(
                    ["100", "10", valor],
                    MSG_PESSOAS.format(valor=valor),
                )

    def test_a20_mostra_so_o_primeiro_problema(self):
        self.assert_recusa(
            ["abc", "-5", "0"],
            MSG_TOTAL_FORMATO.format(valor="abc"),
        )


MSG_USO = (
    "Uso: python3 dividir_conta.py TOTAL GORJETA PESSOAS\n"
    "Exemplo: python3 dividir_conta.py 101,50 10 3\n"
)


class TestUso(unittest.TestCase):
    def test_a19_quantidade_errada_de_argumentos_mostra_o_uso(self):
        for argv in [
            [],
            ["100"],
            ["100", "10"],
            ["100", "10", "3", "5"],
            ["R$", "100", "10", "3"],
        ]:
            with self.subTest(argv=argv):
                codigo, saida, erro = rodar(argv)
                self.assertEqual(codigo, 2)
                self.assertEqual(saida, "")
                self.assertEqual(erro, MSG_USO)


class TestRecusaSimbolo(unittest.TestCase):
    def test_a21_total_com_simbolo(self):
        codigo, saida, erro = rodar(["R$ 100", "10", "3"])
        self.assertEqual(codigo, 2)
        self.assertEqual(saida, "")
        self.assertEqual(
            erro,
            MSG_TOTAL_FORMATO.format(valor="R$ 100"),
        )

    def test_a21_gorjeta_com_simbolo(self):
        codigo, saida, erro = rodar(["100", "10%", "3"])
        self.assertEqual(codigo, 2)
        self.assertEqual(saida, "")
        self.assertEqual(
            erro,
            MSG_GORJETA_FORMATO.format(valor="10%"),
        )


if __name__ == "__main__":
    unittest.main()
