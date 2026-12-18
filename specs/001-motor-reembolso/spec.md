# Spec — Motor de Cálculo de Reembolso

**Versão:** 1.4 · **Status:** pronta para planejamento (envelope v4 absorvido) · **Última alteração:** 2026-12-18

> **Regra de ouro deste arquivo:** ele descreve o QUÊ e o PORQUÊ. Nenhuma linha
> aqui pode citar linguagem, biblioteca, classe, função ou estrutura de pasta.
> Se apareceu solução, o lugar dela é o `plan.md`.
>
> **Teste de aceitação da própria spec:** uma pessoa que nunca viu o projeto
> consegue, lendo só este arquivo, verificar se o sistema está correto?

---

## 1. Problema

O financeiro confere à mão, item por item, cada despesa enviada pelos colaboradores contra a política de reembolso (v3) e devolve uma lista de aprovações e recusas. O processo é lento, sai errado e cada pessoa interpreta a política de um jeito, então a mesma despesa pode ter decisões diferentes sem justificativa registrada.

## 2. Objetivo

Dado o arquivo de despesas de um colaborador num período, o sistema calcula, sempre da mesma forma, quanto é reembolsável e justifica cada decisão segundo a política v4 (comunicado do RH, `exemplos/envelope/`), que mantém as regras da v3 não alteradas pelo comunicado, com as ambiguidades resolvidas nesta spec (§6).

## 3. Fora de escopo

- **Não analisa gastos nem sugere limites.** O sistema não levanta dados de
  gasto real para justificar aumento ou corte dos limites da política. Ele só
  garante que toda despesa enviada apareça na saída (inclusive recusadas e
  cortadas), o que serve de base para essa análise fora do sistema.
- **Não oferece interface para lançamento de despesas.** Uma interface visual
  em que a categoria é selecionada de uma lista fixa é uma evolução natural:
  ela limitaria erros de formato na entrada (ex.: categoria escrita de forma
  diferente, AMB-013). Neste escopo, a entrada é só o arquivo no formato do
  exemplo.
- **Não detecta duplicatas entre solicitações diferentes.** Cada execução olha
  só o próprio arquivo e não guarda histórico (duplicatas: AMB-011).
- **Não verifica a nota fiscal.** Confia na indicação de nota (verdadeiro ou
  falso); não confere se a nota existe nem o seu conteúdo.
- **Não confere se o colaborador ou o centro de custo existem.** Os dados são
  repassados para a saída como vieram (AMB-016). O centro de custo só escolhe a
  tabela de limites; um centro de custo fora da política não é erro e usa a
  tabela padrão (RN-014, AMB-031).
- **Não aprova nem paga.** Só calcula o valor reembolsável e a justificativa; não
  há integração com financeiro ou folha.
- **Não tem fila de aprovação manual.** O item C do comunicado v4 (itens acima
  de R$ 500,00 pendentes de aprovação do gestor, com um estado por item),
  marcado como opcional, não é feito: a saída não tem estado de aprovação nem
  pendência, e o reembolso segue só a `situacao` de cada grupo (RN-009, RN-008).
- **Só converte moeda pelo arquivo de câmbio.** Não busca cotação em outra
  fonte nem calcula taxa entre moedas a partir de outras (RN-015, AMB-034).
- **Processa um colaborador e um período por arquivo.**
- **Não aplica limite mensal ou acumulado.** Só os limites diários da política.
- **Não interpreta texto livre.** Descrição e fornecedor não são usados para
  inferir diárias, viagem ou justificativa de trabalho (AMB-007, AMB-008,
  AMB-010).

## 4. Entrada e saída

O sistema é acionado com um arquivo de entrada e um caminho de arquivo de saída
(`calcular --input <entrada> --output <saída>`, interface fixa do desafio). A
política e as taxas de câmbio são lidas de arquivos, nunca do próprio sistema;
dois argumentos opcionais apontam para eles (AMB-029):
`calcular --input <entrada> --output <saída> [--politica <arquivo>] [--cambio <arquivo>]`.
Sem `--politica`, vale `exemplos/envelope/politica-v4.json`; sem `--cambio`, vale
`exemplos/envelope/cambio.json`; os dois caminhos padrão são do repositório do
sistema, qualquer que seja a pasta de onde o comando roda. Ele
sempre grava o arquivo de saída (AMB-016) e termina com sucesso quando a saída
foi gravada, inclusive com entrada inválida. Há duas exceções, em que o sistema
mostra uma mensagem de erro no terminal, não grava arquivo e termina com falha:
sem caminho de saída, ou com um caminho que não pode ser gravado, não há onde
gravar (AMB-028); e o arquivo de política ou o de câmbio, informado ou padrão,
está ausente, ilegível ou fora do formato do §4.4 (AMB-030). Um comando
fora dessa interface (sem `--input`, sem o subcomando `calcular`, com argumento
desconhecido, ou com `--politica` ou `--cambio` sem caminho) é erro de chamada, não de dados: o sistema mostra no terminal o
erro e a forma correta de uso, não grava arquivo e termina com falha, mesmo que
`--output` tenha sido informado (AMB-028, complemento).

### 4.1 Entrada

Formato de `exemplos/despesas-exemplo.json`. Validação: RN-001 (entrada inteira)
e RN-002 (cada despesa). Campos fora desta tabela são ignorados.

| Campo | Tipo | Significado | Obrigatório |
|---|---|---|---|
| `colaborador` | objeto | quem pede o reembolso; repassado para a saída sem verificação de existência | sim (entrada inválida se faltar) |
| `colaborador.id` | texto não vazio | identificador do colaborador | sim |
| `colaborador.nome` | texto não vazio | nome do colaborador | sim |
| `colaborador.centro_custo` | texto não vazio | centro de custo; escolhe a tabela de limites (RN-014) | sim |
| `periodo` | objeto | período da solicitação (AMB-009) | sim |
| `periodo.competencia` | texto AAAA-MM | mês da solicitação | sim |
| `periodo.inicio` | texto AAAA-MM-DD, data real | primeiro dia válido, incluído; dentro do mês da competência | sim |
| `periodo.fim` | texto AAAA-MM-DD, data real | último dia válido, incluído; dentro do mês da competência e não anterior ao início | sim |
| `despesas` | lista com pelo menos uma despesa | despesas da solicitação, na ordem de lançamento | sim |
| `despesas[].id` | texto não vazio, único na lista | identificador da despesa | sim (só a despesa é recusada se faltar) |
| `despesas[].data` | texto AAAA-MM-DD, data real | data em que a despesa ocorreu | sim (idem) |
| `despesas[].categoria` | texto | categoria; reconhecida após minúsculas e remoção de espaços nas pontas (AMB-013) quando está na tabela do colaborador (RN-004, RN-014) | sim (idem) |
| `despesas[].descricao` | texto não vazio | o que foi gasto | sim (idem) |
| `despesas[].fornecedor` | texto não vazio | onde foi gasto | sim (idem) |
| `despesas[].valor` | número maior que zero, até duas casas decimais | valor gasto, na moeda da despesa | sim (idem) |
| `despesas[].tem_nota_fiscal` | verdadeiro ou falso | se a despesa tem nota fiscal | sim (idem) |
| `despesas[].moeda` | texto não vazio | moeda do valor (ISO 4217); comparada em maiúsculas e sem espaços nas pontas; ausente ou nula vale `BRL` (AMB-034) | não |

Um campo presente com valor nulo conta como ausente (AMB-020). Um texto formado
só por espaços conta como vazio (AMB-021). Em toda a spec, "espaço" é qualquer
caractere em branco: espaço, tabulação, quebra de linha e similares (AMB-021).
"Texto" é uma cadeia de caracteres; um número ou verdadeiro/falso no lugar de
texto é tipo inválido. "Número" é um valor numérico; um texto como `"45,00"` é
tipo inválido, e um número escrito com expoente (ex.: `4.5e1`) também é tipo
inválido (AMB-026). Um valor tem até duas casas decimais quando, como está escrito
no arquivo de entrada, tem no máximo dois dígitos depois do ponto decimal,
contando zeros à direita (AMB-026): 54.9, 54.90 e 89 são válidos; 33.333 e
33.330 não são.

### 4.2 Saída — entrada inteira inválida (RN-001)

| Campo | Tipo | Significado |
|---|---|---|
| `status` | texto | sempre `"entrada_invalida"` |
| `erro` | texto | mensagem do primeiro problema encontrado, conforme a tabela da RN-001 |

```json
{
  "status": "entrada_invalida",
  "erro": "período inválido: início 2026-06-25 fora da competência 2026-07"
}
```

### 4.3 Saída — entrada válida

O reembolso é informado por data e categoria, não por despesa (AMB-003). Cada
despesa da entrada aparece exatamente uma vez: dentro de um grupo (se não foi
recusada individualmente) ou em `despesas_recusadas`.

| Campo | Tipo | Significado |
|---|---|---|
| `status` | texto | sempre `"processado"` |
| `colaborador` | objeto | cópia de `colaborador` da entrada (`id`, `nome`, `centro_custo`) |
| `periodo` | objeto | cópia de `periodo` da entrada (`competencia`, `inicio`, `fim`) |
| `tabela` | texto | centro de custo da política usado pela RN-014, escrito como no arquivo de política; `"padrao"` quando o centro de custo do colaborador não tem entrada na política (AMB-039) |
| `total_reembolsavel` | número | soma de `valor_reembolsavel` de todos os grupos (RN-012) |
| `grupos` | lista | um item por data e categoria que tenha ao menos uma despesa não recusada individualmente; ordenado por data crescente e, na mesma data, na ordem das categorias da tabela do colaborador (RN-004: `padrao` primeiro, depois as do centro de custo) |
| `grupos[].data` | texto AAAA-MM-DD | data do grupo |
| `grupos[].categoria` | texto | categoria já normalizada |
| `grupos[].despesas` | lista | despesas do grupo, na ordem da entrada, cada uma com os campos abaixo, nesta ordem (AMB-038) |
| `grupos[].despesas[].id`, `.descricao`, `.valor` | texto, texto, número | como vieram; `valor` na moeda da despesa |
| `grupos[].despesas[].moeda` | texto | moeda normalizada (RN-015); `"BRL"` quando ausente na entrada |
| `grupos[].despesas[].taxa` | número | só quando a moeda não é `BRL`: taxa usada, como está no arquivo de câmbio |
| `grupos[].despesas[].data_taxa` | texto AAAA-MM-DD | só quando a moeda não é `BRL`: data da taxa usada (AMB-035) |
| `grupos[].despesas[].valor_em_reais` | número | valor em reais (RN-015): igual a `valor` em `BRL`; convertido e arredondado ao centavo nas outras moedas (AMB-036) |
| `grupos[].despesas[].tem_nota_fiscal` | verdadeiro ou falso | como veio |
| `grupos[].valor_informado` | número | soma de `valor_em_reais` das despesas do grupo |
| `grupos[].limite` | número | limite diário da categoria na tabela do colaborador (RN-009, RN-014) |
| `grupos[].origem_limite` | texto | `"centro_custo"` (limite do centro de custo do colaborador) ou `"padrao"` (limite da tabela `padrao`, RN-014) (AMB-039) |
| `grupos[].valor_reembolsavel` | número | quanto o grupo reembolsa (RN-008, RN-009) |
| `grupos[].situacao` | texto | `"integral"` (soma até o limite), `"parcial"` (soma acima do limite, reembolsa o limite) ou `"recusado"` (nota fiscal obrigatória ausente na data, reembolsa 0) |
| `grupos[].justificativa` | texto | frase conforme a RN-011 |
| `despesas_recusadas` | lista | despesas recusadas individualmente (RN-002 a RN-006, RN-015), na ordem da entrada; lista vazia se não houver |
| `despesas_recusadas[].posicao` | número inteiro | posição da despesa na lista de entrada, a partir de 1 |
| `despesas_recusadas[].id` | texto ou nulo | `id` da despesa; nulo quando ausente ou inválido |
| `despesas_recusadas[].motivos` | lista | todos os motivos de recusa (RN-007), cada um com `codigo` e `mensagem` conforme a tabela da RN-007 |

A `taxa` não é valor monetário: aparece como está no arquivo de câmbio.
Valores monetários na saída são números com até duas casas decimais e são
comparados pelo valor (110.5 e 110.50 são iguais). Valores e somas são exatos ao
centavo, sem erro de arredondamento, em todas as regras (AMB-026, complemento):
R$ 5,12 + R$ 71,51 + R$ 23,37 é exatamente R$ 100,00. O único arredondamento é
o do valor convertido de moeda, uma vez, ao centavo (RN-015, AMB-036). Nas mensagens de texto,
valores aparecem no formato brasileiro, sempre com duas casas decimais, vírgula
decimal e ponto separando os milhares (AMB-023): `R$ 110,50`, `R$ 1.480,00`,
`R$ 12.345,67`.

**Exemplo — saída para `exemplos/despesas-exemplo.json`** (política e câmbio
padrão; CC-ENG-PLATAFORMA: alimentação R$ 75,00, transporte urbano R$ 80,00,
hospedagem não reembolsável):

```json
{
  "status": "processado",
  "colaborador": { "id": "c-0417", "nome": "Marina Volpi", "centro_custo": "CC-ENG-PLATAFORMA" },
  "periodo": { "competencia": "2026-07", "inicio": "2026-07-01", "fim": "2026-07-31" },
  "tabela": "CC-ENG-PLATAFORMA",
  "total_reembolsavel": 238.10,
  "grupos": [
    {
      "data": "2026-07-03", "categoria": "alimentacao",
      "despesas": [
        { "id": "d-001", "descricao": "Almoco com cliente", "valor": 72.50, "moeda": "BRL", "valor_em_reais": 72.50, "tem_nota_fiscal": true },
        { "id": "d-002", "descricao": "Jantar apos reuniao", "valor": 38.00, "moeda": "BRL", "valor_em_reais": 38.00, "tem_nota_fiscal": true }
      ],
      "valor_informado": 110.50, "limite": 75.00, "origem_limite": "centro_custo", "valor_reembolsavel": 75.00,
      "situacao": "parcial",
      "justificativa": "soma R$ 110,50 acima do limite de R$ 75,00; reembolsado o limite"
    },
    {
      "data": "2026-07-06", "categoria": "transporte_urbano",
      "despesas": [
        { "id": "d-003", "descricao": "Corrida aeroporto", "valor": 100.00, "moeda": "BRL", "valor_em_reais": 100.00, "tem_nota_fiscal": false },
        { "id": "d-004", "descricao": "Corrida hotel", "valor": 100.01, "moeda": "BRL", "valor_em_reais": 100.01, "tem_nota_fiscal": false }
      ],
      "valor_informado": 200.01, "limite": 80.00, "origem_limite": "centro_custo", "valor_reembolsavel": 0.00,
      "situacao": "recusado",
      "justificativa": "nota fiscal obrigatória na data 2026-07-06 (soma da data R$ 200,01 acima de R$ 100,00) e ausente em: d-003, d-004"
    },
    {
      "data": "2026-07-09", "categoria": "alimentacao",
      "despesas": [
        { "id": "d-006", "descricao": "Almoco", "valor": 54.90, "moeda": "BRL", "valor_em_reais": 54.90, "tem_nota_fiscal": true }
      ],
      "valor_informado": 54.90, "limite": 75.00, "origem_limite": "centro_custo", "valor_reembolsavel": 54.90,
      "situacao": "integral",
      "justificativa": "soma R$ 54,90 dentro do limite de R$ 75,00"
    },
    {
      "data": "2026-07-18", "categoria": "alimentacao",
      "despesas": [
        { "id": "d-012", "descricao": "Almoco de sabado - plantao", "valor": 47.20, "moeda": "BRL", "valor_em_reais": 47.20, "tem_nota_fiscal": true }
      ],
      "valor_informado": 47.20, "limite": 75.00, "origem_limite": "centro_custo", "valor_reembolsavel": 47.20,
      "situacao": "integral",
      "justificativa": "soma R$ 47,20 dentro do limite de R$ 75,00"
    },
    {
      "data": "2026-07-31", "categoria": "alimentacao",
      "despesas": [
        { "id": "d-014", "descricao": "Jantar de encerramento", "valor": 61.00, "moeda": "BRL", "valor_em_reais": 61.00, "tem_nota_fiscal": true }
      ],
      "valor_informado": 61.00, "limite": 75.00, "origem_limite": "centro_custo", "valor_reembolsavel": 61.00,
      "situacao": "integral",
      "justificativa": "soma R$ 61,00 dentro do limite de R$ 75,00"
    }
  ],
  "despesas_recusadas": [
    { "posicao": 5, "id": "d-005", "motivos": [
      { "codigo": "categoria_nao_reconhecida", "mensagem": "categoria 'coworking' não reconhecida; categorias aceitas: alimentacao, transporte_urbano" } ] },
    { "posicao": 7, "id": "d-007", "motivos": [
      { "codigo": "duplicata", "mensagem": "duplicata de d-006" } ] },
    { "posicao": 8, "id": "d-008", "motivos": [
      { "codigo": "fora_do_periodo", "mensagem": "data 2026-04-15 fora do período 2026-07-01 a 2026-07-31" } ] },
    { "posicao": 9, "id": "d-009", "motivos": [
      { "codigo": "valor_negativo", "mensagem": "valor negativo" } ] },
    { "posicao": 10, "id": "d-010", "motivos": [
      { "codigo": "categoria_fora_do_centro_de_custo", "mensagem": "categoria 'hospedagem' não reembolsável no centro de custo CC-ENG-PLATAFORMA" } ] },
    { "posicao": 11, "id": "d-011", "motivos": [
      { "codigo": "valor_casas_decimais", "mensagem": "valor com mais de duas casas decimais" } ] },
    { "posicao": 13, "id": "d-013", "motivos": [
      { "codigo": "categoria_fora_do_centro_de_custo", "mensagem": "categoria 'hospedagem' não reembolsável no centro de custo CC-ENG-PLATAFORMA" } ] }
  ]
}
```

