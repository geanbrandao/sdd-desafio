"""Apoio de teste: entrada em texto JSON → leitura real → motor (plan §6)."""

import copy
import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict, Union

from reembolso import motor
from reembolso.leitura import ler_texto
from reembolso.modelo import EntradaInvalida, Processado


def processar_texto(texto: str) -> Union[EntradaInvalida, Processado]:
    """Lê o texto como o arquivo seria lido e chama o motor, sem disco."""
    return motor.processar(ler_texto(texto))


# Entrada válida pela RN-001 (formato do §4.1), base para os testes mudarem um
# campo por vez.
_ENTRADA_VALIDA: Dict[str, Any] = {
    "colaborador": {
        "id": "c-0417",
        "nome": "Marina Volpi",
        "centro_custo": "CC-ENG-PLATAFORMA",
    },
    "periodo": {
        "competencia": "2026-07",
        "inicio": "2026-07-01",
        "fim": "2026-07-31",
    },
    "despesas": [
        {
            "id": "d-001",
            "data": "2026-07-03",
            "categoria": "alimentacao",
            "descricao": "Almoco com cliente",
            "fornecedor": "Restaurante Tavola",
            "valor": 45,
            "tem_nota_fiscal": True,
        },
    ],
}


def entrada_valida() -> Dict[str, Any]:
    """Cópia da entrada válida, para o teste alterar."""
    return copy.deepcopy(_ENTRADA_VALIDA)


AUSENTE = object()  # marcador: em despesa(), retira o campo


def despesa(n: int, **campos: Any) -> Dict[str, Any]:
    """Despesa válida nº n (id e descrição próprios), com campos trocados.

    Um campo com valor AUSENTE é retirado da despesa.
    """
    item = copy.deepcopy(_ENTRADA_VALIDA["despesas"][0])
    item["id"] = "d-{:03d}".format(n)
    item["descricao"] = "Despesa {}".format(n)
    for campo, valor in campos.items():
        if valor is AUSENTE:
            del item[campo]
        else:
            item[campo] = valor
    return item


def entrada_com_despesas(*despesas: Any) -> Dict[str, Any]:
    """Entrada válida com esta lista de despesas."""
    entrada = entrada_valida()
    entrada["despesas"] = list(despesas)
    return entrada


_MARCA_NUMERO = "§numero§"


def numero(literal: str) -> str:
    """Número escrito no JSON exatamente como `literal` (ex.: "33.330")."""
    return _MARCA_NUMERO + literal


def processar_entrada(
    entrada: Dict[str, Any],
) -> Union[EntradaInvalida, Processado]:
    """Entrada montada em dicionário (sem float) → texto JSON → motor.

    Os valores criados por numero() viram o número escrito como veio.
    """
    texto = json.dumps(entrada, ensure_ascii=False)
    texto = re.sub('"' + _MARCA_NUMERO + '([^"]*)"', r"\1", texto)
    return processar_texto(texto)


RAIZ = Path(__file__).resolve().parent.parent


def rodar_cli(*argumentos: str) -> "subprocess.CompletedProcess[str]":
    """Roda `python3 -m reembolso <argumentos>` como processo real (plan §6)."""
    return subprocess.run(
        [sys.executable, "-m", "reembolso", *argumentos],
        cwd=str(RAIZ),
        capture_output=True,
        text=True,
    )
