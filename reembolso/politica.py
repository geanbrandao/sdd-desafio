"""Números e categorias da política (plan §4, DT-006). Único lugar onde vivem."""

from decimal import Decimal

# RN-009; a ordem do dict é a ordem dos grupos na saída (§4.3)
LIMITE_DIARIO = {
    "alimentacao": Decimal("60.00"),
    "transporte_urbano": Decimal("80.00"),
    "hospedagem": Decimal("250.00"),
}
CATEGORIAS_ACEITAS = tuple(LIMITE_DIARIO)  # RN-004
LIMIAR_NOTA_FISCAL = Decimal("100.00")  # RN-008: exige nota quando soma da data > limiar