**Exemplo — saída para `exemplos/envelope/despesas-envelope.json`** (política e
câmbio padrão; CC-COMERCIAL: alimentação R$ 90,00, transporte urbano R$ 150,00,
hospedagem R$ 400,00, representação R$ 300,00):

```json
{
  "status": "processado",
  "colaborador": { "id": "c-0912", "nome": "Rafael Nkemelu", "centro_custo": "CC-COMERCIAL" },
  "periodo": { "competencia": "2026-07", "inicio": "2026-07-01", "fim": "2026-07-31" },
  "tabela": "CC-COMERCIAL",
  "total_reembolsavel": 1143.26,
  "grupos": [
    {
      "data": "2026-07-13", "categoria": "representacao",
      "despesas": [
        { "id": "e-001", "descricao": "Jantar com prospect - fechamento de contrato", "valor": 340.00, "moeda": "BRL", "valor_em_reais": 340.00, "tem_nota_fiscal": true }
      ],
      "valor_informado": 340.00, "limite": 300.00, "origem_limite": "centro_custo", "valor_reembolsavel": 300.00,
      "situacao": "parcial",
      "justificativa": "soma R$ 340,00 acima do limite de R$ 300,00; reembolsado o limite"
    },
    {
      "data": "2026-07-14", "categoria": "alimentacao",
      "despesas": [
        { "id": "e-002", "descricao": "Almoco - Lisboa", "valor": 22.00, "moeda": "EUR", "taxa": 5.93, "data_taxa": "2026-07-14", "valor_em_reais": 130.46, "tem_nota_fiscal": true }
      ],
      "valor_informado": 130.46, "limite": 90.00, "origem_limite": "centro_custo", "valor_reembolsavel": 90.00,
      "situacao": "parcial",
      "justificativa": "soma R$ 130,46 acima do limite de R$ 90,00; reembolsado o limite"
    },
    {
      "data": "2026-07-15", "categoria": "alimentacao",
      "despesas": [
        { "id": "e-003", "descricao": "Cafe e sanduiche", "valor": 14.50, "moeda": "EUR", "taxa": 5.88, "data_taxa": "2026-07-15", "valor_em_reais": 85.26, "tem_nota_fiscal": false }
      ],
      "valor_informado": 85.26, "limite": 90.00, "origem_limite": "centro_custo", "valor_reembolsavel": 85.26,
      "situacao": "integral",
      "justificativa": "soma R$ 85,26 dentro do limite de R$ 90,00"
    },
    {
      "data": "2026-07-18", "categoria": "alimentacao",
      "despesas": [
        { "id": "e-004", "descricao": "Jantar de sabado", "valor": 30.00, "moeda": "EUR", "taxa": 5.96, "data_taxa": "2026-07-17", "valor_em_reais": 178.80, "tem_nota_fiscal": true }
      ],
      "valor_informado": 178.80, "limite": 90.00, "origem_limite": "centro_custo", "valor_reembolsavel": 90.00,
      "situacao": "parcial",
      "justificativa": "soma R$ 178,80 acima do limite de R$ 90,00; reembolsado o limite"
    },
    {
      "data": "2026-07-20", "categoria": "transporte_urbano",
      "despesas": [
        { "id": "e-005", "descricao": "Corridas do dia", "valor": 40.00, "moeda": "USD", "taxa": 5.50, "data_taxa": "2026-07-20", "valor_em_reais": 220.00, "tem_nota_fiscal": false }
      ],
      "valor_informado": 220.00, "limite": 150.00, "origem_limite": "centro_custo", "valor_reembolsavel": 0.00,
      "situacao": "recusado",
      "justificativa": "nota fiscal obrigatória na data 2026-07-20 (soma da data R$ 220,00 acima de R$ 100,00) e ausente em: e-005"
    },
    {
      "data": "2026-07-22", "categoria": "hospedagem",
      "despesas": [
        { "id": "e-007", "descricao": "Hotel Londres - 3 noites", "valor": 1200.00, "moeda": "BRL", "valor_em_reais": 1200.00, "tem_nota_fiscal": true }
      ],
      "valor_informado": 1200.00, "limite": 400.00, "origem_limite": "centro_custo", "valor_reembolsavel": 400.00,
      "situacao": "parcial",
      "justificativa": "soma R$ 1.200,00 acima do limite de R$ 400,00; reembolsado o limite"
    },
    {
      "data": "2026-07-23", "categoria": "alimentacao",
      "despesas": [
        { "id": "e-008", "descricao": "Almoco de equipe", "valor": 95.00, "moeda": "BRL", "valor_em_reais": 95.00, "tem_nota_fiscal": true }
      ],
      "valor_informado": 95.00, "limite": 90.00, "origem_limite": "centro_custo", "valor_reembolsavel": 90.00,
      "situacao": "parcial",
      "justificativa": "soma R$ 95,00 acima do limite de R$ 90,00; reembolsado o limite"
    },
    {
      "data": "2026-07-27", "categoria": "alimentacao",
      "despesas": [
        { "id": "e-010", "descricao": "Almoco", "valor": 88.00, "moeda": "BRL", "valor_em_reais": 88.00, "tem_nota_fiscal": true }
      ],
      "valor_informado": 88.00, "limite": 90.00, "origem_limite": "centro_custo", "valor_reembolsavel": 88.00,
      "situacao": "integral",
      "justificativa": "soma R$ 88,00 dentro do limite de R$ 90,00"
    }
  ],
  "despesas_recusadas": [
    { "posicao": 6, "id": "e-006", "motivos": [
      { "codigo": "moeda_sem_cotacao", "mensagem": "sem taxa de câmbio para GBP em 2026-07-21" } ] },
    { "posicao": 9, "id": "e-009", "motivos": [
      { "codigo": "categoria_nao_reconhecida", "mensagem": "categoria 'coworking' não reconhecida; categorias aceitas: alimentacao, transporte_urbano, hospedagem, representacao" } ] }
  ]
}
```

**Exemplo — saída para `exemplos/envelope/despesas-envelope-cc-desconhecido.json`**
(política e câmbio padrão; CC-SUPORTE-N2 sem entrada na política: tabela
`padrao`, alimentação R$ 60,00, transporte urbano R$ 80,00, hospedagem
R$ 250,00):

```json
{
  "status": "processado",
  "colaborador": { "id": "c-1103", "nome": "Dani Okonkwo", "centro_custo": "CC-SUPORTE-N2" },
  "periodo": { "competencia": "2026-07", "inicio": "2026-07-01", "fim": "2026-07-31" },
  "tabela": "padrao",
  "total_reembolsavel": 373.76,
  "grupos": [
    {
      "data": "2026-07-16", "categoria": "alimentacao",
      "despesas": [
        { "id": "f-001", "descricao": "Almoco", "valor": 58.00, "moeda": "BRL", "valor_em_reais": 58.00, "tem_nota_fiscal": true }
      ],
      "valor_informado": 58.00, "limite": 60.00, "origem_limite": "padrao", "valor_reembolsavel": 58.00,
      "situacao": "integral",
      "justificativa": "soma R$ 58,00 dentro do limite de R$ 60,00"
    },
    {
      "data": "2026-07-17", "categoria": "hospedagem",
      "despesas": [
        { "id": "f-002", "descricao": "Pousada - 1 diaria", "valor": 310.00, "moeda": "BRL", "valor_em_reais": 310.00, "tem_nota_fiscal": true }
      ],
      "valor_informado": 310.00, "limite": 250.00, "origem_limite": "padrao", "valor_reembolsavel": 250.00,
      "situacao": "parcial",
      "justificativa": "soma R$ 310,00 acima do limite de R$ 250,00; reembolsado o limite"
    },
    {
      "data": "2026-07-21", "categoria": "transporte_urbano",
      "despesas": [
        { "id": "f-004", "descricao": "Corrida", "valor": 12.00, "moeda": "USD", "taxa": 5.48, "data_taxa": "2026-07-21", "valor_em_reais": 65.76, "tem_nota_fiscal": true }
      ],
      "valor_informado": 65.76, "limite": 80.00, "origem_limite": "padrao", "valor_reembolsavel": 65.76,
      "situacao": "integral",
      "justificativa": "soma R$ 65,76 dentro do limite de R$ 80,00"
    }
  ],
  "despesas_recusadas": [
    { "posicao": 3, "id": "f-003", "motivos": [
      { "codigo": "categoria_fora_do_centro_de_custo", "mensagem": "categoria 'representacao' não reembolsável no centro de custo CC-SUPORTE-N2" } ] }
  ]
}
```

### 4.4 Arquivos de política e de câmbio

Lidos a cada execução, antes da entrada (AMB-029, AMB-030). Os dois são sempre
verificados, mesmo que nenhuma despesa use câmbio. Um arquivo é válido quando
existe, pode ser lido, é um JSON legível e segue a forma abaixo; campos fora
dela são ignorados — na política, entre outros, `versao`, `vigencia` (AMB-040),
`moeda_base`, `periodicidade`, `observacao` e `acrescimo_em_viagem_percentual`
(RN-010); no câmbio, `moeda_base`, `fonte` e `observacao`. Os números seguem as
definições do §4.1 (sem expoente; casas contadas como escritas). Nomes que
o sistema compara normalizados (centro de custo e categoria na política, moeda
no câmbio) não podem se repetir depois de normalizados no mesmo lugar do
arquivo, nem uma data do câmbio pode aparecer duas vezes (AMB-030,
complemento).

**Política** (`exemplos/envelope/politica-v4.json`):

| Campo | Válido quando |
|---|---|
| (raiz) | é objeto |
| `padrao` | é objeto com ao menos uma categoria |
| `centros_custo` | é objeto; cada valor é objeto com ao menos uma categoria; nenhum nome de centro de custo se repete em minúsculas e sem espaços nas pontas |
| cada categoria (em `padrao` e em cada centro de custo) | nome é texto não vazio, que não se repete na mesma tabela em minúsculas e sem espaços nas pontas; valor é objeto com `limite` número maior ou igual a zero, até duas casas decimais (zero: categoria não reembolsável, AMB-033) |
| `nota_fiscal_obrigatoria_acima_de` | número maior ou igual a zero, até duas casas decimais |

**Câmbio** (`exemplos/envelope/cambio.json`):

| Campo | Válido quando |
|---|---|
| (raiz) | é objeto |
| `taxas` | é objeto; cada chave é data real AAAA-MM-DD, que não se repete; cada valor é objeto em que cada chave é texto não vazio (a moeda), que não se repete na mesma data em maiúsculas e sem espaços nas pontas, e cada valor é número maior que zero |

## 5. Regras de negócio

Cada regra recebe um ID (`RN-001`, ...). As tasks vão referenciar esses IDs.
A ordem em que as regras são aplicadas está no §8.

### RN-001 — Validação da entrada inteira

**Regra:** antes de qualquer despesa ser analisada, a entrada é verificada na
ordem abaixo. No primeiro item que falhar, a verificação para e a saída é a do
§4.2, com `erro` igual à mensagem correspondente. Nenhuma despesa é processada.
As linhas da tabela são verificadas de cima para baixo, e dentro de cada linha
os campos na ordem em que a linha os lista; a ordem dos campos no arquivo não
importa (AMB-024). Assim, no colaborador, primeiro se verifica se `id`, `nome` e
`centro_custo` existem, nessa ordem, e só depois se cada um é texto não vazio,
na mesma ordem; o período segue o mesmo padrão (itens 3 e 4). Um campo com valor nulo conta como ausente (AMB-020); um texto formado só por
espaços conta como vazio (AMB-021). Valores
citados nas mensagens aparecem como vieram na entrada: um texto aparece sem
aspas; um valor de outro tipo (número, verdadeiro/falso, lista, objeto) aparece
escrito como está no arquivo de entrada (AMB-025).

| # | Verificação | Mensagem quando falha |
|---|---|---|
| 1 | O arquivo existe, pode ser lido, é um JSON legível e a raiz é um objeto (AMB-028) | `arquivo de entrada ilegível` |
| 2 | `colaborador` existe e é objeto | `colaborador ausente` |
| 2 | `id`, `nome`, `centro_custo` existem no colaborador | `campo '<campo>' ausente no colaborador` |
| 2 | cada um é texto não vazio | `campo '<campo>' inválido no colaborador` |
| 3 | `periodo` existe e é objeto | `período ausente` |
| 3 | `competencia`, `inicio`, `fim` existem no período | `campo '<campo>' ausente no período` |
| 4 | `competencia` é texto AAAA-MM com mês de 01 a 12 | `competência inválida: <valor>` |
| 4 | `inicio` é data real AAAA-MM-DD | `data de início inválida: <valor>` |
| 4 | `fim` é data real AAAA-MM-DD | `data de fim inválida: <valor>` |
| 5 | `inicio` está no mês da competência | `período inválido: início <inicio> fora da competência <competencia>` |
| 5 | `fim` está no mês da competência | `período inválido: fim <fim> fora da competência <competencia>` |
| 5 | `inicio` não é posterior a `fim` | `período inválido: início <inicio> posterior ao fim <fim>` |
| 6 | `despesas` existe e é lista | `lista de despesas ausente` |
| 7 | a lista tem ao menos uma despesa | `nenhuma despesa informada` |

**Origem:** AMB-016; AMB-009 (complemento); AMB-020; AMB-021; AMB-024; AMB-025; AMB-028.
**Aceite:**
- Competência `2026-07`, início `2026-06-25`, fim `2026-07-31` → saída `{"status": "entrada_invalida", "erro": "período inválido: início 2026-06-25 fora da competência 2026-07"}`.
- Competência `2026-07`, início `2026-07-20`, fim `2026-07-10` → `erro` = `período inválido: início 2026-07-20 posterior ao fim 2026-07-10`.
- Entrada sem `colaborador` e sem `periodo` → `erro` = `colaborador ausente` (só o primeiro problema).
- Colaborador com `nome: ""` → `erro` = `campo 'nome' inválido no colaborador`.
- Colaborador com `nome: null` → `erro` = `campo 'nome' ausente no colaborador`.
- Colaborador com `nome: "   "` → `erro` = `campo 'nome' inválido no colaborador`.
- Colaborador `{"id": 5, "centro_custo": "x"}` (sem `nome`) → `erro` = `campo 'nome' ausente no colaborador` (presença antes do tipo).
- Colaborador `{"nome": "", "id": "", "centro_custo": "x"}` → `erro` = `campo 'id' inválido no colaborador` (ordem da tabela, não do arquivo).
- `periodo: null` → `erro` = `período ausente`.
- `despesas: []` → `erro` = `nenhuma despesa informada`.
- Caminho de entrada que não existe → saída gravada com `erro` = `arquivo de entrada ilegível`; termina com sucesso.
- Início `2026-02-31` → `erro` = `data de início inválida: 2026-02-31`.
- Início `20260701` (número) → `erro` = `data de início inválida: 20260701`.
- Competência `true` → `erro` = `competência inválida: true`.

### RN-002 — Formato de cada despesa

**Regra:** cada despesa é verificada campo a campo, na ordem da tabela. Todos os
problemas encontrados viram motivos de recusa (RN-007), não só o primeiro. Um
campo ausente nunca recebe valor assumido; um campo com valor nulo conta como
ausente (AMB-020); um texto formado só por espaços conta como vazio (AMB-021).
Os valores seguem na saída exatamente como vieram. Se a despesa não é um objeto, o
único motivo é `despesa_fora_do_formato`.

| Campo | Válido quando | Motivos possíveis (código) |
|---|---|---|
| (a despesa) | é objeto | `despesa_fora_do_formato` |
| `id` | presente, texto, não vazio | `campo_ausente`, `tipo_invalido`, `campo_vazio` |
| `data` | presente, texto, data real AAAA-MM-DD | `campo_ausente`, `tipo_invalido`, `data_invalida` |
| `categoria` | presente, texto | `campo_ausente`, `tipo_invalido` |
| `descricao` | presente, texto, não vazio | `campo_ausente`, `tipo_invalido`, `campo_vazio` |
| `fornecedor` | presente, texto, não vazio | `campo_ausente`, `tipo_invalido`, `campo_vazio` |
| `valor` | presente, número, maior que zero, até duas casas decimais | `campo_ausente`, `tipo_invalido`, `valor_negativo`, `valor_zero`, `valor_casas_decimais` (negativo e mais de duas casas podem ocorrer juntos, nessa ordem) |
| `tem_nota_fiscal` | presente, verdadeiro ou falso | `campo_ausente`, `tipo_invalido` |
| `moeda` | ausente (vale `BRL`) ou texto não vazio | `tipo_invalido`, `campo_vazio` |

**Origem:** AMB-012, AMB-014, AMB-017, AMB-018 (política omissa sobre formato); AMB-020; AMB-021.
**Aceite:**
- d-009 (valor −45,00) → recusada com motivos `[valor_negativo]`; não abate nada.
- d-011 (valor 33,333) → recusada com motivos `[valor_casas_decimais]`.
- Valor 54.9, 54.90 e 89 → válidos.
- Valor 33.330 → `valor_casas_decimais` (três dígitos escritos depois do ponto, mesmo com zero no fim).
- Valor `4.5e1` → `tipo_invalido` (valor).
- Despesa com `data: "2026-07-32"`, `valor: 0` e sem `tem_nota_fiscal` → motivos, nesta ordem: `data_invalida`, `valor_zero`, `campo_ausente` (tem_nota_fiscal).
- Despesa com `valor: "45,00"` → `tipo_invalido` (valor).
- Despesa com `tem_nota_fiscal: null` → `campo_ausente` ("campo 'tem_nota_fiscal' ausente"); não se assume "sem nota".
- Despesa com `id: null` → `campo_ausente` (id); na saída, `id: null`.
- Despesa com `descricao: "   "` → `campo_vazio` ("campo 'descricao' vazio").
- Despesa com `fornecedor: "\t\n"` (só tabulação e quebra de linha) → `campo_vazio` (fornecedor).
- Despesa com `id: "  "` → `campo_vazio` (id); na saída, `id: null`; não participa da verificação de id repetido (RN-003).
- Despesa com `valor: -45.333` → `valor_negativo`, `valor_casas_decimais`.
- Despesa sem `id` na posição 3 → em `despesas_recusadas` com `posicao: 3`, `id: null`, motivo `campo_ausente` (id).
- Despesa sem `moeda` ou com `moeda: null` → válida, em `BRL`.
- Despesa com `moeda: 978` → `tipo_invalido` (moeda); com `moeda: "  "` → `campo_vazio` (moeda).

