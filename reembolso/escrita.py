"""Escrita do arquivo de saída (borda de I/O): spec §4.2 e §4.3, plan DT-007."""

import json
from decimal import Decimal
from typing import Any, Dict, List, Union

from reembolso.leitura import NumeroLido
from reembolso.modelo import (
    AvaliacaoDespesa,
    DespesaValida,
    EntradaInvalida,
    Grupo,
    Processado,
)

_RECUO = "  "


def _despesa(despesa: DespesaValida) -> Dict[str, Any]:
    """§4.3, RN-011: campos na ordem da AMB-038, sem valor reembolsável
    próprio; `taxa` como no arquivo de câmbio (DT-007)."""
    saida: Dict[str, Any] = {
        "id": despesa.id,
        "descricao": despesa.descricao,
        "valor": NumeroLido(despesa.valor_literal),
        "moeda": despesa.moeda,
    }
    if despesa.taxa is not None:  # só fora de BRL (AMB-038)
        saida["taxa"] = NumeroLido(despesa.taxa.literal)
        saida["data_taxa"] = despesa.taxa.data.isoformat()
    saida["valor_em_reais"] = despesa.valor_em_reais
    saida["tem_nota_fiscal"] = despesa.tem_nota_fiscal
    return saida


def _grupo(grupo: Grupo) -> Dict[str, Any]:
    return {
        "data": grupo.data.isoformat(),
        "categoria": grupo.categoria,
        "despesas": [_despesa(d) for d in grupo.despesas],
        "valor_informado": grupo.valor_informado,
        "limite": grupo.limite,
        "origem_limite": grupo.origem_limite,
        "valor_reembolsavel": grupo.valor_reembolsavel,
        "situacao": grupo.situacao,
        "justificativa": grupo.justificativa,
    }


def _recusada(avaliacao: AvaliacaoDespesa) -> Dict[str, Any]:
    return {
        "posicao": avaliacao.posicao,
        "id": avaliacao.id_saida,
        "motivos": [{"codigo": m.codigo, "mensagem": m.mensagem}
                    for m in avaliacao.motivos],
    }


def _saida(resultado: Union[EntradaInvalida, Processado]) -> Dict[str, Any]:
    """Estrutura da saída com as chaves na ordem das tabelas do §4.2/§4.3."""
    if isinstance(resultado, EntradaInvalida):
        return {"status": "entrada_invalida", "erro": resultado.erro}
    return {
        "status": "processado",
        "colaborador": resultado.colaborador,
        "periodo": resultado.periodo,
        "tabela": resultado.tabela,
        "total_reembolsavel": resultado.total_reembolsavel,
        "grupos": [_grupo(g) for g in resultado.grupos],
        "despesas_recusadas": [_recusada(a) for a in resultado.recusadas],
    }


def _itens(partes: List[str], abre: str, fecha: str, nivel: int) -> str:
    if not partes:
        return abre + fecha
    dentro = _RECUO * (nivel + 1)
    return (abre + "\n" + dentro + (",\n" + dentro).join(partes) + "\n"
            + _RECUO * nivel + fecha)


def _json(valor: Any, nivel: int) -> str:
    """DT-007: só os tipos da saída; `float` não é aceito."""
    if valor is None:
        return "null"
    if type(valor) is bool:
        return "true" if valor else "false"
    if type(valor) is int:
        return str(valor)
    if isinstance(valor, str):
        return json.dumps(valor, ensure_ascii=False)
    if isinstance(valor, Decimal):
        return "{:.2f}".format(valor)  # até duas casas no núcleo (DT-003)
    if isinstance(valor, NumeroLido):
        return valor.literal  # `valor` e `taxa` como vieram (§4.3)
    if isinstance(valor, dict):
        return _itens(
            [json.dumps(k, ensure_ascii=False) + ": " + _json(v, nivel + 1)
             for k, v in valor.items()],
            "{", "}", nivel)
    if isinstance(valor, list):
        return _itens([_json(v, nivel + 1) for v in valor], "[", "]", nivel)
    raise TypeError("tipo fora da saída: " + type(valor).__name__)


def texto(resultado: Union[EntradaInvalida, Processado]) -> str:
    """Saída do §4.2 ou do §4.3 como texto JSON, recuo de 2 espaços."""
    return _json(_saida(resultado), 0) + "\n"


def gravar(resultado: Union[EntradaInvalida, Processado], caminho: str) -> None:
    """Grava a saída em UTF-8 (DT-007)."""
    with open(caminho, "w", encoding="utf-8") as arquivo:
        arquivo.write(texto(resultado))
