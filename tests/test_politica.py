"""§4.4 — forma do arquivo de política; plan DT-013 (Politica com nomes
normalizados e como no arquivo)."""

import copy
import unittest
from decimal import Decimal
from typing import Any, Dict

from reembolso import mensagens, politica
from reembolso.leitura import Ilegivel, ler_arquivo, ler_texto
from reembolso.modelo import ProblemaArquivo
from reembolso.politica import CategoriaPolitica, Politica, TabelaCentroCusto
from tests.apoio import AUSENTE, RAIZ, ler_json, numero

POLITICA_V4 = RAIZ / "exemplos" / "envelope" / "politica-v4.json"

_BASE: Dict[str, Any] = {
    "padrao": {
        "alimentacao": {"limite": numero("60.00")},
        "transporte_urbano": {"limite": numero("80.00")},
    },
    "centros_custo": {
        "CC-ADM": {"alimentacao": {"limite": numero("45.00")}},
    },
    "nota_fiscal_obrigatoria_acima_de": numero("100.00"),
}


def base() -> Dict[str, Any]:
    return copy.deepcopy(_BASE)


def validar(dados: Dict[str, Any]) -> Any:
    return politica.validar(ler_json(dados))


def problema(lugar: str, molde: str) -> ProblemaArquivo:
    return ProblemaArquivo(mensagens.PROBLEMA_NO_ARQUIVO.format(
        lugar=lugar, problema=molde))


