"""§8, passo 1: validação da entrada inteira (RN-001). Núcleo puro."""

import re
from datetime import date
from typing import Any, Optional

from reembolso import mensagens
from reembolso.leitura import ObjetoLido
from reembolso.modelo import EntradaInvalida

CAMPOS_COLABORADOR = ("id", "nome", "centro_custo")  # RN-001, item 2
CAMPOS_PERIODO = ("competencia", "inicio", "fim")    # RN-001, item 3

_DATA = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")          # DT-009
_COMPETENCIA = re.compile(r"[0-9]{4}-(0[1-9]|1[0-2])")     # DT-009


def data_real(valor: Any) -> Optional[date]:
    """Texto AAAA-MM-DD que forma uma data do calendário, ou None (DT-009)."""
    if not isinstance(valor, str) or not _DATA.fullmatch(valor):
        return None
    try:
        return date(int(valor[0:4]), int(valor[5:7]), int(valor[8:10]))
    except ValueError:
        return None


def texto_nao_vazio(valor: Any) -> bool:
    """Texto com algum caractere que não é espaço (AMB-021)."""
    return isinstance(valor, str) and valor.strip() != ""


def _ausente(objeto: ObjetoLido, campo: str) -> bool:
    return objeto.get(campo) is None  # nulo conta como ausente (AMB-020)


def _citado(objeto: ObjetoLido, campo: str) -> str:
    """Valor como veio: texto sem aspas, outro tipo como no arquivo (AMB-025)."""
    valor = objeto[campo]
    return valor if isinstance(valor, str) else objeto.fontes[campo]


def validar(documento: ObjetoLido) -> Optional[EntradaInvalida]:
    """RN-001, itens 2 a 4, na ordem da tabela (AMB-024); None se passou."""
    colaborador = documento.get("colaborador")
    if not isinstance(colaborador, ObjetoLido):
        return EntradaInvalida(mensagens.COLABORADOR_AUSENTE)
    for campo in CAMPOS_COLABORADOR:
        if _ausente(colaborador, campo):
            return EntradaInvalida(
                mensagens.CAMPO_AUSENTE_COLABORADOR.format(campo=campo)
            )
    for campo in CAMPOS_COLABORADOR:
        if not texto_nao_vazio(colaborador[campo]):
            return EntradaInvalida(
                mensagens.CAMPO_INVALIDO_COLABORADOR.format(campo=campo)
            )

    periodo = documento.get("periodo")
    if not isinstance(periodo, ObjetoLido):
        return EntradaInvalida(mensagens.PERIODO_AUSENTE)
    for campo in CAMPOS_PERIODO:
        if _ausente(periodo, campo):
            return EntradaInvalida(
                mensagens.CAMPO_AUSENTE_PERIODO.format(campo=campo)
            )
    competencia = periodo["competencia"]
    if not (isinstance(competencia, str)
            and _COMPETENCIA.fullmatch(competencia)):
        return EntradaInvalida(mensagens.COMPETENCIA_INVALIDA.format(
            valor=_citado(periodo, "competencia")))
    if data_real(periodo["inicio"]) is None:
        return EntradaInvalida(mensagens.INICIO_INVALIDO.format(
            valor=_citado(periodo, "inicio")))
    if data_real(periodo["fim"]) is None:
        return EntradaInvalida(mensagens.FIM_INVALIDO.format(
            valor=_citado(periodo, "fim")))
    return None