### RN-003 — Identificador repetido

**Regra:** entre as despesas cujo `id` é texto não vazio, uma despesa cujo `id`
já apareceu numa posição anterior é recusada com o motivo `id_repetido`. Os ids
são comparados em minúsculas e sem espaços nas pontas (AMB-022): `d-003`,
`D-003` e `d-003 ` são o mesmo id; na saída, cada id aparece como veio, e a
mensagem cita o id da primeira despesa com aquele id, como veio nela. A
primeira com aquele `id` não recebe esse motivo. A verificação é feita mesmo
que alguma das despesas tenha erro de formato em outro campo, e vale para
conteúdo igual ou diferente.
**Origem:** AMB-018 (decisão 2); AMB-019 (decisão 3, complemento); AMB-022.
**Aceite:**
- Nº 2 com `id: "d-003"` e valor −45,00; nº 5 com `id: "d-003"`, almoço de R$ 40,00 bem formatado → nº 2 com motivos `[valor_negativo]`; nº 5 com motivos `[id_repetido]` ("id repetido: d-003"), sem reembolso.
- Duas despesas com o mesmo `id` e conteúdo idêntico → a segunda sai com `[id_repetido]`, não com `duplicata`.
- Nº 1 com `id: "d-003"`; nº 4 com `id: "D-003"` ou `id: "d-003 "` → nº 4 com motivos `[id_repetido]` e mensagem "id repetido: d-003"; na saída, nº 4 com o `id` como veio.

### RN-004 — Categoria reconhecida

**Regra:** a categoria é convertida para minúsculas e tem os espaços do início e
do fim removidos (qualquer caractere em branco, AMB-021); nenhuma outra
conversão é feita. Ela é comparada com os nomes de categoria do arquivo de
política (§4.4), normalizados da mesma forma:
- está na tabela do colaborador (RN-014) com limite maior que zero → reconhecida;
- está na tabela do colaborador com limite zero (AMB-033), ou não está nela mas
  está na tabela de algum outro centro de custo da política → recusada com o
  motivo `categoria_fora_do_centro_de_custo`;
- não está em nenhuma tabela da política → recusada com o motivo
  `categoria_nao_reconhecida`.

A lista de categorias aceitas da mensagem (RN-007) é a das categorias da tabela
do colaborador com limite maior que zero: primeiro as da `padrao`, depois as do seu centro de custo que não
estão na `padrao`, cada parte na ordem em que aparece no arquivo, escritas como
no arquivo. A categoria normalizada é a usada em todas as regras seguintes e na
saída.
**Origem:** política do RH, item 9; comunicado v4, item A; AMB-013; AMB-021 (complemento); AMB-032; AMB-033.
**Aceite** (com `exemplos/envelope/politica-v4.json`):
- d-014 (`ALIMENTACAO`, CC-ENG-PLATAFORMA) → reconhecida como `alimentacao`.
- `" Hospedagem "` → reconhecida como `hospedagem`.
- `"alimentacao\n"` (quebra de linha no fim) e `"\talimentacao"` (tabulação no início) → reconhecidas como `alimentacao`.
- `alimentação` (com acento), centro de custo fora da política → recusada: "categoria 'alimentação' não reconhecida; categorias aceitas: alimentacao, transporte_urbano, hospedagem".
- d-005 (`coworking`, CC-ENG-PLATAFORMA) → recusada: "categoria 'coworking' não reconhecida; categorias aceitas: alimentacao, transporte_urbano" (hospedagem tem limite zero no centro de custo).
- d-010 e d-013 (`hospedagem`, CC-ENG-PLATAFORMA) → recusadas com `categoria_fora_do_centro_de_custo`: "categoria 'hospedagem' não reembolsável no centro de custo CC-ENG-PLATAFORMA"; não entram em grupo nem em soma.
- e-009 (`coworking`, CC-COMERCIAL) → recusada: "categoria 'coworking' não reconhecida; categorias aceitas: alimentacao, transporte_urbano, hospedagem, representacao".
- f-003 (`representacao`, CC-SUPORTE-N2) → recusada com `categoria_fora_do_centro_de_custo`: "categoria 'representacao' não reembolsável no centro de custo CC-SUPORTE-N2".
- `representacao` no CC-ADM → recusada com `categoria_fora_do_centro_de_custo` (não está no CC-ADM nem na `padrao`).

### RN-005 — Período de competência

**Regra:** a despesa cuja data é anterior ao `inicio` ou posterior ao `fim` do
período é recusada com o motivo `fora_do_periodo`. Início e fim estão dentro do
período. Só é verificada quando a data da despesa é válida (RN-002).
**Origem:** política do RH, item 7; AMB-009.
**Aceite:**
- d-008 (2026-04-15, período 2026-07-01 a 2026-07-31) → recusada: "data 2026-04-15 fora do período 2026-07-01 a 2026-07-31".
- d-014 (2026-07-31) → aceita pelo período.
- Período 2026-07-01 a 2026-07-15, despesa de 2026-07-20 → recusada com `fora_do_periodo`; despesa de 2026-07-01 → aceita.

### RN-006 — Duplicatas

**Regra:** a comparação é feita só entre despesas sem erro de formato (RN-002)
e só entre despesas de `id` diferente pela comparação da RN-003 (mesmo `id` é
RN-003). Duas despesas são
duplicatas quando têm iguais: data, categoria normalizada (RN-004), descrição e
fornecedor (exatamente como vieram), valor (como quantia: 45, 45.0 e 45.00 são
iguais), indicação de nota fiscal e moeda (normalizada; ausente é `BRL`). A primeira de um conjunto de duplicatas, na
ordem da entrada, segue pelas demais regras; cada uma das seguintes é recusada
com o motivo `duplicata`, citando o `id` da primeira. A verificação é feita
mesmo que as despesas tenham outros motivos de recusa (categoria, período).
**Origem:** política do RH, item 8; AMB-011; AMB-019 (decisões 2 e 3); AMB-027.
**Aceite:**
- d-006 e d-007 → d-006 no grupo de 09/07 (R$ 54,90); d-007 recusada: "duplicata de d-006". A data reembolsa R$ 54,90.
- d-003 e d-004 (valores e descrições diferentes) → não são duplicatas.
- Duas despesas iguais exceto categoria `alimentacao` / `ALIMENTACAO ` → duplicatas.
- Duas despesas iguais exceto valor 45 / 45.00 → duplicatas.
- Duas despesas iguais exceto descrição `Almoco` / `almoco` → não são duplicatas.
- Nº 1 `id: "x"`, nº 2 `id: "y"` e nº 3 `id: "x"`, todas com o mesmo almoço → nº 2 com `[duplicata]` ("duplicata de x"); nº 3 com `[id_repetido, duplicata]` ("id repetido: x", "duplicata de x") (AMB-027).
- Duas despesas idênticas com valor −45,00 → ambas com motivos `[valor_negativo]`, nenhuma com `duplicata`.
- Duas despesas iguais exceto moeda `EUR` / `BRL` → não são duplicatas; sem `moeda` / `"brl"` → duplicatas.

### RN-007 — Recusa individual: motivos e exclusão das somas

**Regra:** uma despesa com ao menos um motivo das RN-002 a RN-006 ou da RN-015 é recusada
individualmente: aparece em `despesas_recusadas` com todos os seus motivos,
nesta ordem: formato (na ordem dos campos da RN-002), `id_repetido`,
`categoria_nao_reconhecida` ou `categoria_fora_do_centro_de_custo` (nunca os
dois), `fora_do_periodo`, `moeda_sem_cotacao`, `duplicata`. Uma verificação que
depende de um campo ausente ou inválido não é feita (sem data válida não se
verifica o período nem a cotação; sem categoria texto não se verifica a
categoria; com moeda inválida não se verifica a cotação). Uma
despesa recusada individualmente não entra em nenhum grupo nem em nenhuma soma
(RN-008, RN-009).

| Código | Mensagem |
|---|---|
| `despesa_fora_do_formato` | `despesa fora do formato` |
| `campo_ausente` | `campo '<campo>' ausente` |
| `tipo_invalido` | `campo '<campo>' com tipo inválido` |
| `campo_vazio` | `campo '<campo>' vazio` |
| `data_invalida` | `data inválida: <data como veio>` |
| `valor_negativo` | `valor negativo` |
| `valor_zero` | `valor igual a zero` |
| `valor_casas_decimais` | `valor com mais de duas casas decimais` |
| `id_repetido` | `id repetido: <id da primeira despesa com aquele id, como veio>` |
| `categoria_nao_reconhecida` | `categoria '<categoria como veio>' não reconhecida; categorias aceitas: <categorias da tabela do colaborador, na ordem da RN-004, separadas por vírgula e espaço>` |
| `categoria_fora_do_centro_de_custo` | `categoria '<categoria como veio>' não reembolsável no centro de custo <centro_custo como veio>` |
| `fora_do_periodo` | `data <data> fora do período <inicio> a <fim>` |
| `moeda_sem_cotacao` | `sem taxa de câmbio para <moeda como veio> em <data>` |
| `duplicata` | `duplicata de <id da primeira>` |

**Origem:** AMB-015; AMB-019 (decisão 1).
**Aceite:**
- Data com almoço de R$ 60,00 com nota e coworking de R$ 50,00 sem nota → coworking recusado por categoria; soma da data R$ 60,00; nenhuma nota exigida; almoço reembolsa R$ 60,00.
- Despesa `coworking` de 2026-04-15 (período de julho) → motivos `[categoria_nao_reconhecida, fora_do_periodo]`.
- Despesa com `data: "2026-07-32"` e categoria `coworking` → motivos `[data_invalida, categoria_nao_reconhecida]`, sem `fora_do_periodo`.

### RN-008 — Nota fiscal obrigatória na data

**Regra:** para cada data, soma-se o valor informado em reais (convertido pela
RN-015, quando em outra moeda) de todas as despesas não recusadas
individualmente daquela data, de todas as categorias, antes de qualquer limite. Se essa soma for maior que o limiar de nota da política
(`nota_fiscal_obrigatoria_acima_de`, §4.4; R$ 100,00 na v4; o valor exato do
limiar não exige nota) e ao menos uma dessas despesas tiver `tem_nota_fiscal` falso, todos
os grupos daquela data ficam com situação `recusado` e valor reembolsável
R$ 0,00, inclusive os de despesas com nota. Não há reembolso parcial nem
pendência.
**Origem:** política do RH, item 5; AMB-004, AMB-005 (com complemento), AMB-006; AMB-037.
**Aceite** (com `exemplos/envelope/politica-v4.json`, limiar R$ 100,00; salvo indicação, centro de custo fora da política, tabela `padrao`):
- 03/07: d-001 R$ 72,50 + d-002 R$ 38,00 = R$ 110,50, ambas com nota, CC-ENG-PLATAFORMA → nota exigida e presente; grupo reembolsa R$ 75,00.
- 06/07: d-003 R$ 100,00 + d-004 R$ 100,01 = R$ 200,01, ambas sem nota → grupo `recusado`, R$ 0,00.
- Data só com transporte de R$ 100,00 sem nota → nota não exigida; reembolsa R$ 80,00 (`parcial`).
- Data só com transporte de R$ 100,01 sem nota → `recusado`, R$ 0,00.
- Data com alimentação R$ 50,00 com nota e transporte R$ 60,00 sem nota (soma R$ 110,00) → os dois grupos `recusado`, R$ 0,00.
- Hospedagem R$ 690,00 sem nota → `recusado`, R$ 0,00.
- e-005 (USD 40,00 sem nota, 2026-07-20, taxa 5,50 → R$ 220,00, CC-COMERCIAL) → soma da data R$ 220,00 acima de R$ 100,00 → `recusado`, R$ 0,00.
- e-003 (EUR 14,50 sem nota, 2026-07-15, taxa 5,88 → R$ 85,26, sozinha na data) → nota não exigida.

### RN-009 — Limite diário por data e categoria

**Regra:** as despesas não recusadas formam um grupo por data e categoria. Para
cada grupo não recusado pela RN-008, o valor reembolsável é a soma dos valores
do grupo, limitada ao limite da categoria na tabela do colaborador (RN-014).
Soma até o limite (inclusive) →
situação `integral`, reembolsa a soma. Soma acima do limite → situação
`parcial`, reembolsa exatamente o limite; o excedente não é reembolsado e
nenhuma despesa é recusada por isso. Cada despesa de hospedagem conta como uma
diária na sua data, sem ler a descrição; várias hospedagens na mesma data
compartilham o mesmo limite. A soma do grupo usa os valores em reais (RN-015);
os limites são sempre em reais. Todas as categorias, inclusive `representacao`,
seguem a mesma unidade: soma da data na categoria.
**Origem:** política do RH, itens 1, 2, 3 e 4; comunicado v4, item A; AMB-001, AMB-002, AMB-007; RN-014.
**Aceite** (com `exemplos/envelope/politica-v4.json`; salvo indicação, centro de custo fora da política, tabela `padrao`):
- Dois almoços na mesma data, R$ 40,00 e R$ 30,00, com nota → grupo `parcial`, R$ 60,00.
- Alimentação de R$ 60,00 exatos → `integral`, R$ 60,00.
- Hospedagem R$ 480,00, "2 diarias", com nota → `parcial`, R$ 250,00.
- d-014 (alimentação R$ 61,00, CC-ENG-PLATAFORMA) → `integral`, R$ 61,00 (limite R$ 75,00).
- Representação R$ 340,00 com nota, CC-COMERCIAL → `parcial`, R$ 300,00.
- Duas hospedagens na mesma data, R$ 200,00 e R$ 100,00, com nota → um grupo `parcial`, R$ 250,00.
- Alimentação R$ 70,00 e transporte R$ 90,00 na mesma data, com nota → alimentação R$ 60,00 e transporte R$ 80,00, limites independentes.

### RN-010 — Sem ampliação de limites por viagem

**Regra:** a ampliação de 50% para colaborador em viagem nunca é aplicada. Os
limites são sempre os da tabela do colaborador (RN-009, RN-014), mesmo que haja
hospedagem na data ou no período ou que a descrição indique viagem. O campo
`acrescimo_em_viagem_percentual` do arquivo de política é ignorado.
**Origem:** política do RH, item 6; AMB-008.
**Aceite:** centro de custo fora da política, data com hospedagem de R$ 200,00 e alimentação de R$ 85,00, ambas com nota → alimentação reembolsa R$ 60,00 (não R$ 90,00).

### RN-011 — Reembolso informado por grupo, com justificativa

**Regra:** o valor reembolsável é informado por grupo (data e categoria), não
por despesa; cada despesa aparece no seu grupo com os campos do §4.3 (`id`,
`descricao`, `valor`, `moeda`, `taxa` e `data_taxa` quando estrangeira,
`valor_em_reais`, `tem_nota_fiscal`), sem valor reembolsável próprio. A justificativa do grupo é,
conforme a situação (valores no formato do §4.3: `R$ 110,50`, `R$ 1.480,00`):
- `integral`: `soma R$ <soma do grupo> dentro do limite de R$ <limite>`
- `parcial`: `soma R$ <soma do grupo> acima do limite de R$ <limite>; reembolsado o limite`
- `recusado`: `nota fiscal obrigatória na data <data> (soma da data R$ <soma da data> acima de R$ <limiar de nota da política>) e ausente em: <ids das despesas sem nota da data, de todas as categorias, na ordem da entrada, separados por vírgula e espaço>`

**Origem:** política do RH, item 4; AMB-003; AMB-023; AMB-038.
**Aceite:**
- As saídas de `exemplos/despesas-exemplo.json`, `exemplos/envelope/despesas-envelope.json` e `exemplos/envelope/despesas-envelope-cc-desconhecido.json`, com política e câmbio padrão, são exatamente as do §4.3; o grupo de 03/07 do primeiro traz d-001 e d-002 sem valor reembolsável individual e `valor_reembolsavel` 75.00.
- e-002 (EUR 22,00 em 2026-07-14) → no grupo: `"valor": 22.00, "moeda": "EUR", "taxa": 5.93, "data_taxa": "2026-07-14", "valor_em_reais": 130.46`.
- e-004 (EUR 30,00, sábado 2026-07-18) → `"taxa": 5.96, "data_taxa": "2026-07-17", "valor_em_reais": 178.80`.
- e-010 (sem `moeda`) → `"valor": 88.00, "moeda": "BRL", "valor_em_reais": 88.00`, sem `taxa` nem `data_taxa`.
- Hospedagem de R$ 1.480,00 com nota, centro de custo fora da política → justificativa "soma R$ 1.480,00 acima do limite de R$ 250,00; reembolsado o limite"; `valor_informado` 1480.00 (número, sem formatação).

### RN-012 — Total e completude da saída

**Regra:** `total_reembolsavel` é a soma de `valor_reembolsavel` de todos os
grupos. Toda despesa da entrada aparece exatamente uma vez na saída: num grupo
ou em `despesas_recusadas`.
**Origem:** §3 (toda despesa aparece na saída); interface do desafio.
**Aceite** (política e câmbio padrão):
- `exemplos/despesas-exemplo.json` → `total_reembolsavel` = 238.10; as 14 despesas aparecem uma vez cada, 7 em grupos e 7 em `despesas_recusadas`.
- `exemplos/envelope/despesas-envelope.json` → `total_reembolsavel` = 1143.26; as 10 despesas aparecem uma vez cada, 8 em grupos e 2 em `despesas_recusadas`.
- `exemplos/envelope/despesas-envelope-cc-desconhecido.json` → `total_reembolsavel` = 373.76; as 4 despesas aparecem uma vez cada, 3 em grupos e 1 em `despesas_recusadas`.

### RN-013 — Dia da semana e feriados não importam

