"""RN-005 — Período de competência (AMB-009)."""

import unittest
from typing import Any, List

from reembolso.modelo import AvaliacaoDespesa, Motivo
from tests.apoio import despesa, entrada_com_despesas, processar_entrada


def recusadas(*despesas: Any, fim: str = "2026-07-31") -> List[AvaliacaoDespesa]:
    entrada = entrada_com_despesas(*despesas)
    entrada["periodo"]["fim"] = fim
    return processar_entrada(entrada).recusadas


class TestRN005Periodo(unittest.TestCase):
    def test_rn005_d008_fora_do_periodo(self) -> None:
        self.assertEqual(
            recusadas(despesa(1), despesa(8, data="2026-04-15")),
            [AvaliacaoDespesa(2, "d-008", [Motivo(
                "fora_do_periodo",
                "data 2026-04-15 fora do período 2026-07-01 a 2026-07-31")])],
        )

    def test_rn005_d014_ultimo_dia_aceito(self) -> None:
        self.assertEqual(recusadas(despesa(14, data="2026-07-31")), [])

    def test_rn005_subperiodo(self) -> None:
        self.assertEqual(
            recusadas(
                despesa(1, data="2026-07-20"),
                despesa(2, data="2026-07-01"),
                fim="2026-07-15",
            ),
            [AvaliacaoDespesa(1, "d-001", [Motivo(
                "fora_do_periodo",
                "data 2026-07-20 fora do período 2026-07-01 a 2026-07-15")])],
        )


if __name__ == "__main__":
    unittest.main()
