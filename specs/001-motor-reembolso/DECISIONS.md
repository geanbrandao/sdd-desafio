# Log de Decisões e Mudanças de Spec

> Uma entrada **toda vez** que a spec mudar. Este arquivo é a prova de que a spec
> foi tratada como artefato vivo e não como cerimônia de abertura.
>
> Spec que não muda em dois dias é spec que ninguém consultou. Mudança não é
> demérito — mudança não registrada é.

Ordem cronológica inversa: a mais recente primeiro.

---

## D-034 — Data repetida no câmbio: arquivo fora do formato (AMB-030, complemento) · `2026-12-18`

**Gatilho:** implementação da T-026 (sessão 13): a D-033 cobria a moeda
repetida na mesma data, mas não a mesma data escrita duas vezes em `taxas`,
cada uma com as suas taxas. O código ficava com a última sem aviso.

**O que mudou na spec:** complemento da AMB-030 estendido à data repetida no
câmbio (de: indefinido → para: arquivo fora do formato, falha de execução).
§4.4: frase de abertura e linha `taxas`. §7: caso 81. Versão 1.4.

**Por quê:** é a mesma duplicidade da D-033: duas taxas para o mesmo dia e
moeda, sem como saber qual vale. A data não é normalizada; conta a repetição
da chave como escrita. Alternativas descartadas: vale a última; vale a
primeira.

**O que isso invalidou:** nada já testado.

**Tasks afetadas:** T-027 (câmbio com data repetida e caso 81 pela CLI; a
T-026 já está concluída).

**Custo:** 2 arquivos (spec.md, DECISIONS.md).

---

## D-033 — Nome repetido depois de normalizado: arquivo fora do formato (AMB-030, complemento) · `2026-12-18`

**Gatilho:** implementação da T-025 (sessão 13): o §4.4 não dizia o que
fazer quando dois nomes do arquivo ficam iguais depois de normalizados
(`"CC-ADM"` e `"cc-adm"` em `centros_custo`; `"alimentacao"` e
`" Alimentacao "` na mesma tabela), cada um com valores próprios. O código
ficava com o último sem aviso.

**O que mudou na spec:** AMB-030 ganha complemento (de: indefinido → para:
centro de custo, categoria na mesma tabela ou moeda na mesma data do câmbio
repetidos depois de normalizados tornam o arquivo inválido, falha de
execução). §4.4: frase de abertura e linhas `centros_custo`, categoria e
`taxas`. §7: caso 80. Versão 1.3.

**Por quê:** a spec sempre compara esses nomes normalizados (RN-014, AMB-013,
RN-015); repetidos, são o mesmo nome com dois valores, e o sistema não tem
como saber qual vale. Alternativas descartadas: vale o último (comportamento
do código antes desta decisão); vale o primeiro.

**O que isso invalidou:** nada já testado.

**Tasks afetadas:** T-025 (política: nome repetido), T-026 (câmbio: moeda
repetida na mesma data), T-027 (caso 80 pela CLI).

**Custo:** 2 arquivos (spec.md, DECISIONS.md).

---

## D-032 — Conferência à mão da spec 1.2: §8 e AMB-019 alinhados · `2026-12-17`

**Gatilho:** conferência à mão das despesas dos três arquivos de exemplo contra
a spec 1.2 (sessão 11). Todas as 28 despesas bateram com o §4.3; a releitura
achou três textos desatualizados.

**O que mudou na spec:** sem regra nova. §8: passo 6 inclui a moeda na
duplicata; passo 8 e o parágrafo de abertura dizem "valor informado em reais".
AMB-019 ganha complemento v4 (ordem completa dos motivos na RN-007; moeda na
duplicata).

**O que isso invalidou:** nada.

**Tasks afetadas:** nenhuma além das já listadas nas D-023 e D-026.

**Custo:** 2 arquivos (spec.md, DECISIONS.md).

---

## D-031 — Saídas esperadas da v4: exemplo refeito e os dois arquivos do envelope (§4.3) · `2026-12-17`

**Gatilho:** envelope v4 (sessão 11): com as D-017 a D-030, o JSON de exemplo
do §4.3 (v3) ficou desatualizado, e a saída esperada dos dois arquivos de
despesas do envelope não estava na spec.

**O que mudou na spec:** sem decisão nova; aplica AMB-029 a AMB-040. §4.3:
exemplo de `exemplos/despesas-exemplo.json` refeito (CC-ENG-PLATAFORMA; total
238.10; d-010 e d-013 recusadas por `categoria_fora_do_centro_de_custo`; d-005
com aceitas `alimentacao, transporte_urbano`; campos `tabela`, `origem_limite`,
`moeda`, `valor_em_reais`) e saídas novas de `despesas-envelope.json` (total
1143.26) e `despesas-envelope-cc-desconhecido.json` (total 373.76). RN-011,
RN-012 e §9 citam as três saídas. Status da spec: pronta para planejamento.

**O que isso invalidou:** exemplo do §4.3 da v3 (total 472.10) e o teste que o
compara.

**Tasks afetadas:** T-020 (exemplo do §4.3 e invariantes, agora três
arquivos). Tasks novas na Fase 5: saídas do envelope.

**Custo:** 2 arquivos (spec.md, DECISIONS.md).

---

## D-030 — Item C (fila de aprovação manual) fora de escopo · `2026-12-17`

**Gatilho:** envelope v4 (sessão 11), item C, opcional: itens com valor
reembolsável acima de R$ 500,00 ficariam pendentes de aprovação do gestor, com
um estado por item.

