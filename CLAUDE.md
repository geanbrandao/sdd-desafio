# CLAUDE.md

> Este arquivo é lido pelo Claude Code no início de toda sessão. É onde moram as
> convenções que você não quer repetir em todo prompt.
> Substitua os `<...>` e apague o que não usar. Mantenha curto — CLAUDE.md longo
> é CLAUDE.md ignorado.

## O projeto

Motor de cálculo de reembolso de despesas corporativas. CLI que lê um JSON de
despesas e emite um JSON com o valor reembolsável e a justificativa de cada
despesa, no formato de saída definido na spec (§4 e AMB-003).

## Fonte da verdade

`specs/001-motor-reembolso/spec.md` define **o que** o sistema faz.
`specs/001-motor-reembolso/plan.md` define **como**.
`specs/001-motor-reembolso/tasks.md` define **em que ordem**.

Quando o código e a spec discordarem, a spec está certa e o código é o bug —
a menos que a spec esteja errada, e nesse caso corrigimos a spec primeiro e
registramos em `DECISIONS.md`.

**Antes de implementar qualquer coisa, leia a task correspondente em `tasks.md`.**
Se o que eu pedi não está coberto por nenhuma task, me avise em vez de implementar.

## Regras de trabalho

- Toda regra de negócio vive na spec, não no chat e não em comentário de código.
- Se eu te explicar uma regra que não está na spec, **pare e me diga isso** antes
  de escrever código. Isso é um bug de spec.
- Todo commit referencia uma task: `feat(T-003): <descrição>`.
  Mudanças de documentação: `docs(spec):`, `docs(plan):`, `docs(tasks):`.
  Export de sessão: `docs(sessions):`. Log de orquestração: `docs(orquestracao):`.
- Nenhuma regra de negócio entra sem teste.

## Fluxo de orquestração

O trabalho é dividido em sessões do Claude Code, declaradas em `docs/ORQUESTRACAO.md`.

- Uma sessão **orquestradora** planeja, escreve os prompts das sessões executoras e
  acompanha o andamento. Ela não escreve spec nem código.
- Sessões **executoras** recebem prompts curtos que apontam para spec/tasks. Se você
  é uma executora e o prompt traz uma regra de negócio que não está na spec, pare e
  avise: é bug de spec.
- Decisões sobre ambiguidades da política são do usuário. A sessão levanta as leituras
  possíveis e redige; a decisão é sempre do usuário, nunca do agente.
- O andamento real vive em `tasks.md` + `git log`, não no chat.
- Toda sessão termina com `/export docs/sessions/NN-descricao.md` e um commit
  `docs(sessions):` logo em seguida.

## Stack e comandos

- Linguagem: `<...>`
- Rodar: `<comando>`
- Testes: `<comando>`
- Lint/format: `<comando>`

## Convenções de código

- `<nomenclatura, estrutura de pastas, tratamento de erro, o que for relevante>`
- Valores monetários: `<como são representados — decimal, centavos em inteiro, etc.>`

## Fora de escopo

- `<o que este projeto explicitamente não faz — evita que o agente invente feature>`
