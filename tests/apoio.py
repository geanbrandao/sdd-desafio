"""Apoio de teste: entrada em texto JSON → leitura real → motor (plan §6)."""

import copy
import json
import os
import re
import subprocess
import sys
import tempfile
from collections import OrderedDict
from decimal import Decimal
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple, Union

from reembolso import escrita, motor, recusa_individual, validacao_entrada
from reembolso.leitura import Ilegivel, ObjetoLido, ler_texto
from reembolso.modelo import (
    AvaliacaoDespesa,
    EntradaInvalida,
    EntradaValida,
    Grupo,
    Processado,
)


def processar_texto(texto: str) -> Union[EntradaInvalida, Processado]:
    """Lê o texto como o arquivo seria lido e chama o motor, sem disco."""
    return motor.processar(ler_texto(texto))


# Entrada válida pela RN-001 (formato do §4.1), base para os testes mudarem um
# campo por vez. Centro de custo fora da política (§7, cabeçalho; D-022).
_ENTRADA_VALIDA: Dict[str, Any] = {
    "colaborador": {
        "id": "c-0417",
        "nome": "Marina Volpi",
        "centro_custo": "CC-FORA-DA-POLITICA",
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


def entrada_com_despesas(
    *despesas: Any, centro_custo: Optional[str] = None,
) -> Dict[str, Any]:
    """Entrada válida com esta lista de despesas.

    `centro_custo`: para os testes que citam um centro de custo (plan §6);
    sem ele, o da entrada-base, fora da política.
    """
    entrada = entrada_valida()
    entrada["despesas"] = list(despesas)
    if centro_custo is not None:
        entrada["colaborador"]["centro_custo"] = centro_custo
    return entrada


_MARCA_NUMERO = "§numero§"


def numero(literal: str) -> str:
    """Número escrito no JSON exatamente como `literal` (ex.: "33.330")."""
    return _MARCA_NUMERO + literal


def _texto_json(entrada: Dict[str, Any]) -> str:
    """Dicionário (sem float) → texto JSON; numero() vira o número como veio."""
    texto = json.dumps(entrada, ensure_ascii=False)
    return re.sub('"' + _MARCA_NUMERO + '([^"]*)"', r"\1", texto)


def ler_json(dados: Dict[str, Any]) -> Union[ObjetoLido, Ilegivel]:
    """Dicionário (sem float; números com numero()) → leitura real (DT-002)."""
    return ler_texto(_texto_json(dados))


def processar_entrada(
    entrada: Dict[str, Any],
) -> Union[EntradaInvalida, Processado]:
    """Entrada montada em dicionário (sem float) → texto JSON → motor."""
    return processar_texto(_texto_json(entrada))


def gravado(*despesas: Any) -> bytes:
    """Bytes do arquivo que a escrita grava para estas despesas (DT-007)."""
    resultado = processar_entrada(entrada_com_despesas(*despesas))
    with tempfile.TemporaryDirectory() as pasta:
        caminho = Path(pasta) / "resultado.json"
        escrita.gravar(resultado, str(caminho))
        return caminho.read_bytes()


def lido(conteudo: bytes) -> Any:
    """Saída gravada → JSON com números como Decimal e chaves na ordem."""
    return json.loads(conteudo.decode("utf-8"), parse_float=Decimal,
                      object_pairs_hook=OrderedDict)


def grupos(*despesas: Any) -> Dict[Tuple[str, str], Grupo]:
    """Grupos da saída para estas despesas, por (data AAAA-MM-DD, categoria).

    Por chave, para o teste não depender da ordem dos grupos (§4.3, T-018).
    """
    resultado = processar_entrada(entrada_com_despesas(*despesas))
    assert isinstance(resultado, Processado), resultado
    return {(g.data.isoformat(), g.categoria): g for g in resultado.grupos}


def situacoes(*despesas: Any) -> Dict[Tuple[str, str], Tuple[str, Decimal]]:
    """(data, categoria) → (situacao, valor_reembolsavel) de cada grupo."""
    return {
        chave: (g.situacao, g.valor_reembolsavel)
        for chave, g in grupos(*despesas).items()
    }


def ids(grupo: Grupo) -> List[str]:
    """Ids das despesas do grupo, na ordem em que estão nele."""
    return [d.id for d in grupo.despesas]


RAIZ = Path(__file__).resolve().parent.parent


def rodar_cli(
    *argumentos: str, pasta: Optional[Path] = None,
) -> "subprocess.CompletedProcess[str]":
    """Roda `python3 -m reembolso <argumentos>` como processo real (plan §6).

    `pasta`: de onde o comando roda (caso 55); o pacote vem do repositório.
    """
    ambiente = dict(os.environ, PYTHONPATH=str(RAIZ))
    return subprocess.run(
        [sys.executable, "-m", "reembolso", *argumentos],
        cwd=str(pasta or RAIZ),
        env=ambiente,
        capture_output=True,
        text=True,
    )


def avaliar_entrada(entrada: Dict[str, Any]) -> List[AvaliacaoDespesa]:
    """Avaliação de todas as despesas, recusadas ou não (§8, passos 2 a 7).

    Para conferir o que a saída do motor só mostra nos grupos (ex.: categoria
    normalizada) antes de existirem grupos.
    """
    valida = validacao_entrada.validar(ler_texto(_texto_json(entrada)))
    assert isinstance(valida, EntradaValida), valida
    return recusa_individual.avaliar(valida.despesas, valida.periodo)
