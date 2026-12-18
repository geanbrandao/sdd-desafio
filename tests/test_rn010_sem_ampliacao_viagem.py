"""RN-010 — Sem ampliação de limites por viagem (AMB-008)."""

import unittest
from dataclasses import fields
from decimal import Decimal

from reembolso import politica
from reembolso.leitura import ler_texto
from tests.apoio import RAIZ, despesa, numero, situacoes

POLITICA_V4 = RAIZ / "exemplos" / "envelope" / "politica-v4.json"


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
        """Plan §4, DT-013: a Politica não tem campo de ampliação, e o
        `acrescimo_em_viagem_percentual` do arquivo não muda nada (D-017,
        D-022)."""
        self.assertEqual(
            [campo.name for campo in fields(politica.Politica)],
            ["padrao", "centros_custo", "limiar_nota_fiscal"],
        )
        texto = POLITICA_V4.read_text(encoding="utf-8")
        self.assertIn('"acrescimo_em_viagem_percentual": 50', texto)
        com_50 = politica.validar(ler_texto(texto))
        com_0 = politica.validar(ler_texto(texto.replace(
            '"acrescimo_em_viagem_percentual": 50',
            '"acrescimo_em_viagem_percentual": 0')))
        self.assertIsInstance(com_50, politica.Politica)
        self.assertEqual(com_50, com_0)

if __name__ == "__main__":
    unittest.main()
