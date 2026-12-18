"""RN-012 — Total e completude da saída; §4.3 — ordem dos grupos e das
despesas."""

import unittest
from decimal import Decimal
from pathlib import Path

from reembolso import motor
from reembolso.leitura import ler_arquivo
from reembolso.modelo import Processado
from tests.apoio import (
    CAMBIO,
    POLITICA,
    RAIZ,
    despesa,
    entrada_com_despesas,
    ids,
    numero,
    politica_de,
    processar_entrada,
)

EXEMPLO = RAIZ / "exemplos" / "despesas-exemplo.json"
ENVELOPE = RAIZ / "exemplos" / "envelope" / "despesas-envelope.json"
CC_DESCONHECIDO = (RAIZ / "exemplos" / "envelope"
                   / "despesas-envelope-cc-desconhecido.json")


def _processado(*despesas: object) -> Processado:
    resultado = processar_entrada(entrada_com_despesas(*despesas))
    assert isinstance(resultado, Processado), resultado
    return resultado


class TestRN012TotalCompletude(unittest.TestCase):
    def assertTotalECompletude(self, entrada: Path, total: str,
                               em_grupos: int, recusadas: int) -> None:
        """Política e câmbio padrão (RN-012, Aceite)."""
        resultado = motor.processar(ler_arquivo(str(entrada)), POLITICA, CAMBIO)
        assert isinstance(resultado, Processado), resultado
        self.assertEqual(resultado.total_reembolsavel, Decimal(total))
        nos_grupos = [d.posicao for g in resultado.grupos for d in g.despesas]
        nas_recusadas = [a.posicao for a in resultado.recusadas]
        self.assertEqual(len(nos_grupos), em_grupos)
        self.assertEqual(len(nas_recusadas), recusadas)
        self.assertEqual(sorted(nos_grupos + nas_recusadas),
                         list(range(1, em_grupos + recusadas + 1)))

    def test_rn012_exemplo_total_238_10_e_completude(self) -> None:
        self.assertTotalECompletude(EXEMPLO, "238.10", 7, 7)

    def test_rn012_envelope_total_1143_26_e_completude(self) -> None:
        self.assertTotalECompletude(ENVELOPE, "1143.26", 8, 2)

    def test_rn012_cc_desconhecido_total_373_76_e_completude(self) -> None:
        self.assertTotalECompletude(CC_DESCONHECIDO, "373.76", 3, 1)

    def test_secao43_grupos_por_data_e_ordem_de_categoria(self) -> None:
        resultado = _processado(
            despesa(1, data="2026-07-05", categoria="hospedagem"),
            despesa(2, data="2026-07-03", categoria="transporte_urbano"),
            despesa(3, data="2026-07-05", categoria="alimentacao"),
            despesa(4, data="2026-07-03", categoria="hospedagem"),
            despesa(5, data="2026-07-03", categoria="alimentacao"),
            despesa(6, data="2026-07-05", categoria="transporte_urbano"),
        )
        self.assertEqual(
            [(g.data.isoformat(), g.categoria) for g in resultado.grupos],
            [
                ("2026-07-03", "alimentacao"),
                ("2026-07-03", "transporte_urbano"),
                ("2026-07-03", "hospedagem"),
                ("2026-07-05", "alimentacao"),
                ("2026-07-05", "transporte_urbano"),
                ("2026-07-05", "hospedagem"),
            ],
        )

    def test_secao43_ordem_das_categorias_da_tabela_do_colaborador(
            self) -> None:
        mesma_data = [
            despesa(1, categoria="representacao"),
            despesa(2, categoria="hospedagem"),
            despesa(3, categoria="transporte_urbano"),
            despesa(4, categoria="alimentacao"),
        ]
        resultado = processar_entrada(entrada_com_despesas(
            *mesma_data, centro_custo="CC-COMERCIAL"))
        self.assertEqual(
            [g.categoria for g in resultado.grupos],
            ["alimentacao", "transporte_urbano", "hospedagem",
             "representacao"],
        )
        # `padrao` primeiro, na ordem do arquivo; depois as só do centro de
        # custo, na ordem do arquivo (RN-004).
        outra = politica_de(
            '{"padrao": {"transporte_urbano": {"limite": 80.00}, '
            '"alimentacao": {"limite": 60.00}}, '
            '"centros_custo": {"CC-X": {"representacao": {"limite": 300.00}, '
            '"alimentacao": {"limite": 90.00}}}, '
            '"nota_fiscal_obrigatoria_acima_de": 100.00}')
        resultado = processar_entrada(entrada_com_despesas(
            *[d for d in mesma_data if d["categoria"] != "hospedagem"],
            centro_custo="CC-X"), outra)
        self.assertEqual(
            [g.categoria for g in resultado.grupos],
            ["transporte_urbano", "alimentacao", "representacao"],
        )

    def test_secao43_despesas_do_grupo_na_ordem_da_entrada(self) -> None:
        resultado = _processado(
            despesa(1, valor=numero("10.00")),
            despesa(2, categoria="transporte_urbano"),
            despesa(3, data="2026-07-02", valor=numero("5.00")),
            despesa(4, valor=numero("20.00")),
            despesa(5, valor=numero("5.00")),
        )
        por_chave = {(g.data.isoformat(), g.categoria): g
                     for g in resultado.grupos}
        self.assertEqual(
            ids(por_chave[("2026-07-03", "alimentacao")]),
            ["d-001", "d-004", "d-005"],
        )


if __name__ == "__main__":
    unittest.main()
