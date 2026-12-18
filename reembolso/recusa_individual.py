"""§8, passos 2 a 7: recusa individual de cada despesa (RN-002 a RN-007,
cotação da RN-015).

Núcleo puro. Os motivos são acumulados na ordem da RN-007.
"""

from decimal import Decimal
from typing import Any, Dict, List, Optional, Tuple

from reembolso import mensagens, numeros
from reembolso.cambio import (
    Cambio,
    TaxaUsada,
    em_reais,
    normalizar_moeda,
    taxa_vigente,
)
from reembolso.leitura import ObjetoLido
from reembolso.modelo import AvaliacaoDespesa, DespesaValida, Motivo
from reembolso.politica import TabelaColaborador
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
    if not numeros.eh_numero(valor) or numeros.tem_expoente(valor):
        # texto, verdadeiro/falso, lista...; expoente (AMB-026, complemento 2)
        return [_motivo(mensagens.TIPO_INVALIDO, campo="valor")]
    motivos = []
    quantia = numeros.quantia(valor)
    if quantia < 0:
        motivos.append(_motivo(mensagens.VALOR_NEGATIVO))  # AMB-012
    elif quantia == 0:
        motivos.append(_motivo(mensagens.VALOR_ZERO))  # AMB-017
    if numeros.mais_de_duas_casas(valor):  # como escrito (AMB-026)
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


MOEDA_AUSENTE = "BRL"  # AMB-034: moeda ausente ou nula vale BRL


def _moeda(despesa: ObjetoLido) -> List[Motivo]:
    """RN-002: `moeda` ausente (vale BRL) ou texto não vazio (AMB-034)."""
    if despesa.get("moeda") is None:  # AMB-020
        return []
    return _texto(despesa, "moeda", nao_vazio=True)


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
        + _moeda(despesa)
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


def normalizar_categoria(categoria: str) -> str:
    """RN-004 (AMB-013, AMB-021): minúsculas e sem espaços nas pontas."""
    return categoria.strip().lower()


def _categoria(despesa: Any, tabela: TabelaColaborador,
               centro_custo: str) -> List[Motivo]:
    """§8, passo 4 (RN-004): toda despesa com `categoria` texto, contra a
    tabela do colaborador (RN-014). Limite zero ou categoria só de outro
    centro de custo: fora do centro de custo (AMB-032, AMB-033)."""
    if not isinstance(despesa, ObjetoLido):
        return []
    categoria = despesa.get("categoria")
    if not isinstance(categoria, str):
        return []
    normalizada = normalizar_categoria(categoria)
    if normalizada in tabela.reembolsaveis():
        return []
    if (normalizada in tabela.limites
            or normalizada in tabela.categorias_da_politica):
        return [_motivo(mensagens.CATEGORIA_FORA_DO_CENTRO_DE_CUSTO,
                        categoria=categoria, centro_custo=centro_custo)]
    return [_motivo(
        mensagens.CATEGORIA_NAO_RECONHECIDA,
        categoria=categoria,
        aceitas=", ".join(tabela.aceitas()),
    )]


def _periodo(despesa: Any, periodo: Dict[str, str]) -> List[Motivo]:
    """§8, passo 5 (RN-005): toda despesa com data válida; pontas incluídas."""
    if not isinstance(despesa, ObjetoLido):
        return []
    data = data_real(despesa.get("data"))
    inicio, fim = data_real(periodo["inicio"]), data_real(periodo["fim"])
    assert inicio is not None and fim is not None  # garantido pela RN-001
    if data is None or inicio <= data <= fim:
        return []
    return [_motivo(mensagens.FORA_DO_PERIODO, data=despesa["data"],
                    inicio=periodo["inicio"], fim=periodo["fim"])]


def _cotacao(
    despesa: Any, cambio: Cambio,
) -> Tuple[List[Motivo], Optional[TaxaUsada]]:
    """§8, passo 5 (RN-015): só com data e moeda válidas (RN-007); BRL não
    consulta o câmbio; sem taxa na data nem antes, `moeda_sem_cotacao`."""
    if not isinstance(despesa, ObjetoLido) or _moeda(despesa):
        return [], None
    data = data_real(despesa.get("data"))
    moeda = despesa.get("moeda")
    if (data is None or moeda is None
            or normalizar_moeda(moeda) == MOEDA_AUSENTE):
        return [], None
    taxa = taxa_vigente(cambio, moeda, data)  # AMB-035
    if taxa is None:
        return [_motivo(mensagens.MOEDA_SEM_COTACAO,
                        moeda=moeda, data=despesa["data"])], None
    return [], taxa


