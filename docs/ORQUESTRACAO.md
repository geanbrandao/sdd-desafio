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
| ORQ | Sessão orquestradora: configura o fluxo e despacha as sessões do Dia 1 | — | ver `docs/sessions/00-exploracao-e-fluxo.md` (final) | `CLAUDE.md` e este arquivo criados | _pendente_ |
| 01 | Levantar as ambiguidades da política; o usuário decide cada uma | — (pré-tasks) | [P-01](#p-01--ambiguidades-da-política) | _pendente_ | _pendente_ |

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
