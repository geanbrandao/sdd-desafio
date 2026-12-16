"""RN-013 — Dia da semana e feriados não importam (AMB-010)."""

import unittest
from decimal import Decimal

from tests.apoio import despesa, numero, situacoes


class TestRN013DiaDaSemana(unittest.TestCase):
    def test_rn013_d012_sabado_integral(self) -> None:
        self.assertEqual(
            situacoes(despesa(12, data="2026-07-18",
                              descricao="Almoco de sabado - plantao",
                              valor=numero("47.20"))),
            {("2026-07-18", "alimentacao"): ("integral", Decimal("47.20"))},
        )


if __name__ == "__main__":
    unittest.main()
