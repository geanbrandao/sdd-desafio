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
| 05 | Corrige a versão mínima do Python (DT-001) e escreve o `tasks.md` | — (pré-tasks) | [P-05](#p-05--tasks) | _pendente_ | _pendente_ |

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
| 06 | Implementação, fase 1 (fundação: leitura da entrada, modelo, esqueleto da CLI) | código + testes, `[x]` no `tasks.md` | `feat(T-0NN):` / `test(T-0NN):` |
| 07 | Implementação, fase 2 (regras de negócio) | idem | idem |
| 08 | Implementação, fases 3 e 4 (casos de borda, saída e CLI) e README do projeto | idem; o exemplo roda pelo README | idem |

O gate entre as fases: a sessão seguinte só é despachada depois que a anterior foi
commitada e exportada. A orquestradora confere `tasks.md` + `git log` antes de propor
a próxima.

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
