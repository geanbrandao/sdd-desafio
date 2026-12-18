"""Linha de comando `calcular --input --output [--politica] [--cambio]`
(spec §4, AMB-028, AMB-029, AMB-030; plan DT-010, DT-015)."""

import argparse
import sys
from pathlib import Path
from typing import List, Optional, Tuple, Union

from reembolso import cambio, escrita, leitura, mensagens, motor, politica
from reembolso.modelo import ProblemaArquivo

SUCESSO = 0      # saída gravada, inclusive entrada_invalida (AMB-028, 3)
FALHA = 1        # sem saída: não gravável (caso 53); política ou câmbio
                 # inválido (AMB-030, casos 56–58, 80, 81)
# 2: comando fora da interface, término padrão do argparse (caso 54)

# DT-015: do repositório do sistema, qualquer que seja a pasta atual (AMB-029)
RAIZ = Path(__file__).resolve().parent.parent
POLITICA_PADRAO = RAIZ / "exemplos" / "envelope" / "politica-v4.json"
CAMBIO_PADRAO = RAIZ / "exemplos" / "envelope" / "cambio.json"


def _parser() -> argparse.ArgumentParser:
    """Só a interface do §4: sem --help, sem abreviação (DT-010)."""
    parser = argparse.ArgumentParser(
        prog="python3 -m reembolso", add_help=False, allow_abbrev=False)
    comandos = parser.add_subparsers(dest="comando", required=True)
    calcular = comandos.add_parser(
        "calcular", add_help=False, allow_abbrev=False)
    calcular.add_argument("--input", required=True)
    calcular.add_argument("--output", required=True)
    calcular.add_argument("--politica", default=str(POLITICA_PADRAO))
    calcular.add_argument("--cambio", default=str(CAMBIO_PADRAO))
    return parser


def _arquivos_e_problemas(
    caminho_politica: str, caminho_cambio: str,
) -> Tuple[Union[politica.Politica, ProblemaArquivo],
           Union[cambio.Cambio, ProblemaArquivo], List[str]]:
    """§8, passo 0 (AMB-030): os dois arquivos, sempre; uma linha por
    arquivo com problema."""
    linhas = []
    lida = politica.validar(leitura.ler_arquivo(caminho_politica))
    if isinstance(lida, ProblemaArquivo):
        linhas.append(mensagens.POLITICA_INVALIDA.format(
            caminho=caminho_politica, problema=lida.problema))
    lido = cambio.validar(leitura.ler_arquivo(caminho_cambio))
    if isinstance(lido, ProblemaArquivo):
        linhas.append(mensagens.CAMBIO_INVALIDO.format(
            caminho=caminho_cambio, problema=lido.problema))
    return lida, lido, linhas


def main(argv: Optional[List[str]] = None) -> int:
    argumentos = _parser().parse_args(argv)  # erro: uso e término 2
    lida, lido, problemas = _arquivos_e_problemas(
        argumentos.politica, argumentos.cambio)
    if (problemas or not isinstance(lida, politica.Politica)
            or not isinstance(lido, cambio.Cambio)):
        for linha in problemas:
            print(linha, file=sys.stderr)
        return FALHA
    resultado = motor.processar(
        leitura.ler_arquivo(argumentos.input), lida, lido)
    try:
        escrita.gravar(resultado, argumentos.output)
    except OSError as erro:
        print(mensagens.SAIDA_NAO_GRAVAVEL.format(
            caminho=argumentos.output, motivo=erro.strerror or erro),
            file=sys.stderr)
        return FALHA
    return SUCESSO
