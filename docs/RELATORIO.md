# Relatório — Desafio SDD

**Aluno:** Gean Brandao · **Repositório:** https://github.com/geanbrandao/sdd-desafio · **Data:** 18/12/2026

> Isto não é redação. São **evidências**. Toda afirmação deve vir acompanhada de
> arquivo, hash de commit ou trecho de sessão exportada. Um parágrafo bonito sem
> evidência vale menos que uma frase curta com um hash.
>
> Vale 20 dos 100 pontos, e é a seção que mais separa notas.

---

## Delegação

*O que você fez, o que o Claude fez, e por que dividiu assim.*

O trabalho foi feito em 17 sessões do Claude Code, todas exportadas em
`docs/sessions/00` a `16`. Uma sessão orquestradora (exportada em
`16-orquestracao.md`) escreveu os prompts e conferiu cada entrega; as sessões
executoras (01 a 15) foram abertas por mim, uma por bloco de trabalho, com
prompts curtos que só apontam para spec, plan e tasks. Cada prompt e o resultado
de cada sessão estão em `docs/ORQUESTRACAO.md` (tabela "Registro" e seção
"Prompts").

**A divisão:**

| Atividade | Quem | Por quê |
|---|---|---|
| Identificar ambiguidades | Claude levantou; a orquestradora e a revisão adversarial acharam o que faltou | A sessão 01 listou 16 pontos cruzando a política com `despesas-exemplo.json` (`01-ambiguidades.md`, linhas 36–95). A orquestradora achou mais 6 sem decisão depois da 01, que viraram a pauta da 02 (AMB-016..019). A sessão 03, que não participou da spec, achou mais 9 (AMB-020..028, D-001..D-015). No envelope, a sessão 11 levantou AMB-029..040. |
| Decidir as ambiguidades | Eu, uma por uma | As 40 AMB, D-033, D-034, o item C fora de escopo e a opção A da suíte (sessão 12, linha 1803). As respostas estão nos exports: por exemplo `01-ambiguidades.md` linhas 731 (limite por categoria e dia), 824 (sem NF o dia inteiro é recusado), 1068 (diária é a data), 1812 (duplicata mantém a primeira); `11-envelope-spec.md` linhas 759, 789, 1086, 1372. |
| Escrever a spec | Claude redigiu a partir das minhas respostas | Cada decisão virou um commit `docs(spec)` (14 na sessão 01, 17 na 02, 20 na 03, 16 na 11), cada um depois do meu ok. O que eu conferia nessas paradas está em "Diligência". |
| Desenhar a arquitetura | Claude propôs; eu escolhi a stack e a interface de erro | Na sessão 04 escolhi Python depois de comparar com Go e Docker (`04-plan.md`, linhas 153–217) e a opção B para erro de comando × erro de execução (linha 262, virou D-016). O restante do plan (núcleo puro, `Decimal` a partir do texto, DT-001..012) é proposta do Claude. |
| Implementar | Claude, uma task por commit, com parada para o meu ok antes de cada commit | Sessões 06–10 (T-001..T-023) e 13–15 (T-024..T-034). Prompt reutilizado: `ORQUESTRACAO.md`, P-IMPL. |
| Escrever testes | Claude, na mesma sessão do código | Um teste por item de Aceite e por caso do §7 (`plan.md` §6). O risco de o mesmo agente escrever código e teste foi coberto pelo `test_rastreabilidade`, que lê a spec e o `tasks.md` e exige os nomes do Aceite (T-023, `126abdd`..`6694732`). |
| Absorver o envelope | Claude, pela ordem spec → plan → tasks → código; eu decidi as 12 ambiguidades da v4 | Sessões 11 a 15. Detalhe no bloco "O envelope". |

**Uma divisão que eu propus e não foi seguida.** Na sessão 00 sugeri manter um
arquivo de controle não versionado, lido só pela orquestradora, "assim fica
parecendo mais que cada sessão atuou de forma independente"
(`00-exploracao-e-fluxo.md`, linhas 158–170). O Claude discordou: seria uma
segunda fonte da verdade fora da spec e uma trilha montada para parecer outra
coisa (linhas 172–200). Aceitei, e a orquestração foi declarada em
`docs/ORQUESTRACAO.md` (`981716c`).

