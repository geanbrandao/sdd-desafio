"""Estruturas do núcleo (plan §3). Cada uma entra com a task que a usa."""

from dataclasses import dataclass, field
from datetime import date
from decimal import Decimal
from typing import TYPE_CHECKING, Any, Dict, List, Optional

if TYPE_CHECKING:  # cambio importa modelo (ProblemaArquivo)
    from reembolso.cambio import TaxaUsada


@dataclass(frozen=True)
class ProblemaArquivo:
    """§4.4, AMB-030: primeiro problema do arquivo de política ou de câmbio
    (texto para o terminal: onde no arquivo e o quê; plan DT-014)."""

    problema: str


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
    moeda: str            # normalizada; BRL quando ausente (AMB-034)
    taxa: Optional["TaxaUsada"]  # None em BRL ou sem cotação (RN-015)
    # RN-015: `valor` em BRL; convertido (AMB-036) nas outras moedas; None só
    # sem cotação, e aí a despesa é recusada
    valor_em_reais: Optional[Decimal]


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
    """RN-009: despesas não recusadas de uma data e categoria."""

    data: date
    categoria: str                      # normalizada (RN-004)
    despesas: List[DespesaValida]       # na ordem da entrada
    valor_informado: Decimal            # soma de valor_em_reais (RN-015)
    limite: Decimal                     # RN-009, tabela do colaborador
    origem_limite: str                  # AMB-039
    situacao: str                       # "integral" | "parcial" | "recusado"
    valor_reembolsavel: Decimal
    justificativa: str = ""             # RN-011, preenchida no passo 10


@dataclass(frozen=True)
class Processado:
    """Saída do §4.3."""

    colaborador: Dict[str, str]
    periodo: Dict[str, str]
    tabela: str                        # RN-014, AMB-039
    grupos: List[Grupo]
    recusadas: List[AvaliacaoDespesa]  # despesas_recusadas, ordem da entrada
    total_reembolsavel: Decimal        # RN-012
