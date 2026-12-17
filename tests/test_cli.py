"""§4 e AMB-028: a CLI como processo real (casos 52 a 54 do §7)."""

import json
import tempfile
import unittest
from pathlib import Path

from tests.apoio import RAIZ, rodar_cli

EXEMPLO = str(RAIZ / "exemplos" / "despesas-exemplo.json")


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

    def test_caso53_saida_nao_gravavel_falha_sem_arquivo(self) -> None:
        saida = self.pasta / "pasta-que-nao-existe" / "resultado.json"
        processo = rodar_cli("calcular", "--input", EXEMPLO,
                             "--output", str(saida))
        self.assertEqual(processo.returncode, 1)  # DT-010
        self.assertIn(str(saida), processo.stderr)
        self.assertNotIn("Traceback", processo.stderr)
        self.assertFalse(saida.exists())

    def test_caso53_sem_output_falha(self) -> None:
        processo = rodar_cli("calcular", "--input", EXEMPLO)
        self.assertEqual(processo.returncode, 2)  # DT-010: --output obrigatório
        self.assertIn("--output", processo.stderr)
        self.assertEqual(list(self.pasta.iterdir()), [])

    def test_caso54_comando_fora_da_interface_mostra_uso_falha(self) -> None:
        saida = self.pasta / "resultado.json"
        comandos = {
            "sem --input": ["calcular", "--output", str(saida)],
            "argumento desconhecido": ["calcular", "--input", EXEMPLO,
                                       "--output", str(saida), "--extra"],
            "sem calcular": ["--input", EXEMPLO, "--output", str(saida)],
            "outro subcomando": ["validar", "--input", EXEMPLO,
                                 "--output", str(saida)],
            "--inp abreviado": ["calcular", "--inp", EXEMPLO,
                                "--output", str(saida)],
            "--help": ["calcular", "--help"],
        }
        for caso, argumentos in comandos.items():
            with self.subTest(caso=caso):
                processo = rodar_cli(*argumentos)
                self.assertEqual(processo.returncode, 2)  # DT-010
                self.assertIn("usage:", processo.stderr)
                self.assertFalse(saida.exists())

    def test_dt010_entrada_invalida_termina_com_0(self) -> None:
        saida = self.pasta / "resultado.json"
        processo = rodar_cli(
            "calcular",
            "--input", str(RAIZ / "tests" / "fixtures" / "entrada-invalida.json"),
            "--output", str(saida),
        )
        self.assertEqual(processo.returncode, 0, processo.stderr)
        self.assertEqual(
            json.loads(saida.read_text(encoding="utf-8"))["status"],
            "entrada_invalida",
        )


if __name__ == "__main__":
    unittest.main()