**Onde deleguei e me arrependi:** em não ter dividido o trabalho desde a
primeira sessão de spec. A sessão 01 decidiu as 15 ambiguidades da política
de uma vez: foi longa e textual demais (2.533 linhas, de 08/12 15h39 a 10/12
15h22; commits `5df5e9f`..`53ed047`). O excesso aparece no próprio export: perdi o fio
entre AMB-9 e AMB-10 (linha 1294) e precisei pedir "uma coisa de cada vez.
Para de perguntar um monte de coisa junta" (linha 1395). Fora isso, não me
arrependi de nenhuma delegação.

**Onde não deleguei e deveria ter delegado:** abrir as sessões executoras.
Abri cada uma à mão, colei o prompt da orquestradora, acompanhei, dei o ok das
paradas, fiz o `/export` e o commit, e voltei à orquestradora para a
conferência. Isso poderia ter sido automatizado: a orquestradora disparando
subagentes para cada sessão e recebendo de volta as perguntas e dúvidas deles,
para que eu desse o aval na sessão principal. As decisões continuariam comigo.
O que ficou em aberto desde a sessão 00 é o que o `/export` registra de um
subagente (`00-exploracao-e-fluxo.md`, linhas 210–218): ele precisaria ser
conferido antes de trocar sessões por subagentes.

**Usei subagentes / skills / MCP / hooks?** Não usei subagentes, workflows,
hooks nem MCP: a divisão foi por sessões abertas à mão, porque cada sessão precisava
ter o seu export (`00-exploracao-e-fluxo.md`, linhas 162–170). Usei a memória do Claude Code para correções de
forma de trabalho que se repetiam entre sessões: "uma pergunta por vez", depois
de eu reclamar de perguntas em lote (`01-ambiguidades.md`, linhas 1395–1406;
memória gravada na linha 1439); "não extrapolar casos" (`03-revisao-spec.md`,
linha 2861); "cache .pyc do Python 3.9" (`08-impl-recusa-individual.md`, linha
1606). As memórias ficam fora do repositório; nenhuma regra de negócio foi
para lá.

---

## Descrição

*Como você transformou requisito ambíguo em requisito verificável.*

A política do RH não fala de precisão de valores. O exemplo traz `d-011` com
R$ 33,333. Escolhi a AMB-014 → AMB-026 (casas decimais) porque a primeira
versão parecia resolvida e não estava. Além disso, a decisão final contraria a
recomendação do agente.

**Versão 1 (minha primeira escrita):** a decisão da AMB-014 (`4583b7f`, 09/12,
sessão 01) e a forma de contar as casas, escrita depois no §4.1 (`cf93921`,
10/12, sessão 02):
> ```
> AMB-014 — Decisão: um valor com mais de duas casas decimais é erro de formato
> da despesa (AMB-012). A despesa é recusada e a saída informa o problema;
> nenhum arredondamento ou truncamento é feito. [...]
> Justificativa: um valor assim indica erro de digitação (ex.: vírgula no lugar
> errado), e não cabe ao sistema arredondar algo que pode gerar um valor
> incorreto [...]
>
> §4.1 — Um valor tem até duas casas decimais quando, multiplicado por 100, dá
> um número inteiro (54.9 e 89 são válidos; 33.333 não é).
> ```

**Versão final** (`10f687a`, 11/12, sessão 03; texto atual de `spec.md` §4.1 e
AMB-026):
> ```
> §4.1 — Um valor tem até duas casas decimais quando, como está escrito no
> arquivo de entrada, tem no máximo dois dígitos depois do ponto decimal,
> contando zeros à direita (AMB-026): 54.9, 54.90 e 89 são válidos; 33.333 e
> 33.330 não são.
>
> AMB-026 — Decisão: as casas decimais são contadas como estão escritas no
> arquivo de entrada, incluindo zeros à direita. [...] Exemplos: 54.9, 54.90 e
> 89 são válidos; 33.333, 33.330 e 45.000 são recusados com "valor com mais de
> duas casas decimais".
> Justificativa: três dígitos depois do ponto indicam erro de digitação, e o
> zero no fim não garante a quantia: quem escreveu 33.330 pode ter querido
> dizer 333,30. O sistema não adivinha; a despesa é recusada para ser corrigida.
> ```

