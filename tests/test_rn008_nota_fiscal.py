"""RN-008 — Nota fiscal obrigatória na data (AMB-004, AMB-005, AMB-006)."""

import unittest
from decimal import Decimal

from tests.apoio import despesa, grupos, ids, numero, situacoes


class TestRN008NotaFiscal(unittest.TestCase):
    def test_rn008_0607_soma_200_01_sem_nota_recusado(self) -> None:
        g = grupos(
            despesa(3, data="2026-07-06", categoria="transporte_urbano",
                    valor=numero("100.00"), tem_nota_fiscal=False),
            despesa(4, data="2026-07-06", categoria="transporte_urbano",
                    valor=numero("100.01"), tem_nota_fiscal=False),
        )
        grupo = g[("2026-07-06", "transporte_urbano")]
        self.assertEqual(list(g), [("2026-07-06", "transporte_urbano")])
        self.assertEqual(ids(grupo), ["d-003", "d-004"])
        self.assertEqual(grupo.valor_informado, Decimal("200.01"))
        self.assertEqual(grupo.situacao, "recusado")
        self.assertEqual(grupo.valor_reembolsavel, Decimal("0.00"))

    def test_rn008_transporte_100_01_sem_nota_recusado(self) -> None:
        grupo = grupos(
            despesa(1, data="2026-07-06", categoria="transporte_urbano",
                    valor=numero("100.01"), tem_nota_fiscal=False),
        )[("2026-07-06", "transporte_urbano")]
        self.assertEqual(grupo.situacao, "recusado")
        self.assertEqual(grupo.valor_reembolsavel, Decimal("0.00"))

    def test_rn008_cruza_categorias_dois_grupos_recusados(self) -> None:
        g = grupos(
            despesa(1, data="2026-07-10", categoria="alimentacao",
                    valor=numero("50.00"), tem_nota_fiscal=True),
            despesa(2, data="2026-07-10", categoria="transporte_urbano",
                    valor=numero("60.00"), tem_nota_fiscal=False),
        )
        self.assertEqual(
            {chave: (grupo.situacao, grupo.valor_reembolsavel)
             for chave, grupo in g.items()},
            {
                ("2026-07-10", "alimentacao"): ("recusado", Decimal("0.00")),
                ("2026-07-10", "transporte_urbano"):
                    ("recusado", Decimal("0.00")),
            },
        )

    def test_rn008_d013_hospedagem_sem_nota_recusado(self) -> None:
        grupo = grupos(
            despesa(13, data="2026-07-22", categoria="hospedagem",
                    valor=numero("690.00"), tem_nota_fiscal=False),
        )[("2026-07-22", "hospedagem")]
        self.assertEqual(ids(grupo), ["d-013"])
        self.assertEqual(grupo.situacao, "recusado")
        self.assertEqual(grupo.valor_reembolsavel, Decimal("0.00"))

    def test_rn008_0307_nota_exigida_e_presente_reembolsa_60(self) -> None:
        self.assertEqual(
            situacoes(
                despesa(1, valor=numero("72.50"), tem_nota_fiscal=True),
                despesa(2, valor=numero("38.00"), tem_nota_fiscal=True),
            ),
            {("2026-07-03", "alimentacao"): ("parcial", Decimal("60.00"))},
        )

    def test_rn008_transporte_100_sem_nota_parcial_80(self) -> None:
        self.assertEqual(
            situacoes(despesa(
                1, categoria="transporte_urbano", valor=numero("100.00"),
                tem_nota_fiscal=False)),
            {("2026-07-03", "transporte_urbano"):
                ("parcial", Decimal("80.00"))},
        )


if __name__ == "__main__":
    unittest.main()