**Regra:** despesas em sábado, domingo ou feriado seguem as mesmas regras de
qualquer outro dia.
**Origem:** AMB-010 (política omissa).
**Aceite:** d-012 (sábado, 2026-07-18, R$ 47,20, com nota) → grupo `integral`, R$ 47,20.

### RN-014 — Tabela de limites do colaborador

**Regra:** o `centro_custo` do colaborador é comparado com os centros de custo
do arquivo de política (§4.4) em minúsculas e sem espaços nas pontas (qualquer
caractere em branco, AMB-021), dos dois lados; nenhuma outra conversão é feita.
A tabela do colaborador tem, para cada categoria, o limite do centro de custo
encontrado, se ele tiver a categoria; senão, o limite da tabela `padrao`. Um
centro de custo sem entrada na política usa só a tabela `padrao`. As categorias
da tabela do colaborador são as do seu centro de custo mais as da `padrao`; uma
categoria que não está em nenhuma das duas não é reembolsável para ele (RN-004,
AMB-032). Uma categoria cujo limite na tabela do colaborador é zero também não é
reembolsável para ele (AMB-033); a `padrao` não substitui um limite zero do
centro de custo, porque o centro de custo tem a categoria. A comparação serve só para achar a tabela: na saída, `centro_custo`
aparece como veio (AMB-016). A saída informa a tabela usada (`tabela`) e, em
cada grupo, de onde veio o limite (`origem_limite`) (§4.3, AMB-039).
**Origem:** comunicado v4, item A; AMB-031; AMB-033; AMB-039.
**Aceite** (com `exemplos/envelope/politica-v4.json`):
- `CC-COMERCIAL` → alimentação R$ 90,00, transporte urbano R$ 150,00, hospedagem R$ 400,00, representação R$ 300,00.
- `CC-ADM` → alimentação R$ 45,00 e transporte urbano R$ 60,00 (do centro de custo); hospedagem R$ 250,00 (da `padrao`, que o CC-ADM não tem).
- `CC-SUPORTE-N2` (sem entrada) → alimentação R$ 60,00, transporte urbano R$ 80,00, hospedagem R$ 250,00; `representacao` não é reembolsável (não está na `padrao`).
- `CC-ENG-PLATAFORMA` → alimentação R$ 75,00, transporte urbano R$ 80,00; hospedagem não é reembolsável (limite zero no centro de custo; não vale a da `padrao`).
- `" cc-comercial "` → tabela do CC-COMERCIAL; na saída, `"centro_custo": " cc-comercial "` e `"tabela": "CC-COMERCIAL"`.
- `CC-SUPORTE-N2` → `"tabela": "padrao"`; todos os grupos com `"origem_limite": "padrao"`.
- `CC-ADM`, alimentação e hospedagem → `"tabela": "CC-ADM"`; grupo de alimentação com `"origem_limite": "centro_custo"`, de hospedagem com `"padrao"`.

---

### RN-015 — Conversão de moeda

**Regra:** a moeda da despesa (AMB-034) é convertida para maiúsculas e tem os
espaços das pontas removidos (qualquer caractere em branco, AMB-021); ausente
ou nula vale `BRL`. Despesa em `BRL` não consulta o câmbio. Despesa em outra
moeda tem o valor convertido para reais pela taxa do arquivo de câmbio (§4.4)
para a sua moeda, na data da despesa. Se a data não tem taxa para a moeda, vale
a da data anterior mais próxima que tem taxa para ela no arquivo (AMB-035). Se
não há taxa para a moeda na data nem em data anterior, a despesa é recusada com
o motivo `moeda_sem_cotacao`. O valor em reais é o valor da despesa
multiplicado pela taxa, arredondado ao centavo com meio centavo para cima
(0,005 vira 0,01; abaixo disso, para baixo); é esse valor em reais que entra em
todas as regras seguintes (nota, limite, total), exato a partir daí (AMB-026).
Só é verificada quando a data e a moeda da despesa são
válidas (RN-002). As moedas do arquivo são comparadas normalizadas da mesma
forma. O sistema não tem lista própria de moedas: o arquivo de câmbio é a lista.
**Origem:** comunicado v4, item B; AMB-034; AMB-035; AMB-036.
**Aceite** (com `exemplos/envelope/cambio.json`):
- e-006 (GBP 55,00, 2026-07-21) → recusada: "sem taxa de câmbio para GBP em 2026-07-21"; não entra em grupo nem em soma.
- e-010 (sem `moeda`) e f-003 (`"BRL"`) → em reais, sem consulta ao câmbio.
- Despesa com `moeda: "eur"` em 2026-07-14 → convertida pela taxa de EUR de 2026-07-14 (5,93).
- Despesa com `moeda: "R$"` → recusada com `moeda_sem_cotacao`.
- e-004 (EUR 30,00, sábado 2026-07-18) → taxa de 2026-07-17 (5,96): R$ 178,80.
- USD 10,75 em 2026-07-13 (5,42) → 58,265 → R$ 58,27.
- EUR 14,55 em 2026-07-15 (5,88) → 85,554 → R$ 85,55.
- Despesa em USD de 2026-07-31 → taxa de 2026-07-28 (5,51).
- Despesa em USD de 2026-07-10 (antes da primeira taxa do arquivo) → recusada: "sem taxa de câmbio para USD em 2026-07-10".

## 6. Ambiguidades identificadas e decisões

### AMB-001 — Unidade do limite diário de alimentação e transporte

**Tipo:** unidade de aplicação
**Texto original do RH:** "Alimentação tem limite de R$ 60 por dia." / "Transporte urbano tem limite de R$ 80 por dia."
**O que não está claro:** se o limite vale para cada despesa isoladamente ou para a soma das despesas da categoria no dia.
**Decisão:** o limite vale para a soma de todas as despesas da mesma categoria na mesma data. Alimentação e transporte têm limites independentes entre si. Não importa quantas despesas existam no dia: o total reembolsado da categoria naquele dia não passa do limite.
**Justificativa:** a política não limita a quantidade de despesas, então o limite é do gasto do dia; isso evita que o colaborador fracione o gasto em várias despesas abaixo do limite.
**Complemento (v4):** vale para todas as categorias da tabela do colaborador (RN-014), inclusive `representacao` ("R$ 300 por dia"); o limite é o da tabela do colaborador.
**Regra afetada:** RN-009

### AMB-002 — Tratamento da despesa acima do limite

**Tipo:** unidade de aplicação
**Texto original do RH:** "Despesas acima do limite são reembolsadas parcialmente."
**O que não está claro:** se o valor acima do limite é cortado (paga-se até o limite) ou se a despesa é recusada inteira.
**Decisão:** quando a soma do dia na categoria passa do limite, o sistema reembolsa exatamente o valor do limite e não reembolsa o excedente. Nada é recusado por ter passado do limite. Vale para qualquer categoria que tenha limite (alimentação, transporte e hospedagem).
**Justificativa:** a política é de reembolso, não de pagamento: o colaborador pode gastar mais, sabendo que recebe de volta no máximo o limite.
**Complemento (v4):** vale para toda categoria reembolsável da tabela do colaborador; categoria com limite zero não é cortada, é recusada (AMB-033).
**Regra afetada:** RN-009, RN-011

### AMB-003 — Distribuição do valor limitado entre as despesas do mesmo dia

**Tipo:** unidade de aplicação
**Texto original do RH:** "Despesas acima do limite são reembolsadas parcialmente."
**O que não está claro:** quando várias despesas do mesmo dia e da mesma categoria passam do limite juntas, quanto do reembolso cabe a cada uma (ordem de lançamento, proporcional, corte no maior item, ou nenhuma distribuição).
**Decisão:** o valor não é distribuído entre as despesas. O reembolso é calculado e informado uma vez por dia e por categoria, limitado ao teto. Cada despesa aparece como parte daquela soma, com a descrição do que foi gasto, sem valor reembolsável próprio.
**Justificativa:** não é preciso reembolsar cada despesa separadamente, porque as notas da solicitação já mostram no que o colaborador gastou.
**Regra afetada:** RN-011

### AMB-004 — Fronteira da obrigatoriedade de nota fiscal

**Tipo:** fronteira
**Texto original do RH:** "Nota fiscal é obrigatória acima de R$ 100."
**O que não está claro:** se uma despesa de exatamente R$ 100,00 precisa de nota fiscal.
**Decisão:** a nota fiscal é obrigatória apenas quando a soma da data (AMB-005) é estritamente maior que R$ 100,00, ou seja, a partir de R$ 100,01. Uma soma de exatamente R$ 100,00 não exige nota.
**Justificativa:** o texto fala "acima de 100", então um gasto de 100 é aceito sem nota.
**Complemento (v4):** o limiar vem do arquivo de política (`nota_fiscal_obrigatoria_acima_de`, R$ 100,00 na v4); a fronteira continua estrita.
**Regra afetada:** RN-008

### AMB-005 — Valor comparado com o limiar de nota fiscal

**Tipo:** unidade de aplicação
**Texto original do RH:** "Nota fiscal é obrigatória acima de R$ 100."
**O que não está claro:** se o limiar de R$ 100,00 se compara com o valor de cada despesa, com o valor já limitado que será reembolsado, ou com uma soma de despesas (do dia na categoria, do dia em todas as categorias, ou do período).
**Decisão:** o limiar de R$ 100,00 (AMB-004) é comparado com a soma de todas as despesas da mesma data, somando todas as categorias. Se essa soma passar de R$ 100,00, toda despesa daquela data precisa de nota fiscal, inclusive as de valor menor. Isto vale só para a exigência de nota; os limites de reembolso continuam por categoria (AMB-001).
**Justificativa:** se a nota fosse exigida só por despesa ou por categoria, bastaria lançar vários valores abaixo de 100 para chegar ao limite sem nota; ao passar de 100 no dia, é preciso provar de onde veio o valor todo, não só o que passou.
**Decisão (complemento — valor somado):** a soma da data usa os valores informados nas despesas, antes de qualquer teto de categoria (AMB-001, AMB-002), e só das despesas não recusadas individualmente (AMB-015). Exemplo: em 03/07, d-001 (R$ 72,50) e d-002 (R$ 38,00) somam R$ 110,50; a nota é obrigatória na data, mesmo que o reembolso de alimentação fique limitado a R$ 60,00.
**Justificativa (complemento):** o que precisa ser comprovado é o valor todo que o colaborador gastou, não o que será reembolsado; se a soma usasse o valor limitado, um dia com R$ 300,00 de alimentação sem nota reembolsaria R$ 60,00 sem comprovação.
**Complemento (v4):** o limiar é o do arquivo de política (AMB-004, complemento v4).
**Complemento (v4 — moeda):** a soma da data é em reais, com os valores convertidos pela RN-015; a despesa em moeda estrangeira segue a regra da nota como qualquer outra (AMB-037).
**Regra afetada:** RN-008

### AMB-006 — Consequência da falta de nota fiscal obrigatória

**Tipo:** unidade de aplicação
**Texto original do RH:** "Nota fiscal é obrigatória acima de R$ 100."
**O que não está claro:** o que acontece quando a nota é obrigatória e falta: recusa só a despesa sem nota, recusa a data inteira, reembolsa até R$ 100,00, ou reembolsa e marca como pendente.
**Decisão:** quando a nota é obrigatória numa data (AMB-005) e qualquer despesa daquela data está sem nota, todos os grupos da data ficam com situação `recusado` e reembolsam R$ 0,00, em todas as categorias, inclusive os de despesas com nota. As despesas continuam na saída dentro dos seus grupos; `despesas_recusadas` é só para recusa individual (AMB-015). Não há reembolso parcial nem pendência.
**Justificativa:** se passou de 100 na data, tudo precisa de nota; reembolsar em parte abre precedente para o colaborador sempre receber até 100 sem justificar nada.
**Regra afetada:** RN-008

### AMB-007 — Número de diárias de uma despesa de hospedagem

**Tipo:** dado ausente / unidade de aplicação
**Texto original do RH:** "Hospedagem tem limite de R$ 250 por diária."
**O que não está claro:** a entrada não informa quantas diárias uma despesa de hospedagem cobre (ex.: d-010 "Hotel Rio - 2 diarias", R$ 480,00); o limite pode ser aplicado por despesa, pelo número de diárias lido da descrição, dividindo a despesa pelas datas que cobre, ou recusando hospedagem sem esse dado.
**Decisão:** cada despesa de hospedagem conta como uma única diária, na data da despesa. A descrição não é usada para inferir o número de diárias, e a entrada não ganha campo novo. Exemplo: d-010 (R$ 480,00) tem reembolso de R$ 250,00. Várias despesas de hospedagem na mesma data são somadas e respeitam um único teto de R$ 250,00 naquela data (mesma unidade da AMB-001).
**Justificativa:** o formato de entrada, que não pode ser alterado, não traz o número de diárias, e é melhor considerar uma diária do que tentar extrair essa informação de um texto livre sem padrão; e uma diária corresponde a uma data, pois não é possível estar hospedado em dois lugares no mesmo dia.
**Complemento (v4):** o teto por data é o limite de hospedagem da tabela do colaborador (RN-014): R$ 250,00 na `padrao`, R$ 400,00 no CC-COMERCIAL; no CC-ENG-PLATAFORMA a hospedagem não é reembolsável (AMB-033).
**Regra afetada:** RN-009

### AMB-008 — Caracterização de "colaborador em viagem"

**Tipo:** dado ausente
**Texto original do RH:** "Colaborador em viagem tem limites ampliados em 50%."
**O que não está claro:** a entrada não informa se o colaborador está em viagem; a condição poderia ser inferida pela presença de hospedagem na data, pela presença de hospedagem no período, ou pela descrição/fornecedor das despesas.
**Decisão:** o sistema nunca aplica a ampliação de 50%. Todos os limites usados são os limites normais (alimentação R$ 60, transporte R$ 80, hospedagem R$ 250).
**Consequência:** como a ampliação nunca é aplicada, não se decide a quais limites ela se aplicaria (a política diz "limites ampliados" sem listar quais; em especial, se alcançaria a hospedagem). Se a condição de viagem passar a existir na entrada, essa pergunta precisa ser decidida antes.
**Justificativa:** nada nos dados de entrada informa que o colaborador está em viagem, logo o sistema não tem como reconhecer essa condição; é mais um furo do formato de entrada, registrado no §10.
**Complemento (v4):** os limites normais são os da tabela do colaborador (RN-014); o percentual de viagem que o arquivo de política traz (`acrescimo_em_viagem_percentual`) é ignorado.
**Regra afetada:** RN-010

### AMB-009 — Período de competência

**Tipo:** dado ausente / fronteira
**Texto original do RH:** "Despesas devem ser lançadas dentro do período de competência."
**O que não está claro:** a entrada não traz a data de lançamento, só a data da despesa; "lançada dentro do período" pode significar que a data da despesa está no período, que a despesa foi enviada na solicitação do período (qualquer data passada), ou que há um prazo de tolerância para despesas anteriores.
**Decisão:** a data da despesa precisa estar dentro do período informado na entrada (entre início e fim); despesa com data fora do período é recusada. Exemplo: d-008 (15/04, competência julho) é recusada. O dia de início e o dia de fim estão dentro do período: no exemplo, vale de 01/07 a 31/07, o mês todo, e d-014 (31/07) é aceita.
**Justificativa:** se não, não haveria limite para quando uma despesa pode ser lançada, sendo que todo mês abre um período novo; a despesa precisa ser lançada no mês de competência dela.
**Decisão (complemento — relação entre competência, início e fim):** os três campos do período são determinantes, nenhum é rótulo. A competência define o mês; início e fim definem o trecho válido dentro desse mês, que pode ser o mês inteiro ou só parte dele. A despesa é aceita quando sua data está entre início e fim, inclusive nas pontas. Se início ou fim cair fora do mês da competência, ou se início for posterior a fim, os campos não batem e a entrada inteira é inválida (tratamento de entrada inválida: AMB-016).

| competência | início | fim | Resultado |
|---|---|---|---|
| 2026-07 | 2026-07-01 | 2026-07-31 | válido; aceita despesas de 01/07 a 31/07 (caso do exemplo) |
| 2026-07 | 2026-07-01 | 2026-07-15 | válido; despesa de 20/07 é recusada por estar fora do período |
| 2026-07 | 2026-06-25 | 2026-07-31 | entrada inválida: início fora do mês da competência |
| 2026-07 | 2026-07-20 | 2026-07-10 | entrada inválida: início posterior ao fim |

**Justificativa (complemento):** o sistema serve para lançar despesas de um mês, então a competência não é rótulo; início e fim dentro do mês permitem, no futuro, solicitações por quinzena ou por semana sem mudar a regra.
**Regra afetada:** RN-005, RN-001

### AMB-010 — Despesas em fim de semana e feriado

**Tipo:** dado ausente
**Texto original do RH:** (a política não menciona dia da semana nem feriado)
**O que não está claro:** se despesas em sábado, domingo ou feriado são reembolsáveis, já que a entrada não informa se o colaborador estava trabalhando naquele dia (ex.: d-012, "Almoco de sabado - plantao", 18/07/2026). As leituras são: o dia não importa; só dias úteis são reembolsáveis; ou fim de semana só com justificativa de trabalho, que só poderia vir da descrição em texto livre.
**Decisão:** o dia da semana e feriados não importam. Despesas em sábado, domingo ou feriado seguem exatamente as mesmas regras de qualquer outro dia. Exemplo: d-012 (R$ 47,20) é reembolsada em R$ 47,20.
**Justificativa:** a política não distingue nem informa explicitamente que não aceita despesas em fim de semana ou feriado, então nada impede de aceitar; não cabe ao sistema impor essa regra.
**Regra afetada:** RN-013

### AMB-011 — Duplicatas

