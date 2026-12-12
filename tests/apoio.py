"""Apoio de teste: entrada em texto JSON → leitura real → motor (plan §6)."""

from reembolso import motor
from reembolso.leitura import ler_texto
from reembolso.modelo import EntradaInvalida


def processar_texto(texto: str) -> EntradaInvalida:
    """Lê o texto como o arquivo seria lido e chama o motor, sem disco."""
    return motor.processar(ler_texto(texto))
