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

**Meu procedimento de verificação:** <o que você de fato fazia — não o que
deveria ter feito>

**Li o diff inteiro em que porcentagem das entregas?** <seja honesto; a
honestidade aqui vale ponto e a maquiagem custa>

**O que aceitei sem verificar direito, e o que me custou:**

**Testes: quem escreveu, e como você sabe que eles testam a coisa certa?**
<teste escrito pelo mesmo agente que escreveu o código passa com muita facilidade>

---

## O envelope

*A mudança de requisito do Dia 2.*

**Quantos arquivos toquei na mão:** `<n>`
**Quanto tempo levou:** `<...>`
**Diff de absorção:** `<n> arquivos, +<n>/-<n> linhas` (`git diff <hash-antes> HEAD --stat`)

**Absorveu de graça:** <o que a arquitetura já suportava e por quê>

**Resistiu:** <o que teve que ser quebrado e por quê>

**Ordem em que fiz:** <spec → tasks → código? ou código → spec? seja honesto:
a correção vê os timestamps dos commits de qualquer forma>

**Se eu tivesse escrito a spec original sabendo desta mudança:**

**O que a spec me poupou, em concreto:**

---

## Fechamento

**Para qual tamanho de projeto isto valeu a pena?**

**Para qual não valeria?**

**O que eu faria diferente:**

**A coisa mais desconfortável que aprendi sobre como eu trabalho com IA:**
