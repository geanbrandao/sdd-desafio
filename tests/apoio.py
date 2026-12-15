"""Apoio de teste: entrada em texto JSON → leitura real → motor (plan §6)."""

import copy
import json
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


def processar_entrada(
    entrada: Dict[str, Any],
) -> Union[EntradaInvalida, Processado]:
    """Entrada montada em dicionário (sem float) → texto JSON → motor."""
    return processar_texto(json.dumps(entrada, ensure_ascii=False))


RAIZ = Path(__file__).resolve().parent.parent


def rodar_cli(*argumentos: str) -> "subprocess.CompletedProcess[str]":
    """Roda `python3 -m reembolso <argumentos>` como processo real (plan §6)."""
    return subprocess.run(
        [sys.executable, "-m", "reembolso", *argumentos],
        cwd=str(RAIZ),
        capture_output=True,
        text=True,
    )
