"""Orquestra os passos do §8 da spec (plan §2, DT-005). Núcleo puro."""

from typing import Union

from reembolso import mensagens, validacao_entrada
from reembolso.leitura import Ilegivel, ObjetoLido
from reembolso.modelo import EntradaInvalida, Processado


def processar(
    documento: Union[ObjetoLido, Ilegivel],
) -> Union[EntradaInvalida, Processado]:
    """§8: passo 1 (RN-001). Os passos 2 a 10 entram nas tasks T-007 a T-018."""
    if isinstance(documento, Ilegivel):
        return EntradaInvalida(erro=mensagens.ARQUIVO_ILEGIVEL)  # RN-001, item 1
    entrada = validacao_entrada.validar(documento)
    if isinstance(entrada, EntradaInvalida):
        return entrada
    return Processado(colaborador=entrada.colaborador, periodo=entrada.periodo)
