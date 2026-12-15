"""RN-002 — Formato de cada despesa (mensagens da tabela da RN-007)."""

import unittest
from typing import Any, List

from reembolso.modelo import AvaliacaoDespesa, Motivo
from tests.apoio import (
    AUSENTE,
    despesa,
    entrada_com_despesas,
    processar_entrada,
)


def recusadas(*despesas: Any) -> List[AvaliacaoDespesa]:
    return processar_entrada(entrada_com_despesas(*despesas)).recusadas


class TestRN002FormatoTextoDataNota(unittest.TestCase):
    """RN-002: a despesa, `id`, `data`, `categoria`, `descricao`,
    `fornecedor` e `tem_nota_fiscal` (AMB-012, AMB-018, AMB-020, AMB-021)."""

    def test_rn002_despesa_nao_objeto_so_fora_do_formato(self) -> None:
        self.assertEqual(
            recusadas(despesa(1), "d-002", 45, ["d-003"], despesa(5)),
            [
                AvaliacaoDespesa(
                    posicao=posicao, id_saida=None,
                    motivos=[Motivo("despesa_fora_do_formato",
                                    "despesa fora do formato")],
                )
                for posicao in (2, 3, 4)
            ],
        )

    def test_rn002_tem_nota_nulo_ausente_sem_assumir(self) -> None:
        self.assertEqual(
            recusadas(despesa(1, tem_nota_fiscal=None)),
            [AvaliacaoDespesa(1, "d-001", [Motivo(
                "campo_ausente", "campo 'tem_nota_fiscal' ausente")])],
        )

    def test_rn002_tem_nota_numero_tipo_invalido(self) -> None:
        for valor in [1, 0, "true"]:
            with self.subTest(tem_nota_fiscal=valor):
                self.assertEqual(
                    recusadas(despesa(1, tem_nota_fiscal=valor)),
                    [AvaliacaoDespesa(1, "d-001", [Motivo(
                        "tipo_invalido",
                        "campo 'tem_nota_fiscal' com tipo inválido")])],
                )

    def test_rn002_id_nulo_ausente_saida_null(self) -> None:
        self.assertEqual(
            recusadas(despesa(1, id=None)),
            [AvaliacaoDespesa(1, None, [Motivo(
                "campo_ausente", "campo 'id' ausente")])],
        )

    def test_rn002_descricao_so_espacos_vazio(self) -> None:
        self.assertEqual(
            recusadas(despesa(1, descricao="   ")),
            [AvaliacaoDespesa(1, "d-001", [Motivo(
                "campo_vazio", "campo 'descricao' vazio")])],
        )

    def test_rn002_fornecedor_tab_e_quebra_vazio(self) -> None:
        self.assertEqual(
            recusadas(despesa(1, fornecedor="\t\n")),
            [AvaliacaoDespesa(1, "d-001", [Motivo(
                "campo_vazio", "campo 'fornecedor' vazio")])],
        )

    def test_rn002_id_so_espacos_vazio_saida_null(self) -> None:
        self.assertEqual(
            recusadas(despesa(1, id="  ")),
            [AvaliacaoDespesa(1, None, [Motivo(
                "campo_vazio", "campo 'id' vazio")])],
        )

    def test_rn002_sem_id_na_posicao_3(self) -> None:
        self.assertEqual(
            recusadas(despesa(1), despesa(2), despesa(3, id=AUSENTE)),
            [AvaliacaoDespesa(3, None, [Motivo(
                "campo_ausente", "campo 'id' ausente")])],
        )


if __name__ == "__main__":
    unittest.main()
