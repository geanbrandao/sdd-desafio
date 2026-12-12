"""Apoio de teste: entrada em texto JSON → leitura real → motor (plan §6)."""

import subprocess
import sys
from pathlib import Path

from reembolso import motor
from reembolso.leitura import ler_texto
from reembolso.modelo import EntradaInvalida


def processar_texto(texto: str) -> EntradaInvalida:
    """Lê o texto como o arquivo seria lido e chama o motor, sem disco."""
    return motor.processar(ler_texto(texto))


RAIZ = Path(__file__).resolve().parent.parent


def rodar_cli(*argumentos: str) -> "subprocess.CompletedProcess[str]":
    """Roda `python3 -m reembolso <argumentos>` como processo real (plan §6)."""
    return subprocess.run(
        [sys.executable, "-m", "reembolso", *argumentos],
        cwd=str(RAIZ),
        capture_output=True,
        text=True,
    )
