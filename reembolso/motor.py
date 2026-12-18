"""Orquestra os passos do §8 da spec (plan §2, DT-005). Núcleo puro."""

from typing import Union

from reembolso import (
    calculo,
    mensagens,
    recusa_individual,
    resultado,
    validacao_entrada,
)
from reembolso.cambio import Cambio
from reembolso.leitura import Ilegivel, ObjetoLido
from reembolso.modelo import EntradaInvalida, Processado
from reembolso.politica import Politica, tabela_do_colaborador


def processar(
    documento: Union[ObjetoLido, Ilegivel], politica: Politica,
    cambio: Cambio,
) -> Union[EntradaInvalida, Processado]:
    """§8: passos 1 (RN-001, com a tabela do colaborador da RN-014), 2 a 7
    (RN-002 a RN-007), 8 e 9 (RN-008 a RN-010) e 10 (RN-011, RN-012).
    `politica` e `cambio` chegam já validados (passo 0, plan DT-005)."""
    if isinstance(documento, Ilegivel):
        return EntradaInvalida(erro=mensagens.ARQUIVO_ILEGIVEL)  # RN-001, item 1
    entrada = validacao_entrada.validar(documento)
    if isinstance(entrada, EntradaInvalida):
        return entrada
    centro_custo = entrada.colaborador["centro_custo"]
    tabela = tabela_do_colaborador(politica, centro_custo)  # RN-014
    avaliacoes = recusa_individual.avaliar(
        entrada.despesas, entrada.periodo, tabela, centro_custo, cambio)
    aceitas = [a.despesa for a in avaliacoes
               if not a.motivos and a.despesa is not None]  # RN-007
    return resultado.montar(
        entrada,
        tabela,
        calculo.calcular(aceitas, tabela),
        [a for a in avaliacoes if a.motivos],  # RN-007
    )
