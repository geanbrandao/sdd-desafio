"""Textos copiados da spec (tabelas da RN-001 e da RN-007, frases da RN-011)."""

# RN-001, tabela, item 1
ARQUIVO_ILEGIVEL = "arquivo de entrada ilegível"

# RN-001, tabela, item 2
COLABORADOR_AUSENTE = "colaborador ausente"
CAMPO_AUSENTE_COLABORADOR = "campo '{campo}' ausente no colaborador"
CAMPO_INVALIDO_COLABORADOR = "campo '{campo}' inválido no colaborador"

# RN-001, tabela, item 3
PERIODO_AUSENTE = "período ausente"
CAMPO_AUSENTE_PERIODO = "campo '{campo}' ausente no período"

# RN-001, tabela, item 4 (valor citado como veio: AMB-025)
COMPETENCIA_INVALIDA = "competência inválida: {valor}"
INICIO_INVALIDO = "data de início inválida: {valor}"
FIM_INVALIDO = "data de fim inválida: {valor}"

# RN-001, tabela, item 5
INICIO_FORA_DA_COMPETENCIA = (
    "período inválido: início {inicio} fora da competência {competencia}"
)
FIM_FORA_DA_COMPETENCIA = (
    "período inválido: fim {fim} fora da competência {competencia}"
)
INICIO_POSTERIOR_AO_FIM = "período inválido: início {inicio} posterior ao fim {fim}"

# RN-001, tabela, itens 6 e 7
DESPESAS_AUSENTE = "lista de despesas ausente"
NENHUMA_DESPESA = "nenhuma despesa informada"

# RN-007, tabela: (código, mensagem) dos motivos de recusa individual
DESPESA_FORA_DO_FORMATO = ("despesa_fora_do_formato", "despesa fora do formato")
CAMPO_AUSENTE = ("campo_ausente", "campo '{campo}' ausente")
TIPO_INVALIDO = ("tipo_invalido", "campo '{campo}' com tipo inválido")
CAMPO_VAZIO = ("campo_vazio", "campo '{campo}' vazio")
DATA_INVALIDA = ("data_invalida", "data inválida: {data}")
VALOR_NEGATIVO = ("valor_negativo", "valor negativo")
VALOR_ZERO = ("valor_zero", "valor igual a zero")
VALOR_CASAS_DECIMAIS = (
    "valor_casas_decimais", "valor com mais de duas casas decimais"
)
ID_REPETIDO = ("id_repetido", "id repetido: {id}")
# {aceitas}: categorias da tabela do colaborador com limite maior que zero
# (RN-004), nomes como no arquivo de política, separadas por ", "
CATEGORIA_NAO_RECONHECIDA = (
    "categoria_nao_reconhecida",
    "categoria '{categoria}' não reconhecida; categorias aceitas: {aceitas}",
)
CATEGORIA_FORA_DO_CENTRO_DE_CUSTO = (
    "categoria_fora_do_centro_de_custo",
    "categoria '{categoria}' não reembolsável no centro de custo "
    "{centro_custo}",
)
FORA_DO_PERIODO = (
    "fora_do_periodo", "data {data} fora do período {inicio} a {fim}"
)
MOEDA_SEM_COTACAO = (
    "moeda_sem_cotacao", "sem taxa de câmbio para {moeda} em {data}"
)
DUPLICATA = ("duplicata", "duplicata de {id}")

# RN-011: justificativa do grupo, conforme a situação. Valores já formatados
# por formatacao.reais (AMB-023); {limiar} é o limiar de nota da política.
JUSTIFICATIVA_INTEGRAL = "soma {soma} dentro do limite de {limite}"
JUSTIFICATIVA_PARCIAL = (
    "soma {soma} acima do limite de {limite}; reembolsado o limite"
)
JUSTIFICATIVA_RECUSADO = (
    "nota fiscal obrigatória na data {data} (soma da data {soma_data} "
    "acima de {limiar}) e ausente em: {ids}"
)

# §4, AMB-028 (2): saída sem onde gravar. A spec pede "uma mensagem de erro no
# terminal" sem fixar o texto.
SAIDA_NAO_GRAVAVEL = "erro: não foi possível gravar a saída em {caminho}: {motivo}"

# §4, AMB-030: política ou câmbio com problema; uma linha por arquivo, com o
# caminho e o ProblemaArquivo (plan DT-010, DT-014).
POLITICA_INVALIDA = "erro: arquivo de política {caminho}: {problema}"
CAMBIO_INVALIDO = "erro: arquivo de câmbio {caminho}: {problema}"

# §4.4, AMB-030: problema no arquivo de política ou de câmbio. A spec pede
# mensagem "que identifica o arquivo e o problema" sem fixar o texto (plan
# DT-014). {lugar}: caminho no arquivo, nomes como no arquivo
# (ex.: centros_custo.CC-ADM.alimentacao.limite).
PROBLEMA_ARQUIVO_ILEGIVEL = "arquivo ilegível"
PROBLEMA_NO_ARQUIVO = "{lugar}: {problema}"
PROBLEMA_AUSENTE = "ausente"
PROBLEMA_NAO_OBJETO = "não é objeto"
PROBLEMA_SEM_CATEGORIA = "nenhuma categoria"
PROBLEMA_NOME_VAZIO = "categoria com nome vazio"
PROBLEMA_NOME_REPETIDO = "nome repetido"  # AMB-030, complemento
PROBLEMA_NAO_NUMERO = "não é número"
PROBLEMA_EXPOENTE = "número com expoente"
PROBLEMA_NEGATIVO = "número negativo"
PROBLEMA_CASAS_DECIMAIS = "número com mais de duas casas decimais"
PROBLEMA_NAO_POSITIVO = "número não é maior que zero"
PROBLEMA_DATA_INVALIDA = "não é data real AAAA-MM-DD"
PROBLEMA_MOEDA_VAZIA = "moeda com nome vazio"
PROBLEMA_DATA_REPETIDA = "data repetida"  # AMB-030, complemento (D-034)
