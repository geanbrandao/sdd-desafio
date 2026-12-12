"""Estruturas do núcleo (plan §3). Cada uma entra com a task que a usa."""

from dataclasses import dataclass


@dataclass(frozen=True)
class EntradaInvalida:
    """RN-001: entrada inteira inválida → saída do §4.2."""

    erro: str
