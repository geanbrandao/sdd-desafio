# Log de Decisões e Mudanças de Spec

> Uma entrada **toda vez** que a spec mudar. Este arquivo é a prova de que a spec
> foi tratada como artefato vivo e não como cerimônia de abertura.
>
> Spec que não muda em dois dias é spec que ninguém consultou. Mudança não é
> demérito — mudança não registrada é.

Ordem cronológica inversa: a mais recente primeiro.

---

## D-002 — Texto só com espaços conta como vazio (AMB-021) · `2026-12-10`

**Gatilho:** revisão adversarial da spec v1.0 (sessão 03): "texto não vazio"
não dizia se um texto só com espaços é vazio.

**O que mudou na spec:** nova AMB-021 (de: sem regra → para: texto só com
espaços conta como vazio; o valor não é alterado na saída nem nas comparações).
RN-001 e RN-002 ganham a frase e itens de Aceite; §4.1 ganha a definição; §7
ganha os casos 40 e 41.

**Por quê:** texto só com espaços não informa nada; uma descrição em branco não
diz no que se gastou (AMB-018). Alternativa descartada: só `""` é vazio.

**O que isso invalidou:** nada implementado ainda. Despesa com `descricao`,
`fornecedor` ou `id` só com espaços, antes aceita numa leitura literal, agora é
recusada com `campo_vazio`; colaborador com campo só com espaços invalida a
entrada.

**Tasks afetadas:** nenhuma ainda (tasks.md não escrito); as tasks de RN-001 e
RN-002 devem incluir os casos 40 e 41 do §7.

**Custo:** 2 arquivos (spec.md, DECISIONS.md).

---

## D-001 — Campo com valor nulo conta como ausente (AMB-020) · `2026-12-10`

**Gatilho:** revisão adversarial da spec v1.0 (sessão 03): a spec distinguia
campo ausente de tipo inválido, mas não dizia em qual dos dois cai um campo
presente com valor nulo.

**O que mudou na spec:** versão 1.0 → 1.1. Nova AMB-020 (de: sem regra → para:
nulo conta como ausente, em qualquer ponto da entrada). RN-001 e RN-002 ganham a
frase e novos itens de Aceite; §4.1 ganha a definição; §7 ganha os casos 38 e 39.

**Por quê:** nulo significa "não informado"; "ausente" diz ao colaborador o que
falta corrigir e segue a AMB-018 (falta de informação não é preenchida).
Alternativa descartada: nulo como tipo inválido (mais literal, mensagem menos
útil).

**O que isso invalidou:** nada implementado ainda. Leitura que muda: um nulo,
que um implementador poderia tratar como `tipo_invalido`, agora é
`campo_ausente` ("ausente no colaborador"/"no período" na entrada inteira).

**Tasks afetadas:** nenhuma ainda (tasks.md não escrito); as tasks de RN-001 e
RN-002 devem incluir os casos 38 e 39 do §7.

**Custo:** 2 arquivos (spec.md, DECISIONS.md).