class TestSecao44Politica(unittest.TestCase):
    def test_secao44_politica_v4_valida(self) -> None:
        def c(nome: str, limite: str) -> CategoriaPolitica:
            return CategoriaPolitica(nome, Decimal(limite))

        esperada = Politica(
            padrao={
                "alimentacao": c("alimentacao", "60.00"),
                "transporte_urbano": c("transporte_urbano", "80.00"),
                "hospedagem": c("hospedagem", "250.00"),
            },
            centros_custo={
                "cc-eng-plataforma": TabelaCentroCusto("CC-ENG-PLATAFORMA", {
                    "alimentacao": c("alimentacao", "75.00"),
                    "transporte_urbano": c("transporte_urbano", "80.00"),
                    "hospedagem": c("hospedagem", "0.00"),
                }),
                "cc-comercial": TabelaCentroCusto("CC-COMERCIAL", {
                    "alimentacao": c("alimentacao", "90.00"),
                    "transporte_urbano": c("transporte_urbano", "150.00"),
                    "hospedagem": c("hospedagem", "400.00"),
                    "representacao": c("representacao", "300.00"),
                }),
                "cc-adm": TabelaCentroCusto("CC-ADM", {
                    "alimentacao": c("alimentacao", "45.00"),
                    "transporte_urbano": c("transporte_urbano", "60.00"),
                }),
            },
            limiar_nota_fiscal=Decimal("100.00"),
        )
        lida = politica.validar(ler_arquivo(str(POLITICA_V4)))
        self.assertEqual(lida, esperada)
        # ordem do arquivo (RN-004: lista de aceitas e ordem dos grupos)
        assert isinstance(lida, Politica)
        self.assertEqual(list(lida.padrao),
                         ["alimentacao", "transporte_urbano", "hospedagem"])
        self.assertEqual(list(lida.centros_custo),
                         ["cc-eng-plataforma", "cc-comercial", "cc-adm"])

    def test_secao44_politica_ilegivel(self) -> None:
        ilegivel = ProblemaArquivo(mensagens.PROBLEMA_ARQUIVO_ILEGIVEL)
        for documento in (
            Ilegivel(),                              # inexistente, não UTF-8
            ler_arquivo(str(RAIZ / "nao-existe.json")),
            ler_texto("padrao: alimentacao 60"),     # não é JSON
            ler_texto('{"nota_fiscal_obrigatoria_acima_de": NaN}'),
            ler_texto("[1, 2]"),                     # raiz não é objeto
        ):
            with self.subTest(documento=documento):
                self.assertEqual(politica.validar(documento), ilegivel)

    def test_secao44_politica_raiz_padrao_e_centros_invalidos(self) -> None:
        casos = []
        for campo in ("padrao", "centros_custo"):
            for valor, molde in (
                (AUSENTE, mensagens.PROBLEMA_AUSENTE),
                (None, mensagens.PROBLEMA_AUSENTE),
                (["alimentacao"], mensagens.PROBLEMA_NAO_OBJETO),
                ("x", mensagens.PROBLEMA_NAO_OBJETO),
            ):
                casos.append((campo, valor, campo, molde))
        casos += [
            ("padrao", {}, "padrao", mensagens.PROBLEMA_SEM_CATEGORIA),
            ("centros_custo", {"CC-ADM": {}}, "centros_custo.CC-ADM",
             mensagens.PROBLEMA_SEM_CATEGORIA),
            ("centros_custo", {"CC-ADM": numero("45.00")},
             "centros_custo.CC-ADM", mensagens.PROBLEMA_NAO_OBJETO),
        ]
        for campo, valor, lugar, molde in casos:
            with self.subTest(campo=campo, valor=valor):
                dados = base()
                if valor is AUSENTE:
                    del dados[campo]
                else:
                    dados[campo] = valor
                self.assertEqual(validar(dados), problema(lugar, molde))
        # centros_custo vazio é objeto: válido (§4.4 não pede centro algum)
        dados = base()
        dados["centros_custo"] = {}
        self.assertIsInstance(validar(dados), Politica)

    def test_secao44_politica_categoria_invalida(self) -> None:
        casos = [
            ("padrao", "", {"limite": numero("10.00")}, "padrao",
             mensagens.PROBLEMA_NOME_VAZIO),
            ("padrao", " \t\n", {"limite": numero("10.00")}, "padrao",
             mensagens.PROBLEMA_NOME_VAZIO),
            ("padrao", "hospedagem", numero("250.00"), "padrao.hospedagem",
             mensagens.PROBLEMA_NAO_OBJETO),
            ("padrao", "hospedagem", {"periodicidade": "diaria"},
             "padrao.hospedagem.limite", mensagens.PROBLEMA_AUSENTE),
            ("padrao", "hospedagem", {"limite": None},
             "padrao.hospedagem.limite", mensagens.PROBLEMA_AUSENTE),
            ("padrao", "hospedagem", {"limite": "250.00"},
             "padrao.hospedagem.limite", mensagens.PROBLEMA_NAO_NUMERO),
            ("padrao", "hospedagem", {"limite": True},
             "padrao.hospedagem.limite", mensagens.PROBLEMA_NAO_NUMERO),
            ("CC-ADM", "", {"limite": numero("10.00")},
             "centros_custo.CC-ADM", mensagens.PROBLEMA_NOME_VAZIO),
            ("CC-ADM", "hospedagem", {"limite": "x"},
             "centros_custo.CC-ADM.hospedagem.limite",
             mensagens.PROBLEMA_NAO_NUMERO),
        ]
        for tabela, nome, valor, lugar, molde in casos:
            with self.subTest(tabela=tabela, nome=nome, valor=valor):
                dados = base()
                if tabela == "padrao":
                    dados["padrao"][nome] = valor
                else:
                    dados["centros_custo"][tabela][nome] = valor
                self.assertEqual(validar(dados), problema(lugar, molde))

    def test_secao44_politica_limite_negativo_casas_expoente_invalido(
        self,
    ) -> None:
        for literal, molde in (
            ("-45.00", mensagens.PROBLEMA_NEGATIVO),
            ("45.001", mensagens.PROBLEMA_CASAS_DECIMAIS),
            ("45.000", mensagens.PROBLEMA_CASAS_DECIMAIS),  # como escrito
            ("4.5e1", mensagens.PROBLEMA_EXPOENTE),
            ("45E0", mensagens.PROBLEMA_EXPOENTE),
        ):
            for tabela in ("padrao", "CC-ADM"):
                with self.subTest(literal=literal, tabela=tabela):
                    dados = base()
                    if tabela == "padrao":
                        dados["padrao"]["alimentacao"]["limite"] = (
                            numero(literal))
                        lugar = "padrao.alimentacao.limite"
                    else:
                        dados["centros_custo"]["CC-ADM"]["alimentacao"][
                            "limite"] = numero(literal)
                        lugar = "centros_custo.CC-ADM.alimentacao.limite"
                    self.assertEqual(validar(dados), problema(lugar, molde))

    def test_secao44_politica_limite_zero_valido(self) -> None:
        for literal in ("0", "0.00", "0.0"):
            with self.subTest(literal=literal):
                dados = base()
                dados["centros_custo"]["CC-ADM"]["hospedagem"] = {
                    "limite": numero(literal)}
                lida = validar(dados)
                assert isinstance(lida, Politica), lida
                self.assertEqual(
                    lida.centros_custo["cc-adm"].categorias["hospedagem"],
                    CategoriaPolitica("hospedagem", Decimal("0")),
                )
        for valido in ("54.9", "54.90", "89"):
            with self.subTest(literal=valido):
                dados = base()
                dados["padrao"]["alimentacao"]["limite"] = numero(valido)
                self.assertIsInstance(validar(dados), Politica)

    def test_secao44_politica_limiar_invalido(self) -> None:
        lugar = "nota_fiscal_obrigatoria_acima_de"
        for valor, molde in (
            (AUSENTE, mensagens.PROBLEMA_AUSENTE),
            (None, mensagens.PROBLEMA_AUSENTE),
            ("100.00", mensagens.PROBLEMA_NAO_NUMERO),
            (False, mensagens.PROBLEMA_NAO_NUMERO),
            (numero("-0.01"), mensagens.PROBLEMA_NEGATIVO),
            (numero("100.000"), mensagens.PROBLEMA_CASAS_DECIMAIS),
            (numero("1e2"), mensagens.PROBLEMA_EXPOENTE),
        ):
            with self.subTest(valor=valor):
                dados = base()
                if valor is AUSENTE:
                    del dados[lugar]
                else:
                    dados[lugar] = valor
                self.assertEqual(validar(dados), problema(lugar, molde))
        dados = base()
        dados[lugar] = numero("0")  # maior ou igual a zero (§4.4)
        lida = validar(dados)
        assert isinstance(lida, Politica), lida
        self.assertEqual(lida.limiar_nota_fiscal, Decimal("0"))

    def test_secao44_politica_campos_ignorados(self) -> None:
        dados = base()
        dados.update({
            "versao": numero("4"),
            "vigencia": "não é data",        # AMB-040: não lida nem validada
            "moeda_base": ["BRL"],
            "acrescimo_em_viagem_percentual": "cinquenta",  # RN-010
            "observacao": None,
        })
        dados["padrao"]["alimentacao"].update(
            {"periodicidade": numero("1"), "observacao": True})
        dados["centros_custo"]["CC-ADM"]["alimentacao"]["observacao"] = {}
        self.assertEqual(validar(dados), validar(base()))
        self.assertIsInstance(validar(base()), Politica)

    def test_secao44_politica_nome_repetido_normalizado(self) -> None:
        # AMB-030, complemento (D-033): o mesmo nome normalizado duas vezes no
        # mesmo objeto, cada um com o seu valor.
        def centros(dados: Dict[str, Any]) -> None:
            dados["centros_custo"]["cc-adm"] = {
                "alimentacao": {"limite": numero("50.00")}}

        def centros_espaco(dados: Dict[str, Any]) -> None:
            dados["centros_custo"][" CC-ADM\t"] = {
                "alimentacao": {"limite": numero("50.00")}}

        def padrao(dados: Dict[str, Any]) -> None:
            dados["padrao"]["Alimentacao "] = {"limite": numero("70.00")}

        def no_centro(dados: Dict[str, Any]) -> None:
            dados["centros_custo"]["CC-ADM"]["ALIMENTACAO"] = {
                "limite": numero("50.00")}

        for muda, lugar in (
            (centros, "centros_custo.cc-adm"),
            (centros_espaco, "centros_custo. CC-ADM\t"),
            (padrao, "padrao.Alimentacao "),
            (no_centro, "centros_custo.CC-ADM.ALIMENTACAO"),
        ):
            with self.subTest(lugar=lugar):
                dados = base()
                muda(dados)
                self.assertEqual(validar(dados), problema(
                    lugar, mensagens.PROBLEMA_NOME_REPETIDO))
        # nome repetido exatamente igual no texto do arquivo
        texto = (
            '{"padrao": {"alimentacao": {"limite": 60.00}},'
            ' "centros_custo": {"CC-ADM": {"alimentacao": {"limite": 45.00}},'
            ' "CC-ADM": {"alimentacao": {"limite": 50.00}}},'
            ' "nota_fiscal_obrigatoria_acima_de": 100.00}'
        )
        self.assertEqual(politica.validar(ler_texto(texto)), problema(
            "centros_custo.CC-ADM", mensagens.PROBLEMA_NOME_REPETIDO))
        # a mesma categoria em tabelas diferentes não é repetição (RN-014)
        self.assertIsInstance(validar(base()), Politica)


class TestDT013Politica(unittest.TestCase):
    def test_dt013_nomes_normalizados_e_como_no_arquivo(self) -> None:
        dados = base()
        dados["padrao"] = {
            " Alimentacao ": {"limite": numero("60.00")},
            "TRANSPORTE_URBANO\t": {"limite": numero("80.00")},
        }
        dados["centros_custo"] = {
            "\n cc-Adm ": {"Hospedagem": {"limite": numero("0.00")}},
        }
        lida = validar(dados)
        assert isinstance(lida, Politica), lida
        self.assertEqual(list(lida.padrao.items()), [
            ("alimentacao", CategoriaPolitica(" Alimentacao ",
                                              Decimal("60.00"))),
            ("transporte_urbano", CategoriaPolitica("TRANSPORTE_URBANO\t",
                                                    Decimal("80.00"))),
        ])
        self.assertEqual(list(lida.centros_custo.items()), [
            ("cc-adm", TabelaCentroCusto("\n cc-Adm ", {
                "hospedagem": CategoriaPolitica("Hospedagem", Decimal("0")),
            })),
        ])


if __name__ == "__main__":
    unittest.main()
