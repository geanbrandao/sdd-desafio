"""§8, passos 2 a 7: recusa individual de cada despesa (RN-002 a RN-007).

Núcleo puro. Os motivos são acumulados na ordem da RN-007.
"""

from decimal import Decimal
from typing import Any, Dict, List, Optional, Tuple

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


def _id_saida(despesa: Any) -> Optional[str]:
    """§4.3: id como veio; None quando ausente ou inválido (AMB-018)."""
    if not isinstance(despesa, ObjetoLido):
        return None
    valor = despesa.get("id")
    return valor if texto_nao_vazio(valor) else None


def id_comparacao(id_valido: str) -> str:
    """AMB-022: minúsculas e sem espaços nas pontas, só para comparar."""
    return id_valido.strip().lower()


def _formato_ou_fora(despesa: Any) -> List[Motivo]:
    """§8, passo 2 (RN-002). Despesa não-objeto: motivo único."""
    if not isinstance(despesa, ObjetoLido):
        return [_motivo(mensagens.DESPESA_FORA_DO_FORMATO)]
    return _formato(despesa)


def _ids_repetidos(ids: List[Optional[str]]) -> List[List[Motivo]]:
    """§8, passo 3 (RN-003): só ids válidos, com ou sem erro de formato."""
    primeiro: Dict[str, str] = {}
    motivos: List[List[Motivo]] = []
    for id_valido in ids:
        if id_valido is None:
            motivos.append([])
            continue
        chave = id_comparacao(id_valido)
        if chave in primeiro:
            motivos.append(
                [_motivo(mensagens.ID_REPETIDO, id=primeiro[chave])])
        else:
            primeiro[chave] = id_valido
            motivos.append([])
    return motivos


def avaliar(despesas: List[Any]) -> List[AvaliacaoDespesa]:
    """Avalia cada despesa, na ordem da entrada (§8, passos 2 a 7).

    Cada passo devolve os motivos de todas as despesas; somados na ordem dos
    passos, saem na ordem da RN-007.
    """
    ids = [_id_saida(d) for d in despesas]
    passos = [
        [_formato_ou_fora(d) for d in despesas],
        _ids_repetidos(ids),
    ]
    return [
        AvaliacaoDespesa(
            posicao=i + 1,
            id_saida=ids[i],
            motivos=[m for passo in passos for m in passo[i]],
        )
        for i in range(len(despesas))
    ]
