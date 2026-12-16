"""Orquestra os passos do §8 da spec (plan §2, DT-005). Núcleo puro."""

from typing import Union

from reembolso import mensagens, recusa_individual, validacao_entrada
from reembolso.leitura import Ilegivel, ObjetoLido
from reembolso.modelo import EntradaInvalida, Processado


def processar(
    documento: Union[ObjetoLido, Ilegivel],
) -> Union[EntradaInvalida, Processado]:
    """§8: passos 1 (RN-001) e 2 (RN-002).

    Os passos 3 a 10 entram nas tasks T-009 a T-018.
    """
    if isinstance(documento, Ilegivel):
        return EntradaInvalida(erro=mensagens.ARQUIVO_ILEGIVEL)  # RN-001, item 1
    entrada = validacao_entrada.validar(documento)
    if isinstance(entrada, EntradaInvalida):
        return entrada
    avaliacoes = recusa_individual.avaliar(
        entrada.despesas, entrada.periodo)
    return Processado(
        colaborador=entrada.colaborador,
        periodo=entrada.periodo,
        recusadas=[a for a in avaliacoes if a.motivos],  # RN-007
    )
