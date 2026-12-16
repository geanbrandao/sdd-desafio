"""§8, passos 8 e 9: grupos por data e categoria (RN-009, 1ª frase) e nota
fiscal por data (RN-008).

Núcleo puro. Recebe só despesas não recusadas individualmente (AMB-015).
"""

from datetime import date
from decimal import Decimal
from typing import Dict, List, Set, Tuple

from reembolso import politica
from reembolso.modelo import DespesaValida, Grupo

_RECUSADO = "recusado"
_SEM_REEMBOLSO = Decimal("0.00")  # RN-008: grupo recusado reembolsa R$ 0,00


def _datas_sem_nota_obrigatoria(despesas: List[DespesaValida]) -> Set[date]:
    """RN-008: datas cuja soma (todas as categorias, valor informado) passa do
    limiar (AMB-004, AMB-005) e que têm ao menos uma despesa sem nota."""
    soma: Dict[date, Decimal] = {}
    sem_nota: Set[date] = set()
    for despesa in despesas:
        anterior = soma.get(despesa.data, Decimal("0"))
        soma[despesa.data] = anterior + despesa.valor
        if not despesa.tem_nota_fiscal:
            sem_nota.add(despesa.data)
    return {
        data for data in sem_nota
        if soma[data] > politica.LIMIAR_NOTA_FISCAL
    }


def calcular(despesas: List[DespesaValida]) -> List[Grupo]:
    """Um grupo por data e categoria (RN-009); recusados pela RN-008 (AMB-006)."""
    por_chave: Dict[Tuple[date, str], List[DespesaValida]] = {}
    for despesa in despesas:
        por_chave.setdefault((despesa.data, despesa.categoria), []).append(
            despesa)
    recusadas = _datas_sem_nota_obrigatoria(despesas)
    grupos = []
    for (data, categoria), do_grupo in por_chave.items():
        recusado = data in recusadas
        grupos.append(Grupo(
            data=data,
            categoria=categoria,
            despesas=do_grupo,
            valor_informado=sum((d.valor for d in do_grupo), Decimal("0")),
            situacao=_RECUSADO if recusado else None,
            valor_reembolsavel=_SEM_REEMBOLSO if recusado else None,
        ))
    return grupos
