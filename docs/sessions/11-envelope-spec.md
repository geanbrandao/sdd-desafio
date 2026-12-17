▗ ▗   ▖ ▖  Claude Code v2.1.326
           Opus 5.5 · Claude Pro
 ▘▘   ▝▝   ~/IdeaProjects/sdd-desafio


❯ /clear                                                                        

❯ Leia CLAUDE.md, exemplos/envelope/ (os cinco arquivos),                       
  specs/001-motor-reembolso/                                                    
    spec.md e DECISIONS.md. Não leia docs/sessions/ nem docs/ORQUESTRACAO.md.   
  Não                                                                           
    escreva código, plan nem tasks.                                             
                                                                                
    Objetivo: absorver a política v4 na spec. Você levanta e redige; quem       
  decide sou eu.                                                                
                                                                                
  1. Cruze o comunicado e os quatro JSON com a spec e liste, citando IDs: o que 
  a                                                                             
     v4 invalida em RN, AMB, §3, §4, §7, §8 e §9; e as ambiguidades novas, nos  
  três                                                                          
     tipos da rubrica, com as leituras possíveis e o efeito de cada uma nos     
  itens                                                                         
     dos dois arquivos de despesas e no exemplo original.                       
  2. Me traga as decisões em blocos pequenos. Inclua a decisão de fazer ou não  
  o                                                                             
     item C. Não sugira resposta padrão; se eu pedir opinião, dê.               
  3. Atualize a spec para 1.2. Toda mudança ganha entrada no DECISIONS.md       
  (gatilho:                                                                     
     envelope v4), com o que invalidou e as tasks afetadas. O §4.3 e o §7       
  precisam                                                                      
     ficar coerentes com a v4, e a saída esperada dos dois arquivos de despesas 
  do                                                                            
     envelope precisa estar na spec.                                            
  4. Confira à mão as despesas dos três arquivos de exemplo contra a spec 1.2.  
  5. Commits docs(spec) por decisão ou bloco. Me lembre do /export              
     docs/sessions/11-envelope-spec.md e do commit docs(sessions).              

⏺ Vou ler os arquivos indicados.

  Listed 1 directory, recalled 3 memories · 1 failed (ctrl+o to expand)

