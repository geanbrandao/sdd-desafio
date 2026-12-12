"""§4 e AMB-028: a CLI como processo real (casos 52 a 54 do §7)."""

import json
import tempfile
import unittest
from pathlib import Path

from tests.apoio import rodar_cli


class TestCli(unittest.TestCase):
    def setUp(self) -> None:
        self._pasta = tempfile.TemporaryDirectory()
        self.pasta = Path(self._pasta.name)

    def tearDown(self) -> None:
        self._pasta.cleanup()

    def test_caso52_entrada_inexistente_grava_ilegivel_sucesso(self) -> None:
        saida = self.pasta / "resultado.json"
        processo = rodar_cli(
            "calcular",
            "--input", str(self.pasta / "nao-existe.json"),
            "--output", str(saida),
        )
        self.assertEqual(processo.returncode, 0, processo.stderr)
        self.assertEqual(
            list(json.loads(saida.read_text(encoding="utf-8")).items()),
            [("status", "entrada_invalida"),
             ("erro", "arquivo de entrada ilegível")],
        )


if __name__ == "__main__":
    unittest.main()
