"""Câmbio: forma do arquivo (§4.4), taxa vigente (AMB-035, plan DT-016) e
valor em reais (AMB-036, plan DT-003). Núcleo puro: recebe o documento já
lido."""

from bisect import bisect_right
from dataclasses import dataclass
from datetime import date
from decimal import ROUND_HALF_UP, Decimal
from typing import Any, Dict, List, Optional, Tuple, Union

from reembolso import mensagens, numeros
from reembolso.leitura import NumeroLido, ObjetoLido
from reembolso.modelo import ProblemaArquivo
from reembolso.validacao_entrada import data_real, texto_nao_vazio


@dataclass(frozen=True)
class TaxaUsada:
    taxa: Decimal
    literal: str  # como no arquivo (§4.3, `taxa`)
    data: date    # `data_taxa` (AMB-035)


@dataclass(frozen=True)
class Cambio:
    # moeda normalizada → (data, taxa) em ordem crescente de data (DT-016)
    taxas: Dict[str, List[Tuple[date, NumeroLido]]]


def normalizar_moeda(moeda: str) -> str:
    """RN-015 (AMB-021): maiúsculas e sem espaços nas pontas."""
    return moeda.strip().upper()


class _Problema(Exception):
    """Interrompe a validação no primeiro problema do arquivo (DT-014)."""

    def __init__(self, lugar: str, problema: str) -> None:
        super().__init__(lugar)
        self.texto = mensagens.PROBLEMA_NO_ARQUIVO.format(
            lugar=lugar, problema=problema)


def _objeto(valor: Any, lugar: str) -> ObjetoLido:
    if valor is None:  # nulo conta como ausente (AMB-020)
        raise _Problema(lugar, mensagens.PROBLEMA_AUSENTE)
    if not isinstance(valor, ObjetoLido):
        raise _Problema(lugar, mensagens.PROBLEMA_NAO_OBJETO)
    return valor


def _taxa(valor: Any, lugar: str) -> NumeroLido:
    """§4.4: número maior que zero, sem expoente (§4.1)."""
    if valor is None:
        raise _Problema(lugar, mensagens.PROBLEMA_AUSENTE)
    if not numeros.eh_numero(valor):
        raise _Problema(lugar, mensagens.PROBLEMA_NAO_NUMERO)
    if numeros.tem_expoente(valor):
        raise _Problema(lugar, mensagens.PROBLEMA_EXPOENTE)
    if numeros.quantia(valor) <= 0:
        raise _Problema(lugar, mensagens.PROBLEMA_NAO_POSITIVO)
    return valor


def _validar(documento: ObjetoLido) -> Cambio:
    taxas: Dict[str, List[Tuple[date, NumeroLido]]] = {}
    por_data = _objeto(documento.get("taxas"), "taxas")
    datas_vistas = set()
    for chave_data in por_data.chaves:
        lugar = "taxas." + chave_data
        data = data_real(chave_data)  # DT-009
        if data is None:
            raise _Problema(lugar, mensagens.PROBLEMA_DATA_INVALIDA)
        if chave_data in datas_vistas:  # AMB-030, complemento (D-034)
            raise _Problema(lugar, mensagens.PROBLEMA_DATA_REPETIDA)
        datas_vistas.add(chave_data)
        objeto = _objeto(por_data[chave_data], lugar)
        vistas = set()
        for moeda in objeto.chaves:
            if not texto_nao_vazio(moeda):  # AMB-021
                raise _Problema(lugar, mensagens.PROBLEMA_MOEDA_VAZIA)
            chave = normalizar_moeda(moeda)
            if chave in vistas:  # AMB-030, complemento
                raise _Problema(lugar + "." + moeda,
                                mensagens.PROBLEMA_NOME_REPETIDO)
            vistas.add(chave)
            taxa = _taxa(objeto[moeda], lugar + "." + moeda)
            taxas.setdefault(chave, []).append((data, taxa))
    for lista in taxas.values():
        lista.sort(key=lambda par: par[0])
    return Cambio(taxas)


def validar(documento: Any) -> Union[Cambio, ProblemaArquivo]:
    """§4.4 (AMB-030): documento lido → Cambio ou o primeiro problema.

    `Ilegivel` vira "arquivo ilegível". Campos fora do §4.4 não são lidos.
    """
    if not isinstance(documento, ObjetoLido):
        return ProblemaArquivo(mensagens.PROBLEMA_ARQUIVO_ILEGIVEL)
    try:
        return _validar(documento)
    except _Problema as problema:
        return ProblemaArquivo(problema.texto)


def taxa_vigente(cambio: Cambio, moeda: str, data: date) -> Optional[TaxaUsada]:
    """AMB-035 (DT-016): taxa da data ou da anterior mais próxima com taxa
    para a moeda, sem limite de dias; None se não houver."""
    lista = cambio.taxas.get(normalizar_moeda(moeda), [])
    i = bisect_right([d for d, _ in lista], data)
    if i == 0:
        return None
    data_taxa, taxa = lista[i - 1]
    return TaxaUsada(numeros.quantia(taxa), taxa.literal, data_taxa)


def em_reais(valor: Decimal, taxa: Decimal) -> Decimal:
    """AMB-036 (DT-003): único arredondamento do núcleo, ao centavo, meio
    centavo para cima."""
    return (valor * taxa).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