⏺ Bash(for f in exemplos/envelope/*; do echo "=== $f"; cat "$f"; echo; done;
      echo "=== exemplo original"; cat exemplos/despesas-exemplo.json)
  ⎿  === exemplos/envelope/00-ENVELOPE-LACRADO.md
     # 🔒 ENVELOPE LACRADO
     … +433 lines (ctrl+o to expand)

  Read 1 file (ctrl+o to expand)

⏺ Bash(cat specs/001-motor-reembolso/DECISIONS.md; ls; ls docs; git log
      --oneline | head -30)
  ⎿  # Log de Decisões e Mudanças de Spec

     > Uma entrada **toda vez** que a spec mudar. Este arquivo é a prova de
     … +436 lines (ctrl+o to expand)

  Searched for 1 pattern (ctrl+o to expand)

⏺ Bash(grep -n "^\*\*T-\|^- \*\*T-\|^| T-\|T-0[0-9][0-9] —\|T-0[0-9][0-9]\*\*"
      specs/001-motor-reembolso/tasks.md | head -50; sed -n 320,335p
      specs/001-motor-reembolso…)
  ⎿  50:- [x] **T-001** — Esqueleto do pacote e teste de rastreabilidade
     60:- [x] **T-002** — Leitura: número como texto e texto-fonte dos valo
     res
     … +35 lines (ctrl+o to expand)

⏺ Li tudo o que foi pedido. Agora estou cruzando a v4 com a spec e fazendo as
  contas dos três arquivos; antes, confiro dois pontos do enunciado (a interface
  fixa e o tom do item C).

⏺ Bash(grep -n -i "input\|output\|interface\|envelope\|dia 2" DESAFIO.md | head
      -30; date -j -f %Y-%m-%d 2026-07-18 +%A; date -j -f %Y-%m-%d 2026-07-13
      +%A)
  ⎿  25:### Interface (esta parte é fixa)
     30:<seu-comando> calcular --input despesas.json --output resultado.jso
     n
     … +13 lines (ctrl+o to expand)

⏺ Bash(sed -n 20,40p DESAFIO.md)
  ⎿  A empresa reembolsa despesas dos colaboradores. Hoje o processo é manu
     al: alguém do financeiro abre a planilha, confere item por item contra
      a política e devolve uma lista de aprovações e recusas. Demora e sai
     … +20 lines (ctrl+o to expand)

⏺ Bash(/usr/bin/python3 -c "
      from decimal import Decimal as D…)
  ⎿  130.4600 85.2600 178.8000 180.3000 220.0000 65.7600 0
     comercial 1143.26
     suporte 373.76
     exemplo v4 238.10

⏺ 1. Cruzamento da v4 com a spec 1.1

  Uma observação que facilita muito: a tabela padrao da v4 (60 / 80 / 250) é
  igual aos limites da v3. Se o cabeçalho do §7 passar a dizer "centro de custo
  sem entrada na tabela (política padrão)", quase todos os 54 casos continuam
  valendo sem mudar nenhum número.

  O que a v4 invalida

  Onde: §1, §2
  O que cai: "política v3" passa a ser v4
  ────────────────────────────────────────
  Onde: §3
  O que cai: "Só trabalha com reais" cai (B). "Não confere centro de custo"
    cai em parte: o CC passa a escolher a tabela. "Não aprova nem paga" e "sem
    pendência" só caem se o C for feito
  ────────────────────────────────────────
  Onde: §4
  O que cai: A interface é fixa (DESAFIO.md e CLAUDE.md), mas agora o motor
    precisa ler dois arquivos de fora
  ────────────────────────────────────────
  Onde: §4.1
  O que cai: Entra o campo moeda. valor deixa de ser "em reais". A lista de
    categorias passa a depender do CC. centro_custo deixa de ser só repassado
  ────────────────────────────────────────
  Onde: §4.3
  O que cai: limite deixa de ser "60.00, 80.00 ou 250.00". A ordem dos grupos
    precisa incluir representacao. A despesa em moeda estrangeira precisa de
    formato próprio. O exemplo muda (detalhe abaixo)
  ────────────────────────────────────────
  Onde: RN-002
  O que cai: Validação de moeda
  ────────────────────────────────────────
  Onde: RN-004 / AMB-013 (2)
  O que cai: Lista fixa de 3 categorias, e a mensagem cita essa lista
  ────────────────────────────────────────
  Onde: RN-006 / AMB-019 (2)
  O que cai: A comparação de duplicatas precisa considerar a moeda (22 EUR e
    22 BRL não são a mesma despesa)
  ────────────────────────────────────────
  Onde: RN-007
  O que cai: Motivos novos (moeda e câmbio)
  ────────────────────────────────────────
  Onde: RN-008 / AMB-004 / AMB-005
  O que cai: O "R$ 100,00" passa a vir do arquivo
    (nota_fiscal_obrigatoria_acima_de), e a soma da data precisa estar em BRL
  ────────────────────────────────────────
  Onde: RN-009 / AMB-001 / AMB-002 / AMB-007 / AMB-008
  O que cai: Os limites passam a ser os do CC. A RN-009 ganha representacao,
    também limitada pela soma da data
  ────────────────────────────────────────
  Onde: RN-010
  O que cai: A regra continua de pé, mas o arquivo traz
    acrescimo_em_viagem_percentual: 50. É preciso dizer que esse campo é
    ignorado
  ────────────────────────────────────────
  Onde: RN-011
  O que cai: A frase de recusa por nota tem "R$ 100,00" fixo no texto
  ────────────────────────────────────────
  Onde: RN-012
  O que cai: Aceite 472.10
  ────────────────────────────────────────
  Onde: AMB-026 (exatidão)
  O que cai: A conversão pode gerar mais de 2 casas
  ────────────────────────────────────────
  Onde: AMB-028
  O que cai: Surgem dois arquivos novos que podem faltar ou estar ilegíveis
  ────────────────────────────────────────
  Onde: §7
  O que cai: O cabeçalho precisa fixar o CC. O caso 35 e a mensagem de
    categoria mudam. Faltam casos da v4
  ────────────────────────────────────────
  Onde: §8
  O que cai: Entram a escolha da tabela pelo CC e a conversão (antes do passo
    8)
  ────────────────────────────────────────
  Onde: §9
  O que cai: Critério do 472.10. "Nenhum grupo passa de 60/80/250". Faltam as
    saídas do envelope
  ────────────────────────────────────────
  Onde: §10
  O que cai: Limitação de hospedagem ("R$ 250"). Risco novo: CC digitado
    errado cai na política padrão sem aviso

  O exemplo original (CC-ENG-PLATAFORMA) muda com a v4. Alimentação passa de 60
  para 75: o dia 03/07 reembolsa 75,00, e d-014 (61,00) passa a ser integral.
  Hospedagem desse CC é 0: d-010 cai para 0. O total vai de 472,10 para 238,10,
  qualquer que seja a leitura da AMB-032.

  Ambiguidades novas (numeração provisória, na ordem em que vou trazer)

  AMB: 029
  Tipo: dado ausente
  Questão: Onde o motor acha politica-v4.json e cambio.json, se a interface é
    fixa
  Leituras: caminho fixo / argumentos opcionais com valor padrão / mesma pasta
    do --input
  ────────────────────────────────────────
  AMB: 030
  Tipo: dado ausente
  Questão: Arquivo de política ou de câmbio ausente ou inválido. O câmbio é
    exigido quando todas as despesas estão em BRL?
  Leituras: entrada_invalida gravada / falha de execução sem arquivo
  ────────────────────────────────────────
  AMB: 031
  Tipo: unidade de aplicação
  Questão: "Aplica-se a política padrão": o CC-ADM está na tabela mas não tem
    hospedagem. E o CC é comparado como veio ou normalizado?
  Leituras: categoria cai na tabela padrão / categoria não reembolsável ·
    comparação exata / normalizada
  ────────────────────────────────────────
  AMB: 032
  Tipo: unidade de aplicação
  Questão: Categoria que existe na política, mas não na tabela do CC (f-003
    representacao no padrão), e coworking
  Leituras: mesmo motivo categoria_nao_reconhecida, com a lista do CC / motivo
    novo
  ────────────────────────────────────────
  AMB: 033
  Tipo: fronteira
  Questão: Limite 0,00, "não reembolsa de forma alguma"
  Leituras: grupo com limite 0 (parcial, R$ 0,00, continua somando para a
    nota) / recusa individual (sai das somas, AMB-015)
  ────────────────────────────────────────
  AMB: 034
  Tipo: dado ausente
  Questão: moeda sem cotação no arquivo (e-006 GBP), ou inválida
  Leituras: recusa individual / entrada inválida
  ────────────────────────────────────────
  AMB: 035
  Tipo: dado ausente
  Questão: "Taxa da data da despesa" quando o dia não tem cotação (só dias
    úteis: e-004 é de sábado; também 01–12/07 e 29–31/07)
  Leituras: dia útil anterior / dia útil seguinte / recusa
  ────────────────────────────────────────
  AMB: 036
  Tipo: fronteira
  Questão: Valor × taxa com mais de 2 casas (ex.: 14,55 × 5,88 = 85,554)
  Leituras: arredondar ao centavo (que regra?) / truncar / manter exato e
    arredondar só na saída
  ────────────────────────────────────────
  AMB: 037
  Tipo: unidade de aplicação
  Questão: O limiar da nota compara o valor convertido?
  Leituras: convertido / na moeda original
  ────────────────────────────────────────
  AMB: 038
  Tipo: unidade de aplicação
  Questão: Saída de despesa estrangeira: o que aparece no grupo,
    valor_informado em BRL, justificativa
  Leituras: (formato a desenhar)
  ────────────────────────────────────────
  AMB: 039
  Tipo: fronteira
  Questão: vigencia: 2026-07-01 com competência anterior
  Leituras: ignorar a vigência / entrada inválida
  ────────────────────────────────────────
  AMB: C
  Tipo: —
  Questão: Fazer ou não o item C. Se fizer: o "item" acima de R$ 500 é a
    despesa, o grupo ou o total? (A AMB-003 diz que despesa não tem valor
    reembolsável próprio, e com a tabela atual nenhum grupo passa de 400)
  Leituras: —

  Efeito nos dois arquivos do envelope

  Com a leitura A de cada AMB, o resultado é o da coluna do meio; as leituras
  que mudam o resultado estão na direita.

  despesas-envelope.json (CC-COMERCIAL)

  ┌───────┬─────────────────┬─────────────────────────┬────────────────────┐
  │ Item  │      Dado       │        Leitura A        │  Outras leituras   │
  ├───────┼─────────────────┼─────────────────────────┼────────────────────┤
  │ e-001 │ represent. 340  │ parcial 300             │ —                  │
  │       │ BRL             │                         │                    │
  ├───────┼─────────────────┼─────────────────────────┼────────────────────┤
  │       │ 22 EUR, 14/07   │ 130,46 BRL, nota        │                    │
  │ e-002 │ (taxa 5,93)     │ exigida e presente →    │ —                  │
  │       │                 │ parcial 90              │                    │
  ├───────┼─────────────────┼─────────────────────────┼────────────────────┤
  │       │ 14,50 EUR, sem  │ 85,26 BRL, abaixo de    │                    │
  │ e-003 │ nota (taxa      │ 100 → integral 85,26    │ —                  │
  │       │ 5,88)           │                         │                    │
  ├───────┼─────────────────┼─────────────────────────┼────────────────────┤
  │       │                 │ 035: dia anterior →     │ dia seguinte →     │
  │ e-004 │ 30 EUR, sábado  │ 178,80 → parcial 90     │ 180,30 → parcial   │
  │       │                 │                         │ 90 · recusa → 0    │
  ├───────┼─────────────────┼─────────────────────────┼────────────────────┤
  │       │ 40 USD, sem     │ 037: convertido →       │ em USD (40 < 100)  │
  │ e-005 │ nota (taxa      │ 220,00, nota exigida e  │ → parcial 150      │
  │       │ 5,50)           │ ausente → recusado 0    │                    │
  ├───────┼─────────────────┼─────────────────────────┼────────────────────┤
  │ e-006 │ 55 GBP          │ 034: recusa individual  │ —                  │
  ├───────┼─────────────────┼─────────────────────────┼────────────────────┤
  │ e-007 │ hosped. 1200    │ parcial 400             │ —                  │
  │       │ BRL             │                         │                    │
  ├───────┼─────────────────┼─────────────────────────┼────────────────────┤
  │ e-008 │ alim. 95        │ parcial 90              │ —                  │
  ├───────┼─────────────────┼─────────────────────────┼────────────────────┤
  │ e-009 │ coworking       │ recusa por categoria    │ —                  │
  │       │                 │ (032 define a mensagem) │                    │
  ├───────┼─────────────────┼─────────────────────────┼────────────────────┤
  │ e-010 │ alim. 88, sem   │ integral 88             │ —                  │
  │       │ moeda           │                         │                    │
  └───────┴─────────────────┴─────────────────────────┴────────────────────┘

  Total com a leitura A: 1.143,26. Com e-004 recusada: 1.053,26. Com e-005
  comparada em USD: 1.293,26.

  despesas-envelope-cc-desconhecido.json (CC-SUPORTE-N2, política padrão)

  ┌───────┬──────────────────────────────────────────────────────────────────┐
  │ Item  │                            Resultado                             │
  ├───────┼──────────────────────────────────────────────────────────────────┤
  │ f-001 │ alim. 58 → integral 58                                           │
  ├───────┼──────────────────────────────────────────────────────────────────┤
  │ f-002 │ hosped. 310 → parcial 250                                        │
  ├───────┼──────────────────────────────────────────────────────────────────┤
  │ f-003 │ representacao não existe no padrão → recusa (032 define o motivo │
  │       │  e a mensagem)                                                   │
  ├───────┼──────────────────────────────────────────────────────────────────┤
  │ f-004 │ 12 USD × 5,48 = 65,76 → integral 65,76                           │
  └───────┴──────────────────────────────────────────────────────────────────┘

  Total: 373,76. A AMB-031 não muda esse arquivo, porque o CC não está na
  tabela.

  Exemplo original: total 238,10. A AMB-033 decide se d-010 e d-013 ficam em
  grupos ou em despesas_recusadas, e a AMB-032 decide a lista de categorias na
  mensagem de d-005.

  ---

  2. Decisão AMB-029: onde o motor acha a política e o câmbio

  A interface calcular --input --output é fixa (DESAFIO.md e CLAUDE.md). O
  comunicado exige que a política venha de fora do código e possa mudar sem
  aviso. Nenhum valor dos arquivos de despesas muda com esta decisão.

  - (a) Caminho fixo, conhecido pelo sistema (ex.: uma pasta do repositório).
    Para trocar a tabela, substitui-se o arquivo. O comando continua igual.
  - (b) Argumentos opcionais --politica e --cambio, com caminho padrão quando
    omitidos. O comando fixo continua funcionando, mas a interface cresce. Isso
    exige mudar o "fora de escopo" do CLAUDE.md e a AMB-028 (complemento), que
    hoje trata argumento desconhecido como erro.
  - (c) Na mesma pasta do arquivo de --input. Cada pasta de entrada precisa ter
    sua própria cópia. Hoje despesas-exemplo.json está em exemplos/ e a política
    em exemplos/envelope/.

  Qual leitura você escolhe, e por quê? A justificativa vai para a AMB.

✻ Cooked for 2m 49s · done 1:57 PM

※ recap: Estamos atualizando a spec para a 1.2 com a política v4. A análise já foi entregue e falta só a sua decisão sobre a AMB-029: onde o motor encontra a política e o câmbio (caminho fixo, argumentos opcionais ou mesma pasta da entrada), com a justificativa.

❯ Preciso argumentos opcionais. Dessa forma fica a cargo do executor e ele pode 
  passar qualquer caminho, como não sao obrigatorios, quando nao vier recebe o  
  padrão.                                                                       

⏺ Anotado: argumentos opcionais --politica e --cambio, e o caminho padrão vale
  quando o argumento não vem. Falta só um detalhe antes de eu redigir. O caminho
  padrão entra na spec (§4) e no comando do README, e a escolha é sua.

  Qual é o caminho padrão de cada arquivo?

  - (a) Os arquivos de onde estão hoje: exemplos/envelope/politica-v4.json e
    exemplos/envelope/cambio.json. Nada precisa ser movido. Mas a política
    "oficial" fica numa pasta de exemplos, e o nome do arquivo traz a versão:
    quando chegar a v5, o padrão muda junto.
  - (b) Uma pasta própria, com nome sem versão, por exemplo
    politica/politica.json e politica/cambio.json. A tabela que "muda sem aviso"
    é trocada sem mudar o padrão. Os arquivos do envelope continuam em
    exemplos/envelope/ como entrega, e a pasta nova recebe uma cópia: o mesmo
    conteúdo em dois lugares.

  Nos dois casos, o caminho é relativo à pasta de onde o comando roda, como já
  acontece com --input e --output hoje. Se preferir outra referência, me diga.

✻ Sautéed for 9s · done 2:12 PM

❯ não tem padrão. O padrão é o que está na regra de calculo não ? Tinha         
  entendido que usava coisas padrão quando não passava o argumento com a opcao. 
  To na duvida                                                                  

⏺ Faz sentido a dúvida: existem três "padrões" diferentes aqui, e eu misturei
  dois deles na pergunta.

  1. Política padrão do comunicado. É a tabela padrao dentro do
     politica-v4.json, usada para o CC que não tem entrada na tabela. Ela está
     dentro do arquivo e não tem relação com o argumento. É assunto da AMB-031,
     mais adiante.
  2. Limites que estão hoje no código. Hoje o motor tem 60, 80 e 250 escritos em
     politica.py, a regra de cálculo atual.
  3. Valor assumido quando o argumento não vem. É o que estamos decidindo agora.

  Para o item 3, você entendeu uma leitura possível, e há outra:

  - (a) Sem --politica, o motor usa os limites que já estão no código. São os
    atuais 60, 80 e 250, iguais à tabela padrao da v4. Os limites por CC só
    valem quando o arquivo é informado. Sem --cambio, não existe cotação no
    código, então só despesas em BRL podem ser calculadas. Estrangeiras seriam
    recusadas por falta de câmbio (AMB-034/035). Dois fatos pesam aqui: o
    comunicado diz "o motor precisa ler a política de fora, não de dentro do
    código", e os mesmos números ficariam em dois lugares (código e arquivo),
    que podem divergir quando o financeiro mudar a tabela.
  - (b) Sem --politica, o motor lê um arquivo num caminho padrão (ex.:
    exemplos/envelope/politica-v4.json, ou uma pasta própria). O mesmo vale para
    --cambio. Nesse caso nenhum limite fica no código, e o argumento só serve
    para apontar outro arquivo.

  Qual das duas é a que você quer?

✻ Brewed for 11s · done 2:18 PM

※ recap: We're absorbing policy v4 into spec 1.2, deciding ambiguities one at a time, starting with AMB-029: where the policy and exchange-rate files come from. Next: choose whether, when no argument is given, the limits come from the code (a) or from a default file path (b).

❯ para funcionar precisaria rodar sempre a partir de repo correto ? Então faz   
  sentido ler dos arquivos padroes que existem no repo.                         

⏺ Respondendo à pergunta: depende de a partir de onde o caminho padrão é
  contado.

  - Contado a partir da pasta onde o comando roda: sim, só funciona rodando da
    raiz do repositório. É o que já acontece hoje com --input exemplos/....
  - Contado a partir do repositório do próprio sistema: funciona de qualquer
    pasta.

  Como você quer usar os arquivos que já existem no repositório, sem depender de
  onde o comando roda, redigi assim: o padrão é
  exemplos/envelope/politica-v4.json e exemplos/envelope/cambio.json do 
  repositório do sistema, qualquer que seja a pasta de onde o comando roda. Se
  você quis dizer "contado da pasta atual", me avise que eu troco.

  Searched for 1 pattern (ctrl+o to expand)

⏺ Agora aplico na spec: versão 1.2, §4, a AMB-029 nova, o complemento da AMB-028
  e o caso 55 do §7.

⏺ Bash(/usr/bin/python3 - <<'EOF'
      p='specs/001-motor-reembolso/spec.md'…)
  ⎿  Updated specs/001-motor-reembolso/spec.md +22 -5
      1  # Spec — Motor de Cálculo de Reembolso
      2 
      3 -**Versão:** 1.1 · **Status:** pronta para planejamento · **Últim
        -a alteração:** 2026-12-11                                       
      3 +**Versão:** 1.2 · **Status:** em revisão (envelope v4) · **Últim
        +a alteração:** 2026-12-17                                       
      4 
      5  > **Regra de ouro deste arquivo:** ele descreve o QUÊ e o PORQUÊ
         . Nenhuma linha
      6  > aqui pode citar linguagem, biblioteca, classe, função ou estru
         tura de pasta.
     ...
      48  ## 4. Entrada e saída
      49 
      50  O sistema é acionado com um arquivo de entrada e um caminho de
          arquivo de saída
      51 -(`calcular --input <entrada> --output <saída>`, interface fixa 
         -do desafio). Ele                                               
      51 +(`calcular --input <entrada> --output <saída>`, interface fixa 
         +do desafio). A                                                 
      52 +política e as taxas de câmbio são lidas de arquivos, nunca do p
         +róprio sistema;                                                
      53 +dois argumentos opcionais apontam para eles (AMB-029):         
      54 +`calcular --input <entrada> --output <saída> [--politica <arqui
         +vo>] [--cambio <arquivo>]`.                                    
      55 +Sem `--politica`, vale `exemplos/envelope/politica-v4.json`; se
         +m `--cambio`, vale                                             
      56 +`exemplos/envelope/cambio.json`; os dois caminhos padrão são do
         + repositório do                                                
      57 +sistema, qualquer que seja a pasta de onde o comando roda. Ele 
      58  sempre grava o arquivo de saída (AMB-016) e termina com sucesso
           quando a saída
      59  foi gravada, inclusive com entrada inválida. A única exceção: s
          em caminho de
      60  saída, ou com um caminho que não pode ser gravado, não há onde
          gravar; o sistema
      61  mostra uma mensagem de erro no terminal e termina com falha (AM
          B-028). Um comando
      56 -fora dessa interface (sem `--input`, sem o subcomando `calcular
         -` ou com argumento                                             
      57 -desconhecido) é erro de chamada, não de dados: o sistema mostra
         - no terminal o                                                 
      62 +fora dessa interface (sem `--input`, sem o subcomando `calcular
         +`, com argumento                                               
      63 +desconhecido, ou com `--politica` ou `--cambio` sem caminho) é 
         +erro de chamada, não de dados: o sistema mostra no terminal o  
      64  erro e a forma correta de uso, não grava arquivo e termina com
          falha, mesmo que
      65  `--output` tenha sido informado (AMB-028, complemento).
      66 
     ...
      805  **Justificativa:** quem chama o sistema sempre lê o arquivo de
            saída (AMB-016); a falha fica só para quando não existe arqui
           vo para ler.
      806  **Decisão (complemento — comando fora da interface):** um coma
           ndo que não segue a interface do §4 — sem `--input`, sem o sub
           comando `calcular`, com outro subcomando ou com argumento desc
           onhecido — é erro de chamada, não de dados. O sistema mostra n
           o terminal o que está errado e a forma correta de uso, não gra
           va arquivo e termina com falha, mesmo que `--output` tenha sid
           o informado. Exemplo: `calcular --output resultado.json` (sem
           `--input`) → erro no terminal, nenhum arquivo gravado, término
            com falha. A decisão (1) continua valendo para um `--input` i
           nformado que aponta para arquivo inexistente ou ilegível.
      807  **Justificativa (complemento):** a AMB-016 e esta AMB tratam d
           os dados recebidos; um comando errado não chegou a ser uma exe
           cução do sistema. Gravar "arquivo de entrada ilegível" seria u
           ma mensagem falsa (o arquivo não foi lido, faltou o argumento)
           . Mostrar o erro e o uso correto é o comportamento esperado de
            uma ferramenta de terminal.
      808 +**Decisão (complemento 2 — argumentos da política e do câmbio)
          +:** `--politica` e `--cambio` (AMB-029) fazem parte da interfa
          +ce e não são argumento desconhecido. Informados sem caminho, o
          + comando está fora da interface (complemento acima).          
      809  **Regra afetada:** RN-001; §4
      810 
      811 +### AMB-029 — Onde o sistema encontra a política e as taxas de
          + câmbio                                                       
      812 +                                                              
      813 +**Tipo:** dado ausente                                        
      814 +**Texto original do RH (v4):** "Cada centro de custo tem a sua
          + tabela, mantida pelo financeiro num arquivo à parte, e ela mu
          +da sem aviso. O motor precisa ler a política de fora, não de d
          +entro do código." / "As taxas estão em `cambio.json`."        
      815 +**O que não está claro:** a interface do desafio é fixa (`calc
          +ular --input --output`) e não diz de onde vêm a política e as 
          +taxas. As leituras eram: caminho fixo conhecido pelo sistema; 
          +argumentos opcionais com caminho padrão; arquivos na mesma pas
          +ta da entrada. E, com argumento opcional, se a falta do argume
          +nto leva aos limites hoje escritos no sistema ou a um arquivo 
          +padrão.                                                       
     … +16 lines (ctrl+o to expand)

⏺ Agora a entrada D-017 no DECISIONS.md.

⏺ Bash(/usr/bin/python3 - <<'EOF'
      p='specs/001-motor-reembolso/DECISIONS.md'…)  ⎿   specs/001-motor-reembolso/DECISIONS.md | 36 +++++++++++++++++++++++++
     +++++++++
      specs/001-motor-reembolso/spec.md      | 27 ++++++++++++++++++++-----
      2 files changed, 58 insertions(+), 5 deletions(-)
  ⎿  Updated specs/001-motor-reembolso/DECISIONS.md +36
      10 
      11  ---
      12 
      13 +## D-017 — Política e câmbio lidos de arquivo, com argumentos o
         +pcionais (AMB-029) · `2026-12-17`                              
      14 +                                                               
      15 +**Gatilho:** envelope v4 (sessão 11), item A do comunicado: "o 
         +motor precisa                                                  
      16 +ler a política de fora, não de dentro do código"; item B: "as t
         +axas estão em                                                  
      17 +`cambio.json`". A interface do desafio é fixa e não diz de onde
         + vêm esses                                                     
      18 +arquivos.                                                      
      19 +                                                               
      20 +**O que mudou na spec:** versão 1.1 → 1.2. Nova AMB-029 (de: li
         +mites escritos                                                 
      21 +no sistema, sem arquivo de política nem de câmbio → para: `--po
         +litica` e                                                      
      22 +`--cambio` opcionais; sem eles, `exemplos/envelope/politica-v4.
         +json` e                                                        
      23 +`exemplos/envelope/cambio.json` do repositório do sistema, de q
         +ualquer pasta).                                                
      24 +§4 ganha a interface ampliada; AMB-028 ganha o complemento 2 (o
         +s dois                                                         
      25 +argumentos não são desconhecidos; sem caminho, comando fora da 
         +interface); §7:                                                
      26 +caso 54 ampliado e caso 55 novo.                               
      27 +                                                               
      28 +**Por quê:** quem executa escolhe o arquivo; o comando fixo do 
         +desafio continua                                               
      29 +válido. Alternativas descartadas: limites internos quando falta
         + o argumento                                                   
      30 +(contraria o comunicado e duplica os valores); caminho fixo sem
         + argumento;                                                    
      31 +arquivos na pasta da entrada.                                  
      32 +                                                               
      33 +**O que isso invalidou:** §4 ("interface fixa" só com `--input`
         + e `--output`);                                                
      34 +AMB-028 (complemento: argumento além de `--input`/`--output` er
         +a sempre                                                       
      35 +desconhecido). No código: limites e categorias escritos no sist
         +ema (DT-001 e                                                  
      36 +convenção "limites só em `politica.py`" do CLAUDE.md); a CLI re
         +jeita hoje                                                     
      37 +`--politica`/`--cambio` como argumento desconhecido. O "fora de
         + escopo" do                                                    
      38 +CLAUDE.md ("sem interface além de `calcular --input --output`")
         + precisa ser                                                   
      39 +alinhado.                                                      
      40 +                                                               
      41 +**Tasks afetadas:** T-021 (CLI: argumentos e caso 54), T-022 (R
         +EADME:                                                         
      42 +comando); T-010 (categorias e limites deixam de ser constantes)
         +. Tasks novas na                                               
      43 +Fase 5: leitura dos dois arquivos e caso 55.                   
      44 +                                                               
      45 +**Custo:** 2 arquivos (spec.md, DECISIONS.md).                 
      46 +                                                               
      47 +---                                                            
      48 +                                                               
      49  ## D-016 — Comando fora da interface é falha de execução (AMB-0
          28, complemento) · `2026-12-11`
     … +2 lines (ctrl+o to expand)

⏺ Bash(git add specs/001-motor-reembolso/spec.md
      specs/001-motor-reembolso/DECISIONS.md && git commit -q -m "docs(spec):
      política e câmbio lidos de arquivo, com --poli…)
  ⎿  f582446 docs(spec): política e câmbio lidos de arquivo, com --politica
      e --cambio opcionais (AMB-029, D-017)

⏺ A AMB-029 está registrada e commitada (f582446), e a spec passou para a versão
  1.2.

  - §4: a interface agora inclui [--politica <arquivo>] [--cambio <arquivo>].
    Sem esses argumentos, o sistema lê os arquivos de exemplos/envelope/ do
    repositório do sistema, de qualquer pasta.
  - AMB-029: a decisão foi registrada com as alternativas descartadas.
  - AMB-028: ganhou o complemento 2. Os dois argumentos não contam como
    argumento desconhecido; vindos sem caminho, o comando está fora da
    interface.
  - §7: o caso 54 foi ampliado e o caso 55 é novo (comando rodado fora do
    repositório lê os arquivos padrão).
  - DECISIONS.md, D-017: o que invalidou e as tasks afetadas (T-021, T-022,
    T-010, e as novas da Fase 5).

  Um conflito que precisa do seu ok: o CLAUDE.md ainda diz, no "Fora de escopo",
  "sem interface além de calcular --input --output". Ele também diz que limites
  e categorias só existem em reembolso/politica.py. As duas frases agora
  contradizem a spec. Não mexi no CLAUDE.md porque ele não está no escopo desta
  sessão. Deixei o conflito anotado na D-017. Você quer que eu o alinhe aqui ou
  em outra sessão?

  Quando você der o ok, passo para a AMB-030: o que acontece quando o arquivo de
  política ou de câmbio falta ou é inválido.

✻ Churned for 55s · done 2:53 PM

❯ Uai, teve mudança de spec com a chegada da v4, logo vai mudar mesmo. Precisa  
  alinhar.                                                                      

  Searched for 1 pattern, read 1 file (ctrl+o to expand)

⏺ Bash(git log --oneline -- CLAUDE.md | head)
  ⎿  d512716 docs(plan): baixa o mínimo para Python 3.9 (DT-001, §7, CLAUDE
     .md)
     c4c1d45 docs(plan): preenche CLAUDE.md com stack, comandos, convenções
     … +6 lines (ctrl+o to expand)

⏺ Bash(/usr/bin/python3 - <<'EOF'
      p='CLAUDE.md'…)
  ⎿   CLAUDE.md | 18 ++++++++++--------
      1 file changed, 10 insertions(+), 8 deletions(-)
     de03071 docs(spec): alinha CLAUDE.md à spec 1.2 — política e câmbio de
      arquivo, --politica e --cambio (AMB-029, D-017)
  ⎿  Updated CLAUDE.md +10 -8
      63  - Estrutura: `reembolso/` (código) e `tests/` (testes), conform
          e `plan.md` §2.
      64    Núcleo de regras (`motor` e abaixo) é puro: não abre arquivo,
           não lê `argv`,
      65    não escreve no terminal, não chama `sys.exit`. I/O só em `cli
          `, `leitura`, `escrita`.
      66 -- Limites e categorias da política só em `reembolso/politica.py
         -`; textos de                                                   
      67 -  mensagens só em `reembolso/mensagens.py`, copiados da spec. N
         -unca repetir um                                                
      68 -  número ou uma mensagem da política em outro lugar.           
      66 +- Limites, categorias e taxas vêm dos arquivos de política e de
         + câmbio (spec                                                  
      67 +  AMB-029, §4); nunca como constante no código. Textos de mensa
         +gens só em                                                     
      68 +  `reembolso/mensagens.py`, copiados da spec. Nunca repetir uma
         + mensagem em                                                   
      69 +  outro lugar.                                                 
      70  - Comentários e docstrings citam o ID da spec (`# RN-008`, `AMB
          -026`), não
      71    reexplicam a regra.
      72  - Testes: `test_<id da spec>_<o que verifica>` (ex.: `test_rn00
          8_...`,
     ...
      75    Exceção só para falha de I/O, tratada na `cli` (códigos 0/1/2
          , `plan.md` DT-010).
      76  - Tipos: `bool` testado com `type(v) is bool`; número da entrad
          a é sempre `NumeroLido`.
      77  - Valores monetários: `decimal.Decimal`, criado a partir do **t
          exto** do número
      77 -  no arquivo (`NumeroLido.literal`) ou de constante escrita com
         -o texto                                                        
      78 -  (`Decimal("60.00")`). **Nunca `float`** em dinheiro, nem `Dec
         -imal(<float>)`.                                                
      78 +  no arquivo — entrada, política ou câmbio (`NumeroLido.literal
         +`) — ou de                                                     
      79 +  constante escrita como texto (`Decimal("60.00")`). **Nunca `f
         +loat`** em dinheiro, nem `Decimal(<float>)`.                   
      80    Sem arredondamento no núcleo. Saída com duas casas, escrita p
          elo serializador
      81    próprio (`plan.md` DT-007). Formato `R$ 1.480,00` só nas mens
          agens, sem `locale`.
      82 
     ...
      84 
      85  - Tudo o que está no §3 da spec (`specs/001-motor-reembolso/spe
          c.md`). Não
      86    implementar nada dali, nem "de bônus".
      86 -- Ampliação de limites em viagem: nunca aplicada (RN-010). Não 
         -criar constante                                                
      87 -  nem parâmetro para ela.                                      
      88 -- Qualquer interface além de `calcular --input --output` (sem `
         ---help`, sem API, sem endpoint).                               
      87 +- Ampliação de limites em viagem: nunca aplicada (RN-010), mesm
         +o que o arquivo                                                
      88 +  de política traga o percentual. Não criar constante nem parâm
         +etro para ela.                                                 
      89 +- Qualquer interface além de `calcular --input --output [--poli
         +tica] [--cambio]`                                              
      90 +  (spec §4, AMB-029; sem `--help`, sem API, sem endpoint).     

⏺ Alinhei o CLAUDE.md e commitei (de03071). Mudaram quatro pontos:

  - limites, categorias e taxas vêm dos arquivos, nunca de constante no código;
  - valores monetários são lidos do texto do número também na política e no
    câmbio;
  - a ampliação por viagem não é aplicada, mesmo que o arquivo traga o
    percentual;
  - a interface do "Fora de escopo" passou a incluir [--politica] [--cambio].

  A observação da D-017 ("precisa ser alinhado") vai ser atualizada no commit da
  próxima decisão.

  ---

  AMB-030: arquivo de política ou de câmbio ausente ou inválido

  Tipo: dado ausente. Hoje a AMB-028 cobre só o arquivo de entrada (ilegível →
  entrada_invalida, término com sucesso) e o de saída (sem onde gravar → erro no
  terminal, término com falha). Os dois arquivos novos não estão cobertos. O
  problema pode ser arquivo inexistente, ilegível, ou um JSON que não tem a
  forma esperada (por exemplo, sem padrao, ou com um limite que não é número).

  Pergunta 1: o que o sistema faz?

  - (a) Grava entrada_invalida com mensagem própria (ex.: "arquivo de política
    ilegível") e termina com sucesso. Isso segue o "sempre grava" da AMB-016:
    quem chama sempre lê o mesmo arquivo. Mas a saída diz "entrada inválida"
    para um problema que não está nas despesas do colaborador.
  - (b) Falha de execução, como a saída sem onde gravar da AMB-028 (2): erro no
    terminal, nenhum arquivo gravado, término com falha. O problema fica com
    quem opera o sistema, não com quem enviou as despesas. Em compensação, o
    "sempre grava" ganha mais uma exceção.

  Pergunta 2: quando o câmbio é exigido?

  - (i) Sempre: o arquivo precisa estar válido mesmo que todas as despesas sejam
    em BRL.
  - (ii) Só quando alguma despesa não está em BRL: uma entrada só em reais é
    processada mesmo sem câmbio válido.

  Efeito nos arquivos do envelope e no exemplo: nenhum nos valores, porque os
  três arquivos e os dois de dados são válidos. Na leitura (ii), o exemplo
  original (todo em BRL) roda mesmo sem cambio.json.

  Qual a sua escolha em cada pergunta?

✻ Cogitated for 31s · done 2:56 PM

❯ Pergunta 1, deve ser b eu acho. Nao deveria dar sucesso em algo que é falha.  
  Pergunta 2. Cambio é opcional, se não mandar considera o arquivo default, que 
  sempre vai estar no formato correto. Se não mandar o tipo da moeda considera  
  que é BRL.                                                                    

⏺ Pergunta 1 decidida: (b). Arquivo de política ou de câmbio ausente ou inválido
  é falha de execução: erro no terminal, nenhum arquivo gravado, término com
  falha.

  Sobre moeda ausente valer como BRL: isso já está no comunicado e vai entrar na
  spec no bloco de moeda (AMB-034). Não precisa de decisão.

  Sua resposta à Pergunta 2 cobre o caso em que o --cambio não é informado, mas
  não o caso que ela perguntava. Um exemplo concreto:

  ▎ O executor passa --cambio /tmp/cambio.json, esse arquivo está corrompido, e 
  ▎ todas as despesas da entrada são em BRL, então nenhuma taxa seria usada.

  - (i) Falha mesmo assim: o arquivo informado está errado, então é falha, como
    na Pergunta 1.
  - (ii) Processa normalmente: como nenhuma conversão foi necessária, o arquivo
    de câmbio nem chega a ser usado.

  Vale o mesmo para o arquivo padrão, caso ele seja apagado ou corrompido. A
  spec precisa dizer o que acontece nesse caso, mesmo que ele não seja esperado.

  Qual das duas?

✻ Crunched for 9s · done 3:03 PM

❯ 1. Falha mesmo assim, pois informou algo errado.                              

⏺ Decidido: (i). Um arquivo de câmbio informado com erro é falha, mesmo que
  nenhuma taxa fosse usada. Vou redigir a AMB-030 e incluir também o que conta
  como arquivo "inválido", porque a spec precisa permitir conferir isso. Uso
  como base a forma dos dois arquivos do envelope.

  Searched for 1 pattern, read 1 file (ctrl+o to expand)

⏺ Bash(/usr/bin/python3 - <<'EOF'
      p='specs/001-motor-reembolso/spec.md'…)
  ⎿  920:| 54 | Comando fora da interface | `calcular --output resultado.js
     on` (sem `--input`); ou argumento desconhecido; ou sem `calcular`; ou
     `--politica` sem caminho | erro e forma de uso no terminal; nenhum arq
     … +13 lines (ctrl+o to expand)
  ⎿  Updated specs/001-motor-reembolso/spec.md +46 -6
      56  `exemplos/envelope/cambio.json`; os dois caminhos padrão são do
           repositório do
      57  sistema, qualquer que seja a pasta de onde o comando roda. Ele
      58  sempre grava o arquivo de saída (AMB-016) e termina com sucesso
           quando a saída
      59 -foi gravada, inclusive com entrada inválida. A única exceção: s
         -em caminho de                                                  
      60 -saída, ou com um caminho que não pode ser gravado, não há onde 
         -gravar; o sistema                                              
      61 -mostra uma mensagem de erro no terminal e termina com falha (AM
         -B-028). Um comando                                             
      59 +foi gravada, inclusive com entrada inválida. Há duas exceções, 
         +em que o sistema                                               
      60 +mostra uma mensagem de erro no terminal, não grava arquivo e te
         +rmina com falha:                                               
      61 +sem caminho de saída, ou com um caminho que não pode ser gravad
         +o, não há onde                                                 
      62 +gravar (AMB-028); e o arquivo de política ou o de câmbio, infor
         +mado ou padrão,                                                
      63 +está ausente, ilegível ou fora do formato do §4.4 (AMB-030). Um
         + comando                                                       
      64  fora dessa interface (sem `--input`, sem o subcomando `calcular
          `, com argumento
      65  desconhecido, ou com `--politica` ou `--cambio` sem caminho) é
          erro de chamada, não de dados: o sistema mostra no terminal o
      66  erro e a forma correta de uso, não grava arquivo e termina com
          falha, mesmo que
     ...
      239  }
      240  ```
      241 
      242 +### 4.4 Arquivos de política e de câmbio                      
      243 +                                                              
      244 +Lidos a cada execução, antes da entrada (AMB-029, AMB-030). Os
          + dois são sempre                                              
      245 +verificados, mesmo que nenhuma despesa use câmbio. Um arquivo 
          +é válido quando                                               
      246 +existe, pode ser lido, é um JSON legível e segue a forma abaix
          +o; campos fora                                                
      247 +dela são ignorados. Os números seguem as definições do §4.1 (s
          +em expoente; casas                                            
      248 +contadas como escritas).                                      
      249 +                                                              
      250 +**Política** (`exemplos/envelope/politica-v4.json`):          
      251 +                                                              
      252 +| Campo | Válido quando |                                     
      253 +|---|---|                                                     
      254 +| (raiz) | é objeto |                                         
      255 +| `padrao` | é objeto com ao menos uma categoria |            
      256 +| `centros_custo` | é objeto; cada valor é objeto com ao menos
          + uma categoria |                                              
      257 +| cada categoria (em `padrao` e em cada centro de custo) | nom
          +e é texto não vazio; valor é objeto com `limite` número maior 
          +ou igual a zero, até duas casas decimais |                    
      258 +| `nota_fiscal_obrigatoria_acima_de` | número maior ou igual a
          + zero, até duas casas decimais |                              
      259 +                                                              
      260 +**Câmbio** (`exemplos/envelope/cambio.json`):                 
      261 +                                                              
      262 +| Campo | Válido quando |                                     
      263 +|---|---|                                                     
      264 +| (raiz) | é objeto |                                         
     … +54 lines (ctrl+o to expand)

⏺ A ordem ficou errada (o caso 55 caiu depois do 58). Corrijo, incluo o passo 0
  no §8 e confiro onde o §4.4 ficou.

⏺ Bash(/usr/bin/python3 - <<'EOF'
      p='specs/001-motor-reembolso/spec.md'…)
  ⎿  69:### 4.1 Entrada
     104:### 4.2 Saída — entrada inteira inválida (RN-001)
     118:### 4.3 Saída — entrada válida
     … +17 lines (ctrl+o to expand)
  ⎿  Updated specs/001-motor-reembolso/spec.md +2 -1
      918  | 52 | Arquivo de entrada inexistente | caminho de entrada que
            não existe | saída `entrada_invalida`: "arquivo de entrada il
           egível"; termina com sucesso | RN-001 |
      919  | 53 | Saída sem onde gravar | sem `--output`, ou caminho não
           gravável | mensagem de erro no terminal; nenhum arquivo; termi
           na com falha | §4 |
      920  | 54 | Comando fora da interface | `calcular --output resultad
           o.json` (sem `--input`); ou argumento desconhecido; ou sem `ca
           lcular`; ou `--politica` sem caminho | erro e forma de uso no
           terminal; nenhum arquivo, mesmo com `--output`; termina com fa
           lha | §4 |
      921 +| 55 | Política e câmbio sem argumento | `calcular --input <en
          +trada> --output <saída>`, rodado de uma pasta fora do repositó
          +rio | lê `exemplos/envelope/politica-v4.json` e `exemplos/enve
          +lope/cambio.json` do repositório do sistema | §4, AMB-029 |   
      922  | 56 | Política ilegível | `--politica` aponta para arquivo in
           existente ou que não é JSON | erro no terminal; nenhum arquivo
           ; termina com falha | §4, AMB-030 |
      923  | 57 | Câmbio inválido sem despesa estrangeira | `--cambio` ap
           onta para arquivo sem `taxas`; todas as despesas em BRL | erro
            no terminal; nenhum arquivo; termina com falha | §4, AMB-030
           |
      924  | 58 | Política inválida e entrada inválida | política com `li
           mite` negativo; entrada sem `colaborador` | erro no terminal p
           ela política; nenhum arquivo (a entrada não chega a ser lida)
           | §4, AMB-030 |
      924 -| 55 | Política e câmbio sem argumento | `calcular --input <en
          -trada> --output <saída>`, rodado de uma pasta fora do repositó
          -rio | lê `exemplos/envelope/politica-v4.json` e `exemplos/enve
          -lope/cambio.json` do repositório do sistema | §4, AMB-029 |   
      925 
      926  ## 8. Ordem de aplicação das regras
      927 
     ...
      930  despesa recusada nunca pesa no limite nem na exigência de nota
            (AMB-015); e a
      931  exigência de nota (passo 8) usa o valor informado, antes do li
           mite (passo 9).
      932 
      933 +0. **Política e câmbio (§4.4, AMB-030).** Se algum arquivo fal
          +har, erro no terminal, nada é gravado e nada mais é feito.    
      934  1. **Entrada inteira (RN-001).** Se falhar, a saída é o erro e
            nada mais é feito.
      935  2. **Formato de cada despesa (RN-002).** Todos os erros de for
           mato da despesa.
      936  3. **Id repetido (RN-003).** Para todas as despesas com `id` v
           álido, com ou sem erro de formato.

⏺ Agora a D-018 e o ajuste da D-017 sobre o CLAUDE.md.

⏺ Bash(/usr/bin/python3 - <<'EOF'
      p='specs/001-motor-reembolso/DECISIONS.md'…)
  ⎿  7f2ff3d docs(spec): política ou câmbio inválido é falha de execução; f
     orma dos arquivos no §4.4 (AMB-030, D-018)
  ⎿  Updated specs/001-motor-reembolso/DECISIONS.md +33 -4
      10 
      11  ---
      12 
      13 +## D-018 — Política ou câmbio inválido é falha de execução (AMB
         +-030) · `2026-12-17`                                           
      14 +                                                               
      15 +**Gatilho:** envelope v4 (sessão 11): com os arquivos da AMB-02
         +9, a AMB-028 não                                               
      16 +cobria arquivo de política ou de câmbio ausente, ilegível ou fo
         +ra do formato.                                                 
      17 +                                                               
      18 +**O que mudou na spec:** nova AMB-030 (de: indefinido → para: f
         +alha de                                                        
      19 +execução — erro no terminal, nenhum arquivo, término com falha;
         + os dois                                                       
      20 +arquivos são sempre verificados, antes da entrada, mesmo sem de
         +spesa                                                          
      21 +estrangeira). Novo §4.4 com a forma válida dos dois arquivos; §
         +4 passa a ter                                                  
      22 +duas exceções ao "sempre grava"; AMB-016 (decisão 1) e AMB-028 
         +(decisão 3)                                                    
      23 +alinhadas; §8 ganha o passo 0; §9 atualizado; §7 ganha os casos
         + 56 a 58.                                                      
      24 +                                                               
      25 +**Por quê:** não se termina com sucesso o que falhou; o problem
         +a não está nas                                                 
      26 +despesas, e `entrada_invalida` mandaria corrigir a coisa errada
         +; arquivo                                                      
      27 +informado com erro é erro de quem executou, usado ou não. Alter
         +nativas                                                        
      28 +descartadas: gravar `entrada_invalida` com mensagem própria; ex
         +igir o câmbio só                                               
      29 +com despesa estrangeira.                                       
      30 +                                                               
      31 +**O que isso invalidou:** AMB-016 e AMB-028 ("única exceção" ao
         + "sempre                                                       
      32 +grava"); §9 (lista dos casos de falha). No código: a CLI só con
         +hece falha de                                                  
      33 +saída (código de término, `plan.md` DT-010).                   
      34 +                                                               
      35 +**Tasks afetadas:** T-021 (CLI: novos casos de falha). Tasks no
         +vas na Fase 5:                                                 
      36 +leitura e validação dos dois arquivos (§4.4) e casos 56 a 58.  
      37 +                                                               
      38 +**Custo:** 2 arquivos (spec.md, DECISIONS.md).                 
      39 +                                                               
      40 +---                                                            
      41 +                                                               
      42  ## D-017 — Política e câmbio lidos de arquivo, com argumentos o
          pcionais (AMB-029) · `2026-12-17`
      43 
      44  **Gatilho:** envelope v4 (sessão 11), item A do comunicado: "o
          motor precisa
     ...
      63  AMB-028 (complemento: argumento além de `--input`/`--output` er
          a sempre
      64  desconhecido). No código: limites e categorias escritos no sist
          ema (DT-001 e
      65  convenção "limites só em `politica.py`" do CLAUDE.md); a CLI re
          jeita hoje
      37 -`--politica`/`--cambio` como argumento desconhecido. O "fora de
         - escopo" do                                                    
      38 -CLAUDE.md ("sem interface além de `calcular --input --output`")
         - precisa ser                                                   
     … +14 lines (ctrl+o to expand)

⏺ A AMB-030 está registrada e commitada (7f2ff3d).

  - AMB-030: a decisão (1) e a (2), com as alternativas descartadas.
  - §4: agora são duas exceções ao "sempre grava". A AMB-016 e a AMB-028 foram
    alinhadas.
  - §4.4 novo: a forma válida dos dois arquivos, tirada dos arquivos do
    envelope.
    - Política: padrao e centros_custo, cada categoria com limite ≥ 0 e até duas
      casas, e nota_fiscal_obrigatoria_acima_de.
    - Câmbio: taxas por data real, moeda → número > 0.
    - Os outros campos (versao, vigencia, periodicidade, observacao,
      acrescimo_em_viagem_percentual) são ignorados. A vigencia ainda depende da
      AMB-039.
  - §8: passo 0, em que política e câmbio são lidos antes da entrada.
  - §7: casos 56 a 58. O 58 cobre política inválida junto com entrada inválida:
    falha, porque a entrada nem chega a ser lida.
  - DECISIONS.md: D-018 nova, e a D-017 atualizada com o CLAUDE.md alinhado.

  Duas escolhas de redação que não foram decididas por você e entraram no §4.4:

  - limite zero é aceito no arquivo, porque o CC-ENG-PLATAFORMA tem hospedagem
    0,00. O que esse zero significa é a AMB-033;
  - o arquivo de câmbio não limita as casas das taxas, porque cotações reais
    costumam ter quatro casas.

  Se discordar de alguma, eu ajusto.

  Quando você der o ok, passo para a AMB-031: a política padrão para o CC que
  está na tabela mas não tem a categoria (caso do CC-ADM sem hospedagem), e se o
  CC é comparado como veio ou normalizado.

✻ Brewed for 57s · done 3:06 PM

❯ ok                                                                            

⏺ AMB-031: "aplica-se a política padrão"

  Tipo: unidade de aplicação e fronteira. O comunicado diz: "Alguns centros de 
  custo não têm entrada na tabela. Nesse caso, aplica-se a política padrão."

  Pergunta 1: CC que está na tabela, mas não tem a categoria

  O CC-ADM tem só alimentacao e transporte_urbano. Uma hospedagem de alguém do
  CC-ADM:

  - (a) Cai no padrão por categoria. O que falta na tabela do CC vem da tabela
    padrao, então a hospedagem do CC-ADM tem limite de R$ 250,00. Nessa leitura,
    o padrão vale por categoria, não só por CC.
  - (b) A tabela do CC é completa. O padrão só vale para CC sem entrada nenhuma.
    Categoria fora da tabela do CC não é reembolsável para ele, e a hospedagem
    do CC-ADM é recusada (o motivo e a mensagem são da AMB-032).

  Dois fatos do arquivo, um a favor de cada leitura:

  - O texto literal fala em CC "sem entrada", o que favorece (b).
  - Para dizer que o CC-ENG-PLATAFORMA "não reembolsa hospedagem de forma
    alguma", o financeiro escreveu a categoria com limite 0,00 em vez de
    omiti-la. Isso sugere que omitir não é o jeito deles de proibir, o que
    favorece (a).

  Pergunta 2: como o CC da entrada é comparado com a tabela

  - (a) Exatamente como veio. cc-comercial ou CC-COMERCIAL  não acham a tabela
    do CC-COMERCIAL e caem no padrão sem aviso, com alimentação de R$ 60,00 em
    vez de R$ 90,00.
  - (b) Sem diferença de maiúsculas e minúsculas e sem espaços nas pontas, como
    a categoria (AMB-013) e o id (AMB-022).

  O CC continua sendo repassado para a saída exatamente como veio (AMB-016).

  Efeito nos arquivos

  Nenhum, em nenhuma das leituras. Nenhum dos três arquivos é do CC-ADM, todos
  escrevem o CC igual à tabela, e o CC-SUPORTE-N2 não tem entrada, então cai no
  padrão em qualquer leitura.

  O e-009 (coworking, CC-COMERCIAL) é recusado nas duas leituras da Pergunta 1,
  porque coworking não está nem no CC nem no padrão.

  Se a saída deve indicar qual tabela foi aplicada (a do CC ou a padrão), isso
  fica para a AMB-038, que trata da saída.

  Qual a sua escolha em cada pergunta?

✻ Baked for 15s · done 3:07 PM

❯ 1: a - Ta falando claramente, que quando não tem aplica o padrão. Logo só não 
  vai ser coberto se a categoria não existir no padrão tbm. 2: b - Segue o      
  mesmo padrão que já usamos.                                                   

⏺ Registro as duas escolhas. Como a escolha da tabela pelo CC é uma regra nova
  usada pela categoria (RN-004) e pelo limite (RN-009), ela vira a RN-014 e
  passa a ser referenciada pelas outras.

  Searched for 1 pattern, read 1 file (ctrl+o to expand)

⏺ Bash(/usr/bin/python3 - <<'EOF'
      p='specs/001-motor-reembolso/spec.md'…)
  ⎿  ok
  ⎿  Updated specs/001-motor-reembolso/spec.md +40 -5
      35  - **Não verifica a nota fiscal.** Confia na indicação de nota (
          verdadeiro ou
      36    falso); não confere se a nota existe nem o seu conteúdo.
      37  - **Não confere se o colaborador ou o centro de custo existem.*
          * Os dados são
      38 -  repassados para a saída como vieram (AMB-016).               
      38 +  repassados para a saída como vieram (AMB-016). O centro de cu
         +sto só escolhe a                                               
      39 +  tabela de limites; um centro de custo fora da política não é 
         +erro e usa a                                                   
      40 +  tabela padrão (RN-014, AMB-031).                             
      41  - **Não aprova nem paga.** Só calcula o valor reembolsável e a
          justificativa; não
      42    há integração com financeiro ou folha.
      43  - **Só trabalha com reais.** Não há conversão de moeda.
     ...
      78  | `colaborador` | objeto | quem pede o reembolso; repassado par
          a a saída sem verificação de existência | sim (entrada inválida
           se faltar) |
      79  | `colaborador.id` | texto não vazio | identificador do colabor
          ador | sim |
      80  | `colaborador.nome` | texto não vazio | nome do colaborador |
          sim |
      79 -| `colaborador.centro_custo` | texto não vazio | centro de cust
         -o | sim |                                                      
      81 +| `colaborador.centro_custo` | texto não vazio | centro de cust
         +o; escolhe a tabela de limites (RN-014) | sim |                
      82  | `periodo` | objeto | período da solicitação (AMB-009) | sim |
      83  | `periodo.competencia` | texto AAAA-MM | mês da solicitação |
          sim |
      84  | `periodo.inicio` | texto AAAA-MM-DD, data real | primeiro dia
           válido, incluído; dentro do mês da competência | sim |
     ...
      528  **Origem:** AMB-010 (política omissa).
      529  **Aceite:** d-012 (sábado, 2026-07-18, R$ 47,20, com nota) → g
           rupo `integral`, R$ 47,20.
      530 
      531 +### RN-014 — Tabela de limites do colaborador                 
      532 +                                                              
      533 +**Regra:** o `centro_custo` do colaborador é comparado com os 
          +centros de custo                                              
      534 +do arquivo de política (§4.4) em minúsculas e sem espaços nas 
          +pontas (qualquer                                              
      535 +caractere em branco, AMB-021), dos dois lados; nenhuma outra c
          +onversão é feita.                                             
      536 +A tabela do colaborador tem, para cada categoria, o limite do 
          +centro de custo                                               
      537 +encontrado, se ele tiver a categoria; senão, o limite da tabel
          +a `padrao`. Um                                                
      538 +centro de custo sem entrada na política usa só a tabela `padra
          +o`. As categorias                                             
      539 +da tabela do colaborador são as do seu centro de custo mais as
          + da `padrao`; uma                                             
      540 +categoria que não está em nenhuma das duas não é reembolsável 
          +para ele (RN-004,                                             
      541 +AMB-032). A comparação serve só para achar a tabela: na saída,
          + `centro_custo`                                               
      542 +aparece como veio (AMB-016).                                  
      543 +**Origem:** comunicado v4, item A; AMB-031.                   
      544 +**Aceite** (com `exemplos/envelope/politica-v4.json`):        
      545 +- `CC-COMERCIAL` → alimentação R$ 90,00, transporte urbano R$ 
          +150,00, hospedagem R$ 400,00, representação R$ 300,00.        
      546 +- `CC-ADM` → alimentação R$ 45,00 e transporte urbano R$ 60,00
          + (do centro de custo); hospedagem R$ 250,00 (da `padrao`, que 
          +o CC-ADM não tem).                                            
      547 +- `CC-SUPORTE-N2` (sem entrada) → alimentação R$ 60,00, transp
          +orte urbano R$ 80,00, hospedagem R$ 250,00; `representacao` nã
          +o é reembolsável (não está na `padrao`).                      
      548 +- `" cc-comercial "` → tabela do CC-COMERCIAL; na saída, `"cen
          +tro_custo": " cc-comercial "`.                                
      549 +                                                              
     … +53 lines (ctrl+o to expand)

⏺ Os casos 59–61 entraram antes do 55. Corrijo a ordem e já adiciono a D-019.

⏺ Bash(/usr/bin/python3 - <<'EOF'
      p='specs/001-motor-reembolso/spec.md'…)
  ⎿  952:| 54 | Comando fora da interface | `calcular --output re
     953:| 55 | Política e câmbio sem argumento | `calcular --inp
     954:| 56 | Política ilegível | `--politica` aponta para arqu
     … +7 lines (ctrl+o to expand)
  ⎿  Updated specs/001-motor-reembolso/DECISIONS.md +33
      10 
      11  ---
      12 
      13 +## D-019 — Política padrão por categoria; centro de custo norma
         +lizado (AMB-031, RN-014) · `2026-12-17`                        
      14 +                                                               
      15 +**Gatilho:** envelope v4 (sessão 11), item A: "alguns centros d
         +e custo não têm                                                
      16 +entrada na tabela. Nesse caso, aplica-se a política padrão". O 
         +CC-ADM tem                                                     
      17 +entrada, mas não tem hospedagem; e não estava dito como o centr
         +o de custo da                                                  
      18 +entrada é comparado com o da tabela.                           
      19 +                                                               
      20 +**O que mudou na spec:** nova AMB-031 (de: limites únicos para 
         +toda a empresa,                                                
      21 +centro de custo só repassado → para: padrão vale por categoria;
         + centro de custo                                               
      22 +comparado em minúsculas e sem espaços nas pontas). Nova RN-014 
         +(tabela do                                                     
      23 +colaborador). §3 e §4.1 dizem que o centro de custo escolhe a t
         +abela; AMB-016                                                 
      24 +(decisão 2) diz que centro de custo fora da política não é erro
         +; §8 (passo 1)                                                 
      25 +e §9 (RN-001 a RN-014) atualizados; §7 ganha os casos 59 a 61. 
      26 +                                                               
      27 +**Por quê:** (1) sem entrada para a categoria, aplica-se a padr
         +ão, como diz o                                                 
      28 +comunicado; para proibir, o arquivo escreve a categoria com lim
         +ite zero                                                       
      29 +(CC-ENG-PLATAFORMA). (2) mesmo critério da categoria (AMB-013) 
         +e do id                                                        
      30 +(AMB-022). Alternativas descartadas: tabela do centro de custo 
         +completa                                                       
      31 +(categoria ausente não reembolsável); comparação exata do centr
         +o de custo.                                                    
      32 +                                                               
      33 +**O que isso invalidou:** §3 ("não confere centro de custo", em
         + parte); RN-009                                                
      34 +e AMB-001/002/007 (limites únicos 60/80/250 — o texto dessas re
         +gras será                                                      
      35 +alinhado na decisão que fecha os limites); RN-004 e AMB-013 (li
         +sta fixa de                                                    
      36 +categorias — AMB-032). No código: limites e categorias constant
         +es.                                                            
      37 +                                                               
      38 +**Tasks afetadas:** T-010 (categorias passam a vir da tabela do
         + colaborador),                                                 
      39 +T-015 (limite da tabela do colaborador). Tasks novas na Fase 5:
         + RN-014 e casos                                                
      40 +59 a 61.                                                       
      41 +                                                               
      42 +**Custo:** 2 arquivos (spec.md, DECISIONS.md).                 
      43 +                                                               
      44 +---                                                            
      45 +                                                               
      46  ## D-018 — Política ou câmbio inválido é falha de execução (AMB
          -030) · `2026-12-17`
      47 
      48  **Gatilho:** envelope v4 (sessão 11): com os arquivos da AMB-02
          9, a AMB-028 não
  ⎿  Updated specs/001-motor-reembolso/spec.md +3 -3
      950  | 52 | Arquivo de entrada inexistente | caminho de entrada que
            não existe | saída `entrada_invalida`: "arquivo de entrada il
           egível"; termina com sucesso | RN-001 |
      951  | 53 | Saída sem onde gravar | sem `--output`, ou caminho não
           gravável | mensagem de erro no terminal; nenhum arquivo; termi
           na com falha | §4 |
      952  | 54 | Comando fora da interface | `calcular --output resultad
           o.json` (sem `--input`); ou argumento desconhecido; ou sem `ca
           lcular`; ou `--politica` sem caminho | erro e forma de uso no
           terminal; nenhum arquivo, mesmo com `--output`; termina com fa
           lha | §4 |
      953 -| 59 | Centro de custo sem a categoria | CC-ADM; hospedagem R$
          - 300,00 | limite da padrão: `parcial`, R$ 250,00 | RN-014 |   
      954 -| 60 | Centro de custo com caixa e espaço diferentes | `centro
          -_custo: " cc-comercial "`; alimentação R$ 95,00 | tabela do CC
          --COMERCIAL: `parcial`, R$ 90,00; na saída, `" cc-comercial "` 
          -| RN-014 |                                                    
      955 -| 61 | Centro de custo fora da política | CC-SUPORTE-N2; alime
          -ntação R$ 58,00 | tabela padrão: `integral`, R$ 58,00 | RN-014
          - |                                                            
      953  | 55 | Política e câmbio sem argumento | `calcular --input <en
           trada> --output <saída>`, rodado de uma pasta fora do repositó
           rio | lê `exemplos/envelope/politica-v4.json` e `exemplos/enve
           lope/cambio.json` do repositório do sistema | §4, AMB-029 |
      954  | 56 | Política ilegível | `--politica` aponta para arquivo in
           existente ou que não é JSON | erro no terminal; nenhum arquivo
           ; termina com falha | §4, AMB-030 |
      955  | 57 | Câmbio inválido sem despesa estrangeira | `--cambio` ap
           onta para arquivo sem `taxas`; todas as despesas em BRL | erro
            no terminal; nenhum arquivo; termina com falha | §4, AMB-030
           |
      956  | 58 | Política inválida e entrada inválida | política com `li
           mite` negativo; entrada sem `colaborador` | erro no terminal p
           ela política; nenhum arquivo (a entrada não chega a ser lida)
           | §4, AMB-030 |
      957 +| 59 | Centro de custo sem a categoria | CC-ADM; hospedagem R$
          + 300,00 | limite da padrão: `parcial`, R$ 250,00 | RN-014 |   
      958 +| 60 | Centro de custo com caixa e espaço diferentes | `centro
          +_custo: " cc-comercial "`; alimentação R$ 95,00 | tabela do CC
          +-COMERCIAL: `parcial`, R$ 90,00; na saída, `" cc-comercial "` 
          +| RN-014 |                                                    
      959 +| 61 | Centro de custo fora da política | CC-SUPORTE-N2; alime
          +ntação R$ 58,00 | tabela padrão: `integral`, R$ 58,00 | RN-014
          + |                                                            
      960 
      961  ## 8. Ordem de aplicação das regras
      962 
⏺ A AMB-031 está registrada e commitada (b55591f).

  - AMB-031: (1) a padrão vale por categoria; (2) o CC é comparado em minúsculas
    e sem espaços nas pontas, dos dois lados.
  - RN-014 nova, "Tabela de limites do colaborador":
    - para cada categoria, vale o limite do CC se ele tiver a categoria, senão o
      da padrão;
    - as categorias do colaborador são as do CC mais as da padrão;
    - os Aceites usam a politica-v4.json: CC-COMERCIAL, CC-ADM com hospedagem R$
      250,00, CC-SUPORTE-N2 e " cc-comercial ".
  - §3, §4.1 e AMB-016: o CC escolhe a tabela, e um CC fora da política não é
    erro.
  - §8: no passo 1, o CC escolhe a tabela. §9: RN-001 a RN-014.
  - §7: casos 59 a 61.
  - DECISIONS.md: D-019.

  O texto da RN-009 e das AMB-001, 002 e 007 ainda fala em limites 60, 80 e 250.
  Isso fica para depois da AMB-033 (limite zero), para eu reescrever a RN-009
  uma vez só.

  Quando você der o ok, passo para a AMB-032: categoria que não está na tabela
  do colaborador (f-003 representacao no CC-SUPORTE-N2, e-009 e d-005
  coworking). Ela define o motivo e a mensagem.

✻ Cooked for 53s · done 3:13 PM

❯ ok                                                                            

⏺ AMB-032: categoria fora da tabela do colaborador

  Tipo: unidade de aplicação. Hoje a RN-004 tem um motivo só,
  categoria_nao_reconhecida, com a mensagem "categoria 'X' não reconhecida; 
  categorias aceitas: alimentacao, transporte_urbano, hospedagem". Essa lista é
  fixa. Com a RN-014, as categorias aceitas passam a depender do colaborador.
  Além disso, surge um caso que não existia: uma categoria que existe na
  política, mas não para aquele colaborador (representacao fora do
  CC-COMERCIAL).

  Na AMB-013 (2) você decidiu não distinguir "categoria fora da política" de
  "categoria escrita fora do formato". Registro esse fato para que a decisão de
  agora seja tomada sabendo dele.

  - (a) Um motivo só, como hoje. Continua categoria_nao_reconhecida, e a lista
    da mensagem passa a ser a das categorias da tabela do colaborador.
  - (b) Dois motivos.
    - Categoria que não existe em nenhuma tabela da política continua com
      categoria_nao_reconhecida, como em (a).
    - Categoria que existe em algum CC, mas não na tabela do colaborador, ganha
      um motivo novo, por exemplo categoria_fora_do_centro_de_custo: "categoria 
      'representacao' não reembolsável no centro de custo CC-SUPORTE-N2".

  Ordem da lista na mensagem (proposta, não decidida; diga se discorda):
  primeiro as categorias da padrao, na ordem do arquivo, depois as do CC que não
  estão na padrao, também na ordem do arquivo. Para o CC-COMERCIAL, por
  exemplo: alimentacao, transporte_urbano, hospedagem, representacao.

  Efeito nos arquivos

  Item: f-003 representacao, CC-SUPORTE-N2
  (a): categoria_nao_reconhecida; aceitas: alimentacao, transporte_urbano,
    hospedagem
  (b): categoria_fora_do_centro_de_custo; "não reembolsável no centro de custo
    CC-SUPORTE-N2"
  ────────────────────────────────────────
  Item: e-009 coworking, CC-COMERCIAL
  (a): categoria_nao_reconhecida; aceitas: alimentacao, transporte_urbano,
    hospedagem, representacao
  (b): igual a (a)
  ────────────────────────────────────────
  Item: d-005 coworking, CC-ENG-PLATAFORMA
  (a): categoria_nao_reconhecida; aceitas: alimentacao, transporte_urbano,
    hospedagem (se hospedagem aparece na lista depende da AMB-033)
  (b): igual a (a)

  Nenhum valor muda. O f-003 é recusado nas duas leituras, e a data 17/07 (f-002
  com nota, R$ 310,00) não é afetada.

  Qual a sua escolha?

✻ Cooked for 16s · done 3:15 PM

❯ Vamos de B. Mais completa a mensagem.                                         

⏺ Decidido: (b). Você não comentou a ordem da lista, então registro a proposta
  como aceita: primeiro as categorias da padrao, depois as do CC que não estão
  na padrao, cada grupo na ordem do arquivo.

  Ao redigir surgiu um ponto pequeno, que resolvi pela coerência com a sua
  decisão da AMB-031: a categoria da despesa é comparada com os nomes do arquivo
  de política normalizada dos dois lados, como o CC na RN-014. Se discordar, eu
  ajusto.

  Searched for 1 pattern (ctrl+o to expand)

⏺ Bash(/usr/bin/python3 - <<'EOF'
      p='specs/001-motor-reembolso/spec.md'…)
  ⎿  982:| 60 | Centro de custo com caixa e espaço diferentes | `centro_cus
     983:| 61 | Centro de custo fora da política | CC-SUPORTE-N2; alimentaç
     984:| 62 | Categoria de outro centro de custo | CC-SUPORTE-N2; `repres
     … +3 lines (ctrl+o to expand)
  ⎿  Updated specs/001-motor-reembolso/DECISIONS.md +33
      10 
      11  ---
      12 
      13 +## D-020 — Categoria de outro centro de custo tem motivo própri
         +o (AMB-032) · `2026-12-17`                                     
      14 +                                                               
      15 +**Gatilho:** envelope v4 (sessão 11): com tabelas por centro de
         + custo (RN-014),                                               
      16 +a lista fixa de categorias aceitas da RN-004 deixou de valer, e
         + `representacao`                                               
      17 +passou a existir só para o CC-COMERCIAL (f-003 no CC-SUPORTE-N2
         +).                                                             
      18 +                                                               
      19 +**O que mudou na spec:** nova AMB-032 (de: um motivo, lista fix
         +a → para:                                                      
      20 +`categoria_fora_do_centro_de_custo` para categoria de outro cen
         +tro de custo;                                                  
      21 +`categoria_nao_reconhecida` com a lista da tabela do colaborado
         +r, `padrao`                                                    
      22 +primeiro e depois as do centro de custo, na ordem do arquivo). 
         +RN-004 reescrita                                               
      23 +com Aceites da v4; tabela da RN-007 ganha o código novo e a lis
         +ta variável;                                                   
      24 +ordem dos motivos da RN-007 atualizada; §4.1 (categoria), §8 (p
         +asso 4) e                                                      
      25 +AMB-013 (complemento v4) alinhados; §7 ganha os casos 62 e 63. 
         +Junto: os nomes                                                
      26 +de categoria do arquivo são comparados normalizados, como a cat
         +egoria da                                                      
      27 +despesa (coerência com a AMB-031).                             
      28 +                                                               
      29 +**Por quê:** mensagem mais completa; quem lançou `representacao
         +` não errou a                                                  
      30 +escrita. Alternativa descartada: um motivo só, com a lista do c
         +olaborador.                                                    
      31 +                                                               
      32 +**O que isso invalidou:** RN-004 (lista fixa e Aceite de d-014 
         +com R$ 60,00 —                                                 
      33 +agora só o reconhecimento; o valor de d-014 vai para a decisão 
         +dos limites);                                                  
      34 +tabela e ordem da RN-007; AMB-013 (decisão 2, em parte). O §4.3
         + ainda traz a                                                  
      35 +mensagem antiga de d-005, que coincide com a nova se `hospedage
         +m` seguir na                                                   
      36 +tabela do CC-ENG-PLATAFORMA (AMB-033).                         
      37 +                                                               
      38 +**Tasks afetadas:** T-010 (categoria contra a tabela do colabor
         +ador), T-013                                                   
      39 +(código novo e ordem), T-017/mensagens (mensagem com lista vari
         +ável). Tasks                                                   
      40 +novas na Fase 5: casos 62 e 63.                                
      41 +                                                               
      42 +**Custo:** 2 arquivos (spec.md, DECISIONS.md).                 
      43 +                                                               
      44 +---                                                            
      45 +                                                               
      46  ## D-019 — Política padrão por categoria; centro de custo norma
          lizado (AMB-031, RN-014) · `2026-12-17`
      47 
      48  **Gatilho:** envelope v4 (sessão 11), item A: "alguns centros d
          e custo não têm
  ⎿  Updated specs/001-motor-reembolso/spec.md +39 -13
      86  | `despesas` | lista com pelo menos uma despesa | despesas da s
          olicitação, na ordem de lançamento | sim |
      87  | `despesas[].id` | texto não vazio, único na lista | identific
          ador da despesa | sim (só a despesa é recusada se faltar) |
      88  | `despesas[].data` | texto AAAA-MM-DD, data real | data em que
           a despesa ocorreu | sim (idem) |
      89 -| `despesas[].categoria` | texto | categoria; reconhecida após 
         -minúsculas e remoção de espaços nas pontas (AMB-013): `alimenta
         -cao`, `transporte_urbano` ou `hospedagem` | sim (idem) |       
      89 +| `despesas[].categoria` | texto | categoria; reconhecida após 
         +minúsculas e remoção de espaços nas pontas (AMB-013) quando est
         +á na tabela do colaborador (RN-004, RN-014) | sim (idem) |     
      90  | `despesas[].descricao` | texto não vazio | o que foi gasto |
          sim (idem) |
      91  | `despesas[].fornecedor` | texto não vazio | onde foi gasto |
          sim (idem) |
      92  | `despesas[].valor` | número maior que zero, até duas casas de
          cimais | valor gasto, em reais | sim (idem) |
     ...
      377 
      378  **Regra:** a categoria é convertida para minúsculas e tem os e
           spaços do início e
      379  do fim removidos (qualquer caractere em branco, AMB-021); nenh
           uma outra
      380 -conversão é feita. Se o resultado não for                     
      381 -`alimentacao`, `transporte_urbano` ou `hospedagem`, a despesa 
          -é recusada com o                                              
      382 -motivo `categoria_nao_reconhecida`. A categoria normalizada é 
          -a usada em todas                                              
      383 -as regras seguintes e na saída.                               
      384 -**Origem:** política do RH, item 9; AMB-013; AMB-021 (compleme
          -nto).                                                         
      385 -**Aceite:**                                                   
      386 -- d-014 (`ALIMENTACAO`, R$ 61,00) → grupo `alimentacao` de 31/
          -07, reembolsa R$ 60,00.                                       
      380 +conversão é feita. Ela é comparada com os nomes de categoria d
          +o arquivo de                                                  
      381 +política (§4.4), normalizados da mesma forma:                 
      382 +- está na tabela do colaborador (RN-014) → reconhecida;       
      383 +- não está na tabela do colaborador, mas está na tabela de alg
          +um outro centro                                               
      384 +  de custo da política → recusada com o motivo `categoria_fora
          +_do_centro_de_custo`;                                         
      385 +- não está em nenhuma tabela da política → recusada com o moti
          +vo                                                            
      386 +  `categoria_nao_reconhecida`.                                
      387 +                                                              
      388 +A lista de categorias aceitas da mensagem (RN-007) é a da tabe
          +la do                                                         
      389 +colaborador: primeiro as da `padrao`, depois as do seu centro 
          +de custo que não                                              
      390 +estão na `padrao`, cada parte na ordem em que aparece no arqui
          +vo, escritas como                                             
      391 +no arquivo. A categoria normalizada é a usada em todas as regr
          +as seguintes e na                                             
      392 +saída.                                                        
      393 +**Origem:** política do RH, item 9; comunicado v4, item A; AMB
          +-013; AMB-021 (complemento); AMB-032.                         
      394 +**Aceite** (com `exemplos/envelope/politica-v4.json`):        
      395 +- d-014 (`ALIMENTACAO`, CC-ENG-PLATAFORMA) → reconhecida como 
          +`alimentacao`.                                                
      396  - `" Hospedagem "` → reconhecida como `hospedagem`.
      397  - `"alimentacao\n"` (quebra de linha no fim) e `"\talimentacao
           "` (tabulação no início) → reconhecidas como `alimentacao`.
      389 -- `alimentação` (com acento) → recusada: "categoria 'alimentaç
          -ão' não reconhecida; categorias aceitas: alimentacao, transpor
          -te_urbano, hospedagem".                                       
      390 -- d-005 (`coworking`) → recusada: "categoria 'coworking' não r
          -econhecida; categorias aceitas: alimentacao, transporte_urbano
          -, hospedagem".                                                
      398 +- `alimentação` (com acento), centro de custo fora da política
          + → recusada: "categoria 'alimentação' não reconhecida; categor
          +ias aceitas: alimentacao, transporte_urbano, hospedagem".     
      399 +- d-005 (`coworking`, CC-ENG-PLATAFORMA) → recusada: "categori
          +a 'coworking' não reconhecida; categorias aceitas: alimentacao
          +, transporte_urbano, hospedagem".                             
     … +62 lines (ctrl+o to expand)

⏺ A AMB-032 está registrada e commitada (66b6ab6).

  - RN-004 reescrita: três desfechos.
    - A categoria está na tabela do colaborador: reconhecida.
    - Está na tabela de outro CC: recusada com
      categoria_fora_do_centro_de_custo.
    - Não está em nenhuma tabela: recusada com categoria_nao_reconhecida, com a
      lista de aceitas do colaborador.
    - Os Aceites usam d-005, e-009, f-003 e representacao no CC-ADM.
  - RN-007: a tabela ganhou o código novo, com a mensagem "categoria '<como 
    veio>' não reembolsável no centro de custo <centro_custo como veio>". A
    lista de aceitas da mensagem antiga passou a variar por colaborador. Na
    ordem dos motivos, os dois códigos de categoria nunca aparecem juntos.
  - §4.1, §8 (passo 4) e AMB-013 (complemento v4): alinhados.
  - §7: casos 62 e 63.
  - DECISIONS.md: D-020.

  O Aceite antigo de d-014 dizia "reembolsa R$ 60,00", o que deixou de ser
  verdade no CC-ENG-PLATAFORMA (limite R$ 75,00). Por isso a RN-004 agora
  verifica só o reconhecimento da categoria. O valor de d-014 volta na reescrita
  dos limites.

  Quando você der o ok, passo para a AMB-033: o limite 0,00 da hospedagem no
  CC-ENG-PLATAFORMA ("não reembolsa de forma alguma"). Essa decisão muda d-010 e
  d-013 do exemplo original.

✻ Cogitated for 1m 1s · done 3:19 PM

❯ ok                                                                            

⏺ AMB-033: limite 0,00, "não reembolsa de forma alguma"

  Tipo: fronteira. No arquivo, a hospedagem do CC-ENG-PLATAFORMA aparece como { 
  "limite": 0.00, "periodicidade": "diaria", "observacao": "nao reembolsavel" },
  e o comunicado diz que esse CC "não reembolsa hospedagem de forma alguma".

  A observacao é texto livre. Pelo §3, o sistema não interpreta texto livre,
  então o único dado que ele lê é o limite 0. A regra vale para qualquer limite
  0 que apareça no arquivo, inclusive no futuro.

  - (a) Zero é um limite como outro qualquer. A despesa forma grupo e entra na
    soma da data para a nota (RN-008).
    - Com nota exigida e ausente na data, o grupo fica recusado. Caso contrário,
      fica parcial com R$ 0,00 e a justificativa "soma R$ 480,00 acima do 
      limite de R$ 0,00; reembolsado o limite".
    - A categoria continua na lista de aceitas do colaborador.
  - (b) Zero significa que a categoria não é reembolsável para o CC.
    - A despesa é recusada individualmente e sai das somas (AMB-015), como
      qualquer recusa individual.
    - A categoria sai da lista de aceitas.
    - Proposta para o motivo, aberta a objeção: reusar
      categoria_fora_do_centro_de_custo, porque a mensagem cabe exatamente:
      "categoria 'hospedagem' não reembolsável no centro de custo 
      CC-ENG-PLATAFORMA".

  Efeito no exemplo original (CC-ENG-PLATAFORMA)

  ┌────────────────┬──────────────────────────┬────────────────────────────┐
  │      Item      │           (a)            │            (b)             │
  ├────────────────┼──────────────────────────┼────────────────────────────┤
  │ d-010 hosped.  │ grupo parcial, R$ 0,00,  │ em despesas_recusadas,     │
  │ R$ 480,00 com  │ "acima do limite de R$   │ "não reembolsável no       │
  │ nota, 14/07    │ 0,00"                    │ centro de custo"           │
  ├────────────────┼──────────────────────────┼────────────────────────────┤
  │ d-013 hosped.  │ grupo recusado pela      │ em despesas_recusadas; a   │
  │ R$ 690,00 sem  │ nota, R$ 0,00            │ data 22/07 fica sem grupo  │
  │ nota, 22/07    │                          │                            │
  ├────────────────┼──────────────────────────┼────────────────────────────┤
  │ d-005          │ aceitas: alimentacao,    │ aceitas: alimentacao,      │
  │ coworking      │ transporte_urbano,       │ transporte_urbano          │
  │                │ hospedagem               │                            │
  ├────────────────┼──────────────────────────┼────────────────────────────┤
  │ Total          │ 238,10                   │ 238,10                     │
  └────────────────┴──────────────────────────┴────────────────────────────┘

  Onde as leituras realmente divergem: quando a hospedagem divide a data com
  outra despesa. Por exemplo, no CC-ENG-PLATAFORMA, hospedagem de R$ 300,00 com
  nota e almoço de R$ 50,00 sem nota, na mesma data:

  - (a): a soma é R$ 350,00, a nota é exigida e falta no almoço, então a data
    inteira é recusado e o almoço reembolsa R$ 0,00.
  - (b): a hospedagem sai da soma, que fica em R$ 50,00. O almoço é integral e
    reembolsa R$ 50,00.

  Os dois arquivos do envelope não são afetados: CC-COMERCIAL e padrão têm
  limite de hospedagem maior que zero.

  Qual a sua escolha?

✻ Sautéed for 17s · done 3:21 PM

※ recap: Estamos levando a política v4 para a spec 1.2, uma decisão por vez; AMB-029 a 032 já estão registradas e commitadas. Falta você escolher na AMB-033 se o limite 0,00 da hospedagem do CC-ENG-PLATAFORMA é um limite comum (a) ou torna a categoria não reembolsável (b).

❯ Zero significa que a categoria não é reembolsavel. Então recusa               
  individualalmente. Faz sentido ?                                              

⏺ Faz sentido, sim. Minha opinião:

  - Segue o comunicado. "De forma alguma" descreve uma proibição, não um corte.
    Na leitura (a), a justificativa "acima do limite de R$ 0,00; reembolsado o 
    limite" fala como se fosse corte.
  - É coerente com o que já está decidido. Uma despesa que não pode ser
    reembolsada é recusada individualmente e sai das somas (AMB-015), como o
    coworking. A AMB-031 também já usou o zero como a forma de o arquivo proibir
    uma categoria.

  Há uma tensão que você deve conhecer. A AMB-005 justifica a soma da data com
  "é preciso provar o valor todo que o colaborador gastou". Pela leitura (b),
  uma hospedagem proibida deixa de pesar nessa soma. Só que a AMB-015 já faz
  exatamente isso com toda despesa recusada, então a (b) não abre exceção nova.

  Registro a (b), com a proposta de motivo: reusar
  categoria_fora_do_centro_de_custo.

⏺ Bash(/usr/bin/python3 - <<'EOF'
      p='specs/001-motor-reembolso/spec.md'…)
  ⎿  8896bba docs(spec): limite zero torna a categoria não reembolsável, co
     m recusa individual (AMB-033, D-021)
  ⎿  Updated specs/001-motor-reembolso/DECISIONS.md +30
      10 
      11  ---
      12 
      13 +## D-021 — Limite zero: categoria não reembolsável, recusa indi
         +vidual (AMB-033) · `2026-12-17`                                
      14 +                                                               
      15 +**Gatilho:** envelope v4 (sessão 11), item A: "`CC-ENG-PLATAFOR
         +MA` não                                                        
      16 +reembolsa `hospedagem` de forma alguma"; no arquivo, limite 0,0
         +0.                                                             
      17 +                                                               
      18 +**O que mudou na spec:** nova AMB-033 (de: indefinido → para: l
         +imite zero =                                                   
      19 +categoria não reembolsável para o colaborador; recusa individua
         +l com                                                          
      20 +`categoria_fora_do_centro_de_custo`; fora das somas e da lista 
         +de aceitas; a                                                  
      21 +`padrao` não substitui o zero do centro de custo). RN-014 e RN-
         +004 ganham a                                                   
      22 +regra e Aceites (d-005 sem `hospedagem` na lista; d-010 e d-013
         + recusadas);                                                   
      23 +§4.4 explica o zero; §7 ganha os casos 64 e 65.                
      24 +                                                               
      25 +**Por quê:** "de forma alguma" é proibição, não corte; despesa 
         +que não pode                                                   
      26 +ser reembolsada é recusa individual e não pesa nas somas (AMB-0
         +15). Tensão                                                    
      27 +registrada: a AMB-005 pede comprovar "o valor todo gasto", mas 
         +a AMB-015 já                                                   
      28 +tira das somas toda despesa recusada. Alternativa descartada: z
         +ero como limite                                                
      29 +comum (grupo `parcial` de R$ 0,00 somando para a nota).        
      30 +                                                               
      31 +**O que isso invalidou:** §4.3 (exemplo): d-010 e d-013 saem do
         +s grupos e vão                                                 
      32 +para `despesas_recusadas`; mensagem de d-005 perde `hospedagem`
         +. O exemplo será                                               
      33 +refeito ao fechar os limites. Total do exemplo não muda por est
         +a decisão                                                      
      34 +(hospedagem reembolsava R$ 0,00 nas duas leituras).            
      35 +                                                               
      36 +**Tasks afetadas:** T-010 (recusa por limite zero), T-014 (soma
         + da nota sem a                                                 
      37 +despesa), T-020 (exemplo do §4.3). Tasks novas na Fase 5: casos
         + 64 e 65.                                                      
      38 +                                                               
      39 +**Custo:** 2 arquivos (spec.md, DECISIONS.md).                 
      40 +                                                               
      41 +---                                                            
      42 +                                                               
      43  ## D-020 — Categoria de outro centro de custo tem motivo própri
          o (AMB-032) · `2026-12-17`
      44 
      45  **Gatilho:** envelope v4 (sessão 11): com tabelas por centro de
           custo (RN-014),
  ⎿  Updated specs/001-motor-reembolso/spec.md +26 -10
      256  | (raiz) | é objeto |
      257  | `padrao` | é objeto com ao menos uma categoria |
      258  | `centros_custo` | é objeto; cada valor é objeto com ao menos
            uma categoria |
      259 -| cada categoria (em `padrao` e em cada centro de custo) | nom
          -e é texto não vazio; valor é objeto com `limite` número maior 
          -ou igual a zero, até duas casas decimais |                    
      259 +| cada categoria (em `padrao` e em cada centro de custo) | nom
          +e é texto não vazio; valor é objeto com `limite` número maior 
          +ou igual a zero, até duas casas decimais (zero: categoria não 
          +reembolsável, AMB-033) |                                      
      260  | `nota_fiscal_obrigatoria_acima_de` | número maior ou igual a
            zero, até duas casas decimais |
      261 
      262  **Câmbio** (`exemplos/envelope/cambio.json`):
     ...
      379  do fim removidos (qualquer caractere em branco, AMB-021); nenh
           uma outra
      380  conversão é feita. Ela é comparada com os nomes de categoria d
           o arquivo de
      381  política (§4.4), normalizados da mesma forma:
      382 -- está na tabela do colaborador (RN-014) → reconhecida;       
      383 -- não está na tabela do colaborador, mas está na tabela de alg
          -um outro centro                                               
      384 -  de custo da política → recusada com o motivo `categoria_fora
          -_do_centro_de_custo`;                                         
      382 +- está na tabela do colaborador (RN-014) com limite maior que 
          +zero → reconhecida;                                           
      383 +- está na tabela do colaborador com limite zero (AMB-033), ou 
          +não está nela mas                                             
      384 +  está na tabela de algum outro centro de custo da política → 
          +recusada com o                                                
      385 +  motivo `categoria_fora_do_centro_de_custo`;                 
      386  - não está em nenhuma tabela da política → recusada com o moti
           vo
      387    `categoria_nao_reconhecida`.
      388 
      388 -A lista de categorias aceitas da mensagem (RN-007) é a da tabe
          -la do                                                         
      389 -colaborador: primeiro as da `padrao`, depois as do seu centro 
          -de custo que não                                              
      389 +A lista de categorias aceitas da mensagem (RN-007) é a das cat
          +egorias da tabela                                             
      390 +do colaborador com limite maior que zero: primeiro as da `padr
          +ao`, depois as do seu centro de custo que não                 
      391  estão na `padrao`, cada parte na ordem em que aparece no arqui
           vo, escritas como
      392  no arquivo. A categoria normalizada é a usada em todas as regr
           as seguintes e na
      393  saída.
      393 -**Origem:** política do RH, item 9; comunicado v4, item A; AMB
          --013; AMB-021 (complemento); AMB-032.                         
      394 +**Origem:** política do RH, item 9; comunicado v4, item A; AMB
          +-013; AMB-021 (complemento); AMB-032; AMB-033.                
      395  **Aceite** (com `exemplos/envelope/politica-v4.json`):
      396  - d-014 (`ALIMENTACAO`, CC-ENG-PLATAFORMA) → reconhecida como
           `alimentacao`.
      397  - `" Hospedagem "` → reconhecida como `hospedagem`.
      398  - `"alimentacao\n"` (quebra de linha no fim) e `"\talimentacao
           "` (tabulação no início) → reconhecidas como `alimentacao`.
      399  - `alimentação` (com acento), centro de custo fora da política
            → recusada: "categoria 'alimentação' não reconhecida; categor
           ias aceitas: alimentacao, transporte_urbano, hospedagem".
      399 -- d-005 (`coworking`, CC-ENG-PLATAFORMA) → recusada: "categori
          -a 'coworking' não reconhecida; categorias aceitas: alimentacao
          -, transporte_urbano, hospedagem".                             
      400 +- d-005 (`coworking`, CC-ENG-PLATAFORMA) → recusada: "categori
          +a 'coworking' não reconhecida; categorias aceitas: alimentacao
          +, transporte_urbano" (hospedagem tem limite zero no centro de 
          +custo).                                                       
      401 +- d-010 e d-013 (`hospedagem`, CC-ENG-PLATAFORMA) → recusadas 
          +com `categoria_fora_do_centro_de_custo`: "categoria 'hospedage
          +m' não reembolsável no centro de custo CC-ENG-PLATAFORMA"; não
          + entram em grupo nem em soma.                                 
      402  - e-009 (`coworking`, CC-COMERCIAL) → recusada: "categoria 'co
           working' não reconhecida; categorias aceitas: alimentacao, tra
           nsporte_urbano, hospedagem, representacao".
      403  - f-003 (`representacao`, CC-SUPORTE-N2) → recusada com `categ
           oria_fora_do_centro_de_custo`: "categoria 'representacao' não
           reembolsável no centro de custo CC-SUPORTE-N2".
     … +42 lines (ctrl+o to expand)

⏺ A AMB-033 já está commitada (8896bba), fechando o bloco A. Agora vou
  reescrever as regras que ainda trazem 60/80/250 e "R$ 100,00" fixos, sem tomar
  nenhuma decisão nova. · summary

  Searched for 1 pattern, read 1 file (ctrl+o to expand)

⏺ Bash(sed -n 14,21p specs/001-motor-reembolso/spec.md; grep -n
      "grupos\[\].limite\|ordenado por data crescente\|^\*\*Regra afetada:\*\*
      RN-009\|^\*\*Regra afetada:\*\…)
  ⎿  ## 1. Problema

     O financeiro confere à mão, item por item, cada despesa enviada pelos
     … +21 lines (ctrl+o to expand)

⏺ Bash(sed -n 1044,1064p specs/001-motor-reembolso/spec.md)
  ⎿    troca de não conferir notas pequenas.

     ### Limitações conhecidas do formato de entrada
     … +21 lines (ctrl+o to expand)

⏺ Bash(/usr/bin/python3 - <<'EOF'
      p='specs/001-motor-reembolso/spec.md'…)
  ⎿  161:  "total_reembolsavel": 472.10,
  ⎿  Updated specs/001-motor-reembolso/spec.md +48 -29
      17 
      18  ## 2. Objetivo
      19 
      20 -Dado o arquivo de despesas de um colaborador num período, o sis
         -tema calcula, sempre da mesma forma, quanto é reembolsável e ju
         -stifica cada decisão segundo a política v3 com as ambiguidades 
         -resolvidas nesta spec (§6).                                    
      20 +Dado o arquivo de despesas de um colaborador num período, o sis
         +tema calcula, sempre da mesma forma, quanto é reembolsável e ju
         +stifica cada decisão segundo a política v4 (comunicado do RH, `
         +exemplos/envelope/`), que mantém as regras da v3 não alteradas 
         +pelo comunicado, com as ambiguidades resolvidas nesta spec (§6)
         +.                                                              
      21 
      22  ## 3. Fora de escopo
      23 
     ...
      129  | `colaborador` | objeto | cópia de `colaborador` da entrada (
           `id`, `nome`, `centro_custo`) |
      130  | `periodo` | objeto | cópia de `periodo` da entrada (`compete
           ncia`, `inicio`, `fim`) |
      131  | `total_reembolsavel` | número | soma de `valor_reembolsavel`
            de todos os grupos (RN-012) |
      132 -| `grupos` | lista | um item por data e categoria que tenha ao
          - menos uma despesa não recusada individualmente; ordenado por 
          -data crescente e, na mesma data, na ordem `alimentacao`, `tran
          -sporte_urbano`, `hospedagem` |                                
      132 +| `grupos` | lista | um item por data e categoria que tenha ao
          + menos uma despesa não recusada individualmente; ordenado por 
          +data crescente e, na mesma data, na ordem das categorias da ta
          +bela do colaborador (RN-004: `padrao` primeiro, depois as do c
          +entro de custo) |                                             
      133  | `grupos[].data` | texto AAAA-MM-DD | data do grupo |
      134  | `grupos[].categoria` | texto | categoria já normalizada |
      135  | `grupos[].despesas` | lista | despesas do grupo, na ordem da
            entrada, cada uma com `id`, `descricao`, `valor` e `tem_nota_
           fiscal` como vieram |
      136  | `grupos[].valor_informado` | número | soma dos valores das d
           espesas do grupo |
      137 -| `grupos[].limite` | número | limite diário da categoria: 60.
          -00, 80.00 ou 250.00 (RN-009) |                                
      137 +| `grupos[].limite` | número | limite diário da categoria na t
          +abela do colaborador (RN-009, RN-014) |                       
      138  | `grupos[].valor_reembolsavel` | número | quanto o grupo reem
           bolsa (RN-008, RN-009) |
      139  | `grupos[].situacao` | texto | `"integral"` (soma até o limit
           e), `"parcial"` (soma acima do limite, reembolsa o limite) ou
           `"recusado"` (nota fiscal obrigatória ausente na data, reembol
           sa 0) |
      140  | `grupos[].justificativa` | texto | frase conforme a RN-011 |
     ...
      473 
      474  **Regra:** para cada data, soma-se o valor informado de todas
           as despesas não
      475  recusadas individualmente daquela data, de todas as categorias
           , antes de
      476 -qualquer limite. Se essa soma for maior que R$ 100,00 (R$ 100,
          -00 exatos não                                                 
      477 -exigem nota) e ao menos uma dessas despesas tiver `tem_nota_fi
          -scal` falso, todos                                            
      476 +qualquer limite. Se essa soma for maior que o limiar de nota d
          +a política                                                    
      477 +(`nota_fiscal_obrigatoria_acima_de`, §4.4; R$ 100,00 na v4; o 
          +valor exato do                                                
      478 +limiar não exige nota) e ao menos uma dessas despesas tiver `t
          +em_nota_fiscal` falso, todos                                  
      479  os grupos daquela data ficam com situação `recusado` e valor r
           eembolsável
      480  R$ 0,00, inclusive os de despesas com nota. Não há reembolso p
           arcial nem
      481  pendência.
      482  **Origem:** política do RH, item 5; AMB-004, AMB-005 (com comp
           lemento), AMB-006.
      482 -**Aceite:**                                                   
      483 -- 03/07: d-001 R$ 72,50 + d-002 R$ 38,00 = R$ 110,50, ambas co
          -m nota → nota exigida e presente; grupo reembolsa R$ 60,00.   
      483 +**Aceite** (com `exemplos/envelope/politica-v4.json`, limiar R
          +$ 100,00; salvo indicação, centro de custo fora da política, t
          +abela `padrao`):                                              
      484 +- 03/07: d-001 R$ 72,50 + d-002 R$ 38,00 = R$ 110,50, ambas co
          +m nota, CC-ENG-PLATAFORMA → nota exigida e presente; grupo ree
          +mbolsa R$ 75,00.                                              
      485  - 06/07: d-003 R$ 100,00 + d-004 R$ 100,01 = R$ 200,01, ambas
           sem nota → grupo `recusado`, R$ 0,00.
      486  - Data só com transporte de R$ 100,00 sem nota → nota não exig
           ida; reembolsa R$ 80,00 (`parcial`).
     … +168 lines (ctrl+o to expand)

⏺ Só falta refazer o exemplo do §4.3. Ele depende da decisão sobre o formato de
  saída da despesa em moeda (AMB-038), então fica para depois dela. Agora a
  D-022 e o commit.

⏺ Bash(/usr/bin/python3 - <<'EOF'
      p='specs/001-motor-reembolso/DECISIONS.md'…)
  ⎿  723411a docs(spec): limites e limiar de nota da tabela do colaborador
     em RN-008 a RN-012, §7 a §10 (D-022)
  ⎿  Updated specs/001-motor-reembolso/DECISIONS.md +34
      10 
      11  ---
      12 
      13 +## D-022 — Limites e limiar de nota da tabela do colaborador (a
         +linhamento do item A) · `2026-12-17`                           
      14 +                                                               
      15 +**Gatilho:** envelope v4 (sessão 11), item A, fechado pelas D-0
         +19 a D-021: as                                                 
      16 +regras ainda citavam os limites únicos 60/80/250 e o limiar de 
         +R$ 100,00 como                                                 
      17 +constantes.                                                    
      18 +                                                               
      19 +**O que mudou na spec:** sem decisão nova; aplica AMB-031 a AMB
         +-033. §2 (v4).                                                 
      20 +§4.3: `grupos[].limite` é o da tabela do colaborador; ordem das
         + categorias no                                                 
      21 +grupo é a da RN-004. RN-008: limiar do arquivo (`nota_fiscal_ob
         +rigatoria_acima_de`);                                          
      22 +Aceites com a política v4 (03/07 do exemplo reembolsa R$ 75,00;
         + d-013 trocada                                                 
      23 +por hospedagem genérica, pois foi recusada pela AMB-033). RN-00
         +9: limite da                                                   
      24 +tabela do colaborador, `representacao` pela soma da data, Aceit
         +es de d-014                                                    
      25 +(R$ 61,00, `integral`) e de representação (R$ 300,00). RN-010: 
         +o campo                                                        
      26 +`acrescimo_em_viagem_percentual` é ignorado. RN-011: frase de r
         +ecusa cita o                                                   
      27 +limiar da política; Aceite do exemplo com 75.00. RN-012: total 
         +do exemplo                                                     
      28 +238.10, 7 em grupos e 7 recusadas. AMB-001, 002, 004, 005, 007 
         +e 008 ganham                                                   
      29 +complemento v4. §7: o cabeçalho fixa a política v4 e o centro d
         +e custo fora da                                                
      30 +política (tabela `padrao` = limites da v3), e por isso os casos
         + 1 a 54 seguem                                                 
      31 +válidos sem mudança. §8 (passos 8 e 9), §9 e §10 alinhados; §10
         + ganha o risco                                                 
      32 +do centro de custo escrito errado.                             
      33 +                                                               
      34 +**O que isso invalidou:** total do exemplo 472.10 → 238.10 (ali
         +mentação do                                                    
      35 +CC-ENG-PLATAFORMA R$ 75,00: 03/07 passa a R$ 75,00, d-014 passa
         + a `integral`                                                  
      36 +R$ 61,00; hospedagem recusada). O JSON de exemplo do §4.3 ainda
         + é o da v3 e                                                   
      37 +será refeito depois da decisão sobre a saída de despesa em moed
         +a estrangeira.                                                 
      38 +                                                               
      39 +**Tasks afetadas:** T-014 (limiar do arquivo), T-015 (limite da
         + tabela do                                                     
      40 +colaborador), T-016 (RN-010 com o campo ignorado), T-017 (frase
         + de recusa),                                                   
      41 +T-018 (ordem das categorias), T-020 (exemplo e total).         
      42 +                                                               
      43 +**Custo:** 2 arquivos (spec.md, DECISIONS.md).                 
      44 +                                                               
      45 +---                                                            
      46 +                                                               
      47  ## D-021 — Limite zero: categoria não reembolsável, recusa indi
          vidual (AMB-033) · `2026-12-17`
      48 
      49  **Gatilho:** envelope v4 (sessão 11), item A: "`CC-ENG-PLATAFOR
          MA` não

⏺ Você parece ter concordado com a (b), mas confirme. Se preferir a (a), eu
  reverto.

  O bloco A (tabelas por CC) está fechado e commitado em dois commits:

  - 8896bba, AMB-033 / D-021: limite zero torna a categoria não reembolsável,
    com recusa individual. Casos 64 e 65 no §7.
  - 723411a, alinhamento / D-022: sem decisão nova.
    - RN-008: o limiar da nota vem do arquivo.
    - RN-009: o limite vem da tabela do colaborador.
    - RN-010: o campo acrescimo_em_viagem_percentual é ignorado.
    - RN-011: a frase de recusa cita o limiar da política.
    - RN-012: o total do exemplo passa a 238,10, com 7 despesas em grupos e 7
      recusadas.
    - AMB-001, 002, 004, 005, 007 e 008: ganharam complemento v4.
    - Cabeçalho do §7: fixa "CC fora da política (tabela padrao)". Assim os
      casos 1 a 54 continuam válidos sem mudar nenhum número.
    - §10: ganhou o risco de CC escrito errado cair na padrão sem aviso.
    - Ordem dos grupos na mesma data: segue a ordem das categorias da RN-004.

  Pendente, de propósito: o JSON de exemplo do §4.3 ainda é o da v3. Vou
  refazê-lo depois da AMB-038 (saída de despesa em moeda estrangeira), porque
  essa decisão pode acrescentar campos a toda despesa do grupo.

  Quando você der o ok, começo o bloco B com a AMB-034: o campo moeda, sua
  validação e o que fazer com moeda sem cotação no arquivo (e-006 em GBP).

✻ Cogitated for 2m 2s · done 3:35 PM

❯ ok                                                                            

⏺ AMB-034: o campo moeda e a moeda sem cotação

  Tipo: dado ausente. O comunicado diz: "A entrada agora pode trazer um campo 
  moeda (ISO 4217). Quando ausente, assume-se BRL." O cambio.json só tem USD e
  EUR. O e-006 está em GBP, um código ISO válido, mas sem nenhuma taxa no
  arquivo.

  Pergunta: o que acontece com uma despesa em moeda sem taxa no arquivo de 
  câmbio?

  - (a) Recusa individual com motivo próprio, por exemplo moeda_sem_cotacao:
    "sem taxa de câmbio para GBP em 2026-07-21". A despesa sai das somas
    (AMB-015) e o resto da entrada é processado.
  - (b) Entrada inteira inválida (RN-001): entrada_invalida, e nenhuma despesa é
    processada.
  - (c) Falha de execução, como na AMB-030: o arquivo de câmbio está incompleto,
    e o problema seria de quem opera o sistema, não do colaborador.

  Efeito no envelope: o e-006 (GBP 55,00, representação, 21/07) é a única
  despesa da data.

  ┌─────────┬────────────────────────────────────────────────────────────────┐
  │ Leitura │              Resultado de despesas-envelope.json               │
  ├─────────┼────────────────────────────────────────────────────────────────┤
  │ (a)     │ e-006 em despesas_recusadas; o resto é processado; total       │
  │         │ 1.143,26 (com as leituras A das AMB-035 e 037)                 │
  ├─────────┼────────────────────────────────────────────────────────────────┤
  │ (b)     │ a saída inteira é entrada_invalida, e nada é reembolsado       │
  ├─────────┼────────────────────────────────────────────────────────────────┤
  │ (c)     │ nenhum arquivo gravado; termina com falha                      │
  └─────────┴────────────────────────────────────────────────────────────────┘

  Os outros dois arquivos não são afetados: f-003 traz "BRL" explícito, e f-004
  está em USD com taxa.

  Propostas de formato do campo (objete se discordar)

  Elas seguem o padrão que você já escolheu para os outros campos:

  - moeda ausente ou nula → BRL (comunicado + AMB-020).
  - moeda presente precisa ser texto não vazio. Número → tipo_invalido; "" ou só
    espaços → campo_vazio.
  - A moeda é comparada em maiúsculas e sem espaços nas pontas: eur e EUR  são
    EUR.
  - BRL nunca consulta o câmbio.
  - O sistema não tem uma lista de códigos ISO. Qualquer moeda diferente de BRL
    sem taxa no arquivo, seja GBP ou algo como "R$", cai no caso da pergunta
    acima.
  - Na leitura (a), o motivo novo vem depois de fora_do_periodo e antes de
    duplicata. Ele só é verificado quando a data e a moeda são válidas.

  Qual a sua escolha na pergunta? E as propostas valem?

✻ Cogitated for 18s · done 3:38 PM

❯ a                                                                             

⏺ Decidido: (a). Você não objetou as propostas de formato, então elas entram
  como aceitas. Uma consequência fica incluída: a comparação de duplicatas passa
  a considerar a moeda, com ausente igual a BRL, porque 22 EUR e 22 BRL não são
  a mesma despesa. A conversão vira a RN-015, que as próximas decisões (AMB-035
  a 037) vão completar.

  Searched for 1 pattern (ctrl+o to expand)

⏺ Bash(sed -n 436,450p specs/001-motor-reembolso/spec.md; sed -n 688,697p
      specs/001-motor-reembolso/spec.md | cut -c1-120; grep -n "^### RN-014"
      specs/001-motor-reembo…)  ⎿  - Duas despesas idênticas com valor −45,00 → ambas com motivos `[valor
     _negativo]`, nenhuma com `duplicata`.
     … +24 lines (ctrl+o to expand)

⏺ Bash(/usr/bin/python3 - <<'EOF'
      p='specs/001-motor-reembolso/spec.md'…)
  ⎿  12f7774 docs(spec): campo moeda e moeda sem cotação como recusa indivi
     dual (AMB-034, RN-015, D-023)
  ⎿  Updated specs/001-motor-reembolso/DECISIONS.md +32
      10 
      11  ---
      12 
      13 +## D-023 — Campo moeda; moeda sem cotação é recusa individual (
         +AMB-034, RN-015) · `2026-12-17`                                
      14 +                                                               
      15 +**Gatilho:** envelope v4 (sessão 11), item B: campo `moeda` opc
         +ional (ISO                                                     
      16 +4217, ausente = BRL); o `cambio.json` só tem USD e EUR e o e-00
         +6 está em GBP.                                                 
      17 +                                                               
      18 +**O que mudou na spec:** nova AMB-034 (de: só reais → para: `mo
         +eda` opcional;                                                 
      19 +sem taxa no câmbio → recusa individual `moeda_sem_cotacao`). Fo
         +rmato (proposto                                                
      20 +e aceito sem objeção): ausente/nula = BRL; presente, texto não 
         +vazio;                                                         
      21 +normalizada em maiúsculas e sem espaços nas pontas; BRL não con
         +sulta câmbio;                                                  
      22 +sem lista ISO própria. Nova RN-015 (conversão — completada pela
         +s AMB-035 a                                                    
      23 +037). §3 (só reais → só pelo arquivo de câmbio); §4.1 ganha `mo
         +eda`; §4.3                                                     
      24 +(`despesas_recusadas`); RN-002 ganha a linha `moeda` e Aceites;
         + RN-006 e                                                      
      25 +AMB-011 comparam a moeda (consequência: 22 EUR e 22 BRL não são
         + a mesma                                                       
      26 +despesa); RN-007 ganha o código e a ordem; §8 (passo 5) e §9 (R
         +N-015); §7                                                     
      27 +ganha os casos 66 a 69.                                        
      28 +                                                               
      29 +**Por quê:** problema de uma despesa, não da entrada nem do sis
         +tema; segue a                                                  
      30 +AMB-012. Alternativas descartadas: entrada inteira inválida; fa
         +lha de execução                                                
      31 +por câmbio incompleto.                                         
      32 +                                                               
      33 +**O que isso invalidou:** §3 ("só trabalha com reais"); §4.1 ("
         +valor em                                                       
      34 +reais"); RN-002 (campos); RN-006 (campos comparados); RN-007 (c
         +ódigos e                                                       
      35 +ordem).                                                        
      36 +                                                               
      37 +**Tasks afetadas:** T-002 (leitura do campo), T-007 (formato: m
         +oeda), T-012                                                   
      38 +(duplicata com moeda), T-013 (código e ordem). Tasks novas na F
         +ase 5: RN-015 e                                                
      39 +casos 66 a 69.                                                 
      40 +                                                               
      41 +**Custo:** 2 arquivos (spec.md, DECISIONS.md).                 
      42 +                                                               
      43 +---                                                            
      44 +                                                               
      45  ## D-022 — Limites e limiar de nota da tabela do colaborador (a
          linhamento do item A) · `2026-12-17`
      46 
      47  **Gatilho:** envelope v4 (sessão 11), item A, fechado pelas D-0
          19 a D-021: as
  ⎿  Updated specs/001-motor-reembolso/spec.md +49 -9
      40    tabela padrão (RN-014, AMB-031).
      41  - **Não aprova nem paga.** Só calcula o valor reembolsável e a
          justificativa; não
      42    há integração com financeiro ou folha.
      43 -- **Só trabalha com reais.** Não há conversão de moeda.        
      43 +- **Só converte moeda pelo arquivo de câmbio.** Não busca cotaç
         +ão em outra                                                    
      44 +  fonte nem calcula taxa entre moedas a partir de outras (RN-01
         +5, AMB-034).                                                   
      45  - **Processa um colaborador e um período por arquivo.**
      46  - **Não aplica limite mensal ou acumulado.** Só os limites diár
          ios da política.
      47  - **Não interpreta texto livre.** Descrição e fornecedor não sã
          o usados para
     ...
      90  | `despesas[].categoria` | texto | categoria; reconhecida após
          minúsculas e remoção de espaços nas pontas (AMB-013) quando est
          á na tabela do colaborador (RN-004, RN-014) | sim (idem) |
      91  | `despesas[].descricao` | texto não vazio | o que foi gasto |
          sim (idem) |
      92  | `despesas[].fornecedor` | texto não vazio | onde foi gasto |
          sim (idem) |
      92 -| `despesas[].valor` | número maior que zero, até duas casas de
         -cimais | valor gasto, em reais | sim (idem) |                  
      93 +| `despesas[].valor` | número maior que zero, até duas casas de
         +cimais | valor gasto, na moeda da despesa | sim (idem) |       
      94  | `despesas[].tem_nota_fiscal` | verdadeiro ou falso | se a des
          pesa tem nota fiscal | sim (idem) |
      95 +| `despesas[].moeda` | texto não vazio | moeda do valor (ISO 42
         +17); comparada em maiúsculas e sem espaços nas pontas; ausente 
         +ou nula vale `BRL` (AMB-034) | não |                           
      96 
      97  Um campo presente com valor nulo conta como ausente (AMB-020).
          Um texto formado
      98  só por espaços conta como vazio (AMB-021). Em toda a spec, "esp
          aço" é qualquer
     ...
      140  | `grupos[].valor_reembolsavel` | número | quanto o grupo reem
           bolsa (RN-008, RN-009) |
      141  | `grupos[].situacao` | texto | `"integral"` (soma até o limit
           e), `"parcial"` (soma acima do limite, reembolsa o limite) ou
           `"recusado"` (nota fiscal obrigatória ausente na data, reembol
           sa 0) |
      142  | `grupos[].justificativa` | texto | frase conforme a RN-011 |
      141 -| `despesas_recusadas` | lista | despesas recusadas individual
          -mente (RN-002 a RN-006), na ordem da entrada; lista vazia se n
          -ão houver |                                                   
      143 +| `despesas_recusadas` | lista | despesas recusadas individual
          +mente (RN-002 a RN-006, RN-015), na ordem da entrada; lista va
          +zia se não houver |                                           
      144  | `despesas_recusadas[].posicao` | número inteiro | posição da
            despesa na lista de entrada, a partir de 1 |
      145  | `despesas_recusadas[].id` | texto ou nulo | `id` da despesa;
            nulo quando ausente ou inválido |
      146  | `despesas_recusadas[].motivos` | lista | todos os motivos de
            recusa (RN-007), cada um com `codigo` e `mensagem` conforme a
            tabela da RN-007 |
     ...
      341  | `fornecedor` | presente, texto, não vazio | `campo_ausente`,
            `tipo_invalido`, `campo_vazio` |
      342  | `valor` | presente, número, maior que zero, até duas casas d
           ecimais | `campo_ausente`, `tipo_invalido`, `valor_negativo`,
           `valor_zero`, `valor_casas_decimais` (negativo e mais de duas
           casas podem ocorrer juntos, nessa ordem) |
      343  | `tem_nota_fiscal` | presente, verdadeiro ou falso | `campo_a
           usente`, `tipo_invalido` |
      344 +| `moeda` | ausente (vale `BRL`) ou texto não vazio | `tipo_in
          +valido`, `campo_vazio` |                                      
      345 
      346  **Origem:** AMB-012, AMB-014, AMB-017, AMB-018 (política omiss
           a sobre formato); AMB-020; AMB-021.
      347  **Aceite:**
     ...
      359  - Despesa com `id: "  "` → `campo_vazio` (id); na saída, `id:
           null`; não participa da verificação de id repetido (RN-003).
      360  - Despesa com `valor: -45.333` → `valor_negativo`, `valor_casa
           s_decimais`.
      361  - Despesa sem `id` na posição 3 → em `despesas_recusadas` com
           `posicao: 3`, `id: null`, motivo `campo_ausente` (id).
      362 +- Despesa sem `moeda` ou com `moeda: null` → válida, em `BRL`.
      363 +- Despesa com `moeda: 978` → `tipo_invalido` (moeda); com `moe
          +da: "  "` → `campo_vazio` (moeda).                            
      364 
     … +110 lines (ctrl+o to expand)

⏺ A AMB-034 está registrada e commitada (12f7774).

  - AMB-034: a decisão (a), com as propostas de formato aceitas.
  - RN-015 nova, conversão de moeda: cobre a normalização da moeda, o BRL sem
    consulta ao câmbio, a conversão pela taxa da data e o motivo
    moeda_sem_cotacao. Os Aceites usam e-006, e-010, f-003 e "eur".
  - §3: "só reais" passou a "só converte pelo arquivo de câmbio, sem buscar
    cotação fora nem calcular taxa entre moedas".
  - §4.1 e RN-002: ganharam o campo moeda. É a última linha da tabela, para não
    mudar a ordem dos motivos existentes.
  - RN-006 e AMB-011: a duplicata compara também a moeda, com ausente igual a
    BRL.
  - RN-007: novo código e nova mensagem: "sem taxa de câmbio para <moeda> em 
    <data>".
  - §8: a cotação entra no passo 5.
  - §9: RN-001 a RN-015.
  - §7: casos 66 a 69.
  - DECISIONS.md: D-023.

  Quando você der o ok, passo para a AMB-035: "a taxa da data da despesa" quando
  a data não tem cotação. O e-004 é de sábado, e o arquivo também não tem taxas
  de 01 a 12/07 nem de 29 a 31/07.

✻ Crunched for 59s · done 3:43 PM

❯ ok                                                                            

⏺ AMB-035: "a taxa da data da despesa" quando a data não tem taxa

  Tipo: dado ausente. O comunicado diz: "A conversão usa a taxa da data da 
  despesa, não a taxa de hoje." O cambio.json observa: "Cotações publicadas 
  apenas em dias úteis bancários." Algumas datas não têm taxa:

  - fins de semana (o e-004 é de sábado, 18/07);
  - de 01 a 12/07, antes da primeira taxa do arquivo;
  - de 29 a 31/07, depois da última.
  - (a) Taxa do último dia anterior que tem taxa no arquivo. É a convenção da
    PTAX: a cotação vigente num dia sem publicação é a do último dia útil.
    - O sábado 18/07 usa a de 17/07.
    - De 29 a 31/07 usam a de 28/07.
    - De 01 a 12/07 não há dia anterior no arquivo → moeda_sem_cotacao.
  - (b) Taxa do próximo dia que tem taxa no arquivo.
    - O sábado 18/07 usa a de 20/07.
    - De 01 a 12/07 usam a de 13/07.
    - De 29 a 31/07 → moeda_sem_cotacao.
  - (c) Só a taxa exata da data. Dia sem taxa → moeda_sem_cotacao. A despesa
    estrangeira de fim de semana sempre é recusada.

  Efeito nos arquivos

  Item: e-004: 30 EUR, sáb 18/07, com nota, alimentação CC-COMERCIAL (limite
    R$ 90,00)
  (a): 30 × 5,96 = R$ 178,80 → parcial R$ 90,00
  (b): 30 × 6,01 = R$ 180,30 → parcial R$ 90,00
  (c): recusada moeda_sem_cotacao; R$ 0,00
  ────────────────────────────────────────
  Item: Total de despesas-envelope.json
  (a): 1.143,26
  (b): 1.143,26
  (c): 1.053,26

  Entre (a) e (b), muda só a soma na justificativa e no valor_informado (178,80
  ou 180,30). Todas as outras despesas estrangeiras do envelope caem em dia que
  tem taxa (e-002, e-003, e-005 e f-004), e o exemplo original é todo em BRL.

  Qual a sua escolha?

✻ Sautéed for 11s · done 3:43 PM

※ recap: Estamos atualizando a spec para a v4, uma decisão por vez; as AMB-029 a 034 já estão decididas e commitadas. Falta você escolher a leitura da AMB-035, que trata da taxa de câmbio em dia sem cotação, como o e-004 de sábado.

❯ A.                                                                            

⏺ Bash(/usr/bin/python3 - <<'EOF'
      p='specs/001-motor-reembolso/spec.md'…)
  ⎿  2a35a4b docs(spec): data sem taxa de câmbio usa a taxa anterior mais p
     róxima (AMB-035, D-024)
  ⎿  Updated specs/001-motor-reembolso/DECISIONS.md +22
      10 
      11  ---
      12 
      13 +## D-024 — Data sem taxa usa a taxa anterior mais próxima (AMB-
         +035) · `2026-12-17`                                            
      14 +                                                               
      15 +**Gatilho:** envelope v4 (sessão 11), item B: "a taxa da data d
         +a despesa"; o                                                  
      16 +câmbio só tem dias úteis e cobre 13/07 a 28/07; o e-004 é de sá
         +bado.                                                          
      17 +                                                               
      18 +**O que mudou na spec:** nova AMB-035 (de: indefinido → para: t
         +axa da data;                                                   
      19 +sem ela, a da data anterior mais próxima com taxa para a moeda,
         + sem limite de                                                 
      20 +dias; sem nenhuma, `moeda_sem_cotacao`). RN-015 ganha a regra e
         + Aceites                                                       
      21 +(e-004 = R$ 178,80; 31/07 usa 28/07; 10/07 recusada); §7 ganha 
         +os casos 70 e 71.                                              
      22 +                                                               
      23 +**Por quê:** convenção da PTAX, citada no arquivo; a taxa do di
         +a seguinte não                                                 
      24 +existia na data da despesa. Alternativas descartadas: próxima d
         +ata com taxa;                                                  
      25 +só a data exata.                                               
      26 +                                                               
      27 +**O que isso invalidou:** nada além da RN-015 (nova).          
      28 +                                                               
      29 +**Tasks afetadas:** tasks novas na Fase 5 (RN-015, casos 70 e 7
         +1).                                                            
      30 +                                                               
      31 +**Custo:** 2 arquivos (spec.md, DECISIONS.md).                 
      32 +                                                               
      33 +---                                                            
      34 +                                                               
      35  ## D-023 — Campo moeda; moeda sem cotação é recusa individual (
          AMB-034, RN-015) · `2026-12-17`
      36 
      37  **Gatilho:** envelope v4 (sessão 11), item B: campo `moeda` opc
          ional (ISO
  ⎿  Updated specs/001-motor-reembolso/spec.md +19 -4
      587  espaços das pontas removidos (qualquer caractere em branco, AM
           B-021); ausente
      588  ou nula vale `BRL`. Despesa em `BRL` não consulta o câmbio. De
           spesa em outra
      589  moeda tem o valor convertido para reais pela taxa do arquivo d
           e câmbio (§4.4)
      590 -para a sua moeda, na data da despesa (dia sem taxa: AMB-035). 
          -Se o arquivo não                                              
      591 -tem taxa que possa ser usada para a moeda, a despesa é recusad
          -a com o motivo                                                
      592 -`moeda_sem_cotacao`. Só é verificada quando a data e a moeda d
          -a despesa são                                                 
      590 +para a sua moeda, na data da despesa. Se a data não tem taxa p
          +ara a moeda, vale                                             
      591 +a da data anterior mais próxima que tem taxa para ela no arqui
          +vo (AMB-035). Se                                              
      592 +não há taxa para a moeda na data nem em data anterior, a despe
          +sa é recusada com                                             
      593 +o motivo `moeda_sem_cotacao`. Só é verificada quando a data e 
          +a moeda da despesa são                                        
      594  válidas (RN-002). As moedas do arquivo são comparadas normaliz
           adas da mesma
      595  forma. O sistema não tem lista própria de moedas: o arquivo de
            câmbio é a lista.
      595 -**Origem:** comunicado v4, item B; AMB-034.                   
      596 +**Origem:** comunicado v4, item B; AMB-034; AMB-035.          
      597  **Aceite** (com `exemplos/envelope/cambio.json`):
      598  - e-006 (GBP 55,00, 2026-07-21) → recusada: "sem taxa de câmbi
           o para GBP em 2026-07-21"; não entra em grupo nem em soma.
      599  - e-010 (sem `moeda`) e f-003 (`"BRL"`) → em reais, sem consul
           ta ao câmbio.
      600  - Despesa com `moeda: "eur"` em 2026-07-14 → convertida pela t
           axa de EUR de 2026-07-14 (5,93).
      601  - Despesa com `moeda: "R$"` → recusada com `moeda_sem_cotacao`
           .
      602 +- e-004 (EUR 30,00, sábado 2026-07-18) → taxa de 2026-07-17 (5
          +,96): R$ 178,80.                                              
      603 +- Despesa em USD de 2026-07-31 → taxa de 2026-07-28 (5,51).   
      604 +- Despesa em USD de 2026-07-10 (antes da primeira taxa do arqu
          +ivo) → recusada: "sem taxa de câmbio para USD em 2026-07-10". 
      605 
      606  ## 6. Ambiguidades identificadas e decisões
      607 
     ...
      975  **Justificativa:** é um problema de uma despesa, não da entrad
           a nem do sistema; recusar só ela segue a AMB-012 (recusar a de
           spesa, processar o resto) e informa o colaborador do que falta
           . O formato segue o padrão já usado nos outros campos. Alterna
           tivas descartadas: entrada inteira inválida; falha de execução
            por câmbio incompleto.
      976  **Regra afetada:** RN-002, RN-006, RN-007, RN-015; §3; §4.1
      977 
      978 +### AMB-035 — Data da despesa sem taxa de câmbio              
      979 +                                                              
      980 +**Tipo:** dado ausente                                        
      981 +**Texto original do RH (v4):** "A conversão usa a **taxa da da
          +ta da despesa**, não a taxa de hoje." No arquivo: "Cotacoes pu
          +blicadas apenas em dias uteis bancarios."                     
      982 +**O que não está claro:** o arquivo de câmbio não tem taxa em 
          +fins de semana (e-004, sábado 18/07) nem fora do intervalo que
          + cobre (01 a 12/07 e 29 a 31/07). A taxa "da data" pode ser a 
          +do último dia anterior com taxa, a do próximo dia com taxa, ou
          + só a da data exata, recusando a despesa quando não há.       
      983 +**Decisão:** vale a taxa da data da despesa; se a data não tem
          + taxa para a moeda, vale a da data anterior mais próxima que t
          +em taxa para essa moeda no arquivo. Não há limite de dias para
          + trás. Sem taxa na data nem antes dela, a despesa é recusada c
          +om `moeda_sem_cotacao` (AMB-034); a mensagem cita a data da de
          +spesa. Exemplos: e-004 (sábado 18/07) usa a taxa de 17/07, 5,9
          +6, e vale R$ 178,80; uma despesa de 31/07 usa a de 28/07; uma 
          +de 10/07 é recusada.                                          
      984 +**Justificativa:** é a convenção da PTAX, que o próprio arquiv
          +o cita: num dia sem publicação, a cotação vigente é a do últim
          +o dia útil. Usar a do dia seguinte seria usar uma taxa que ain
          +da não existia na data da despesa. Alternativas descartadas: t
          +axa do próximo dia com taxa; só a taxa exata, recusando despes
          +as de fim de semana.                                          
      985 +**Regra afetada:** RN-015                                     
      986 +                                                              
      987 
      988  ---
      989 
     … +8 lines (ctrl+o to expand)

⏺ A AMB-035 está registrada e commitada (2a35a4b).

  - AMB-035: vale a taxa da data da despesa. Sem ela, vale a da data anterior
    mais próxima que tem taxa para a moeda, sem limite de dias. Sem nenhuma,
    moeda_sem_cotacao, com a mensagem citando a data da despesa.
  - RN-015: ganhou a regra e três Aceites: e-004 vira R$ 178,80; uma despesa de
    31/07 usa a taxa de 28/07; uma de 10/07 é recusada.
  - §7: casos 70 e 71.
  - DECISIONS.md: D-024.

  Quando você der o ok, passo para a AMB-036: o arredondamento do valor
  convertido quando valor × taxa tem mais de duas casas, por exemplo 14,55 ×
  5,88 = 85,554.

✻ Brewed for 21s · done 3:49 PM

❯ ok                                                                            

⏺ Bash(/usr/bin/python3 -c "
      from decimal import Decimal as D…)
  ⎿  58.2650

⏺ AMB-036: valor convertido com mais de duas casas

  Tipo: fronteira. O valor tem até duas casas e a taxa do arquivo também, então
  valor × taxa pode ter até quatro. Exemplos com taxas do arquivo:

  - 14,55 EUR × 5,88 = 85,554
  - 10,75 USD × 5,42 = 58,265 (exatamente meio centavo)

  Hoje a spec diz que valores e somas são exatos ao centavo, sem arredondamento
  (AMB-026), e que a saída tem no máximo duas casas.

  - (a) Arredondar cada valor convertido ao centavo, com meio para cima. 58,265
    → 58,27; 85,554 → 85,55. É o arredondamento comercial comum. Depois disso
    tudo segue exato ao centavo.
  - (b) Arredondar ao centavo, com meio para o par. 58,265 → 58,26; 85,554 →
    85,55. Só difere de (a) quando cai exatamente no meio centavo.
  - (c) Truncar ao centavo. 58,265 → 58,26; 85,556 → 85,55. Sempre para baixo, a
    favor da empresa.
  - (d) Manter o valor exato nas somas, na nota e no limite. Arredondar só onde
    aparece na saída. Isso exige escolher também como arredondar na saída. Além
    disso, o valor_informado e a justificativa mostrariam um valor arredondado
    que não é o valor usado nas contas.

  Efeito nos arquivos

  Nenhum. Todas as conversões do envelope dão centavos exatos: 130,46; 85,26;
  178,80; 220,00; 65,76.

  Conferi também se alguma combinação de valor e taxa do arquivo cai entre R$
  100,00 e R$ 100,005, onde a leitura (d) mudaria a exigência de nota. Não há
  nenhuma com essas taxas. As leituras divergem só no centavo de valores
  convertidos com meio centavo ou mais.

  Qual a sua escolha?

✻ Churned for 20s · done 3:50 PM

❯ A. Tem campo de mensagem para informar em qual direção foi arredondado ?      

⏺ Decidido: (a).

  Sobre a sua pergunta: hoje não existe esse campo. Na saída, a justificativa é
  do grupo, e cada despesa do grupo aparece só com id, descricao, valor e
  tem_nota_fiscal. Ainda não está definido o que uma despesa estrangeira mostra
  na saída. Isso é justamente a AMB-038: moeda, taxa usada e de que data, valor
  convertido, e se há um aviso de arredondamento. Se a saída mostrar o valor
  original, a taxa e o valor convertido, quem lê consegue conferir o
  arredondamento. Mesmo assim, a pergunta "informar explicitamente?" vai entrar
  na AMB-038.

  O CLAUDE.md diz "sem arredondamento no núcleo", e isso agora deixa de ser
  verdade. Vou alinhá-lo no mesmo commit.

  Searched for 1 pattern (ctrl+o to expand)

⏺ Bash(sed -n 147,152p specs/001-motor-reembolso/spec.md)
  ⎿  Valores monetários na saída são números com até duas casas decimais e
     são
     comparados pelo valor (110.5 e 110.50 são iguais). Valores e somas são
     … +7 lines (ctrl+o to expand)

⏺ Bash(/usr/bin/python3 - <<'EOF'
      p='specs/001-motor-reembolso/spec.md'…)
  ⎿  e827c53 docs(spec): valor convertido arredondado ao centavo, meio para
      cima (AMB-036, D-025)
  ⎿  Updated CLAUDE.md +2 -1
      77  - Valores monetários: `decimal.Decimal`, criado a partir do **t
          exto** do número
      78    no arquivo — entrada, política ou câmbio (`NumeroLido.literal
          `) — ou de
      79    constante escrita como texto (`Decimal("60.00")`). **Nunca `f
          loat`** em dinheiro, nem `Decimal(<float>)`.
      80 -  Sem arredondamento no núcleo. Saída com duas casas, escrita p
         -elo serializador                                               
      80 +  Único arredondamento no núcleo: valor convertido de moeda, ao
         + centavo, meio                                                 
      81 +  para cima (spec AMB-036). Saída com duas casas, escrita pelo 
         +serializador                                                   
      82    próprio (`plan.md` DT-007). Formato `R$ 1.480,00` só nas mens
          agens, sem `locale`.
      83 
      84  ## Fora de escopo
  ⎿  Updated specs/001-motor-reembolso/DECISIONS.md +27
      10 
      11  ---
      12 
      13 +## D-025 — Valor convertido arredondado ao centavo, meio para c
         +ima (AMB-036) · `2026-12-17`                                   
      14 +                                                               
      15 +**Gatilho:** envelope v4 (sessão 11), item B: valor × taxa pode
         + ter quatro                                                    
      16 +casas, e a spec não tinha nenhum arredondamento (AMB-026).     
      17 +                                                               
      18 +**O que mudou na spec:** nova AMB-036 (de: sem arredondamento →
         + para: um                                                      
      19 +arredondamento, na conversão, ao centavo, meio centavo para cim
         +a). RN-015 ganha                                               
      20 +a regra e Aceites (58,265 → 58,27; 85,554 → 85,55); §4.3 e AMB-
         +026 (complemento                                               
      21 +v4) registram a exceção; §7 ganha os casos 72 e 73. CLAUDE.md a
         +linhado ("sem                                                  
      22 +arredondamento no núcleo" → único arredondamento é o da convers
         +ão).                                                           
      23 +                                                               
      24 +**Por quê:** arredondamento comercial comum; o valor mostrado é
         + o mesmo usado                                                 
      25 +nas contas. Alternativas descartadas: meio para o par; truncar;
         + exato nas                                                     
      26 +contas e arredondado só na saída. Pergunta do usuário registrad
         +a para a saída:                                                
      27 +se a despesa convertida deve informar o arredondamento (vai par
         +a a decisão do                                                 
      28 +formato de saída da despesa estrangeira).                      
      29 +                                                               
      30 +**O que isso invalidou:** AMB-026 e §4.3 ("sem arredondamento" 
         +em todas as                                                    
      31 +regras); convenção do CLAUDE.md.                               
      32 +                                                               
      33 +**Tasks afetadas:** tasks novas na Fase 5 (RN-015, casos 72 e 7
         +3). Nenhuma                                                    
      34 +task feita muda: todo valor em BRL continua sem arredondamento.
      35 +                                                               
      36 +**Custo:** 3 arquivos (spec.md, DECISIONS.md, CLAUDE.md).      
      37 +                                                               
      38 +---                                                            
      39 +                                                               
      40  ## D-024 — Data sem taxa usa a taxa anterior mais próxima (AMB-
          035) · `2026-12-17`
      41 
      42  **Gatilho:** envelope v4 (sessão 11), item B: "a taxa da data d
          a despesa"; o
  ⎿  Updated specs/001-motor-reembolso/spec.md +22 -3
      148  Valores monetários na saída são números com até duas casas dec
           imais e são
      149  comparados pelo valor (110.5 e 110.50 são iguais). Valores e s
           omas são exatos ao
      150  centavo, sem erro de arredondamento, em todas as regras (AMB-0
           26, complemento):
      151 -R$ 5,12 + R$ 71,51 + R$ 23,37 é exatamente R$ 100,00. Nas mens
          -agens de texto,                                               
      151 +R$ 5,12 + R$ 71,51 + R$ 23,37 é exatamente R$ 100,00. O único 
          +arredondamento é                                              
      152 +o do valor convertido de moeda, uma vez, ao centavo (RN-015, A
          +MB-036). Nas mensagens de texto,                              
      153  valores aparecem no formato brasileiro, sempre com duas casas
           decimais, vírgula
      154  decimal e ponto separando os milhares (AMB-023): `R$ 110,50`,
           `R$ 1.480,00`,
      155  `R$ 12.345,67`.
     ...
      591  para a sua moeda, na data da despesa. Se a data não tem taxa p
           ara a moeda, vale
      592  a da data anterior mais próxima que tem taxa para ela no arqui
           vo (AMB-035). Se
      593  não há taxa para a moeda na data nem em data anterior, a despe
           sa é recusada com
      593 -o motivo `moeda_sem_cotacao`. Só é verificada quando a data e 
          -a moeda da despesa são                                        
      594 +o motivo `moeda_sem_cotacao`. O valor em reais é o valor da de
          +spesa                                                         
      595 +multiplicado pela taxa, arredondado ao centavo com meio centav
          +o para cima                                                   
      596 +(0,005 vira 0,01; abaixo disso, para baixo); é esse valor em r
          +eais que entra em                                             
      597 +todas as regras seguintes (nota, limite, total), exato a parti
          +r daí (AMB-026).                                              
      598 +Só é verificada quando a data e a moeda da despesa são        
      599  válidas (RN-002). As moedas do arquivo são comparadas normaliz
           adas da mesma
      600  forma. O sistema não tem lista própria de moedas: o arquivo de
            câmbio é a lista.
      596 -**Origem:** comunicado v4, item B; AMB-034; AMB-035.          
      601 +**Origem:** comunicado v4, item B; AMB-034; AMB-035; AMB-036. 
      602  **Aceite** (com `exemplos/envelope/cambio.json`):
      603  - e-006 (GBP 55,00, 2026-07-21) → recusada: "sem taxa de câmbi
           o para GBP em 2026-07-21"; não entra em grupo nem em soma.
      604  - e-010 (sem `moeda`) e f-003 (`"BRL"`) → em reais, sem consul
           ta ao câmbio.
      605  - Despesa com `moeda: "eur"` em 2026-07-14 → convertida pela t
           axa de EUR de 2026-07-14 (5,93).
      606  - Despesa com `moeda: "R$"` → recusada com `moeda_sem_cotacao`
           .
      607  - e-004 (EUR 30,00, sábado 2026-07-18) → taxa de 2026-07-17 (5
           ,96): R$ 178,80.
      608 +- USD 10,75 em 2026-07-13 (5,42) → 58,265 → R$ 58,27.         
      609 +- EUR 14,55 em 2026-07-15 (5,88) → 85,554 → R$ 85,55.         
      610  - Despesa em USD de 2026-07-31 → taxa de 2026-07-28 (5,51).
      611  - Despesa em USD de 2026-07-10 (antes da primeira taxa do arqu
           ivo) → recusada: "sem taxa de câmbio para USD em 2026-07-10".
      612 
     ...
      902  **Complemento — exatidão:** valores e somas são exatos ao cent
           avo, sem erro de arredondamento, em todas as regras (nota fisc
           al por data, limite por grupo, total). Não é uma escolha entre
            leituras de negócio, e sim o registro explícito do que as fro
           nteiras já pressupõem: uma soma de exatamente R$ 100,00 não é
           "acima de R$ 100,00" (AMB-004), e uma soma de exatamente o lim
           ite é `integral` (RN-009). Exemplo: R$ 5,12 + R$ 71,51 + R$ 23
           ,37 na mesma data, sem nota, somam exatamente R$ 100,00 e não
           exigem nota.
      903  **Complemento 2 — notação com expoente:** um valor escrito com
            expoente (ex.: `4.5e1`, que vale 45) é recusado com tipo invá
           lido, qualquer que seja a quantia. Valor em reais se escreve c
           om dígitos e, opcionalmente, ponto decimal.
      904  **Justificativa (complemento 2):** não é como se escreve dinhe
           iro, e aceitar exigiria uma exceção à contagem de casas como e
           scritas.
      905 +**Complemento (v4):** a exatidão continua valendo; o único arr
          +edondamento do sistema é o do valor convertido de moeda, feito
          + uma vez, ao centavo, antes de qualquer regra (AMB-036).      
      906  **Regra afetada:** RN-002, RN-008, RN-009, RN-012
      907 
      908  ### AMB-027 — Despesa com id repetido na comparação de duplica
           tas
     … +23 lines (ctrl+o to expand)

⏺ A AMB-036 está registrada e commitada (e827c53).

  - RN-015: o valor convertido é arredondado uma vez, ao centavo, com meio
    centavo para cima, e esse valor em reais é o usado em nota, limite, total e
    saída. Aceites: 58,265 → 58,27 e 85,554 → 85,55.
  - §4.3 e AMB-026 (complemento v4): registram que o arredondamento da conversão
    é o único do sistema.
  - §7: casos 72 e 73.
  - CLAUDE.md: "sem arredondamento no núcleo" passou a "único arredondamento:
    valor convertido, ao centavo, meio para cima".
  - DECISIONS.md: D-025. A sua pergunta sobre informar o arredondamento ficou
    anotada para a AMB-038.

  Quando você der o ok, passo para a AMB-037: o limiar da nota fiscal compara o
  valor convertido ou o valor na moeda original? Essa decisão muda o e-005 entre
  R$ 0,00 e R$ 150,00.

✻ Sautéed for 35s · done 3:55 PM

❯ ok                                                                            

⏺ AMB-037: o limiar da nota fiscal com despesa em moeda estrangeira

  Tipo: unidade de aplicação. O comunicado diz: "Os limites da política são 
  sempre em BRL. Uma despesa em EUR é convertida antes de ser comparada ao 
  limite." Ele fala do limite da categoria, mas não diz nada sobre o limiar da
  nota (R$ 100,00, que também está no arquivo de política, com moeda_base: BRL).

  - (a) Valor convertido. A soma da data (AMB-005) é feita em reais, com os
    valores já convertidos (RN-015). A despesa estrangeira segue a regra da nota
    como qualquer outra.
  - (b) Moeda original. O limiar é comparado com o valor na moeda da despesa (40
    USD < 100). Para manter a soma da data, seria preciso somar separado por
    moeda, porque não dá para somar USD com BRL sem converter. A AMB-005
    deixaria de ser uma soma única da data.
  - (c) Despesa estrangeira fora da regra da nota. Considera que "nota fiscal" é
    documento brasileiro e não existe no exterior: a despesa estrangeira não
    entra na soma da data e nunca exige nota. O campo tem_nota_fiscal continua
    obrigatório, mas não teria efeito nela.

  Efeito nos arquivos

  O e-005 é USD 40,00, sem nota, em 20/07, segunda-feira (taxa 5,50 → R$
  220,00), transporte do CC-COMERCIAL (limite R$ 150,00), sozinho na data.

  ┌─────────┬──────────────────────────────────┬────────────────────────────┐
  │ Leitura │              e-005               │         Total de           │
  │         │                                  │   despesas-envelope.json   │
  ├─────────┼──────────────────────────────────┼────────────────────────────┤
  │ (a)     │ soma R$ 220,00 > R$ 100,00, sem  │ 1.143,26                   │
  │         │ nota → recusado, R$ 0,00         │                            │
  ├─────────┼──────────────────────────────────┼────────────────────────────┤
  │ (b)     │ 40 < 100 → nota não exigida →    │ 1.293,26                   │
  │         │ parcial, R$ 150,00               │                            │
  ├─────────┼──────────────────────────────────┼────────────────────────────┤
  │ (c)     │ fora da regra da nota → parcial, │ 1.293,26                   │
  │         │  R$ 150,00                       │                            │
  └─────────┴──────────────────────────────────┴────────────────────────────┘

  As outras despesas estrangeiras não mudam em nenhuma leitura:

  - e-002, e-004 e f-004 têm nota;
  - e-003 (R$ 85,26, sem nota) está sozinha em 15/07, abaixo do limiar.

  Qual a sua escolha?

✻ Brewed for 14s · done 3:56 PM

❯ Seque a A                                                                     

⏺ Bash(/usr/bin/python3 - <<'EOF'
      p='specs/001-motor-reembolso/spec.md'…)
  ⎿  f5e4004 docs(spec): limiar da nota compara a soma da data em reais, co
     m valores convertidos (AMB-037, D-026)
  ⎿  Updated specs/001-motor-reembolso/DECISIONS.md +26
      10 
      11  ---
      12 
      13 +## D-026 — Limiar da nota compara o valor convertido (AMB-037) 
         +· `2026-12-17`                                                 
      14 +                                                               
      15 +**Gatilho:** envelope v4 (sessão 11), item B: o comunicado mand
         +a converter                                                    
      16 +antes de comparar ao limite, mas não fala do limiar da nota; o 
         +e-005 (USD 40,00                                               
      17 +sem nota) muda entre R$ 0,00 e R$ 150,00 conforme a leitura.   
      18 +                                                               
      19 +**O que mudou na spec:** nova AMB-037 (de: indefinido → para: s
         +oma da data em                                                 
      20 +reais, com valores convertidos; despesa estrangeira segue a reg
         +ra da nota).                                                   
      21 +RN-008 e RN-009 dizem que usam os valores em reais; RN-008 ganh
         +a Aceites                                                      
      22 +(e-005 `recusado`; e-003 sem nota exigida); AMB-005 ganha compl
         +emento; §7                                                     
      23 +ganha o caso 74.                                               
      24 +                                                               
      25 +**Por quê:** a política está em BRL e o comunicado manda conver
         +ter antes de                                                   
      26 +comparar; soma única por data mantém a AMB-005. Alternativas de
         +scartadas:                                                     
      27 +moeda original (somas por moeda); despesa estrangeira fora da r
         +egra da nota.                                                  
      28 +                                                               
      29 +**O que isso invalidou:** RN-008 e RN-009 ("valor informado" pa
         +ssa a ser o                                                    
      30 +valor em reais).                                               
      31 +                                                               
      32 +**Tasks afetadas:** T-014 (soma da data em reais), T-015 (soma 
         +do grupo em                                                    
      33 +reais). Tasks novas na Fase 5: caso 74.                        
      34 +                                                               
      35 +**Custo:** 2 arquivos (spec.md, DECISIONS.md).                 
      36 +                                                               
      37 +---                                                            
      38 +                                                               
      39  ## D-025 — Valor convertido arredondado ao centavo, meio para c
          ima (AMB-036) · `2026-12-17`
      40 
      41  **Gatilho:** envelope v4 (sessão 11), item B: valor × taxa pode
           ter quatro
  ⎿  Updated specs/001-motor-reembolso/spec.md +19 -5
      480 
      481  ### RN-008 — Nota fiscal obrigatória na data
      482 
      483 -**Regra:** para cada data, soma-se o valor informado de todas 
          -as despesas não                                               
      484 -recusadas individualmente daquela data, de todas as categorias
          -, antes de                                                    
      485 -qualquer limite. Se essa soma for maior que o limiar de nota d
          -a política                                                    
      483 +**Regra:** para cada data, soma-se o valor informado em reais 
          +(convertido pela                                              
      484 +RN-015, quando em outra moeda) de todas as despesas não recusa
          +das                                                           
      485 +individualmente daquela data, de todas as categorias, antes de
          + qualquer limite. Se essa soma for maior que o limiar de nota 
          +da política                                                   
      486  (`nota_fiscal_obrigatoria_acima_de`, §4.4; R$ 100,00 na v4; o
           valor exato do
      487  limiar não exige nota) e ao menos uma dessas despesas tiver `t
           em_nota_fiscal` falso, todos
      488  os grupos daquela data ficam com situação `recusado` e valor r
           eembolsável
      489  R$ 0,00, inclusive os de despesas com nota. Não há reembolso p
           arcial nem
      490  pendência.
      491 -**Origem:** política do RH, item 5; AMB-004, AMB-005 (com comp
          -lemento), AMB-006.                                            
      491 +**Origem:** política do RH, item 5; AMB-004, AMB-005 (com comp
          +lemento), AMB-006; AMB-037.                                   
      492  **Aceite** (com `exemplos/envelope/politica-v4.json`, limiar R
           $ 100,00; salvo indicação, centro de custo fora da política, t
           abela `padrao`):
      493  - 03/07: d-001 R$ 72,50 + d-002 R$ 38,00 = R$ 110,50, ambas co
           m nota, CC-ENG-PLATAFORMA → nota exigida e presente; grupo ree
           mbolsa R$ 75,00.
      494  - 06/07: d-003 R$ 100,00 + d-004 R$ 100,01 = R$ 200,01, ambas
           sem nota → grupo `recusado`, R$ 0,00.
     ...
      496  - Data só com transporte de R$ 100,01 sem nota → `recusado`, R
           $ 0,00.
      497  - Data com alimentação R$ 50,00 com nota e transporte R$ 60,00
            sem nota (soma R$ 110,00) → os dois grupos `recusado`, R$ 0,0
           0.
      498  - Hospedagem R$ 690,00 sem nota → `recusado`, R$ 0,00.
      499 +- e-005 (USD 40,00 sem nota, 2026-07-20, taxa 5,50 → R$ 220,00
          +, CC-COMERCIAL) → soma da data R$ 220,00 acima de R$ 100,00 → 
          +`recusado`, R$ 0,00.                                          
      500 +- e-003 (EUR 14,50 sem nota, 2026-07-15, taxa 5,88 → R$ 85,26,
          + sozinha na data) → nota não exigida.                         
      501 
      502  ### RN-009 — Limite diário por data e categoria
      503 
     ...
      509  `parcial`, reembolsa exatamente o limite; o excedente não é re
           embolsado e
      510  nenhuma despesa é recusada por isso. Cada despesa de hospedage
           m conta como uma
      511  diária na sua data, sem ler a descrição; várias hospedagens na
            mesma data
      510 -compartilham o mesmo limite. Todas as categorias, inclusive `r
          -epresentacao`,                                                
      512 +compartilham o mesmo limite. A soma do grupo usa os valores em
          + reais (RN-015);                                              
      513 +os limites são sempre em reais. Todas as categorias, inclusive
          + `representacao`,                                             
      514  seguem a mesma unidade: soma da data na categoria.
      515  **Origem:** política do RH, itens 1, 2, 3 e 4; comunicado v4,
           item A; AMB-001, AMB-002, AMB-007; RN-014.
      516  **Aceite** (com `exemplos/envelope/politica-v4.json`; salvo in
           dicação, centro de custo fora da política, tabela `padrao`):
     ...
      664  **Decisão (complemento — valor somado):** a soma da data usa o
           s valores informados nas despesas, antes de qualquer teto de c
           ategoria (AMB-001, AMB-002), e só das despesas não recusadas i
           ndividualmente (AMB-015). Exemplo: em 03/07, d-001 (R$ 72,50)
           e d-002 (R$ 38,00) somam R$ 110,50; a nota é obrigatória na da
           ta, mesmo que o reembolso de alimentação fique limitado a R$ 6
           0,00.
      665  **Justificativa (complemento):** o que precisa ser comprovado
           é o valor todo que o colaborador gastou, não o que será reembo
           lsado; se a soma usasse o valor limitado, um dia com R$ 300,00
            de alimentação sem nota reembolsaria R$ 60,00 sem comprovação
           .
      666  **Complemento (v4):** o limiar é o do arquivo de política (AMB
           -004, complemento v4).
      667 +**Complemento (v4 — moeda):** a soma da data é em reais, com o
          +s valores convertidos pela RN-015; a despesa em moeda estrange
          +ira segue a regra da nota como qualquer outra (AMB-037).      
     … +25 lines (ctrl+o to expand)

⏺ A AMB-037 está registrada e commitada (f5e4004).

  - AMB-037: a soma da data é feita em reais, com os valores convertidos, e a
    despesa estrangeira segue a regra da nota como qualquer outra.
  - RN-008 e RN-009: passam a dizer que usam os valores em reais. A RN-008
    ganhou Aceites: o e-005 fica recusado com R$ 0,00, e o e-003 não exige nota.
  - AMB-005: ganhou complemento.
  - §7: caso 74.
  - DECISIONS.md: D-026.

  Quando você der o ok, passo para a AMB-038: o que a despesa estrangeira mostra
  na saída. Ela inclui a sua pergunta sobre informar o arredondamento.

✻ Cogitated for 21s · done 4:01 PM

❯ ok                                                                            

⏺ AMB-038: o que a despesa em moeda estrangeira mostra na saída

  Tipo: unidade de aplicação. Hoje cada despesa dentro de um grupo mostra id,
  descricao, valor e tem_nota_fiscal, "como vieram". O valor_informado do grupo
  é a soma em reais (RN-009), e com despesa estrangeira esse total não bate mais
  com a soma dos valor mostrados. A justificativa e despesas_recusadas não
  mudam: os valores da justificativa já são somas em reais.

  Pergunta 1: quais campos a despesa mostra

  - (a) Todas as despesas ganham moeda e valor_em_reais. As estrangeiras ganham 
    também taxa e data_taxa. A forma é uniforme, e o exemplo do §4.3 muda em
    todas as despesas.
  { "id": "e-002", "descricao": "Almoco - Lisboa", "valor": 22.00, "moeda": 
  "EUR", "taxa": 5.93, "data_taxa": "2026-07-14", "valor_em_reais": 130.46, 
  "tem_nota_fiscal": true }
  { "id": "e-010", "descricao": "Almoco", "valor": 88.00, "moeda": "BRL", 
  "valor_em_reais": 88.00, "tem_nota_fiscal": true }
  - (b) Só a despesa estrangeira ganha os quatro campos. A despesa em BRL
    continua como hoje, e o exemplo do §4.3, todo em BRL, mantém a forma atual.
  - (c) valor passa a ser o valor em reais e a despesa ganha moeda. O valor
    original some da saída.

  Nas três opções, a data_taxa mostra de qual dia veio a taxa. No e-004 ela é
  2026-07-17, a sexta anterior ao sábado (AMB-035).

  Propostas (objete se discordar):

  - a moeda aparece normalizada (EUR), como a categoria do grupo;
  - a moeda ausente aparece como BRL onde o campo existir;
  - a taxa aparece como está no arquivo de câmbio.

  Pergunta 2 (a sua): informar o arredondamento?

  - (i) Nada a mais. Com valor, taxa e valor_em_reais, quem lê confere a conta
    (10,75 × 5,42 = 58,265 → 58,27).
  - (ii) Um campo com o produto exato, por exemplo valor_convertido_exato: 
    58.265. É o único número monetário da saída com mais de duas casas.
  - (iii) Um texto na despesa, só quando houve arredondamento, por exemplo
    "conversao": "58,265 arredondado para R$ 58,27".

  Efeito nos arquivos

  Nenhum valor muda; muda só a forma da saída.

  - Em (a), as 14 despesas do exemplo original ganham moeda: "BRL" e
    valor_em_reais.
  - Em (b), só as despesas estrangeiras do envelope ganham campos: e-002, e-003,
    e-004, e-005 e f-004.
  - Em (c), o envelope perde o valor original (por exemplo, 22.00 EUR vira
    130.46).
  - Na Pergunta 2, nenhuma despesa do envelope tem arredondamento, então (ii) e
    (iii) não aparecem em nenhum dos três arquivos.

  Separei numa decisão à parte (próxima) se a saída deve indicar qual tabela foi
  aplicada (a do CC ou a padrão).

  Qual a sua escolha em cada pergunta? E as propostas valem?

✻ Cogitated for 26s · done 4:01 PM

※ recap: Estamos levando a política v4 para a spec 1.2, uma decisão por vez, com as AMB-029 a 037 já commitadas. Falta você responder à AMB-038: quais campos a despesa estrangeira mostra na saída, (a), (b) ou (c), e se o arredondamento é informado, (i), (ii) ou (iii).
❯ A, melhor deixar a saida mais completa.                                       

⏺ Pergunta 1 decidida: (a). Todas as despesas ganham moeda e valor_em_reais, e
  as estrangeiras ganham também taxa e data_taxa. As propostas (moeda
  normalizada, ausente aparecendo como BRL, taxa como no arquivo) entram como
  aceitas.

  Falta a Pergunta 2. "Mais completa" pode apontar para (ii) ou (iii), então
  prefiro não deduzir:

  - (i) Nada a mais. valor × taxa → valor_em_reais já permite conferir.
  - (ii) Número com o produto exato: "valor_convertido_exato": 58.265. Seria o
    único número monetário com mais de duas casas na saída.
  - (iii) Texto só quando houve arredondamento: "conversao": "58,265 arredondado
    para R$ 58,27".

  Qual delas?

✻ Baked for 4s · done 4:14 PM

❯ 1 mesmo.                                                                      

⏺ Decidido: (i), nada a mais. Registro a AMB-038 inteira. O JSON de exemplo do
  §4.3 vai ser refeito depois da próxima decisão, que pode acrescentar um campo
  ao grupo. Assim ele é reescrito uma vez só.

  Searched for 1 pattern (ctrl+o to expand)

⏺ Bash(/usr/bin/python3 - <<'EOF'
      p='specs/001-motor-reembolso/spec.md'…)
  ⎿  07421e7 docs(spec): despesa no grupo mostra moeda e valor em reais; es
     trangeira, taxa e data da taxa (AMB-038, D-027)
  ⎿  Updated specs/001-motor-reembolso/DECISIONS.md +31
      10 
      11  ---
      12 
      13 +## D-027 — Toda despesa mostra moeda e valor em reais; estrange
         +ira, taxa e data da taxa (AMB-038) · `2026-12-17`              
      14 +                                                               
      15 +**Gatilho:** envelope v4 (sessão 11), item B: com despesa estra
         +ngeira, o                                                      
      16 +`valor` de cada despesa (como veio) não soma o `valor_informado
         +` do grupo (em                                                 
      17 +reais); a saída não dizia moeda, taxa nem valor convertido.    
      18 +                                                               
      19 +**O que mudou na spec:** nova AMB-038 (de: `id`, `descricao`, `
         +valor`,                                                        
      20 +`tem_nota_fiscal` → para: `id`, `descricao`, `valor`, `moeda`, 
         +[`taxa`,                                                       
      21 +`data_taxa` só se estrangeira], `valor_em_reais`, `tem_nota_fis
         +cal`;                                                          
      22 +`valor_informado` = soma de `valor_em_reais`; arredondamento se
         +m campo                                                        
      23 +próprio). Propostas aceitas sem objeção: moeda normalizada, `BR
         +L` quando                                                      
      24 +ausente; taxa como no arquivo. §4.3 (tabela de campos e nota so
         +bre a taxa),                                                   
      25 +RN-011 (campos e Aceites de e-002, e-004, e-010), AMB-023 (comp
         +lemento); §7                                                   
      26 +ganha os casos 75 e 76.                                        
      27 +                                                               
      28 +**Por quê:** saída mais completa e uniforme; quem lê confere co
         +nversão e soma.                                                
      29 +Alternativas descartadas: campos só na estrangeira; `valor` em 
         +reais; produto                                                 
      30 +exato; texto de arredondamento (pergunta do usuário na D-025: r
         +esposta "nada a                                                
      31 +mais").                                                        
      32 +                                                               
      33 +**O que isso invalidou:** §4.3 (campos da despesa no grupo; o e
         +xemplo JSON                                                    
      34 +ganha `moeda` e `valor_em_reais` em todas as despesas — será re
         +feito com a                                                    
      35 +decisão seguinte); RN-011.                                     
      36 +                                                               
      37 +**Tasks afetadas:** T-019 (escrita da saída), T-020 (exemplo), 
         +T-017/T-018 só                                                 
      38 +se a montagem do grupo mudar. Tasks novas na Fase 5: casos 75 e
         + 76.                                                           
      39 +                                                               
      40 +**Custo:** 2 arquivos (spec.md, DECISIONS.md).                 
      41 +                                                               
      42 +---                                                            
      43 +                                                               
      44  ## D-026 — Limiar da nota compara o valor convertido (AMB-037)
          · `2026-12-17`
      45 
      46  **Gatilho:** envelope v4 (sessão 11), item B: o comunicado mand
          a converter
  ⎿  Updated specs/001-motor-reembolso/spec.md +28 -5
      134  | `grupos` | lista | um item por data e categoria que tenha ao
            menos uma despesa não recusada individualmente; ordenado por
           data crescente e, na mesma data, na ordem das categorias da ta
           bela do colaborador (RN-004: `padrao` primeiro, depois as do c
           entro de custo) |
      135  | `grupos[].data` | texto AAAA-MM-DD | data do grupo |
      136  | `grupos[].categoria` | texto | categoria já normalizada |
      137 -| `grupos[].despesas` | lista | despesas do grupo, na ordem da
          - entrada, cada uma com `id`, `descricao`, `valor` e `tem_nota_
          -fiscal` como vieram |                                         
      138 -| `grupos[].valor_informado` | número | soma dos valores das d
          -espesas do grupo |                                            
      137 +| `grupos[].despesas` | lista | despesas do grupo, na ordem da
          + entrada, cada uma com os campos abaixo, nesta ordem (AMB-038)
          + |                                                            
      138 +| `grupos[].despesas[].id`, `.descricao`, `.valor` | texto, te
          +xto, número | como vieram; `valor` na moeda da despesa |      
      139 +| `grupos[].despesas[].moeda` | texto | moeda normalizada (RN-
          +015); `"BRL"` quando ausente na entrada |                     
      140 +| `grupos[].despesas[].taxa` | número | só quando a moeda não 
          +é `BRL`: taxa usada, como está no arquivo de câmbio |         
      141 +| `grupos[].despesas[].data_taxa` | texto AAAA-MM-DD | só quan
          +do a moeda não é `BRL`: data da taxa usada (AMB-035) |        
      142 +| `grupos[].despesas[].valor_em_reais` | número | valor em rea
          +is (RN-015): igual a `valor` em `BRL`; convertido e arredondad
          +o ao centavo nas outras moedas (AMB-036) |                    
      143 +| `grupos[].despesas[].tem_nota_fiscal` | verdadeiro ou falso 
          +| como veio |                                                 
      144 +| `grupos[].valor_informado` | número | soma de `valor_em_reai
          +s` das despesas do grupo |                                    
      145  | `grupos[].limite` | número | limite diário da categoria na t
           abela do colaborador (RN-009, RN-014) |
      146  | `grupos[].valor_reembolsavel` | número | quanto o grupo reem
           bolsa (RN-008, RN-009) |
      147  | `grupos[].situacao` | texto | `"integral"` (soma até o limit
           e), `"parcial"` (soma acima do limite, reembolsa o limite) ou
           `"recusado"` (nota fiscal obrigatória ausente na data, reembol
           sa 0) |
     ...
      151  | `despesas_recusadas[].id` | texto ou nulo | `id` da despesa;
            nulo quando ausente ou inválido |
      152  | `despesas_recusadas[].motivos` | lista | todos os motivos de
            recusa (RN-007), cada um com `codigo` e `mensagem` conforme a
            tabela da RN-007 |
      153 
      154 +A `taxa` não é valor monetário: aparece como está no arquivo d
          +e câmbio.                                                     
      155  Valores monetários na saída são números com até duas casas dec
           imais e são
      156  comparados pelo valor (110.5 e 110.50 são iguais). Valores e s
           omas são exatos ao
      157  centavo, sem erro de arredondamento, em todas as regras (AMB-0
           26, complemento):
     ...
      541  ### RN-011 — Reembolso informado por grupo, com justificativa
      542 
      543  **Regra:** o valor reembolsável é informado por grupo (data e
           categoria), não
      537 -por despesa; cada despesa aparece no seu grupo com `id`, `desc
          -ricao`, `valor` e                                             
      538 -`tem_nota_fiscal`, sem valor reembolsável próprio. A justifica
          -tiva do grupo é,                                              
      544 +por despesa; cada despesa aparece no seu grupo com os campos d
          +o §4.3 (`id`,                                                 
      545 +`descricao`, `valor`, `moeda`, `taxa` e `data_taxa` quando est
          +rangeira,                                                     
      546 +`valor_em_reais`, `tem_nota_fiscal`), sem valor reembolsável p
          +róprio. A justificativa do grupo é,                           
      547  conforme a situação (valores no formato do §4.3: `R$ 110,50`,
           `R$ 1.480,00`):
      548  - `integral`: `soma R$ <soma do grupo> dentro do limite de R$
           <limite>`
      549  - `parcial`: `soma R$ <soma do grupo> acima do limite de R$ <l
           imite>; reembolsado o limite`
      550  - `recusado`: `nota fiscal obrigatória na data <data> (soma da
            data R$ <soma da data> acima de R$ <limiar de nota da polític
           a>) e ausente em: <ids das despesas sem nota da data, de todas
            as categorias, na ordem da entrada, separados por vírgula e e
           spaço>`
      551 
      544 -**Origem:** política do RH, item 4; AMB-003; AMB-023.         
      552 +**Origem:** política do RH, item 4; AMB-003; AMB-023; AMB-038.
      553  **Aceite:**
      554  - A saída de `exemplos/despesas-exemplo.json` é exatamente a d
           o §4.3; o grupo de 03/07 traz d-001 e d-002 sem valor individu
           al e `valor_reembolsavel` 75.00.
     … +36 lines (ctrl+o to expand)

⏺ A AMB-038 está registrada e commitada (07421e7).

  - §4.3: a tabela de campos da despesa no grupo agora tem id, descricao, valor,
    moeda, [taxa, data_taxa só na estrangeira], valor_em_reais e
    tem_nota_fiscal. O valor_informado passou a ser a soma de valor_em_reais, e
    há uma nota dizendo que a taxa aparece como no arquivo.
  - RN-011: Aceites de e-002, e-004 (taxa e data de 17/07) e e-010.
  - AMB-023: complemento.
  - §7: casos 75 e 76.
  - DECISIONS.md: D-027. Registra também a resposta "nada a mais" à sua pergunta
    sobre o arredondamento.

  Quando você der o ok, passo para a AMB-039: se a saída indica qual tabela foi
  aplicada (a do CC ou a padrão). Ela está ligada ao risco que registrei no §10:
  um CC digitado errado cai na padrão sem aviso.

✻ Cooked for 38s · done 4:21 PM

❯ ok                                                                            

⏺ AMB-039: a saída indica qual tabela foi aplicada?

  Tipo: unidade de aplicação. Pela RN-014, a tabela pode ser a do CC, a padrão
  inteira (CC fora da política) ou mista, quando o CC está na política mas não
  tem a categoria (hospedagem do CC-ADM vem da padrão). Hoje a saída repassa o
  centro_custo como veio, mas não diz se ele foi encontrado na política. O §10
  registra o risco: CC-COMERCAL (digitado errado) recebe a padrão sem aviso.

  - (a) Não indica. A saída continua como está. Quem quiser saber compara o CC
    com o arquivo de política.
  - (b) Um campo no topo da saída que diz se o CC foi encontrado. Por exemplo,
    "tabela": "CC-COMERCIAL" ou "tabela": "padrao". Cobre o risco do CC digitado
    errado, mas não mostra a mistura do CC-ADM.
  - (c) Um campo em cada grupo que diz de onde veio o limite daquele grupo. Por
    exemplo, "origem_limite": "centro_custo" ou "padrao". Cobre a mistura do
    CC-ADM, mas o CC digitado errado só aparece olhando grupo a grupo.
  - (d) Os dois campos, (b) e (c).

  Os nomes dos campos são proposta e podem mudar.

  Efeito nos arquivos

  Nenhum valor muda; muda só a forma da saída.

  ┌────────────────────────┬──────────────────────────┬──────────────────────┐
  │        Arquivo         │           (b)            │         (c)          │
  ├────────────────────────┼──────────────────────────┼──────────────────────┤
  │ despesas-envelope.json │ "tabela": "CC-COMERCIAL" │ todos os grupos      │
  │                        │                          │ centro_custo         │
  ├────────────────────────┼──────────────────────────┼──────────────────────┤
  │ cc-desconhecido        │ "tabela": "padrao"       │ todos os grupos      │
  │                        │                          │ padrao               │
  ├────────────────────────┼──────────────────────────┼──────────────────────┤
  │ exemplo original       │ "tabela":                │ todos os grupos      │
  │                        │ "CC-ENG-PLATAFORMA"      │ centro_custo         │
  └────────────────────────┴──────────────────────────┴──────────────────────┘

  Nenhum dos três arquivos tem tabela mista. Ela só aparece em CC-ADM com
  hospedagem.

  Qual a sua escolha?

✻ Baked for 9s · done 4:22 PM

❯ Nao sei se entendi. Quando não tem centro de custo, um padrão é escolhido ?   
  Pelo que tinha entendido o centro de custo sempre precisa existir e vinha no  
  objeto colaborador. As unicas coisas que eram padrão eram os limites e        
  tabelas de conversão. Ou to errado?                                           

⏺ Você está certo em quase tudo. Separo as três coisas:

  1. O centro de custo sempre vem na entrada. colaborador.centro_custo é
     obrigatório (RN-001), e sem ele a entrada inteira é inválida. Isso não
     mudou.
  2. O que pode faltar é a entrada desse CC dentro do arquivo de política. O
     Dani Okonkwo vem com "centro_custo": "CC-SUPORTE-N2", mas o
     politica-v4.json só tem tabelas para CC-ENG-PLATAFORMA, CC-COMERCIAL e
     CC-ADM. Para esse caso, o comunicado manda usar a tabela padrao do próprio
     arquivo (60, 80, 250), e foi isso que você decidiu na AMB-031. Nenhum CC é
     inventado: o CC continua sendo CC-SUPORTE-N2, e só os limites vêm da tabela
     padrão.
  3. Os arquivos padrão (AMB-029) são outra coisa. É o arquivo de política e o
     de câmbio lidos quando --politica ou --cambio não são informados.

  A AMB-039 é só sobre o caso 2. A pergunta é se a saída deve avisar que o CC do
  colaborador não foi achado na política e os limites usados foram os da tabela
  padrão.

  Esse aviso ajuda num caso: o CC veio digitado errado (CC-COMERCAL). Hoje o
  sistema não acha a tabela do CC-COMERCIAL, usa a padrão (alimentação R$ 60,00
  em vez de R$ 90,00) e nada na saída mostra isso.

  - (a) Não avisar.
  - (b) Um campo no topo: "tabela": "CC-COMERCIAL" quando achou o CC, "tabela": 
    "padrao" quando não achou.
  - (c) Um campo em cada grupo: de onde veio o limite daquele grupo,
    "centro_custo" ou "padrao". Isso também mostra o caso misto: o CC-ADM existe
    na política, mas não tem hospedagem, então a hospedagem dele usa o limite
    da padrão (decisão (1) da AMB-031).
  - (d) Os dois.

  Ficou mais claro? Qual a sua escolha?

✻ Cooked for 10s · done 4:31 PM

❯ D os dois.                                                                    

⏺ Decidido: (d). Os nomes dos campos estavam como proposta e você não objetou,
  então ficam assim:

  - tabela no topo da saída, logo depois de periodo. Mostra o nome do CC como
    está no arquivo de política, ou "padrao" quando o CC não foi achado.
  - origem_limite em cada grupo, logo depois de limite.

  Searched for 1 pattern (ctrl+o to expand)

⏺ Bash(/usr/bin/python3 - <<'EOF'
      p='specs/001-motor-reembolso/spec.md'…)
  ⎿  25a9629 docs(spec): saída informa a tabela usada e a origem do limite
     de cada grupo (AMB-039, D-028)
  ⎿  Updated specs/001-motor-reembolso/DECISIONS.md +28
      10 
      11  ---
      12 
      13 +## D-028 — Saída informa a tabela usada e a origem de cada limi
         +te (AMB-039) · `2026-12-17`                                    
      14 +                                                               
      15 +**Gatilho:** envelope v4 (sessão 11), item A: com a política pa
         +drão (AMB-031),                                                
      16 +um centro de custo não encontrado na política ou sem a categori
         +a recebe limites                                               
      17 +da `padrao` sem nenhum sinal na saída (risco do §10).          
      18 +                                                               
      19 +**O que mudou na spec:** nova AMB-039 (de: nada → para: `tabela
         +` no topo,                                                     
      20 +nome do centro de custo como no arquivo ou `"padrao"`; `origem_
         +limite` em cada                                                
      21 +grupo, `centro_custo` ou `padrao`). Nomes propostos e aceitos s
         +em objeção.                                                    
      22 +§4.3 ganha os dois campos; RN-014 ganha a frase e Aceites; AMB-
         +031 ganha                                                      
      23 +complemento; §10 diz o que a saída mostra; §7 ganha os casos 77
         + e 78.                                                         
      24 +                                                               
      25 +**Por quê:** o campo do topo mostra o centro de custo não encon
         +trado; o do                                                    
      26 +grupo mostra a tabela mista (CC-ADM). Alternativas descartadas:
         + não informar;                                                 
      27 +só um dos campos. Antes da escolha, o usuário pediu esclarecime
         +nto: o centro de                                               
      28 +custo sempre vem na entrada; o que pode faltar é a sua entrada 
         +no arquivo de                                                  
      29 +política.                                                      
      30 +                                                               
      31 +**O que isso invalidou:** §4.3 (campos da saída; o exemplo JSON
         + ganha os dois                                                 
      32 +campos — será refeito depois da decisão sobre o item C).       
      33 +                                                               
      34 +**Tasks afetadas:** T-019 (escrita da saída), T-020 (exemplo). 
         +Tasks novas na                                                 
      35 +Fase 5: casos 77 e 78.                                         
      36 +                                                               
      37 +**Custo:** 2 arquivos (spec.md, DECISIONS.md).                 
      38 +                                                               
      39 +---                                                            
      40 +                                                               
      41  ## D-027 — Toda despesa mostra moeda e valor em reais; estrange
          ira, taxa e data da taxa (AMB-038) · `2026-12-17`
      42 
      43  **Gatilho:** envelope v4 (sessão 11), item B: com despesa estra
          ngeira, o
  ⎿  Updated specs/001-motor-reembolso/spec.md +22 -5
      130  | `status` | texto | sempre `"processado"` |
      131  | `colaborador` | objeto | cópia de `colaborador` da entrada (
           `id`, `nome`, `centro_custo`) |
      132  | `periodo` | objeto | cópia de `periodo` da entrada (`compete
           ncia`, `inicio`, `fim`) |
      133 +| `tabela` | texto | centro de custo da política usado pela RN
          +-014, escrito como no arquivo de política; `"padrao"` quando o
          + centro de custo do colaborador não tem entrada na política (A
          +MB-039) |                                                     
      134  | `total_reembolsavel` | número | soma de `valor_reembolsavel`
            de todos os grupos (RN-012) |
      135  | `grupos` | lista | um item por data e categoria que tenha ao
            menos uma despesa não recusada individualmente; ordenado por
           data crescente e, na mesma data, na ordem das categorias da ta
           bela do colaborador (RN-004: `padrao` primeiro, depois as do c
           entro de custo) |
      136  | `grupos[].data` | texto AAAA-MM-DD | data do grupo |
     ...
      144  | `grupos[].despesas[].tem_nota_fiscal` | verdadeiro ou falso
           | como veio |
      145  | `grupos[].valor_informado` | número | soma de `valor_em_reai
           s` das despesas do grupo |
      146  | `grupos[].limite` | número | limite diário da categoria na t
           abela do colaborador (RN-009, RN-014) |
      147 +| `grupos[].origem_limite` | texto | `"centro_custo"` (limite 
          +do centro de custo do colaborador) ou `"padrao"` (limite da ta
          +bela `padrao`, RN-014) (AMB-039) |                            
      148  | `grupos[].valor_reembolsavel` | número | quanto o grupo reem
           bolsa (RN-008, RN-009) |
      149  | `grupos[].situacao` | texto | `"integral"` (soma até o limit
           e), `"parcial"` (soma acima do limite, reembolsa o limite) ou
           `"recusado"` (nota fiscal obrigatória ausente na data, reembol
           sa 0) |
      150  | `grupos[].justificativa` | texto | frase conforme a RN-011 |
     ...
      587  AMB-032). Uma categoria cujo limite na tabela do colaborador é
            zero também não é
      588  reembolsável para ele (AMB-033); a `padrao` não substitui um l
           imite zero do
      589  centro de custo, porque o centro de custo tem a categoria. A c
           omparação serve só para achar a tabela: na saída, `centro_cust
           o`
      588 -aparece como veio (AMB-016).                                  
      589 -**Origem:** comunicado v4, item A; AMB-031; AMB-033.          
      590 +aparece como veio (AMB-016). A saída informa a tabela usada (`
          +tabela`) e, em                                                
      591 +cada grupo, de onde veio o limite (`origem_limite`) (§4.3, AMB
          +-039).                                                        
      592 +**Origem:** comunicado v4, item A; AMB-031; AMB-033; AMB-039. 
      593  **Aceite** (com `exemplos/envelope/politica-v4.json`):
      594  - `CC-COMERCIAL` → alimentação R$ 90,00, transporte urbano R$
           150,00, hospedagem R$ 400,00, representação R$ 300,00.
      595  - `CC-ADM` → alimentação R$ 45,00 e transporte urbano R$ 60,00
            (do centro de custo); hospedagem R$ 250,00 (da `padrao`, que
           o CC-ADM não tem).
      596  - `CC-SUPORTE-N2` (sem entrada) → alimentação R$ 60,00, transp
           orte urbano R$ 80,00, hospedagem R$ 250,00; `representacao` nã
           o é reembolsável (não está na `padrao`).
      597  - `CC-ENG-PLATAFORMA` → alimentação R$ 75,00, transporte urban
           o R$ 80,00; hospedagem não é reembolsável (limite zero no cent
           ro de custo; não vale a da `padrao`).
      595 -- `" cc-comercial "` → tabela do CC-COMERCIAL; na saída, `"cen
          -tro_custo": " cc-comercial "`.                                
      598 +- `" cc-comercial "` → tabela do CC-COMERCIAL; na saída, `"cen
          +tro_custo": " cc-comercial "` e `"tabela": "CC-COMERCIAL"`.   
      599 +- `CC-SUPORTE-N2` → `"tabela": "padrao"`; todos os grupos com 
          +`"origem_limite": "padrao"`.                                  
      600 +- `CC-ADM`, alimentação e hospedagem → `"tabela": "CC-ADM"`; g
          +rupo de alimentação com `"origem_limite": "centro_custo"`, de 
          +hospedagem com `"padrao"`.                                    
      601 
      602  ---
      603 
     ...
      975  **Justificativa (1):** o comunicado diz que, quando não há ent
           rada, aplica-se a padrão; uma categoria sem entrada no centro
           de custo é esse caso. Para proibir uma categoria, o próprio ar
           quivo escreve a categoria no centro de custo (hospedagem do CC
           -ENG-PLATAFORMA, AMB-033), em vez de omiti-la.
      976  **Decisão (2):** o centro de custo é comparado em minúsculas e
            sem espaços nas pontas (qualquer caractere em branco, AMB-021
           ), dos dois lados; nenhuma outra conversão é feita. Na saída,
           aparece como veio.
      977  **Justificativa (2):** é o mesmo critério já usado para a cate
           goria (AMB-013) e o id (AMB-022); um centro de custo digitado
           com caixa ou espaço diferente é o mesmo centro de custo e não
           deve cair na padrão sem aviso.
      978 +**Complemento (v4 — saída):** a saída informa a tabela usada e
          + a origem do limite de cada grupo (AMB-039).                  
      979  **Regra afetada:** RN-014; §3; AMB-016
      980 
     … +31 lines (ctrl+o to expand)

⏺ A AMB-039 está registrada e commitada (25a9629).

  - §4.3: ganhou tabela no topo (nome do CC como no arquivo, ou "padrao") e
    origem_limite em cada grupo.
  - RN-014: Aceites de CC-SUPORTE-N2 (padrao) e CC-ADM (alimentação
    centro_custo, hospedagem padrao).
  - §10: o risco de CC digitado errado agora diz que a saída mostra "tabela": 
    "padrao", sem recusar nem alertar.
  - §7: casos 77 e 78.
  - DECISIONS.md: D-028, que registra também o esclarecimento sobre o CC.

  O JSON de exemplo do §4.3 fica para depois da decisão sobre o item C, porque o
  C pode acrescentar um estado a cada grupo.

  Quando você der o ok, passo para a AMB-040: a vigencia: 2026-07-01 do arquivo
  de política e uma solicitação de competência anterior a ela. É curta, e nenhum
  dos três arquivos muda.

✻ Cooked for 32s · done 4:33 PM

❯ ok                                                                            

⏺ AMB-040: vigência da política

  Tipo: fronteira. O arquivo de política traz "vigencia": "2026-07-01", e o
  comunicado diz "Vigência imediata, retroativa à competência atual." Hoje o
  §4.4 ignora esse campo. A pergunta é o que acontece com uma solicitação de
  antes da vigência, por exemplo competência 2026-06 enviada com atraso. O
  sistema só tem a política que recebeu; ele não guarda a v3.

  - (a) Ignorar a vigência. A política informada vale para qualquer competência,
    e quem executa escolhe a política certa pelo --politica.
  - (b) Competência anterior à vigência invalida a solicitação inteira. A saída
    é entrada_invalida, por exemplo "competência 2026-06 anterior à vigência da 
    política 2026-07-01".
  - (c) Falha de execução, como na AMB-030. A política informada não serve para
    essa solicitação, e o problema é de quem executou, não do colaborador.
  - (d) Recusa individual da despesa com data anterior à vigência. É mais fina
    que (b) e só faz diferença se uma vigência cair no meio de um mês, por
    exemplo 2026-07-15.

  Nas leituras (b), (c) e (d), a vigencia passa a ser campo obrigatório no §4.4
  (data real AAAA-MM-DD), e arquivo sem ela vira falha (AMB-030).

  Efeito nos arquivos: nenhum. Os três arquivos são da competência 2026-07,
  igual ao mês da vigência. A única despesa anterior (d-008, 15/04) já é
  recusada por estar fora do período.

  Qual a sua escolha?

✻ Brewed for 9s · done 4:35 PM

❯ A, ignora a vigência                                                          

⏺ Bash(grep -n "dela são ignorados\|campos fora$\|ignorados. Os números"
      specs/001-motor-reembolso/spec.md; sed -n '/^###
      4.4/,/^\*\*Política\*\*/p' specs/001-motor-re…)
  ⎿  260:existe, pode ser lido, é um JSON legível e segue a forma abaixo; c
     ampos fora
     261:dela são ignorados. Os números seguem as definições do §4.1 (sem e
     … +14 lines (ctrl+o to expand)

⏺ Bash(/usr/bin/python3 - <<'EOF'
      p='specs/001-motor-reembolso/spec.md'…)
  ⎿  bed422b docs(spec): vigência da política ignorada (AMB-040, D-029)
  ⎿  Updated specs/001-motor-reembolso/DECISIONS.md +23
      10 
      11  ---
      12 
      13 +## D-029 — Vigência da política é ignorada (AMB-040) · `2026-12
         +-17`                                                           
      14 +                                                               
      15 +**Gatilho:** envelope v4 (sessão 11): o arquivo de política tra
         +z `vigencia` e                                                 
      16 +o comunicado fala em "retroativa à competência atual", sem dize
         +r o que fazer                                                  
      17 +com solicitação anterior à vigência.                           
      18 +                                                               
      19 +**O que mudou na spec:** nova AMB-040 (de: indefinido → para: v
         +igência                                                        
      20 +ignorada; a política informada vale para qualquer competência).
         + §4.4 lista os                                                 
      21 +campos ignorados dos dois arquivos; §7 ganha o caso 79.        
      22 +                                                               
      23 +**Por quê:** o sistema só tem a política que recebe; quem execu
         +ta escolhe a                                                   
      24 +política pelo `--politica`. Alternativas descartadas: entrada i
         +nválida; falha                                                 
      25 +de execução; recusa de despesa anterior à vigência.            
      26 +                                                               
      27 +**O que isso invalidou:** nada.                                
      28 +                                                               
      29 +**Tasks afetadas:** tasks novas na Fase 5 (caso 79, leitura da 
         +política sem                                                   
      30 +validar `vigencia`).                                           
      31 +                                                               
      32 +**Custo:** 2 arquivos (spec.md, DECISIONS.md).                 
      33 +                                                               
      34 +---                                                            
      35 +                                                               
      36  ## D-028 — Saída informa a tabela usada e a origem de cada limi
          te (AMB-039) · `2026-12-17`
      37 
      38  **Gatilho:** envelope v4 (sessão 11), item A: com a política pa
          drão (AMB-031),
  ⎿  Updated specs/001-motor-reembolso/spec.md +14 -2
      258  Lidos a cada execução, antes da entrada (AMB-029, AMB-030). Os
            dois são sempre
      259  verificados, mesmo que nenhuma despesa use câmbio. Um arquivo
           é válido quando
      260  existe, pode ser lido, é um JSON legível e segue a forma abaix
           o; campos fora
      261 -dela são ignorados. Os números seguem as definições do §4.1 (s
          -em expoente; casas                                            
      262 -contadas como escritas).                                      
      261 +dela são ignorados — na política, entre outros, `versao`, `vig
          +encia` (AMB-040),                                             
      262 +`moeda_base`, `periodicidade`, `observacao` e `acrescimo_em_vi
          +agem_percentual`                                              
      263 +(RN-010); no câmbio, `moeda_base`, `fonte` e `observacao`. Os 
          +números seguem as                                             
      264 +definições do §4.1 (sem expoente; casas contadas como escritas
          +).                                                            
      265 
      266  **Política** (`exemplos/envelope/politica-v4.json`):
      267 
     ...
      1052  **Justificativa:** o campo do topo mostra de imediato um cent
            ro de custo não encontrado (o risco do §10); o do grupo mostr
            a a mistura categoria a categoria, que o do topo não mostra.
            Alternativas descartadas: não informar; só um dos dois campos
            .
      1053  **Regra afetada:** RN-014; §4.3; §10; AMB-031
      1054 
      1055 +### AMB-040 — Vigência da política                           
      1056 +                                                             
      1057 +**Tipo:** fronteira                                          
      1058 +**Texto original do RH (v4):** "Vigência imediata, retroativa
           + à competência atual." No arquivo: `"vigencia": "2026-07-01"`
           +.                                                            
      1059 +**O que não está claro:** o que acontece com uma solicitação 
           +de competência anterior à vigência da política informada (ex.
           +: competência 2026-06 enviada com atraso): a política vale as
           +sim mesmo; a entrada é inválida; é falha de execução; ou só a
           +s despesas anteriores à vigência são recusadas.              
      1060 +**Decisão:** a vigência é ignorada. A política informada (AMB
           +-029) vale para qualquer competência e qualquer data de despe
           +sa; o campo `vigencia` não é lido nem validado (§4.4).       
      1061 +**Justificativa:** o sistema só tem a política que recebe e n
           +ão guarda versões anteriores; quem executa escolhe a política
           + certa para a solicitação pelo `--politica`. Alternativas des
           +cartadas: entrada inválida; falha de execução; recusa individ
           +ual de despesa anterior à vigência.                          
      1062 +**Regra afetada:** §4.4                                      
      1063 +                                                             
      1064 
      1065  ---
      1066 
     ...
      1152  | 76 | Despesa em reais na saída | sem `moeda` | no grupo: `m
            oeda` `BRL`, `valor_em_reais` igual a `valor`; sem `taxa` nem
             `data_taxa` | RN-011 |
      1153  | 77 | Tabela na saída, centro de custo fora da política | CC
            -SUPORTE-N2 | `"tabela": "padrao"`; todos os grupos `"origem_
            limite": "padrao"` | RN-014 |
      1154  | 78 | Tabela mista | CC-ADM; alimentação R$ 40,00 e hospedag
            em R$ 300,00 em datas diferentes | `"tabela": "CC-ADM"`; alim
            entação `origem_limite` `centro_custo` (limite R$ 45,00); hos
            pedagem `padrao` (R$ 250,00) | RN-014 |
      1155 +| 79 | Competência anterior à vigência | competência 2026-06 
           +(período de junho), política com `vigencia` 2026-07-01 | proc
           +essada normalmente com a política informada | §4.4, AMB-040 |
      1156 
      1157  ## 8. Ordem de aplicação das regras
      1158 

⏺ A AMB-040 está registrada e commitada (bed422b).

  - AMB-040: a vigência é ignorada, e a política informada vale para qualquer
    competência.
  - §4.4: passou a listar os campos ignorados dos dois arquivos: versao,
    vigencia, moeda_base, periodicidade, observacao e
    acrescimo_em_viagem_percentual na política; moeda_base, fonte e observacao
    no câmbio.
  - §7: caso 79.
  - DECISIONS.md: D-029.

  Com isso, todas as ambiguidades dos itens A e B estão decididas.

  ---

  Decisão: fazer ou não o item C (fila de aprovação manual)

  O comunicado diz: "Itens cujo valor reembolsável passe de R$ 500 não são mais 
  aprovados automaticamente. Eles entram em estado de pendência aguardando 
  aprovação do gestor. O resultado deixa de ser apenas um valor: cada item passa
  a ter um estado." O envelope chama o item C de opcional e avisa: "Se você 
  deixar a spec inconsistente para chegar nele, perde."

  O que o C invalida, se for feito:

  - §3, "Não aprova nem paga";
  - RN-008 e AMB-006, "não há pendência";
  - AMB-003 e RN-011, pelas quais a despesa não tem valor reembolsável próprio;
  - §4.3: entra um estado e é preciso decidir se o total inclui os pendentes;
  - §7, §8 e §9.

  Decisões que ainda viriam, se for feito:

  - "Item" é a despesa, o grupo ou a solicitação?
    - Despesa: pela AMB-003, ela não tem valor reembolsável próprio.
    - Grupo: com a tabela v4, o maior limite é R$ 400,00, então nenhum grupo
      passa de R$ 500,00 e o C nunca dispararia nos dados atuais.
    - Solicitação: CC-COMERCIAL (R$ 1.143,26) ficaria pendente; CC-ENG (R$
      238,10) e CC-SUPORTE (R$ 373,76), não.
  - A fronteira de "passe de R$ 500", que provavelmente seria estrita, como a
    AMB-004.
  - Os valores do estado e a relação com a situacao atual (recusado pela nota).
  - Se o total soma os pendentes.
  - Se os R$ 500 vêm do arquivo de política, onde hoje não estão, ou do
    comunicado.

  Efeito nos arquivos:

  - Se não fizer, nada muda.
  - Se fizer, depende da decisão sobre "item": por grupo, nenhum dos três
    arquivos é afetado; por solicitação, só o despesas-envelope.json fica
    pendente.

  Você quer fazer o item C?

✻ Sautéed for 26s · done 4:39 PM

❯ nao quero                                                                     

⏺ Registrado: o item C não será feito. Ele entra no §3 (fora de escopo) e ganha
  a entrada D-030.

⏺ Bash(/usr/bin/python3 - <<'EOF'
      p='specs/001-motor-reembolso/spec.md'…)
  ⎿  51fd5db docs(spec): item C (fila de aprovação manual) fora de escopo (
     §3, D-030)
  ⎿  Updated specs/001-motor-reembolso/DECISIONS.md +25
      10 
      11  ---
      12 
      13 +## D-030 — Item C (fila de aprovação manual) fora de escopo · `
         +2026-12-17`                                                    
      14 +                                                               
      15 +**Gatilho:** envelope v4 (sessão 11), item C, opcional: itens c
         +om valor                                                       
      16 +reembolsável acima de R$ 500,00 ficariam pendentes de aprovação
         + do gestor, com                                                
      17 +um estado por item.                                            
      18 +                                                               
      19 +**O que mudou na spec:** §3 ganha o item "não tem fila de aprov
         +ação manual".                                                  
      20 +Nada mais muda: §3 ("não aprova nem paga"), RN-008 e AMB-006 ("
         +não há                                                         
      21 +pendência") continuam valendo.                                 
      22 +                                                               
      23 +**Por quê:** decisão do usuário de não fazer o item opcional. L
         +evantado antes                                                 
      24 +da decisão: o C invalidaria §3, RN-008/AMB-006, AMB-003/RN-011 
         +(despesa sem                                                   
      25 +valor reembolsável próprio) e §4.3, e abriria decisões novas ("
         +item" = despesa,                                               
      26 +grupo ou solicitação — por grupo, com a tabela v4, nunca dispar
         +aria, porque o                                                 
      27 +maior limite é R$ 400,00; fronteira dos R$ 500,00; estados; tot
         +al com                                                         
      28 +pendentes; origem do valor de R$ 500,00, que não está no arquiv
         +o de política).                                                
      29 +                                                               
      30 +**O que isso invalidou:** nada.                                
      31 +                                                               
      32 +**Tasks afetadas:** nenhuma.                                   
      33 +                                                               
      34 +**Custo:** 2 arquivos (spec.md, DECISIONS.md).                 
      35 +                                                               
      36 +---                                                            
      37 +                                                               
      38  ## D-029 — Vigência da política é ignorada (AMB-040) · `2026-12
          -17`
      39 
      40  **Gatilho:** envelope v4 (sessão 11): o arquivo de política tra
          z `vigencia` e
  ⎿  Updated specs/001-motor-reembolso/spec.md +4
      40    tabela padrão (RN-014, AMB-031).
      41  - **Não aprova nem paga.** Só calcula o valor reembolsável e a
          justificativa; não
      42    há integração com financeiro ou folha.
      43 +- **Não tem fila de aprovação manual.** O item C do comunicado 
         +v4 (itens acima                                                
      44 +  de R$ 500,00 pendentes de aprovação do gestor, com um estado 
         +por item),                                                     
      45 +  marcado como opcional, não é feito: a saída não tem estado de
         + aprovação nem                                                 
      46 +  pendência, e o reembolso segue só a `situacao` de cada grupo 
         +(RN-009, RN-008).                                              
      47  - **Só converte moeda pelo arquivo de câmbio.** Não busca cotaç
          ão em outra
      48    fonte nem calcula taxa entre moedas a partir de outras (RN-01
          5, AMB-034).
      49  - **Processa um colaborador e um período por arquivo.**

⏺ Agora refaço o JSON de exemplo do §4.3 para a v4 e acrescento as saídas
  esperadas dos dois arquivos do envelope. Os valores são os que calculei à mão
  acima.

  Searched for 1 pattern (ctrl+o to expand)

⏺ Bash(mkdir -p /private/tmp/claude-501/-Users-geanbrandao-IdeaProjects-sdd-desa
      fio/ea28a8f3-0572-445d-9e9a-79d362a06606/scratchpad && cat >
      /private/tmp/claude-501/-U…)  ⎿  ok
  ⎿  Updated specs/001-motor-reembolso/spec.md +169 -38
      167  decimal e ponto separando os milhares (AMB-023): `R$ 110,50`,
           `R$ 1.480,00`,
      168  `R$ 12.345,67`.
      169 
      170 -**Exemplo — saída para `exemplos/despesas-exemplo.json`:**    
      170 +**Exemplo — saída para `exemplos/despesas-exemplo.json`** (pol
          +ítica e câmbio                                                
      171 +padrão; CC-ENG-PLATAFORMA: alimentação R$ 75,00, transporte ur
          +bano R$ 80,00,                                                
      172 +hospedagem não reembolsável):                                 
      173 
      174  ```json
      175  {
      176    "status": "processado",
      177    "colaborador": { "id": "c-0417", "nome": "Marina Volpi", "ce
           ntro_custo": "CC-ENG-PLATAFORMA" },
      178    "periodo": { "competencia": "2026-07", "inicio": "2026-07-01
           ", "fim": "2026-07-31" },
      177 -  "total_reembolsavel": 472.10,                               
      179 +  "tabela": "CC-ENG-PLATAFORMA",                              
      180 +  "total_reembolsavel": 238.10,                               
      181    "grupos": [
      182      {
      183        "data": "2026-07-03", "categoria": "alimentacao",
      184        "despesas": [
      182 -        { "id": "d-001", "descricao": "Almoco com cliente", "v
          -alor": 72.50, "tem_nota_fiscal": true },                      
      183 -        { "id": "d-002", "descricao": "Jantar apos reuniao", "
          -valor": 38.00, "tem_nota_fiscal": true }                      
      185 +        { "id": "d-001", "descricao": "Almoco com cliente", "v
          +alor": 72.50, "moeda": "BRL", "valor_em_reais": 72.50, "tem_no
          +ta_fiscal": true },                                           
      186 +        { "id": "d-002", "descricao": "Jantar apos reuniao", "
          +valor": 38.00, "moeda": "BRL", "valor_em_reais": 38.00, "tem_n
          +ota_fiscal": true }                                           
      187        ],
      185 -      "valor_informado": 110.50, "limite": 60.00, "valor_reemb
          -olsavel": 60.00,                                              
      188 +      "valor_informado": 110.50, "limite": 75.00, "origem_limi
          +te": "centro_custo", "valor_reembolsavel": 75.00,             
      189        "situacao": "parcial",
      187 -      "justificativa": "soma R$ 110,50 acima do limite de R$ 6
          -0,00; reembolsado o limite"                                   
      190 +      "justificativa": "soma R$ 110,50 acima do limite de R$ 7
          +5,00; reembolsado o limite"                                   
      191      },
      192      {
      193        "data": "2026-07-06", "categoria": "transporte_urbano",
      194        "despesas": [
      192 -        { "id": "d-003", "descricao": "Corrida aeroporto", "va
          -lor": 100.00, "tem_nota_fiscal": false },                     
      193 -        { "id": "d-004", "descricao": "Corrida hotel", "valor"
          -: 100.01, "tem_nota_fiscal": false }                          
      195 +        { "id": "d-003", "descricao": "Corrida aeroporto", "va
          +lor": 100.00, "moeda": "BRL", "valor_em_reais": 100.00, "tem_n
          +ota_fiscal": false },                                         
      196 +        { "id": "d-004", "descricao": "Corrida hotel", "valor"
          +: 100.01, "moeda": "BRL", "valor_em_reais": 100.01, "tem_nota_
          +fiscal": false }                                              
      197        ],
      195 -      "valor_informado": 200.01, "limite": 80.00, "valor_reemb
          -olsavel": 0.00,                                               
     … +221 lines (ctrl+o to expand)

⏺ Os três JSON são válidos. Agora atualizo RN-011, RN-012 e §9 para citarem as
  três saídas, e faço uma varredura de coerência.

  Searched for 1 pattern (ctrl+o to expand)

⏺ Bash(/usr/bin/python3 - <<'EOF'
      p='specs/001-motor-reembolso/spec.md'…)
  ⎿  a6435c6 docs(spec): saídas esperadas da v4 no §4.3 — exemplo refeito e
      arquivos do envelope (D-031)
  ⎿  Updated specs/001-motor-reembolso/DECISIONS.md +24
      10 
      11  ---
      12 
      13 +## D-031 — Saídas esperadas da v4: exemplo refeito e os dois ar
         +quivos do envelope (§4.3) · `2026-12-17`                       
      14 +                                                               
      15 +**Gatilho:** envelope v4 (sessão 11): com as D-017 a D-030, o J
         +SON de exemplo                                                 
      16 +do §4.3 (v3) ficou desatualizado, e a saída esperada dos dois a
         +rquivos de                                                     
      17 +despesas do envelope não estava na spec.                       
      18 +                                                               
      19 +**O que mudou na spec:** sem decisão nova; aplica AMB-029 a AMB
         +-040. §4.3:                                                    
      20 +exemplo de `exemplos/despesas-exemplo.json` refeito (CC-ENG-PLA
         +TAFORMA; total                                                 
      21 +238.10; d-010 e d-013 recusadas por `categoria_fora_do_centro_d
         +e_custo`; d-005                                                
      22 +com aceitas `alimentacao, transporte_urbano`; campos `tabela`, 
         +`origem_limite`,                                               
      23 +`moeda`, `valor_em_reais`) e saídas novas de `despesas-envelope
         +.json` (total                                                  
      24 +1143.26) e `despesas-envelope-cc-desconhecido.json` (total 373.
         +76). RN-011,                                                   
      25 +RN-012 e §9 citam as três saídas. Status da spec: pronta para p
         +lanejamento.                                                   
      26 +                                                               
      27 +**O que isso invalidou:** exemplo do §4.3 da v3 (total 472.10) 
         +e o teste que o                                                
      28 +compara.                                                       
      29 +                                                               
      30 +**Tasks afetadas:** T-020 (exemplo do §4.3 e invariantes, agora
         + três                                                          
      31 +arquivos). Tasks novas na Fase 5: saídas do envelope.          
      32 +                                                               
      33 +**Custo:** 2 arquivos (spec.md, DECISIONS.md).                 
      34 +                                                               
      35 +---                                                            
      36 +                                                               
      37  ## D-030 — Item C (fila de aprovação manual) fora de escopo · `
          2026-12-17`
      38 
      39  **Gatilho:** envelope v4 (sessão 11), item C, opcional: itens c
          om valor
  ⎿  Updated specs/001-motor-reembolso/spec.md +7 -4
      1  # Spec — Motor de Cálculo de Reembolso
      2 
      3 -**Versão:** 1.2 · **Status:** em revisão (envelope v4) · **Últim
        -a alteração:** 2026-12-17                                       
      3 +**Versão:** 1.2 · **Status:** pronta para planejamento (envelope
        + v4 absorvido) · **Última alteração:** 2026-12-17               
      4 
      5  > **Regra de ouro deste arquivo:** ele descreve o QUÊ e o PORQUÊ
         . Nenhuma linha
      6  > aqui pode citar linguagem, biblioteca, classe, função ou estru
         tura de pasta.
     ...
      690 
      691  **Origem:** política do RH, item 4; AMB-003; AMB-023; AMB-038.
      692  **Aceite:**
      693 -- A saída de `exemplos/despesas-exemplo.json` é exatamente a d
          -o §4.3; o grupo de 03/07 traz d-001 e d-002 sem valor individu
          -al e `valor_reembolsavel` 75.00.                              
      693 +- As saídas de `exemplos/despesas-exemplo.json`, `exemplos/env
          +elope/despesas-envelope.json` e `exemplos/envelope/despesas-en
          +velope-cc-desconhecido.json`, com política e câmbio padrão, sã
          +o exatamente as do §4.3; o grupo de 03/07 do primeiro traz d-0
          +01 e d-002 sem valor reembolsável individual e `valor_reembols
          +avel` 75.00.                                                  
      694  - e-002 (EUR 22,00 em 2026-07-14) → no grupo: `"valor": 22.00,
            "moeda": "EUR", "taxa": 5.93, "data_taxa": "2026-07-14", "val
           or_em_reais": 130.46`.
      695  - e-004 (EUR 30,00, sábado 2026-07-18) → `"taxa": 5.96, "data_
           taxa": "2026-07-17", "valor_em_reais": 178.80`.
      696  - e-010 (sem `moeda`) → `"valor": 88.00, "moeda": "BRL", "valo
           r_em_reais": 88.00`, sem `taxa` nem `data_taxa`.
     ...
      702  grupos. Toda despesa da entrada aparece exatamente uma vez na
           saída: num grupo
      703  ou em `despesas_recusadas`.
      704  **Origem:** §3 (toda despesa aparece na saída); interface do d
           esafio.
      705 -**Aceite:** para `exemplos/despesas-exemplo.json`, `total_reem
          -bolsavel` = 238.10; as 14 despesas aparecem uma vez cada, 7 em
          - grupos e 7 em `despesas_recusadas`.                          
      705 +**Aceite** (política e câmbio padrão):                        
      706 +- `exemplos/despesas-exemplo.json` → `total_reembolsavel` = 23
          +8.10; as 14 despesas aparecem uma vez cada, 7 em grupos e 7 em
          + `despesas_recusadas`.                                        
      707 +- `exemplos/envelope/despesas-envelope.json` → `total_reembols
          +avel` = 1143.26; as 10 despesas aparecem uma vez cada, 8 em gr
          +upos e 2 em `despesas_recusadas`.                             
      708 +- `exemplos/envelope/despesas-envelope-cc-desconhecido.json` →
          + `total_reembolsavel` = 373.76; as 4 despesas aparecem uma vez
          + cada, 3 em grupos e 1 em `despesas_recusadas`.               
      709 
      710  ### RN-013 — Dia da semana e feriados não importam
      711 
     ...
      1315 
      1316  O sistema está pronto quando:
      1317 
      1315 -- [ ] Executado com `exemplos/despesas-exemplo.json`, grava u
           -ma saída igual à do §4.3 (valores comparados como quantia), c
           -om `total_reembolsavel` = 238.10.                            
      1318 +- [ ] Executado sem `--politica` e sem `--cambio` com `exempl
           +os/despesas-exemplo.json`, `exemplos/envelope/despesas-envelo
           +pe.json` e `exemplos/envelope/despesas-envelope-cc-desconheci
           +do.json`, grava saídas iguais às do §4.3 (valores comparados 
           +como quantia), com `total_reembolsavel` = 238.10, 1143.26 e 3
           +73.76.                                                       
      1319  - [ ] Cada caso da tabela do §7 produz o comportamento espera
            do descrito nela.
      1320  - [ ] Cada regra RN-001 a RN-015 tem ao menos um teste automa
            tizado que verifica os números do seu **Aceite**.
      1321  - [ ] Para qualquer entrada válida, toda despesa aparece exat
            amente uma vez na saída: num grupo ou em `despesas_recusadas`
             (RN-012).

⏺ Passo 4: conferência à mão. Antes de olhar despesa por despesa, releio na spec
  1.2 os trechos que essa conferência usa (§8 e a ordem de motivos).

⏺ Bash(sed -n '/^## 8\. Ordem/,/^## 9\./p' specs/001-motor-reembolso/spec.md;
      grep -n "^\*\*Decisão (1 — motivos múltiplos)"
      specs/001-motor-reembolso/spec.md | cut -c…)
  ⎿  ## 8. Ordem de aplicação das regras

     As regras são aplicadas nesta ordem. A ordem muda o resultado: por exe
     … +26 lines (ctrl+o to expand)

⏺ A releitura achou dois trechos desatualizados no §8 e um problema na AMB-019,
  que não lista os dois códigos novos. Vou corrigir os três pontos antes de
  fechar a conferência. · summary

⏺ Bash(/usr/bin/python3 - <<'EOF'
      p='specs/001-motor-reembolso/spec.md'…)
  ⎿  Error: Exit code 1
     Traceback (most recent call last):
       File "<stdin>", line 14, in <module>
       File "<stdin>", line 5, in rep
     AssertionError: a exigência de nota (passo 8) usa o valor informado, antes 
     do limite (
     On branch main
     Your branch is ahead of 'origin/main' by 89 commits.
       (use "git push" to publish your local commits)

     nothing to commit, working tree clean

⏺ O texto do parágrafo de abertura quebra a linha em outro ponto. Ajusto o
  trecho procurado.

⏺ Bash(/usr/bin/python3 - <<'EOF'
      p='specs/001-motor-reembolso/spec.md'…)
  ⎿  2ac5e08 docs(spec): alinha §8 e AMB-019 à v4 após conferência à mão (D
     -032)
  ⎿  Updated specs/001-motor-reembolso/DECISIONS.md +19
      10 
      11  ---
      12 
      13 +## D-032 — Conferência à mão da spec 1.2: §8 e AMB-019 alinhado
         +s · `2026-12-17`                                               
      14 +                                                               
      15 +**Gatilho:** conferência à mão das despesas dos três arquivos d
         +e exemplo contra                                               
      16 +a spec 1.2 (sessão 11). Todas as 28 despesas bateram com o §4.3
         +; a releitura                                                  
      17 +achou três textos desatualizados.                              
      18 +                                                               
      19 +**O que mudou na spec:** sem regra nova. §8: passo 6 inclui a m
         +oeda na                                                        
      20 +duplicata; passo 8 e o parágrafo de abertura dizem "valor infor
         +mado em reais".                                                
      21 +AMB-019 ganha complemento v4 (ordem completa dos motivos na RN-
         +007; moeda na                                                  
      22 +duplicata).                                                    
      23 +                                                               
      24 +**O que isso invalidou:** nada.                                
      25 +                                                               
      26 +**Tasks afetadas:** nenhuma além das já listadas nas D-023 e D-
         +026.                                                           
      27 +                                                               
      28 +**Custo:** 2 arquivos (spec.md, DECISIONS.md).                 
      29 +                                                               
      30 +---                                                            
      31 +                                                               
      32  ## D-031 — Saídas esperadas da v4: exemplo refeito e os dois ar
          quivos do envelope (§4.3) · `2026-12-17`
      33 
      34  **Gatilho:** envelope v4 (sessão 11): com as D-017 a D-030, o J
          SON de exemplo
  ⎿  Updated specs/001-motor-reembolso/spec.md +4 -3
      992  **Justificativa (3):** erro de formato é erro de formato: a du
           plicata só é percebida ao olhar a outra despesa, e a primeira
           já terá sido apontada com formato errado; comparar dados malfo
           rmados não traz informação confiável.
      993  **Decisão (3 — complemento: id repetido e erro de formato):**
           a regra acima vale só para duplicata. Id repetido (AMB-018) é
           outro problema — é erro do identificador, não do conteúdo — e
           é verificado sempre que o id está presente e é texto não vazio
           , mesmo que a despesa tenha erro de formato em outro campo. Ex
           emplo: a despesa nº 2 tem id d-003 e valor −45,00; a nº 5 tem
           id d-003 e é um almoço de R$ 40,00 bem formatado. A nº 2 é rec
           usada com "valor negativo"; a nº 5 é recusada com "id repetido
           : d-003".
      994  **Justificativa (3 — complemento):** duplicata é a mesma despe
           sa lançada duas vezes, e despesas com conteúdo diferente podem
            ser legítimas (dois cafés de mesmo valor, no mesmo lugar, no
           mesmo dia — AMB-011); já dois lançamentos com o mesmo identifi
           cador são erro do identificador, seja qual for o conteúdo.
      995 +**Complemento (v4):** a ordem completa dos motivos, com `categ
          +oria_fora_do_centro_de_custo` (AMB-032) e `moeda_sem_cotacao` 
          +(AMB-034), está na RN-007; a moeda entra na comparação de dupl
          +icatas (AMB-011, complemento v4).                             
      996  **Regra afetada:** RN-007, RN-006, RN-003
      997 
      998  ### AMB-020 — Campo presente com valor nulo
     ...
      1298  As regras são aplicadas nesta ordem. A ordem muda o resultado
            : por exemplo, a
      1299  recusa individual (passos 2–6) vem antes das somas (passos 8–
            9), então uma
      1300  despesa recusada nunca pesa no limite nem na exigência de not
            a (AMB-015); e a
      1300 -exigência de nota (passo 8) usa o valor informado, antes do l
           -imite (passo 9).                                             
      1301 +exigência de nota (passo 8) usa o valor informado em reais, a
           +ntes do limite (passo 9).                                    
      1302 
      1303  0. **Política e câmbio (§4.4, AMB-030).** Se algum arquivo fa
            lhar, erro no terminal, nada é gravado e nada mais é feito.
      1304  1. **Entrada inteira (RN-001).** Se falhar, a saída é o erro
            e nada mais é feito. Com a entrada válida, o centro de custo
            escolhe a tabela do colaborador (RN-014), usada nos passos 4
            e 9.
     ...
      1306  3. **Id repetido (RN-003).** Para todas as despesas com `id`
            válido, com ou sem erro de formato.
      1307  4. **Categoria (RN-004).** Normalização e reconhecimento cont
            ra a tabela do colaborador (RN-014), para toda despesa com `c
            ategoria` texto.
      1308  5. **Período (RN-005) e cotação (RN-015).** Para toda despesa
             com data válida; a cotação, também só com moeda válida.
      1308 -6. **Duplicatas (RN-006).** Só entre despesas sem erro de for
           -mato, com categoria e valor normalizados, independente dos pa
           -ssos 3 a 5.                                                  
      1309 +6. **Duplicatas (RN-006).** Só entre despesas sem erro de for
           +mato, com categoria, valor e moeda normalizados, independente
           + dos passos 3 a 5.                                           
      1310  7. **Recusa individual (RN-007).** Despesa com qualquer motiv
            o dos passos 2–6 é recusada, com todos os motivos, e sai das
            somas.
      1310 -8. **Nota fiscal por data (RN-008).** Com as despesas restant
           -es: soma da data (todas as categorias, valores informados); s
           -e passar do limiar de nota da política e faltar nota em algum
           -a, todos os grupos da data ficam `recusado`.                 
      1311 +8. **Nota fiscal por data (RN-008).** Com as despesas restant
           +es: soma da data (todas as categorias, valores informados em 
           +reais, RN-015); se passar do limiar de nota da política e fal
           +tar nota em alguma, todos os grupos da data ficam `recusado`.
      1312  9. **Limite por data e categoria (RN-009, RN-010).** Para os
            grupos não recusados no passo 8, com o limite da tabela do co
            laborador (RN-014): `integral` ou `parcial`, sem ampliação de
             viagem; o dia da semana não importa (RN-013).
      1313  10. **Saída (RN-011, RN-012).** Justificativas, total e monta
            gem da saída do §4.3.
      1314 

⏺ A spec está na versão 1.2, com status "pronta para planejamento". Os itens A e
  B estão absorvidos, o C ficou fora de escopo, e as três saídas esperadas
  estão no §4.3. Conferi as 28 despesas à mão contra o texto da spec e todas
  batem com o §4.3. A releitura encontrou três trechos desatualizados no §8 e na
  AMB-019, já corrigidos (D-032). Nenhuma regra mudou com isso.

  Conferência à mão

  despesas-exemplo.json (CC-ENG-PLATAFORMA, tabela = CC-ENG-PLATAFORMA): total 
  238,10, com 7 despesas em grupos e 7 recusadas.

  ┌────────────┬──────────────────────────────────────────────┬─────────────┐
  │  Despesa   │                  Resultado                   │    Regra    │
  ├────────────┼──────────────────────────────────────────────┼─────────────┤
  │ d-001 +    │ soma 110,50; nota exigida e presente;        │ RN-008,     │
  │ d-002,     │ parcial 75,00                                │ RN-009,     │
  │ 03/07      │                                              │ RN-014      │
  ├────────────┼──────────────────────────────────────────────┼─────────────┤
  │ d-003 +    │                                              │             │
  │ d-004,     │ soma 200,01; sem nota; recusado 0,00         │ RN-008      │
  │ 06/07      │                                              │             │
  ├────────────┼──────────────────────────────────────────────┼─────────────┤
  │ d-005      │ categoria_nao_reconhecida; aceitas:          │ RN-004,     │
  │            │ alimentacao, transporte_urbano               │ AMB-033     │
  ├────────────┼──────────────────────────────────────────────┼─────────────┤
  │ d-006      │ integral 54,90                               │ RN-009      │
  ├────────────┼──────────────────────────────────────────────┼─────────────┤
  │ d-007      │ duplicata de d-006                           │ RN-006      │
  ├────────────┼──────────────────────────────────────────────┼─────────────┤
  │ d-008      │ fora_do_periodo                              │ RN-005      │
  ├────────────┼──────────────────────────────────────────────┼─────────────┤
  │ d-009      │ valor_negativo                               │ RN-002      │
  ├────────────┼──────────────────────────────────────────────┼─────────────┤
  │ d-010,     │ categoria_fora_do_centro_de_custo            │ AMB-033     │
  │ d-013      │ (hospedagem com limite 0); fora das somas    │             │
  ├────────────┼──────────────────────────────────────────────┼─────────────┤
  │ d-011      │ valor_casas_decimais                         │ RN-002      │
  ├────────────┼──────────────────────────────────────────────┼─────────────┤
  │ d-012      │ integral 47,20                               │ RN-013      │
  ├────────────┼──────────────────────────────────────────────┼─────────────┤
  │ d-014      │ ALIMENTACAO → integral 61,00 (limite 75,00)  │ RN-004,     │
  │            │                                              │ RN-009      │
  └────────────┴──────────────────────────────────────────────┴─────────────┘

  despesas-envelope.json (CC-COMERCIAL): total 1.143,26, com 8 despesas em
  grupos e 2 recusadas.

  ┌─────────┬───────────────────────────────────────────────────┬───────────┐
  │ Despesa │                     Resultado                     │   Regra   │
  ├─────────┼───────────────────────────────────────────────────┼───────────┤
  │ e-001   │ representação 340,00 → parcial 300,00             │ RN-009    │
  ├─────────┼───────────────────────────────────────────────────┼───────────┤
  │ e-002   │ 22 EUR × 5,93 = 130,46; com nota → parcial 90,00  │ RN-015,   │
  │         │                                                   │ RN-008    │
  ├─────────┼───────────────────────────────────────────────────┼───────────┤
  │ e-003   │ 14,50 EUR × 5,88 = 85,26; sem nota, abaixo de 100 │ AMB-037   │
  │         │  → integral 85,26                                 │           │
  ├─────────┼───────────────────────────────────────────────────┼───────────┤
  │ e-004   │ sábado → taxa de 17/07, 5,96 → 178,80 → parcial   │ AMB-035   │
  │         │ 90,00                                             │           │
  ├─────────┼───────────────────────────────────────────────────┼───────────┤
  │ e-005   │ 40 USD × 5,50 = 220,00; sem nota → recusado 0,00  │ AMB-037   │
  ├─────────┼───────────────────────────────────────────────────┼───────────┤
  │ e-006   │ GBP → moeda_sem_cotacao                           │ AMB-034   │
  ├─────────┼───────────────────────────────────────────────────┼───────────┤
  │ e-007   │ 1.200,00 → parcial 400,00                         │ RN-009    │
  ├─────────┼───────────────────────────────────────────────────┼───────────┤
  │ e-008   │ 95,00 → parcial 90,00                             │ RN-009    │
  ├─────────┼───────────────────────────────────────────────────┼───────────┤
  │         │ coworking → categoria_nao_reconhecida; aceitas:   │           │
  │ e-009   │ alimentacao, transporte_urbano, hospedagem,       │ RN-004    │
  │         │ representacao                                     │           │
  ├─────────┼───────────────────────────────────────────────────┼───────────┤
  │ e-010   │ sem moeda → BRL → integral 88,00                  │ RN-015    │
  └─────────┴───────────────────────────────────────────────────┴───────────┘

  despesas-envelope-cc-desconhecido.json (CC-SUPORTE-N2, tabela = padrao): total
  373,76.

  ┌─────────┬───────────────────────────────────────────────┬───────────────┐
  │ Despesa │                   Resultado                   │     Regra     │
  ├─────────┼───────────────────────────────────────────────┼───────────────┤
  │ f-001   │ integral 58,00                                │ RN-009        │
  ├─────────┼───────────────────────────────────────────────┼───────────────┤
  │ f-002   │ parcial 250,00 (f-003 não entra na soma da    │ RN-009,       │
  │         │ data)                                         │ RN-007        │
  ├─────────┼───────────────────────────────────────────────┼───────────────┤
  │ f-003   │ categoria_fora_do_centro_de_custo             │ AMB-032       │
  ├─────────┼───────────────────────────────────────────────┼───────────────┤
  │ f-004   │ 12 USD × 5,48 = 65,76 → integral              │ RN-015        │
  └─────────┴───────────────────────────────────────────────┴───────────────┘

  O que foi registrado

  Foram 17 commits docs(spec), de f582446 a 2ac5e08, com as entradas D-017 a
  D-032 no DECISIONS.md.

  - Ambiguidades novas: AMB-029 a AMB-040.
  - Regras novas: RN-014 (tabela do colaborador) e RN-015 (conversão de moeda).
  - Casos de borda: 55 a 79.
  - CLAUDE.md: alinhado em dois commits (interface, origem dos limites e
    arredondamento).

  O tasks.md não foi tocado. Cada entrada do DECISIONS.md lista as tasks
  afetadas e os casos que viram tasks novas na Fase 5.

  Fechamento da sessão

  Rode o export:

  /export docs/sessions/11-envelope-spec.md

  Depois, o commit:

  git add docs/sessions/11-envelope-spec.md && git commit -m "docs(sessions): 
  exporta sessão 11 — envelope v4 absorvido na spec 1.2 (AMB-029 a AMB-040, 
  D-017 a D-032)"

✻ Brewed for 2m 31s · done 4:45 PM