"""§8, passos 8 e 9: nota fiscal por data (RN-008) e limite por data e
categoria (RN-009).

Núcleo puro. Recebe só despesas não recusadas individualmente (AMB-015).
RN-010 e RN-013 por ausência: nenhum ajuste por viagem nem por dia da semana.
"""

from datetime import date
from decimal import Decimal
from typing import Dict, List, Set, Tuple

from reembolso.modelo import DespesaValida, Grupo
from reembolso.politica import TabelaColaborador

_INTEGRAL = "integral"
_PARCIAL = "parcial"
_RECUSADO = "recusado"
_SEM_REEMBOLSO = Decimal("0.00")  # RN-008: grupo recusado reembolsa R$ 0,00


def _em_reais(despesa: DespesaValida) -> Decimal:
    """RN-015: valor em reais, usado na nota (AMB-037) e no limite."""
    assert despesa.valor_em_reais is not None  # sem cotação é recusada
    return despesa.valor_em_reais


def _datas_sem_nota_obrigatoria(
    despesas: List[DespesaValida], limiar: Decimal,
) -> Set[date]:
    """RN-008: datas cuja soma (todas as categorias, valor em reais) passa do
    limiar da política (AMB-004, AMB-005) e que têm ao menos uma despesa sem
    nota."""
    soma: Dict[date, Decimal] = {}
    sem_nota: Set[date] = set()
    for despesa in despesas:
        anterior = soma.get(despesa.data, Decimal("0"))
        soma[despesa.data] = anterior + _em_reais(despesa)
        if not despesa.tem_nota_fiscal:
            sem_nota.add(despesa.data)
    return {
        data for data in sem_nota
        if soma[data] > limiar
    }


def _situacao(soma: Decimal, limite: Decimal) -> Tuple[str, Decimal]:
    """RN-009: até o limite (inclusive) reembolsa a soma; acima, o limite
    (AMB-002)."""
    if soma <= limite:
        return _INTEGRAL, soma
    return _PARCIAL, limite


def calcular(
    despesas: List[DespesaValida], tabela: TabelaColaborador,
) -> List[Grupo]:
    """Um grupo por data e categoria (RN-009, AMB-001, AMB-007); recusados pela
    RN-008 (AMB-006); os demais, limitados pela tabela do colaborador (RN-009,
    RN-014)."""
    por_chave: Dict[Tuple[date, str], List[DespesaValida]] = {}
    for despesa in despesas:
        por_chave.setdefault((despesa.data, despesa.categoria), []).append(
            despesa)
    recusadas = _datas_sem_nota_obrigatoria(
        despesas, tabela.limiar_nota_fiscal)
    grupos = []
    for (data, categoria), do_grupo in por_chave.items():
        soma = sum((_em_reais(d) for d in do_grupo), Decimal("0"))
        limite = tabela.limites[categoria]
        if data in recusadas:
            situacao, reembolsavel = _RECUSADO, _SEM_REEMBOLSO
        else:
            situacao, reembolsavel = _situacao(soma, limite.limite)
        grupos.append(Grupo(
            data=data,
            categoria=categoria,
            despesas=do_grupo,
            valor_informado=soma,
            limite=limite.limite,
            origem_limite=limite.origem,
            situacao=situacao,
            valor_reembolsavel=reembolsavel,
        ))
    return grupos
