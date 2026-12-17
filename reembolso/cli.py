"""Linha de comando `calcular --input --output` (spec §4, AMB-028; plan
DT-010)."""

import argparse
import sys
from typing import List, Optional

from reembolso import escrita, leitura, mensagens, motor

SUCESSO = 0            # saída gravada, inclusive entrada_invalida (AMB-028, 3)
SAIDA_NAO_GRAVADA = 1  # AMB-028, decisão 2 (caso 53)
# 2: comando fora da interface, término padrão do argparse (caso 54)


def _parser() -> argparse.ArgumentParser:
    """Só a interface do §4: sem --help, sem abreviação (DT-010)."""
    parser = argparse.ArgumentParser(
        prog="python3 -m reembolso", add_help=False, allow_abbrev=False)
    comandos = parser.add_subparsers(dest="comando", required=True)
    calcular = comandos.add_parser(
        "calcular", add_help=False, allow_abbrev=False)
    calcular.add_argument("--input", required=True)
    calcular.add_argument("--output", required=True)
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    argumentos = _parser().parse_args(argv)  # erro: uso e término 2
    resultado = motor.processar(leitura.ler_arquivo(argumentos.input))
    try:
        escrita.gravar(resultado, argumentos.output)
    except OSError as erro:
        print(mensagens.SAIDA_NAO_GRAVAVEL.format(
            caminho=argumentos.output, motivo=erro.strerror or erro),
            file=sys.stderr)
        return SAIDA_NAO_GRAVADA
    return SUCESSO