**O que estava ambíguo:** a versão 1 tinha duas peças que apontavam para lados
diferentes. A regra do §4.1 conta as casas **pelo valor** ("multiplicado por
100 dá inteiro"), e por ela 33.330 vale 33,33 e é aceito. A justificativa da
AMB-014 fala em **erro de digitação**, que é uma ideia sobre o que foi escrito,
e por ela 33.330 seria recusado. As duas só divergem com zeros à direita, e
nenhum dos 14 valores de `despesas-exemplo.json` tem três casas terminando em
zero. Por isso o exemplo não expunha o conflito.

**Como percebi:** não fui eu que percebi primeiro. A sessão 03 foi uma revisão
adversarial feita por uma sessão que não tinha escrito a spec. Ela apontou o
conflito (`03-revisao-spec.md`, linhas 112–116) e montou a tabela das duas
leituras (linhas 2120–2167). Ela também **recomendou a leitura pelo valor**,
que era a já escrita, por coerência com a duplicata (AMB-019, que compara 45 e
45.00 como quantia). Discordei: "e se com 33.330 ele quis dizer 333.30? na
minha visão é erro de digitação e deve ser corrigido. Então b." (linha 2170).

**O que mudou:** nova AMB-026; §4.1 reescrito; AMB-014 ganhou um complemento
apontando para a AMB-026; caso 48 no §7 (`33.330` → `valor_casas_decimais`);
entrada D-009 no `DECISIONS.md`.

**Commit da mudança:** `10f687a` (spec). A cadeia até o código:
- teste `test_caso48_zero_a_direita_terceira_casa` (`tests/test_casos_borda.py:188`);
- implementação `mais_de_duas_casas` (`reembolso/numeros.py:20`), que conta os
  dígitos no texto do número (`NumeroLido.literal`) e não na quantia;
- primeiro commit de código: `361fa50`, `feat(T-008)`.

---

## Discernimento

*Onde o Claude errou e você pegou.*

Antes dos casos, um dado honesto. Entre os erros do agente registrados nos
exports, só um foi detectado por mim (Caso 1). Os outros foram pegos pela
sessão orquestradora ou pelo próprio agente ao rodar alguma coisa (Caso 2 e
"Padrão"). A divisão do trabalho fez a conferência existir, mas na maior parte
das vezes ela foi feita por outro agente, não por mim.

### Caso 1 — Uma pergunta descartada em silêncio, que só existia no chat

**O que ele propôs:** na sessão 01, o agente montou uma lista de 16 candidatas
a ambiguidade, numeradas de 1 a 16 (`01-ambiguidades.md`, linhas 36–95). A
candidata 9 era "o +50% de viagem vale também para hospedagem?". Quando decidi
a AMB-008 (o sistema nunca aplica a ampliação de viagem), o agente
**descartou a candidata 9 sem dizer nada** e passou a numerar a candidata 10
(competência) como AMB-009 na spec. A conversa seguiu com duas numerações
misturadas.

**Por que estava errado:** são dois problemas.
1. A troca de numeração fez as minhas respostas apontarem para a pergunta
   errada.
2. A razão do descarte ("com a ampliação desligada, não importa a quais limites
   ela se aplicaria") era uma decisão de escopo que só existia no chat. É
   exatamente a regra 2 do desafio. Se um dia a entrada passar a informar a
   viagem, a pergunta volta, e nada na spec diria isso.

**Como eu detectei:** no começo da sessão eu estava respondendo várias
ambiguidades na mesma mensagem e senti que os assuntos estavam se misturando e
que estávamos perdendo o foco. Foi aí que estranhei a numeração: "Eu tinha
respondido a AMB-10 mas vc add a AMB-9? Podemos confirmar em qual ambiguidade
paramos e como estamos?" (linha 1294). O agente admitiu: "A confusão foi minha:
usei duas numerações diferentes [...] A candidata 9 [...] perdeu o sentido
depois da AMB-008 e não foi registrada" (linhas 1298–1307). Perguntei então se
o salto estava registrado: "Ficou registrado que pulamos a '(+50% vale para
hospedagem?)' e pq?" (linha 1377). A resposta foi "Não, isso só aparece aqui no
chat" (linha 1379).

**O que eu fiz:**
1. Mandei registrar o descarte. Ele virou a "Consequência" da AMB-008, no commit
   `963a2eb` (texto atual em `spec.md`, linha 855).
2. Mudei a forma de trabalhar: "uma coisa de cada vez. Para de perguntar um
   monte de coisa junta [...] Espera o meu ok para seguir" (linha 1395). Isso
   virou uma memória do Claude Code, gravada na linha 1439 e lida pelas sessões
   seguintes (por exemplo `03-revisao-spec.md`, linha 38, e
   `12-envelope-plan-tasks.md`, linha 88).
3. Daí em diante, as ambiguidades das sessões 03 e 11 foram decididas uma por
   vez, com um commit cada.

**Onde está a evidência:** `docs/sessions/01-ambiguidades.md`, linhas
1294–1330 e 1377–1406; commit `963a2eb`.

### Caso 2 — Fato falso dito com confiança: "python3 já vem no macOS"

**O que ele propôs:** o plan 1.0 (sessão 04) fixou Python 3.10+ com a
justificativa "`python3` já vem no macOS" (`04-plan.md`, linhas 170 e 462;
DT-001, linha 694). Na tabela de riscos, "máquina do avaliador com Python <
3.10" aparece com probabilidade **baixa** (linha 1133).

**Por que estava errado:** o `python3` do sistema no macOS é o 3.9.6
(`/usr/bin/python3`). O meu funcionava porque é o do Homebrew (3.14). Um
avaliador num Mac sem Homebrew seguiria o README e falharia na primeira linha,
o que custaria o critério 5 e a penalidade de README que não roda.

**Como foi detectado:** **não fui eu.** A sessão orquestradora, na conferência
da sessão 04, rodou as duas versões na máquina: "Conferi nesta máquina:
/usr/bin/python3 → Python 3.9.6 [...] /opt/homebrew/bin/python3 → 3.14.4"
(`16-orquestracao.md`, linhas 1032–1036). No mesmo trecho, a orquestradora
escreveu que eu tinha pego o erro (linha 1040). Não é verdade, e registro aqui
como foi.

**O que eu fiz:** aprovei a correção como passo 0 da sessão 05: mínimo
Python 3.9 e suíte rodada com `/usr/bin/python3` (`d512716`, DT-001 do
`plan.md` 1.1). Daí em diante, cada conferência rodou a suíte no 3.9.6 e no
3.14, e o `CLAUDE.md` passou a proibir recursos posteriores ao 3.9.

**Onde está a evidência:** `docs/sessions/04-plan.md`, linhas 170, 462 e 1133;
`docs/sessions/16-orquestracao.md`, linhas 1032–1040; commit `d512716`.

**Padrão que eu notei:** o agente às vezes assume como certas coisas que, para
mim, eram obviamente erradas. O exemplo mais claro: na sessão 03, ele
recomendou tratar `D-003` e `d-003` como ids diferentes (comparação exata,
`03-revisao-spec.md`, linhas 1085–1118). Para mim é o mesmo id digitado de
outro jeito, e foi o que decidi: "D-003 e d-003 ta meio na cara que esses 2 são
iguais" (linha 1121; AMB-022, `284d69e`, D-004). O mesmo aconteceu com as casas
decimais (bloco Descrição): ele recomendou aceitar 33.330 como 33,33, e eu
recusei por ser erro de digitação. Nos dois casos, a recomendação vinha com uma
justificativa coerente (coerência com a descrição e o fornecedor; coerência com
a duplicata), e por isso o erro não aparecia na justificativa e sim no
exemplo.

Outros erros do agente, registrados nos exports e no `DECISIONS.md`:
- **Regra escrita sem decisão.** Na AMB-021, o agente escreveu que o id era
  comparado "exatamente como veio" antes de eu decidir isso. Ele mesmo achou o
  problema num grep depois da minha decisão e corrigiu em `284d69e` (D-004;
  `03-revisao-spec.md`, linhas 1124–1164 e 3530).
- **Exemplo numérico que não provava nada.** O primeiro exemplo do caso 49
  (26,35 + 7,11 + 66,54) não quebrava a forma comum de soma aproximada. O agente
  percebeu ao rodar o Python e trocou o exemplo em `9507715` (D-010;
  `03-revisao-spec.md`, linhas 2520–2547).
- **Teste de rastreabilidade fraco.** O teste aceitava um teste por ID, e a
  RN-001 saiu de `PENDENTES` com 6 dos cerca de 20 testes do seu Aceite. A
  orquestradora achou isso depois da sessão 06 (`16-orquestracao.md`, linha
  1436), e a correção veio com a T-023 (`126abdd`..`6694732`).
- **Erros da própria orquestradora.** Ela contou "14/14" testes quando eram
  13/13 (`16-orquestracao.md`, linha 1856) e rodou o README a partir de `/tmp`,
  e não da raiz do repositório (linha 4251). As duas vezes ela mesma corrigiu.

---

## Diligência

*O que você verificou antes de aceitar.*

**Meu procedimento de verificação:** a minha aposta foi na estrutura, não na
inspeção item por item. Se o que deveria ser feito estava bem estruturado
(spec, plan, tasks com Aceite, prompt curto), eu não via necessidade de
intervir em cada passo. Onde senti dificuldade, mandei dividir. Conferi as
respostas dentro do possível e confiei na sessão orquestradora, porque é para
isso que ela serve. O resto vem com o uso, pegando os problemas durante os
testes. Também pesou a linguagem: numa linguagem que eu domino, tenho mais
interesse em acompanhar a execução e olhar o código a fundo. Com Python, que
não me interessa, deleguei as decisões de código.

Na prática, a verificação ficou em três camadas:

| Camada | O que era conferido | Evidência |
|---|---|---|
| Eu, nas paradas | O resumo que o agente mostrava antes de cada commit: testes criados, resultado da suíte e arquivos tocados (passo 4 do P-IMPL, `ORQUESTRACAO.md`). Nas sessões de implementação (06–10, 13–15) dei 46 respostas nas paradas; **40 foram só "ok", "pode", "sim" ou "pode commitar"**. As 6 restantes foram perguntas ou decisões, todas nas sessões 08 e 13 (abaixo). | `06-impl-fundacao.md`, linhas 126, 288, 480, 761; `10-impl-saida-cli-readme.md`, linhas 341, 535, 864, 1205, 1443, 1743 |
| A orquestradora, depois de cada sessão | Suíte rodada no 3.9.6 e no 3.14; script de conferência do Aceite (ex.: 106/106 na 08, 273/278 na 15, com os 5 faltantes substituídos de propósito); README seguido num clone limpo (depois da 10 e da 15); as três saídas do §4.3 recalculadas à mão (depois da 11). | `ORQUESTRACAO.md`, tabela "Registro", linhas 08–15 |
| A própria suíte | `test_rastreabilidade` exige teste para toda RN, todo caso do §7 e todo nome do Aceite de task `[x]` (T-023); `test_exemplo` compara a saída com o §4.3. | `tests/test_rastreabilidade.py:104–136`; `6694732` |

**As vezes em que parei para perguntar** (as 6 que não foram "ok"):
- **T-010, normalização da categoria.** "Esse é aquele caso de normalizacao da
  categoria?" (`08-impl-recusa-individual.md`, linha 373). Em seguida escolhi
  antecipar a `DespesaValida` do plan (linha 404).
- **Troca da entrada-base dos testes (T-024).** "preciso ver os testes antes e
  depois da troca, para garantir que nenhum teste antigo começou a falhar"
  (`13-impl-envelope-arquivos-cli.md`, linha 399). Resultado: das 158 linhas,
  só mudaram as previstas (linhas 430–470).
- **Nome repetido depois de normalizado na política.** "Caso venha 2
  ocorrencias de categoria ou CC [...] uma em maiusculo e outra minuscula? S ou
  N?" (linha 920) e a decisão "o certo é erro no formato" (linha 933), que
  virou D-033.
- **Data repetida no câmbio.** "é arquivo fora do formato tbm. Duplicidade."
  (linha 1916), que virou D-034.

**O que não fui eu que pedi:**
- A comparação teste a teste da T-028 estava no prompt da orquestradora (P-14)
  e foi feita pela sessão 14 (linhas 762–870).
- O teste forçado a falhar (limite de alimentação trocado para R$ 90 para
  provar que os testes da RN-010 quebram) foi iniciativa do agente
  (`09-impl-calculo.md`, linhas 1365–1368).
- A orquestradora sugeriu que eu fizesse ao menos uma pergunta concreta na 07,
  "mostra o teste do 33.330" (`16-orquestracao.md`, linhas 1895–1898). Não
  fiz: as cinco respostas da 07 foram "aprovado", "pode" e "pode commitar"
  (`07-impl-validacao.md`, linhas 113, 753, 1145, 1555, 1919).
- Um erro meu de operação: respondi a uma decisão da sessão 07 ("A") na janela
  da orquestradora enquanto a 07 rodava. A orquestradora alterou o
  `ORQUESTRACAO.md` com base nisso, e eu pedi para desfazer: "Errei a janela"
  (`16-orquestracao.md`, linhas 1720 e 1902–1928). Nada foi commitado.

**Li o diff inteiro em que porcentagem das entregas?**
- **Código: 0%.** Não olhei o código, pelo motivo acima. A confiança no código
  vem da suíte, da conferência da orquestradora e do README rodado em clone
  limpo, não da minha leitura.
- **Spec: quase tudo.** Precisei ler e conferir quase todas as entregas de
  spec por causa dos problemas que apareceram: a numeração trocada e a decisão
  que só existia no chat (Discernimento, Caso 1), e as recomendações do agente
  de que discordei (AMB-022, AMB-026).

**O que aceitei sem verificar direito, e o que me custou:** dois casos.
1. **O plan 1.0 (sessão 04).** Aceitei Python 3.10+ com a justificativa "já vem
   no macOS". O Python do sistema é o 3.9.6, e a orquestradora achou o erro na
   conferência. Custo: um passo 0 na sessão 05 (`d512716`) e, daí em diante,
   rodar toda conferência no 3.9.6 e no 3.14.
2. **As T-001 a T-004 (sessão 06).** Dei quatro "ok" (`06-impl-fundacao.md`,
   linhas 126, 288, 480 e 761) sem notar que o `test_rastreabilidade` aceitava
   um teste por regra, e a RN-001 saiu de `PENDENTES` com 6 dos cerca de 20
   testes do Aceite. A orquestradora achou isso depois. Custo: a T-023, um passo
   0 na sessão 07 com três commits (`126abdd`, `de45979`, `6694732`) antes de
   seguir.

Nos dois casos, o custo foi o erro ter sido pego por outra camada de controle,
a orquestradora, e não pela sessão que o produziu. Para mim isso é o desenho
funcionando: a orquestradora existe para isso. O outro lado é que, sem ela,
os dois erros teriam passado pelo meu "ok".

**Testes: quem escreveu, e como você sabe que eles testam a coisa certa?**
Todos foram escritos pelo Claude, na mesma sessão do código. O risco de o teste
"passar com facilidade" foi atacado pela estrutura, não por eu ler cada teste:
- o P-IMPL manda escrever os testes **antes** do código, com os nomes exatos do
  Aceite e os números da spec, "não a partir do código" (passo 1);
- o `test_rastreabilidade` liga cada RN, caso do §7 e nome do Aceite a um
  teste existente, e falha se faltar algum (DT-011, T-023);
- três provas de que os testes falham quando deveriam: o limite trocado para
  R$ 90 (sessão 09), a suíte com dois testes vermelhos logo depois da spec 1.2,
  antes de qualquer código (sessão 11, `test_exemplo` e `test_rastreabilidade`;
  `ORQUESTRACAO.md`, tabela "Registro", linha da sessão 11), e a comparação antes/depois da troca
  da entrada-base (sessão 13);
- `test_exemplo` compara a saída inteira com o §4.3, que a orquestradora
  recalculou à mão (238.10, 1143.26, 373.76).

O limite disso: o que o Aceite da task não cita, nenhum teste exige. Foi
assim que a RN-001 saiu de `PENDENTES` com 6 dos seus cerca de 20 testes
(Discernimento, "Outros erros").

---

## O envelope

*A mudança de requisito do Dia 2.*

A v4 da política (`exemplos/envelope/00-ENVELOPE-LACRADO.md`) trouxe três
itens: A, limites por centro de custo lidos de arquivo; B, despesa em moeda
estrangeira com taxa de câmbio; C, fila de aprovação manual, opcional. O
envelope chegou com o sistema base pronto: 23 tasks `[x]`, 158 testes, README
conferido num clone limpo (`cb1d094`, 17/12 13:27).

**Quantos arquivos toquei na mão:** `0`. Todos os 49 arquivos do diff de
absorção foram alterados pelas sessões 11 a 15, a partir da spec atualizada e
das tasks T-024..T-034. A minha parte foi decidir: AMB-029..040, o item C fora
de escopo, a opção A da suíte, D-033 e D-034.
**Quanto tempo levou:** não houve "chegada" num horário: recebi o envelope
junto com o resto do material do desafio, e não às 10h do Dia 2. Os arquivos
do envelope só entraram no repositório depois de o sistema base estar pronto. O tempo, então, é o do git:
os arquivos do envelope foram commitados em 17/12 13:53 (`0155d39`), e a última
task da Fase 5 foi fechada em 18/12 13:12 (`eef31fe`). São 50 commits, com uma
noite no meio: a spec 1.2 levou cerca de 3h (17/12, 13:53–16:44), e plan, tasks
e código levaram cerca de 4h (18/12, 09:21–13:12).
**Diff de absorção:** `git diff cb1d094 4a87f8f --stat`, 49 arquivos,
+16.765/−561. A maior parte são exports de sessão (`docs/`, +12.248). Por área:

| Área | Arquivos | Linhas |
|---|---|---|
| `spec.md` (1.1 → 1.4) | 1 | +556 / −114 |
| `DECISIONS.md` (D-017..D-034) | 1 | +504 |
| `plan.md` (1.1 → 1.4) | 1 | +402 / −174 |
| `tasks.md` (T-024..T-034) | 1 | +338 / −31 |
| Código (`reembolso/`) | 12 (10 alterados, 2 novos) | +605 / −80 |
| Testes (`tests/`) | 20 | +1.773 / −141 |
| `README.md` e `CLAUDE.md` | 2 | +54 / −21 |
| Dados do envelope (`exemplos/envelope/`) | 5 | +285 |

Os 50 commits se dividem assim: 20 `docs(spec)`, 3 `docs(plan)`,
6 `docs(tasks)`, 8 `feat(T-0NN)`, 2 `test(T-0NN)`, 1 `docs(T-034)`, mais
5 exports e 5 registros da orquestração. Para cada linha de código adicionada, foram
adicionadas 1,8 linha de spec e `DECISIONS.md` e 2,9 linhas de teste.

**Absorveu de graça:**
- **O núcleo puro, com um módulo por passo do §8 (DT-005).** A política virou
  um parâmetro do núcleo, e a conversão de moeda entrou como um passo antes do
  limite. No código foram 605 linhas adicionadas e só 80 removidas, somando todos os
  módulos. O maior crescimento foi em `politica.py` (+197) e no novo
  `cambio.py` (+121).
- **A suíte apontou o que faltava antes de qualquer código.** Logo depois da
  spec 1.2, ainda sem código novo, a suíte tinha 2 falhas esperadas:
  `test_exemplo`, que compara com o novo §4.3, e `test_rastreabilidade`, que
  apontava RN-014, RN-015 e os casos 55–79 sem teste (`ORQUESTRACAO.md`, tabela
  "Registro", sessão 11). É o DT-011 funcionando como lista de trabalho.
- **A política padrão reproduz a v3.** Na comparação da T-028, ~180 testes
  antigos passaram contra o código novo, e as 4 mudanças estavam previstas em
  "Muda" ou "Substitui" (sessão 14, linhas 762–870).

**Resistiu:**
- **O DT-006 (política em constantes no código) caiu.** Entraram DT-013 a DT-016
  (política e câmbio lidos de arquivo, caminhos padrão, taxa vigente) no plan
  1.2 (`25a8d66`).
- **A entrada-base dos testes usava `CC-ENG-PLATAFORMA`.** Com a v4, esse centro
  de custo passou a ter limites próprios e perdeu a hospedagem. Cerca de 25
  testes do núcleo só passavam por causa disso. A correção foi levar a
  entrada-base para um centro de custo fora da política (D-022, T-024,
  `e11f34d`).
- **O exemplo do §4.3 mudou de 472.10 para 238.10** (D-031), porque o
  `despesas-exemplo.json` é do `CC-ENG-PLATAFORMA`. Cinco nomes de
  teste foram substituídos, cada um com a sua entrada D (conferência da sessão
  15, `ORQUESTRACAO.md`), e o `test_rastreabilidade` passou a
  aceitar a substituição registrada (`e2bd4e7`).

**Ordem em que fiz:** spec → plan → tasks → código, pelo git:
- spec 1.2: 17 commits `docs(spec)` de 17/12 14:53 a 16:44
  (`f582446`..`2ac5e08`);
- plan 1.2 em 18/12 09:21 (`25a8d66`) e tasks em 09:28 (`e2bd4e7`);
- primeiro código em 09:35 (`e11f34d`).

As duas lacunas achadas no meio da implementação entraram pelo mesmo caminho:
- **D-033:** spec `71de190` → plan `d61e264` → tasks `0ec67c2` →
  `feat(T-025)` `5063796`.
- **D-034:** achada depois do commit da T-026. Spec `205ee44` → plan `feca23d`
  → tasks `84be76a` → `feat(T-027)` `d836ce4`.

As 12 ambiguidades novas (AMB-029..040) e o item C fora de escopo foram decididos
por mim na sessão 11 (`11-envelope-spec.md`).

**Se eu tivesse escrito a spec original sabendo desta mudança:** teria feito
mais coisas à mão e tomado mais decisões de negócio na spec original, em vez
de deixar que elas aparecessem depois.

**O que a spec me poupou, em concreto:** decidir outras coisas durante a
implementação. Com a v4 decidida e escrita na spec 1.2 antes de qualquer
código, as sessões de implementação (13 a 15) só voltaram a mim duas vezes
por regra de negócio (D-033 e D-034). Nas duas, a decisão entrou pela spec
antes do código. Em número: 0 arquivos editados à mão; 8 commits `feat`,
2 `test` e 1 `docs(T-034)` saídos de tasks escritas a partir da spec.

---

## Fechamento

**Para qual tamanho de projeto isto valeu a pena?** Para este, não. Achei
muito trabalho, e chato, para o tamanho do problema.

**Para qual não valeria?** Para um projeto do tamanho deste: uma CLI que lê
um JSON e aplica um punhado de regras. 17 sessões, cerca de 170 commits e mais de
35 mil linhas de export para esse escopo foi desproporcional para mim.

**O que eu faria diferente:** dividir o trabalho desde o início. A sessão 01,
com as 15 ambiguidades numa conversa só, foi a mais confusa (Delegação e
Discernimento, Caso 1). E automatizar a abertura das sessões pela
orquestradora, com subagentes (Delegação).

**A coisa mais desconfortável que aprendi sobre como eu trabalho com IA:** eu
já trabalho com IA todos os dias, no profissional e no pessoal, delegando e
analisando. Por isso achei o desafio maçante e não tive muito interesse. O
desconforto é que isso aparece no próprio trabalho: 40 de 46 paradas de
implementação respondidas com "ok", nenhum diff de código lido, e os dois erros
que aceitei sem verificar pegos pela orquestradora, não por mim (Diligência).
Quando o assunto não me interessa, a minha verificação passa a depender da
estrutura que montei, e não da minha atenção.
