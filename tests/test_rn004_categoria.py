"""RN-004 — Categoria reconhecida contra a tabela do colaborador (AMB-013,
AMB-021, AMB-032, AMB-033), com `exemplos/envelope/politica-v4.json`."""

import unittest
from typing import Any, List

from reembolso.modelo import AvaliacaoDespesa, Motivo, Processado
from tests.apoio import (
    avaliar_entrada,
    despesa,
    entrada_com_despesas,
    numero,
    processar_entrada,
)


def avaliacao(categoria: str) -> AvaliacaoDespesa:
    return avaliar_entrada(
        entrada_com_despesas(despesa(1, categoria=categoria)))[0]


def nao_reconhecida(
    categoria: str, aceitas: str = "alimentacao, transporte_urbano, hospedagem",
) -> Motivo:
    return Motivo(
        "categoria_nao_reconhecida",
        "categoria '" + categoria + "' não reconhecida; categorias aceitas: "
        + aceitas,
    )


def fora_do_cc(categoria: str, centro_custo: str) -> Motivo:
    return Motivo(
        "categoria_fora_do_centro_de_custo",
        "categoria '" + categoria + "' não reembolsável no centro de custo "
        + centro_custo,
    )


def processado(centro_custo: str, *despesas: Any) -> Processado:
    resultado = processar_entrada(
        entrada_com_despesas(*despesas, centro_custo=centro_custo))
    assert isinstance(resultado, Processado), resultado
    return resultado


def recusadas(centro_custo: str, *despesas: Any) -> List[AvaliacaoDespesa]:
    return processado(centro_custo, *despesas).recusadas


class TestRN004Categoria(unittest.TestCase):
    def assertReconhecida(self, categoria: str, normalizada: str) -> None:
        resultado = avaliacao(categoria)
        self.assertEqual(resultado.motivos, [])
        self.assertIsNotNone(resultado.despesa)
        self.assertEqual(resultado.despesa.categoria, normalizada)

    def test_rn004_espacos_e_maiusculas_reconhecida(self) -> None:
        self.assertReconhecida(" Hospedagem ", "hospedagem")

    def test_rn004_quebra_de_linha_e_tabulacao_nas_pontas(self) -> None:
        for categoria in ["alimentacao\n", "\talimentacao"]:
            with self.subTest(categoria=categoria):
                self.assertReconhecida(categoria, "alimentacao")

    def test_rn004_acento_nao_reconhecida(self) -> None:
        self.assertEqual(
            processar_entrada(entrada_com_despesas(
                despesa(1, categoria="alimentação"))).recusadas,
            [AvaliacaoDespesa(1, "d-001", [nao_reconhecida("alimentação")])],
        )

    def test_rn004_d014_maiusculas_reconhecida(self) -> None:
        resultado = avaliar_entrada(entrada_com_despesas(
            despesa(14, data="2026-07-31", categoria="ALIMENTACAO"),
            centro_custo="CC-ENG-PLATAFORMA"))[0]
        self.assertEqual(resultado.motivos, [])
        self.assertEqual(resultado.despesa.categoria, "alimentacao")

    def test_rn004_d005_coworking(self) -> None:
        # Hospedagem tem limite zero no CC-ENG-PLATAFORMA: fora da lista.
        self.assertEqual(
            recusadas("CC-ENG-PLATAFORMA",
                      despesa(1), despesa(2), despesa(3), despesa(4),
                      despesa(5, categoria="coworking")),
            [AvaliacaoDespesa(5, "d-005", [nao_reconhecida(
                "coworking", "alimentacao, transporte_urbano")])],
        )

    def test_rn004_d010_d013_hospedagem_eng_plataforma_fora_do_cc(
            self) -> None:
        resultado = processado(
            "CC-ENG-PLATAFORMA",
            despesa(10, data="2026-07-14", categoria="hospedagem",
                    valor=numero("480.00")),
            despesa(13, data="2026-07-22", categoria="hospedagem",
                    valor=numero("690.00"), tem_nota_fiscal=False),
        )
        motivo = fora_do_cc("hospedagem", "CC-ENG-PLATAFORMA")
        self.assertEqual(motivo.mensagem,
                         "categoria 'hospedagem' não reembolsável no centro "
                         "de custo CC-ENG-PLATAFORMA")
        self.assertEqual(resultado.recusadas, [
            AvaliacaoDespesa(1, "d-010", [motivo]),
            AvaliacaoDespesa(2, "d-013", [motivo]),
        ])
        self.assertEqual(resultado.grupos, [])

    def test_rn004_e009_coworking_cc_comercial(self) -> None:
        self.assertEqual(
            recusadas("CC-COMERCIAL", despesa(9, categoria="coworking")),
            [AvaliacaoDespesa(1, "d-009", [nao_reconhecida(
                "coworking",
                "alimentacao, transporte_urbano, hospedagem, representacao")])],
        )

    def test_rn004_f003_representacao_suporte_fora_do_cc(self) -> None:
        [avaliacao] = recusadas(
            "CC-SUPORTE-N2", despesa(3, categoria="representacao"))
        self.assertEqual(avaliacao.motivos, [Motivo(
            "categoria_fora_do_centro_de_custo",
            "categoria 'representacao' não reembolsável no centro de custo "
            "CC-SUPORTE-N2")])

    def test_rn004_representacao_cc_adm_fora_do_cc(self) -> None:
        [avaliacao] = recusadas("CC-ADM", despesa(1, categoria="representacao"))
        self.assertEqual(avaliacao.motivos,
                         [fora_do_cc("representacao", "CC-ADM")])


if __name__ == "__main__":
    unittest.main()
