"""RN-011 — Reembolso informado por grupo, com justificativa (AMB-002,
AMB-003, AMB-023)."""

import unittest
from decimal import Decimal

from tests.apoio import despesa, gravado, grupos, lido, numero


class TestRN011Justificativa(unittest.TestCase):
    def test_rn011_justificativa_integral(self) -> None:
        g = grupos(despesa(6, data="2026-07-09", valor=numero("54.90")))
        self.assertEqual(
            g[("2026-07-09", "alimentacao")].justificativa,
            "soma R$ 54,90 dentro do limite de R$ 60,00",
        )

    def test_rn011_justificativa_parcial(self) -> None:
        g = grupos(
            despesa(1, valor=numero("72.50")),
            despesa(2, valor=numero("38.00")),
        )
        self.assertEqual(
            g[("2026-07-03", "alimentacao")].justificativa,
            "soma R$ 110,50 acima do limite de R$ 60,00; reembolsado o limite",
        )

    def test_rn011_justificativa_recusado_ids_da_data_em_ordem(self) -> None:
        # Na mesma data, sem nota em categorias diferentes, intercaladas com
        # uma despesa com nota; outra data sem nota fica fora da lista.
        g = grupos(
            despesa(1, categoria="hospedagem", valor=numero("50.00"),
                    tem_nota_fiscal=False),
            despesa(2, categoria="alimentacao", valor=numero("20.00")),
            despesa(3, categoria="transporte_urbano", valor=numero("30.00"),
                    tem_nota_fiscal=False),
            despesa(4, categoria="alimentacao", valor=numero("10.01"),
                    tem_nota_fiscal=False),
            despesa(5, data="2026-07-04", valor=numero("10.00"),
                    tem_nota_fiscal=False),
        )
        esperado = (
            "nota fiscal obrigatória na data 2026-07-03 (soma da data "
            "R$ 110,01 acima de R$ 100,00) e ausente em: d-001, d-003, d-004"
        )
        for categoria in ("alimentacao", "transporte_urbano", "hospedagem"):
            with self.subTest(categoria=categoria):
                self.assertEqual(
                    g[("2026-07-03", categoria)].justificativa, esperado)

    def test_rn011_hospedagem_1480_formato_com_milhar(self) -> None:
        g = grupos(despesa(1, categoria="hospedagem",
                           valor=numero("1480.00")))
        grupo = g[("2026-07-03", "hospedagem")]
        self.assertEqual(
            grupo.justificativa,
            "soma R$ 1.480,00 acima do limite de R$ 250,00; "
            "reembolsado o limite",
        )
        self.assertEqual(grupo.valor_informado, Decimal("1480.00"))

    def test_rn011_grupo_sem_valor_individual(self) -> None:
        saida = lido(gravado(
            despesa(1, valor=numero("72.50")),
            despesa(2, valor=numero("38.00")),
        ))
        [grupo] = saida["grupos"]
        for item in grupo["despesas"]:
            with self.subTest(id=item["id"]):
                self.assertEqual(
                    list(item), ["id", "descricao", "valor", "tem_nota_fiscal"])
        self.assertEqual(grupo["valor_reembolsavel"], Decimal("60.00"))


if __name__ == "__main__":
    unittest.main()
