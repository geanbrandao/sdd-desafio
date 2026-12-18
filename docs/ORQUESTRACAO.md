# Orquestração das sessões

O trabalho é dividido em sessões do Claude Code. Uma sessão **orquestradora**
planeja e escreve os prompts. As sessões **executoras**, abertas e conduzidas pelo
usuário, recebem prompts curtos que apontam para spec/tasks. O fluxo e as regras
estão em `CLAUDE.md`, na seção "Fluxo de orquestração".

O andamento real vive em `specs/001-motor-reembolso/tasks.md` + `git log`. Esta
tabela registra **o que foi pedido a cada sessão** e o resultado.

## Registro

| Nº | Objetivo | Task(s) | Prompt enviado | Resultado | Commit(s) |
|---|---|---|---|---|---|
| 00 | Exploração do desafio e definição do fluxo (sessão inicial, sem orquestração) | — | — (conversa livre) | Fluxo de orquestração declarada definido | `55d1031` |
| ORQ | Sessão orquestradora: configura o fluxo e despacha as sessões do Dia 1 | — | ver `docs/sessions/00-exploracao-e-fluxo.md` (final) | `CLAUDE.md` e este arquivo criados | `981716c` |
| 01 | Levantar as ambiguidades da política; o usuário decide cada uma | — (pré-tasks) | [P-01](#p-01--ambiguidades-da-política) | 15 ambiguidades decididas (AMB-001..015), 2 itens de fora de escopo no §3, riscos e limitações de entrada no §10. Na conferência, a orquestradora achou 6 pontos de negócio sem decisão, que viraram pauta da 02 | `5df5e9f`..`53ed047` (14 commits `docs(spec)`, 1 `docs:` no `CLAUDE.md`), export `602a24f` |
| 02 | Decidir os pontos pendentes e escrever o restante da spec (§1–§5, §7–§9) | — (pré-tasks) | [P-02](#p-02--spec-completa) | Os 6 pontos pendentes foram decididos: AMB-016..019 e complementos das AMB-005 e 009. Spec completa: RN-001..013, schema de saída com o exemplo inteiro (total 472,10), 37 casos de borda, ordem de aplicação em 10 passos, 7 critérios de aceite. As 14 despesas foram conferidas à mão. A spec v1.0 fica como base: daqui em diante, toda mudança entra no `DECISIONS.md` | `b21e637`..`4a37358` (17 commits `docs(spec)`), export `11f31a0` |
| 03 | Revisão adversarial da spec v1.0 | — (pré-tasks) | [P-03](#p-03--revisão-adversarial-da-spec) | Spec v1.1: 9 decisões novas (AMB-020..028), 8 itens no §3, 16 casos no §7 (38–53) e 2 contradições de redação corrigidas, tudo com entradas D-001..D-015 no `DECISIONS.md`. A orquestradora tinha notado 4 pontos e não os passou no prompt: a sessão achou os 4 sozinha (§3 com resto de template, AMB-028, AMB-027 e a tabela duplicada entre AMB-016 e RN-001). Ficou a data do cabeçalho desatualizada | `1a3953b`..`46a8268` (20 commits `docs(spec)`), export `3722bd7` |
| 04 | Plan + stack e comandos no `CLAUDE.md` | — (pré-tasks) | [P-04](#p-04--plan) | Plan v1.0: Python só com biblioteca padrão, núcleo puro, `Decimal` a partir do texto do número, DT-001..012, mapa RN/§7 → teste, teste de rastreabilidade. Spec: D-016 (comando fora da interface, caso 54). Na conferência, a orquestradora achou um erro: o plan afirma que "`python3` já vem no macOS" e exige 3.10+, mas o `python3` do sistema no macOS é **3.9.6** (`/usr/bin/python3`, conferido nesta máquina). O avaliador que rodar o README num Mac sem Homebrew falha. A correção vai na 05 | `9d3e6d7`..`c4c1d45`, export `538aec8` |
| 05 | Corrige a versão mínima do Python (DT-001) e escreve o `tasks.md` | — (pré-tasks) | [P-05](#p-05--tasks) | Plan 1.1 com Python 3.9+ e suíte rodada com `/usr/bin/python3`. `tasks.md` com T-001..T-022 em 4 fases e matriz de cobertura completa (13 RN, 28 AMB, 54 casos). Casos do §7 ficam dentro da task da regra; `test_rastreabilidade` entra na T-001 com uma lista `PENDENTES` que só encolhe, então a suíte fica verde a cada commit | `d512716`, `12f0274`, export `80ae663` |
| 06 | Implementação, fase 1: fundação | T-001..T-004 | [P-IMPL](#p-impl--implementação-modelo-reutilizado) | 4 tasks, com uma parada para o ok do usuário antes de cada commit. Suíte com 13 testes verde no 3.9.6 e no 3.14. A DT-004 funcionou no 3.9 como o plan descreve. Na conferência, a orquestradora achou uma lacuna: o `test_rastreabilidade` aceita **um** teste por ID, então a RN-001 saiu de `PENDENTES` na T-002 com 6 dos seus ~20 testes de Aceite. O "Aceite" do `tasks.md` não é verificado por nenhum teste. A proposta de correção vai na 07 (passo 0) | `d97d7bc`..`53056b8`, hashes `3e46432`, export `9139ad2` |
| 07 | Implementação: validação | T-023, T-005..T-008 | [P-IMPL](#p-impl--implementação-modelo-reutilizado) + passo 0 | Passo 0 aprovado pelo usuário: T-023 criada, com DT-011 revisado. O novo teste lê o `tasks.md` e exige todo nome do Aceite de task `[x]`, e falha se uma task `[x]` não tiver nomes extraídos, para não ser desligado em silêncio. RN-001 e RN-002 implementadas. Suíte com 68 testes verde no 3.9.6 e no 3.14; conferência do Aceite pelo script da orquestradora: 68/68. A sessão avisou duas leituras sem teste (0.000 → `valor_zero` + `valor_casas_decimais`; -0.00 → só `valor_zero`), as duas derivadas da regra "todos os problemas viram motivos" da RN-002 | `126abdd`..`361fa50`, hashes `2a45e97`, export `b07216d` |
| 08 | Implementação: recusa individual | T-009..T-013 | [P-IMPL](#p-impl--implementação-modelo-reutilizado) | RN-003 a RN-007 implementadas; `politica.py` criado. Suíte com 106 testes verde no 3.9.6 e no 3.14; conferência do Aceite: 106/106. A sessão parou na T-010 porque o "reconhecida como `hospedagem`" do Aceite não aparecia na saída antes dos grupos (T-014). O usuário perguntou sobre a regra e escolheu antecipar a `DespesaValida` do plan §3. A duplicata segue o DT-012 (anterior com mesmo conteúdo e id diferente; cita a primeira do conjunto). A sessão atravessou dois dias (T-009 e T-010 em 15/12, o resto em 16/12) | `f0806f9`..`2b69b6a`, hashes `e4ec31c`, export `7e0b65c` |
| 09 | Implementação: cálculo | T-014..T-016 | [P-IMPL](#p-impl--implementação-modelo-reutilizado) | RN-008 a RN-010 e RN-013 implementadas (`calculo.py`): nota exigida pela soma da data com o valor informado, limite por data e categoria, sem ampliação. Suíte com 137 testes verde no 3.9.6 e no 3.14; conferência do Aceite: 137/137. A sessão mudou o limite para R$ 90,00 de propósito, para provar que os testes da RN-010 falham, e restaurou o arquivo. Também apontou a montagem do teste "d-009 não abate nada" para o usuário conferir. A T-016 foi commitada como `test(T-016)` (só testes, como diz o `tasks.md`), com o ok do usuário | `03496df`..`f369830`, hashes `29e1ba2`, export `c39a453` |
| 10 | Implementação: saída, CLI completa e README | T-017..T-022 | [P-IMPL](#p-impl--implementação-modelo-reutilizado) | Saída (RN-011, RN-012, DT-007), CLI completa com códigos 0/1/2 e `PENDENTES` vazia, README. As 23 tasks estão `[x]`. Suíte com 158 testes verde no 3.9.6 e no 3.14; conferência do Aceite: 160/160 (nomes repetidos entre tasks contam duas vezes). A orquestradora seguiu o README num clone limpo com `/usr/bin/python3` 3.9.6: a saída do exemplo é igual à do §4.3 (comparada valor a valor, total 472.10), a suíte passa e o comando sem `--output` termina com código 2 | `d6aea9b`..`5a19f02`, hashes `698e925`, export `8dfb73f` |
| 11 | Envelope: ambiguidades da v4 e spec 1.2; o usuário decide cada uma | — (pré-tasks da Fase 5) | [P-11](#p-11--envelope-ambiguidades-da-v4-e-spec) | Spec 1.2: 12 ambiguidades novas decididas pelo usuário (AMB-029..040), RN-014 (tabela do colaborador) e RN-015 (conversão), casos 55–79 no §7, item C fora de escopo (§3), 16 entradas no `DECISIONS.md` (D-017..D-032) e `CLAUDE.md` alinhado. O §4.3 tem as três saídas esperadas: exemplo original 238.10 (antes 472.10, o `CC-ENG-PLATAFORMA` não reembolsa hospedagem), envelope 1143.26, centro de custo desconhecido 373.76. A orquestradora recalculou as três à mão e elas batem. Suíte depois da 11: 158 testes, **2 falhas esperadas**: `test_exemplo` (compara com o novo §4.3) e `test_rastreabilidade` (aponta RN-014, RN-015 e os casos 55–79 sem teste). É o DT-011 funcionando: a spec mudou e a suíte apontou o que falta antes de qualquer código | `f582446`..`2ac5e08` (16 commits `docs(spec)`), export `9a6e305` |
| 12 | Envelope: plan e tasks da Fase 5 | — | [P-12](#p-12--envelope-plan-e-tasks-da-fase-5) | Plan 1.2: o DT-006 cai, entram DT-013 a DT-016 (política em estrutura imutável lida de arquivo, leitura e validação dos dois arquivos, caminhos padrão relativos ao pacote, taxa vigente por busca nas datas); DT-011 passa a aceitar a substituição registrada de um teste. Fase 5 com T-024 a T-034. A sessão listou 2 testes que contradizem a 1.2 e 11 que **passam mas testam regra antiga**, cada um com a entrada D; mais ~25 testes do núcleo que só passam porque a entrada-base usa `CC-ENG-PLATAFORMA` com os limites fixos da v3. Correção: levar a entrada-base para um centro de custo fora da política, como manda o cabeçalho do §7 (D-022). Suíte: o usuário escolheu a opção A (IDs novos em `PENDENTES`, 2 testes-alvo com `expectedFailure` até a T-029/T-032), para a suíte seguir verde a cada commit | `25a8d66`, `e2bd4e7`, export `ee03fac` |
| 13 | Implementação da Fase 5: suíte, arquivos e CLI | T-024..T-027 | [P-IMPL](#p-impl--implementação-modelo-reutilizado) (prefixo do `tasks.md`) | Suíte preparada (entrada-base fora da política, IDs novos em `PENDENTES`, 2 testes-alvo), política e câmbio lidos e validados, CLI com `--politica`/`--cambio`. O usuário pediu os testes antes e depois da troca da entrada-base: nenhum teste antigo mudou de resultado. O efeito real só aparece na T-028, quando o código passa a ler a tabela. Duas lacunas de spec achadas no meio da implementação e decididas pelo usuário, na ordem spec → plan → tasks → código: nome repetido depois de normalizado na política ou no câmbio (D-033, spec 1.3, caso 80) e data repetida no câmbio (D-034, spec 1.4, caso 81), ambos tratados como arquivo fora do formato. Suíte com 191 testes verde no 3.9.6 e no 3.14 (2 falhas esperadas); conferência do Aceite: 195/196, e o nome que falta é o `test_rn012_..._472_10`, substituído de propósito pela T-024 | `e11f34d`..`d836ce4`, hashes `3ae6424`, export `951820c` |
| 14 | Implementação da Fase 5: regras | T-028..T-031 | [P-14](#p-14--fase-5-regras) | RN-014 (tabela do colaborador), categoria por centro de custo e limite zero, campo `moeda` e conversão (RN-015). A comparação obrigatória da T-028 foi feita em duas rodadas: (1) a suíte do commit anterior × a da T-028, sem nenhum teste comum mudando de resultado; (2) os arquivos de teste antigos contra o código novo, com 4 mudanças, todas previstas em "Muda"/"Substitui" (D-019, D-022, D-028), e ~180 testes antigos passando, inclusive os 4 substituídos. A política padrão reproduz a v3. Suíte com 242 testes verde no 3.9.6 e no 3.14 (1 falha esperada: `test_exemplo` até a T-032); conferência do Aceite: 254/259, e os 5 nomes que faltam são os substituídos de propósito (T-024, T-028) | `456f721`..`07a14aa`, hashes `70c2887`, export `d47219f` |
| 15 | Implementação da Fase 5: saída, exemplos e README | T-032..T-034 | [P-15](#p-15--fase-5-saída-exemplos-e-readme) | Saída com moeda, taxa, data da taxa e valor em reais; os três exemplos do §4.3 em teste; README da v4. As 34 tasks estão `[x]`. Suíte toda verde, sem falhas esperadas, no 3.9.6 e no 3.14; conferência do Aceite: 273/278, e os 5 que faltam são os substituídos. A orquestradora seguiu o README num clone limpo com `/usr/bin/python3` 3.9.6, a partir da raiz: os três exemplos gravam saídas iguais às do §4.3, valor a valor (238.10, 1143.26, 373.76), e `--politica` com arquivo inexistente termina com código 1 | `2fe1167`..`ee3ea05`, hashes `eef31fe`, export `4a87f8f` |
| 16 | Export desta sessão orquestradora (parcial, até o prompt do relatório) | — | — | — | _pendente_ |
| 17 | Relatório | — | [P-17](#p-17--relatório) | _pendente_ | _pendente_ |

## Envelope — Dia 2

Chegou depois da sessão 10, com o sistema base pronto (23 tasks `[x]`, 158 testes).
Fonte: `exemplos/envelope/00-ENVELOPE-LACRADO.md` e quatro arquivos de dados na
mesma pasta.

**Linha de base para medir a absorção:** `cb1d094`. No fim, o relatório usa
`git diff cb1d094 HEAD --stat`, contando separadamente spec/DECISIONS, tasks,
código e testes.

**O que a v4 toca na spec, levantado pela orquestradora sem decidir nada:**

| Item da v4 | Regras e decisões atuais afetadas |
|---|---|
| A. Limites por centro de custo, lidos de arquivo externo | RN-004 (categorias aceitas), RN-009 (limites), RN-008 (limiar de nota está no arquivo), §4 (interface fixa: de onde vem o arquivo?), RN-001 (arquivo de política ausente ou inválido), §3 (fora de escopo), plan DT-006 (política em constantes) |
| A. `CC-ENG-PLATAFORMA` sem hospedagem | **o exemplo original é `CC-ENG-PLATAFORMA`**: a saída do §4.3 muda (alimentação passa a 75, d-010 deixa de reembolsar) e o caso 8 e outros casos do §7 também mudam |
| A. Categoria nova `representacao` só no `CC-COMERCIAL` | RN-004, AMB-013 (mensagem com categorias aceitas) |
| A. Centro de custo sem entrada → "política padrão" | o padrão vem do arquivo ou é a v3? E um centro de custo com entrada que não lista uma categoria (`CC-ADM` sem hospedagem)? |
| A. O arquivo traz `vigencia`, `periodicidade` e `acrescimo_em_viagem_percentual` | AMB-008/RN-010 (viagem nunca aplicada) e AMB-007 (diária) |
| B. Campo `moeda` opcional (ISO 4217), BRL quando ausente | RN-002 (formato), AMB-018 (campos), RN-006/AMB-011 (moeda entra na duplicata?), §4.1 e §4.3 |
| B. Taxa da data da despesa | data sem cotação (fim de semana: e-004 em 18/07), moeda sem cotação (GBP em e-006), arquivo de câmbio ausente |
| B. Conversão antes do limite | AMB-026 (hoje: sem arredondamento; valor × taxa gera 4 casas), RN-008 (limiar de nota em BRL convertido?), AMB-023 (mensagens) |
| C. (Opcional) Pendência acima de R$ 500 | AMB-003: o reembolso é por grupo, não por item. Fazer ou não fazer C é decisão do usuário |


**Medição da absorção** (`git diff cb1d094 4a87f8f`; 50 commits, de 17/12 13:53 a 18/12 13:12):

| Área | Arquivos | Linhas |
|---|---|---|
| `spec.md` | 1 | +556 / −114 |
| `DECISIONS.md` (D-017..D-034) | 1 | +504 |
| `plan.md` | 1 | +402 / −174 |
| `tasks.md` (T-024..T-034) | 1 | +338 / −31 |
| Código (`reembolso/`) | 12 (10 alterados, 2 novos: `cambio.py`, `numeros.py`) | +605 / −80 |
| Testes (`tests/`) | 20 | +1773 / −141 |
| `README.md` e `CLAUDE.md` | 2 | +54 / −21 |
| Arquivos do envelope (`exemplos/envelope/`) | 5 | +285 |

Pelos exports, todas as mudanças de spec, plan, tasks, código e testes foram feitas pelas sessões 11 a 15. O usuário deve confirmar no relatório se tocou algum arquivo à mão. As intervenções dele foram as decisões (AMB-029..040, D-033, D-034, item C, a opção A da suíte) e as conferências pedidas (antes e depois da entrada-base e da T-028).

**Sequência planejada:**

| Sessão | Objetivo | Commits |
|---|---|---|
| 11 | Ambiguidades da v4 decididas pelo usuário; spec 1.2 coerente (inclusive o §4.3 e o §7 refeitos); entradas no `DECISIONS.md` | `docs(spec)` |
| 12 | Plan (política e câmbio externos, conversão) e tasks novas da Fase 5 a partir de T-024 | `docs(plan)`, `docs(tasks)` |
| 13+ | Implementação das tasks da Fase 5 | `feat(T-0NN)` |
| depois | Relatório | `docs:` |

## Sequência planejada — Dia 1

Ainda não existem tasks: as sessões de 01 a 05 produzem a spec, o plan e as tasks.
A partir da 06, cada sessão executa um bloco de tasks do `tasks.md`.

| Nº | Objetivo | Saída esperada | Commit |
|---|---|---|---|
| 01 | Levantamento das ambiguidades: o usuário decide cada uma | `spec.md` §6 (AMB-NNN) e §10 | `docs(spec):` |
| 02 | Spec completa a partir das AMB decididas: escopo, entrada e saída, RN-NNN, casos de borda, ordem de aplicação, critérios de aceite | `spec.md` §1–§9 | `docs(spec):` |
| 03 | Revisão adversarial da spec por uma sessão que não participou dela: processa `despesas-exemplo.json` à mão usando só a spec e aponta onde não deu para decidir | Lacunas → correção da spec + `DECISIONS.md` | `docs(spec):` |
| 04 | Plan: stack (escolhida pelo usuário), arquitetura, aritmética monetária, representação da política, estratégia de testes. Preenche a stack e os comandos no `CLAUDE.md` | `plan.md`, `CLAUDE.md` | `docs(plan):` |
| 05 | Tasks T-001..T-0NN, cada uma com RN/AMB atendidas e critério de aceite, mais a matriz de cobertura | `tasks.md` | `docs(tasks):` |
| 06–10 | Implementação, em 5 sessões (ver [Sequência de implementação](#sequência-de-implementação), revista depois da 05) | código + testes, `[x]` no `tasks.md`; o exemplo roda pelo README | `feat(T-0NN):` |

O gate entre as fases: a sessão seguinte só é despachada depois que a anterior foi
commitada e exportada. A orquestradora confere `tasks.md` + `git log` antes de propor
a próxima.

## Evidências para o relatório

Índice que a orquestradora montou nas conferências. São ponteiros, não texto
pronto: o relatório confere cada um no arquivo citado antes de usar.

**Delegação**
- Fluxo: sessão orquestradora + 15 sessões executoras com prompts curtos (este
  arquivo, seção Prompts). Nenhum subagente nem workflow; as executoras foram
  abertas pelo usuário. Exports em `docs/sessions/00` a `15`.
- O usuário propôs, na sessão 00, um arquivo de controle não versionado para
  "parecer" que as sessões eram independentes. A orquestração foi declarada
  aqui no lugar disso (`00-exploracao-e-fluxo.md`, trecho final).
- Decisões que ficaram com o usuário: todas as AMB (001..040), D-033, D-034, a
  opção A da suíte (sessão 12) e o item C fora de escopo.

**Descrição (candidatas a "versão 1 → versão final")**
- AMB-009 (período): `963a2eb` (justificativa falava em "mês todo") →
  `6023e0a` (pontas inclusivas) → `b21e637` (início e fim dentro da
  competência, tabela de casos). A contradição foi apontada pela orquestradora
  depois da sessão 01.
- AMB-014 → AMB-026 (casas decimais): `4583b7f` (contadas pelo valor) →
  `10f687a` (contadas como escritas, 33.330 recusado), achada na revisão
  adversarial (sessão 03).

**Discernimento (erros do agente, com onde estão)**
1. Plan dizia que "`python3` já vem no macOS" e exigia 3.10+, mas o
   `/usr/bin/python3` é 3.9.6. Export `04-plan.md` (linhas ~170 e ~462).
   Pego pela orquestradora, que conferiu a versão na máquina. Correção
   `d512716`.
2. Exemplos numéricos errados para provar que a conta aproximada falha em
   R$ 100,00: o primeiro não quebrava nada e o segundo só quebrava uma forma
   rara. `DECISIONS.md` D-010; export `03-revisao-spec.md`.
3. Regra não decidida entrou na spec ("id comparado exatamente como veio") e
   foi corrigida depois. `DECISIONS.md` D-004; export `03-revisao-spec.md`.
4. `test_rastreabilidade` aceitava um teste por RN: a RN-001 saiu de
   `PENDENTES` com 6 dos ~20 testes do Aceite. Achado pela orquestradora depois
   da sessão 06; corrigido com a T-023 (`126abdd`..`6694732`).
5. Da própria orquestradora: contou "14/14" quando eram 13/13 (conversa da
   orquestração, depois da 06); e rodou o README da pasta errada na
   conferência final.

**Diligência**
- Perguntas e conferências pedidas pelo usuário: sessão 08, linhas ~373–404
  (T-010, normalização da categoria); sessão 13, linha ~399 (testes antes e
  depois da troca da entrada-base) e linhas ~920–933 e ~1916 (D-033, D-034);
  sessão 14, comparação obrigatória da T-028 (linhas ~828–870).
- Feito pelo agente e conferido pelo usuário: testes forçados a falhar
  (sessão 09, limite a R$ 90 para a RN-010); conferência à mão das saídas
  (sessões 02 e 11).
- Feito pela orquestradora: suíte rodada no 3.9.6 e no 3.14 a cada
  conferência, script de conferência do Aceite, README seguido em clone limpo
  (depois das sessões 10 e 15), três saídas recalculadas à mão (depois da 11).
- Ponto honesto: na maioria das paradas a resposta foi "ok"/"pode commitar"
  (sessões 06, 07, 10). O relatório diz o que de fato era conferido nelas.

**Envelope**
- Medição: seção "Envelope — Dia 2" acima (linha de base `cb1d094`).
- Absorvido de graça: núcleo puro e um módulo por passo do §8 (DT-005); o
  `test_rastreabilidade` e o `test_exemplo` apontaram o que faltava assim que a
  spec mudou (sessão 11); a política padrão reproduz a v3 (comparação da
  T-028).
- Resistiu: o DT-006 (política em constantes) caiu; a entrada-base dos testes
  usava `CC-ENG-PLATAFORMA` (~25 testes); o exemplo do §4.3 passou de 472.10 a
  238.10; 5 testes substituídos com a sua entrada D.
- Lacunas achadas durante o código, que entraram pela spec: D-033 e D-034.
- Hora de chegada do envelope: o usuário informa (o commit dos arquivos é de
  17/12 13:53).

## Prompts

### P-01 — Ambiguidades da política

```
Leia CLAUDE.md, DESAFIO.md (seção "A política de reembolso"), RUBRICA.md (critério 1)
e exemplos/despesas-exemplo.json. Não leia docs/sessions/.

Objetivo: levantar as ambiguidades da política. Você levanta e redige; quem decide sou eu.

1. Percorra o JSON de exemplo item por item contra a política e liste todas as
   ambiguidades que encontrar, classificadas pelos três tipos da rubrica. Para cada
   uma, dê as leituras possíveis e o efeito de cada leitura nos itens do exemplo.
2. Me apresente as ambiguidades em blocos pequenos para eu decidir. Não sugira uma
   resposta como padrão; se eu pedir sua opinião, dê.
3. Registre cada decisão em specs/001-motor-reembolso/spec.md §6, no formato AMB-NNN
   do template. Use a justificativa que eu der, sem inventar outra. O que eu não
   decidir vai para o §10 com a decisão provisória marcada como tal. Não escreva
   ainda as RN nem as outras seções.
4. Commit: docs(spec): registra ambiguidades da política e decisões.
5. Me lembre de rodar /export docs/sessions/01-ambiguidades.md e de fazer o commit
   docs(sessions).
```

### P-02 — Spec completa

```
Leia CLAUDE.md, DESAFIO.md, RUBRICA.md (critério 1), exemplos/despesas-exemplo.json
e specs/001-motor-reembolso/spec.md. Não leia docs/sessions/.

Objetivo: completar a spec a partir das AMB já decididas no §6. Você redige; quem
decide sou eu.

1. Antes de redigir, me traga para decidir os pontos abaixo, que ficaram sem decisão
   na sessão anterior. Registre cada decisão como uma nova AMB ou como um complemento
   de uma AMB existente:
   a. AMB-009: o período válido é dado por inicio/fim ou pela competencia? E se os
      dois não baterem?
   b. Valor igual a zero.
   c. Quais campos são obrigatórios e o que conta como formato inválido (data
      inválida, nota fiscal ausente, id ausente ou repetido). Erro na entrada como
      um todo (arquivo ilegível, sem período, sem lista de despesas): o que o
      sistema faz?
   d. Mais de um motivo de recusa na mesma despesa (ex.: duplicata de uma despesa
      fora do período, ou duplicata com valor negativo): qual motivo a saída mostra,
      ou se mostra todos? A comparação de duplicatas é feita antes ou depois da
      normalização da categoria (AMB-013)?
   e. AMB-005: a soma da data usa os valores informados (antes do teto)? Deixe isso
      explícito.
2. Depois, redija §1, §2, §4 (entrada, schema de saída e um exemplo de saída
   coerente com a AMB-003), §5 (RN-NNN, cada uma com origem e aceite numérico),
   §7, §8 (ordem de aplicação), §9 e a data no cabeçalho. Troque "RN a definir" nas
   AMB pela RN correspondente. Se ao redigir surgir uma decisão nova, pare e me pergunte.
3. Confira à mão: as 14 despesas do exemplo processadas pela spec dão a saída do §4
   ou de um caso no §7. Liste o resultado esperado de cada uma.
4. Um commit docs(spec) por bloco coerente. Me lembre do /export
   docs/sessions/02-spec-completa.md e do commit docs(sessions).
```

### P-03 — Revisão adversarial da spec

```
Leia CLAUDE.md, DESAFIO.md (seção "A política de reembolso"), RUBRICA.md
(critério 1), exemplos/despesas-exemplo.json e specs/001-motor-reembolso/spec.md.
Não leia docs/sessions/ nem docs/ORQUESTRACAO.md.

Papel: você é um desenvolvedor que nunca viu o projeto e vai implementar só com a
spec. Seu trabalho é achar onde ela não basta. Não corrija nada ainda.

1. Procure e liste, citando seção/ID:
   - entradas para as quais duas pessoas lendo a spec dariam saídas diferentes;
   - contradições entre AMB, RN, §4, §7 e §8;
   - casos de dados plausíveis que nenhuma regra cobre;
   - solução técnica vazada (linguagem, biblioteca, estrutura) e resto de template;
   - lacunas no §3 (fora de escopo).
   Para cada achado: o trecho, o problema, um exemplo concreto de entrada e as
   leituras possíveis. Classifique como bloqueante (muda a saída) ou cosmético.
2. Me apresente os achados em blocos. Os de negócio, quem decide sou eu; os
   cosméticos você corrige se eu aprovar.
3. A spec v1.0 é a base: toda mudança de regra ganha uma entrada em
   specs/001-motor-reembolso/DECISIONS.md (gatilho: revisão adversarial) e a
   versão sobe para 1.1. Apague as entradas de exemplo do template no DECISIONS.md.
4. Commits docs(spec) por decisão ou bloco. Me lembre do /export
   docs/sessions/03-revisao-spec.md e do commit docs(sessions).
```

### P-04 — Plan

```
Leia CLAUDE.md, RUBRICA.md (critérios 2 e 5), specs/001-motor-reembolso/spec.md,
DECISIONS.md e plan.md (template). Não leia docs/sessions/ nem docs/ORQUESTRACAO.md.

Objetivo: escrever o plan.md. Não escreva código.

1. A stack é decisão minha. Me apresente 2 ou 3 opções, pesando o que a spec exige
   de técnico: valores exatos ao centavo (AMB-026), casas decimais contadas como
   escritas no arquivo, inclusive 33.330 (AMB-026), recusa de número com expoente,
   código de término (AMB-028), testes simples de rodar e um README que rode sem
   ajuste manual. Para cada opção, diga como ela resolve a leitura do número como
   foi escrito.
2. Com a stack decidida, preencha o plan.md seguindo o template: arquitetura com o
   núcleo de regras separado de I/O, modelo de dados, onde vivem os limites da
   política, decisões técnicas DT-NNN com a alternativa descartada e estratégia de
   testes. Nos testes, mostre como cada RN e cada caso do §7 vira um teste com nome
   rastreável.
3. O plan não cria regra de negócio. Se precisar de uma que não está na spec, pare
   e me diga: é bug de spec e vai para o DECISIONS.md antes.
4. Preencha no CLAUDE.md: stack, comandos, convenções de código, representação
   monetária e "fora de escopo" (apontando para o §3 da spec).
5. Commits docs(plan). Me lembre do /export docs/sessions/04-plan.md e do commit
   docs(sessions).
```

### P-05 — Tasks

```
Leia CLAUDE.md, RUBRICA.md (critério 2), specs/001-motor-reembolso/spec.md,
DECISIONS.md, plan.md e tasks.md (template). Não leia docs/sessions/ nem
docs/ORQUESTRACAO.md. Não escreva código.

0. Correção do plan: o plan diz que python3 vem no macOS e exige 3.10+, mas o
   /usr/bin/python3 do macOS é 3.9.6. Me proponha baixar o mínimo para 3.9 e diga
   o que isso muda no plan (sintaxe evitada, etc.). Se eu aprovar, atualize
   DT-001, §7 do plan e o CLAUDE.md, com um commit docs(plan).
1. Escreva o tasks.md no formato do template: T-001..T-0NN, cada uma do tamanho
   de um commit, com "Atende" (RN, AMB e casos do §7) e "Aceite" (os testes do
   plan §6 que precisam passar). Fases na ordem do plan: fundação (leitura, modelo,
   CLI mínima), regras na ordem do §8, saída, CLI completa, README.
2. Toda RN, toda AMB e todo caso do §7 aparecem em alguma task. Preencha a matriz
   de Cobertura (regra → task → teste). Deixe a Fase 5 (envelope) vazia.
3. A suíte precisa ficar verde a cada commit: diga em que task entra o
   test_rastreabilidade (DT-011) e como ele não deixa a suíte vermelha antes do fim.
4. Se a ordem ou o tamanho de alguma task depender de uma regra que não está na
   spec, pare e me diga.
5. Commit docs(tasks). Me lembre do /export docs/sessions/05-tasks.md e do commit
   docs(sessions).
```

### Sequência de implementação

Ela segue as fases do `tasks.md`, com cerca de 4 tasks por sessão para o contexto
não ficar grande demais:

| Sessão | Tasks | Bloco | Export |
|---|---|---|---|
| 06 | T-001..T-004 | Fundação: rastreabilidade, leitura, motor, CLI mínima | `06-impl-fundacao.md` |
| 07 | T-005..T-008 | RN-001 (entrada inteira) e RN-002 (formato da despesa) | `07-impl-validacao.md` |
| 08 | T-009..T-013 | RN-003..RN-007 (recusa individual) | `08-impl-recusa-individual.md` |
| 09 | T-014..T-016 | RN-008..RN-010 e RN-013 (cálculo) | `09-impl-calculo.md` |
| 10 | T-017..T-022 | Saída, exemplo do §4.3, CLI completa, README | `10-impl-saida-cli-readme.md` |
| 13 | T-024..T-027 | Fase 5: suíte preparada, arquivos de política e câmbio, CLI | `13-impl-envelope-arquivos-cli.md` |
| 14 | T-028..T-031 | Fase 5: tabela do colaborador, categoria, moeda, conversão | `14-impl-envelope-regras.md` |
| 15 | T-032..T-034 | Fase 5: saída, três exemplos, README da v4 | `15-impl-envelope-saida-readme.md` |

### P-11 — Envelope: ambiguidades da v4 e spec

```
Leia CLAUDE.md, exemplos/envelope/ (os cinco arquivos), specs/001-motor-reembolso/
spec.md e DECISIONS.md. Não leia docs/sessions/ nem docs/ORQUESTRACAO.md. Não
escreva código, plan nem tasks.

Objetivo: absorver a política v4 na spec. Você levanta e redige; quem decide sou eu.

1. Cruze o comunicado e os quatro JSON com a spec e liste, citando IDs: o que a
   v4 invalida em RN, AMB, §3, §4, §7, §8 e §9; e as ambiguidades novas, nos três
   tipos da rubrica, com as leituras possíveis e o efeito de cada uma nos itens
   dos dois arquivos de despesas e no exemplo original.
2. Me traga as decisões em blocos pequenos. Inclua a decisão de fazer ou não o
   item C. Não sugira resposta padrão; se eu pedir opinião, dê.
3. Atualize a spec para 1.2. Toda mudança ganha entrada no DECISIONS.md (gatilho:
   envelope v4), com o que invalidou e as tasks afetadas. O §4.3 e o §7 precisam
   ficar coerentes com a v4, e a saída esperada dos dois arquivos de despesas do
   envelope precisa estar na spec.
4. Confira à mão as despesas dos três arquivos de exemplo contra a spec 1.2.
5. Commits docs(spec) por decisão ou bloco. Me lembre do /export
   docs/sessions/11-envelope-spec.md e do commit docs(sessions).
```

### P-12 — Envelope: plan e tasks da Fase 5

```
Leia CLAUDE.md, specs/001-motor-reembolso/spec.md (1.2), DECISIONS.md (D-017 a
D-032), plan.md e tasks.md, e exemplos/envelope/. Não leia docs/sessions/ nem
docs/ORQUESTRACAO.md. Não escreva código de produção.

Objetivo: levar a spec 1.2 para o plan e criar as tasks da Fase 5.

1. Atualize o plan (versão nova, "baseado na spec 1.2"): o que muda em
   arquitetura, modelo de dados, representação da política (o DT-006 cai),
   leitura dos arquivos de política e câmbio, conversão e arredondamento, CLI e
   testes. Toda DT nova ou alterada traz a alternativa descartada. O plan não cria
   regra: se faltar uma, pare e me diga.
2. Liste os testes existentes que contradizem a spec 1.2, cada um com a entrada D
   que o invalidou. Hoje a suíte tem 2 falhas esperadas (test_exemplo e
   test_rastreabilidade); diga também quais testes passam mas testam regra antiga.
3. Crie as tasks da Fase 5 a partir de T-024, no formato das demais, sem renumerar
   nem desmarcar as antigas: cada task com "Atende" (RN, AMB, casos, D-NNN) e
   "Aceite". Teste antigo que muda entra na task da regra que muda. Atualize a
   matriz de Cobertura.
4. Proponha como a suíte fica a partir da primeira task da Fase 5 (IDs novos em
   PENDENTES, o test_exemplo até o código chegar) e quando volta a ficar verde.
   Decisão minha.
5. Commits docs(plan) e docs(tasks). Me lembre do /export
   docs/sessions/12-envelope-plan-tasks.md e do commit docs(sessions).
```

### P-14 — Fase 5: regras

```
Leia CLAUDE.md, specs/001-motor-reembolso/tasks.md e plan.md, e as seções da spec
citadas em "Atende" das tasks T-028 a T-031. Não leia docs/sessions/ nem
docs/ORQUESTRACAO.md.

Objetivo: implementar as tasks T-028 a T-031, uma por vez, na ordem.

Para cada task:
1. Escreva primeiro os testes do "Aceite", com os nomes exatos, a partir da spec
   (os números do Aceite das RN e do §7), não a partir do código. Aplique os itens
   "Muda" e "Substitui" da task.
2. Implemente o mínimo para passar. Tire os IDs da task de PENDENTES e o
   expectedFailure que a task indicar.
3. Rode /usr/bin/python3 -m unittest. A suíte inteira precisa estar verde (as
   expected failures previstas no tasks.md são permitidas).
4. Pare e me mostre: testes criados ou mudados, resultado da suíte e arquivos
   tocados. Só commite com meu ok, com o prefixo que o tasks.md indica para a
   task, junto com o [x] dela.

Comparação obrigatória na T-028 (é quando o código passa a ler a tabela do
colaborador): antes do commit, rode a suíte no commit anterior e na T-028 e me
mostre, teste a teste, os que mudaram de resultado. Para cada teste antigo que
mudou, diga se a mudança está prevista em algum item "Muda" ou "Substitui" da
task. Mudança não prevista: pare, porque a política padrão não está
reproduzindo a v3 nesse ponto.

Se um teste do Aceite contradiz a spec, se a spec não basta para decidir um
comportamento ou se o plan não funciona como descrito, pare e me diga antes de
escolher. Regra nova é bug de spec e vai para o DECISIONS.md primeiro.

No fim: um commit docs(tasks) preenchendo os hashes das tasks da sessão. Me lembre
do /export docs/sessions/14-impl-envelope-regras.md e do commit docs(sessions).
```

### P-15 — Fase 5: saída, exemplos e README

```
Leia CLAUDE.md, specs/001-motor-reembolso/tasks.md e plan.md, e as seções da spec
citadas em "Atende" das tasks T-032 a T-034. Não leia docs/sessions/ nem
docs/ORQUESTRACAO.md.

Objetivo: implementar as tasks T-032 a T-034, uma por vez, na ordem.

Para cada task:
1. Escreva primeiro os testes do "Aceite", com os nomes exatos, a partir da spec
   (os números do Aceite das RN e do §7), não a partir do código. Aplique os itens
   "Muda" e "Substitui" da task.
2. Implemente o mínimo para passar. Tire os IDs da task de PENDENTES e o
   expectedFailure que a task indicar.
3. Rode /usr/bin/python3 -m unittest. A suíte inteira precisa estar verde.
4. Pare e me mostre: testes criados ou mudados, resultado da suíte e arquivos
   tocados. Só commite com meu ok, com o prefixo que o tasks.md indica para a
   task, junto com o [x] dela.

Ao fim da T-033, rode o comando do README para os três arquivos de despesas do
§4.3 e me mostre o total de cada um ao lado do total da spec.

Se um teste do Aceite contradiz a spec, se a spec não basta para decidir um
comportamento ou se o plan não funciona como descrito, pare e me diga antes de
escolher. Regra nova é bug de spec e vai para o DECISIONS.md primeiro.

No fim: um commit docs(tasks) preenchendo os hashes das tasks da sessão. Me lembre
do /export docs/sessions/15-impl-envelope-saida-readme.md e do commit
docs(sessions).
```

### P-17 — Relatório

```
Leia DESAFIO.md (seção "O relatório"), RUBRICA.md (critério 4), docs/RELATORIO.md
(template), docs/ORQUESTRACAO.md (em especial "Evidências para o relatório" e
"Envelope — Dia 2") e, conforme precisar, docs/sessions/, specs/ e o git log.

Objetivo: escrever o docs/RELATORIO.md. Você redige com evidência; o conteúdo é meu.

1. Antes de escrever cada bloco, confira no arquivo, commit ou linha de export
   cada evidência que vai usar. Se um ponteiro do índice estiver errado, me diga.
2. Escreva um bloco por vez (Delegação, Descrição, Discernimento, Diligência,
   Envelope, Fechamento) e pare em cada um para eu revisar. Na Descrição, me
   deixe escolher a ambiguidade.
3. Não escreva por mim o que só eu sei: o que eu conferia nas paradas, se toquei
   algum arquivo à mão, a hora em que o envelope chegou, o que me deixou
   desconfortável, o que eu faria diferente. Pergunte.
4. Nada de "correu tudo bem". Cite hash, arquivo e linha de export.
5. Um commit docs(relatorio) por bloco aprovado. Me lembre do /export
   docs/sessions/17-relatorio.md e do commit docs(sessions).
```

### P-IMPL — Implementação (modelo reutilizado)

Troque `<TAREFAS>` e `<NN-arquivo>` a cada sessão.

```
Leia CLAUDE.md, specs/001-motor-reembolso/tasks.md e plan.md, e as seções da spec
citadas em "Atende" das tasks <TAREFAS>. Não leia docs/sessions/ nem
docs/ORQUESTRACAO.md.

Objetivo: implementar as tasks <TAREFAS>, uma por vez, na ordem.

Para cada task:
1. Escreva primeiro os testes do "Aceite", com os nomes exatos, a partir da spec
   (os números do Aceite das RN e do §7), não a partir do código.
2. Implemente o mínimo para passar. Tire os IDs da task de PENDENTES.
3. Rode /usr/bin/python3 -m unittest. A suíte inteira precisa estar verde.
4. Pare e me mostre: testes criados, resultado da suíte e arquivos tocados. Só
   commite com meu ok: um commit feat(T-NNN) com código, testes e o [x] da task.

Se um teste do Aceite contradiz a spec, se a spec não basta para decidir um
comportamento ou se o plan não funciona como descrito, pare e me diga antes de
escolher. Regra nova é bug de spec e vai para o DECISIONS.md primeiro.

No fim: um commit docs(tasks) preenchendo os hashes das tasks da sessão. Me lembre
do /export docs/sessions/<NN-arquivo>.md e do commit docs(sessions).
```

**Passo 0 da sessão 07** (vai antes do P-IMPL):

```
0. Antes das tasks: o test_rastreabilidade (DT-011) só exige um teste por RN, então
   a RN-001 já saiu de PENDENTES com a maior parte do seu Aceite sem teste. Me
   proponha um teste que leia o tasks.md e falhe se uma task marcada [x] tiver um
   nome do "Aceite" sem teste correspondente em tests/. Diga o que muda no plan
   (DT-011) e no tasks.md. Se eu aprovar: docs(plan) no DT-011, docs(tasks)
   criando a T-023 (a numeração continua, sem renumerar) e feat(T-023) com o
   teste e a suíte verde. Tudo antes da T-005.
```
