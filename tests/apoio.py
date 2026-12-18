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

from reembolso import (
    cambio,
    escrita,
    motor,
    politica,
    recusa_individual,
    validacao_entrada,
)
from reembolso.cli import CAMBIO_PADRAO, POLITICA_PADRAO
from reembolso.leitura import Ilegivel, ObjetoLido, ler_arquivo, ler_texto
from reembolso.modelo import (
    AvaliacaoDespesa,
    EntradaInvalida,
    EntradaValida,
    Grupo,
    Processado,
)


def _politica_padrao() -> politica.Politica:
    """Política padrão, lida uma vez para os testes de regra (plan DT-005,
    DT-015; §7, cabeçalho)."""
    lida = politica.validar(ler_arquivo(str(POLITICA_PADRAO)))
    assert isinstance(lida, politica.Politica), lida
    return lida


def _cambio_padrao() -> cambio.Cambio:
    """Câmbio padrão, lido uma vez para os testes de regra (DT-015)."""
    lido = cambio.validar(ler_arquivo(str(CAMBIO_PADRAO)))
    assert isinstance(lido, cambio.Cambio), lido
    return lido


POLITICA = _politica_padrao()
CAMBIO = _cambio_padrao()


def processar_texto(
    texto: str, politica_usada: Optional[politica.Politica] = None,
    cambio_usado: Optional[cambio.Cambio] = None,
) -> Union[EntradaInvalida, Processado]:
    """Lê o texto como o arquivo seria lido e chama o motor, sem disco.

    `politica_usada` e `cambio_usado`: montados em texto quando o Aceite pede
    outros; sem eles, os padrão.
    """
    return motor.processar(
        ler_texto(texto), politica_usada or POLITICA, cambio_usado or CAMBIO)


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
            item.pop(campo, None)  # ex.: `moeda`, que a base não traz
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
    politica_usada: Optional[politica.Politica] = None,
    cambio_usado: Optional[cambio.Cambio] = None,
) -> Union[EntradaInvalida, Processado]:
    """Entrada montada em dicionário (sem float) → texto JSON → motor."""
    return processar_texto(_texto_json(entrada), politica_usada, cambio_usado)


def politica_de(texto: str) -> politica.Politica:
    """Política montada em texto JSON (plan §6), já validada."""
    lida = politica.validar(ler_texto(texto))
    assert isinstance(lida, politica.Politica), lida
    return lida


def cambio_de(texto: str) -> cambio.Cambio:
    """Câmbio montado em texto JSON (plan §6), já validado."""
    lido = cambio.validar(ler_texto(texto))
    assert isinstance(lido, cambio.Cambio), lido
    return lido


def gravado(
    *despesas: Any, centro_custo: Optional[str] = None,
    cambio_usado: Optional[cambio.Cambio] = None,
) -> bytes:
    """Bytes do arquivo que a escrita grava para estas despesas (DT-007)."""
    resultado = processar_entrada(
        entrada_com_despesas(*despesas, centro_custo=centro_custo),
        cambio_usado=cambio_usado)
    with tempfile.TemporaryDirectory() as pasta:
        caminho = Path(pasta) / "resultado.json"
        escrita.gravar(resultado, str(caminho))
        return caminho.read_bytes()


def lido(conteudo: bytes) -> Any:
    """Saída gravada → JSON com números como Decimal e chaves na ordem."""
    return json.loads(conteudo.decode("utf-8"), parse_float=Decimal,
                      object_pairs_hook=OrderedDict)


def grupos(
    *despesas: Any, centro_custo: Optional[str] = None,
) -> Dict[Tuple[str, str], Grupo]:
    """Grupos da saída para estas despesas, por (data AAAA-MM-DD, categoria).

    Por chave, para o teste não depender da ordem dos grupos (§4.3, T-018).
    """
    resultado = processar_entrada(
        entrada_com_despesas(*despesas, centro_custo=centro_custo))
    assert isinstance(resultado, Processado), resultado
    return {(g.data.isoformat(), g.categoria): g for g in resultado.grupos}


def situacoes(
    *despesas: Any, centro_custo: Optional[str] = None,
) -> Dict[Tuple[str, str], Tuple[str, Decimal]]:
    """(data, categoria) → (situacao, valor_reembolsavel) de cada grupo."""
    return {
        chave: (g.situacao, g.valor_reembolsavel)
        for chave, g in grupos(*despesas, centro_custo=centro_custo).items()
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
    centro_custo = valida.colaborador["centro_custo"]
    tabela = politica.tabela_do_colaborador(POLITICA, centro_custo)  # RN-014
    return recusa_individual.avaliar(
        valida.despesas, valida.periodo, tabela, centro_custo, CAMBIO)