def _despesa_valida(posicao: int, despesa: ObjetoLido,
                    taxa: Optional[TaxaUsada]) -> DespesaValida:
    """Campos convertidos de uma despesa sem erro de formato (RN-002), com o
    valor em reais (RN-015)."""
    data = data_real(despesa["data"])
    assert data is not None  # garantido pela RN-002
    valor = numeros.quantia(despesa["valor"])
    moeda = normalizar_moeda(despesa.get("moeda") or MOEDA_AUSENTE)
    if taxa is not None:
        valor_em_reais: Optional[Decimal] = em_reais(valor, taxa.taxa)
    elif moeda == MOEDA_AUSENTE:
        valor_em_reais = valor  # BRL: sem conversão (DT-003)
    else:
        valor_em_reais = None  # sem cotação: recusada
    return DespesaValida(
        posicao=posicao,
        id=despesa["id"],
        id_comparacao=id_comparacao(despesa["id"]),
        data=data,
        data_texto=despesa["data"],
        categoria=normalizar_categoria(despesa["categoria"]),
        descricao=despesa["descricao"],
        fornecedor=despesa["fornecedor"],
        valor=valor,
        valor_literal=despesa["valor"].literal,
        tem_nota_fiscal=despesa["tem_nota_fiscal"],
        moeda=moeda,
        taxa=taxa,
        valor_em_reais=valor_em_reais,
    )


def _duplicatas(
    validas: List[Optional[DespesaValida]],
) -> List[List[Motivo]]:
    """§8, passo 6 (RN-006, plan DT-012): só despesas sem erro de formato;
    a moeda entra normalizada, ausente = BRL (AMB-011, complemento v4).

    Duplicata quando alguma anterior com o mesmo conteúdo tem id diferente
    (AMB-022); a mensagem cita a primeira do conjunto (AMB-027).
    """
    conjuntos: Dict[Tuple[Any, ...], List[DespesaValida]] = {}
    motivos: List[List[Motivo]] = []
    for despesa in validas:
        if despesa is None:
            motivos.append([])
            continue
        chave = (despesa.data, despesa.categoria, despesa.descricao,
                 despesa.fornecedor, despesa.valor, despesa.tem_nota_fiscal,
                 despesa.moeda)
        anteriores = conjuntos.setdefault(chave, [])
        if any(a.id_comparacao != despesa.id_comparacao for a in anteriores):
            motivos.append([_motivo(mensagens.DUPLICATA, id=anteriores[0].id)])
        else:
            motivos.append([])
        anteriores.append(despesa)
    return motivos


def avaliar(
    despesas: List[Any], periodo: Dict[str, str], tabela: TabelaColaborador,
    centro_custo: str, cambio: Cambio,
) -> List[AvaliacaoDespesa]:
    """Avalia cada despesa, na ordem da entrada (§8, passos 2 a 7).

    Cada passo devolve os motivos de todas as despesas; somados na ordem dos
    passos, saem na ordem da RN-007. `centro_custo`: como veio, para a
    mensagem de `categoria_fora_do_centro_de_custo`.
    """
    ids = [_id_saida(d) for d in despesas]
    formato = [_formato_ou_fora(d) for d in despesas]
    cotacoes = [_cotacao(d, cambio) for d in despesas]
    validas = [
        None if formato[i]
        else _despesa_valida(i + 1, despesas[i], cotacoes[i][1])
        for i in range(len(despesas))
    ]
    passos = [
        formato,
        _ids_repetidos(ids),
        [_categoria(d, tabela, centro_custo) for d in despesas],
        [_periodo(d, periodo) for d in despesas],
        [motivos for motivos, _ in cotacoes],
        _duplicatas(validas),
    ]
    return [
        AvaliacaoDespesa(
            posicao=i + 1,
            id_saida=ids[i],
            motivos=[m for passo in passos for m in passo[i]],
            despesa=validas[i],
        )
        for i in range(len(despesas))
    ]
