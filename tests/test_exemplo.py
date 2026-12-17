"""§4.3 e §9 — a saída do exemplo, pela CLI, é a do §4.3 (RN-011, Aceite 1;
RN-012)."""

import json
import re
import tempfile
import unittest
from decimal import Decimal
from pathlib import Path
from typing import Any

from tests.apoio import RAIZ, rodar_cli

SPEC = RAIZ / "specs" / "001-motor-reembolso" / "spec.md"
EXEMPLO = RAIZ / "exemplos" / "despesas-exemplo.json"


def saida_da_spec() -> Any:
    """Bloco JSON do exemplo do §4.3, lido da própria spec (sem cópia)."""
    texto = SPEC.read_text(encoding="utf-8")
    secao = texto.split("\n### 4.3 ", 1)[1].split("\n## 5. ", 1)[0]
    bloco = re.search(r"```json\n(.*?)\n```", secao, re.DOTALL)
    assert bloco, "exemplo do §4.3 não encontrado na spec"
    return json.loads(bloco.group(1), parse_float=Decimal)


class TestExemplo(unittest.TestCase):
    def test_exemplo_saida_igual_secao_4_3(self) -> None:
        with tempfile.TemporaryDirectory() as pasta:
            saida = Path(pasta) / "resultado.json"
            processo = rodar_cli("calcular", "--input", str(EXEMPLO),
                                 "--output", str(saida))
            self.assertEqual(processo.returncode, 0, processo.stderr)
            gravada = json.loads(saida.read_text(encoding="utf-8"),
                                 parse_float=Decimal)
        # Números como Decimal: comparados como quantia (110.5 == 110.50).
        self.assertEqual(gravada, saida_da_spec())
        self.assertEqual(gravada["total_reembolsavel"], Decimal("472.10"))


if __name__ == "__main__":
    unittest.main()
