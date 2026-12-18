"""Política: forma do arquivo (§4.4) e estrutura imutável (plan §3, §4,
DT-013, DT-014). Núcleo puro: recebe o documento já lido.

As constantes do fim do módulo (DT-006) ficam até a T-028, ainda usadas
pelas regras.
"""

from dataclasses import dataclass
from decimal import Decimal
from typing import Any, Dict, List, Union

from reembolso import mensagens, numeros
from reembolso.leitura import ObjetoLido
from reembolso.modelo import ProblemaArquivo
from reembolso.validacao_entrada import texto_nao_vazio


@dataclass(frozen=True)
class CategoriaPolitica:
    nome: str  # como no arquivo (RN-004, lista de aceitas)
    limite: Decimal  # zero: não reembolsável (AMB-033)


@dataclass(frozen=True)
class TabelaCentroCusto:
    nome: str  # como no arquivo (`tabela` da saída, AMB-039)
    categorias: Dict[str, CategoriaPolitica]  # chave normalizada, ordem do arquivo


@dataclass(frozen=True)
class Politica:
    """Sem campo para `acrescimo_em_viagem_percentual` (RN-010) nem para
    `vigencia` (AMB-040) ou outro campo fora do §4.4."""

    padrao: Dict[str, CategoriaPolitica]
    centros_custo: Dict[str, TabelaCentroCusto]  # chave normalizada (AMB-031)
    limiar_nota_fiscal: Decimal  # RN-008


def normalizar_nome(nome: str) -> str:
    """AMB-013, AMB-021, AMB-031: minúsculas e sem espaços nas pontas."""
    return nome.strip().lower()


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


def _nomes(objeto: ObjetoLido, lugar: str) -> List[str]:
    """Nomes do objeto, na ordem do arquivo; um nome repetido depois de
    normalizado é problema (AMB-030, complemento)."""
    vistos = set()
    for nome in objeto.chaves:
        chave = normalizar_nome(nome)
        if chave in vistos:
            raise _Problema(lugar + "." + nome,
                            mensagens.PROBLEMA_NOME_REPETIDO)
        vistos.add(chave)
    return objeto.chaves


def _quantia(valor: Any, lugar: str) -> Decimal:
    """§4.4: número maior ou igual a zero, até duas casas (§4.1)."""
    if valor is None:
        raise _Problema(lugar, mensagens.PROBLEMA_AUSENTE)
    if not numeros.eh_numero(valor):
        raise _Problema(lugar, mensagens.PROBLEMA_NAO_NUMERO)
    if numeros.tem_expoente(valor):
        raise _Problema(lugar, mensagens.PROBLEMA_EXPOENTE)
    quantia = numeros.quantia(valor)
    if quantia < 0:
        raise _Problema(lugar, mensagens.PROBLEMA_NEGATIVO)
    if numeros.mais_de_duas_casas(valor):
        raise _Problema(lugar, mensagens.PROBLEMA_CASAS_DECIMAIS)
    return quantia


def _categorias(valor: Any, lugar: str) -> Dict[str, CategoriaPolitica]:
    """§4.4: objeto com ao menos uma categoria; nome texto não vazio; valor
    objeto com `limite`."""
    tabela = _objeto(valor, lugar)
    if not tabela:
        raise _Problema(lugar, mensagens.PROBLEMA_SEM_CATEGORIA)
    categorias = {}
    for nome in _nomes(tabela, lugar):
        if not texto_nao_vazio(nome):  # AMB-021
            raise _Problema(lugar, mensagens.PROBLEMA_NOME_VAZIO)
        lugar_categoria = lugar + "." + nome
        limite = _quantia(_objeto(tabela[nome], lugar_categoria).get("limite"),
                          lugar_categoria + ".limite")
        categorias[normalizar_nome(nome)] = CategoriaPolitica(nome, limite)
    return categorias


def _validar(documento: ObjetoLido) -> Politica:
    padrao = _categorias(documento.get("padrao"), "padrao")
    centros = {}
    objeto = _objeto(documento.get("centros_custo"), "centros_custo")
    for nome in _nomes(objeto, "centros_custo"):
        centros[normalizar_nome(nome)] = TabelaCentroCusto(
            nome, _categorias(objeto[nome], "centros_custo." + nome))
    limiar = _quantia(documento.get("nota_fiscal_obrigatoria_acima_de"),
                      "nota_fiscal_obrigatoria_acima_de")
    return Politica(padrao, centros, limiar)


def validar(documento: Any) -> Union[Politica, ProblemaArquivo]:
    """§4.4 (AMB-030): documento lido → Politica ou o primeiro problema.

    `Ilegivel` (inexistente, não UTF-8, não JSON, raiz não objeto) vira
    "arquivo ilegível". Campos fora do §4.4 não são lidos (DT-013).
    """
    if not isinstance(documento, ObjetoLido):
        return ProblemaArquivo(mensagens.PROBLEMA_ARQUIVO_ILEGIVEL)
    try:
        return _validar(documento)
    except _Problema as problema:
        return ProblemaArquivo(problema.texto)


# DT-006 (cai na 1.2): até a T-028, usadas pelas regras.
# RN-009; a ordem do dict é a ordem dos grupos na saída (§4.3)
LIMITE_DIARIO = {
    "alimentacao": Decimal("60.00"),
    "transporte_urbano": Decimal("80.00"),
    "hospedagem": Decimal("250.00"),
}
CATEGORIAS_ACEITAS = tuple(LIMITE_DIARIO)  # RN-004
LIMIAR_NOTA_FISCAL = Decimal("100.00")  # RN-008: exige nota quando soma da data > limiar
