"""§4, AMB-028 e AMB-030: a CLI como processo real (casos 52 a 58, 80 e 81
do §7)."""

import json
import subprocess
import tempfile
import unittest
from pathlib import Path

from tests.apoio import RAIZ, rodar_cli

EXEMPLO = str(RAIZ / "exemplos" / "despesas-exemplo.json")
POLITICA_V4 = RAIZ / "exemplos" / "envelope" / "politica-v4.json"
CAMBIO = RAIZ / "exemplos" / "envelope" / "cambio.json"

POLITICA_LIMITE_NEGATIVO = POLITICA_V4.read_text(encoding="utf-8").replace(
    '"alimentacao": { "limite": 45.00', '"alimentacao": { "limite": -45.00')


class TestCli(unittest.TestCase):
    def setUp(self) -> None:
        self._pasta = tempfile.TemporaryDirectory()
        self.pasta = Path(self._pasta.name)

    def tearDown(self) -> None:
        self._pasta.cleanup()

    def arquivo(self, nome: str, texto: str) -> str:
        caminho = self.pasta / nome
        caminho.write_text(texto, encoding="utf-8")
        return str(caminho)

    def assert_falha_sem_saida(
        self, processo: "subprocess.CompletedProcess[str]", saida: Path,
        *caminhos: str,
    ) -> None:
        """AMB-030: erro no terminal com o arquivo, nada gravado, código 1
        (DT-010, DT-014: o texto exato do problema é do plano)."""
        self.assertEqual(processo.returncode, 1, processo.stderr)
        for caminho in caminhos:
            self.assertIn(caminho, processo.stderr)
        self.assertNotIn("Traceback", processo.stderr)
        self.assertFalse(saida.exists())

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
            "--politica sem caminho": ["calcular", "--input", EXEMPLO,
                                       "--output", str(saida), "--politica"],
            "--cambio sem caminho": ["calcular", "--input", EXEMPLO,
                                     "--output", str(saida), "--cambio",
                                     "--politica", str(POLITICA_V4)],
            "--pol abreviado": ["calcular", "--input", EXEMPLO,
                                "--output", str(saida),
                                "--pol", str(POLITICA_V4)],
        }
        for caso, argumentos in comandos.items():
            with self.subTest(caso=caso):
                processo = rodar_cli(*argumentos)
                self.assertEqual(processo.returncode, 2)  # DT-010
                self.assertIn("usage:", processo.stderr)
                self.assertFalse(saida.exists())

    def test_caso55_sem_argumentos_le_arquivos_do_repositorio(self) -> None:
        # Pasta fora do repositório com arquivos inválidos nos mesmos caminhos
        # relativos: se o padrão fosse relativo à pasta atual, falharia.
        fora = self.pasta / "outra-pasta"
        (fora / "exemplos" / "envelope").mkdir(parents=True)
        for nome in ("politica-v4.json", "cambio.json"):
            (fora / "exemplos" / "envelope" / nome).write_text("{}")
        saida = self.pasta / "resultado.json"
        processo = rodar_cli("calcular", "--input", EXEMPLO,
                             "--output", str(saida), pasta=fora)
        self.assertEqual(processo.returncode, 0, processo.stderr)
        self.assertEqual(
            json.loads(saida.read_text(encoding="utf-8"))["status"],
            "processado")

    def test_caso56_politica_ilegivel_falha_sem_arquivo(self) -> None:
        saida = self.pasta / "resultado.json"
        for politica in (str(self.pasta / "nao-existe.json"),
                         self.arquivo("politica.txt", "padrao: 60")):
            with self.subTest(politica=politica):
                processo = rodar_cli("calcular", "--input", EXEMPLO,
                                     "--output", str(saida),
                                     "--politica", politica)
                self.assert_falha_sem_saida(processo, saida, politica)

    def test_caso57_cambio_invalido_sem_despesa_estrangeira_falha(
        self,
    ) -> None:
        saida = self.pasta / "resultado.json"
        cambio = self.arquivo("cambio.json", '{"moeda_base": "BRL"}')
        processo = rodar_cli("calcular", "--input", EXEMPLO,
                             "--output", str(saida), "--cambio", cambio)
        self.assert_falha_sem_saida(processo, saida, cambio)

    def test_caso58_politica_invalida_antes_da_entrada(self) -> None:
        saida = self.pasta / "resultado.json"
        politica = self.arquivo("politica.json", POLITICA_LIMITE_NEGATIVO)
        entrada = self.arquivo("entrada.json", json.dumps({
            "periodo": {"competencia": "2026-07", "inicio": "2026-07-01",
                        "fim": "2026-07-31"},
            "despesas": []}))
        processo = rodar_cli("calcular", "--input", entrada,
                             "--output", str(saida), "--politica", politica)
        self.assert_falha_sem_saida(processo, saida, politica)
        self.assertNotIn("colaborador", processo.stderr)

    def test_caso80_nome_repetido_normalizado_falha(self) -> None:
        saida = self.pasta / "resultado.json"
        politica = self.arquivo("politica.json", POLITICA_V4.read_text(
            encoding="utf-8").replace(
                '"CC-ADM": {',
                '"cc-adm": { "alimentacao": { "limite": 50.00 } },\n'
                '    "CC-ADM": {'))
        processo = rodar_cli("calcular", "--input", EXEMPLO,
                             "--output", str(saida), "--politica", politica)
        self.assert_falha_sem_saida(processo, saida, politica)

    def test_caso81_data_repetida_no_cambio_falha(self) -> None:
        saida = self.pasta / "resultado.json"
        cambio = self.arquivo("cambio.json", CAMBIO.read_text(
            encoding="utf-8").replace(
                '"2026-07-28": { "USD": 5.51, "EUR": 6.02 }',
                '"2026-07-28": { "USD": 5.51, "EUR": 6.02 },\n'
                '    "2026-07-13": { "USD": 5.50, "EUR": 5.90 }'))
        processo = rodar_cli("calcular", "--input", EXEMPLO,
                             "--output", str(saida), "--cambio", cambio)
        self.assert_falha_sem_saida(processo, saida, cambio)

    def test_dt010_politica_e_cambio_invalidos_mostra_os_dois(self) -> None:
        saida = self.pasta / "resultado.json"
        politica = self.arquivo("politica.json", POLITICA_LIMITE_NEGATIVO)
        cambio = self.arquivo("cambio.json", "[]")
        processo = rodar_cli("calcular", "--input", EXEMPLO,
                             "--output", str(saida),
                             "--politica", politica, "--cambio", cambio)
        self.assert_falha_sem_saida(processo, saida, politica, cambio)
        linhas = processo.stderr.strip().splitlines()
        self.assertEqual(len(linhas), 2, processo.stderr)
        self.assertIn(politica, linhas[0])
        self.assertIn(cambio, linhas[1])

    def test_dt010_politica_e_cambio_informados_aceitos(self) -> None:
        saida = self.pasta / "resultado.json"
        politica = self.arquivo("minha-politica.json",
                                POLITICA_V4.read_text(encoding="utf-8"))
        cambio = self.arquivo("meu-cambio.json",
                              CAMBIO.read_text(encoding="utf-8"))
        for argumentos in (
            ["--politica", politica, "--cambio", cambio],
            ["--cambio", cambio, "--politica", politica],
            ["--politica", politica],
            ["--cambio", cambio],
        ):
            with self.subTest(argumentos=argumentos):
                processo = rodar_cli("calcular", "--input", EXEMPLO,
                                     "--output", str(saida), *argumentos)
                self.assertEqual(processo.returncode, 0, processo.stderr)
                self.assertTrue(saida.exists())
                saida.unlink()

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
