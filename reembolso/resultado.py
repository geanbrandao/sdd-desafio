"""§8, passo 10: saída (RN-011, RN-012). Núcleo puro."""

import dataclasses
from datetime import date
from decimal import Decimal
from typing import Dict, List, Tuple

from reembolso import mensagens, politica
from reembolso.formatacao import reais
from reembolso.modelo import (
    AvaliacaoDespesa,
    DespesaValida,
    EntradaValida,
    Grupo,
    Processado,
)


def _frase(grupo: Grupo, soma_data: Dict[date, Decimal],
           sem_nota: Dict[date, List[DespesaValida]]) -> str:
    """RN-011: frase da situação do grupo."""
    if grupo.situacao == "recusado":
        return mensagens.JUSTIFICATIVA_RECUSADO.format(
            data=grupo.data.isoformat(),
            soma_data=reais(soma_data[grupo.data]),
            limiar=reais(politica.LIMIAR_NOTA_FISCAL),
            ids=", ".join(d.id for d in sem_nota[grupo.data]),
        )
    modelo = (mensagens.JUSTIFICATIVA_INTEGRAL
              if grupo.situacao == "integral"
              else mensagens.JUSTIFICATIVA_PARCIAL)
    return modelo.format(soma=reais(grupo.valor_informado),
                         limite=reais(grupo.limite))


def justificar(grupos: List[Grupo]) -> List[Grupo]:
    """RN-011: justificativa de cada grupo. No `recusado`, soma da data e ids
    sem nota da data são de todas as categorias, ids na ordem da entrada."""
    soma_data: Dict[date, Decimal] = {}
    sem_nota: Dict[date, List[DespesaValida]] = {}
    for grupo in grupos:
        soma_data[grupo.data] = (
            soma_data.get(grupo.data, Decimal("0")) + grupo.valor_informado)
        sem_nota.setdefault(grupo.data, []).extend(
            d for d in grupo.despesas if not d.tem_nota_fiscal)
    for despesas in sem_nota.values():
        despesas.sort(key=lambda d: d.posicao)
    return [
        dataclasses.replace(
            grupo, justificativa=_frase(grupo, soma_data, sem_nota))
        for grupo in grupos
    ]


def _ordem(grupo: Grupo) -> Tuple[date, int]:
    """§4.3: data crescente; na mesma data, a ordem das categorias da
    política."""
    return grupo.data, politica.CATEGORIAS_ACEITAS.index(grupo.categoria)


def montar(entrada: EntradaValida, grupos: List[Grupo],
           recusadas: List[AvaliacaoDespesa]) -> Processado:
    """§8, passo 10: justificativas (RN-011), grupos na ordem do §4.3 e total
    (RN-012). As despesas de cada grupo já vêm na ordem da entrada."""
    ordenados = sorted(justificar(grupos), key=_ordem)
    return Processado(
        colaborador=entrada.colaborador,
        periodo=entrada.periodo,
        grupos=ordenados,
        recusadas=recusadas,
        total_reembolsavel=sum(
            (g.valor_reembolsavel for g in ordenados), Decimal("0")),
    )