**Tipo:** unidade de aplicação
**Texto original do RH:** "Duplicatas devem ser tratadas."
**O que não está claro:** (1) quando duas despesas contam como duplicatas — todos os campos iguais exceto o identificador; só data, fornecedor e valor; só data, categoria e fornecedor; ou só o identificador; e (2) o que o sistema faz com elas.
**Decisão (1 — o que é duplicata):** duas despesas são duplicatas quando todos os campos são iguais (data, categoria, descrição, fornecedor, valor e indicação de nota fiscal), exceto o identificador. Basta um campo diferente para não serem duplicatas. Exemplo: d-006 e d-007 são duplicatas; d-003 e d-004 não são.
**Justificativa (1):** duas notas com descrição diferente podem ser despesas legítimas distintas, como dois cafés de mesmo valor no mesmo lugar.
**Decisão (2 — tratamento):** entre despesas duplicatas entre si, a primeira na ordem em que aparece na entrada segue normalmente pelas demais regras; as seguintes são recusadas. A saída indica cada despesa recusada por duplicata e de qual despesa ela é duplicata. Exemplo: d-006 segue normalmente; d-007 é recusada com o motivo "duplicata de d-006"; a data 09/07 reembolsa R$ 54,90.
**Justificativa (2):** manter a primeira lida e recusar as próximas é o que faz mais sentido para uma entrada que é uma lista; não há cenário em que manter a última faria sentido.
**Complemento (v4):** a moeda também é comparada, normalizada, e moeda ausente é `BRL` (AMB-034).
**Regra afetada:** RN-006

### AMB-012 — Despesa com valor negativo (estorno) e despesas fora do formato

**Tipo:** unidade de aplicação
**Texto original do RH:** (a política não prevê valores negativos)
**O que não está claro:** o que fazer com um valor negativo (ex.: d-009, "Estorno de corrida cancelada", R$ −45,00, sem vínculo com a corrida original): recusar só o estorno, abatê-lo do total do período, da categoria no dia ou da categoria no período, ou considerar a entrada inteira inválida.
**Decisão:** valor negativo é um erro de formato da despesa. A despesa é recusada e a saída informa o problema (valor negativo); o restante da entrada é processado normalmente. O mesmo vale para qualquer despesa fora do formato, como falta de um campo obrigatório: só aquela despesa é recusada, sempre com a informação de qual foi o problema. Exemplo: d-009 é recusada por valor negativo e não abate nada.
**Justificativa:** a política só fala de despesas, então um valor negativo não faz sentido e é erro de formato; recusar apenas a despesa evita invalidar toda a entrada.
**Regra afetada:** RN-002

### AMB-013 — Reconhecimento da categoria informada

**Tipo:** fronteira
**Texto original do RH:** "Categorias fora da política não são reembolsáveis."
**O que não está claro:** (1) se uma categoria escrita de forma diferente do padrão (ex.: d-014, `ALIMENTACAO`) é reconhecida como a categoria da política — ignorando maiúsculas/minúsculas, ignorando também acentos e espaços, ou exigindo a escrita exata; e (2) o que acontece com uma categoria que não é reconhecida.
**Decisão (1 — reconhecimento):** antes de comparar, o sistema converte a categoria para minúsculas e remove espaços no início e no fim. Nenhuma outra normalização é feita: acentos e outros caracteres não são convertidos (`alimentação` não é reconhecida como `alimentacao`). Exemplo: d-014 (`ALIMENTACAO`) é reconhecida como alimentação; R$ 61,00 com limite de R$ 60,00 reembolsa R$ 60,00.
**Justificativa (1):** normalizar maiúsculas e espaços evita problemas; converter caracteres exigiria decidir que "ç" e "c" são a mesma coisa, o que não é seguro com caracteres especiais ou de outras línguas — a categoria deve seguir um formato fixo.
**Decisão (2 — categoria não reconhecida):** uma despesa cuja categoria, após a normalização, não é `alimentacao`, `transporte_urbano` nem `hospedagem` é recusada. O sistema não distingue categoria fora da política de categoria escrita fora do formato: em ambos os casos o motivo é um só e informa a categoria recebida e as categorias aceitas. Exemplo: d-005 é recusada com o motivo "categoria 'coworking' não reconhecida; categorias aceitas: alimentacao, transporte_urbano, hospedagem".
**Justificativa (2):** é o melhor formato de saída para o usuário e, pensando numa interface futura, já gera uma mensagem de erro bem formatada.
**Complemento:** "espaço", na remoção das pontas, é qualquer caractere em branco (AMB-021, complemento).
**Complemento (v4):** a lista de categorias aceitas passa a ser a da tabela do colaborador (RN-014), e a categoria que existe em outro centro de custo tem motivo próprio (AMB-032).
**Regra afetada:** RN-004

### AMB-014 — Valor com mais de duas casas decimais

**Tipo:** fronteira
**Texto original do RH:** (a política não trata de precisão de valores)
**O que não está claro:** o que fazer com um valor com mais de duas casas decimais (ex.: d-011, R$ 33,333): arredondar ao ler, truncar ao ler, manter o valor exato e arredondar só o resultado, ou tratá-lo como erro de formato. A escolha muda casos-limite como R$ 100,004 frente à exigência de nota (AMB-004).
**Decisão:** um valor com mais de duas casas decimais é erro de formato da despesa (AMB-012). A despesa é recusada e a saída informa o problema; nenhum arredondamento ou truncamento é feito. Valores com até duas casas decimais (ex.: 54,9 ou 89) são válidos. Exemplo: d-011 (R$ 33,333) é recusada.
**Justificativa:** um valor assim indica erro de digitação (ex.: vírgula no lugar errado), e não cabe ao sistema arredondar algo que pode gerar um valor incorreto; entra no mesmo cenário de dado no formato errado.
**Complemento:** as casas decimais são contadas como estão escritas na entrada, incluindo zeros à direita (AMB-026).
**Regra afetada:** RN-002

### AMB-015 — Despesas recusadas nas somas de limite e de nota fiscal

**Tipo:** unidade de aplicação
**Texto original do RH:** (a política não define a interação entre as regras)
**O que não está claro:** se uma despesa recusada individualmente (fora do período — AMB-009; duplicata — AMB-011; erro de formato — AMB-012 e AMB-014; categoria não reconhecida — AMB-013) ainda conta na soma do limite diário (AMB-001) e na soma da data que define a exigência de nota (AMB-005).
**Decisão:** despesa recusada individualmente não entra em nenhuma soma. Primeiro o sistema identifica as despesas recusadas por esses motivos; as somas de limite e de nota são feitas só com as despesas restantes. Exemplo: numa data com almoço de R$ 60,00 com nota e coworking de R$ 50,00 sem nota, o coworking é recusado pela categoria, a soma da data é R$ 60,00, nenhuma nota é exigida e o almoço reembolsa R$ 60,00.
**Justificativa:** não faz sentido somar algo que foi recusado.
**Regra afetada:** RN-007

### AMB-016 — Entrada inteira inválida

**Tipo:** dado ausente
**Texto original do RH:** (a política não trata de entrada malformada)
**O que não está claro:** (1) o que o sistema entrega quando a entrada como um todo não pode ser processada — só um aviso de falha sem arquivo de saída, um arquivo de saída com o erro, ou os dois; (2) o que torna a entrada inteira inválida.
**Decisão (1 — comportamento):** o sistema sempre gera o arquivo de saída (exceções: sem caminho de saída gravável, AMB-028; política ou câmbio inválido, AMB-030). Quando a entrada inteira é inválida, a saída não traz nenhuma despesa processada e informa o que tornou a entrada inválida, com uma mensagem que identifica o problema e o dado recebido (ex.: "período inválido: início 2026-06-25 fora da competência 2026-07"). A validação para no primeiro problema encontrado: se houver mais de um, só o primeiro é informado. Não há outra forma de sinalizar a entrada inválida além do arquivo de saída: o sistema termina com sucesso (AMB-028).
**Justificativa (1):** a saída fica padronizada — quem consome sempre lê o mesmo arquivo; parar no primeiro erro é suficiente, porque a entrada já está errada e precisa ser reenviada, mesmo que o usuário precise reenviar para descobrir o próximo erro.
**Decisão (2 — o que torna a entrada inválida):** a entrada é verificada na ordem e com as mensagens da tabela da RN-001; o primeiro item que falhar é o problema informado. Em resumo: o arquivo precisa ser legível; o colaborador, existir com `id`, `nome` e `centro_custo`; o período, existir com competência, início e fim válidos e coerentes entre si (AMB-009, complemento); e a lista de despesas, existir com pelo menos uma despesa.
Campos que não fazem parte do formato do exemplo são ignorados.
Os dados do colaborador só têm o formato verificado: o sistema não tem onde conferir se o identificador ou o centro de custo existem, e os três campos são repassados para a saída como vieram. Um centro de custo fora do arquivo de política não é erro: usa a tabela padrão (AMB-031).
**Justificativa (2):** sem saber quem é o colaborador não há a quem reembolsar, e uma solicitação sem nenhuma despesa não tem o que reembolsar; os demais itens são o contexto mínimo que as regras usam (período e lista).
**Regra afetada:** RN-001

### AMB-017 — Despesa com valor igual a zero

**Tipo:** fronteira
**Texto original do RH:** (a política não prevê despesa sem valor)
**O que não está claro:** se uma despesa de valor R$ 0,00 é erro de formato (como o negativo, AMB-012), se é válida e segue as regras normais reembolsando R$ 0,00, ou se é recusada com um motivo próprio que não seja erro de formato.
**Decisão:** valor igual a zero é erro de formato da despesa (AMB-012). A despesa é recusada, a saída informa o problema (valor igual a zero) e ela não entra em nenhuma soma (AMB-015). Com a AMB-012 e a AMB-014, um valor é válido só quando é maior que zero e tem até duas casas decimais.
**Justificativa:** não há o que reembolsar; o objetivo do sistema é reembolsar despesas, então não há motivo para declarar uma despesa zerada.
**Regra afetada:** RN-002

### AMB-018 — Campos obrigatórios e formato de cada despesa

**Tipo:** dado ausente / fronteira
**Texto original do RH:** (a política não define o formato das despesas)
**O que não está claro:** (1) quais campos da despesa são obrigatórios e o que conta como formato inválido — em especial se `tem_nota_fiscal` ausente pode ser assumido como "sem nota" e se descrição e fornecedor podem vir vazios, já que nenhuma regra de cálculo os usa; (2) o que fazer com identificador ausente ou repetido.
**Decisão (1 — campos e formato):** cada despesa é verificada conforme a tabela abaixo. Um campo fora do formato é erro de formato da despesa (AMB-012): só ela é recusada, com o motivo informado. Nenhum campo ausente recebe valor assumido.

| Campo | Válido quando | Exemplo de motivo de recusa |
|---|---|---|
| (a despesa) | é um objeto | "despesa fora do formato" |
| `id` | presente e é texto não vazio (decisão 2) | "campo 'id' ausente" |
| `data` | presente e é uma data real no formato AAAA-MM-DD | "data inválida: 2026-07-32" |
| `categoria` | presente e é texto (o reconhecimento segue a AMB-013) | "campo 'categoria' ausente" |
| `descricao` | presente e é texto não vazio | "campo 'descricao' ausente" |
| `fornecedor` | presente e é texto não vazio | "campo 'fornecedor' ausente" |
| `valor` | presente, é número, maior que zero e com até duas casas decimais (AMB-012, AMB-014, AMB-017) | "valor negativo" |
| `tem_nota_fiscal` | presente e é verdadeiro ou falso | "campo 'tem_nota_fiscal' ausente" |

**Justificativa (1):** a falta da informação de nota é erro de entrada, não pode ser lida como "sem nota"; descrição e fornecedor são obrigatórios para o registro da despesa, sem eles não há como saber no que se gastou.
**Decisão (2 — identificador):** `id` ausente, que não seja texto ou vazio é erro de formato da despesa, como os demais campos: só ela é recusada, e na saída ela é identificada pela posição na lista de despesas, contada a partir de 1 (ex.: despesa na posição 3 com o motivo "campo 'id' ausente"). Quando duas ou mais despesas têm o mesmo `id`, com conteúdo igual ou diferente, a primeira na ordem da entrada segue normalmente e as seguintes são recusadas com o motivo "id repetido: d-003". Esse caso é tratado por esta regra, não pela AMB-011, que compara despesas de ids diferentes. Como os ids são comparados está na AMB-022.
**Justificativa (2):** id ausente é o mesmo problema dos demais campos obrigatórios; id repetido segue o critério já adotado para duplicatas (AMB-011): a primeira segue e as próximas são recusadas.
**Regra afetada:** RN-002, RN-003

### AMB-019 — Mais de um motivo de recusa na mesma despesa

**Tipo:** unidade de aplicação
**Texto original do RH:** (a política não define a interação entre as regras)
**O que não está claro:** (1) quando uma despesa tem mais de um motivo de recusa individual — erro de formato (AMB-012, AMB-014, AMB-017, AMB-018, inclusive vários campos errados), id repetido (AMB-018), categoria não reconhecida (AMB-013), fora do período (AMB-009) e duplicata (AMB-011) — se a saída mostra todos, só o primeiro por uma ordem fixa, ou um principal com os demais como complemento. Uma duplicata tem todos os campos iguais aos da original, então sempre herda os problemas dela (ex.: cópia de uma despesa de abril com valor −45,00 está fora do período, tem valor negativo e é duplicata).
**Decisão (1 — motivos múltiplos):** a despesa é analisada por inteiro e a saída mostra todos os motivos de recusa individual que ela tem, não só o primeiro. Os motivos aparecem sempre nesta ordem: erros de formato (na ordem dos campos da tabela da AMB-018), id repetido, categoria não reconhecida, fora do período, duplicata. Uma verificação que depende de um campo ausente ou inválido não é feita (ex.: com data inválida, não se verifica se a despesa está no período); o problema daquele campo já aparece como erro de formato.
**Justificativa (1):** diferente da entrada inteira (AMB-016), aqui a despesa já foi analisada toda; mostrar só o primeiro erro obrigaria o colaborador a reenviar várias vezes para descobrir os demais, e com várias despesas mal formatadas isso se multiplica.
**Decisão (2 — comparação de duplicatas):** a comparação de duplicatas (AMB-011) é feita depois da normalização. A categoria é comparada já normalizada pela AMB-013 (ex.: `alimentacao` e `ALIMENTACAO ` são a mesma categoria). O valor é comparado como quantia, não pela forma como foi escrito (ex.: 45, 45.0 e 45.00 são o mesmo valor). Descrição e fornecedor são comparados exatamente como vieram.
**Justificativa (2):** se a categoria e o valor são normalizados para o cálculo, a comparação também precisa ser; senão, escrever a mesma despesa de outra forma escaparia da regra de duplicata.
**Decisão (3 — duplicata e erro de formato):** a verificação de duplicata só é feita entre despesas sem erro de formato. Uma despesa com erro de formato não é comparada com nenhuma outra: ela sai só com os seus motivos (formato e os demais que se apliquem), nunca com "duplicata". Exemplo: duas despesas idênticas com valor −45,00 saem ambas só com "valor negativo".
**Justificativa (3):** erro de formato é erro de formato: a duplicata só é percebida ao olhar a outra despesa, e a primeira já terá sido apontada com formato errado; comparar dados malformados não traz informação confiável.
**Decisão (3 — complemento: id repetido e erro de formato):** a regra acima vale só para duplicata. Id repetido (AMB-018) é outro problema — é erro do identificador, não do conteúdo — e é verificado sempre que o id está presente e é texto não vazio, mesmo que a despesa tenha erro de formato em outro campo. Exemplo: a despesa nº 2 tem id d-003 e valor −45,00; a nº 5 tem id d-003 e é um almoço de R$ 40,00 bem formatado. A nº 2 é recusada com "valor negativo"; a nº 5 é recusada com "id repetido: d-003".
**Justificativa (3 — complemento):** duplicata é a mesma despesa lançada duas vezes, e despesas com conteúdo diferente podem ser legítimas (dois cafés de mesmo valor, no mesmo lugar, no mesmo dia — AMB-011); já dois lançamentos com o mesmo identificador são erro do identificador, seja qual for o conteúdo.
**Complemento (v4):** a ordem completa dos motivos, com `categoria_fora_do_centro_de_custo` (AMB-032) e `moeda_sem_cotacao` (AMB-034), está na RN-007; a moeda entra na comparação de duplicatas (AMB-011, complemento v4).
**Regra afetada:** RN-007, RN-006, RN-003

### AMB-020 — Campo presente com valor nulo

**Tipo:** dado ausente
**Texto original do RH:** (a política não define o formato da entrada)
**O que não está claro:** a validação distingue campo ausente (a chave não existe) de campo com tipo inválido (a chave existe com tipo errado), na entrada inteira (AMB-016) e em cada despesa (AMB-018). Um campo que existe com valor nulo (ex.: `"tem_nota_fiscal": null`, ou `"nome": null` no colaborador) pode ser lido como ausente ou como tipo inválido, e o motivo e a mensagem da saída mudam conforme a leitura.
**Decisão:** um campo presente com valor nulo conta como ausente, em qualquer ponto da entrada: no colaborador, no período, na lista de despesas e em cada campo de despesa. Recebe o mesmo motivo e a mesma mensagem de campo ausente. Exemplos: `"tem_nota_fiscal": null` → "campo 'tem_nota_fiscal' ausente"; `"nome": null` no colaborador → "campo 'nome' ausente no colaborador". Como qualquer campo ausente, nunca recebe valor assumido (AMB-018).
**Justificativa:** nulo significa "não informado", e "ausente" diz ao colaborador exatamente o que falta corrigir; segue a mesma ideia da AMB-018, de que a falta da informação não é preenchida pelo sistema.
**Regra afetada:** RN-001, RN-002

### AMB-021 — Texto formado só por espaços

