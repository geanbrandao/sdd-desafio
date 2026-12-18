"""Leitura do arquivo de entrada (borda de I/O): plan §2, §3, DT-002, DT-004."""

import json
import json.decoder
import json.scanner
from dataclasses import dataclass
from typing import Any, Callable, Dict, List, Tuple, Union


@dataclass(frozen=True)
class NumeroLido:
    """Número da entrada guardado como o texto escrito no arquivo (DT-002)."""

    literal: str


class ObjetoLido(dict):
    """Objeto JSON com o texto exato de cada valor no arquivo (DT-004, AMB-025).

    `chaves`: todas as chaves na ordem do arquivo, inclusive as repetidas, que
    o dict guarda uma vez só (AMB-030, complemento).
    """

    def __init__(self, pares: List[Tuple[str, Any]], fontes: Dict[str, str]):
        super().__init__(pares)
        self.fontes = fontes
        self.chaves = [chave for chave, _ in pares]


@dataclass(frozen=True)
class Ilegivel:
    """RN-001, item 1: arquivo que não pode ser lido como objeto JSON."""


class _ConstanteInvalida(ValueError):
    """NaN/Infinity não são JSON (RFC 8259): arquivo ilegível (DT-002)."""


def _recusar_constante(nome: str) -> Any:
    raise _ConstanteInvalida(nome)


def _ler_objeto(
    s_and_end: Tuple[str, int],
    strict: bool,
    scan_once: Callable[[str, int], Tuple[Any, int]],
    object_hook: Any,
    object_pairs_hook: Any,
    memo: Any = None,
) -> Tuple[ObjetoLido, int]:
    """parse_object que guarda o trecho do arquivo de cada valor (DT-004)."""
    texto = s_and_end[0]
    trechos: List[str] = []

    def ler_valor(s: str, inicio: int) -> Tuple[Any, int]:
        valor, fim = scan_once(s, inicio)
        trechos.append(texto[inicio:fim])
        return valor, fim

    pares, fim = json.decoder.JSONObject(
        s_and_end, strict, ler_valor, None, lambda p: p, memo
    )
    fontes = {chave: trecho for (chave, _), trecho in zip(pares, trechos)}
    return ObjetoLido(pares, fontes), fim


class _Decodificador(json.JSONDecoder):
    def __init__(self) -> None:
        super().__init__(
            parse_float=NumeroLido,
            parse_int=NumeroLido,
            parse_constant=_recusar_constante,
        )
        self.parse_object = _ler_objeto
        # Só o leitor em Python puro usa um parse_object próprio (DT-004).
        self.scan_once = json.scanner.py_make_scanner(self)


def ler_texto(texto: str) -> Union[ObjetoLido, Ilegivel]:
    """Texto JSON → raiz lida, ou Ilegivel (RN-001, item 1)."""
    try:
        raiz = _Decodificador().decode(texto)
    except ValueError:
        return Ilegivel()
    if not isinstance(raiz, ObjetoLido):
        return Ilegivel()
    return raiz


def ler_arquivo(caminho: str) -> Union[ObjetoLido, Ilegivel]:
    """Arquivo → raiz lida, ou Ilegivel (RN-001, item 1; AMB-028, decisão 1)."""
    try:
        with open(caminho, "rb") as arquivo:
            conteudo = arquivo.read()
    except OSError:
        return Ilegivel()
    try:
        texto = conteudo.decode("utf-8")
    except UnicodeDecodeError:
        return Ilegivel()
    return ler_texto(texto)
