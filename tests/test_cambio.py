"""§4.4 — forma do arquivo de câmbio; plan DT-016 (taxa vigente) e DT-003
(valor em reais, único arredondamento)."""

import copy
import unittest
from datetime import date
from decimal import Decimal
from typing import Any, Dict

from reembolso import cambio, mensagens
from reembolso.cambio import Cambio, TaxaUsada
from reembolso.leitura import Ilegivel, NumeroLido, ler_arquivo, ler_texto
from reembolso.modelo import ProblemaArquivo
from tests.apoio import AUSENTE, RAIZ, ler_json, numero

CAMBIO = RAIZ / "exemplos" / "envelope" / "cambio.json"

_BASE: Dict[str, Any] = {
    "taxas": {
        "2026-07-13": {"USD": numero("5.42"), "EUR": numero("5.91")},
        "2026-07-14": {"USD": numero("5.44")},
    },
}


def base() -> Dict[str, Any]:
    return copy.deepcopy(_BASE)


def validar(dados: Dict[str, Any]) -> Any:
    return cambio.validar(ler_json(dados))


def problema(lugar: str, molde: str) -> ProblemaArquivo:
    return ProblemaArquivo(mensagens.PROBLEMA_NO_ARQUIVO.format(
        lugar=lugar, problema=molde))


def padrao() -> Cambio:
    lido = cambio.validar(ler_arquivo(str(CAMBIO)))
    assert isinstance(lido, Cambio), lido
    return lido


