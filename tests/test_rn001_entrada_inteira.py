"""RN-001 — Validação da entrada inteira."""

import tempfile
import unittest
from pathlib import Path

from reembolso.leitura import Ilegivel, ler_arquivo, ler_texto


class TestRN001Leitura(unittest.TestCase):
    """RN-001, item 1 da tabela (AMB-028, decisão 1)."""

    def setUp(self) -> None:
        self._pasta = tempfile.TemporaryDirectory()
        self.pasta = Path(self._pasta.name)

    def tearDown(self) -> None:
        self._pasta.cleanup()

    def test_rn001_arquivo_inexistente_ilegivel(self) -> None:
        self.assertIsInstance(
            ler_arquivo(str(self.pasta / "nao-existe.json")), Ilegivel
        )

    def test_rn001_json_invalido_ilegivel(self) -> None:
        for texto in ["isto não é json", '{"a": 1,}', "", '{"a": 45,00}']:
            with self.subTest(texto=texto):
                self.assertIsInstance(ler_texto(texto), Ilegivel)

    def test_rn001_nan_e_infinity_ilegivel(self) -> None:
        for constante in ["NaN", "Infinity", "-Infinity"]:
            with self.subTest(constante=constante):
                texto = '{"despesas": [{"valor": %s}]}' % constante
                self.assertIsInstance(ler_texto(texto), Ilegivel)

    def test_rn001_arquivo_nao_utf8_ilegivel(self) -> None:
        caminho = self.pasta / "latin1.json"
        caminho.write_bytes('{"descricao": "almoço"}'.encode("latin-1"))
        self.assertIsInstance(ler_arquivo(str(caminho)), Ilegivel)

    def test_rn001_raiz_nao_objeto_ilegivel(self) -> None:
        for texto in ["[]", '[{"colaborador": {}}]', '"texto"', "1", "null",
                      "true"]:
            with self.subTest(texto=texto):
                self.assertIsInstance(ler_texto(texto), Ilegivel)


if __name__ == "__main__":
    unittest.main()
