"""Orquestra os passos do §8 da spec (plan §2, DT-005). Núcleo puro."""

from typing import Union

from reembolso import calculo, mensagens, recusa_individual, validacao_entrada
from reembolso.leitura import Ilegivel, ObjetoLido
from reembolso.modelo import EntradaInvalida, Processado


def processar(
    documento: Union[ObjetoLido, Ilegivel],
) -> Union[EntradaInvalida, Processado]:
    """§8: passos 1 (RN-001), 2 a 7 (RN-002 a RN-007) e 8 (RN-008).

    O passo 9 entra na T-015; o 10, nas tasks T-017 e T-018.
    """
    if isinstance(documento, Ilegivel):
        return EntradaInvalida(erro=mensagens.ARQUIVO_ILEGIVEL)  # RN-001, item 1
    entrada = validacao_entrada.validar(documento)
    if isinstance(entrada, EntradaInvalida):
        return entrada
    avaliacoes = recusa_individual.avaliar(
        entrada.despesas, entrada.periodo)
    aceitas = [a.despesa for a in avaliacoes
               if not a.motivos and a.despesa is not None]  # RN-007
    return Processado(
        colaborador=entrada.colaborador,
        periodo=entrada.periodo,
        grupos=calculo.calcular(aceitas),
        recusadas=[a for a in avaliacoes if a.motivos],  # RN-007
    )
