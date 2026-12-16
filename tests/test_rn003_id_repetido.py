"""RN-003 — Identificador repetido (AMB-018, AMB-019, AMB-022)."""

import unittest
from typing import Any, List

from reembolso.modelo import AvaliacaoDespesa, Motivo
from tests.apoio import despesa, entrada_com_despesas, numero, processar_entrada


def recusadas(*despesas: Any) -> List[AvaliacaoDespesa]:
    return processar_entrada(entrada_com_despesas(*despesas)).recusadas


class TestRN003IdRepetido(unittest.TestCase):
    def test_rn003_mesmo_id_com_erro_de_formato_na_primeira(self) -> None:
        self.assertEqual(
            recusadas(
                despesa(1),
                despesa(2, id="d-003", valor=numero("-45.00")),
                despesa(13),
                despesa(14),
                despesa(5, id="d-003", descricao="Almoco",
                        valor=numero("40.00")),
            ),
            [
                AvaliacaoDespesa(2, "d-003", [
                    Motivo("valor_negativo", "valor negativo")]),
                AvaliacaoDespesa(5, "d-003", [
                    Motivo("id_repetido", "id repetido: d-003")]),
            ],
        )

    def test_rn003_conteudo_identico_id_repetido_nao_duplicata(self) -> None:
        self.assertEqual(
            recusadas(despesa(1), despesa(1)),
            [AvaliacaoDespesa(2, "d-001", [
                Motivo("id_repetido", "id repetido: d-001")])],
        )

    def test_rn003_caixa_e_espaco_sao_o_mesmo_id(self) -> None:
        for id_repetido in ["D-003", "d-003 "]:
            with self.subTest(id=id_repetido):
                self.assertEqual(
                    recusadas(
                        despesa(1, id="d-003"),
                        despesa(2),
                        despesa(13),
                        despesa(4, id=id_repetido),
                    ),
                    [AvaliacaoDespesa(4, id_repetido, [
                        Motivo("id_repetido", "id repetido: d-003")])],
                )


if __name__ == "__main__":
    unittest.main()
