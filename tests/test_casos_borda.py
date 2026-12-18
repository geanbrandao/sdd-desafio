"""§7 da spec — um teste por caso de borda (casos 1 a 51 e 59 a 79)."""

import unittest
from decimal import Decimal

from reembolso.leitura import ler_arquivo
from reembolso.modelo import (
    AvaliacaoDespesa,
    EntradaInvalida,
    Motivo,
    Processado,
)
from tests.apoio import (
    AUSENTE,
    RAIZ,
    avaliar_entrada,
    despesa,
    entrada_com_despesas,
    entrada_valida,
    gravado,
    grupos,
    lido,
    numero,
    processar_entrada,
    processar_texto,
    situacoes,
)


POLITICA_V4 = RAIZ / "exemplos" / "envelope" / "politica-v4.json"


class TestSecao7Cabecalho(unittest.TestCase):
    def test_secao7_entrada_base_fora_da_politica(self) -> None:
        # §7: "salvo indicação, colaborador de centro de custo fora da
        # política"; comparação normalizada como na RN-014.
        politica = ler_arquivo(str(POLITICA_V4))
        centros = {c.strip().lower() for c in politica["centros_custo"]}
        base = entrada_valida()["colaborador"]["centro_custo"]
        self.assertNotIn(base.strip().lower(), centros)
        self.assertEqual(
            entrada_com_despesas(despesa(1))["colaborador"]["centro_custo"],
            base,
        )
        self.assertEqual(
            entrada_com_despesas(despesa(1), centro_custo="CC-ADM")
            ["colaborador"]["centro_custo"],
            "CC-ADM",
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

    def _codigos(self, *despesas: object) -> list:
        """(posição, códigos dos motivos) de cada despesa recusada."""
        resultado = processar_entrada(entrada_com_despesas(*despesas))
        return [(a.posicao, [m.codigo for m in a.motivos])
                for a in resultado.recusadas]

    def test_caso28_id_repetido_conteudo_igual(self) -> None:
        self.assertEqual(self._codigos(despesa(1), despesa(1)),
                         [(2, ["id_repetido"])])

    def test_caso29_duplicata(self) -> None:
        resultado = processar_entrada(entrada_com_despesas(
            despesa(1, descricao="Almoco"), despesa(2, descricao="Almoco")))
        self.assertEqual(resultado.recusadas, [AvaliacaoDespesa(
            2, "d-002", [Motivo("duplicata", "duplicata de d-001")])])

    def test_caso30_duplicata_categoria_caixa(self) -> None:
        self.assertEqual(
            self._codigos(
                despesa(1, descricao="Almoco", categoria="alimentacao"),
                despesa(2, descricao="Almoco", categoria="ALIMENTACAO ")),
            [(2, ["duplicata"])],
        )

    def test_caso31_duplicata_45_e_45_00(self) -> None:
        self.assertEqual(
            self._codigos(
                despesa(1, descricao="Almoco", valor=numero("45")),
                despesa(2, descricao="Almoco", valor=numero("45.00"))),
            [(2, ["duplicata"])],
        )

    def test_caso32_descricao_caixa_nao_duplicata(self) -> None:
        self.assertEqual(
            self._codigos(despesa(1, descricao="Almoco"),
                          despesa(2, descricao="almoco")),
            [],
        )

    def test_caso33_duplicatas_com_erro_de_formato(self) -> None:
        negativo = numero("-45.00")
        self.assertEqual(
            self._codigos(despesa(1, descricao="Almoco", valor=negativo),
                          despesa(2, descricao="Almoco", valor=negativo)),
            [(1, ["valor_negativo"]), (2, ["valor_negativo"])],
        )

    def test_caso34_duplicata_fora_do_periodo(self) -> None:
        self.assertEqual(
            self._codigos(
                despesa(1, descricao="Almoco", data="2026-04-15"),
                despesa(2, descricao="Almoco", data="2026-04-15")),
            [(1, ["fora_do_periodo"]), (2, ["fora_do_periodo", "duplicata"])],
        )

    def test_caso51_id_repetido_e_duplicata(self) -> None:
        resultado = processar_entrada(entrada_com_despesas(
            despesa(1, id="x", descricao="Almoco"),
            despesa(2, id="y", descricao="Almoco"),
            despesa(3, id="x", descricao="Almoco")))
        self.assertEqual(resultado.recusadas, [
            AvaliacaoDespesa(2, "y", [
                Motivo("duplicata", "duplicata de x")]),
            AvaliacaoDespesa(3, "x", [
                Motivo("id_repetido", "id repetido: x"),
                Motivo("duplicata", "duplicata de x")]),
        ])

    def test_caso37_categoria_e_periodo_errados(self) -> None:
        self.assertEqual(
            self._codigos(despesa(1, categoria="coworking", data="2026-04-15")),
            [(1, ["categoria_nao_reconhecida", "fora_do_periodo"])],
        )

    def test_caso02_nota_em_100_01(self) -> None:
        self.assertEqual(
            situacoes(despesa(
                1, categoria="transporte_urbano", valor=numero("100.01"),
                tem_nota_fiscal=False)),
            {("2026-07-03", "transporte_urbano"):
                ("recusado", Decimal("0.00"))},
        )

    def test_caso03_soma_cruza_categorias(self) -> None:
        self.assertEqual(
            situacoes(
                despesa(1, categoria="alimentacao", valor=numero("50.00")),
                despesa(2, categoria="transporte_urbano",
                        valor=numero("60.00"), tem_nota_fiscal=False),
            ),
            {
                ("2026-07-03", "alimentacao"): ("recusado", Decimal("0.00")),
                ("2026-07-03", "transporte_urbano"):
                    ("recusado", Decimal("0.00")),
            },
        )

    def test_caso04_soma_usa_valor_informado(self) -> None:
        g = grupos(
            despesa(1, valor=numero("72.50"), tem_nota_fiscal=False),
            despesa(2, valor=numero("38.00"), tem_nota_fiscal=False),
        )[("2026-07-03", "alimentacao")]
        self.assertEqual(g.valor_informado, Decimal("110.50"))
        self.assertEqual(g.situacao, "recusado")
        self.assertEqual(g.valor_reembolsavel, Decimal("0.00"))

    def test_caso01_nota_em_exatamente_100(self) -> None:
        self.assertEqual(
            situacoes(despesa(
                1, categoria="transporte_urbano", valor=numero("100.00"),
                tem_nota_fiscal=False)),
            {("2026-07-03", "transporte_urbano"):
                ("parcial", Decimal("80.00"))},
        )

    def test_caso05_recusada_fora_da_soma(self) -> None:
        resultado = processar_entrada(entrada_com_despesas(
            despesa(1, valor=numero("60.00")),
            despesa(2, categoria="coworking", valor=numero("50.00"),
                    tem_nota_fiscal=False),
        ))
        self.assertEqual([a.posicao for a in resultado.recusadas], [2])
        [grupo] = resultado.grupos
        self.assertEqual(grupo.valor_informado, Decimal("60.00"))
        self.assertEqual(
            (grupo.situacao, grupo.valor_reembolsavel),
            ("integral", Decimal("60.00")),
        )

    def test_caso06_soma_no_limite(self) -> None:
        self.assertEqual(
            situacoes(despesa(1, valor=numero("60.00"))),
            {("2026-07-03", "alimentacao"): ("integral", Decimal("60.00"))},
        )

    def test_caso07_varios_itens_acima_do_limite(self) -> None:
        resultado = processar_entrada(entrada_com_despesas(
            despesa(1, valor=numero("40.00")),
            despesa(2, valor=numero("30.00")),
        ))
        self.assertEqual(resultado.recusadas, [])
        [grupo] = resultado.grupos
        self.assertEqual(
            (grupo.situacao, grupo.valor_reembolsavel),
            ("parcial", Decimal("60.00")),
        )

    def test_caso08_hospedagem_varias_diarias(self) -> None:
        self.assertEqual(
            situacoes(despesa(1, categoria="hospedagem",
                              descricao="Hotel Rio - 2 diarias",
                              valor=numero("480.00"))),
            {("2026-07-03", "hospedagem"): ("parcial", Decimal("250.00"))},
        )

    def test_caso09_duas_hospedagens(self) -> None:
        self.assertEqual(
            situacoes(
                despesa(1, categoria="hospedagem", valor=numero("200.00")),
                despesa(2, categoria="hospedagem", valor=numero("100.00")),
            ),
            {("2026-07-03", "hospedagem"): ("parcial", Decimal("250.00"))},
        )

    def test_caso20_estorno_nao_abate(self) -> None:
        resultado = processar_entrada(entrada_com_despesas(
            despesa(1, categoria="transporte_urbano", valor=numero("80.00")),
            despesa(2, categoria="transporte_urbano", valor=numero("-45.00")),
        ))
        self.assertEqual(
            [(a.posicao, [m.codigo for m in a.motivos])
             for a in resultado.recusadas],
            [(2, ["valor_negativo"])],
        )
        [grupo] = resultado.grupos
        self.assertEqual(grupo.valor_informado, Decimal("80.00"))
        self.assertEqual(
            (grupo.situacao, grupo.valor_reembolsavel),
            ("integral", Decimal("80.00")),
        )

    def test_caso49_soma_exata_100_nao_exige_nota(self) -> None:
        self.assertEqual(
            situacoes(
                despesa(1, categoria="alimentacao", valor=numero("5.12"),
                        tem_nota_fiscal=False),
                despesa(2, categoria="transporte_urbano",
                        valor=numero("71.51"), tem_nota_fiscal=False),
                despesa(3, categoria="hospedagem", valor=numero("23.37"),
                        tem_nota_fiscal=False),
            ),
            {
                ("2026-07-03", "alimentacao"): ("integral", Decimal("5.12")),
                ("2026-07-03", "transporte_urbano"):
                    ("integral", Decimal("71.51")),
                ("2026-07-03", "hospedagem"): ("integral", Decimal("23.37")),
            },
        )

    def test_caso10_viagem_nao_amplia(self) -> None:
        self.assertEqual(
            situacoes(
                despesa(1, categoria="hospedagem", valor=numero("200.00")),
                despesa(2, categoria="alimentacao", valor=numero("85.00")),
            )[("2026-07-03", "alimentacao")],
            ("parcial", Decimal("60.00")),
        )

    def test_caso11_fim_de_semana(self) -> None:
        self.assertEqual(
            situacoes(despesa(1, data="2026-07-18", valor=numero("47.20"))),
            {("2026-07-18", "alimentacao"): ("integral", Decimal("47.20"))},
        )

    def test_caso45_valor_de_mil_na_justificativa(self) -> None:
        g = grupos(despesa(1, categoria="hospedagem",
                           valor=numero("1480.00")))
        self.assertEqual(
            g[("2026-07-03", "hospedagem")].justificativa,
            "soma R$ 1.480,00 acima do limite de R$ 250,00; "
            "reembolsado o limite",
        )

    def test_caso59_cc_adm_hospedagem_da_padrao(self) -> None:
        self.assertEqual(
            situacoes(despesa(1, categoria="hospedagem",
                              valor=numero("300.00")),
                      centro_custo="CC-ADM"),
            {("2026-07-03", "hospedagem"): ("parcial", Decimal("250.00"))},
        )

    def test_caso60_centro_custo_caixa_e_espaco(self) -> None:
        resultado = processar_entrada(entrada_com_despesas(
            despesa(1, valor=numero("95.00")), centro_custo=" cc-comercial "))
        assert isinstance(resultado, Processado), resultado
        [grupo] = resultado.grupos
        self.assertEqual((grupo.situacao, grupo.valor_reembolsavel),
                         ("parcial", Decimal("90.00")))
        self.assertEqual(resultado.colaborador["centro_custo"],
                         " cc-comercial ")

    def test_caso61_centro_custo_fora_da_politica(self) -> None:
        self.assertEqual(
            situacoes(despesa(1, valor=numero("58.00")),
                      centro_custo="CC-SUPORTE-N2"),
            {("2026-07-03", "alimentacao"): ("integral", Decimal("58.00"))},
        )

    def test_caso62_categoria_de_outro_centro_de_custo(self) -> None:
        resultado = processar_entrada(entrada_com_despesas(
            despesa(1, categoria="representacao", valor=numero("190.00")),
            centro_custo="CC-SUPORTE-N2"))
        self.assertEqual(resultado.recusadas, [AvaliacaoDespesa(
            1, "d-001", [Motivo(
                "categoria_fora_do_centro_de_custo",
                "categoria 'representacao' não reembolsável no centro de "
                "custo CC-SUPORTE-N2")])])

    def test_caso63_categoria_inexistente_lista_com_representacao(
            self) -> None:
        resultado = processar_entrada(entrada_com_despesas(
            despesa(1, categoria="coworking"), centro_custo="CC-COMERCIAL"))
        self.assertEqual(resultado.recusadas, [AvaliacaoDespesa(
            1, "d-001", [Motivo(
                "categoria_nao_reconhecida",
                "categoria 'coworking' não reconhecida; categorias aceitas: "
                "alimentacao, transporte_urbano, hospedagem, representacao")])])

    def test_caso64_categoria_com_limite_zero(self) -> None:
        resultado = processar_entrada(entrada_com_despesas(
            despesa(1, categoria="hospedagem", valor=numero("480.00")),
            centro_custo="CC-ENG-PLATAFORMA"))
        self.assertEqual(
            [(a.posicao, [m.codigo for m in a.motivos])
             for a in resultado.recusadas],
            [(1, ["categoria_fora_do_centro_de_custo"])],
        )
        self.assertEqual(resultado.grupos, [])

    def test_caso65_limite_zero_fora_da_soma_da_nota(self) -> None:
        resultado = processar_entrada(entrada_com_despesas(
            despesa(1, categoria="hospedagem", valor=numero("300.00")),
            despesa(2, categoria="alimentacao", valor=numero("50.00"),
                    tem_nota_fiscal=False),
            centro_custo="CC-ENG-PLATAFORMA"))
        self.assertEqual([a.posicao for a in resultado.recusadas], [1])
        [grupo] = resultado.grupos
        self.assertEqual(
            (grupo.categoria, grupo.valor_informado, grupo.situacao,
             grupo.valor_reembolsavel),
            ("alimentacao", Decimal("50.00"), "integral", Decimal("50.00")),
        )

    def test_caso66_moeda_sem_taxa(self) -> None:
        resultado = processar_entrada(entrada_com_despesas(
            despesa(1, data="2026-07-21", moeda="GBP", valor=numero("55.00")),
            despesa(2, data="2026-07-21", valor=numero("50.00"),
                    tem_nota_fiscal=False),
        ))
        self.assertEqual(resultado.recusadas, [AvaliacaoDespesa(
            1, "d-001", [Motivo("moeda_sem_cotacao",
                                "sem taxa de câmbio para GBP em 2026-07-21")])])
        # Fora das somas: R$ 50,00 na data, nota não exigida.
        self.assertEqual(
            [(g.valor_informado, g.situacao) for g in resultado.grupos],
            [(Decimal("50.00"), "integral")],
        )

    def test_caso67_moeda_ausente_ou_nula(self) -> None:
        for moeda in (AUSENTE, None):
            with self.subTest(moeda=moeda):
                [grupo] = grupos(despesa(
                    1, data="2026-07-01", moeda=moeda,
                    valor=numero("45.00"))).values()
                [aceita] = grupo.despesas
                self.assertEqual(
                    (aceita.moeda, aceita.taxa, aceita.valor_em_reais),
                    ("BRL", None, Decimal("45.00")),
                )

    def test_caso68_moeda_minuscula(self) -> None:
        [grupo] = grupos(despesa(1, data="2026-07-14", moeda="eur",
                                 valor=numero("10.00"))).values()
        [aceita] = grupo.despesas
        self.assertEqual(
            (aceita.moeda, aceita.taxa.literal, aceita.valor_em_reais),
            ("EUR", "5.93", Decimal("59.30")),
        )

    def test_caso70_estrangeira_fim_de_semana(self) -> None:
        [grupo] = grupos(despesa(4, data="2026-07-18", moeda="EUR",
                                 valor=numero("30.00"))).values()
        [aceita] = grupo.despesas
        self.assertEqual(
            (aceita.taxa.literal, aceita.taxa.data.isoformat(),
             aceita.valor_em_reais),
            ("5.96", "2026-07-17", Decimal("178.80")),
        )

    def test_caso71_estrangeira_antes_da_primeira_taxa(self) -> None:
        resultado = processar_entrada(entrada_com_despesas(
            despesa(1, data="2026-07-10", moeda="USD")))
        self.assertEqual(resultado.recusadas, [AvaliacaoDespesa(
            1, "d-001", [Motivo("moeda_sem_cotacao",
                                "sem taxa de câmbio para USD em 2026-07-10")])])

    def test_caso72_conversao_meio_centavo(self) -> None:
        [grupo] = grupos(despesa(1, data="2026-07-13", moeda="USD",
                                 valor=numero("10.75"))).values()
        self.assertEqual(grupo.despesas[0].valor_em_reais, Decimal("58.27"))

    def test_caso73_conversao_abaixo_do_meio(self) -> None:
        [grupo] = grupos(despesa(1, data="2026-07-15", moeda="EUR",
                                 valor=numero("14.55"))).values()
        self.assertEqual(grupo.despesas[0].valor_em_reais, Decimal("85.55"))

    def test_caso74_nota_com_despesa_estrangeira(self) -> None:
        resultado = processar_entrada(entrada_com_despesas(
            despesa(5, data="2026-07-20", categoria="transporte_urbano",
                    moeda="USD", valor=numero("40.00"), tem_nota_fiscal=False),
            centro_custo="CC-COMERCIAL"))
        [grupo] = resultado.grupos
        self.assertEqual(
            (grupo.situacao, grupo.valor_reembolsavel),
            ("recusado", Decimal("0.00")),
        )
        self.assertEqual(
            grupo.justificativa,
            "nota fiscal obrigatória na data 2026-07-20 (soma da data "
            "R$ 220,00 acima de R$ 100,00) e ausente em: d-005",
        )

    def test_caso69_moeda_que_nao_e_texto(self) -> None:
        resultado = processar_entrada(entrada_com_despesas(
            despesa(1, moeda=numero("978"))))
        self.assertEqual(resultado.recusadas, [AvaliacaoDespesa(
            1, "d-001", [Motivo("tipo_invalido",
                                "campo 'moeda' com tipo inválido")])])

    def test_caso75_despesa_estrangeira_na_saida(self) -> None:
        [grupo] = lido(gravado(despesa(
            4, data="2026-07-18", moeda="EUR", valor=numero("30.00"))))["grupos"]
        [saida] = grupo["despesas"]
        self.assertEqual(
            (saida["moeda"], saida["taxa"], saida["data_taxa"],
             saida["valor_em_reais"]),
            ("EUR", Decimal("5.96"), "2026-07-17", Decimal("178.80")),
        )
        self.assertEqual(grupo["valor_informado"], Decimal("178.80"))

    def test_caso76_despesa_em_reais_na_saida(self) -> None:
        [grupo] = lido(gravado(despesa(1, valor=numero("45.00"))))["grupos"]
        [saida] = grupo["despesas"]
        self.assertEqual(saida["moeda"], "BRL")
        self.assertEqual(saida["valor_em_reais"], saida["valor"])
        self.assertNotIn("taxa", saida)
        self.assertNotIn("data_taxa", saida)

    def test_caso77_tabela_padrao_na_saida(self) -> None:
        resultado = processar_entrada(entrada_com_despesas(
            despesa(1),
            despesa(2, data="2026-07-04", categoria="transporte_urbano"),
            despesa(3, data="2026-07-05", categoria="hospedagem"),
            centro_custo="CC-SUPORTE-N2"))
        assert isinstance(resultado, Processado), resultado
        self.assertEqual(resultado.tabela, "padrao")
        self.assertEqual([g.origem_limite for g in resultado.grupos],
                         ["padrao", "padrao", "padrao"])

    def test_caso78_tabela_mista(self) -> None:
        resultado = processar_entrada(entrada_com_despesas(
            despesa(1, valor=numero("40.00")),
            despesa(2, data="2026-07-04", categoria="hospedagem",
                    valor=numero("300.00")),
            centro_custo="CC-ADM"))
        assert isinstance(resultado, Processado), resultado
        self.assertEqual(resultado.tabela, "CC-ADM")
        self.assertEqual(
            [(g.categoria, g.origem_limite, g.limite)
             for g in resultado.grupos],
            [("alimentacao", "centro_custo", Decimal("45.00")),
             ("hospedagem", "padrao", Decimal("250.00"))],
        )

    def test_caso79_competencia_anterior_a_vigencia(self) -> None:
        self.assertIn('"vigencia": "2026-07-01"',
                      POLITICA_V4.read_text(encoding="utf-8"))
        entrada = entrada_com_despesas(despesa(1, data="2026-06-10"))
        entrada["periodo"] = {"competencia": "2026-06",
                              "inicio": "2026-06-01", "fim": "2026-06-30"}
        resultado = processar_entrada(entrada)
        assert isinstance(resultado, Processado), resultado
        self.assertEqual(resultado.recusadas, [])
        self.assertEqual(
            [(g.data.isoformat(), g.situacao, g.valor_reembolsavel)
             for g in resultado.grupos],
            [("2026-06-10", "integral", Decimal("45.00"))],
        )


if __name__ == "__main__":
    unittest.main()
