"""Testes técnicos da leitura: plan DT-002 e DT-004."""

import unittest

from reembolso.leitura import NumeroLido, ObjetoLido, ler_texto


class TestLeitura(unittest.TestCase):
    def test_dt002_numero_lido_como_texto(self) -> None:
        doc = ler_texto(
            '{"a": 33.330, "b": 4.5e1, "c": -45.00, "d": 89, "e": 54.9,'
            ' "f": true, "g": false, "h": [0, 1.10]}'
        )
        self.assertEqual(doc["a"], NumeroLido("33.330"))
        self.assertEqual(doc["b"], NumeroLido("4.5e1"))
        self.assertEqual(doc["c"], NumeroLido("-45.00"))
        self.assertEqual(doc["d"], NumeroLido("89"))
        self.assertEqual(doc["e"], NumeroLido("54.9"))
        self.assertIs(doc["f"], True)
        self.assertIs(doc["g"], False)
        self.assertEqual(doc["h"], [NumeroLido("0"), NumeroLido("1.10")])

    def test_dt004_fonte_exata_de_valor(self) -> None:
        doc = ler_texto(
            '{"periodo": {"inicio": 20260701, "competencia":true,'
            ' "fim": [ "2026-07-31" ], "x": {"a" :  1 }}, "t": "abc"}'
        )
        self.assertIsInstance(doc, ObjetoLido)
        periodo = doc["periodo"]
        self.assertIsInstance(periodo, ObjetoLido)
        self.assertEqual(periodo.fontes["inicio"], "20260701")
        self.assertEqual(periodo.fontes["competencia"], "true")
        self.assertEqual(periodo.fontes["fim"], '[ "2026-07-31" ]')
        self.assertEqual(periodo.fontes["x"], '{"a" :  1 }')
        self.assertEqual(periodo["x"].fontes["a"], "1")
        self.assertEqual(doc.fontes["t"], '"abc"')
        self.assertEqual(periodo["fim"], ["2026-07-31"])


if __name__ == "__main__":
    unittest.main()
