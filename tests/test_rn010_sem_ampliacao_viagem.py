"""RN-010 — Sem ampliação de limites por viagem (AMB-008)."""

import unittest
from decimal import Decimal

from reembolso import politica
from tests.apoio import despesa, numero, situacoes


class TestRN010SemAmpliacaoViagem(unittest.TestCase):
    def test_rn010_hospedagem_nao_amplia_alimentacao(self) -> None:
        self.assertEqual(
            situacoes(
                despesa(1, categoria="hospedagem", valor=numero("200.00")),
                despesa(2, categoria="alimentacao", valor=numero("85.00")),
            ),
            {
                ("2026-07-03", "hospedagem"): ("integral", Decimal("200.00")),
                ("2026-07-03", "alimentacao"): ("parcial", Decimal("60.00")),
            },
        )

    def test_rn010_politica_sem_ampliacao(self) -> None:
        """Plan §4: nenhuma constante nem parâmetro de ampliação."""
        publicos = {
            nome for nome in vars(politica)
            if not nome.startswith("_") and nome != "Decimal"
        }
        self.assertEqual(
            publicos,
            {"LIMITE_DIARIO", "CATEGORIAS_ACEITAS", "LIMIAR_NOTA_FISCAL"},
        )
        self.assertEqual(
            politica.LIMITE_DIARIO,
            {
                "alimentacao": Decimal("60.00"),
                "transporte_urbano": Decimal("80.00"),
                "hospedagem": Decimal("250.00"),
            },
        )


if __name__ == "__main__":
    unittest.main()
