"""RN-007 — Recusa individual: motivos, ordem e dependências (AMB-019)."""

import unittest
from decimal import Decimal
from typing import Any, Dict, List

from reembolso.modelo import AvaliacaoDespesa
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


def codigos(avaliacao: AvaliacaoDespesa) -> List[str]:
    return [m.codigo for m in avaliacao.motivos]


class TestRN007RecusaIndividual(unittest.TestCase):
    def test_rn007_coworking_de_abril_categoria_e_periodo(self) -> None:
        [avaliacao] = recusadas(
            despesa(1, categoria="coworking", data="2026-04-15"))
        self.assertEqual(codigos(avaliacao),
                         ["categoria_nao_reconhecida", "fora_do_periodo"])

    def test_rn007_data_invalida_e_coworking_sem_periodo(self) -> None:
        [avaliacao] = recusadas(
            despesa(1, categoria="coworking", data="2026-07-32"))
        self.assertEqual(codigos(avaliacao),
                         ["data_invalida", "categoria_nao_reconhecida"])

    def test_rn007_ordem_completa_dos_motivos(self) -> None:
        # Duplicata só existe sem erro de formato (RN-006): a ordem completa
        # é vista em duas despesas, uma com formato e outra com duplicata.
        # Os dois códigos de categoria ocupam o mesmo lugar, nunca juntos.
        for categoria, codigo in (
            ("coworking", "categoria_nao_reconhecida"),
            ("representacao", "categoria_fora_do_centro_de_custo"),
        ):
            abril = {"categoria": categoria, "data": "2026-04-15",
                     "descricao": "Almoco", "moeda": "GBP"}
            with self.subTest(codigo=codigo):
                self.assertEqual(
                    [codigos(a) for a in recusadas(
                        despesa(1, id="x", **abril),
                        despesa(2, id="y", **abril),
                        despesa(3, id="x", **abril),
                        despesa(4, id="y", valor=numero("-45.00"), **abril),
                    )],
                    [
                        [codigo, "fora_do_periodo", "moeda_sem_cotacao"],
                        [codigo, "fora_do_periodo", "moeda_sem_cotacao",
                         "duplicata"],
                        ["id_repetido", codigo, "fora_do_periodo",
                         "moeda_sem_cotacao", "duplicata"],
                        ["valor_negativo", "id_repetido", codigo,
                         "fora_do_periodo", "moeda_sem_cotacao"],
                    ],
                )

    def test_rn007_mensagens_da_tabela(self) -> None:
        mensagens: Dict[str, str] = {}
        for avaliacao in recusadas(
            despesa(1, descricao="Almoco"),
            "despesa",
            despesa(3, id=AUSENTE, descricao=5, fornecedor=""),
            despesa(4, data="2026-07-32", valor=numero("-45.333")),
            despesa(5, valor=numero("0")),
            despesa(1, categoria="coworking", data="2026-04-15"),
            despesa(7, descricao="Almoco"),
            despesa(8, categoria="representacao"),
            despesa(9, moeda="GBP"),
        ):
            for motivo in avaliacao.motivos:
                mensagens[motivo.codigo] = motivo.mensagem
        self.assertEqual(mensagens, {
            "despesa_fora_do_formato": "despesa fora do formato",
            "campo_ausente": "campo 'id' ausente",
            "tipo_invalido": "campo 'descricao' com tipo inválido",
            "campo_vazio": "campo 'fornecedor' vazio",
            "data_invalida": "data inválida: 2026-07-32",
            "valor_negativo": "valor negativo",
            "valor_zero": "valor igual a zero",
            "valor_casas_decimais": "valor com mais de duas casas decimais",
            "id_repetido": "id repetido: d-001",
            "categoria_nao_reconhecida":
                "categoria 'coworking' não reconhecida; categorias aceitas: "
                "alimentacao, transporte_urbano, hospedagem",
            "categoria_fora_do_centro_de_custo":
                "categoria 'representacao' não reembolsável no centro de "
                "custo CC-FORA-DA-POLITICA",
            "fora_do_periodo":
                "data 2026-04-15 fora do período 2026-07-01 a 2026-07-31",
            "moeda_sem_cotacao": "sem taxa de câmbio para GBP em 2026-07-03",
            "duplicata": "duplicata de d-001",
        })

    def test_rn007_sem_cotacao_so_com_data_e_moeda_validas(self) -> None:
        self.assertEqual(
            [codigos(a) for a in recusadas(
                despesa(1, moeda="GBP", data="2026-07-32"),
                despesa(2, moeda=numero("978")),
                despesa(3, moeda="  "),
                despesa(4, moeda="GBP", valor=numero("-45.00")),
                despesa(5, moeda="GBP"),
            )],
            [
                ["data_invalida"],
                ["tipo_invalido"],
                ["campo_vazio"],
                ["valor_negativo", "moeda_sem_cotacao"],
                ["moeda_sem_cotacao"],
            ],
        )

    def test_rn007_coworking_fora_da_soma_almoco_60(self) -> None:
        almoco = despesa(1, valor=numero("60.00"), tem_nota_fiscal=True)
        coworking = despesa(2, categoria="coworking", valor=numero("50.00"),
                            tem_nota_fiscal=False)
        resultado = processar_entrada(entrada_com_despesas(almoco, coworking))
        self.assertEqual(
            [(a.posicao, codigos(a)) for a in resultado.recusadas],
            [(2, ["categoria_nao_reconhecida"])],
        )
        [grupo] = resultado.grupos
        self.assertEqual(ids(grupo), ["d-001"])
        self.assertEqual(grupo.valor_informado, Decimal("60.00"))
        self.assertEqual(grupo.situacao, "integral")  # nenhuma nota exigida
        self.assertEqual(grupo.valor_reembolsavel, Decimal("60.00"))


if __name__ == "__main__":
    unittest.main()
