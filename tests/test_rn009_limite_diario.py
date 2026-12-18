"""RN-009 — Limite diário por data e categoria (AMB-001, AMB-002, AMB-007),
com o limite da tabela do colaborador (RN-014)."""

import unittest
from decimal import Decimal

from tests.apoio import despesa, grupos, ids, numero, situacoes


class TestRN009LimiteDiario(unittest.TestCase):
    def test_rn009_dois_almocos_70_parcial_60(self) -> None:
        self.assertEqual(
            situacoes(despesa(1, valor=numero("40.00")),
                      despesa(2, valor=numero("30.00"))),
            {("2026-07-03", "alimentacao"): ("parcial", Decimal("60.00"))},
        )

    def test_rn009_alimentacao_60_exatos_integral(self) -> None:
        self.assertEqual(
            situacoes(despesa(1, valor=numero("60.00"))),
            {("2026-07-03", "alimentacao"): ("integral", Decimal("60.00"))},
        )

    def test_rn009_hospedagem_480_parcial_250(self) -> None:
        self.assertEqual(
            situacoes(despesa(
                1, data="2026-07-14", categoria="hospedagem",
                descricao="Hotel Rio - 2 diarias", valor=numero("480.00"))),
            {("2026-07-14", "hospedagem"): ("parcial", Decimal("250.00"))},
        )

    def test_rn009_d014_eng_plataforma_integral_61(self) -> None:
        self.assertEqual(
            situacoes(despesa(14, data="2026-07-31", categoria="ALIMENTACAO",
                              valor=numero("61.00")),
                      centro_custo="CC-ENG-PLATAFORMA"),
            {("2026-07-31", "alimentacao"): ("integral", Decimal("61.00"))},
        )

    def test_rn009_representacao_cc_comercial_parcial_300(self) -> None:
        self.assertEqual(
            situacoes(despesa(1, categoria="representacao",
                              valor=numero("340.00")),
                      centro_custo="CC-COMERCIAL"),
            {("2026-07-03", "representacao"): ("parcial", Decimal("300.00"))},
        )

    def test_rn009_duas_hospedagens_mesma_data_um_grupo(self) -> None:
        g = grupos(
            despesa(1, categoria="hospedagem", valor=numero("200.00")),
            despesa(2, categoria="hospedagem", valor=numero("100.00")),
        )
        self.assertEqual(list(g), [("2026-07-03", "hospedagem")])
        grupo = g[("2026-07-03", "hospedagem")]
        self.assertEqual(ids(grupo), ["d-001", "d-002"])
        self.assertEqual(grupo.valor_informado, Decimal("300.00"))
        self.assertEqual(grupo.limite, Decimal("250.00"))
        self.assertEqual(grupo.situacao, "parcial")
        self.assertEqual(grupo.valor_reembolsavel, Decimal("250.00"))

    def test_rn009_limites_independentes_por_categoria(self) -> None:
        self.assertEqual(
            situacoes(
                despesa(1, categoria="alimentacao", valor=numero("70.00")),
                despesa(2, categoria="transporte_urbano",
                        valor=numero("90.00")),
            ),
            {
                ("2026-07-03", "alimentacao"): ("parcial", Decimal("60.00")),
                ("2026-07-03", "transporte_urbano"):
                    ("parcial", Decimal("80.00")),
            },
        )


if __name__ == "__main__":
    unittest.main()
