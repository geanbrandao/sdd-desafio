"""§4.3 e §9 — as saídas dos três exemplos, pela CLI sem `--politica` e sem
`--cambio`, são as do §4.3 (RN-011, Aceite 1; RN-012; D-031)."""

import json
import re
import tempfile
import unittest
from decimal import Decimal
from pathlib import Path
from typing import Any

from tests.apoio import RAIZ, rodar_cli

SPEC = RAIZ / "specs" / "001-motor-reembolso" / "spec.md"
EXEMPLO = "exemplos/despesas-exemplo.json"
ENVELOPE = "exemplos/envelope/despesas-envelope.json"
CC_DESCONHECIDO = "exemplos/envelope/despesas-envelope-cc-desconhecido.json"


def saida_da_spec(entrada: str) -> Any:
    """Bloco JSON do §4.3 cujo título cita `entrada`, lido da própria spec
    (sem cópia)."""
    texto = SPEC.read_text(encoding="utf-8")
    secao = texto.split("\n### 4.3 ", 1)[1].split("\n### 4.4 ", 1)[0]
    padrao = (r"\*\*Exemplo — saída para `" + re.escape(entrada)
              + r"`\*\*.*?```json\n(.*?)\n```")
    blocos = re.findall(padrao, secao, re.DOTALL)
    assert len(blocos) == 1, "exemplo do §4.3 não encontrado: " + entrada
    return json.loads(blocos[0], parse_float=Decimal)


def saida_gravada(entrada: str) -> Any:
    """Saída gravada pela CLI com política e câmbio padrão (§9)."""
    with tempfile.TemporaryDirectory() as pasta:
        saida = Path(pasta) / "resultado.json"
        processo = rodar_cli("calcular", "--input", str(RAIZ / entrada),
                             "--output", str(saida))
        assert processo.returncode == 0, processo.stderr
        return json.loads(saida.read_text(encoding="utf-8"),
                          parse_float=Decimal)


class TestExemplo(unittest.TestCase):
    # Números como Decimal: comparados como quantia (110.5 == 110.50).

    def test_exemplo_saida_igual_secao_4_3(self) -> None:
        self.assertEqual(saida_gravada(EXEMPLO), saida_da_spec(EXEMPLO))

    def test_exemplo_envelope_saida_igual_secao_4_3(self) -> None:
        self.assertEqual(saida_gravada(ENVELOPE), saida_da_spec(ENVELOPE))

    def test_exemplo_cc_desconhecido_saida_igual_secao_4_3(self) -> None:
        self.assertEqual(saida_gravada(CC_DESCONHECIDO),
                         saida_da_spec(CC_DESCONHECIDO))


if __name__ == "__main__":
    unittest.main()
