"""Valores em reais nas mensagens: `R$ 1.480,00` (AMB-023, plan DT-008)."""

from decimal import Decimal


def reais(valor: Decimal) -> str:
    """AMB-023: prefixo `R$ `, ponto nos milhares, vírgula decimal, duas casas.

    Sem `locale` (DT-008). Os valores do núcleo têm até duas casas (DT-003),
    então as duas casas não arredondam nada.
    """
    texto = "{:,.2f}".format(valor)  # 1,480.00
    trocado = texto.replace(",", "_").replace(".", ",").replace("_", ".")
    return "R$ " + trocado