**Tipo:** fronteira
**Texto original do RH:** (a política não define o formato da entrada)
**O que não está claro:** os campos de texto obrigatórios precisam ser "texto não vazio" (`id`, `descricao`, `fornecedor` da despesa — AMB-018; `id`, `nome`, `centro_custo` do colaborador — AMB-016), mas não está dito se um texto só com espaços (ex.: `"descricao": "   "`) é vazio ou é um texto válido.
**Decisão:** um texto formado só por espaços conta como vazio, com o mesmo motivo e a mesma mensagem de campo vazio. Desconsiderar os espaços serve só para decidir se o campo está vazio: o valor não é alterado e aparece na saída exatamente como veio; as comparações seguem as regras próprias (duplicatas — AMB-019; id repetido — AMB-022). Exemplos: `"descricao": "   "` → "campo 'descricao' vazio"; colaborador com `"nome": " "` → "campo 'nome' inválido no colaborador".
**Justificativa:** texto só com espaços não informa nada; uma descrição em branco não diz no que se gastou, que é o motivo de a descrição ser obrigatória (AMB-018).
**Decisão (complemento — o que é "espaço"):** "espaço" é qualquer caractere em branco — espaço, tabulação, quebra de linha e similares — e não só o caractere de espaço comum. Vale para esta regra e para a remoção de espaços nas pontas da categoria (AMB-013). Exemplos: `"fornecedor": "\t\n"` → "campo 'fornecedor' vazio"; `"categoria": "alimentacao\n"` → reconhecida como `alimentacao`.
**Justificativa (complemento):** o campo precisa ter conteúdo; linha em branco ou tabulação não é conteúdo, assim como o espaço comum não é.
**Regra afetada:** RN-001, RN-002, RN-004

### AMB-022 — Comparação de ids na verificação de id repetido

**Tipo:** fronteira
**Texto original do RH:** (a política não define o formato da entrada)
**O que não está claro:** a verificação de id repetido (AMB-018, decisão 2) não diz como dois ids são comparados: exatamente como vieram, ou normalizados como a categoria (AMB-013). Ex.: `d-003` e `D-003`, ou `d-003` e `d-003 ` (espaço no fim).
**Decisão:** os ids são comparados depois de convertidos para minúsculas e sem espaços nas pontas (qualquer caractere em branco, AMB-021), como a categoria. Nenhuma outra conversão é feita. `d-003`, `D-003` e `d-003 ` são o mesmo id: a primeira na ordem da entrada segue e as seguintes recebem "id repetido". A normalização serve só para comparar: na saída, cada id aparece como veio. A mesma comparação define "id diferente" na verificação de duplicatas (AMB-011, AMB-019).
**Justificativa:** o id, como a categoria, é um dado único da despesa; ids que diferem só em maiúsculas ou espaços são claramente o mesmo id digitado de forma diferente.
**Decisão (complemento — id na mensagem):** a mensagem "id repetido" cita o id da primeira despesa com aquele id, exatamente como veio nela. Exemplo: nº 1 com `d-003` e nº 4 com `D-003 ` → a nº 4 sai com `"id": "D-003 "` e a mensagem "id repetido: d-003".
**Justificativa (complemento):** a normalização serve só para comparar; a mensagem devolve o dado conforme foi recebido, e citar a primeira diz com quem o id colide, como já faz a mensagem de duplicata ("duplicata de d-006").
**Regra afetada:** RN-003, RN-006, RN-007

### AMB-023 — Formato dos valores em reais nas mensagens

**Tipo:** fronteira
**Texto original do RH:** (a política não define como valores são apresentados)
**O que não está claro:** as mensagens e justificativas mostram valores "como `R$ 110,50`", mas todos os exemplos ficam abaixo de mil reais; não está dito se valores a partir de R$ 1.000,00 levam separador de milhar (`R$ 1480,00` ou `R$ 1.480,00`).
**Decisão:** nas mensagens e justificativas, valores em reais seguem o formato brasileiro: prefixo `R$ ` (com espaço), ponto separando os milhares, vírgula decimal e sempre duas casas decimais. Exemplos: `R$ 60,00`, `R$ 1.480,00`, `R$ 12.345,67`. Isto vale só para o texto: os campos numéricos da saída (`valor_informado`, `valor_reembolsavel`, `total_reembolsavel`, `limite`, `valor` de cada despesa) continuam números, sem formatação.
**Justificativa:** é um valor financeiro, lido por pessoas; o formato brasileiro completo, com separadores, é o que o financeiro e o colaborador esperam ler.
**Complemento (v4):** `valor_em_reais` também é campo numérico, sem formatação; `taxa` aparece como no arquivo de câmbio (AMB-038).
**Regra afetada:** RN-011

### AMB-024 — Ordem de verificação dos campos na entrada inteira

**Tipo:** unidade de aplicação
**Texto original do RH:** (a política não trata de entrada malformada)
**O que não está claro:** a validação da entrada inteira para no primeiro problema (AMB-016), então a ordem das verificações decide qual mensagem sai. Não estava dito se os campos são verificados na ordem da spec ou na ordem em que vêm no arquivo, nem se a presença de todos os campos do colaborador é verificada antes do tipo ou se cada campo é verificado por inteiro antes do próximo. Ex.: colaborador `{"id": 5, "centro_custo": "x"}`, sem `nome`, poderia dar "campo 'nome' ausente" ou "campo 'id' inválido".
**Decisão:** a verificação segue a tabela da RN-001, linha a linha, de cima para baixo, e dentro de cada linha os campos na ordem em que a linha os lista. A ordem dos campos no arquivo não importa. No colaborador, primeiro se verifica se `id`, `nome` e `centro_custo` existem (nessa ordem) e só depois se cada um é texto não vazio (na mesma ordem), como já acontece no período (presença no item 3, formato no item 4). Exemplos: `{"id": 5, "centro_custo": "x"}` → "campo 'nome' ausente no colaborador"; `{"nome": "", "id": "", "centro_custo": "x"}` → "campo 'id' inválido no colaborador".
**Justificativa:** segue a tabela como está escrita, trata colaborador e período do mesmo jeito, e a mesma entrada dá sempre a mesma mensagem, mesmo com os campos reordenados no arquivo.
**Regra afetada:** RN-001

### AMB-025 — Valor que não é texto nas mensagens da entrada inteira

**Tipo:** fronteira
**Texto original do RH:** (a política não trata de entrada malformada)
**O que não está claro:** as mensagens de competência, início e fim inválidos citam o valor recebido "como veio na entrada", mas o campo pode chegar como número, verdadeiro/falso, lista ou objeto, e não estava dito como esse valor aparece na mensagem: escrito como está no arquivo, omitido, ou com uma mensagem própria de tipo inválido. Ex.: `"inicio": 20260701`.
**Decisão:** o campo é inválido e a mensagem é a mesma de sempre, com o valor recebido: um texto aparece sem aspas (como nos exemplos já existentes); um valor de outro tipo aparece escrito como está no arquivo de entrada. Não há mensagem própria de tipo inválido. Exemplos: `"inicio": 20260701` → "data de início inválida: 20260701"; `"competencia": true` → "competência inválida: true"; `"fim": ["2026-07-31"]` → "data de fim inválida: ["2026-07-31"]". Valor nulo não chega aqui: conta como ausente (AMB-020).
**Justificativa:** o campo é inválido; a mensagem de erro devolve o que foi recebido, como na AMB-022, para quem corrige a entrada ver exatamente o que chegou.
**Regra afetada:** RN-001

### AMB-026 — Casas decimais contadas pelo valor ou pelo que foi escrito

**Tipo:** fronteira
**Texto original do RH:** (a política não trata de precisão de valores)
**O que não está claro:** a AMB-014 recusa valor com mais de duas casas decimais, mas não dizia se as casas são contadas pelo valor (33.330 vale 33,33 e seria válido) ou pelo que foi escrito (33.330 tem três dígitos depois do ponto e seria recusado). As duas leituras só divergem com zeros à direita.
**Decisão:** as casas decimais são contadas como estão escritas no arquivo de entrada, incluindo zeros à direita. Um valor com mais de dois dígitos depois do ponto decimal é erro de formato (AMB-014), mesmo que os dígitos a mais sejam zeros. Exemplos: 54.9, 54.90 e 89 são válidos; 33.333, 33.330 e 45.000 são recusados com "valor com mais de duas casas decimais".
**Justificativa:** três dígitos depois do ponto indicam erro de digitação, e o zero no fim não garante a quantia: quem escreveu 33.330 pode ter querido dizer 333,30. O sistema não adivinha; a despesa é recusada para ser corrigida. A comparação de valores como quantia na duplicata (AMB-019) continua valendo, porque só despesas sem erro de formato são comparadas.
**Complemento — exatidão:** valores e somas são exatos ao centavo, sem erro de arredondamento, em todas as regras (nota fiscal por data, limite por grupo, total). Não é uma escolha entre leituras de negócio, e sim o registro explícito do que as fronteiras já pressupõem: uma soma de exatamente R$ 100,00 não é "acima de R$ 100,00" (AMB-004), e uma soma de exatamente o limite é `integral` (RN-009). Exemplo: R$ 5,12 + R$ 71,51 + R$ 23,37 na mesma data, sem nota, somam exatamente R$ 100,00 e não exigem nota.
**Complemento 2 — notação com expoente:** um valor escrito com expoente (ex.: `4.5e1`, que vale 45) é recusado com tipo inválido, qualquer que seja a quantia. Valor em reais se escreve com dígitos e, opcionalmente, ponto decimal.
**Justificativa (complemento 2):** não é como se escreve dinheiro, e aceitar exigiria uma exceção à contagem de casas como escritas.
**Complemento (v4):** a exatidão continua valendo; o único arredondamento do sistema é o do valor convertido de moeda, feito uma vez, ao centavo, antes de qualquer regra (AMB-036).
**Regra afetada:** RN-002, RN-008, RN-009, RN-012

### AMB-027 — Despesa com id repetido na comparação de duplicatas

**Tipo:** unidade de aplicação
**Texto original do RH:** "Duplicatas devem ser tratadas."
**O que não está claro:** uma despesa já recusada por id repetido (AMB-018) ainda é comparada como duplicata (AMB-011)? Ex.: nº 1 `id: "x"`, nº 2 `id: "y"`, nº 3 `id: "x"`, todas com o mesmo conteúdo: a nº 3 tem id repetido da nº 1 e conteúdo igual ao da nº 2.
**Decisão:** sim, as duas verificações são independentes (AMB-019). Um conjunto de duplicatas reúne todas as despesas sem erro de formato com o mesmo conteúdo; a primeira dele, na ordem da entrada, segue, e as demais recebem "duplicata de <id da primeira>". No exemplo: nº 2 sai com "duplicata de x"; nº 3 sai com "id repetido: x" e "duplicata de x".
**Justificativa:** o sistema não tem como prever toda entrada malformada; manter as verificações independentes deixa a regra simples, e a despesa é recusada de qualquer forma.
**Regra afetada:** RN-006

### AMB-028 — Falhas de execução

**Tipo:** dado ausente
**Texto original do RH:** (a política não trata de execução do sistema)
**O que não está claro:** a AMB-016 diz que o sistema sempre grava o arquivo de saída, mas não cobre: arquivo de entrada inexistente ou sem permissão de leitura; caminho de saída ausente ou que não pode ser gravado; e como o sistema sinaliza o término (sucesso ou falha).
**Decisão:** (1) arquivo de entrada inexistente ou que não pode ser lido é tratado como arquivo ilegível: saída `entrada_invalida` com "arquivo de entrada ilegível". (2) Sem caminho de saída, ou com caminho que não pode ser gravado, não há onde gravar: é a única exceção ao "sempre grava"; o sistema mostra uma mensagem de erro no terminal e termina com falha. (3) Sempre que o arquivo de saída é gravado, inclusive com `entrada_invalida`, o sistema termina com sucesso; termina com falha só no caso (2) e nos casos da AMB-030.
**Justificativa:** quem chama o sistema sempre lê o arquivo de saída (AMB-016); a falha fica só para quando não existe arquivo para ler.
**Decisão (complemento — comando fora da interface):** um comando que não segue a interface do §4 — sem `--input`, sem o subcomando `calcular`, com outro subcomando ou com argumento desconhecido — é erro de chamada, não de dados. O sistema mostra no terminal o que está errado e a forma correta de uso, não grava arquivo e termina com falha, mesmo que `--output` tenha sido informado. Exemplo: `calcular --output resultado.json` (sem `--input`) → erro no terminal, nenhum arquivo gravado, término com falha. A decisão (1) continua valendo para um `--input` informado que aponta para arquivo inexistente ou ilegível.
**Justificativa (complemento):** a AMB-016 e esta AMB tratam dos dados recebidos; um comando errado não chegou a ser uma execução do sistema. Gravar "arquivo de entrada ilegível" seria uma mensagem falsa (o arquivo não foi lido, faltou o argumento). Mostrar o erro e o uso correto é o comportamento esperado de uma ferramenta de terminal.
**Decisão (complemento 2 — argumentos da política e do câmbio):** `--politica` e `--cambio` (AMB-029) fazem parte da interface e não são argumento desconhecido. Informados sem caminho, o comando está fora da interface (complemento acima).
**Regra afetada:** RN-001; §4

### AMB-029 — Onde o sistema encontra a política e as taxas de câmbio

**Tipo:** dado ausente
**Texto original do RH (v4):** "Cada centro de custo tem a sua tabela, mantida pelo financeiro num arquivo à parte, e ela muda sem aviso. O motor precisa ler a política de fora, não de dentro do código." / "As taxas estão em `cambio.json`."
**O que não está claro:** a interface do desafio é fixa (`calcular --input --output`) e não diz de onde vêm a política e as taxas. As leituras eram: caminho fixo conhecido pelo sistema; argumentos opcionais com caminho padrão; arquivos na mesma pasta da entrada. E, com argumento opcional, se a falta do argumento leva aos limites hoje escritos no sistema ou a um arquivo padrão.
**Decisão:** dois argumentos opcionais, `--politica <arquivo>` e `--cambio <arquivo>`, que apontam para os arquivos que o sistema lê. Sem o argumento, o sistema lê o arquivo padrão: `exemplos/envelope/politica-v4.json` e `exemplos/envelope/cambio.json`, do repositório do sistema, qualquer que seja a pasta de onde o comando roda. Nenhum limite, categoria ou taxa fica escrito no sistema: sem argumento, os valores vêm do arquivo padrão, não de valores internos. O comando fixo do desafio (`calcular --input --output`) continua funcionando sem mudança. `--politica` ou `--cambio` sem caminho é comando fora da interface (AMB-028, complemento 2).
**Justificativa:** quem executa decide de onde vêm a política e as taxas e pode apontar qualquer arquivo; como não são obrigatórios, o comando do desafio continua válido e usa os arquivos que existem no repositório. Ler sempre de arquivo segue o comunicado ("ler a política de fora, não de dentro do código") e evita ter os mesmos números em dois lugares. Alternativas descartadas: limites internos quando o argumento falta (contraria o comunicado e duplica os valores); caminho fixo sem argumento (o executor não escolhe o arquivo); arquivos na pasta da entrada (exige cópia em cada pasta de entrada).
**Regra afetada:** §4; AMB-028

### AMB-030 — Arquivo de política ou de câmbio ausente ou inválido

**Tipo:** dado ausente
**Texto original do RH (v4):** "O motor precisa ler a política de fora, não de dentro do código." / "As taxas estão em `cambio.json`."
**O que não está claro:** a AMB-028 cobre o arquivo de entrada (ilegível → `entrada_invalida`, término com sucesso) e o de saída (sem onde gravar → falha), mas não os arquivos da AMB-029. Não está dito (1) se um arquivo de política ou de câmbio ausente, ilegível ou fora do formato gera uma saída `entrada_invalida` ou uma falha de execução; (2) se o câmbio precisa ser válido quando nenhuma despesa usa câmbio.
**Decisão (1):** é falha de execução, como a saída sem onde gravar (AMB-028, decisão 2): o sistema mostra no terminal uma mensagem de erro que identifica o arquivo e o problema, não grava arquivo de saída e termina com falha. Vale para o arquivo informado no argumento e para o arquivo padrão. Os dois arquivos são verificados antes da entrada: com política ou câmbio inválido, nada é gravado, mesmo que a entrada também seja inválida. A forma válida de cada arquivo está no §4.4.
**Decisão (2):** o câmbio é sempre verificado. Um arquivo de câmbio inválido é falha mesmo que todas as despesas sejam em BRL e nenhuma taxa seja usada.
**Justificativa:** o sistema não deve terminar com sucesso quando algo falhou; o problema não está nas despesas do colaborador, e uma saída `entrada_invalida` mandaria corrigir a entrada errada. Um arquivo informado com erro é erro de quem executou, seja ele usado ou não. Alternativas descartadas: gravar `entrada_invalida` com mensagem própria; exigir o câmbio só quando alguma despesa não está em BRL.
**Decisão (complemento — nome repetido depois de normalizado):** centro de custo, categoria e moeda são comparados normalizados (RN-014, AMB-013, RN-015). Dois centros de custo da política com o mesmo nome normalizado, duas categorias da mesma tabela com o mesmo nome normalizado, ou duas moedas da mesma data do câmbio com o mesmo nome normalizado são o mesmo nome escrito duas vezes, com valores próprios: o arquivo está fora do formato do §4.4 (decisão 1). Exemplo: `"CC-ADM"` e `"cc-adm"` em `centros_custo` → falha de execução.
A mesma regra vale para uma data escrita duas vezes em `taxas` do câmbio: duas listas de taxas para o mesmo dia.
**Justificativa (complemento):** o sistema não tem como saber qual dos dois valores o financeiro quis; escolher um em silêncio aplicaria um limite ou uma taxa que pode estar errado. Alternativas descartadas: vale o último do arquivo; vale o primeiro.
**Regra afetada:** §4, §4.4; AMB-016; AMB-028

### AMB-031 — Política padrão e comparação do centro de custo

