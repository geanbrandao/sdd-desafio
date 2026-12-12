"""Linha de comando `calcular --input --output` (spec §4, plan DT-010).

Mínima: o argparse restrito e os códigos 1 e 2 entram na T-021.
"""

import argparse
from typing import List, Optional

from reembolso import escrita, leitura, motor


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(prog="python3 -m reembolso")
    comandos = parser.add_subparsers(dest="comando", required=True)
    calcular = comandos.add_parser("calcular")
    calcular.add_argument("--input", required=True)
    calcular.add_argument("--output", required=True)
    argumentos = parser.parse_args(argv)

    resultado = motor.processar(leitura.ler_arquivo(argumentos.input))
    escrita.gravar(resultado, argumentos.output)
    return 0  # AMB-028, decisão 3: saída gravada → sucesso
