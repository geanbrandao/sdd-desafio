"""RN-014 — Tabela de limites do colaborador (AMB-031, AMB-033, AMB-039),
com `exemplos/envelope/politica-v4.json`."""

import unittest
from decimal import Decimal
from typing import Any, Dict

from reembolso.modelo import Motivo, Processado
from tests.apoio import (
    despesa,
    entrada_com_despesas,
    gravado,
    lido,
    numero,
    processar_entrada,
)


def processado(centro_custo: str, *despesas: Any) -> Processado:
    resultado = processar_entrada(
        entrada_com_despesas(*despesas, centro_custo=centro_custo))
    assert isinstance(resultado, Processado), resultado
    return resultado


def uma_por_data(*categorias: str) -> Any:
    """Uma despesa por categoria, cada uma numa data própria."""
    return [despesa(n, data="2026-07-{:02d}".format(n), categoria=categoria)
            for n, categoria in enumerate(categorias, 1)]


def limites(centro_custo: str, *categorias: str) -> Dict[str, Decimal]:
    """Categoria → `limite` do seu grupo."""
    resultado = processado(centro_custo, *uma_por_data(*categorias))
    return {g.categoria: g.limite for g in resultado.grupos}


def origens(resultado: Processado) -> Dict[str, str]:
    """Categoria → `origem_limite` do seu grupo."""
    return {g.categoria: g.origem_limite for g in resultado.grupos}


class TestRN014TabelaColaborador(unittest.TestCase):
    def test_rn014_cc_comercial_limites(self) -> None:
        self.assertEqual(
            limites("CC-COMERCIAL", "alimentacao", "transporte_urbano",
                    "hospedagem", "representacao"),
            {
                "alimentacao": Decimal("90.00"),
                "transporte_urbano": Decimal("150.00"),
                "hospedagem": Decimal("400.00"),
                "representacao": Decimal("300.00"),
            },
        )

    def test_rn014_cc_adm_hospedagem_da_padrao(self) -> None:
        self.assertEqual(
            limites("CC-ADM", "alimentacao", "transporte_urbano",
                    "hospedagem"),
            {
                "alimentacao": Decimal("45.00"),
                "transporte_urbano": Decimal("60.00"),
                "hospedagem": Decimal("250.00"),
            },
        )

    def test_rn014_sem_entrada_usa_padrao(self) -> None:
        self.assertEqual(
            limites("CC-SUPORTE-N2", "alimentacao", "transporte_urbano",
                    "hospedagem"),
            {
                "alimentacao": Decimal("60.00"),
                "transporte_urbano": Decimal("80.00"),
                "hospedagem": Decimal("250.00"),
            },
        )

    def test_rn014_eng_plataforma_alimentacao_75_transporte_80(self) -> None:
        self.assertEqual(
            limites("CC-ENG-PLATAFORMA", "alimentacao", "transporte_urbano"),
            {
                "alimentacao": Decimal("75.00"),
                "transporte_urbano": Decimal("80.00"),
            },
        )

    def test_rn014_eng_plataforma_hospedagem_nao_reembolsavel(self) -> None:
        # Limite zero no centro de custo; a `padrao` (R$ 250,00) não vale.
        resultado = processado("CC-ENG-PLATAFORMA", despesa(
            1, categoria="hospedagem", valor=numero("200.00")))
        self.assertEqual(resultado.grupos, [])
        [recusada] = resultado.recusadas
        self.assertEqual(recusada.motivos, [Motivo(
            "categoria_fora_do_centro_de_custo",
            "categoria 'hospedagem' não reembolsável no centro de custo "
            "CC-ENG-PLATAFORMA")])

    def test_rn014_sem_entrada_representacao_nao_reembolsavel(self) -> None:
        resultado = processado("CC-SUPORTE-N2", despesa(
            1, categoria="representacao", valor=numero("100.00")))
        self.assertEqual(resultado.grupos, [])
        [recusada] = resultado.recusadas
        self.assertEqual([m.codigo for m in recusada.motivos],
                         ["categoria_fora_do_centro_de_custo"])

    def test_rn014_centro_custo_normalizado_saida_como_veio(self) -> None:
        saida = lido(gravado(despesa(1), centro_custo=" cc-comercial "))
        self.assertEqual(saida["colaborador"]["centro_custo"],
                         " cc-comercial ")
        self.assertEqual(saida["tabela"], "CC-COMERCIAL")
        [grupo] = saida["grupos"]
        self.assertEqual(grupo["limite"], Decimal("90.00"))

    def test_rn014_sem_entrada_tabela_e_origem_padrao(self) -> None:
        resultado = processado("CC-SUPORTE-N2", *uma_por_data(
            "alimentacao", "transporte_urbano", "hospedagem"))
        self.assertEqual(resultado.tabela, "padrao")
        self.assertEqual(origens(resultado), {
            "alimentacao": "padrao",
            "transporte_urbano": "padrao",
            "hospedagem": "padrao",
        })

    def test_rn014_cc_adm_origem_por_grupo(self) -> None:
        resultado = processado(
            "CC-ADM", *uma_por_data("alimentacao", "hospedagem"))
        self.assertEqual(resultado.tabela, "CC-ADM")
        self.assertEqual(origens(resultado), {
            "alimentacao": "centro_custo",
            "hospedagem": "padrao",
        })


if __name__ == "__main__":
    unittest.main()
