"""RN-001 — Validação da entrada inteira."""

import json
import tempfile
import unittest
from pathlib import Path

from reembolso.leitura import Ilegivel, ler_arquivo, ler_texto
from reembolso.modelo import EntradaInvalida, Processado
from tests.apoio import (
    entrada_valida,
    processar_entrada,
    processar_texto,
    rodar_cli,
)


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

    def test_rn001_entrada_inexistente_grava_saida_e_termina_com_sucesso(
        self,
    ) -> None:
        saida = self.pasta / "resultado.json"
        processo = rodar_cli(
            "calcular",
            "--input", str(self.pasta / "nao-existe.json"),
            "--output", str(saida),
        )
        self.assertEqual(processo.returncode, 0, processo.stderr)
        self.assertEqual(
            json.loads(saida.read_text(encoding="utf-8")),
            {"status": "entrada_invalida",
             "erro": "arquivo de entrada ilegível"},
        )


class TestRN001ColaboradorEPeriodo(unittest.TestCase):
    """RN-001, itens 2 a 4 da tabela (AMB-016, AMB-020, AMB-021, AMB-024,
    AMB-025)."""

    def assertErro(self, entrada: dict, erro: str) -> None:
        self.assertEqual(processar_entrada(entrada), EntradaInvalida(erro=erro))

    def test_rn001_sem_colaborador_e_periodo_informa_so_colaborador(
        self,
    ) -> None:
        entrada = entrada_valida()
        del entrada["colaborador"]
        del entrada["periodo"]
        self.assertErro(entrada, "colaborador ausente")

    def test_rn001_nome_vazio_invalido(self) -> None:
        entrada = entrada_valida()
        entrada["colaborador"]["nome"] = ""
        self.assertErro(entrada, "campo 'nome' inválido no colaborador")

    def test_rn001_nome_nulo_ausente(self) -> None:
        entrada = entrada_valida()
        entrada["colaborador"]["nome"] = None
        self.assertErro(entrada, "campo 'nome' ausente no colaborador")

    def test_rn001_nome_so_espacos_invalido(self) -> None:
        entrada = entrada_valida()
        entrada["colaborador"]["nome"] = "   "
        self.assertErro(entrada, "campo 'nome' inválido no colaborador")

    def test_rn001_presenca_antes_do_tipo(self) -> None:
        entrada = entrada_valida()
        entrada["colaborador"] = {"id": 5, "centro_custo": "x"}
        self.assertErro(entrada, "campo 'nome' ausente no colaborador")

    def test_rn001_ordem_da_tabela_nao_do_arquivo(self) -> None:
        entrada = entrada_valida()
        entrada["colaborador"] = {"nome": "", "id": "", "centro_custo": "x"}
        self.assertErro(entrada, "campo 'id' inválido no colaborador")

    def test_rn001_periodo_nulo_ausente(self) -> None:
        entrada = entrada_valida()
        entrada["periodo"] = None
        self.assertErro(entrada, "período ausente")

    def test_rn001_inicio_31_de_fevereiro_invalido(self) -> None:
        entrada = entrada_valida()
        entrada["periodo"] = {
            "competencia": "2026-02",
            "inicio": "2026-02-31",
            "fim": "2026-02-28",
        }
        self.assertErro(entrada, "data de início inválida: 2026-02-31")

    def test_rn001_inicio_numero_citado_como_no_arquivo(self) -> None:
        entrada = entrada_valida()
        entrada["periodo"]["inicio"] = 20260701
        self.assertErro(entrada, "data de início inválida: 20260701")

    def test_rn001_competencia_true_citada_como_no_arquivo(self) -> None:
        entrada = entrada_valida()
        entrada["periodo"]["competencia"] = True
        self.assertErro(entrada, "competência inválida: true")

    def test_rn001_fim_lista_citada_como_no_arquivo(self) -> None:
        entrada = entrada_valida()
        entrada["periodo"]["fim"] = ["2026-07-31"]
        self.assertErro(entrada, 'data de fim inválida: ["2026-07-31"]')
        # "como está no arquivo": os espaços do arquivo aparecem na mensagem.
        texto = (
            '{"colaborador": {"id": "c-1", "nome": "M", "centro_custo": "CC"},'
            ' "periodo": {"competencia": "2026-07", "inicio": "2026-07-01",'
            ' "fim": [ "2026-07-31" ]}, "despesas": []}'
        )
        self.assertEqual(
            processar_texto(texto),
            EntradaInvalida(erro='data de fim inválida: [ "2026-07-31" ]'),
        )

    def test_dt009_data_rejeita_formatos_iso_alternativos(self) -> None:
        for inicio in [
            "20260701",            # ISO básico (aceito pelo fromisoformat 3.11+)
            "2026-W27-3",          # semana ISO
            "2026-07-01T00:00",    # data e hora
            "2026-7-1",            # sem zero à esquerda
            " 2026-07-01",         # espaço na ponta
            "2026-07-01\n",        # quebra de linha no fim
            "\u0662\u0660\u0662\u0666-07-01",  # dígitos não ASCII
        ]:
            with self.subTest(inicio=inicio):
                entrada = entrada_valida()
                entrada["periodo"]["inicio"] = inicio
                self.assertErro(entrada, "data de início inválida: " + inicio)