class TestSecao44Cambio(unittest.TestCase):
    def test_secao44_cambio_valido(self) -> None:
        lido = padrao()
        self.assertEqual(list(lido.taxas), ["USD", "EUR"])
        dias = [13, 14, 15, 16, 17, 20, 21, 22, 23, 24, 27, 28]
        self.assertEqual([d for d, _ in lido.taxas["USD"]],
                         [date(2026, 7, d) for d in dias])
        self.assertEqual(lido.taxas["USD"][0],
                         (date(2026, 7, 13), NumeroLido("5.42")))
        self.assertEqual(lido.taxas["EUR"][3],
                         (date(2026, 7, 16), NumeroLido("5.90")))  # como escrito
        self.assertEqual(lido.taxas["EUR"][-1],
                         (date(2026, 7, 28), NumeroLido("6.02")))

    def test_secao44_cambio_ilegivel(self) -> None:
        ilegivel = ProblemaArquivo(mensagens.PROBLEMA_ARQUIVO_ILEGIVEL)
        for documento in (
            Ilegivel(),
            ler_arquivo(str(RAIZ / "nao-existe.json")),
            ler_texto("USD 5,42"),
            ler_texto('{"taxas": {"2026-07-13": {"USD": Infinity}}}'),
            ler_texto('["taxas"]'),
        ):
            with self.subTest(documento=documento):
                self.assertEqual(cambio.validar(documento), ilegivel)

    def test_secao44_cambio_raiz_ou_taxas_invalidas(self) -> None:
        for valor, molde in (
            (AUSENTE, mensagens.PROBLEMA_AUSENTE),
            (None, mensagens.PROBLEMA_AUSENTE),
            ([], mensagens.PROBLEMA_NAO_OBJETO),
            ("2026-07-13", mensagens.PROBLEMA_NAO_OBJETO),
        ):
            with self.subTest(taxas=valor):
                dados = base()
                if valor is AUSENTE:
                    del dados["taxas"]
                else:
                    dados["taxas"] = valor
                self.assertEqual(validar(dados), problema("taxas", molde))
        for valor in (numero("5.42"), ["USD", numero("5.42")], "USD"):
            with self.subTest(data=valor):
                dados = base()
                dados["taxas"]["2026-07-14"] = valor
                self.assertEqual(validar(dados), problema(
                    "taxas.2026-07-14", mensagens.PROBLEMA_NAO_OBJETO))
        # objetos vazios são objetos: válidos (§4.4 não pede taxa alguma)
        self.assertEqual(validar({"taxas": {}}), Cambio({}))
        dados = base()
        dados["taxas"]["2026-07-15"] = {}
        self.assertIsInstance(validar(dados), Cambio)

    def test_secao44_cambio_data_nao_real(self) -> None:
        for chave in ("2026-02-30", "2026-7-13", "20260713",
                      "2026-07-13T00:00", "13/07/2026", "２０２６-07-13"):
            with self.subTest(chave=chave):
                dados = base()
                dados["taxas"][chave] = {"USD": numero("5.42")}
                self.assertEqual(validar(dados), problema(
                    "taxas." + chave, mensagens.PROBLEMA_DATA_INVALIDA))

    def test_secao44_cambio_moeda_vazia(self) -> None:
        for moeda in ("", " ", "\t\n"):
            with self.subTest(moeda=moeda):
                dados = base()
                dados["taxas"]["2026-07-14"][moeda] = numero("1.00")
                self.assertEqual(validar(dados), problema(
                    "taxas.2026-07-14", mensagens.PROBLEMA_MOEDA_VAZIA))

    def test_secao44_cambio_taxa_zero_negativa_texto_expoente(self) -> None:
        lugar = "taxas.2026-07-14.USD"
        for valor, molde in (
            (numero("0"), mensagens.PROBLEMA_NAO_POSITIVO),
            (numero("0.00"), mensagens.PROBLEMA_NAO_POSITIVO),
            (numero("-5.44"), mensagens.PROBLEMA_NAO_POSITIVO),
            ("5.44", mensagens.PROBLEMA_NAO_NUMERO),
            ("5,44", mensagens.PROBLEMA_NAO_NUMERO),
            (True, mensagens.PROBLEMA_NAO_NUMERO),
            (None, mensagens.PROBLEMA_AUSENTE),
            (numero("5.44e0"), mensagens.PROBLEMA_EXPOENTE),
            (numero("544E-2"), mensagens.PROBLEMA_EXPOENTE),
        ):
            with self.subTest(valor=valor):
                dados = base()
                dados["taxas"]["2026-07-14"]["USD"] = valor
                self.assertEqual(validar(dados), problema(lugar, molde))
        # o §4.4 não limita as casas da taxa
        dados = base()
        dados["taxas"]["2026-07-14"]["USD"] = numero("5.4417")
        lido = validar(dados)
        assert isinstance(lido, Cambio), lido
        self.assertEqual(lido.taxas["USD"][-1][1], NumeroLido("5.4417"))

    def test_secao44_cambio_campos_ignorados(self) -> None:
        dados = base()
        dados.update({"moeda_base": numero("986"), "fonte": None,
                      "observacao": ["dias uteis"]})
        self.assertEqual(validar(dados), validar(base()))
        self.assertIsInstance(validar(base()), Cambio)

    def test_secao44_cambio_moeda_repetida_normalizada(self) -> None:
        # AMB-030, complemento (D-033)
        for moeda in ("usd", " USD ", "Usd\t"):
            with self.subTest(moeda=moeda):
                dados = base()
                dados["taxas"]["2026-07-14"][moeda] = numero("5.50")
                self.assertEqual(validar(dados), problema(
                    "taxas.2026-07-14." + moeda,
                    mensagens.PROBLEMA_NOME_REPETIDO))
        texto = ('{"taxas": {"2026-07-13": '
                 '{"USD": 5.42, "EUR": 5.91, "USD": 5.50}}}')
        self.assertEqual(cambio.validar(ler_texto(texto)), problema(
            "taxas.2026-07-13.USD", mensagens.PROBLEMA_NOME_REPETIDO))
        # a mesma moeda em datas diferentes não é repetição
        self.assertIsInstance(validar(base()), Cambio)

    def test_secao44_cambio_data_repetida(self) -> None:
        # AMB-030, complemento (D-034): a mesma data duas vezes em `taxas`
        texto = ('{"taxas": {"2026-07-13": {"USD": 5.42},'
                 ' "2026-07-14": {"USD": 5.44},'
                 ' "2026-07-13": {"USD": 5.50}}}')
        self.assertEqual(cambio.validar(ler_texto(texto)), problema(
            "taxas.2026-07-13", mensagens.PROBLEMA_DATA_REPETIDA))


