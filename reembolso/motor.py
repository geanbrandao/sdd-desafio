"""Orquestra os passos do §8 da spec (plan §2, DT-005). Núcleo puro."""

from typing import Union

from reembolso import mensagens, validacao_entrada
from reembolso.leitura import Ilegivel, ObjetoLido
from reembolso.modelo import EntradaInvalida


def processar(documento: Union[ObjetoLido, Ilegivel]) -> EntradaInvalida:
    """§8: passo 1 (RN-001). Os passos 2 a 10 entram nas tasks T-006 a T-018."""
    if isinstance(documento, Ilegivel):
        return EntradaInvalida(erro=mensagens.ARQUIVO_ILEGIVEL)  # RN-001, item 1
    invalida = validacao_entrada.validar(documento)
    if invalida is not None:
        return invalida
    raise NotImplementedError("§8, passos seguintes: T-006 em diante")
