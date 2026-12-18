"""RN-006 — Duplicatas (AMB-011, AMB-019, AMB-022, AMB-027; plan DT-012)."""

import unittest
from decimal import Decimal
from typing import Any, List

from reembolso.modelo import AvaliacaoDespesa, Motivo
from tests.apoio import (
    AUSENTE,
    despesa,
    entrada_com_despesas,
    ids,
    numero,
    processar_entrada,
)


def recusadas(*despesas: Any) -> List[AvaliacaoDespesa]:
    return processar_entrada(entrada_com_despesas(*despesas)).recusadas


def almoco(n: int, **campos: Any) -> Any:
    """Despesa nº n com o mesmo conteúdo em todo almoço; id próprio."""
    return despesa(n, **dict({"descricao": "Almoco"}, **campos))


def duplicata_de(id_primeira: str) -> Motivo:
    return Motivo("duplicata", "duplicata de " + id_primeira)


class TestRN006Duplicatas(unittest.TestCase):
    def test_rn006_d003_d004_nao_sao_duplicatas(self) -> None:
        corrida = {"data": "2026-07-06", "categoria": "transporte_urbano",
                   "fornecedor": "TaxiApp", "tem_nota_fiscal": False}
        self.assertEqual(
            recusadas(
                despesa(3, descricao="Corrida aeroporto",
                        valor=numero("100.00"), **corrida),
                despesa(4, descricao="Corrida hotel",
                        valor=numero("100.01"), **corrida),
            ),
            [],
        )

    def test_rn006_categoria_com_caixa_e_espaco(self) -> None:
        self.assertEqual(
            recusadas(almoco(1, categoria="alimentacao"),
                      almoco(2, categoria="ALIMENTACAO ")),
            [AvaliacaoDespesa(2, "d-002", [duplicata_de("d-001")])],
        )

    def test_rn006_moeda_eur_brl_nao_duplicata_ausente_e_brl_duplicata(
            self) -> None:
        # 2026-07-14 tem taxa de EUR (RN-015): só a duplicata é conferida.
        self.assertEqual(
            recusadas(almoco(1, data="2026-07-14", moeda="EUR"),
                      almoco(2, data="2026-07-14", moeda="BRL")), [])
        self.assertEqual(
            recusadas(almoco(1, moeda=AUSENTE), almoco(2, moeda="brl")),
            [AvaliacaoDespesa(2, "d-002", [duplicata_de("d-001")])],
        )

    def test_rn006_valor_45_e_45_00(self) -> None:
        self.assertEqual(
            recusadas(almoco(1, valor=numero("45")),
                      almoco(2, valor=numero("45.00"))),
            [AvaliacaoDespesa(2, "d-002", [duplicata_de("d-001")])],
        )

    def test_rn006_descricao_com_caixa_diferente_nao(self) -> None:
        self.assertEqual(
            recusadas(almoco(1, descricao="Almoco"),
                      almoco(2, descricao="almoco")),
            [],
        )

    def test_rn006_x_y_x_id_repetido_e_duplicata(self) -> None:
        self.assertEqual(
            recusadas(almoco(1, id="x"), almoco(2, id="y"), almoco(3, id="x")),
            [
                AvaliacaoDespesa(2, "y", [duplicata_de("x")]),
                AvaliacaoDespesa(3, "x", [
                    Motivo("id_repetido", "id repetido: x"),
                    duplicata_de("x"),
                ]),
            ],
        )

    def test_rn006_negativas_identicas_sem_duplicata(self) -> None:
        negativo = [Motivo("valor_negativo", "valor negativo")]
        self.assertEqual(
            recusadas(almoco(1, valor=numero("-45.00")),
                      almoco(2, valor=numero("-45.00"))),
            [AvaliacaoDespesa(1, "d-001", negativo),
             AvaliacaoDespesa(2, "d-002", negativo)],
        )

    def test_rn006_d006_d007_data_reembolsa_54_90(self) -> None:
        d006 = almoco(6, data="2026-07-09", valor=numero("54.90"))
        d007 = almoco(7, data="2026-07-09", valor=numero("54.90"))
        resultado = processar_entrada(entrada_com_despesas(d006, d007))
        self.assertEqual(
            resultado.recusadas,
            [AvaliacaoDespesa(2, "d-007", [duplicata_de("d-006")])],
        )
        [grupo] = resultado.grupos
        self.assertEqual(
            (grupo.data.isoformat(), grupo.categoria, ids(grupo)),
            ("2026-07-09", "alimentacao", ["d-006"]),
        )
        self.assertEqual(grupo.situacao, "integral")
        self.assertEqual(grupo.valor_reembolsavel, Decimal("54.90"))


if __name__ == "__main__":
    unittest.main()