class TestRN001PeriodoEDespesas(unittest.TestCase):
    """RN-001, itens 5 a 7 da tabela (AMB-009, complemento; AMB-016)."""

    def assertErro(self, entrada: dict, erro: str) -> None:
        self.assertEqual(processar_entrada(entrada), EntradaInvalida(erro=erro))

    def _periodo(self, competencia: str, inicio: str, fim: str) -> dict:
        entrada = entrada_valida()
        entrada["periodo"] = {
            "competencia": competencia, "inicio": inicio, "fim": fim,
        }
        return entrada

    def test_rn001_inicio_fora_da_competencia(self) -> None:
        self.assertErro(
            self._periodo("2026-07", "2026-06-25", "2026-07-31"),
            "período inválido: início 2026-06-25 fora da competência 2026-07",
        )

    def test_rn001_fim_fora_da_competencia(self) -> None:
        self.assertErro(
            self._periodo("2026-07", "2026-07-01", "2026-08-01"),
            "período inválido: fim 2026-08-01 fora da competência 2026-07",
        )

    def test_rn001_inicio_posterior_ao_fim(self) -> None:
        self.assertErro(
            self._periodo("2026-07", "2026-07-20", "2026-07-10"),
            "período inválido: início 2026-07-20 posterior ao fim 2026-07-10",
        )

    def test_rn001_despesas_ausente(self) -> None:
        for despesas in ["<sem a chave>", None, {"id": "d-001"}]:
            with self.subTest(despesas=despesas):
                entrada = entrada_valida()
                if despesas == "<sem a chave>":
                    del entrada["despesas"]
                else:
                    entrada["despesas"] = despesas
                self.assertErro(entrada, "lista de despesas ausente")

    def test_rn001_despesas_vazia(self) -> None:
        entrada = entrada_valida()
        entrada["despesas"] = []
        self.assertErro(entrada, "nenhuma despesa informada")

    def test_rn001_entrada_valida_copia_colaborador_e_periodo(self) -> None:
        entrada = entrada_valida()
        # §4.1: campo fora da tabela é ignorado; os três vêm como vieram.
        entrada["colaborador"] = {
            "cargo": "analista", "centro_custo": " CC-ENG ",
            "nome": "Marina Volpi", "id": "c-0417",
        }
        entrada["periodo"] = {
            "fim": "2026-07-15", "competencia": "2026-07",
            "inicio": "2026-07-15", "obs": 1,
        }
        resultado = processar_entrada(entrada)
        self.assertIsInstance(resultado, Processado)
        self.assertEqual(
            list(resultado.colaborador.items()),
            [("id", "c-0417"), ("nome", "Marina Volpi"),
             ("centro_custo", " CC-ENG ")],
        )
        self.assertEqual(
            list(resultado.periodo.items()),
            [("competencia", "2026-07"), ("inicio", "2026-07-15"),
             ("fim", "2026-07-15")],
        )


if __name__ == "__main__":
    unittest.main()