**Tipo:** unidade de aplicação / fronteira
**Texto original do RH (v4):** "Alguns centros de custo não têm entrada na tabela. Nesse caso, aplica-se a política padrão."
**O que não está claro:** (1) se a política padrão vale só para o centro de custo sem entrada na tabela ou também, categoria a categoria, para o centro de custo que tem entrada mas não tem a categoria (o CC-ADM não tem hospedagem): a hospedagem do CC-ADM teria o limite da padrão (R$ 250,00) ou não seria reembolsável. (2) Como o centro de custo da entrada é comparado com o da tabela: exatamente como veio, ou sem diferença de maiúsculas e sem espaços nas pontas (`cc-comercial` cairia na padrão sem aviso na comparação exata).
**Decisão (1):** a padrão vale por categoria. Para cada categoria, vale o limite do centro de custo, se ele tiver a categoria; senão, o da padrão. Um centro de custo sem entrada usa só a padrão. Só não é reembolsável a categoria que não está nem no centro de custo nem na padrão. Exemplo: hospedagem no CC-ADM tem limite R$ 250,00; `representacao` no CC-SUPORTE-N2 (sem entrada) não é reembolsável.
**Justificativa (1):** o comunicado diz que, quando não há entrada, aplica-se a padrão; uma categoria sem entrada no centro de custo é esse caso. Para proibir uma categoria, o próprio arquivo escreve a categoria no centro de custo (hospedagem do CC-ENG-PLATAFORMA, AMB-033), em vez de omiti-la.
**Decisão (2):** o centro de custo é comparado em minúsculas e sem espaços nas pontas (qualquer caractere em branco, AMB-021), dos dois lados; nenhuma outra conversão é feita. Na saída, aparece como veio.
**Justificativa (2):** é o mesmo critério já usado para a categoria (AMB-013) e o id (AMB-022); um centro de custo digitado com caixa ou espaço diferente é o mesmo centro de custo e não deve cair na padrão sem aviso.
**Complemento (v4 — saída):** a saída informa a tabela usada e a origem do limite de cada grupo (AMB-039).
**Regra afetada:** RN-014; §3; AMB-016

### AMB-032 — Categoria fora da tabela do colaborador

**Tipo:** unidade de aplicação
**Texto original do RH (v4):** "`CC-COMERCIAL` tem uma categoria nova, `representacao`, que não existia na v3." / "Categorias fora da política não são reembolsáveis." (v3, item 9)
**O que não está claro:** com tabelas por centro de custo (RN-014), as categorias aceitas deixam de ser as mesmas para todos, e surge uma categoria que existe na política mas não para o colaborador (`representacao` fora do CC-COMERCIAL). Não está dito se isso é o mesmo caso da categoria que não existe na política (AMB-013, decisão 2: um motivo só, com a lista de aceitas) ou um caso próprio, nem qual lista de aceitas a mensagem mostra.
**Decisão:** dois motivos. A categoria que está na tabela de algum centro de custo da política, mas não na tabela do colaborador, é recusada com `categoria_fora_do_centro_de_custo` ("categoria 'representacao' não reembolsável no centro de custo CC-SUPORTE-N2"). A categoria que não está em nenhuma tabela continua com `categoria_nao_reconhecida`, e a lista de aceitas passa a ser a da tabela do colaborador: primeiro as da `padrao`, depois as do centro de custo que não estão na `padrao`, cada parte na ordem do arquivo. Os nomes do arquivo são comparados normalizados como a categoria da despesa (AMB-013). Exemplos: f-003 (`representacao`, CC-SUPORTE-N2) → `categoria_fora_do_centro_de_custo`; e-009 (`coworking`, CC-COMERCIAL) → `categoria_nao_reconhecida`, aceitas: alimentacao, transporte_urbano, hospedagem, representacao.
**Justificativa:** a mensagem fica mais completa: quem lançou `representacao` não errou a escrita, a categoria existe, só não vale para o seu centro de custo, e dizer isso é mais útil que listar as aceitas. A categoria que não existe em lugar nenhum continua tratada como na AMB-013. Alternativa descartada: um motivo só, com a lista da tabela do colaborador.
**Regra afetada:** RN-004, RN-007; AMB-013

### AMB-033 — Categoria com limite zero

**Tipo:** fronteira
**Texto original do RH (v4):** "`CC-ENG-PLATAFORMA` não reembolsa `hospedagem` de forma alguma." No arquivo: `"hospedagem": { "limite": 0.00, ..., "observacao": "nao reembolsavel" }`.
**O que não está claro:** se o limite zero é um limite como outro (a despesa forma grupo, entra na soma da data para a nota e reembolsa R$ 0,00 como `parcial`, "acima do limite de R$ 0,00; reembolsado o limite") ou se significa que a categoria não é reembolsável para o centro de custo (recusa individual, fora das somas). A `observacao` é texto livre e não é lida (§3); o dado é o limite.
**Decisão:** limite zero significa que a categoria não é reembolsável para o colaborador. A despesa é recusada individualmente com `categoria_fora_do_centro_de_custo` ("categoria 'hospedagem' não reembolsável no centro de custo CC-ENG-PLATAFORMA"), não entra em grupo nem em soma (AMB-015), e a categoria não aparece na lista de aceitas da `categoria_nao_reconhecida`. Vale para qualquer limite zero do arquivo. A `padrao` não substitui um limite zero do centro de custo (AMB-031): o centro de custo tem a categoria. Exemplo: d-010 e d-013 (CC-ENG-PLATAFORMA) vão para `despesas_recusadas`; d-005 lista como aceitas só alimentacao e transporte_urbano.
**Justificativa:** "de forma alguma" é proibição, não corte ao limite; uma despesa que não pode ser reembolsada é recusada individualmente, como a de categoria fora da política, e por isso não pesa nas somas (AMB-015). A mensagem diz o que aconteceu, em vez de "reembolsado o limite" de R$ 0,00. Alternativa descartada: zero como limite comum (grupo `parcial` de R$ 0,00, somando para a nota da data).
**Regra afetada:** RN-004, RN-014; §4.4

### AMB-034 — Campo moeda e moeda sem cotação

**Tipo:** dado ausente
**Texto original do RH (v4):** "A entrada agora pode trazer um campo `moeda` (ISO 4217). Quando ausente, assume-se `BRL`." / "As taxas estão em `cambio.json`."
**O que não está claro:** o arquivo de câmbio só tem USD e EUR; uma despesa em moeda sem taxa no arquivo (e-006, GBP, código ISO válido) pode ser recusada individualmente, invalidar a entrada inteira, ou ser falha de execução (arquivo de câmbio incompleto, AMB-030). Também não está dito o formato aceito do campo.
**Decisão:** despesa em moeda sem taxa no arquivo de câmbio é recusada individualmente com `moeda_sem_cotacao` ("sem taxa de câmbio para GBP em 2026-07-21"); o resto da entrada segue. Formato: `moeda` ausente ou nula vale `BRL` (comunicado; AMB-020); presente, precisa ser texto não vazio (`tipo_invalido`, `campo_vazio`); é comparada em maiúsculas e sem espaços nas pontas, como categoria, id e centro de custo; `BRL` nunca consulta o câmbio. O sistema não tem lista de códigos ISO: qualquer moeda sem taxa no arquivo, seja GBP ou um código inexistente, recebe o mesmo motivo. Na ordem dos motivos, vem depois de `fora_do_periodo` e antes de `duplicata`; não é verificada sem data ou moeda válidas. A moeda entra na comparação de duplicatas (AMB-011, complemento v4).
**Justificativa:** é um problema de uma despesa, não da entrada nem do sistema; recusar só ela segue a AMB-012 (recusar a despesa, processar o resto) e informa o colaborador do que falta. O formato segue o padrão já usado nos outros campos. Alternativas descartadas: entrada inteira inválida; falha de execução por câmbio incompleto.
**Regra afetada:** RN-002, RN-006, RN-007, RN-015; §3; §4.1

### AMB-035 — Data da despesa sem taxa de câmbio

**Tipo:** dado ausente
**Texto original do RH (v4):** "A conversão usa a **taxa da data da despesa**, não a taxa de hoje." No arquivo: "Cotacoes publicadas apenas em dias uteis bancarios."
**O que não está claro:** o arquivo de câmbio não tem taxa em fins de semana (e-004, sábado 18/07) nem fora do intervalo que cobre (01 a 12/07 e 29 a 31/07). A taxa "da data" pode ser a do último dia anterior com taxa, a do próximo dia com taxa, ou só a da data exata, recusando a despesa quando não há.
**Decisão:** vale a taxa da data da despesa; se a data não tem taxa para a moeda, vale a da data anterior mais próxima que tem taxa para essa moeda no arquivo. Não há limite de dias para trás. Sem taxa na data nem antes dela, a despesa é recusada com `moeda_sem_cotacao` (AMB-034); a mensagem cita a data da despesa. Exemplos: e-004 (sábado 18/07) usa a taxa de 17/07, 5,96, e vale R$ 178,80; uma despesa de 31/07 usa a de 28/07; uma de 10/07 é recusada.
**Justificativa:** é a convenção da PTAX, que o próprio arquivo cita: num dia sem publicação, a cotação vigente é a do último dia útil. Usar a do dia seguinte seria usar uma taxa que ainda não existia na data da despesa. Alternativas descartadas: taxa do próximo dia com taxa; só a taxa exata, recusando despesas de fim de semana.
**Regra afetada:** RN-015

### AMB-036 — Arredondamento do valor convertido

**Tipo:** fronteira
**Texto original do RH (v4):** "Uma despesa em EUR é convertida antes de ser comparada ao limite."
**O que não está claro:** valor e taxa têm até duas casas cada, e o produto pode ter até quatro (14,55 × 5,88 = 85,554; 10,75 × 5,42 = 58,265). A spec dizia que tudo é exato ao centavo, sem arredondamento (AMB-026). As leituras eram: arredondar o convertido ao centavo com meio para cima; com meio para o par; truncar; ou manter o valor exato nas contas e arredondar só na saída.
**Decisão:** o valor convertido é arredondado ao centavo uma vez, na conversão, com meio centavo para cima: 58,265 → 58,27; 85,554 → 85,55. Esse valor em reais é o usado em todas as regras (nota, limite, total) e na saída; daí em diante tudo é exato (AMB-026).
**Justificativa:** é o arredondamento comercial comum; arredondar uma vez, na conversão, faz o valor mostrado na saída ser o mesmo usado nas contas. Alternativas descartadas: meio para o par; truncar; manter exato e arredondar só na saída (o valor mostrado diferiria do usado nas contas).
**Regra afetada:** RN-015; AMB-026; §4.3

### AMB-037 — Limiar da nota fiscal com despesa em moeda estrangeira

**Tipo:** unidade de aplicação
**Texto original do RH (v4):** "Os limites da política são sempre em BRL. Uma despesa em EUR é convertida antes de ser comparada ao limite."
**O que não está claro:** o comunicado fala do limite da categoria, não do limiar da nota fiscal (R$ 100,00, também no arquivo de política, com `moeda_base` BRL). O limiar pode ser comparado com o valor convertido (soma da data em reais), com o valor na moeda original (o que exigiria somas por moeda), ou a despesa estrangeira pode ficar fora da regra da nota (nota fiscal seria documento brasileiro).
**Decisão:** o limiar é comparado com o valor convertido. A soma da data (AMB-005) é feita em reais, com os valores convertidos pela RN-015, e a despesa em moeda estrangeira segue a regra da nota como qualquer outra. Exemplo: e-005 (USD 40,00 sem nota, R$ 220,00) sozinha em 20/07 → nota exigida e ausente → `recusado`, R$ 0,00.
**Justificativa:** o arquivo de política está em BRL e o comunicado manda converter antes de comparar com a política; o limiar da nota é um valor da política como o limite. Uma soma única por data, em reais, mantém a AMB-005 como está. Alternativas descartadas: moeda original (somas por moeda, 40 USD não exigiria nota); despesa estrangeira fora da regra da nota.
**Regra afetada:** RN-008, RN-009; AMB-005

### AMB-038 — Despesa em moeda estrangeira na saída

**Tipo:** unidade de aplicação
**Texto original do RH (v4):** "A entrada agora pode trazer um campo `moeda`." / "Uma despesa em EUR é convertida antes de ser comparada ao limite."
**O que não está claro:** a saída mostra cada despesa do grupo com o `valor` como veio, e o `valor_informado` do grupo passa a ser soma em reais; com despesa estrangeira, os dois não batem. Não está dito o que a despesa mostra (moeda, taxa, data da taxa, valor convertido), se só a estrangeira ou todas, nem se o arredondamento da conversão (AMB-036) é informado.
**Decisão:** toda despesa do grupo mostra, nesta ordem: `id`, `descricao`, `valor` (como veio, na moeda da despesa), `moeda` (normalizada; `BRL` quando ausente), `taxa` e `data_taxa` (só quando a moeda não é `BRL`: a taxa como está no arquivo e a data de onde veio, AMB-035), `valor_em_reais` (RN-015) e `tem_nota_fiscal`. `valor_informado` é a soma de `valor_em_reais`. O arredondamento não ganha campo nem texto: `valor` × `taxa` → `valor_em_reais` permite conferir a conta. A justificativa do grupo e `despesas_recusadas` não mudam.
**Justificativa:** saída mais completa e uniforme: toda despesa diz em que moeda veio e quanto valeu em reais, e quem lê confere a conversão e a soma do grupo. Alternativas descartadas: campos só na despesa estrangeira; `valor` substituído pelo valor em reais (perde o original); campo com o produto exato (único monetário com mais de duas casas); texto de arredondamento.
**Regra afetada:** RN-011; §4.3; AMB-023

### AMB-039 — Tabela aplicada na saída

**Tipo:** unidade de aplicação
**Texto original do RH (v4):** "Alguns centros de custo não têm entrada na tabela. Nesse caso, aplica-se a política padrão."
**O que não está claro:** pela RN-014, os limites de um colaborador podem vir da tabela do seu centro de custo, da `padrao` inteira (centro de custo sem entrada na política) ou de uma mistura (centro de custo com entrada, sem a categoria: hospedagem do CC-ADM). A saída repassa o `centro_custo` como veio, mas não dizia se ele foi achado na política nem de onde veio cada limite; um centro de custo digitado errado (§10) caía na `padrao` sem nenhum sinal.
**Decisão:** a saída informa as duas coisas. No topo, `tabela`: o centro de custo da política usado, escrito como no arquivo de política, ou `"padrao"` quando o centro de custo do colaborador não tem entrada. Em cada grupo, `origem_limite`: `"centro_custo"` ou `"padrao"`, conforme de onde veio o limite daquele grupo. Exemplos: CC-SUPORTE-N2 → `"tabela": "padrao"`, grupos `padrao`; CC-ADM com hospedagem → `"tabela": "CC-ADM"`, grupo de hospedagem `padrao`. Não é aviso nem motivo de recusa: o cálculo não muda.
**Justificativa:** o campo do topo mostra de imediato um centro de custo não encontrado (o risco do §10); o do grupo mostra a mistura categoria a categoria, que o do topo não mostra. Alternativas descartadas: não informar; só um dos dois campos.
**Regra afetada:** RN-014; §4.3; §10; AMB-031

### AMB-040 — Vigência da política

**Tipo:** fronteira
**Texto original do RH (v4):** "Vigência imediata, retroativa à competência atual." No arquivo: `"vigencia": "2026-07-01"`.
**O que não está claro:** o que acontece com uma solicitação de competência anterior à vigência da política informada (ex.: competência 2026-06 enviada com atraso): a política vale assim mesmo; a entrada é inválida; é falha de execução; ou só as despesas anteriores à vigência são recusadas.
**Decisão:** a vigência é ignorada. A política informada (AMB-029) vale para qualquer competência e qualquer data de despesa; o campo `vigencia` não é lido nem validado (§4.4).
**Justificativa:** o sistema só tem a política que recebe e não guarda versões anteriores; quem executa escolhe a política certa para a solicitação pelo `--politica`. Alternativas descartadas: entrada inválida; falha de execução; recusa individual de despesa anterior à vigência.
**Regra afetada:** §4.4


---

## 7. Casos de borda

Salvo indicação, período 2026-07-01 a 2026-07-31 (competência 2026-07),
despesas bem formatadas com nota fiscal, política `exemplos/envelope/politica-v4.json`
e colaborador de centro de custo fora da política (tabela `padrao`: alimentação
R$ 60,00, transporte urbano R$ 80,00, hospedagem R$ 250,00; limiar de nota
R$ 100,00). "Grupo" é data + categoria (RN-011).

