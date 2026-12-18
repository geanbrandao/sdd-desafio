"""RN-015 — Conversão de moeda (AMB-034, AMB-035, AMB-036), com
`exemplos/envelope/cambio.json`."""

import unittest
from datetime import date
from decimal import Decimal
from typing import Any

from reembolso.modelo import DespesaValida, Motivo, Processado
from tests.apoio import (
    AUSENTE,
    despesa,
    entrada_com_despesas,
    numero,
    processar_entrada,
)


def processado(*despesas: Any) -> Processado:
    resultado = processar_entrada(entrada_com_despesas(*despesas))
    assert isinstance(resultado, Processado), resultado
    return resultado


def convertida(**campos: Any) -> DespesaValida:
    """A única despesa, aceita, como está no seu grupo."""
    resultado = processado(despesa(1, **campos))
    assert resultado.recusadas == [], resultado.recusadas
    [grupo] = resultado.grupos
    [aceita] = grupo.despesas
    assert grupo.valor_informado == aceita.valor_em_reais
    return aceita


def sem_cotacao(moeda: str, data: str) -> Motivo:
    return Motivo("moeda_sem_cotacao",
                  "sem taxa de câmbio para " + moeda + " em " + data)


class TestRN015ConversaoMoeda(unittest.TestCase):
    def assertTaxa(self, aceita: DespesaValida, taxa: str, data_taxa: str,
                   em_reais: str) -> None:
        assert aceita.taxa is not None
        self.assertEqual(
            (aceita.taxa.literal, aceita.taxa.data, aceita.valor_em_reais),
            (taxa, date.fromisoformat(data_taxa), Decimal(em_reais)),
        )

    def test_rn015_e006_gbp_sem_cotacao(self) -> None:
        resultado = processado(
            despesa(6, data="2026-07-21", moeda="GBP", valor=numero("55.00")))
        [recusada] = resultado.recusadas
        self.assertEqual(recusada.motivos,
                         [sem_cotacao("GBP", "2026-07-21")])
        self.assertEqual(resultado.grupos, [])
        self.assertEqual(resultado.total_reembolsavel, Decimal("0"))

    def test_rn015_brl_sem_consulta_ao_cambio(self) -> None:
        # O câmbio não tem BRL nem taxa em 2026-07-01: em reais sem consulta.
        for moeda in (AUSENTE, "BRL"):
            with self.subTest(moeda=moeda):
                aceita = convertida(data="2026-07-01", moeda=moeda,
                                    valor=numero("38.00"))
                self.assertEqual(aceita.moeda, "BRL")
                self.assertIsNone(aceita.taxa)
                self.assertEqual(aceita.valor_em_reais, Decimal("38.00"))

    def test_rn015_moeda_minuscula_convertida(self) -> None:
        aceita = convertida(data="2026-07-14", moeda="eur",
                            valor=numero("10.00"))
        self.assertEqual(aceita.moeda, "EUR")
        self.assertTaxa(aceita, "5.93", "2026-07-14", "59.30")

    def test_rn015_moeda_r_cifrao_sem_cotacao(self) -> None:
        [recusada] = processado(
            despesa(1, data="2026-07-14", moeda="R$")).recusadas
        self.assertEqual(recusada.motivos, [sem_cotacao("R$", "2026-07-14")])

    def test_rn015_e004_sabado_usa_sexta(self) -> None:
        aceita = convertida(data="2026-07-18", moeda="EUR",
                            valor=numero("30.00"))
        self.assertTaxa(aceita, "5.96", "2026-07-17", "178.80")

    def test_rn015_meio_centavo_para_cima(self) -> None:
        aceita = convertida(data="2026-07-13", moeda="USD",
                            valor=numero("10.75"))
        self.assertTaxa(aceita, "5.42", "2026-07-13", "58.27")

    def test_rn015_terceira_casa_abaixo_do_meio(self) -> None:
        aceita = convertida(data="2026-07-15", moeda="EUR",
                            valor=numero("14.55"))
        self.assertTaxa(aceita, "5.88", "2026-07-15", "85.55")

    def test_rn015_dia_31_usa_dia_28(self) -> None:
        aceita = convertida(data="2026-07-31", moeda="USD",
                            valor=numero("10.00"))
        self.assertTaxa(aceita, "5.51", "2026-07-28", "55.10")

    def test_rn015_antes_da_primeira_taxa_sem_cotacao(self) -> None:
        [recusada] = processado(
            despesa(1, data="2026-07-10", moeda="USD")).recusadas
        self.assertEqual(recusada.motivos,
                         [sem_cotacao("USD", "2026-07-10")])


if __name__ == "__main__":
    unittest.main()
