"""§7 da spec — um teste por caso de borda (casos 1 a 51)."""

import unittest

from reembolso.modelo import AvaliacaoDespesa, EntradaInvalida, Motivo
from tests.apoio import (
    AUSENTE,
    avaliar_entrada,
    despesa,
    entrada_com_despesas,
    entrada_valida,
    numero,
    processar_entrada,
    processar_texto,
)


class TestCasosBorda(unittest.TestCase):
    def test_caso18_arquivo_nao_json_ilegivel(self) -> None:
        self.assertEqual(
            processar_texto("despesas de julho: almoço 45,00"),
            EntradaInvalida(erro="arquivo de entrada ilegível"),
        )

    def test_caso16_varios_erros_informa_so_o_primeiro(self) -> None:
        entrada = entrada_valida()
        del entrada["colaborador"]
        del entrada["periodo"]
        self.assertEqual(
            processar_entrada(entrada),
            EntradaInvalida(erro="colaborador ausente"),
        )

    def test_caso39_nome_nulo_ausente(self) -> None:
        entrada = entrada_valida()
        entrada["colaborador"]["nome"] = None
        self.assertEqual(
            processar_entrada(entrada),
            EntradaInvalida(erro="campo 'nome' ausente no colaborador"),
        )

    def test_caso41_nome_so_espaco_invalido(self) -> None:
        entrada = entrada_valida()
        entrada["colaborador"]["nome"] = " "
        self.assertEqual(
            processar_entrada(entrada),
            EntradaInvalida(erro="campo 'nome' inválido no colaborador"),
        )

    def test_caso46_ausente_antes_de_invalido(self) -> None:
        entrada = entrada_valida()
        entrada["colaborador"] = {"id": 5, "centro_custo": "x"}
        self.assertEqual(
            processar_entrada(entrada),
            EntradaInvalida(erro="campo 'nome' ausente no colaborador"),
        )

    def test_caso47_inicio_numero(self) -> None:
        entrada = entrada_valida()
        entrada["periodo"]["inicio"] = 20260701
        self.assertEqual(
            processar_entrada(entrada),
            EntradaInvalida(erro="data de início inválida: 20260701"),
        )

    def test_caso14_inicio_fora_da_competencia(self) -> None:
        entrada = entrada_valida()
        entrada["periodo"]["inicio"] = "2026-06-25"
        self.assertEqual(
            processar_entrada(entrada),
            EntradaInvalida(erro="período inválido: início 2026-06-25 fora"
                                 " da competência 2026-07"),
        )

    def test_caso15_inicio_depois_do_fim(self) -> None:
        entrada = entrada_valida()
        entrada["periodo"]["inicio"] = "2026-07-20"
        entrada["periodo"]["fim"] = "2026-07-10"
        self.assertEqual(
            processar_entrada(entrada),
            EntradaInvalida(erro="período inválido: início 2026-07-20"
                                 " posterior ao fim 2026-07-10"),
        )

    def test_caso17_lista_vazia(self) -> None:
        entrada = entrada_valida()
        entrada["despesas"] = []
        self.assertEqual(
            processar_entrada(entrada),
            EntradaInvalida(erro="nenhuma despesa informada"),
        )

    def test_caso23_nota_ausente_nao_assume(self) -> None:
        resultado = processar_entrada(
            entrada_com_despesas(despesa(1, tem_nota_fiscal=AUSENTE)))
        self.assertEqual(resultado.recusadas, [AvaliacaoDespesa(
            1, "d-001",
            [Motivo("campo_ausente", "campo 'tem_nota_fiscal' ausente")])])

    def test_caso26_id_ausente_posicao_3(self) -> None:
        resultado = processar_entrada(entrada_com_despesas(
            despesa(1), despesa(2), despesa(3, id=AUSENTE)))
        self.assertEqual(resultado.recusadas, [AvaliacaoDespesa(
            3, None, [Motivo("campo_ausente", "campo 'id' ausente")])])

    def test_caso38_nota_nula_ausente(self) -> None:
        resultado = processar_entrada(
            entrada_com_despesas(despesa(1, tem_nota_fiscal=None)))
        self.assertEqual(resultado.recusadas, [AvaliacaoDespesa(
            1, "d-001",
            [Motivo("campo_ausente", "campo 'tem_nota_fiscal' ausente")])])

    def test_caso40_descricao_so_espacos(self) -> None:
        resultado = processar_entrada(
            entrada_com_despesas(despesa(1, descricao="   ")))
        self.assertEqual(resultado.recusadas, [AvaliacaoDespesa(
            1, "d-001", [Motivo("campo_vazio", "campo 'descricao' vazio")])])

    def test_caso42_fornecedor_tab_e_quebra(self) -> None:
        resultado = processar_entrada(
            entrada_com_despesas(despesa(1, fornecedor="\t\n")))
        self.assertEqual(resultado.recusadas, [AvaliacaoDespesa(
            1, "d-001", [Motivo("campo_vazio", "campo 'fornecedor' vazio")])])

    def _recusadas_pelo_valor(self, valor: object) -> list:
        return processar_entrada(
            entrada_com_despesas(despesa(1, valor=valor))).recusadas

    def test_caso19_valor_zero(self) -> None:
        self.assertEqual(self._recusadas_pelo_valor(numero("0")), [
            AvaliacaoDespesa(1, "d-001", [
                Motivo("valor_zero", "valor igual a zero")])])

    def test_caso21_tres_casas_sem_arredondar(self) -> None:
        self.assertEqual(self._recusadas_pelo_valor(numero("33.333")), [
            AvaliacaoDespesa(1, "d-001", [Motivo(
                "valor_casas_decimais",
                "valor com mais de duas casas decimais")])])

    def test_caso22_valor_como_texto(self) -> None:
        self.assertEqual(self._recusadas_pelo_valor("45,00"), [
            AvaliacaoDespesa(1, "d-001", [Motivo(
                "tipo_invalido", "campo 'valor' com tipo inválido")])])

    def test_caso25_varios_erros_em_ordem(self) -> None:
        resultado = processar_entrada(entrada_com_despesas(despesa(
            1, data="2026-07-32", valor=numero("0"),
            tem_nota_fiscal=AUSENTE)))
        self.assertEqual(
            [m.codigo for m in resultado.recusadas[0].motivos],
            ["data_invalida", "valor_zero", "campo_ausente"],
        )

    def test_caso48_zero_a_direita_terceira_casa(self) -> None:
        self.assertEqual(self._recusadas_pelo_valor(numero("33.330")), [
            AvaliacaoDespesa(1, "d-001", [Motivo(
                "valor_casas_decimais",
                "valor com mais de duas casas decimais")])])

    def test_caso50_valor_com_expoente(self) -> None:
        self.assertEqual(self._recusadas_pelo_valor(numero("4.5e1")), [
            AvaliacaoDespesa(1, "d-001", [Motivo(
                "tipo_invalido", "campo 'valor' com tipo inválido")])])

    def test_caso27_id_repetido_conteudo_diferente(self) -> None:
        resultado = processar_entrada(entrada_com_despesas(
            despesa(1),
            despesa(2, id="d-003", valor=numero("-45.00")),
            despesa(13),
            despesa(14),
            despesa(5, id="d-003", descricao="Almoco", valor=numero("40.00")),
        ))
        self.assertEqual(resultado.recusadas, [
            AvaliacaoDespesa(2, "d-003", [
                Motivo("valor_negativo", "valor negativo")]),
            AvaliacaoDespesa(5, "d-003", [
                Motivo("id_repetido", "id repetido: d-003")]),
        ])

    def test_caso44_id_repetido_caixa_e_espaco(self) -> None:
        resultado = processar_entrada(entrada_com_despesas(
            despesa(1, id="d-003"), despesa(2), despesa(13),
            despesa(4, id="D-003 ")))
        self.assertEqual(resultado.recusadas, [AvaliacaoDespesa(
            4, "D-003 ", [Motivo("id_repetido", "id repetido: d-003")])])

    def test_caso35_categoria_com_acento(self) -> None:
        resultado = processar_entrada(
            entrada_com_despesas(despesa(1, categoria="alimentação")))
        self.assertEqual(
            [m.codigo for m in resultado.recusadas[0].motivos],
            ["categoria_nao_reconhecida"],
        )

    def test_caso36_categoria_espacos_maiusculas(self) -> None:
        avaliacao = avaliar_entrada(
            entrada_com_despesas(despesa(1, categoria=" Hospedagem ")))[0]
        self.assertEqual(avaliacao.motivos, [])
        self.assertEqual(avaliacao.despesa.categoria, "hospedagem")

    def test_caso43_categoria_quebra_de_linha(self) -> None:
        avaliacao = avaliar_entrada(
            entrada_com_despesas(despesa(1, categoria="alimentacao\n")))[0]
        self.assertEqual(avaliacao.motivos, [])
        self.assertEqual(avaliacao.despesa.categoria, "alimentacao")

    def test_caso12_ultimo_dia_do_periodo(self) -> None:
        resultado = processar_entrada(entrada_com_despesas(
            despesa(1, categoria="alimentacao", data="2026-07-31")))
        self.assertEqual(resultado.recusadas, [])

    def test_caso13_subperiodo_do_mes(self) -> None:
        entrada = entrada_com_despesas(despesa(1, data="2026-07-20"))
        entrada["periodo"]["fim"] = "2026-07-15"
        self.assertEqual(
            [m.codigo for m in processar_entrada(entrada).recusadas[0].motivos],
            ["fora_do_periodo"],
        )

    def test_caso24_data_inexistente_sem_periodo(self) -> None:
        resultado = processar_entrada(
            entrada_com_despesas(despesa(1, data="2026-02-30")))
        self.assertEqual(resultado.recusadas, [AvaliacaoDespesa(
            1, "d-001", [Motivo("data_invalida", "data inválida: 2026-02-30")])])


if __name__ == "__main__":
    unittest.main()