| # | Caso | Entrada | Comportamento esperado | Regra |
|---|---|---|---|---|
| 1 | Nota fiscal em exatamente R$ 100,00 | só transporte R$ 100,00 sem nota na data | nota não exigida; grupo `parcial`, R$ 80,00 | RN-008, RN-009 |
| 2 | Nota fiscal em R$ 100,01 | só transporte R$ 100,01 sem nota na data | grupo `recusado`, R$ 0,00 | RN-008 |
| 3 | Soma da data cruza categorias | alimentação R$ 50,00 com nota + transporte R$ 60,00 sem nota na mesma data | soma R$ 110,00; os dois grupos `recusado`, R$ 0,00 | RN-008 |
| 4 | Soma da data usa valor informado | alimentação R$ 72,50 + R$ 38,00, ambas sem nota | soma R$ 110,50 (não R$ 60,00); grupo `recusado` | RN-008 |
| 5 | Recusada não entra na soma | almoço R$ 60,00 com nota + coworking R$ 50,00 sem nota | coworking recusado; soma R$ 60,00; almoço `integral` R$ 60,00 | RN-007 |
| 6 | Soma exatamente no limite | alimentação R$ 60,00 | `integral`, R$ 60,00 | RN-009 |
| 7 | Vários itens acima do limite | almoços R$ 40,00 + R$ 30,00 | `parcial`, R$ 60,00; nenhum recusado | RN-009 |
| 8 | Hospedagem de várias diárias | hospedagem R$ 480,00, "2 diarias" | `parcial`, R$ 250,00 | RN-009 |
| 9 | Duas hospedagens na mesma data | R$ 200,00 + R$ 100,00 | um grupo `parcial`, R$ 250,00 | RN-009 |
| 10 | Viagem não amplia limite | hospedagem R$ 200,00 + alimentação R$ 85,00 na data | alimentação R$ 60,00 | RN-010 |
| 11 | Fim de semana | alimentação R$ 47,20 em 2026-07-18 (sábado) | `integral`, R$ 47,20 | RN-013 |
| 12 | Último dia do período | alimentação em 2026-07-31 | aceita pelo período | RN-005 |
| 13 | Sub-período do mês | período 2026-07-01 a 2026-07-15; despesa em 2026-07-20 | recusada `fora_do_periodo` | RN-005 |
| 14 | Período que não bate com a competência | competência 2026-07, início 2026-06-25 | `entrada_invalida`: "período inválido: início 2026-06-25 fora da competência 2026-07" | RN-001 |
| 15 | Início depois do fim | início 2026-07-20, fim 2026-07-10 | `entrada_invalida`: "período inválido: início 2026-07-20 posterior ao fim 2026-07-10" | RN-001 |
| 16 | Vários erros na entrada inteira | sem `colaborador` e sem `periodo` | `entrada_invalida`: "colaborador ausente" (só o primeiro) | RN-001 |
| 17 | Lista de despesas vazia | `despesas: []` | `entrada_invalida`: "nenhuma despesa informada" | RN-001 |
| 18 | Arquivo ilegível | arquivo que não é JSON | `entrada_invalida`: "arquivo de entrada ilegível" | RN-001 |
| 19 | Valor zero | valor 0 | recusada `valor_zero` | RN-002 |
| 20 | Valor negativo (estorno) | valor −45,00 | recusada `valor_negativo`; não abate nada | RN-002 |
| 21 | Mais de duas casas decimais | valor 33,333 | recusada `valor_casas_decimais`, sem arredondar | RN-002 |
| 22 | Valor como texto | valor `"45,00"` | recusada `tipo_invalido` (valor) | RN-002 |
| 23 | Nota fiscal ausente | sem `tem_nota_fiscal` | recusada `campo_ausente`; não se assume "sem nota" | RN-002 |
| 24 | Data inexistente | data 2026-02-30 | recusada `data_invalida`; período não verificado | RN-002, RN-007 |
| 25 | Vários erros na mesma despesa | data 2026-07-32, valor 0, sem `tem_nota_fiscal` | motivos `data_invalida`, `valor_zero`, `campo_ausente`, nessa ordem | RN-002, RN-007 |
| 26 | Id ausente | despesa na posição 3 sem `id` | recusada; `posicao: 3`, `id: null`, `campo_ausente` | RN-002 |
| 27 | Id repetido com conteúdo diferente | nº 2 `d-003` com valor −45,00; nº 5 `d-003` almoço R$ 40,00 | nº 2 `valor_negativo`; nº 5 `id_repetido` | RN-003 |
| 28 | Id repetido com conteúdo igual | duas despesas idênticas com o mesmo `id` | a segunda `id_repetido`, não `duplicata` | RN-003, RN-006 |
| 29 | Duplicata | duas despesas iguais exceto `id` | a primeira segue; a segunda `duplicata de <id>` | RN-006 |
| 30 | Duplicata com caixa diferente na categoria | `alimentacao` / `ALIMENTACAO ` | duplicatas | RN-006 |
| 31 | Duplicata com valor escrito diferente | 45 / 45.00 | duplicatas | RN-006 |
| 32 | Descrição com caixa diferente | `Almoco` / `almoco` | não são duplicatas | RN-006 |
| 33 | Duplicatas com erro de formato | duas iguais com valor −45,00 | ambas só `valor_negativo` | RN-006 |
| 34 | Duplicata fora do período | duas iguais exceto `id`, data 2026-04-15 | primeira `fora_do_periodo`; segunda `fora_do_periodo`, `duplicata` | RN-006, RN-007 |
| 35 | Categoria com acento | `alimentação` | recusada `categoria_nao_reconhecida` | RN-004 |
| 36 | Categoria com espaços e maiúsculas | `" Hospedagem "` | reconhecida como `hospedagem` | RN-004 |
| 37 | Categoria e período errados | `coworking` em 2026-04-15 | motivos `categoria_nao_reconhecida`, `fora_do_periodo` | RN-007 |
| 38 | Campo com valor nulo na despesa | `tem_nota_fiscal: null` | recusada `campo_ausente` (tem_nota_fiscal) | RN-002 |
| 39 | Campo com valor nulo no colaborador | `nome: null` | `entrada_invalida`: "campo 'nome' ausente no colaborador" | RN-001 |
| 40 | Texto só com espaços na despesa | `descricao: "   "` | recusada `campo_vazio` (descricao) | RN-002 |
| 41 | Texto só com espaços no colaborador | `nome: " "` | `entrada_invalida`: "campo 'nome' inválido no colaborador" | RN-001 |
| 42 | Texto só com tabulação e quebra de linha | `fornecedor: "\t\n"` | recusada `campo_vazio` (fornecedor) | RN-002 |
| 43 | Categoria com quebra de linha na ponta | `"alimentacao\n"` | reconhecida como `alimentacao` | RN-004 |
| 44 | Id repetido com caixa ou espaço diferente | nº 1 `d-003`; nº 4 `D-003 ` | nº 4 `id_repetido`, "id repetido: d-003"; na saída, `"id": "D-003 "` | RN-003 |
| 45 | Valor de mil reais ou mais na justificativa | hospedagem R$ 1.480,00 com nota | justificativa "soma R$ 1.480,00 acima do limite de R$ 250,00; reembolsado o limite" | RN-011 |
| 46 | Colaborador com campo ausente e outro inválido | `{"id": 5, "centro_custo": "x"}` | `entrada_invalida`: "campo 'nome' ausente no colaborador" | RN-001 |
| 47 | Data do período que não é texto | `inicio: 20260701` (número) | `entrada_invalida`: "data de início inválida: 20260701" | RN-001 |
| 48 | Zero à direita além da segunda casa | valor `33.330` | recusada `valor_casas_decimais` | RN-002 |
| 49 | Soma exata na fronteira da nota | na mesma data, sem nota e nesta ordem: alimentação R$ 5,12, transporte R$ 71,51, hospedagem R$ 23,37 | soma da data exatamente R$ 100,00; nota não exigida; três grupos `integral` (R$ 5,12, R$ 71,51, R$ 23,37) | RN-008, RN-009 |
| 50 | Valor com expoente | valor `4.5e1` | recusada `tipo_invalido` (valor) | RN-002 |
| 51 | Id repetido e duplicata na mesma despesa | nº 1 `x`, nº 2 `y`, nº 3 `x`, mesmo conteúdo | nº 2 `duplicata`; nº 3 `id_repetido`, `duplicata` ("duplicata de x") | RN-003, RN-006 |
| 52 | Arquivo de entrada inexistente | caminho de entrada que não existe | saída `entrada_invalida`: "arquivo de entrada ilegível"; termina com sucesso | RN-001 |
| 53 | Saída sem onde gravar | sem `--output`, ou caminho não gravável | mensagem de erro no terminal; nenhum arquivo; termina com falha | §4 |
| 54 | Comando fora da interface | `calcular --output resultado.json` (sem `--input`); ou argumento desconhecido; ou sem `calcular`; ou `--politica` sem caminho | erro e forma de uso no terminal; nenhum arquivo, mesmo com `--output`; termina com falha | §4 |
| 55 | Política e câmbio sem argumento | `calcular --input <entrada> --output <saída>`, rodado de uma pasta fora do repositório | lê `exemplos/envelope/politica-v4.json` e `exemplos/envelope/cambio.json` do repositório do sistema | §4, AMB-029 |
| 56 | Política ilegível | `--politica` aponta para arquivo inexistente ou que não é JSON | erro no terminal; nenhum arquivo; termina com falha | §4, AMB-030 |
| 57 | Câmbio inválido sem despesa estrangeira | `--cambio` aponta para arquivo sem `taxas`; todas as despesas em BRL | erro no terminal; nenhum arquivo; termina com falha | §4, AMB-030 |
| 58 | Política inválida e entrada inválida | política com `limite` negativo; entrada sem `colaborador` | erro no terminal pela política; nenhum arquivo (a entrada não chega a ser lida) | §4, AMB-030 |
| 59 | Centro de custo sem a categoria | CC-ADM; hospedagem R$ 300,00 | limite da padrão: `parcial`, R$ 250,00 | RN-014 |
| 60 | Centro de custo com caixa e espaço diferentes | `centro_custo: " cc-comercial "`; alimentação R$ 95,00 | tabela do CC-COMERCIAL: `parcial`, R$ 90,00; na saída, `" cc-comercial "` | RN-014 |
| 61 | Centro de custo fora da política | CC-SUPORTE-N2; alimentação R$ 58,00 | tabela padrão: `integral`, R$ 58,00 | RN-014 |
| 62 | Categoria de outro centro de custo | CC-SUPORTE-N2; `representacao` R$ 190,00 | recusada `categoria_fora_do_centro_de_custo`: "categoria 'representacao' não reembolsável no centro de custo CC-SUPORTE-N2" | RN-004 |
| 63 | Categoria inexistente com categoria extra no centro de custo | CC-COMERCIAL; `coworking` | recusada `categoria_nao_reconhecida`; aceitas: alimentacao, transporte_urbano, hospedagem, representacao | RN-004 |
| 64 | Categoria com limite zero | CC-ENG-PLATAFORMA; hospedagem R$ 480,00 com nota | recusada `categoria_fora_do_centro_de_custo`; sem grupo | RN-004, RN-014 |
| 65 | Limite zero fora da soma da nota | CC-ENG-PLATAFORMA; na mesma data, hospedagem R$ 300,00 com nota e alimentação R$ 50,00 sem nota | hospedagem recusada; soma da data R$ 50,00; nota não exigida; alimentação `integral`, R$ 50,00 | RN-004, RN-008 |
| 66 | Moeda sem taxa no câmbio | e-006: GBP 55,00 em 2026-07-21 | recusada `moeda_sem_cotacao`: "sem taxa de câmbio para GBP em 2026-07-21"; fora das somas | RN-015 |
| 67 | Moeda ausente ou nula | sem `moeda`, ou `moeda: null` | em reais (`BRL`), sem consulta ao câmbio | RN-002, RN-015 |
| 68 | Moeda em minúsculas | `moeda: "eur"` | convertida como EUR | RN-015 |
| 69 | Moeda que não é texto | `moeda: 978` | recusada `tipo_invalido` (moeda) | RN-002 |
| 70 | Despesa estrangeira em fim de semana | e-004: EUR 30,00 em 2026-07-18 (sábado) | taxa de 2026-07-17 (5,96): R$ 178,80 | RN-015 |
| 71 | Despesa estrangeira antes da primeira taxa | USD em 2026-07-10 | recusada `moeda_sem_cotacao`: "sem taxa de câmbio para USD em 2026-07-10" | RN-015 |
| 72 | Conversão com meio centavo | USD 10,75 em 2026-07-13 (taxa 5,42 → 58,265) | R$ 58,27 | RN-015 |
| 73 | Conversão com terceira casa abaixo do meio | EUR 14,55 em 2026-07-15 (taxa 5,88 → 85,554) | R$ 85,55 | RN-015 |
| 74 | Nota com despesa estrangeira | e-005: USD 40,00 sem nota em 2026-07-20 (R$ 220,00), transporte CC-COMERCIAL | soma da data R$ 220,00; nota exigida e ausente; `recusado`, R$ 0,00 | RN-008, RN-015 |
| 75 | Despesa estrangeira na saída | e-004: EUR 30,00 em 2026-07-18 (sábado) | no grupo: `moeda` `EUR`, `taxa` 5.96, `data_taxa` `2026-07-17`, `valor_em_reais` 178.80; `valor_informado` do grupo em reais | RN-011, RN-015 |
| 76 | Despesa em reais na saída | sem `moeda` | no grupo: `moeda` `BRL`, `valor_em_reais` igual a `valor`; sem `taxa` nem `data_taxa` | RN-011 |
| 77 | Tabela na saída, centro de custo fora da política | CC-SUPORTE-N2 | `"tabela": "padrao"`; todos os grupos `"origem_limite": "padrao"` | RN-014 |
| 78 | Tabela mista | CC-ADM; alimentação R$ 40,00 e hospedagem R$ 300,00 em datas diferentes | `"tabela": "CC-ADM"`; alimentação `origem_limite` `centro_custo` (limite R$ 45,00); hospedagem `padrao` (R$ 250,00) | RN-014 |
| 79 | Competência anterior à vigência | competência 2026-06 (período de junho), política com `vigencia` 2026-07-01 | processada normalmente com a política informada | §4.4, AMB-040 |
| 80 | Nome repetido depois de normalizado | política com `"CC-ADM"` e `"cc-adm"` em `centros_custo` | erro no terminal pela política; nenhum arquivo; termina com falha | §4.4, AMB-030 |
| 81 | Data repetida no câmbio | câmbio com `"2026-07-13"` duas vezes em `taxas`, com taxas diferentes | erro no terminal pelo câmbio; nenhum arquivo; termina com falha | §4.4, AMB-030 |

## 8. Ordem de aplicação das regras

As regras são aplicadas nesta ordem. A ordem muda o resultado: por exemplo, a
recusa individual (passos 2–6) vem antes das somas (passos 8–9), então uma
despesa recusada nunca pesa no limite nem na exigência de nota (AMB-015); e a
exigência de nota (passo 8) usa o valor informado em reais, antes do limite (passo 9).

0. **Política e câmbio (§4.4, AMB-030).** Se algum arquivo falhar, erro no terminal, nada é gravado e nada mais é feito.
1. **Entrada inteira (RN-001).** Se falhar, a saída é o erro e nada mais é feito. Com a entrada válida, o centro de custo escolhe a tabela do colaborador (RN-014), usada nos passos 4 e 9.
2. **Formato de cada despesa (RN-002).** Todos os erros de formato da despesa.
3. **Id repetido (RN-003).** Para todas as despesas com `id` válido, com ou sem erro de formato.
4. **Categoria (RN-004).** Normalização e reconhecimento contra a tabela do colaborador (RN-014), para toda despesa com `categoria` texto.
5. **Período (RN-005) e cotação (RN-015).** Para toda despesa com data válida; a cotação, também só com moeda válida.
6. **Duplicatas (RN-006).** Só entre despesas sem erro de formato, com categoria, valor e moeda normalizados, independente dos passos 3 a 5.
7. **Recusa individual (RN-007).** Despesa com qualquer motivo dos passos 2–6 é recusada, com todos os motivos, e sai das somas.
8. **Nota fiscal por data (RN-008).** Com as despesas restantes: soma da data (todas as categorias, valores informados em reais, RN-015); se passar do limiar de nota da política e faltar nota em alguma, todos os grupos da data ficam `recusado`.
9. **Limite por data e categoria (RN-009, RN-010).** Para os grupos não recusados no passo 8, com o limite da tabela do colaborador (RN-014): `integral` ou `parcial`, sem ampliação de viagem; o dia da semana não importa (RN-013).
10. **Saída (RN-011, RN-012).** Justificativas, total e montagem da saída do §4.3.

## 9. Critérios de aceite

O sistema está pronto quando:

- [ ] Executado sem `--politica` e sem `--cambio` com `exemplos/despesas-exemplo.json`, `exemplos/envelope/despesas-envelope.json` e `exemplos/envelope/despesas-envelope-cc-desconhecido.json`, grava saídas iguais às do §4.3 (valores comparados como quantia), com `total_reembolsavel` = 238.10, 1143.26 e 373.76.
- [ ] Cada caso da tabela do §7 produz o comportamento esperado descrito nela.
- [ ] Cada regra RN-001 a RN-015 tem ao menos um teste automatizado que verifica os números do seu **Aceite**.
- [ ] Para qualquer entrada válida, toda despesa aparece exatamente uma vez na saída: num grupo ou em `despesas_recusadas` (RN-012).
- [ ] Para qualquer entrada, o arquivo de saída é sempre gravado: no formato do §4.3 ou, se a entrada for inválida, no do §4.2 (RN-001), e o sistema termina com sucesso; só sem caminho de saída gravável, com comando fora da interface ou com arquivo de política ou de câmbio inválido ele termina com falha, sem arquivo (AMB-028, AMB-030).
- [ ] A mesma entrada produz sempre a mesma saída, inclusive a ordem de grupos, despesas e motivos.
- [ ] Nenhum valor reembolsável de grupo passa do limite da categoria na tabela do colaborador (RN-014) e nenhum é negativo.

## 10. O que fica em aberto

### Riscos da política apontados (decisão de negócio do RH, não deste sistema)

- **Despesas até R$ 100,00 não exigem comprovação.** Como a nota fiscal só é
  obrigatória acima de R$ 100,00 (AMB-004), o sistema aceita o valor informado
  sem prova abaixo disso. Um colaborador pode lançar sempre um valor próximo ao
  limite diário (ex.: R$ 60 em alimentação) sem ter gastado esse valor, e uma
  despesa de exatamente R$ 100,00 sem nota é passível de desconfiança. O sistema
  segue a política como escrita; cabe ao RH avaliar se aceita esse custo em
  troca de não conferir notas pequenas.

### Limitações conhecidas do formato de entrada

- **Hospedagem com várias diárias é sub-reembolsada.** A política limita
  hospedagem "por diária", mas o formato de entrada não informa o número de
  diárias, e esse formato não pode ser alterado. Pela AMB-007, cada despesa de
  hospedagem conta como uma diária. Consequência: uma estadia de várias noites
  dentro do limite por noite é reembolsada a menos (ex.: na tabela `padrao`, 2
  diárias de R$ 240,00, R$ 480,00, recebem R$ 250,00 em vez de R$ 480,00). Isto é uma limitação
  conhecida do sistema; a correção exige que a entrada passe a informar o
  número de diárias.
- **O item 6 da política (limites ampliados em viagem) não é aplicado.** O
  formato de entrada não informa se o colaborador está em viagem. Pela AMB-008,
  o sistema usa sempre os limites normais. Consequência: um colaborador em
  viagem é reembolsado com limites menores que os previstos na política. A
  correção exige que a entrada passe a informar a condição de viagem.
- **Centro de custo escrito errado cai na tabela padrão.** O sistema não
  confere se o centro de custo existe (§3); um centro de custo fora da política
  usa a `padrao` (AMB-031). Maiúsculas e espaços nas pontas não importam, mas um
  erro de digitação (ex.: `CC-COMERCAL`) recebe os limites da `padrao`. A saída
  mostra `"tabela": "padrao"` (AMB-039), mas o sistema não recusa nem alerta.
