"""Escrita do arquivo de saída (borda de I/O): spec §4.2, plan DT-007.

Por enquanto só a saída de entrada inválida; a do §4.3 entra na T-019.
"""

import json

from reembolso.modelo import EntradaInvalida


def gravar(resultado: EntradaInvalida, caminho: str) -> None:
    """Grava a saída do §4.2 em UTF-8, com as chaves na ordem da tabela."""
    saida = {"status": "entrada_invalida", "erro": resultado.erro}
    texto = json.dumps(saida, ensure_ascii=False, indent=2) + "\n"
    with open(caminho, "w", encoding="utf-8") as arquivo:
        arquivo.write(texto)
