"""DT-007 — Escrita da saída processada: números exatos, chaves na ordem do
§4.3, UTF-8 (AMB-023, AMB-026)."""

import unittest

from tests.apoio import cambio_de, despesa, gravado, lido, numero


class TestDT007Escrita(unittest.TestCase):
    def test_dt007_saida_sem_float(self) -> None:
        # Caso 49: em float, 5.12 + 71.51 + 23.37 = 100.00000000000001.
        texto = gravado(
            despesa(1, categoria="alimentacao", valor=numero("5.12")),
            despesa(2, categoria="transporte_urbano", valor=numero("71.51")),
            despesa(3, categoria="hospedagem", valor=numero("23.37")),
        ).decode("utf-8")
        self.assertIn('"total_reembolsavel": 100.00,', texto)
        self.assertNotIn("100.00000", texto)

    def test_dt007_valor_da_despesa_como_veio(self) -> None:
        saida = gravado(
            despesa(1, valor=numero("45")),
            despesa(2, valor=numero("4.9")),
            despesa(3, valor=numero("7.50")),
        ).decode("utf-8")
        self.assertIn('"valor": 45,', saida)
        self.assertIn('"valor": 4.9,', saida)
        self.assertIn('"valor": 7.50,', saida)

    def test_dt007_campos_calculados_com_duas_casas(self) -> None:
        texto = gravado(
            despesa(1, valor=numero("45")),
            despesa(2, data="2026-07-04", categoria="transporte_urbano",
                    valor=numero("100.1"), tem_nota_fiscal=False),
        ).decode("utf-8")
        for trecho in (
            '"total_reembolsavel": 45.00,',
            '"valor_informado": 45.00,',
            '"limite": 60.00,',
            '"valor_reembolsavel": 45.00,',
            '"valor_informado": 100.10,',
            '"limite": 80.00,',
            '"valor_reembolsavel": 0.00,',
        ):
            with self.subTest(trecho=trecho):
                self.assertIn(trecho, texto)

    def test_dt007_taxa_como_no_arquivo(self) -> None:
        # §4.3: a `taxa` não é valor monetário; sai como no câmbio, mesmo com
        # mais ou menos de duas casas.
        outro = cambio_de('{"taxas": {"2026-07-03": '
                          '{"EUR": 5.9312, "USD": 5.4}}}')
        texto = gravado(
            despesa(1, moeda="EUR", valor=numero("10.00")),
            despesa(2, moeda="USD", valor=numero("10.00")),
            cambio_usado=outro,
        ).decode("utf-8")
        self.assertIn('"taxa": 5.9312,', texto)
        self.assertIn('"taxa": 5.4,', texto)

    def test_dt007_chaves_na_ordem_e_utf8(self) -> None:
        conteudo = gravado(
            despesa(1, valor=numero("101.00"), tem_nota_fiscal=False),
            despesa(2, categoria="coworking"),
        )
        self.assertIn("obrigatória".encode("utf-8"), conteudo)
        self.assertIn("não reconhecida".encode("utf-8"), conteudo)
        saida = lido(conteudo)
        self.assertEqual(
            list(saida),
            ["status", "colaborador", "periodo", "tabela",
             "total_reembolsavel", "grupos", "despesas_recusadas"],
        )
        self.assertEqual(saida["status"], "processado")
        self.assertEqual(saida["tabela"], "padrao")
        self.assertEqual(list(saida["colaborador"]),
                         ["id", "nome", "centro_custo"])
        self.assertEqual(list(saida["periodo"]),
                         ["competencia", "inicio", "fim"])
        [grupo] = saida["grupos"]
        self.assertEqual(
            list(grupo),
            ["data", "categoria", "despesas", "valor_informado", "limite",
             "origem_limite", "valor_reembolsavel", "situacao",
             "justificativa"],
        )
        self.assertEqual(grupo["origem_limite"], "padrao")
        [recusada] = saida["despesas_recusadas"]
        self.assertEqual(list(recusada), ["posicao", "id", "motivos"])
        self.assertEqual(list(recusada["motivos"][0]), ["codigo", "mensagem"])


if __name__ == "__main__":
    unittest.main()
