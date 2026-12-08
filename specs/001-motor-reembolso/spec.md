# Spec — Motor de Cálculo de Reembolso

**Versão:** 1.0 · **Status:** rascunho · **Última alteração:** `<data>`

> **Regra de ouro deste arquivo:** ele descreve o QUÊ e o PORQUÊ. Nenhuma linha
> aqui pode citar linguagem, biblioteca, classe, função ou estrutura de pasta.
> Se apareceu solução, o lugar dela é o `plan.md`.
>
> **Teste de aceitação da própria spec:** uma pessoa que nunca viu o projeto
> consegue, lendo só este arquivo, verificar se o sistema está correto?

---

## 1. Problema

<Duas ou três frases. Quem sofre hoje, com o quê, e por quê isso custa caro.>

## 2. Objetivo

<Uma frase. O que passa a ser verdade quando isto existir.>

## 3. Fora de escopo

<Lista explícita. Este bloco vale ponto: ele impede o agente de inventar feature
e impede você de mover a trave depois.>

- Não faz `<...>`
- Não faz `<...>`

## 4. Entrada e saída

**Entrada:** conforme `exemplos/despesas-exemplo.json`. Campos e significado:

| Campo | Tipo | Significado | Obrigatório |
|---|---|---|---|
| | | | |

**Saída:** definida por mim. Estrutura e significado de cada campo:

| Campo | Tipo | Significado |
|---|---|---|
| | | |

<Cole um exemplo de saída para uma entrada pequena. Vale mais que três parágrafos.>

## 5. Regras de negócio

Cada regra recebe um ID (`RN-001`, ...). As tasks vão referenciar esses IDs.

### RN-001 — <nome da regra>

**Regra:** <enunciado sem ambiguidade>
**Origem:** política do RH, item `<n>`
**Aceite:** <como verificar que está implementada — normalmente um caso concreto com números>

### RN-002 — ...

---

## 6. Ambiguidades identificadas e decisões

> **Esta seção é o coração da spec e vale a maior parte dos 25 pontos do critério 1.**
> Uma ambiguidade que você resolveu no código sem registrar aqui conta como
> não resolvida.

### AMB-001 — Unidade do limite diário de alimentação e transporte

**Tipo:** unidade de aplicação
**Texto original do RH:** "Alimentação tem limite de R$ 60 por dia." / "Transporte urbano tem limite de R$ 80 por dia."
**O que não está claro:** se o limite vale para cada despesa isoladamente ou para a soma das despesas da categoria no dia.
**Decisão:** o limite vale para a soma de todas as despesas da mesma categoria na mesma data. Alimentação e transporte têm limites independentes entre si. Não importa quantas despesas existam no dia: o total reembolsado da categoria naquele dia não passa do limite.
**Justificativa:** a política não limita a quantidade de despesas, então o limite é do gasto do dia; isso evita que o colaborador fracione o gasto em várias despesas abaixo do limite.
**Regra afetada:** RN a definir

### AMB-002 — Tratamento da despesa acima do limite

**Tipo:** unidade de aplicação
**Texto original do RH:** "Despesas acima do limite são reembolsadas parcialmente."
**O que não está claro:** se o valor acima do limite é cortado (paga-se até o limite) ou se a despesa é recusada inteira.
**Decisão:** quando a soma do dia na categoria passa do limite, o sistema reembolsa exatamente o valor do limite e não reembolsa o excedente. Nada é recusado por ter passado do limite. Vale para qualquer categoria que tenha limite (alimentação, transporte e hospedagem).
**Justificativa:** a política é de reembolso, não de pagamento: o colaborador pode gastar mais, sabendo que recebe de volta no máximo o limite.
**Regra afetada:** RN a definir

### AMB-003 — Distribuição do valor limitado entre as despesas do mesmo dia

**Tipo:** unidade de aplicação
**Texto original do RH:** "Despesas acima do limite são reembolsadas parcialmente."
**O que não está claro:** quando várias despesas do mesmo dia e da mesma categoria passam do limite juntas, quanto do reembolso cabe a cada uma (ordem de lançamento, proporcional, corte no maior item, ou nenhuma distribuição).
**Decisão:** o valor não é distribuído entre as despesas. O reembolso é calculado e informado uma vez por dia e por categoria, limitado ao teto. Cada despesa aparece como parte daquela soma, com a descrição do que foi gasto, sem valor reembolsável próprio.
**Justificativa:** não é preciso reembolsar cada despesa separadamente, porque as notas da solicitação já mostram no que o colaborador gastou.
**Regra afetada:** RN a definir

<A política tem no mínimo oito. Se você achou menos, releia
`exemplos/despesas-exemplo.json` — cada item daquele arquivo existe por um motivo.>

---

## 7. Casos de borda

| Caso | Entrada | Comportamento esperado | Regra |
|---|---|---|---|
| | | | |

## 8. Ordem de aplicação das regras

<Quando duas regras incidem sobre a mesma despesa, qual vale primeiro? A ordem
muda o resultado. Declarar isso separa spec boa de spec média.>

## 9. Critérios de aceite

O sistema está pronto quando:

- [ ] <critério verificável, sem ler código>
- [ ] <...>

## 10. O que fica em aberto

<Perguntas que você não conseguiu responder e a decisão provisória que tomou.
Honestidade aqui vale ponto — spec que finge não ter buraco é spec que esconde buraco.>