**O que mudou na spec:** §3 ganha o item "não tem fila de aprovação manual".
Nada mais muda: §3 ("não aprova nem paga"), RN-008 e AMB-006 ("não há
pendência") continuam valendo.

**Por quê:** decisão do usuário de não fazer o item opcional. Levantado antes
da decisão: o C invalidaria §3, RN-008/AMB-006, AMB-003/RN-011 (despesa sem
valor reembolsável próprio) e §4.3, e abriria decisões novas ("item" = despesa,
grupo ou solicitação — por grupo, com a tabela v4, nunca dispararia, porque o
maior limite é R$ 400,00; fronteira dos R$ 500,00; estados; total com
pendentes; origem do valor de R$ 500,00, que não está no arquivo de política).

**O que isso invalidou:** nada.

**Tasks afetadas:** nenhuma.

**Custo:** 2 arquivos (spec.md, DECISIONS.md).

---

## D-029 — Vigência da política é ignorada (AMB-040) · `2026-12-17`

**Gatilho:** envelope v4 (sessão 11): o arquivo de política traz `vigencia` e
o comunicado fala em "retroativa à competência atual", sem dizer o que fazer
com solicitação anterior à vigência.

**O que mudou na spec:** nova AMB-040 (de: indefinido → para: vigência
ignorada; a política informada vale para qualquer competência). §4.4 lista os
campos ignorados dos dois arquivos; §7 ganha o caso 79.

**Por quê:** o sistema só tem a política que recebe; quem executa escolhe a
política pelo `--politica`. Alternativas descartadas: entrada inválida; falha
de execução; recusa de despesa anterior à vigência.

**O que isso invalidou:** nada.

**Tasks afetadas:** tasks novas na Fase 5 (caso 79, leitura da política sem
validar `vigencia`).

**Custo:** 2 arquivos (spec.md, DECISIONS.md).

---

## D-028 — Saída informa a tabela usada e a origem de cada limite (AMB-039) · `2026-12-17`

**Gatilho:** envelope v4 (sessão 11), item A: com a política padrão (AMB-031),
um centro de custo não encontrado na política ou sem a categoria recebe limites
da `padrao` sem nenhum sinal na saída (risco do §10).

**O que mudou na spec:** nova AMB-039 (de: nada → para: `tabela` no topo,
nome do centro de custo como no arquivo ou `"padrao"`; `origem_limite` em cada
grupo, `centro_custo` ou `padrao`). Nomes propostos e aceitos sem objeção.
§4.3 ganha os dois campos; RN-014 ganha a frase e Aceites; AMB-031 ganha
complemento; §10 diz o que a saída mostra; §7 ganha os casos 77 e 78.

**Por quê:** o campo do topo mostra o centro de custo não encontrado; o do
grupo mostra a tabela mista (CC-ADM). Alternativas descartadas: não informar;
só um dos campos. Antes da escolha, o usuário pediu esclarecimento: o centro de
custo sempre vem na entrada; o que pode faltar é a sua entrada no arquivo de
política.

**O que isso invalidou:** §4.3 (campos da saída; o exemplo JSON ganha os dois
campos — será refeito depois da decisão sobre o item C).

**Tasks afetadas:** T-019 (escrita da saída), T-020 (exemplo). Tasks novas na
Fase 5: casos 77 e 78.

**Custo:** 2 arquivos (spec.md, DECISIONS.md).

---

## D-027 — Toda despesa mostra moeda e valor em reais; estrangeira, taxa e data da taxa (AMB-038) · `2026-12-17`

**Gatilho:** envelope v4 (sessão 11), item B: com despesa estrangeira, o
`valor` de cada despesa (como veio) não soma o `valor_informado` do grupo (em
reais); a saída não dizia moeda, taxa nem valor convertido.

**O que mudou na spec:** nova AMB-038 (de: `id`, `descricao`, `valor`,
`tem_nota_fiscal` → para: `id`, `descricao`, `valor`, `moeda`, [`taxa`,
`data_taxa` só se estrangeira], `valor_em_reais`, `tem_nota_fiscal`;
`valor_informado` = soma de `valor_em_reais`; arredondamento sem campo
próprio). Propostas aceitas sem objeção: moeda normalizada, `BRL` quando
ausente; taxa como no arquivo. §4.3 (tabela de campos e nota sobre a taxa),
RN-011 (campos e Aceites de e-002, e-004, e-010), AMB-023 (complemento); §7
ganha os casos 75 e 76.

**Por quê:** saída mais completa e uniforme; quem lê confere conversão e soma.
Alternativas descartadas: campos só na estrangeira; `valor` em reais; produto
exato; texto de arredondamento (pergunta do usuário na D-025: resposta "nada a
mais").

**O que isso invalidou:** §4.3 (campos da despesa no grupo; o exemplo JSON
ganha `moeda` e `valor_em_reais` em todas as despesas — será refeito com a
decisão seguinte); RN-011.

**Tasks afetadas:** T-019 (escrita da saída), T-020 (exemplo), T-017/T-018 só
se a montagem do grupo mudar. Tasks novas na Fase 5: casos 75 e 76.

**Custo:** 2 arquivos (spec.md, DECISIONS.md).

---

## D-026 — Limiar da nota compara o valor convertido (AMB-037) · `2026-12-17`

**Gatilho:** envelope v4 (sessão 11), item B: o comunicado manda converter
antes de comparar ao limite, mas não fala do limiar da nota; o e-005 (USD 40,00
sem nota) muda entre R$ 0,00 e R$ 150,00 conforme a leitura.

**O que mudou na spec:** nova AMB-037 (de: indefinido → para: soma da data em
reais, com valores convertidos; despesa estrangeira segue a regra da nota).
RN-008 e RN-009 dizem que usam os valores em reais; RN-008 ganha Aceites
(e-005 `recusado`; e-003 sem nota exigida); AMB-005 ganha complemento; §7
ganha o caso 74.

**Por quê:** a política está em BRL e o comunicado manda converter antes de
comparar; soma única por data mantém a AMB-005. Alternativas descartadas:
moeda original (somas por moeda); despesa estrangeira fora da regra da nota.

**O que isso invalidou:** RN-008 e RN-009 ("valor informado" passa a ser o
valor em reais).

**Tasks afetadas:** T-014 (soma da data em reais), T-015 (soma do grupo em
reais). Tasks novas na Fase 5: caso 74.

**Custo:** 2 arquivos (spec.md, DECISIONS.md).

---

## D-025 — Valor convertido arredondado ao centavo, meio para cima (AMB-036) · `2026-12-17`

**Gatilho:** envelope v4 (sessão 11), item B: valor × taxa pode ter quatro
casas, e a spec não tinha nenhum arredondamento (AMB-026).

**O que mudou na spec:** nova AMB-036 (de: sem arredondamento → para: um
arredondamento, na conversão, ao centavo, meio centavo para cima). RN-015 ganha
a regra e Aceites (58,265 → 58,27; 85,554 → 85,55); §4.3 e AMB-026 (complemento
v4) registram a exceção; §7 ganha os casos 72 e 73. CLAUDE.md alinhado ("sem
arredondamento no núcleo" → único arredondamento é o da conversão).

**Por quê:** arredondamento comercial comum; o valor mostrado é o mesmo usado
nas contas. Alternativas descartadas: meio para o par; truncar; exato nas
contas e arredondado só na saída. Pergunta do usuário registrada para a saída:
se a despesa convertida deve informar o arredondamento (vai para a decisão do
formato de saída da despesa estrangeira).

**O que isso invalidou:** AMB-026 e §4.3 ("sem arredondamento" em todas as
regras); convenção do CLAUDE.md.

**Tasks afetadas:** tasks novas na Fase 5 (RN-015, casos 72 e 73). Nenhuma
task feita muda: todo valor em BRL continua sem arredondamento.

**Custo:** 3 arquivos (spec.md, DECISIONS.md, CLAUDE.md).

---

## D-024 — Data sem taxa usa a taxa anterior mais próxima (AMB-035) · `2026-12-17`

**Gatilho:** envelope v4 (sessão 11), item B: "a taxa da data da despesa"; o
câmbio só tem dias úteis e cobre 13/07 a 28/07; o e-004 é de sábado.

**O que mudou na spec:** nova AMB-035 (de: indefinido → para: taxa da data;
sem ela, a da data anterior mais próxima com taxa para a moeda, sem limite de
dias; sem nenhuma, `moeda_sem_cotacao`). RN-015 ganha a regra e Aceites
(e-004 = R$ 178,80; 31/07 usa 28/07; 10/07 recusada); §7 ganha os casos 70 e 71.

**Por quê:** convenção da PTAX, citada no arquivo; a taxa do dia seguinte não
existia na data da despesa. Alternativas descartadas: próxima data com taxa;
só a data exata.

**O que isso invalidou:** nada além da RN-015 (nova).

**Tasks afetadas:** tasks novas na Fase 5 (RN-015, casos 70 e 71).

**Custo:** 2 arquivos (spec.md, DECISIONS.md).

---

## D-023 — Campo moeda; moeda sem cotação é recusa individual (AMB-034, RN-015) · `2026-12-17`

**Gatilho:** envelope v4 (sessão 11), item B: campo `moeda` opcional (ISO
4217, ausente = BRL); o `cambio.json` só tem USD e EUR e o e-006 está em GBP.

**O que mudou na spec:** nova AMB-034 (de: só reais → para: `moeda` opcional;
sem taxa no câmbio → recusa individual `moeda_sem_cotacao`). Formato (proposto
e aceito sem objeção): ausente/nula = BRL; presente, texto não vazio;
normalizada em maiúsculas e sem espaços nas pontas; BRL não consulta câmbio;
sem lista ISO própria. Nova RN-015 (conversão — completada pelas AMB-035 a
037). §3 (só reais → só pelo arquivo de câmbio); §4.1 ganha `moeda`; §4.3
(`despesas_recusadas`); RN-002 ganha a linha `moeda` e Aceites; RN-006 e
AMB-011 comparam a moeda (consequência: 22 EUR e 22 BRL não são a mesma
despesa); RN-007 ganha o código e a ordem; §8 (passo 5) e §9 (RN-015); §7
ganha os casos 66 a 69.

**Por quê:** problema de uma despesa, não da entrada nem do sistema; segue a
AMB-012. Alternativas descartadas: entrada inteira inválida; falha de execução
por câmbio incompleto.

**O que isso invalidou:** §3 ("só trabalha com reais"); §4.1 ("valor em
reais"); RN-002 (campos); RN-006 (campos comparados); RN-007 (códigos e
ordem).

**Tasks afetadas:** T-002 (leitura do campo), T-007 (formato: moeda), T-012
(duplicata com moeda), T-013 (código e ordem). Tasks novas na Fase 5: RN-015 e
casos 66 a 69.

**Custo:** 2 arquivos (spec.md, DECISIONS.md).

---

## D-022 — Limites e limiar de nota da tabela do colaborador (alinhamento do item A) · `2026-12-17`

**Gatilho:** envelope v4 (sessão 11), item A, fechado pelas D-019 a D-021: as
regras ainda citavam os limites únicos 60/80/250 e o limiar de R$ 100,00 como
constantes.

**O que mudou na spec:** sem decisão nova; aplica AMB-031 a AMB-033. §2 (v4).
§4.3: `grupos[].limite` é o da tabela do colaborador; ordem das categorias no
grupo é a da RN-004. RN-008: limiar do arquivo (`nota_fiscal_obrigatoria_acima_de`);
Aceites com a política v4 (03/07 do exemplo reembolsa R$ 75,00; d-013 trocada
por hospedagem genérica, pois foi recusada pela AMB-033). RN-009: limite da
tabela do colaborador, `representacao` pela soma da data, Aceites de d-014
(R$ 61,00, `integral`) e de representação (R$ 300,00). RN-010: o campo
`acrescimo_em_viagem_percentual` é ignorado. RN-011: frase de recusa cita o
limiar da política; Aceite do exemplo com 75.00. RN-012: total do exemplo
238.10, 7 em grupos e 7 recusadas. AMB-001, 002, 004, 005, 007 e 008 ganham
complemento v4. §7: o cabeçalho fixa a política v4 e o centro de custo fora da
política (tabela `padrao` = limites da v3), e por isso os casos 1 a 54 seguem
válidos sem mudança. §8 (passos 8 e 9), §9 e §10 alinhados; §10 ganha o risco
do centro de custo escrito errado.

**O que isso invalidou:** total do exemplo 472.10 → 238.10 (alimentação do
CC-ENG-PLATAFORMA R$ 75,00: 03/07 passa a R$ 75,00, d-014 passa a `integral`
R$ 61,00; hospedagem recusada). O JSON de exemplo do §4.3 ainda é o da v3 e
será refeito depois da decisão sobre a saída de despesa em moeda estrangeira.

**Tasks afetadas:** T-014 (limiar do arquivo), T-015 (limite da tabela do
colaborador), T-016 (RN-010 com o campo ignorado), T-017 (frase de recusa),
T-018 (ordem das categorias), T-020 (exemplo e total).

**Custo:** 2 arquivos (spec.md, DECISIONS.md).

---

## D-021 — Limite zero: categoria não reembolsável, recusa individual (AMB-033) · `2026-12-17`

**Gatilho:** envelope v4 (sessão 11), item A: "`CC-ENG-PLATAFORMA` não
reembolsa `hospedagem` de forma alguma"; no arquivo, limite 0,00.

**O que mudou na spec:** nova AMB-033 (de: indefinido → para: limite zero =
categoria não reembolsável para o colaborador; recusa individual com
`categoria_fora_do_centro_de_custo`; fora das somas e da lista de aceitas; a
`padrao` não substitui o zero do centro de custo). RN-014 e RN-004 ganham a
regra e Aceites (d-005 sem `hospedagem` na lista; d-010 e d-013 recusadas);
§4.4 explica o zero; §7 ganha os casos 64 e 65.

**Por quê:** "de forma alguma" é proibição, não corte; despesa que não pode
ser reembolsada é recusa individual e não pesa nas somas (AMB-015). Tensão
registrada: a AMB-005 pede comprovar "o valor todo gasto", mas a AMB-015 já
tira das somas toda despesa recusada. Alternativa descartada: zero como limite
comum (grupo `parcial` de R$ 0,00 somando para a nota).

**O que isso invalidou:** §4.3 (exemplo): d-010 e d-013 saem dos grupos e vão
para `despesas_recusadas`; mensagem de d-005 perde `hospedagem`. O exemplo será
refeito ao fechar os limites. Total do exemplo não muda por esta decisão
(hospedagem reembolsava R$ 0,00 nas duas leituras).

**Tasks afetadas:** T-010 (recusa por limite zero), T-014 (soma da nota sem a
despesa), T-020 (exemplo do §4.3). Tasks novas na Fase 5: casos 64 e 65.

**Custo:** 2 arquivos (spec.md, DECISIONS.md).

---

## D-020 — Categoria de outro centro de custo tem motivo próprio (AMB-032) · `2026-12-17`

**Gatilho:** envelope v4 (sessão 11): com tabelas por centro de custo (RN-014),
a lista fixa de categorias aceitas da RN-004 deixou de valer, e `representacao`
passou a existir só para o CC-COMERCIAL (f-003 no CC-SUPORTE-N2).

**O que mudou na spec:** nova AMB-032 (de: um motivo, lista fixa → para:
`categoria_fora_do_centro_de_custo` para categoria de outro centro de custo;
`categoria_nao_reconhecida` com a lista da tabela do colaborador, `padrao`
primeiro e depois as do centro de custo, na ordem do arquivo). RN-004 reescrita
com Aceites da v4; tabela da RN-007 ganha o código novo e a lista variável;
ordem dos motivos da RN-007 atualizada; §4.1 (categoria), §8 (passo 4) e
AMB-013 (complemento v4) alinhados; §7 ganha os casos 62 e 63. Junto: os nomes
de categoria do arquivo são comparados normalizados, como a categoria da
despesa (coerência com a AMB-031).

**Por quê:** mensagem mais completa; quem lançou `representacao` não errou a
escrita. Alternativa descartada: um motivo só, com a lista do colaborador.

**O que isso invalidou:** RN-004 (lista fixa e Aceite de d-014 com R$ 60,00 —
agora só o reconhecimento; o valor de d-014 vai para a decisão dos limites);
tabela e ordem da RN-007; AMB-013 (decisão 2, em parte). O §4.3 ainda traz a
mensagem antiga de d-005, que coincide com a nova se `hospedagem` seguir na
tabela do CC-ENG-PLATAFORMA (AMB-033).

**Tasks afetadas:** T-010 (categoria contra a tabela do colaborador), T-013
(código novo e ordem), T-017/mensagens (mensagem com lista variável). Tasks
novas na Fase 5: casos 62 e 63.

**Custo:** 2 arquivos (spec.md, DECISIONS.md).

---

## D-019 — Política padrão por categoria; centro de custo normalizado (AMB-031, RN-014) · `2026-12-17`

**Gatilho:** envelope v4 (sessão 11), item A: "alguns centros de custo não têm
entrada na tabela. Nesse caso, aplica-se a política padrão". O CC-ADM tem
entrada, mas não tem hospedagem; e não estava dito como o centro de custo da
entrada é comparado com o da tabela.

**O que mudou na spec:** nova AMB-031 (de: limites únicos para toda a empresa,
centro de custo só repassado → para: padrão vale por categoria; centro de custo
comparado em minúsculas e sem espaços nas pontas). Nova RN-014 (tabela do
colaborador). §3 e §4.1 dizem que o centro de custo escolhe a tabela; AMB-016
(decisão 2) diz que centro de custo fora da política não é erro; §8 (passo 1)
e §9 (RN-001 a RN-014) atualizados; §7 ganha os casos 59 a 61.

**Por quê:** (1) sem entrada para a categoria, aplica-se a padrão, como diz o
comunicado; para proibir, o arquivo escreve a categoria com limite zero
(CC-ENG-PLATAFORMA). (2) mesmo critério da categoria (AMB-013) e do id
(AMB-022). Alternativas descartadas: tabela do centro de custo completa
(categoria ausente não reembolsável); comparação exata do centro de custo.

**O que isso invalidou:** §3 ("não confere centro de custo", em parte); RN-009
e AMB-001/002/007 (limites únicos 60/80/250 — o texto dessas regras será
alinhado na decisão que fecha os limites); RN-004 e AMB-013 (lista fixa de
categorias — AMB-032). No código: limites e categorias constantes.

**Tasks afetadas:** T-010 (categorias passam a vir da tabela do colaborador),
T-015 (limite da tabela do colaborador). Tasks novas na Fase 5: RN-014 e casos
59 a 61.

**Custo:** 2 arquivos (spec.md, DECISIONS.md).

---

## D-018 — Política ou câmbio inválido é falha de execução (AMB-030) · `2026-12-17`

**Gatilho:** envelope v4 (sessão 11): com os arquivos da AMB-029, a AMB-028 não
cobria arquivo de política ou de câmbio ausente, ilegível ou fora do formato.

**O que mudou na spec:** nova AMB-030 (de: indefinido → para: falha de
execução — erro no terminal, nenhum arquivo, término com falha; os dois
arquivos são sempre verificados, antes da entrada, mesmo sem despesa
estrangeira). Novo §4.4 com a forma válida dos dois arquivos; §4 passa a ter
duas exceções ao "sempre grava"; AMB-016 (decisão 1) e AMB-028 (decisão 3)
alinhadas; §8 ganha o passo 0; §9 atualizado; §7 ganha os casos 56 a 58.

**Por quê:** não se termina com sucesso o que falhou; o problema não está nas
despesas, e `entrada_invalida` mandaria corrigir a coisa errada; arquivo
informado com erro é erro de quem executou, usado ou não. Alternativas
descartadas: gravar `entrada_invalida` com mensagem própria; exigir o câmbio só
com despesa estrangeira.

**O que isso invalidou:** AMB-016 e AMB-028 ("única exceção" ao "sempre
grava"); §9 (lista dos casos de falha). No código: a CLI só conhece falha de
saída (código de término, `plan.md` DT-010).

**Tasks afetadas:** T-021 (CLI: novos casos de falha). Tasks novas na Fase 5:
leitura e validação dos dois arquivos (§4.4) e casos 56 a 58.

**Custo:** 2 arquivos (spec.md, DECISIONS.md).

---

## D-017 — Política e câmbio lidos de arquivo, com argumentos opcionais (AMB-029) · `2026-12-17`

**Gatilho:** envelope v4 (sessão 11), item A do comunicado: "o motor precisa
ler a política de fora, não de dentro do código"; item B: "as taxas estão em
`cambio.json`". A interface do desafio é fixa e não diz de onde vêm esses
arquivos.

**O que mudou na spec:** versão 1.1 → 1.2. Nova AMB-029 (de: limites escritos
no sistema, sem arquivo de política nem de câmbio → para: `--politica` e
`--cambio` opcionais; sem eles, `exemplos/envelope/politica-v4.json` e
`exemplos/envelope/cambio.json` do repositório do sistema, de qualquer pasta).
§4 ganha a interface ampliada; AMB-028 ganha o complemento 2 (os dois
argumentos não são desconhecidos; sem caminho, comando fora da interface); §7:
caso 54 ampliado e caso 55 novo.

**Por quê:** quem executa escolhe o arquivo; o comando fixo do desafio continua
válido. Alternativas descartadas: limites internos quando falta o argumento
(contraria o comunicado e duplica os valores); caminho fixo sem argumento;
arquivos na pasta da entrada.

**O que isso invalidou:** §4 ("interface fixa" só com `--input` e `--output`);
AMB-028 (complemento: argumento além de `--input`/`--output` era sempre
desconhecido). No código: limites e categorias escritos no sistema (DT-001 e
convenção "limites só em `politica.py`" do CLAUDE.md); a CLI rejeita hoje
`--politica`/`--cambio` como argumento desconhecido. CLAUDE.md alinhado em
commit separado (convenção de limites, valores monetários, ampliação em viagem e
"fora de escopo" da interface).

**Tasks afetadas:** T-021 (CLI: argumentos e caso 54), T-022 (README:
comando); T-010 (categorias e limites deixam de ser constantes). Tasks novas na
Fase 5: leitura dos dois arquivos e caso 55.

**Custo:** 3 arquivos (spec.md, DECISIONS.md, CLAUDE.md).

---

## D-016 — Comando fora da interface é falha de execução (AMB-028, complemento) · `2026-12-11`

**Gatilho:** escrita do plan (sessão 04): ao definir a leitura dos argumentos da
CLI, a AMB-028 não dizia o que fazer com um comando que não segue a interface
(sem `--input`, sem `calcular`, argumento desconhecido). Qualquer escolha no
plan seria regra fora da spec.

**O que mudou na spec:** AMB-028 ganha o complemento (de: indefinido → para:
erro e forma de uso no terminal, nenhum arquivo gravado, término com falha,
mesmo com `--output` informado). §4 e §9 atualizados; §7 ganha o caso 54.

**Por quê:** erro de chamada é diferente de erro nos dados; um comando errado
não chegou a ser uma execução do sistema, e o esperado de uma ferramenta de
terminal é mostrar o erro e o uso correto. Alternativa descartada: tratar a
falta de `--input` como "arquivo de entrada ilegível" e gravar a saída (segue o
"sempre grava", mas a mensagem seria falsa: o arquivo não foi lido, faltou o
argumento).

**O que isso invalidou:** nada implementado ainda.

**Tasks afetadas:** nenhuma ainda; a task da CLI deve cobrir o caso 54 do §7.

**Custo:** 2 arquivos (spec.md, DECISIONS.md).

---

## D-015 — Escopo negativo ampliado (§3) · `2026-12-11`

**Gatilho:** revisão adversarial da spec v1.0 (sessão 03): o §3 tinha só dois
itens e deixava aberto o que o sistema faz em temas que um implementador poderia
inventar.

**O que mudou na spec:** §3 ganha oito itens: sem duplicata entre solicitações;
sem verificação da nota fiscal; sem conferência de colaborador/centro de custo;
não aprova nem paga; só reais; um colaborador e um período por arquivo; sem
limite mensal ou acumulado; sem interpretação de texto livre.

**Por quê:** escopo negativo explícito impede feature inventada e trave móvel.

**O que isso invalidou:** nada.

**Tasks afetadas:** nenhuma.

**Custo:** 2 arquivos (spec.md, DECISIONS.md).

---

## D-014 — Redação da AMB-004 e da AMB-006 alinhada à RN-008 · `2026-12-11`

**Gatilho:** revisão adversarial da spec v1.0 (sessão 03): contradições de
redação. A AMB-004 falava em "despesa de valor > R$ 100,00", contra a soma da
data da AMB-005; a AMB-006 dizia que as despesas da data eram "recusadas",
sugerindo `despesas_recusadas`, contra o §4.3 (ficam nos grupos com situação
`recusado`).

**O que mudou na spec:** AMB-004 → "obrigatória quando a soma da data é
> R$ 100,00"; AMB-006 → "todos os grupos da data ficam `recusado`, R$ 0,00; as
despesas continuam nos grupos". Nenhuma regra muda: a RN-008 e o §4.3 já diziam
isso.

**Por quê:** um implementador que lesse só a AMB faria outra coisa.

**O que isso invalidou:** nada.

**Tasks afetadas:** nenhuma.

**Custo:** 2 arquivos (spec.md, DECISIONS.md).

---

## D-013 — Falhas de execução (AMB-028) · `2026-12-11`

**Gatilho:** revisão adversarial da spec v1.0 (sessão 03): "sempre grava o
arquivo de saída" não cobria entrada inexistente, saída não gravável nem o
código de término.

**O que mudou na spec:** nova AMB-028: entrada inexistente/sem leitura →
"arquivo de entrada ilegível"; sem saída gravável → erro no terminal e término
com falha (única exceção ao "sempre grava"); término com sucesso sempre que a
saída é gravada. §4, RN-001 (linha 1 da tabela e Aceite), §9 e casos 52 e 53 do
§7 atualizados. A AMB-016 (decisão 1) foi alinhada depois, em commit
separado: dizia que não havia outra forma de sinalizar falha além do arquivo.

**Por quê:** quem chama sempre lê o arquivo de saída; falha só quando não há
arquivo para ler.

**O que isso invalidou:** nada implementado ainda.

**Tasks afetadas:** nenhuma ainda; a task da CLI deve cobrir os casos 52 e 53.

**Custo:** 2 arquivos (spec.md, DECISIONS.md).

---

## D-012 — Id repetido não exclui da comparação de duplicatas (AMB-027) · `2026-12-11`

**Gatilho:** revisão adversarial da spec v1.0 (sessão 03): não estava escrito
se despesa com id repetido ainda é comparada como duplicata.

**O que mudou na spec:** nova AMB-027 (mantém e explicita o comportamento:
verificações independentes; conjunto de duplicatas cita a primeira). RN-006
ganha Aceite; §7 ganha o caso 51.

**Por quê:** o sistema não prevê toda entrada malformada; regra simples, e a
despesa é recusada de qualquer forma. Alternativa descartada: excluir despesa
com id repetido da comparação (mensagem mais limpa, mais uma exceção).

**O que isso invalidou:** nada.

**Tasks afetadas:** nenhuma ainda; a task de RN-006 deve cobrir o caso 51.

**Custo:** 2 arquivos (spec.md, DECISIONS.md).

---

## D-011 — Valor com expoente é tipo inválido (AMB-026, complemento 2) · `2026-12-11`

**Gatilho:** revisão adversarial da spec v1.0 (sessão 03): com casas contadas
como escritas (D-009), um valor como `4.5e1` não tinha tratamento definido.

**O que mudou na spec:** AMB-026 ganha o complemento 2 (valor com expoente →
`tipo_invalido`); §4.1 ganha a frase; RN-002 ganha Aceite; §7 ganha o caso 50.

**Por quê:** não é como se escreve dinheiro; aceitar exigiria exceção à
contagem de casas como escritas. Alternativa descartada: aceitar e contar as
casas da quantia final.

**O que isso invalidou:** nada implementado ainda.

**Tasks afetadas:** nenhuma ainda (tasks.md não escrito); a task de RN-002 deve
cobrir o caso 50 do §7.

**Custo:** 2 arquivos (spec.md, DECISIONS.md).

---

## D-010 — Valores e somas exatos ao centavo (AMB-026, complemento) · `2026-12-11`

**Gatilho:** revisão adversarial da spec v1.0 (sessão 03): a spec pressupunha
contas exatas sem dizer; uma conta aproximada erra justamente nas fronteiras
(R$ 100,00 da nota, limite da categoria).

**O que mudou na spec:** §4.3 e AMB-026 ganham a frase "valores e somas são
exatos ao centavo, sem erro de arredondamento"; §7 ganha o caso 49. Nenhuma
regra de negócio muda: é explicitação.

**Por quê:** sem a frase, um implementador pode usar conta aproximada, e uma
soma de exatamente R$ 100,00 pode dar uma fração acima de 100, recusando uma
data que a regra aceita. Os números do caso 49 (5,12 + 71,51 + 23,37) foram
escolhidos por quebrarem a conta aproximada somada um valor após o outro, nessa
ordem; o exemplo inicial (33,33 + 33,33 + 33,34) não quebrava. Nenhum conjunto
quebra todas as formas de conta aproximada: o caso é uma amostra, a garantia é
a frase da spec. Correção: o primeiro registro desta entrada usou
26,35 + 7,11 + 66,54, que só quebra uma forma menos comum de somar.

**O que isso invalidou:** nada implementado ainda. Consequência para o plano:
representação monetária exata.

**Tasks afetadas:** nenhuma ainda (tasks.md não escrito); a task de RN-008 deve
cobrir o caso 49 do §7.

**Custo:** 2 arquivos (spec.md, DECISIONS.md).

---

## D-009 — Casas decimais contadas como escritas (AMB-026) · `2026-12-11`

**Gatilho:** revisão adversarial da spec v1.0 (sessão 03): o §4.1 definia casas
decimais pelo valor ("multiplicado por 100 dá inteiro"), mas a justificativa da
AMB-014 falava em erro de digitação, ideia sobre o que foi escrito.

**O que mudou na spec:** nova AMB-026 (de: pelo valor, 33.330 válido → para:
como escrito, 33.330 recusado). §4.1 reescrito; AMB-014 ganha complemento;
RN-002 ganha Aceite; §7 ganha o caso 48.

**Por quê:** três dígitos depois do ponto indicam erro de digitação; 33.330 pode
ser 333,30. Alternativa descartada: contar pelo valor.

**O que isso invalidou:** nada implementado ainda. Consequência para o plano: a
implementação precisa enxergar o valor como foi escrito no arquivo, não só a
quantia lida (zeros à direita se perdem numa leitura comum de número).

**Tasks afetadas:** nenhuma ainda (tasks.md não escrito); a task de RN-002 deve
cobrir o caso 48 do §7.

**Custo:** 2 arquivos (spec.md, DECISIONS.md).

---

## D-008 — Valor que não é texto aparece como veio na mensagem (AMB-025) · `2026-12-11`

**Gatilho:** revisão adversarial da spec v1.0 (sessão 03): as mensagens de
competência/início/fim inválidos citam o valor "como veio", sem dizer como
escrever um valor que não é texto.

**O que mudou na spec:** nova AMB-025 (de: indefinido → para: texto sem aspas;
outros tipos escritos como estão no arquivo; mesma mensagem, sem mensagem
própria de tipo inválido). RN-001 ganha a frase e dois Aceites; §7 ganha o
caso 47.

**Por quê:** o campo é inválido; a mensagem devolve o que foi recebido.
Alternativas descartadas: omitir o valor; mensagem nova de tipo inválido.

**O que isso invalidou:** nada implementado ainda.

**Tasks afetadas:** nenhuma ainda (tasks.md não escrito); a task de RN-001 deve
cobrir o caso 47 do §7.

**Custo:** 2 arquivos (spec.md, DECISIONS.md).

---

## D-007 — Ordem de verificação da entrada inteira segue a tabela (AMB-024) · `2026-12-11`

**Gatilho:** revisão adversarial da spec v1.0 (sessão 03): "os campos são
verificados na ordem em que aparecem" não dizia se na ordem da spec ou do
arquivo, nem se a presença vem antes do tipo no colaborador.

**O que mudou na spec:** nova AMB-024 (de: ordem ambígua → para: tabela da
RN-001 linha a linha; presença dos três campos do colaborador antes do tipo;
ordem do arquivo não importa). RN-001 reescrita nesse ponto, com dois Aceites
novos; §7 ganha o caso 46.

**Por quê:** segue a tabela como está, iguala colaborador e período, e a mesma
entrada dá sempre a mesma mensagem. Alternativas descartadas: campo a campo na
ordem da tabela; ordem do arquivo.

**O que isso invalidou:** nada implementado ainda.

**Tasks afetadas:** nenhuma ainda (tasks.md não escrito); a task de RN-001 deve
cobrir o caso 46 do §7.

**Custo:** 2 arquivos (spec.md, DECISIONS.md).

---

## D-006 — Valores nas mensagens no formato brasileiro com milhar (AMB-023) · `2026-12-11`

**Gatilho:** revisão adversarial da spec v1.0 (sessão 03): o formato
"`R$ 110,50`" não dizia se valores a partir de mil levam separador de milhar.

**O que mudou na spec:** nova AMB-023 (de: indefinido acima de mil → para:
`R$ ` + ponto de milhar + vírgula decimal + duas casas, ex. `R$ 1.480,00`; só
no texto, campos numéricos sem formatação). §4.3 e RN-011 atualizados; novo
Aceite na RN-011; §7 ganha o caso 45.

**Por quê:** é valor financeiro lido por pessoas; o formato brasileiro com
separadores é o esperado. Alternativa descartada: sem separador (`R$ 1480,00`).

**O que isso invalidou:** nada implementado ainda; exemplos existentes (abaixo
de mil) não mudam.

**Tasks afetadas:** nenhuma ainda (tasks.md não escrito); a task de RN-011 deve
cobrir o caso 45 do §7.

**Custo:** 2 arquivos (spec.md, DECISIONS.md).

---

## D-005 — Mensagem "id repetido" cita o id da primeira, como veio (AMB-022, complemento) · `2026-12-11`

**Gatilho:** revisão adversarial da spec v1.0 (sessão 03): com ids comparados
normalizados (D-004), a mensagem `id repetido: <id>` podia citar dois ids
escritos de forma diferente.

**O que mudou na spec:** AMB-022 ganha o complemento (de: `<id>` indefinido →
para: id da primeira despesa com aquele id, como veio). RN-003, tabela da
RN-007, Aceite da RN-003 e caso 44 do §7 atualizados.

**Por quê:** a normalização é só para comparar; a mensagem devolve o dado
recebido, e citar a primeira segue o padrão da duplicata. Alternativa
descartada: citar o id da própria despesa (repete o campo `id`).

**O que isso invalidou:** nada implementado ainda; exemplos antigos (ids
idênticos) continuam válidos.

**Tasks afetadas:** nenhuma ainda (tasks.md não escrito); a task de RN-003 deve
cobrir o caso 44 do §7.

**Custo:** 2 arquivos (spec.md, DECISIONS.md).

---

## D-004 — Ids comparados normalizados no id repetido (AMB-022) · `2026-12-10`

**Gatilho:** revisão adversarial da spec v1.0 (sessão 03): a RN-003 não dizia
como dois ids são comparados.

**O que mudou na spec:** nova AMB-022 (de: comparação indefinida → para:
minúsculas e sem espaços nas pontas, como a categoria; saída com o id como
veio). RN-003 ganha a regra e um Aceite; RN-006 passa a usar a mesma comparação
para "id diferente"; AMB-018 aponta para a AMB-022; §7 ganha o caso 44.
Correção junto: a AMB-021 e a RN-002 diziam, no registro da D-002, que o id era
comparado "exatamente como veio" — isso não tinha sido decidido e foi corrigido
para apontar para a AMB-022.

**Por quê:** o id, como a categoria, é um dado único; `D-003` e `d-003` são o
mesmo id. Alternativa descartada: comparação exata.

**O que isso invalidou:** nada implementado ainda. Ids que diferem só em
maiúsculas ou espaços passam a gerar `id_repetido` (e deixam de ser comparados
como duplicata).

**Tasks afetadas:** nenhuma ainda (tasks.md não escrito); as tasks de RN-003 e
RN-006 devem incluir o caso 44 do §7.

**Custo:** 2 arquivos (spec.md, DECISIONS.md).

---

## D-003 — "Espaço" é qualquer caractere em branco (AMB-021, complemento) · `2026-12-10`

**Gatilho:** revisão adversarial da spec v1.0 (sessão 03): "espaço" não era
definido nem na regra de texto vazio (AMB-021) nem na normalização da categoria
(AMB-013/RN-004).

**O que mudou na spec:** AMB-021 ganha o complemento (de: "espaço" indefinido →
para: espaço, tabulação, quebra de linha e similares). AMB-013 ganha nota de
complemento; RN-004 e §4.1 citam a definição; Aceites da RN-002 e RN-004 e casos
42 e 43 do §7.

**Por quê:** o campo precisa ter conteúdo; linha em branco ou tabulação não é
conteúdo. Alternativa descartada: só o caractere de espaço comum.

**O que isso invalidou:** nada implementado ainda. Categoria com tabulação ou
quebra de linha nas pontas, que numa leitura literal seria recusada, agora é
reconhecida; texto só com esses caracteres agora é vazio.

**Tasks afetadas:** nenhuma ainda (tasks.md não escrito); as tasks de RN-002 e
RN-004 devem incluir os casos 42 e 43 do §7.

**Custo:** 2 arquivos (spec.md, DECISIONS.md).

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
