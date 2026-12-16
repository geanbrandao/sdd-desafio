"""Estruturas do núcleo (plan §3). Cada uma entra com a task que a usa."""

from dataclasses import dataclass, field
from datetime import date
from decimal import Decimal
from typing import Any, Dict, List, Optional


@dataclass(frozen=True)
class EntradaInvalida:
    """RN-001: entrada inteira inválida → saída do §4.2."""

    erro: str


@dataclass(frozen=True)
class EntradaValida:
    """RN-001: entrada que passou pelos itens 2 a 7 da tabela."""

    colaborador: Dict[str, str]  # id, nome, centro_custo como vieram (§4.3)
    periodo: Dict[str, str]      # competencia, inicio, fim como vieram (§4.3)
    despesas: List[Any]          # itens da lista, ainda sem avaliação (RN-002)


@dataclass(frozen=True)
class Motivo:
    """RN-007: motivo de recusa individual (código e mensagem da tabela)."""

    codigo: str
    mensagem: str


@dataclass(frozen=True)
class DespesaValida:
    """Despesa sem erro de formato (RN-002), com os campos já convertidos."""

    posicao: int
    id: str               # como veio
    id_comparacao: str    # AMB-022
    data: date
    data_texto: str       # como veio
    categoria: str        # normalizada (RN-004), reconhecida ou não
    descricao: str
    fornecedor: str
    valor: Decimal        # Decimal(valor_literal), DT-003
    valor_literal: str    # como veio (DT-002)
    tem_nota_fiscal: bool


@dataclass(frozen=True)
class AvaliacaoDespesa:
    """RN-002 a RN-007: uma despesa da entrada. Recusada ⇔ motivos não vazio."""

    posicao: int              # a partir de 1 (AMB-018, decisão 2)
    id_saida: Optional[str]   # None quando o id é ausente ou inválido
    motivos: List[Motivo]
    # None quando há erro de formato. Fora da igualdade: a saída de uma
    # recusada (§4.3) é só posição, id e motivos.
    despesa: Optional[DespesaValida] = field(default=None, compare=False)


@dataclass(frozen=True)
class Grupo:
    """RN-009: despesas não recusadas de uma data e categoria.

    `situacao` e `valor_reembolsavel` ficam None quando a RN-008 não recusa a
    data: o limite (RN-009) entra na T-015; `justificativa`, na T-017.
    """

    data: date
    categoria: str                      # normalizada (RN-004)
    despesas: List[DespesaValida]       # na ordem da entrada
    valor_informado: Decimal            # soma dos valores do grupo
    situacao: Optional[str]             # "recusado" (RN-008)
    valor_reembolsavel: Optional[Decimal]


@dataclass(frozen=True)
class Processado:
    """Saída do §4.3. Os demais campos entram nas tasks T-015 em diante."""

    colaborador: Dict[str, str]
    periodo: Dict[str, str]
    grupos: List[Grupo]
    recusadas: List[AvaliacaoDespesa]  # despesas_recusadas, ordem da entrada
