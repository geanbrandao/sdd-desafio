"""Política: forma do arquivo (§4.4), estrutura imutável e tabela do
colaborador (plan §3, §4, DT-013, DT-014; RN-014). Núcleo puro: recebe o
documento já lido.
"""

from dataclasses import dataclass
from decimal import Decimal
from typing import Any, Dict, FrozenSet, List, Union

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


# §4.3, AMB-039: valores de `tabela` e `origem_limite` na saída
TABELA_PADRAO = "padrao"
ORIGEM_CENTRO_CUSTO = "centro_custo"
ORIGEM_PADRAO = "padrao"


@dataclass(frozen=True)
class LimiteColaborador:
    nome: str  # como no arquivo (RN-004, lista de aceitas)
    limite: Decimal
    origem: str  # ORIGEM_CENTRO_CUSTO | ORIGEM_PADRAO (AMB-039)


@dataclass(frozen=True)
class TabelaColaborador:
    """RN-014: limites do colaborador por categoria normalizada, na ordem da
    RN-004 (`padrao` e depois as só do centro de custo)."""

    nome: str  # `tabela` da saída (AMB-039)
    limites: Dict[str, LimiteColaborador]  # inclui limite zero (AMB-033)
    categorias_da_politica: FrozenSet[str]  # todas, normalizadas (AMB-032)
    limiar_nota_fiscal: Decimal  # RN-008

    def reembolsaveis(self) -> Dict[str, LimiteColaborador]:
        """RN-004: categorias com limite maior que zero, na ordem."""
        return {chave: limite for chave, limite in self.limites.items()
                if limite.limite > 0}

    def aceitas(self) -> List[str]:
        """RN-004: lista de aceitas da mensagem, nomes como no arquivo."""
        return [limite.nome for limite in self.reembolsaveis().values()]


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



def tabela_do_colaborador(
    politica: Politica, centro_custo: str,
) -> TabelaColaborador:
    """RN-014: centro de custo comparado normalizado (AMB-031, decisão 2);
    por categoria, o limite do centro de custo, senão o da `padrao` (decisão
    1); limite zero fica na tabela (AMB-033); ordem da RN-004."""
    centro = politica.centros_custo.get(normalizar_nome(centro_custo))
    proprias = centro.categorias if centro is not None else {}
    limites = {}
    for chave, categoria in politica.padrao.items():
        if chave in proprias:
            limites[chave] = LimiteColaborador(
                categoria.nome, proprias[chave].limite, ORIGEM_CENTRO_CUSTO)
        else:
            limites[chave] = LimiteColaborador(
                categoria.nome, categoria.limite, ORIGEM_PADRAO)
    for chave, categoria in proprias.items():
        if chave not in limites:
            limites[chave] = LimiteColaborador(
                categoria.nome, categoria.limite, ORIGEM_CENTRO_CUSTO)
    nome = centro.nome if centro is not None else TABELA_PADRAO
    todas = set(politica.padrao)
    for tabela in politica.centros_custo.values():
        todas.update(tabela.categorias)
    return TabelaColaborador(nome, limites, frozenset(todas),
                             politica.limiar_nota_fiscal)
