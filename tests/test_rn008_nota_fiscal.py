"""RN-008 — Nota fiscal obrigatória na data (AMB-004, AMB-005, AMB-006),
com o limiar do arquivo de política."""

import unittest
from decimal import Decimal

from tests.apoio import (
    RAIZ,
    despesa,
    entrada_com_despesas,
    grupos,
    ids,
    numero,
    politica_de,
    processar_entrada,
    situacoes,
)

POLITICA_V4 = RAIZ / "exemplos" / "envelope" / "politica-v4.json"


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

    def test_rn008_hospedagem_690_sem_nota_recusado(self) -> None:
        grupo = grupos(
            despesa(1, data="2026-07-22", categoria="hospedagem",
                    valor=numero("690.00"), tem_nota_fiscal=False),
        )[("2026-07-22", "hospedagem")]
        self.assertEqual(ids(grupo), ["d-001"])
        self.assertEqual(grupo.situacao, "recusado")
        self.assertEqual(grupo.valor_reembolsavel, Decimal("0.00"))

    def test_rn008_0307_eng_plataforma_reembolsa_75(self) -> None:
        self.assertEqual(
            situacoes(
                despesa(1, valor=numero("72.50"), tem_nota_fiscal=True),
                despesa(2, valor=numero("38.00"), tem_nota_fiscal=True),
                centro_custo="CC-ENG-PLATAFORMA",
            ),
            {("2026-07-03", "alimentacao"): ("parcial", Decimal("75.00"))},
        )

    def test_rn008_e005_usd_sem_nota_recusado(self) -> None:
        # USD 40,00 × 5,50 = R$ 220,00 > R$ 100,00 (AMB-037).
        grupo = grupos(
            despesa(5, data="2026-07-20", categoria="transporte_urbano",
                    moeda="USD", valor=numero("40.00"), tem_nota_fiscal=False),
            centro_custo="CC-COMERCIAL",
        )[("2026-07-20", "transporte_urbano")]
        self.assertEqual(
            (grupo.valor_informado, grupo.situacao, grupo.valor_reembolsavel),
            (Decimal("220.00"), "recusado", Decimal("0.00")),
        )

    def test_rn008_e003_eur_sozinha_nota_nao_exigida(self) -> None:
        # EUR 14,50 × 5,88 = R$ 85,26, sozinha na data: até R$ 100,00.
        self.assertEqual(
            situacoes(
                despesa(3, data="2026-07-15", moeda="EUR",
                        valor=numero("14.50"), tem_nota_fiscal=False),
                centro_custo="CC-COMERCIAL",
            ),
            {("2026-07-15", "alimentacao"): ("integral", Decimal("85.26"))},
        )

    def test_rn008_limiar_vem_da_politica(self) -> None:
        """§4.4 `nota_fiscal_obrigatoria_acima_de`: o limiar é o do arquivo
        de política, também na justificativa (RN-011)."""
        texto = POLITICA_V4.read_text(encoding="utf-8")
        limiar_v4 = '"nota_fiscal_obrigatoria_acima_de": 100.00'
        self.assertIn(limiar_v4, texto)
        transporte_120 = entrada_com_despesas(despesa(
            1, categoria="transporte_urbano", valor=numero("120.00"),
            tem_nota_fiscal=False))
        for limiar, esperado in (
            ("100.00", ("recusado", Decimal("0.00"))),
            ("150.00", ("parcial", Decimal("80.00"))),
            ("119.99", ("recusado", Decimal("0.00"))),
            ("120.00", ("parcial", Decimal("80.00"))),
        ):
            with self.subTest(limiar=limiar):
                outra = politica_de(texto.replace(
                    limiar_v4,
                    '"nota_fiscal_obrigatoria_acima_de": ' + limiar))
                [grupo] = processar_entrada(transporte_120, outra).grupos
                self.assertEqual((grupo.situacao, grupo.valor_reembolsavel),
                                 esperado)
        outra = politica_de(texto.replace(
            limiar_v4, '"nota_fiscal_obrigatoria_acima_de": 50.00'))
        [grupo] = processar_entrada(transporte_120, outra).grupos
        self.assertEqual(
            grupo.justificativa,
            "nota fiscal obrigatória na data 2026-07-03 (soma da data "
            "R$ 120,00 acima de R$ 50,00) e ausente em: d-001",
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
