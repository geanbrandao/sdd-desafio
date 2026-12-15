"""Estruturas do núcleo (plan §3). Cada uma entra com a task que a usa."""

from dataclasses import dataclass
from typing import Any, Dict, List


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
class Processado:
    """Saída do §4.3. Os demais campos entram nas tasks T-007 em diante."""

    colaborador: Dict[str, str]
    periodo: Dict[str, str]
