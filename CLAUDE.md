# CLAUDE.md

> Este arquivo é lido pelo Claude Code no início de toda sessão. É onde moram as
> convenções que você não quer repetir em todo prompt. Mantenha curto — CLAUDE.md
> longo é CLAUDE.md ignorado.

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

- Linguagem: Python 3.9+ (o `/usr/bin/python3` do macOS), **só biblioteca padrão**
  (sem pip, sem venv). Por quê: `plan.md` DT-001. Nada posterior ao 3.9: sem `X | Y`
  em tipos (usar `Optional`/`Union`), sem `match`, sem `dataclass(slots=/kw_only=)`,
  sem `zip(strict=)`, sem `with (...)` entre parênteses, sem `enterContext`.
- Rodar: `python3 -m reembolso calcular --input exemplos/despesas-exemplo.json --output resultado.json`
- Testes: `/usr/bin/python3 -m unittest` (garante o 3.9; aqui `python3` é o do Homebrew)
- Lint/format: sem ferramenta externa (evita dependência); PEP 8 por convenção, anotações de tipo em tudo.

## Convenções de código

- Estrutura: `reembolso/` (código) e `tests/` (testes), conforme `plan.md` §2.
  Núcleo de regras (`motor` e abaixo) é puro: não abre arquivo, não lê `argv`,
  não escreve no terminal, não chama `sys.exit`. I/O só em `cli`, `leitura`, `escrita`.
- Limites, categorias e taxas vêm dos arquivos de política e de câmbio (spec
  AMB-029, §4); nunca como constante no código. Textos de mensagens só em
  `reembolso/mensagens.py`, copiados da spec. Nunca repetir uma mensagem em
  outro lugar.
- Comentários e docstrings citam o ID da spec (`# RN-008`, `AMB-026`), não
  reexplicam a regra.
- Testes: `test_<id da spec>_<o que verifica>` (ex.: `test_rn008_...`,
  `test_caso49_...`); um teste por item de Aceite e por caso do §7. Ver `plan.md` §6.
- Erro de entrada não é exceção: vira `EntradaInvalida` ou `Motivo` (spec RN-001, RN-007).
  Exceção só para falha de I/O, tratada na `cli` (códigos 0/1/2, `plan.md` DT-010).
- Tipos: `bool` testado com `type(v) is bool`; número da entrada é sempre `NumeroLido`.
- Valores monetários: `decimal.Decimal`, criado a partir do **texto** do número
  no arquivo — entrada, política ou câmbio (`NumeroLido.literal`) — ou de
  constante escrita como texto (`Decimal("60.00")`). **Nunca `float`** em dinheiro, nem `Decimal(<float>)`.
  Único arredondamento no núcleo: valor convertido de moeda, ao centavo, meio
  para cima (spec AMB-036). Saída com duas casas, escrita pelo serializador
  próprio (`plan.md` DT-007). Formato `R$ 1.480,00` só nas mensagens, sem `locale`.

## Fora de escopo

- Tudo o que está no §3 da spec (`specs/001-motor-reembolso/spec.md`). Não
  implementar nada dali, nem "de bônus".
- Ampliação de limites em viagem: nunca aplicada (RN-010), mesmo que o arquivo
  de política traga o percentual. Não criar constante nem parâmetro para ela.
- Qualquer interface além de `calcular --input --output [--politica] [--cambio]`
  (spec §4, AMB-029; sem `--help`, sem API, sem endpoint).
