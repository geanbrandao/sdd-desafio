"""§7 da spec — um teste por caso de borda (casos 1 a 51)."""

import unittest

from reembolso.modelo import EntradaInvalida
from tests.apoio import processar_texto


class TestCasosBorda(unittest.TestCase):
    def test_caso18_arquivo_nao_json_ilegivel(self) -> None:
        self.assertEqual(
            processar_texto("despesas de julho: almoço 45,00"),
            EntradaInvalida(erro="arquivo de entrada ilegível"),
        )


if __name__ == "__main__":
    unittest.main()
