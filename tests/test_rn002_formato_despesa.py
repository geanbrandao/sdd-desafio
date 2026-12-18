"""RN-002 — Formato de cada despesa (mensagens da tabela da RN-007)."""

import unittest
from decimal import Decimal
from typing import Any, List

from reembolso.modelo import AvaliacaoDespesa, Motivo
from tests.apoio import (
    AUSENTE,
    avaliar_entrada,
    despesa,
    entrada_com_despesas,
    ids,
    numero,
    processar_entrada,
)

NEGATIVO = Motivo("valor_negativo", "valor negativo")
ZERO = Motivo("valor_zero", "valor igual a zero")
CASAS = Motivo("valor_casas_decimais", "valor com mais de duas casas decimais")
VALOR_TIPO = Motivo("tipo_invalido", "campo 'valor' com tipo inválido")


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

    def test_rn002_id_so_espacos_fora_do_id_repetido(self) -> None:
        vazio = [Motivo("campo_vazio", "campo 'id' vazio")]
        self.assertEqual(
            recusadas(despesa(1, id="  "), despesa(2, id="  ")),
            [AvaliacaoDespesa(1, None, vazio), AvaliacaoDespesa(2, None, vazio)],
        )


class TestRN002Moeda(unittest.TestCase):
    """RN-002: `moeda` (AMB-020, AMB-021, AMB-034)."""

    def test_rn002_moeda_ausente_ou_nula_brl(self) -> None:
        for moeda in (AUSENTE, None):
            with self.subTest(moeda=moeda):
                [avaliacao] = avaliar_entrada(
                    entrada_com_despesas(despesa(1, moeda=moeda)))
                self.assertEqual(avaliacao.motivos, [])
                self.assertEqual(avaliacao.despesa.moeda, "BRL")

    def test_rn002_moeda_numero_tipo_invalido_espacos_vazio(self) -> None:
        for moeda, motivo in (
            (numero("978"), Motivo("tipo_invalido",
                                   "campo 'moeda' com tipo inválido")),
            ("  ", Motivo("campo_vazio", "campo 'moeda' vazio")),
        ):
            with self.subTest(moeda=moeda):
                self.assertEqual(
                    recusadas(despesa(1, moeda=moeda)),
                    [AvaliacaoDespesa(1, "d-001", [motivo])],
                )


class TestRN002Valor(unittest.TestCase):
    """RN-002: `valor` (AMB-012, AMB-014, AMB-017, AMB-026)."""

    def assertMotivosDoValor(self, valor: Any, motivos: List[Motivo]) -> None:
        self.assertEqual(
            recusadas(despesa(1, valor=valor)),
            [AvaliacaoDespesa(1, "d-001", motivos)],
        )

    def test_rn002_d009_valor_negativo(self) -> None:
        self.assertMotivosDoValor(numero("-45.00"), [NEGATIVO])

    def test_rn002_d011_mais_de_duas_casas(self) -> None:
        self.assertMotivosDoValor(numero("33.333"), [CASAS])

    def test_rn002_valores_54_9_54_90_89_validos(self) -> None:
        for literal in ["54.9", "54.90", "89"]:
            with self.subTest(valor=literal):
                self.assertEqual(
                    recusadas(despesa(1, valor=numero(literal))), [])

    def test_rn002_33_330_casas_como_escritas(self) -> None:
        for literal in ["33.330", "45.000"]:  # AMB-026
            with self.subTest(valor=literal):
                self.assertMotivosDoValor(numero(literal), [CASAS])

    def test_rn002_expoente_tipo_invalido(self) -> None:
        for literal in ["4.5e1", "4.5E+1"]:
            with self.subTest(valor=literal):
                self.assertMotivosDoValor(numero(literal), [VALOR_TIPO])

    def test_rn002_varios_motivos_em_ordem(self) -> None:
        self.assertEqual(
            recusadas(despesa(1, data="2026-07-32", valor=numero("0"),
                              tem_nota_fiscal=AUSENTE)),
            [AvaliacaoDespesa(1, "d-001", [
                Motivo("data_invalida", "data inválida: 2026-07-32"),
                ZERO,
                Motivo("campo_ausente", "campo 'tem_nota_fiscal' ausente"),
            ])],
        )

    def test_rn002_valor_texto_tipo_invalido(self) -> None:
        self.assertMotivosDoValor("45,00", [VALOR_TIPO])

    def test_rn002_valor_booleano_tipo_invalido(self) -> None:
        for valor in [True, False]:
            with self.subTest(valor=valor):
                self.assertMotivosDoValor(valor, [VALOR_TIPO])

    def test_rn002_negativo_e_casas_nessa_ordem(self) -> None:
        self.assertMotivosDoValor(numero("-45.333"), [NEGATIVO, CASAS])

    def test_rn002_d009_negativo_nao_abate(self) -> None:
        corrida = despesa(1, data="2026-07-11", categoria="transporte_urbano",
                          valor=numero("80.00"))
        d009 = despesa(9, data="2026-07-11", categoria="transporte_urbano",
                       descricao="Estorno de corrida cancelada",
                       valor=numero("-45.00"), tem_nota_fiscal=False)
        resultado = processar_entrada(entrada_com_despesas(corrida, d009))
        self.assertEqual(resultado.recusadas,
                         [AvaliacaoDespesa(2, "d-009", [NEGATIVO])])
        [grupo] = resultado.grupos
        self.assertEqual(ids(grupo), ["d-001"])
        self.assertEqual(grupo.valor_informado, Decimal("80.00"))
        self.assertEqual(grupo.situacao, "integral")
        self.assertEqual(grupo.valor_reembolsavel, Decimal("80.00"))


if __name__ == "__main__":
    unittest.main()
