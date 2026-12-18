"""§8, passo 10: saída (RN-011, RN-012). Núcleo puro."""

import dataclasses
from datetime import date
from decimal import Decimal
from typing import Dict, List, Tuple

from reembolso import mensagens
from reembolso.formatacao import reais
from reembolso.modelo import (
    AvaliacaoDespesa,
    DespesaValida,
    EntradaValida,
    Grupo,
    Processado,
)
from reembolso.politica import TabelaColaborador


def _frase(grupo: Grupo, soma_data: Dict[date, Decimal],
           sem_nota: Dict[date, List[DespesaValida]], limiar: Decimal) -> str:
    """RN-011: frase da situação do grupo."""
    if grupo.situacao == "recusado":
        return mensagens.JUSTIFICATIVA_RECUSADO.format(
            data=grupo.data.isoformat(),
            soma_data=reais(soma_data[grupo.data]),
            limiar=reais(limiar),
            ids=", ".join(d.id for d in sem_nota[grupo.data]),
        )
    modelo = (mensagens.JUSTIFICATIVA_INTEGRAL
              if grupo.situacao == "integral"
              else mensagens.JUSTIFICATIVA_PARCIAL)
    return modelo.format(soma=reais(grupo.valor_informado),
                         limite=reais(grupo.limite))


def justificar(grupos: List[Grupo], limiar: Decimal) -> List[Grupo]:
    """RN-011: justificativa de cada grupo. No `recusado`, soma da data e ids
    sem nota da data são de todas as categorias, ids na ordem da entrada;
    `limiar` é o de nota da política (RN-008)."""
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
            grupo, justificativa=_frase(grupo, soma_data, sem_nota, limiar))
        for grupo in grupos
    ]


def montar(entrada: EntradaValida, tabela: TabelaColaborador,
           grupos: List[Grupo],
           recusadas: List[AvaliacaoDespesa]) -> Processado:
    """§8, passo 10: justificativas (RN-011), grupos na ordem do §4.3, `tabela`
    (AMB-039) e total (RN-012). As despesas de cada grupo já vêm na ordem da
    entrada."""
    categorias = list(tabela.limites)

    def ordem(grupo: Grupo) -> Tuple[date, int]:
        """§4.3: data crescente; na mesma data, a ordem das categorias da
        tabela do colaborador (RN-004)."""
        return grupo.data, categorias.index(grupo.categoria)

    ordenados = sorted(
        justificar(grupos, tabela.limiar_nota_fiscal), key=ordem)
    return Processado(
        colaborador=entrada.colaborador,
        periodo=entrada.periodo,
        tabela=tabela.nome,
        grupos=ordenados,
        recusadas=recusadas,
        total_reembolsavel=sum(
            (g.valor_reembolsavel for g in ordenados), Decimal("0")),
    )
