"""§9 — invariantes para todas as entradas de exemplo e de tests/fixtures/:
completude (RN-012), limites do reembolso (RN-009, RN-014) e determinismo."""

import tempfile
import unittest
from decimal import Decimal
from pathlib import Path
from typing import List, Tuple

from reembolso import motor
from reembolso.leitura import ler_arquivo
from reembolso.modelo import Processado
from tests.apoio import CAMBIO, POLITICA, RAIZ, rodar_cli

ENTRADAS: List[Path] = (
    [RAIZ / "exemplos" / "despesas-exemplo.json",
     RAIZ / "exemplos" / "envelope" / "despesas-envelope.json",
     RAIZ / "exemplos" / "envelope" / "despesas-envelope-cc-desconhecido.json"]
    + sorted((RAIZ / "tests" / "fixtures").glob("entrada-*.json"))
)

# §9: limite da categoria na tabela do colaborador (RN-014, Aceite), por
# `tabela` da saída.
LIMITE_DA_SPEC = {
    "padrao": {
        "alimentacao": Decimal("60.00"),
        "transporte_urbano": Decimal("80.00"),
        "hospedagem": Decimal("250.00"),
    },
    "CC-ENG-PLATAFORMA": {
        "alimentacao": Decimal("75.00"),
        "transporte_urbano": Decimal("80.00"),
        "hospedagem": Decimal("0.00"),
    },
    "CC-COMERCIAL": {
        "alimentacao": Decimal("90.00"),
        "transporte_urbano": Decimal("150.00"),
        "hospedagem": Decimal("400.00"),
        "representacao": Decimal("300.00"),
    },
}


def processados() -> List[Tuple[Path, Processado]]:
    """(entrada, resultado) das entradas válidas; §9 fala de entrada válida."""
    pares = [(e, motor.processar(ler_arquivo(str(e)), POLITICA, CAMBIO))
             for e in ENTRADAS]
    return [(e, r) for e, r in pares if isinstance(r, Processado)]


def despesas_na_entrada(resultado: Processado) -> int:
    return (sum(len(g.despesas) for g in resultado.grupos)
            + len(resultado.recusadas))


class TestInvariantes(unittest.TestCase):
    def test_criterio9_toda_despesa_aparece_uma_vez(self) -> None:
        lidos = processados()
        self.assertGreaterEqual(len(lidos), 5)
        for entrada, resultado in lidos:
            with self.subTest(entrada=entrada.name):
                posicoes = (
                    [d.posicao for g in resultado.grupos for d in g.despesas]
                    + [a.posicao for a in resultado.recusadas])
                self.assertEqual(sorted(posicoes),
                                 list(range(1, len(posicoes) + 1)))
                quantidade = len(ler_arquivo(str(entrada))["despesas"])
                self.assertEqual(despesas_na_entrada(resultado), quantidade)

    def test_criterio9_reembolsavel_entre_zero_e_limite(self) -> None:
        for entrada, resultado in processados():
            for grupo in resultado.grupos:
                with self.subTest(entrada=entrada.name, data=grupo.data,
                                  categoria=grupo.categoria):
                    self.assertEqual(
                        grupo.limite,
                        LIMITE_DA_SPEC[resultado.tabela][grupo.categoria])
                    self.assertGreaterEqual(grupo.valor_reembolsavel,
                                            Decimal("0"))
                    self.assertLessEqual(grupo.valor_reembolsavel,
                                         grupo.limite)

    def test_criterio9_mesma_entrada_mesmos_bytes(self) -> None:
        with tempfile.TemporaryDirectory() as pasta:
            for entrada in ENTRADAS:
                with self.subTest(entrada=entrada.name):
                    gravados = []
                    for vez in (1, 2):
                        saida = Path(pasta) / "{}-{}.json".format(
                            entrada.stem, vez)
                        processo = rodar_cli("calcular", "--input",
                                             str(entrada), "--output",
                                             str(saida))
                        self.assertEqual(processo.returncode, 0,
                                         processo.stderr)
                        gravados.append(saida.read_bytes())
                    self.assertEqual(gravados[0], gravados[1])


if __name__ == "__main__":
    unittest.main()
