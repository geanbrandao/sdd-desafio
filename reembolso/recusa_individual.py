"""§8, passos 2 a 7: recusa individual de cada despesa (RN-002 a RN-007).

Núcleo puro. Os motivos são acumulados na ordem da RN-007.
"""

from decimal import Decimal
from typing import Any, List, Optional, Tuple

from reembolso import mensagens
from reembolso.leitura import NumeroLido, ObjetoLido
from reembolso.modelo import AvaliacaoDespesa, Motivo
from reembolso.validacao_entrada import data_real, texto_nao_vazio


def _motivo(par: Tuple[str, str], **valores: str) -> Motivo:
    codigo, mensagem = par
    return Motivo(codigo, mensagem.format(**valores))


def _texto(despesa: ObjetoLido, campo: str, nao_vazio: bool) -> List[Motivo]:
    """RN-002: campo de texto (presente, texto e, se pedido, não vazio)."""
    valor = despesa.get(campo)
    if valor is None:  # nulo conta como ausente (AMB-020)
        return [_motivo(mensagens.CAMPO_AUSENTE, campo=campo)]
    if not isinstance(valor, str):
        return [_motivo(mensagens.TIPO_INVALIDO, campo=campo)]
    if nao_vazio and not texto_nao_vazio(valor):  # AMB-021
        return [_motivo(mensagens.CAMPO_VAZIO, campo=campo)]
    return []


def _data(despesa: ObjetoLido) -> List[Motivo]:
    """RN-002: `data` presente, texto e data real AAAA-MM-DD (DT-009)."""
    motivos = _texto(despesa, "data", nao_vazio=False)
    if not motivos and data_real(despesa["data"]) is None:
        motivos = [_motivo(mensagens.DATA_INVALIDA, data=despesa["data"])]
    return motivos


def _valor(despesa: ObjetoLido) -> List[Motivo]:
    """RN-002: `valor` presente, número, > 0, até duas casas (DT-002)."""
    valor = despesa.get("valor")
    if valor is None:  # AMB-020
        return [_motivo(mensagens.CAMPO_AUSENTE, campo="valor")]
    if not isinstance(valor, NumeroLido) or "e" in valor.literal.lower():
        # texto, verdadeiro/falso, lista...; expoente (AMB-026, complemento 2)
        return [_motivo(mensagens.TIPO_INVALIDO, campo="valor")]
    motivos = []
    quantia = Decimal(valor.literal)
    if quantia < 0:
        motivos.append(_motivo(mensagens.VALOR_NEGATIVO))  # AMB-012
    elif quantia == 0:
        motivos.append(_motivo(mensagens.VALOR_ZERO))  # AMB-017
    if len(valor.literal.partition(".")[2]) > 2:  # como escrito (AMB-026)
        motivos.append(_motivo(mensagens.VALOR_CASAS_DECIMAIS))  # AMB-014
    return motivos


def _tem_nota_fiscal(despesa: ObjetoLido) -> List[Motivo]:
    """RN-002: `tem_nota_fiscal` presente e verdadeiro ou falso."""
    valor = despesa.get("tem_nota_fiscal")
    if valor is None:  # AMB-020; nunca se assume "sem nota" (AMB-018)
        return [_motivo(mensagens.CAMPO_AUSENTE, campo="tem_nota_fiscal")]
    if type(valor) is not bool:
        return [_motivo(mensagens.TIPO_INVALIDO, campo="tem_nota_fiscal")]
    return []


def _formato(despesa: ObjetoLido) -> List[Motivo]:
    """RN-002: todos os erros de formato, na ordem dos campos da tabela."""
    return (
        _texto(despesa, "id", nao_vazio=True)
        + _data(despesa)
        + _texto(despesa, "categoria", nao_vazio=False)
        + _texto(despesa, "descricao", nao_vazio=True)
        + _texto(despesa, "fornecedor", nao_vazio=True)
        + _valor(despesa)
        + _tem_nota_fiscal(despesa)
    )


def _id_saida(despesa: ObjetoLido) -> Optional[str]:
    """§4.3: id como veio; None quando ausente ou inválido (AMB-018)."""
    valor = despesa.get("id")
    return valor if texto_nao_vazio(valor) else None


def avaliar(despesas: List[Any]) -> List[AvaliacaoDespesa]:
    """Avalia cada despesa, na ordem da entrada (§8, passos 2 a 7)."""
    avaliacoes = []
    for posicao, despesa in enumerate(despesas, start=1):
        if not isinstance(despesa, ObjetoLido):  # RN-002: único motivo
            avaliacoes.append(AvaliacaoDespesa(
                posicao, None, [_motivo(mensagens.DESPESA_FORA_DO_FORMATO)]))
            continue
        avaliacoes.append(
            AvaliacaoDespesa(posicao, _id_saida(despesa), _formato(despesa)))
    return avaliacoes
