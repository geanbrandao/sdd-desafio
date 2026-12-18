"""Regras de número sobre NumeroLido, comuns à entrada, à política e ao câmbio
(§4.1, §4.4; AMB-026; plan DT-002)."""

from decimal import Decimal
from typing import Any

from reembolso.leitura import NumeroLido


def eh_numero(valor: Any) -> bool:
    """Número lido do arquivo (texto, bool, lista... não são)."""
    return isinstance(valor, NumeroLido)


def tem_expoente(numero: NumeroLido) -> bool:
    """AMB-026, complemento 2: número com expoente é tipo inválido."""
    return "e" in numero.literal.lower()


def mais_de_duas_casas(numero: NumeroLido) -> bool:
    """AMB-026: casas contadas como escritas, zeros à direita incluídos."""
    return len(numero.literal.partition(".")[2]) > 2


def quantia(numero: NumeroLido) -> Decimal:
    """Valor exato, a partir do texto do arquivo (DT-002, DT-003)."""
    return Decimal(numero.literal)