class TestDT016TaxaVigente(unittest.TestCase):
    def test_dt016_taxa_da_data_ou_anterior_mais_proxima(self) -> None:
        lido = padrao()
        for moeda, dia, taxa, dia_taxa in (
            ("USD", 13, "5.42", 13),   # a da própria data
            ("EUR", 14, "5.93", 14),
            ("EUR", 18, "5.96", 17),   # sábado → sexta (AMB-035)
            ("USD", 19, "5.47", 17),   # domingo → sexta
            ("USD", 31, "5.51", 28),   # depois da última: sem limite de dias
        ):
            with self.subTest(moeda=moeda, dia=dia):
                self.assertEqual(
                    cambio.taxa_vigente(lido, moeda, date(2026, 7, dia)),
                    TaxaUsada(Decimal(taxa), taxa, date(2026, 7, dia_taxa)),
                )
        # USD e EUR com datas diferentes; arquivo fora de ordem de data
        dados = {"taxas": {
            "2026-07-20": {"USD": numero("5.50")},
            "2026-07-13": {"USD": numero("5.42"), "EUR": numero("5.91")},
            "2026-07-16": {"EUR": numero("5.90")},
        }}
        lido = validar(dados)
        assert isinstance(lido, Cambio), lido
        self.assertEqual(
            cambio.taxa_vigente(lido, "USD", date(2026, 7, 17)),
            TaxaUsada(Decimal("5.42"), "5.42", date(2026, 7, 13)))
        self.assertEqual(
            cambio.taxa_vigente(lido, "EUR", date(2026, 7, 21)),
            TaxaUsada(Decimal("5.90"), "5.90", date(2026, 7, 16)))

    def test_dt016_antes_da_primeira_taxa_none(self) -> None:
        lido = padrao()
        self.assertIsNone(cambio.taxa_vigente(lido, "USD", date(2026, 7, 10)))
        self.assertIsNone(cambio.taxa_vigente(lido, "EUR", date(2026, 7, 12)))
        self.assertIsNone(cambio.taxa_vigente(lido, "GBP", date(2026, 7, 21)))
        self.assertIsNone(cambio.taxa_vigente(lido, "R$", date(2026, 7, 21)))

    def test_dt016_moeda_normalizada(self) -> None:
        dados = {"taxas": {"2026-07-14": {" eur ": numero("5.93")}}}
        lido = validar(dados)
        assert isinstance(lido, Cambio), lido
        esperada = TaxaUsada(Decimal("5.93"), "5.93", date(2026, 7, 14))
        for moeda in ("EUR", "eur", " Eur\n"):
            with self.subTest(moeda=moeda):
                self.assertEqual(
                    cambio.taxa_vigente(lido, moeda, date(2026, 7, 14)),
                    esperada)
                self.assertEqual(
                    cambio.taxa_vigente(padrao(), moeda, date(2026, 7, 14)),
                    esperada)


class TestDT003EmReais(unittest.TestCase):
    def test_dt003_em_reais_meio_centavo_para_cima(self) -> None:
        for valor, taxa, reais in (
            ("10.75", "5.42", "58.27"),   # 58,265 → 58,27 (meio para o par: 58,26)
            ("14.55", "5.88", "85.55"),   # 85,554 → 85,55
            ("30.00", "5.96", "178.80"),
            ("0.01", "0.5", "0.01"),      # 0,005 → 0,01
            ("0.01", "0.4", "0.00"),      # 0,004 → 0,00
            ("1.05", "1.3", "1.37"),      # 1,365 → 1,37 (meio para o par: 1,36)
        ):
            with self.subTest(valor=valor, taxa=taxa):
                resultado = cambio.em_reais(Decimal(valor), Decimal(taxa))
                self.assertEqual(resultado, Decimal(reais))
                self.assertEqual(str(resultado), reais)  # duas casas


if __name__ == "__main__":
    unittest.main()
