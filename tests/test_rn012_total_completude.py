"""RN-012 — Total e completude da saída; §4.3 — ordem dos grupos e das
despesas."""

import unittest
from decimal import Decimal

from reembolso import motor
from reembolso.leitura import ler_arquivo
from reembolso.modelo import Processado
from tests.apoio import (
    RAIZ,
    despesa,
    entrada_com_despesas,
    ids,
    numero,
    processar_entrada,
)

EXEMPLO = RAIZ / "exemplos" / "despesas-exemplo.json"


def _processado(*despesas: object) -> Processado:
    resultado = processar_entrada(entrada_com_despesas(*despesas))
    assert isinstance(resultado, Processado), resultado
    return resultado


class TestRN012TotalCompletude(unittest.TestCase):
    @unittest.expectedFailure  # spec 1.2 (D-021, D-022, D-031); passa na T-029
    def test_rn012_exemplo_total_238_10_e_completude(self) -> None:
        resultado = motor.processar(ler_arquivo(str(EXEMPLO)))
        assert isinstance(resultado, Processado), resultado
        self.assertEqual(resultado.total_reembolsavel, Decimal("238.10"))
        em_grupos = [d.posicao for g in resultado.grupos for d in g.despesas]
        recusadas = [a.posicao for a in resultado.recusadas]
        self.assertEqual(len(em_grupos), 7)
        self.assertEqual(len(recusadas), 7)
        self.assertEqual(sorted(em_grupos + recusadas), list(range(1, 15)))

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
