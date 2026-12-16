"""RN-004 — Categoria reconhecida (AMB-013, AMB-021)."""

import unittest
from decimal import Decimal

from reembolso.modelo import AvaliacaoDespesa, Motivo
from tests.apoio import (
    avaliar_entrada,
    despesa,
    entrada_com_despesas,
    numero,
    processar_entrada,
    situacoes,
)


def avaliacao(categoria: str) -> AvaliacaoDespesa:
    return avaliar_entrada(
        entrada_com_despesas(despesa(1, categoria=categoria)))[0]


def nao_reconhecida(categoria: str) -> Motivo:
    return Motivo(
        "categoria_nao_reconhecida",
        "categoria '" + categoria + "' não reconhecida; categorias aceitas: "
        "alimentacao, transporte_urbano, hospedagem",
    )


class TestRN004Categoria(unittest.TestCase):
    def assertReconhecida(self, categoria: str, normalizada: str) -> None:
        resultado = avaliacao(categoria)
        self.assertEqual(resultado.motivos, [])
        self.assertIsNotNone(resultado.despesa)
        self.assertEqual(resultado.despesa.categoria, normalizada)

    def test_rn004_espacos_e_maiusculas_reconhecida(self) -> None:
        self.assertReconhecida(" Hospedagem ", "hospedagem")

    def test_rn004_quebra_de_linha_e_tabulacao_nas_pontas(self) -> None:
        for categoria in ["alimentacao\n", "\talimentacao"]:
            with self.subTest(categoria=categoria):
                self.assertReconhecida(categoria, "alimentacao")

    def test_rn004_acento_nao_reconhecida(self) -> None:
        self.assertEqual(
            processar_entrada(entrada_com_despesas(
                despesa(1, categoria="alimentação"))).recusadas,
            [AvaliacaoDespesa(1, "d-001", [nao_reconhecida("alimentação")])],
        )

    def test_rn004_d005_coworking(self) -> None:
        self.assertEqual(
            processar_entrada(entrada_com_despesas(
                despesa(1), despesa(2), despesa(3), despesa(4),
                despesa(5, categoria="coworking"))).recusadas,
            [AvaliacaoDespesa(5, "d-005", [nao_reconhecida("coworking")])],
        )

    def test_rn004_d014_maiusculas_grupo_alimentacao_60(self) -> None:
        self.assertEqual(
            situacoes(despesa(14, data="2026-07-31", categoria="ALIMENTACAO",
                              valor=numero("61.00"))),
            {("2026-07-31", "alimentacao"): ("parcial", Decimal("60.00"))},
        )


if __name__ == "__main__":
    unittest.main()
