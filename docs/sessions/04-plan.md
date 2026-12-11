▗ ▗   ▖ ▖  Claude Code v2.1.326
           Opus 5.5 · Claude Pro
 ▘▘   ▝▝   ~/IdeaProjects/sdd-desafio


❯ /clear                                                                        

❯ Leia CLAUDE.md, RUBRICA.md (critérios 2 e 5),                                 
  specs/001-motor-reembolso/spec.md,                                            
    DECISIONS.md e plan.md (template). Não leia docs/sessions/ nem              
  docs/ORQUESTRACAO.md.                                                         
                                                                                
    Objetivo: escrever o plan.md. Não escreva código.                           
                                                                                
  1. A stack é decisão minha. Me apresente 2 ou 3 opções, pesando o que a spec  
  exige                                                                         
     de técnico: valores exatos ao centavo (AMB-026), casas decimais contadas   
  como                                                                          
     escritas no arquivo, inclusive 33.330 (AMB-026), recusa de número com      
  expoente,                                                                     
     código de término (AMB-028), testes simples de rodar e um README que rode  
  sem                                                                           
     ajuste manual. Para cada opção, diga como ela resolve a leitura do número  
  como                                                                          
     foi escrito.                                                               
  2. Com a stack decidida, preencha o plan.md seguindo o template: arquitetura  
  com o                                                                         
     núcleo de regras separado de I/O, modelo de dados, onde vivem os limites   
  da                                                                            
     política, decisões técnicas DT-NNN com a alternativa descartada e          
  estratégia de                                                                 
     testes. Nos testes, mostre como cada RN e cada caso do §7 vira um teste    
  com nome                                                                      
     rastreável.                                                                
  3. O plan não cria regra de negócio. Se precisar de uma que não está na spec, 
  pare                                                                          
     e me diga: é bug de spec e vai para o DECISIONS.md antes.                  
  4. Preencha no CLAUDE.md: stack, comandos, convenções de código,              
  representação                                                                 
     monetária e "fora de escopo" (apontando para o §3 da spec).                
  5. Commits docs(plan). Me lembre do /export docs/sessions/04-plan.md e do     
  commit                                                                        
     docs(sessions).                                                            

  Read 1 file, listed 1 directory · 1 failed (ctrl+o to expand)

⏺ Bash(grep -n -i -E "linguagem|stack|calcular|python|node|java|kotlin|readme"
      DESAFIO.md FAQ.md | head -30; which python3 node java kotlin go
      2>/dev/null; python3 --v…)
  ⎿  FAQ.md:43:Pergunte: *se eu trocasse de linguagem amanhã, isso mudaria?
     * Se muda, é `plan.md`.
     FAQ.md:49:**"Qual stack devo usar?"**
     … +18 lines (ctrl+o to expand)

⏺ Bash(sed -n 45,60p FAQ.md; sed -n 25,40p DESAFIO.md)
  ⎿  ---

     ## Sobre execução
     … +29 lines (ctrl+o to expand)

⏺ Bash(python3 -c '
      import json…)
  ⎿  [('F', '33.330'), ('F', '4.5e1'), ('F', '-45.00'), ('I', '89'), ('F',
     '4E1'), ('F', '1e-2')]
     rejeitado NaN
     … +5 lines (ctrl+o to expand)

⏺ Li CLAUDE.md, RUBRICA, spec, DECISIONS e o template do plan. Antes de escrever
  o plan, preciso que você escolha a stack. Seguem as opções.

  Ponto técnico comum às três

  Um leitor de JSON comum transforma 33.330 em um número de ponto flutuante.
  Nisso se perdem o zero à direita (AMB-026) e a exatidão (5,12 + 71,51 + 23,37
  ≠ 100 em ponto flutuante). As três opções resolvem do mesmo jeito: o valor é
  lido como o texto exato do arquivo e nunca passa por ponto flutuante. Com esse
  texto:
  - Casas decimais: conta os dígitos depois do ponto (33.330 dá 3, recusa).
  - Expoente: se o texto tem e ou E, é tipo_invalido.
  - Quantia: o texto vira um decimal exato e as somas são exatas.

  Opção A: Python 3.10+, só biblioteca padrão (recomendo)

  - Número como escrito: json.loads(..., parse_float=..., parse_int=...) entrega
    o texto do número. Testei aqui e veio '33.330', '4.5e1', '-45.00', '89'.
    NaN/Infinity, que não são JSON válido, são recusados e caem em "arquivo de
    entrada ilegível".
  - Exatidão: decimal.Decimal(texto), que é exato.
  - Término (AMB-028): sys.exit(0) ou sys.exit(1).
  - Testes: unittest da biblioteca padrão, com python3 -m unittest. Não precisa
    instalar nada.
  - README: python3 -m reembolso calcular --input … --output …, sem venv e sem
    dependência.
  - Contra: tipagem dinâmica, então erro de tipo só aparece no teste.

  Opção B: Kotlin/JVM (Gradle wrapper + kotlinx.serialization + JUnit)

  - Número como escrito: parseToJsonElement guarda em JsonPrimitive.content o
    texto do literal. Não pude testar aqui porque não há Kotlin instalado. Eu
    confirmaria isso com um teste logo no primeiro commit.
  - Exatidão: BigDecimal(texto). A comparação precisa usar compareTo, porque
    45.0 e 45.00 são diferentes no equals (isso importa para a duplicata,
    RN-006).
  - Término: exitProcess(1).
  - Testes: ./gradlew test, com nomes legíveis entre crases, por exemplo `RN-008
    caso 49 soma exata de 100 nao exige nota`. É o melhor para rastreabilidade.
  - Contra: quem avaliar precisa de JDK 17+ e de rede para baixar as
    dependências na primeira execução. O build é mais lento e o README tem mais
    passos.

  Opção C: Node 22+, sem dependências

  - Número como escrito: o reviver do JSON.parse recebe context.source com o
    texto do número. Testei aqui e funcionou.
  - Exatidão: não há tipo decimal nativo. O texto seria convertido para centavos
    inteiros e a conta e a formatação seriam feitas à mão.
  - Término: process.exitCode = 1.
  - Testes: node --test, que já vem no Node.
  - Contra: context.source só existe a partir do Node 21. Em versão anterior a
    leitura falha sem erro e precisaria de uma checagem explícita. Também é mais
    código de dinheiro escrito à mão.

  Recomendação: A. Tem zero dependência, o README roda sem nenhum ajuste e o
  Decimal resolve a exatidão sem código próprio. Se você domina Kotlin e prefere
  ela (o FAQ diz "a stack que você domina"), B também atende. O custo é o
  README exigir JDK.

  Qual stack você escolhe? Depois da sua resposta eu escrevo o plan.md e
  preencho o CLAUDE.md.

✻ Sautéed for 55s · done 3:26 PM

❯ Vai ser via terminal a execução ou via endpoint já ?                          

⏺ A execução é pelo terminal. Não vai ter endpoint.

  - O DESAFIO.md fixa a interface como uma CLI: <seu-comando> calcular --input 
    despesas.json --output resultado.json.
  - A spec segue a mesma linha. O §4 define essa chamada e o término com sucesso
    ou falha (AMB-028) pensando em processo de terminal.
  - O §3 deixa de fora qualquer interface além do arquivo de entrada.

  Por isso nenhuma das três opções precisa de servidor web, e um endpoint
  ficaria fora do escopo. Se no futuro alguém quiser expor como API, a
  arquitetura do plan facilita: o núcleo de regras fica separado do I/O, e daria
  para trocar a CLI por um endpoint sem mexer nas regras. Mas isso não entra
  agora.

  Qual stack você escolhe: A (Python), B (Kotlin) ou C (Node)?

✻ Crunched for 4s · done 3:30 PM

❯ Python é o mais simples para isso, apesar de eu não gostar de python. Go tbm  
  é otimo para fazer scripts não ? porém depende do avaliador ter go instalado  
  na maquina e eu tbm não tenho aqui.                                           

⏺ Go seria uma boa escolha técnica:
  - Número como escrito: json.Decoder com UseNumber() entrega json.Number, que
    guarda o texto do literal ("33.330").
  - Exatidão: math/big.Rat é exato. Também daria para usar centavos em inteiro.
  - Testes: go test já vem com a linguagem e não precisa de dependência.
  - Binário: dá para gerar um executável que roda sem Go instalado.

  O binário não resolve o problema, por dois motivos. Primeiro, o avaliador
  precisa rodar os testes (critério 5: "testes passando"), e isso exige Go
  instalado. Segundo, você precisaria commitar um binário para cada sistema
  operacional. Somando a isso que você não tem Go aqui e o FAQ desaconselha
  aprender ferramenta nova em dois dias, Go perde.

  Python tem a vantagem prática: o python3 já vem no macOS e na maioria dos
  Linux, e com a biblioteca padrão não há nada para instalar, nem para você nem
  para o avaliador. O código fica pequeno e quase todo nas regras, que estão na
  spec.

  Fechamos em Python 3.10+, só biblioteca padrão, testes com unittest? Com o seu
  ok eu escrevo o plan.md.

✻ Brewed for 6s · done 3:31 PM

❯ daria para usar docker pra salvar uma imagem sem depender de instalar go ? Só 
  com docker na maquina funciona ?                                              

⏺ Sim. Com um Dockerfile em dois estágios, a máquina só precisa do Docker: o
  primeiro estágio usa a imagem oficial do Go para compilar e rodar os testes, e
  o segundo gera uma imagem pequena só com o binário. Mas isso traz custos que
  pesam no critério 5 ("roda pelo README sem intervenção"):

  - A CLI fica indireta. O comando passa a ser docker run --rm -v "$PWD:/dados" 
    reembolso calcular --input /dados/despesas.json --output 
    /dados/resultado.json. O avaliador precisa montar o volume e acertar os
    caminhos dentro do container. É o tipo de ajuste em que a pessoa erra.
  - Código de término (AMB-028). O docker run repassa o código, então isso
    funciona. Mas os casos 52 e 53 do §7 (entrada inexistente, saída sem lugar
    para gravar) passam a depender de caminho dentro do container. "Caminho não
    gravável" vira também uma questão de permissão do volume.
  - Testes. Rodariam com docker build --target test . ou docker run … go test 
    ./.... Funciona, mas cada execução fica mais lenta.
  - Pré-requisitos. O avaliador precisa ter o Docker instalado e rodando, o que
    é menos garantido que ter o python3. Na primeira vez, ainda baixa a imagem
    do Go (algumas centenas de MB, precisa de rede).
  - Para você. Sem Go local, você não tem editor com tipos nem teste rápido.
    Todo ciclo de teste passa pelo container.

  Funciona, mas troca "instalar Go" por "instalar Docker e acertar volumes", e
  acrescenta uma camada onde algo pode quebrar no avaliador. Com Python a mesma
  CLI roda direto: python3 -m reembolso calcular --input 
  exemplos/despesas-exemplo.json --output resultado.json.

  Minha recomendação continua sendo Python só com a biblioteca padrão. Se mesmo
  assim você preferir Go, dá para oferecer as duas formas de rodar no README: Go
  instalado e, como alternativa, Docker.

  Python (stdlib + unittest) ou Go via Docker?

✻ Cooked for 10s · done 3:33 PM

❯ vamos de python.                                                              

⏺ Antes de escrever o plan, preciso parar num ponto que a spec não cobre (bug de
  spec).

  Linha de comando fora da interface

  A AMB-028 decide três situações: entrada inexistente ou ilegível, saída
  ausente ou não gravável, e o código de término. Ela não diz o que acontece
  quando o comando em si está errado. O caso plausível é rodar calcular --output
  resultado.json sem --input. O mesmo vale para o subcomando faltando ou
  diferente de calcular, e para argumento desconhecido. O plan precisa definir
  esse comportamento, e qualquer escolha que eu faça sozinho seria uma regra
  fora da spec. Há duas leituras:

  (a) Comando sem --input conta como entrada ilegível. Se há --output gravável,
  a saída é gravada com entrada_invalida / "arquivo de entrada ilegível" e o
  sistema termina com sucesso. Comando sem calcular ou com argumento
  desconhecido também segue essa lógica quando há onde gravar.
  - A favor: segue à risca a justificativa da AMB-028 ("a falha fica só para
    quando não existe arquivo para ler").
  - Contra: um erro de quem chamou o sistema vira uma "entrada inválida", e a
    mensagem engana: não houve arquivo ilegível, faltou o argumento.

  (b) Comando fora da interface conta como falha de execução, como o caso 53. O
  sistema mostra o erro e o uso correto no terminal, não grava arquivo e termina
  com falha, mesmo que --output tenha sido passado.
  - A favor: separa erro de chamada de erro nos dados. A AMB-016 e a AMB-028
    tratam dos dados recebidos, e aqui o problema é a chamada. A mensagem diz
    exatamente o que faltou.
  - Contra: passa a existir uma segunda exceção ao "sempre grava".

  Recomendo (b). O §4 diz que o sistema "é acionado com um arquivo de entrada e
  um caminho de saída". Um comando sem isso não chegou a ser uma execução do
  sistema, então mandar o problema para o terminal é mais honesto que gravar um
  "arquivo ilegível" que não existe.

  Qual você escolhe, (a) ou (b)? Com a sua decisão eu registro na spec
  (complemento da AMB-028, com um caso novo no §7) e no DECISIONS.md, faço um
  commit docs(spec): e só então escrevo o plan.

✻ Cogitated for 1m 10s · done 3:34 PM

※ recap: Estamos escrevendo o plan.md do motor de reembolso em Python, mas antes falta uma decisão sua na spec. Diga se um comando sem --input ou sem calcular deve gravar "arquivo ilegível" (a) ou falhar no terminal (b, recomendada).

❯ Vamos usar B, erro de comando é diferente de erro na execuçao da CLI em si.   
  Normalmente quando digitamos errado no terminal aparece as opções de como     
  usar, como no caso do git, quando não reconhece a flag ou falta alguma info.  

⏺ Bash(python3 - <<'EOF'
      p='specs/001-motor-reembolso/spec.md'…)
  ⎿   specs/001-motor-reembolso/spec.md | 15 +++++++++++----
      1 file changed, 11 insertions(+), 4 deletions(-)
  ⎿  Updated specs/001-motor-reembolso/spec.md +11 -4
      1  # Spec — Motor de Cálculo de Reembolso
      2 
      3 -**Versão:** 1.1 · **Status:** pronta para planejamento · **Últim
        -a alteração:** 2026-12-10                                       
      3 +**Versão:** 1.1 · **Status:** pronta para planejamento · **Últim
        +a alteração:** 2026-12-11                                       
      4 
      5  > **Regra de ouro deste arquivo:** ele descreve o QUÊ e o PORQUÊ
         . Nenhuma linha
      6  > aqui pode citar linguagem, biblioteca, classe, função ou estru
         tura de pasta.
     ...
      52  sempre grava o arquivo de saída (AMB-016) e termina com sucesso
           quando a saída
      53  foi gravada, inclusive com entrada inválida. A única exceção: s
          em caminho de
      54  saída, ou com um caminho que não pode ser gravado, não há onde
          gravar; o sistema
      55 -mostra uma mensagem de erro no terminal e termina com falha (AM
         -B-028).                                                        
      55 +mostra uma mensagem de erro no terminal e termina com falha (AM
         +B-028). Um comando                                             
      56 +fora dessa interface (sem `--input`, sem o subcomando `calcular
         +` ou com argumento                                             
      57 +desconhecido) é erro de chamada, não de dados: o sistema mostra
         + no terminal o                                                 
      58 +erro e a forma correta de uso, não grava arquivo e termina com 
         +falha, mesmo que                                               
      59 +`--output` tenha sido informado (AMB-028, complemento).        
      60 
      61  ### 4.1 Entrada
      62 
     ...
      797  **O que não está claro:** a AMB-016 diz que o sistema sempre g
           rava o arquivo de saída, mas não cobre: arquivo de entrada ine
           xistente ou sem permissão de leitura; caminho de saída ausente
            ou que não pode ser gravado; e como o sistema sinaliza o térm
           ino (sucesso ou falha).
      798  **Decisão:** (1) arquivo de entrada inexistente ou que não pod
           e ser lido é tratado como arquivo ilegível: saída `entrada_inv
           alida` com "arquivo de entrada ilegível". (2) Sem caminho de s
           aída, ou com caminho que não pode ser gravado, não há onde gra
           var: é a única exceção ao "sempre grava"; o sistema mostra uma
            mensagem de erro no terminal e termina com falha. (3) Sempre
           que o arquivo de saída é gravado, inclusive com `entrada_inval
           ida`, o sistema termina com sucesso; termina com falha só no c
           aso (2).
      799  **Justificativa:** quem chama o sistema sempre lê o arquivo de
            saída (AMB-016); a falha fica só para quando não existe arqui
           vo para ler.
      796 -**Regra afetada:** RN-001                                     
      800 +**Decisão (complemento — comando fora da interface):** um coma
          +ndo que não segue a interface do §4 — sem `--input`, sem o sub
          +comando `calcular`, com outro subcomando ou com argumento desc
          +onhecido — é erro de chamada, não de dados. O sistema mostra n
          +o terminal o que está errado e a forma correta de uso, não gra
          +va arquivo e termina com falha, mesmo que `--output` tenha sid
          +o informado. Exemplo: `calcular --output resultado.json` (sem 
          +`--input`) → erro no terminal, nenhum arquivo gravado, término
          + com falha. A decisão (1) continua valendo para um `--input` i
          +nformado que aponta para arquivo inexistente ou ilegível.     
      801 +**Justificativa (complemento):** a AMB-016 e esta AMB tratam d
          +os dados recebidos; um comando errado não chegou a ser uma exe
          +cução do sistema. Gravar "arquivo de entrada ilegível" seria u
          +ma mensagem falsa (o arquivo não foi lido, faltou o argumento)
          +. Mostrar o erro e o uso correto é o comportamento esperado de
          + uma ferramenta de terminal.                                  
      802 +**Regra afetada:** RN-001; §4                                 
      803 
      804 
      805  ---
     ...
      864  | 51 | Id repetido e duplicata na mesma despesa | nº 1 `x`, nº
            2 `y`, nº 3 `x`, mesmo conteúdo | nº 2 `duplicata`; nº 3 `id_
           repetido`, `duplicata` ("duplicata de x") | RN-003, RN-006 |
      865  | 52 | Arquivo de entrada inexistente | caminho de entrada que
            não existe | saída `entrada_invalida`: "arquivo de entrada il
           egível"; termina com sucesso | RN-001 |
      866  | 53 | Saída sem onde gravar | sem `--output`, ou caminho não
           gravável | mensagem de erro no terminal; nenhum arquivo; termi
           na com falha | §4 |
      867 +| 54 | Comando fora da interface | `calcular --output resultad
          +o.json` (sem `--input`); ou argumento desconhecido; ou sem `ca
          +lcular` | erro e forma de uso no terminal; nenhum arquivo, mes
          +mo com `--output`; termina com falha | §4 |                   
      868 
      869  ## 8. Ordem de aplicação das regras
      870 
     ...
      892  - [ ] Cada caso da tabela do §7 produz o comportamento esperad
           o descrito nela.
      893  - [ ] Cada regra RN-001 a RN-013 tem ao menos um teste automat
           izado que verifica os números do seu **Aceite**.
      894  - [ ] Para qualquer entrada válida, toda despesa aparece exata
           mente uma vez na saída: num grupo ou em `despesas_recusadas` (
           RN-012).
      888 -- [ ] Para qualquer entrada, o arquivo de saída é sempre grava
          -do: no formato do §4.3 ou, se a entrada for inválida, no do §4
          -.2 (RN-001), e o sistema termina com sucesso; só sem caminho d
          -e saída gravável ele termina com falha, sem arquivo (AMB-028).
     … +4 lines (ctrl+o to expand)

⏺ Agora a entrada no DECISIONS.md.

⏺ Update(specs/001-motor-reembolso/DECISIONS.md)
  ⎿  Added 26 lines
      10 
      11  ---
      12 
      13 +## D-016 — Comando fora da interface é falha de execução (AMB-0
         +28, complemento) · `2026-12-11`                                
      14 +                                                               
      15 +**Gatilho:** escrita do plan (sessão 04): ao definir a leitura 
         +dos argumentos da                                              
      16 +CLI, a AMB-028 não dizia o que fazer com um comando que não seg
         +ue a interface                                                 
      17 +(sem `--input`, sem `calcular`, argumento desconhecido). Qualqu
         +er escolha no                                                  
      18 +plan seria regra fora da spec.                                 
      19 +                                                               
      20 +**O que mudou na spec:** AMB-028 ganha o complemento (de: indef
         +inido → para:                                                  
      21 +erro e forma de uso no terminal, nenhum arquivo gravado, términ
         +o com falha,                                                   
      22 +mesmo com `--output` informado). §4 e §9 atualizados; §7 ganha 
         +o caso 54.                                                     
      23 +                                                               
      24 +**Por quê:** erro de chamada é diferente de erro nos dados; um 
         +comando errado                                                 
      25 +não chegou a ser uma execução do sistema, e o esperado de uma f
         +erramenta de                                                   
      26 +terminal é mostrar o erro e o uso correto. Alternativa descarta
         +da: tratar a                                                   
      27 +falta de `--input` como "arquivo de entrada ilegível" e gravar 
         +a saída (segue o                                               
      28 +"sempre grava", mas a mensagem seria falsa: o arquivo não foi l
         +ido, faltou o                                                  
      29 +argumento).                                                    
      30 +                                                               
      31 +**O que isso invalidou:** nada implementado ainda.             
      32 +                                                               
      33 +**Tasks afetadas:** nenhuma ainda; a task da CLI deve cobrir o 
         +caso 54 do §7.                                                 
      34 +                                                               
      35 +**Custo:** 2 arquivos (spec.md, DECISIONS.md).                 
      36 +                                                               
      37 +---                                                            
      38 +                                                               
      39  ## D-015 — Escopo negativo ampliado (§3) · `2026-12-11`
      40 
      41  **Gatilho:** revisão adversarial da spec v1.0 (sessão 03): o §3
           tinha só dois

⏺ Bash(git add specs/001-motor-reembolso/spec.md
      specs/001-motor-reembolso/DECISIONS.md && git commit -q -m "docs(spec):
      AMB-028 cobre comando fora da interface (caso…)
  ⎿  9d3e6d7 docs(spec): AMB-028 cobre comando fora da interface (caso 54)

⏺ Registrado e commitado (9d3e6d7). Antes de escrever o plan, vou testar uma
  técnica que ele vai usar: ler o texto exato de um valor que não é texto
  (AMB-025).

⏺ Bash(cd /private/tmp/claude-501/-Users-geanbrandao-IdeaProjects-sdd-desafio/60
      4abdbe-b0e9-4623-accf-9352e37f1eb3/scratchpad && cat > poc.py <<'EOF'
      import json, json…)
  ⎿  {'fim': '[ "2026-07-31" ]', 'inicio': '20260701', 'c': 'true', 'x': '{
     "a" : 1}'}
     {'valor': Num(33.330)} ObjetoLido
  ⎿  Shell cwd was reset to /Users/geanbrandao/IdeaProjects/sdd-desafio

⏺ O teste funcionou: o leitor devolve [ "2026-07-31" ] exatamente como está
  escrito no arquivo, e o 33.330 chega como texto. Agora vou escrever o plan.md.

⏺ Write(specs/001-motor-reembolso/plan.md)  ⎿  Added 371 lines, removed 30 lines
      1  # Plano Técnico — Motor de Cálculo de Reembolso
      2 
      3 -**Versão:** 1.0 · **Baseado na spec:** 1.0                      
      3 +**Versão:** 1.0 · **Baseado na spec:** 1.1 (até D-016)          
      4 
      5  > Aqui mora o COMO. Este arquivo pode e deve falar de linguagem,
          biblioteca e
      6  > arquitetura. O que ele **não** pode é introduzir regra de negó
         cio nova — se
     ...
       12 
       13  | Escolha | O quê | Por quê | O que descartei e por quê |
       14  |---|---|---|---|
       15 -| Linguagem | | | |                                           
       16 -| Testes | | | |                                              
       17 -| Parsing/validação | | | |                                   
       18 -| Aritmética monetária | | | |                                
       15 +| Linguagem | Python 3.10+, **só biblioteca padrão** | `python
          +3` já vem no macOS e na maioria dos Linux; sem `pip`, sem venv
          +: o README roda sem ajuste (rubrica, critério 5) | Kotlin/JVM:
          + exige JDK 17+ e rede para baixar dependências na primeira exe
          +cução. Node 22: sem tipo decimal nativo e a leitura do número 
          +como escrito (`context.source`) só existe a partir do Node 21.
          + Go (direto ou via Docker): exige Go ou Docker no avaliador, e
          + Docker obriga a montar volumes para os caminhos de `--input`/
          +`--output` (DT-001) |                                         
       16 +| Testes | `unittest` (biblioteca padrão) | `python3 -m unitte
          +st` sem instalar nada | `pytest`: mais ergonômico, mas é depen
          +dência externa |                                              
       17 +| Parsing/validação | módulo `json` com leitura do número como
          + texto e captura do texto exato de cada valor (DT-002, DT-004)
          +; validação escrita à mão, campo a campo, na ordem da spec | a
          +s mensagens e a ordem dos motivos são definidas pela spec (RN-
          +001, RN-007); uma biblioteca de schema imporia mensagens e ord
          +em próprias | `jsonschema`/`pydantic`: dependência externa, me
          +nsagens próprias, ordem de erros não controlável |            
       18 +| Aritmética monetária | `decimal.Decimal` construído a partir
          + do **texto** do número no arquivo; nunca `float` | exato ao c
          +entavo (AMB-026, complemento): 5.12 + 71.51 + 23.37 == 100.00 
          +| `float`: 5.12 + 71.51 + 23.37 = 100.00000000000001, que é "a
          +cima de R$ 100,00" e recusaria a data do caso 49. Centavos em 
          +`int`: também exato, mas exige converter o texto à mão; o `Dec
          +imal` lê o texto direto (DT-003) |                            
       19 
       20 -<A linha de aritmética monetária não é decoração. Ponto flutua
          -nte em dinheiro é                                             
       21 -a fonte de bug mais previsível deste projeto.>                
       22 -                                                              
       20  ## 2. Arquitetura
       21 
       25 -<Diagrama em blocos ou lista. Quais são as peças, o que cada u
          -ma faz, como                                                  
       26 -conversam. Uma tela, não uma tese.>                           
       22 +```                                                           
       23 +                 ┌──────────────────────── I/O ───────────────
          +──────────┐                                                   
       24 +argv ──► cli ──► leitura ──► [documento lido] ──► motor ──► [r
          +esultado] ──► escrita ──► arquivo                             
       25 +          │  (arquivo → árvore JSON                (núcleo pur
          +o,             (resultado → texto                             
       26 +          │   com números como texto               sem I/O)   
          +                JSON → arquivo)                               
       27 +          │   e texto-fonte dos valores)                      
       28 +          └─► código de término (0 / 1 / 2) e mensagens no ter
          +minal                                                         
       29 +```                                                           
       30 
       31 +Dentro do `motor`, os passos do §8 da spec, um módulo por bloc
          +o:                                                            
       32 +                                                              
       33  ```
       29 -entrada JSON → <...> → <...> → saída JSON                     
       34 +motor.processar(documento)                                    
       35 +  1  validacao_entrada   RN-001          → EntradaInvalida(err
          +o) | entrada válida                                           
       36 +  2–7 recusa_individual  RN-002..RN-007  → avaliação de cada d
          +espesa (motivos em ordem)                                     
       37 +  8–9 calculo            RN-008..RN-010  → grupos (data × cate
          +goria) com situação e valor                                   
       38 +  10 resultado           RN-011, RN-012  → justificativas, tot
          +al, estrutura da saída                                        
       39  ```
       40 
       32 -**Fronteiras:** <o que é núcleo de regra de negócio puro e o q
          -ue é I/O. Onde                                                
       33 -essa linha está desenhada determina o quanto o sistema vai res
          -istir a mudança                                               
       34 -de requisito.>                                                
       41 +| Peça | Responsabilidade | Depende de |                      
       42 +|---|---|---|                                                 
       43 +| `cli` | lê `calcular --input --output`; erro de comando → us
          +o no terminal, código 2 (caso 54); saída não gravável → mensag
          +em, código 1 (caso 53); caso contrário, código 0 | `leitura`, 
          +`motor`, `escrita` |                                          
       44 +| `leitura` | caminho → `DocumentoLido` ou `Ilegivel` (arquivo
          + inexistente, sem leitura, não UTF-8, JSON inválido, raiz não 
          +objeto: RN-001 item 1, AMB-028) | `json` |                    
       45 +| `motor` | orquestra os passos 1–10 na ordem do §8; função pu
          +ra | módulos do núcleo |                                      
       46 +| `validacao_entrada` | RN-001 (tabela, ordem, mensagens) | `p
          +olitica`, `mensagens` |                                       
       47 +| `recusa_individual` | RN-002 a RN-007: formato, id repetido,
          + categoria, período, duplicata, montagem dos motivos | `politi
          +ca`, `mensagens` |                                            
       48 +| `calculo` | RN-008 (nota por data), RN-009 (limite por grupo
          +); RN-010 e RN-013 por ausência (nenhum ajuste por viagem ou d
          +ia da semana) | `politica` |                                  
       49 +| `resultado` | RN-011 (justificativas), RN-012 (total, comple
          +tude), ordenação de grupos | `mensagens`, `formatacao` |      
       50 +| `politica` | limites, limiar de nota, categorias aceitas e s
          +ua ordem (§4) | — |                                           
       51 +| `mensagens` | textos das tabelas da RN-001 e da RN-007 e das
          + justificativas da RN-011 | `formatacao` |                    
       52 +| `formatacao` | `R$ 1.480,00` (AMB-023); texto de valor não-t
          +exto nas mensagens (AMB-025) | — |                            
       53 +| `escrita` | serializa o resultado em JSON UTF-8 com números 
          +exatos (DT-007) | — |                                         
       54 
       55 +**Fronteiras:** o núcleo (`motor` e tudo abaixo dele) não abre
          + arquivo, não lê                                              
       56 +`argv`, não escreve no terminal e não termina o processo. Ele 
          +recebe uma árvore                                             
       57 +já lida e devolve uma estrutura de resultado. Todo I/O fica em
          + `cli`,                                                       
       58 +`leitura` e `escrita`. Uma mudança de regra de negócio mexe só
          + no núcleo e nos                                              
       59 +seus testes. Uma mudança de interface (por exemplo, trocar a C
          +LI por um                                                     
       60 +endpoint) mexe só nas bordas.                                 
       61 +                                                              
       62 +**Estrutura de pastas:**                                      
       63 +                                                              
       64 +```                                                           
       65 +reembolso/                                                    
       66 +  __main__.py            # python3 -m reembolso → cli.main()  
       67 +  cli.py  leitura.py  escrita.py                         # I/O
       68 +  motor.py  validacao_entrada.py  recusa_individual.py   # núc
          +leo                                                           
       69 +  calculo.py  resultado.py  politica.py  mensagens.py  formata
          +cao.py                                                        
       70 +  modelo.py              # estruturas do §3                   
       71 +tests/                                                        
       72 +  test_rn001_entrada_inteira.py … test_rn013_dia_da_semana.py 
          +  # um arquivo por RN                                         
       73 +  test_casos_borda.py     # um teste por caso do §7           
       74 +  test_exemplo.py         # saída do §4.3                     
       75 +  test_cli.py             # processo real: códigos de término,
          + casos 52–54                                                  
       76 +  test_invariantes.py     # §9: completude, limites, determini
          +smo                                                           
       77 +  test_rastreabilidade.py # toda RN e todo caso do §7 têm test
          +e (DT-011)                                                    
       78 +  fixtures/               # entradas e saídas esperadas em JSO
          +N                                                             
       79 +```                                                           
       80 +                                                              
       81  ## 3. Modelo de dados
       82 
       38 -<Estruturas internas. Como uma despesa é representada, como um
          - resultado de                                                 
       39 -avaliação é representado, o que carrega a justificativa.>     
       83 +Estruturas em `modelo.py`, como `dataclass(frozen=True)`, exce
          +to as duas da                                                 
       84 +leitura, que precisam ser `dict`/valor simples.               
       85 
       86 +**Da leitura (fronteira de I/O):**                            
       87 +                                                              
       88 +| Estrutura | Campos | Para quê |                             
       89 +|---|---|---|                                                 
       90 +| `NumeroLido` | `literal: str` (texto exato do arquivo, ex. `
          +"33.330"`, `"-45.00"`, `"4.5e1"`) | casas decimais contadas no
          + texto (AMB-026), expoente detectado no texto (AMB-026, compl.
          + 2), quantia exata por `Decimal(literal)` |                   
       91 +| `ObjetoLido(dict)` | o `dict` normal + `fontes: dict[str, st
          +r]` (texto exato de cada valor no arquivo) | mensagens que cit
          +am um valor não-texto "como está no arquivo" (AMB-025), ex. `[
          + "2026-07-31" ]` |                                            
       92 +| `Ilegivel` | — | RN-001 item 1 |                            
       93 +                                                              
       94 +**Do núcleo:**                                                
       95 +                                                              
       96 +| Estrutura | Campos principais |                             
       97 +|---|---|                                                     
       98 +| `Motivo` | `codigo: str`, `mensagem: str` (tabela da RN-007)
          + |                                                            
       99 +| `DespesaValida` | `posicao: int`, `id: str` (como veio), `id
          +_comparacao: str` (minúsculas, sem brancos nas pontas: AMB-022
          +), `data: date`, `data_texto: str`, `categoria: str` (normaliz
          +ada), `descricao: str`, `fornecedor: str`, `valor: Decimal`, `
          +valor_literal: str`, `tem_nota_fiscal: bool` |                
      100 +| `AvaliacaoDespesa` | `posicao: int`, `id_saida: str \| None`
          + (nulo quando ausente ou inválido), `motivos: list[Motivo]`, `
          +despesa: DespesaValida \| None`. Recusada ⇔ `motivos` não vazi
          +o |                                                           
      101 +| `Grupo` | `data`, `categoria`, `despesas: list[DespesaValida
          +]`, `valor_informado: Decimal`, `limite: Decimal`, `valor_reem
          +bolsavel: Decimal`, `situacao: "integral" \| "parcial" \| "rec
          +usado"`, `justificativa: str` |                               
      102 +| `EntradaInvalida` | `erro: str` → saída do §4.2 |           
      103 +| `Processado` | `colaborador`, `periodo` (cópias como vieram)
          +, `grupos: list[Grupo]`, `recusadas: list[AvaliacaoDespesa]`, 
          +`total_reembolsavel: Decimal` → saída do §4.3 |               
      104 +                                                              
      105 +A justificativa é um campo do `Grupo` e os motivos são campos 
          +da                                                            
      106 +`AvaliacaoDespesa`. Toda decisão carrega o próprio porquê até 
          +a saída. Na                                                   
      107 +saída, o `valor` de cada despesa é escrito a partir de `valor_
          +literal` ("como                                               
      108 +veio", §4.3). Os campos calculados (`valor_informado`, `limite
          +`,                                                            
      109 +`valor_reembolsavel`, `total_reembolsavel`) são escritos com d
          +uas casas.                                                    
      110 +                                                              
      111  ## 4. Como a política é representada
      112 
       43 -<Os limites vivem onde? Constantes no código, arquivo de confi
          -guração, tabela?                                              
       44 -Esta decisão é a que mais barato ou mais caro vai custar se a 
          -política mudar.>                                              
      113 +Os números da política ficam num único módulo, `politica.py`: 
      114 
      115 +```python                                                     
      116 +LIMITE_DIARIO = {                      # RN-009; a ordem do di
          +ct é a ordem dos grupos na saída (§4.3)                       
      117 +    "alimentacao":       Decimal("60.00"),                    
      118 +    "transporte_urbano": Decimal("80.00"),                    
      119 +    "hospedagem":        Decimal("250.00"),                   
      120 +}                                                             
      121 +CATEGORIAS_ACEITAS = tuple(LIMITE_DIARIO)   # RN-004          
      122 +LIMIAR_NOTA_FISCAL = Decimal("100.00")      # RN-008: exige no
          +ta quando soma da data > limiar                               
      123 +```                                                           
      124 +                                                              
      125 +A ampliação de 50% em viagem (RN-010) **não** é representada: 
          +não há constante,                                             
      126 +parâmetro nem ramo de código para ela. O teste da RN-010 garan
          +te essa                                                       
      127 +ausência. Os textos das mensagens ficam em `mensagens.py`, cop
          +iados das tabelas                                             
      128 +da spec (RN-001, RN-007, RN-011). Cada texto vive num único lu
          +gar.                                                          
      129 +                                                              
      130 +Por que constantes em código e não arquivo de configuração: ve
          +r DT-006.                                                     
      131 +                                                              
      132  ## 5. Decisões técnicas
      133 
       48 -### DT-001 — <decisão>                                        
      134 +### DT-001 — Python 3.10+ só com biblioteca padrão            
      135 
       50 -**Contexto:** <o que forçou a escolha>                        
       51 -**Decisão:** <o que foi decidido>                             
       52 -**Alternativa descartada:** <e por quê>                       
       53 -**Consequência:** <o que isso torna fácil e o que torna difíci
          -l>                                                            
      136 +**Contexto:** o README precisa rodar sem ajuste manual (rubric
          +a, critério 5). O                                             
      137 +avaliador roda o sistema e os testes na máquina dele.         
      138 +**Decisão:** Python 3.10+, sem nenhuma dependência externa.   
      139 +**Alternativa descartada:** Kotlin/JVM, porque exige JDK e red
          +e no primeiro                                                 
      140 +build. Node 22, porque não tem decimal nativo e a leitura do t
          +exto do número                                                
      141 +depende do Node 21+. Go, porque exige Go instalado; via Docker
          +, troca isso por                                              
      142 +exigir Docker e montar volumes para `--input`/`--output`, uma 
          +camada a mais                                                 
      143 +para falhar no avaliador.                                     
      144 +**Consequência:** zero instalação. Por outro lado, a tipagem é
          + dinâmica e erro                                              
      145 +de tipo só aparece em teste, o que se compensa com testes por 
          +regra e anotações                                             
      146 +de tipo.                                                      
      147 
       55 -### DT-002 — ...                                              
      148 +### DT-002 — Número lido como o texto escrito no arquivo      
      149 
      150 +**Contexto:** a AMB-026 conta casas decimais "como estão escri
          +tas", inclusive                                               
      151 +`33.330`, e recusa expoente (`4.5e1`). A leitura padrão conver
          +te para `float`                                               
      152 +e perde as duas coisas.                                       
      153 +**Decisão:** `json` com `parse_float=NumeroLido` e `parse_int=
          +NumeroLido`. O                                                
      154 +módulo entrega a essas funções o texto exato do literal (verif
          +icado:                                                        
      155 +`'33.330'`, `'4.5e1'`, `'-45.00'`, `'89'`). Regras aplicadas s
          +obre                                                          
      156 +`literal`:                                                    
      157 +- expoente: `e` ou `E` no texto → `tipo_invalido`;            
      158 +- casas: dígitos depois do `.` no texto; mais de 2 → `valor_ca
          +sas_decimais`;                                                
      159 +- quantia: `Decimal(literal)`; `< 0` → `valor_negativo`, `== 0
          +` → `valor_zero`.                                             
      160 +                                                              
      161 +`parse_constant` rejeita `NaN`/`Infinity`, que não são JSON vá
          +lido (RFC 8259):                                              
      162 +o arquivo é ilegível (RN-001 item 1).                         
      163 +**Alternativa descartada:** `parse_float=Decimal`. O `Decimal`
          + guarda o zero à                                              
      164 +direita, mas reescreve a notação (`4.5e1` vira `4.5E+1`) e núm
          +eros sem ponto                                                
      165 +continuariam `int`. O texto bruto é mais simples e completo.  
      166 +**Consequência:** toda checagem de número fica sobre o texto, 
          +sem ambiguidade.                                              
      167 +Como nenhum número da entrada vira `int`/`float`, `True`/`Fals
          +e` nunca se                                                   
      168 +confundem com número (em Python, `bool` é subclasse de `int`).
          + Os tipos são                                                 
      169 +testados com `type(v) is bool` e `isinstance(v, NumeroLido)`. 
      170 +                                                              
      171 +### DT-003 — `Decimal` para todo valor monetário              
      172 +                                                              
      173 +**Contexto:** "valores e somas são exatos ao centavo" (AMB-026
          +, complemento). As                                            
      174 +fronteiras de R$ 100,00 (RN-008) e do limite (RN-009) quebram 
          +com conta                                                     
      175 +aproximada (caso 49).                                         
      176 +**Decisão:** todo valor monetário do núcleo é `Decimal`, const
          +ruído do                                                      
      177 +`literal` ou das constantes de `politica.py` (escritas como te
          +xto). Comparações                                             
      178 +por valor (`45 == 45.00` em `Decimal`), o que atende à duplica
          +ta "como quantia"                                             
      179 +(RN-006). Nenhum arredondamento é feito: as entradas têm no má
          +ximo duas casas e                                             
      180 +somas e `min` não criam casas novas.                          
      181 +**Alternativa descartada:** centavos em `int`, igualmente exat
          +o, mas exige                                                  
      182 +converter texto em centavos à mão e voltar para formatar. `flo
          +at` é proibido                                                
      183 +neste projeto.                                                
      184 +**Consequência:** o caso 49 passa por construção. A conversão 
          +para número de                                                
      185 +saída é feita só na `escrita` (DT-007).                       
      186 +                                                              
      187 +### DT-004 — Texto exato de valores não-texto nas mensagens (A
          +MB-025)                                                       
      188 +                                                              
      189 +**Contexto:** "data de fim inválida: <valor>" cita um valor nã
          +o-texto "escrito                                              
      190 +como está no arquivo". Depois de lido, `["2026-07-31"]` é uma 
          +lista e o                                                     
      191 +espaçamento original se perde.                                
      192 +**Decisão:** um decodificador `json.JSONDecoder` com `parse_ob
          +ject` próprio.                                                
      193 +Ele envolve a leitura de cada valor de um objeto, guarda o tre
          +cho do arquivo                                                
      194 +entre o início e o fim do valor e devolve `ObjetoLido` com `fo
          +ntes[chave]`.                                                 
      195 +Usa o leitor em Python puro do módulo (`json.scanner.py_make_s
          +canner`), o                                                   
      196 +único que aceita `parse_object` próprio. Verificado: `"fim": [
          + "2026-07-31" ]`                                              
      197 +→ `fontes["fim"] == '[ "2026-07-31" ]'`.                      
      198 +**Alternativa descartada:** (a) reescrever o valor com `json.d
          +umps` compacto,                                               
      199 +mais simples, mas que diverge do arquivo quando há espaços ent
          +re os elementos e                                             
      200 +contraria "como está no arquivo"; (b) escrever um leitor de JS
          +ON próprio, que                                               
      201 +seria mais código e mais risco do que envolver o do módulo.   
      202 +**Consequência:** a mensagem cita o texto exato. O leitor em P
          +ython puro é mais                                             
      203 +lento que o em C, sem efeito no tamanho de entrada deste siste
          +ma. Depende de                                                
      204 +uma função não documentada do módulo `json` (risco no §7, cobe
          +rto por teste).                                               
      205 +                                                              
      206 +### DT-005 — Núcleo puro, I/O nas bordas, passos do §8 explíci
          +tos                                                           
      207 +                                                              
      208 +**Contexto:** a mudança de requisito do dia 2 (rubrica, critér
          +io 3) deve entrar                                             
      209 +com diff cirúrgico.                                           
      210 +**Decisão:** o `motor.processar(documento) -> EntradaInvalida 
          +| Processado`                                                 
      211 +chama os passos do §8 em sequência, um módulo por bloco de reg
          +ras (tabela do                                                
      212 +§2). Os motivos de recusa são acumulados por passo, então a or
          +dem exigida pela                                              
      213 +RN-007 sai da própria ordem dos passos. Uma checagem que depen
          +de de campo                                                   
      214 +inválido não é feita (RN-007): cada passo recebe só os campos 
          +válidos da                                                    
      215 +despesa.                                                      
      216 +**Alternativa descartada:** um script único lendo, calculando 
          +e escrevendo.                                                 
      217 +Menos arquivos, mas a regra fica misturada com I/O e o teste d
          +e regra passa a                                               
      218 +precisar de arquivo e processo.                               
      219 +**Consequência:** cada RN pode ser testada chamando o núcleo c
          +om uma entrada                                                
      220 +em texto, sem disco. Uma regra nova vira um passo novo ou uma 
          +mudança num passo                                             
      221 +só.                                                           
      222 +                                                              
      223 +### DT-006 — Política em constantes num único módulo          
      224 +                                                              
      225 +**Contexto:** onde vivem os limites (60 / 80 / 250), o limiar 
          +(100) e as                                                    
      226 +categorias.                                                   
      227 +**Decisão:** constantes em `politica.py` (§4 deste plano), com
          + `Decimal` a                                                  
      228 +partir de texto.                                              
      229 +**Alternativa descartada:** arquivo de configuração (JSON) lid
          +o na execução. A                                              
      230 +política faz parte da spec: mudar um limite é mudança de spec,
          + com entrada no                                               
      231 +DECISIONS.md e testes novos, não ajuste de operação. Um arquiv
          +o externo criaria                                             
      232 +mais um ponto de leitura, validação e falha, e um limite poder
          +ia mudar sem                                                  
      233 +passar pela spec.                                             
      234 +**Consequência:** mudar um número da política é mudar uma linh
          +a e os testes que                                             
      235 +citam aquele número. Uma regra com estrutura nova (ex.: limite
          + por viagem) é                                                
      236 +código novo, como deve ser.                                   
      237 +                                                              
      238 +### DT-007 — Serializador de saída próprio                    
      239 +                                                              
      240 +**Contexto:** o `json.dumps` não escreve `Decimal`. Converter 
          +para `float`                                                  
      241 +reintroduz a conta aproximada e perde os zeros (`60.0`). Conve
          +rter para texto                                               
      242 +muda o tipo do campo (o §4.3 exige número).                   
      243 +**Decisão:** `escrita.py` tem um serializador pequeno para os 
          +tipos que a saída                                             
      244 +usa (`dict`, `list`, `str`, `bool`, `None`, `int`, `Decimal`, 
          +`NumeroLido`).                                                
      245 +Textos são escritos com `json.dumps(s, ensure_ascii=False)`. `
          +Decimal` vira                                                 
      246 +número com duas casas (`60.00`), e `NumeroLido` vira o próprio
          + `literal` (o                                                 
      247 +`valor` "como veio"). Arquivo em UTF-8, com indentação de 2 es
          +paços e chaves na                                             
      248 +ordem das tabelas do §4.                                      
      249 +**Alternativa descartada:** subclasse de `float` com `repr` pr
          +óprio, que não                                                
      250 +funciona porque o codificador em C ignora o `repr` da subclass
          +e. Trocar                                                     
      251 +marcadores no texto depois de serializar é frágil.            
      252 +**Consequência:** a saída é exata e determinística (§9), com o
          +s acentos das                                                 
      253 +mensagens legíveis no arquivo.                                
      254 +                                                              
      255 +### DT-008 — Formatação `R$` própria, sem `locale`            
      256 +                                                              
      257 +**Contexto:** AMB-023: `R$ 1.480,00`.                         
      258 +**Decisão:** função em `formatacao.py` que formata o `Decimal`
          + com duas casas e                                             
      259 +separador de milhar (`f"{v:,.2f}"`) e troca `,`↔`.`.          
      260 +**Alternativa descartada:** módulo `locale` com `pt_BR`, porqu
          +e depende de o                                                
      261 +locale estar instalado na máquina do avaliador, o que não é ga
          +rantido.                                                      
      262 +**Consequência:** a mesma saída em qualquer máquina.          
      263 +                                                              
      264 +### DT-009 — Datas validadas por padrão ASCII + calendário    
      265 +                                                              
      266 +**Contexto:** "data real AAAA-MM-DD" (RN-001, RN-002). O `date
          +.fromisoformat`                                               
      267 +do Python 3.11+ aceita outros formatos (`20260701`, `2026-W27-
          +1`), e `\d` em                                                
      268 +expressão regular aceita dígitos não ASCII.                   
      269 +**Decisão:** texto que casa por inteiro com `[0-9]{4}-[0-9]{2}
          +-[0-9]{2}` e                                                  
      270 +que forma uma data com `date(ano, mes, dia)` (que recusa `2026
          +-02-30`).                                                     
      271 +Competência: `[0-9]{4}-(0[1-9]|1[0-2])`.                      
      272 +**Alternativa descartada:** `date.fromisoformat`, que aceita f
          +ormatos que a                                                 
      273 +spec recusa e muda conforme a versão do Python.               
      274 +**Consequência:** o formato aceito é o da spec, igual em qualq
          +uer versão.                                                   
      275 +                                                              
      276 +### DT-010 — Linha de comando com `argparse` restrito         
      277 +                                                              
      278 +**Contexto:** §4 e AMB-028: comando fora da interface → uso no
          + terminal, nenhum                                             
      279 +arquivo, falha (caso 54). Saída não gravável → falha (caso 53)
          +.                                                             
      280 +**Decisão:** `argparse` com o subcomando `calcular` obrigatóri
          +o e `--input`,                                                
      281 +`--output` obrigatórios, `allow_abbrev=False` (`--inp` não val
          +e) e                                                          
      282 +`add_help=False` (a interface do §4 não tem `--help`; o uso já
          + aparece em todo                                              
      283 +erro de comando). Códigos de término: `0` quando a saída foi g
          +ravada (inclusive                                             
      284 +`entrada_invalida`), `1` quando a saída não pôde ser gravada, 
          +`2` quando o                                                  
      285 +comando está fora da interface (padrão do `argparse` e de ferr
          +amentas como o                                                
      286 +`git`). O `--input` é lido antes de abrir o `--output`, mas a 
          +saída é gravada                                               
      287 +uma única vez, no fim.                                        
      288 +**Alternativa descartada:** ler `sys.argv` à mão, o que dá mai
          +s código e                                                    
      289 +mensagens de uso piores.                                      
      290 +**Consequência:** os dois tipos de falha da spec ficam disting
          +uíveis pelo                                                   
      291 +código, e a mensagem de uso é a padrão de terminal.           
      292 +                                                              
      293 +### DT-011 — `unittest` com nomes rastreáveis e teste de rastr
          +eabilidade                                                    
      294 +                                                              
      295 +**Contexto:** rubrica, critério 2: dá para ir de qualquer regr
          +a ao teste e                                                  
      296 +vice-versa.                                                   
      297 +**Decisão:** nomes de teste começam pelo ID da spec (§6 deste 
          +plano). Um teste,                                             
      298 +`test_rastreabilidade.py`, lê o `spec.md`, extrai os IDs `RN-N
          +NN` do §5 e os                                                
      299 +números dos casos do §7, e falha se algum não tiver teste com 
          +o nome                                                        
      300 +correspondente.                                               
      301 +**Alternativa descartada:** `pytest` com marcadores, que daria
          + mais recursos                                                
      302 +mas é dependência externa. Rastreabilidade só por convenção ta
          +mbém foi                                                      
      303 +descartada, porque não avisa quando a spec ganha um caso sem t
          +este.                                                         
      304 +**Consequência:** quando a spec mudar (envelope do dia 2), o t
          +este de                                                       
      305 +rastreabilidade aponta o que falta testar antes de qualquer có
          +digo.                                                         
      306 +                                                              
      307 +### DT-012 — Algoritmo de duplicata e id repetido (RN-003, RN-
          +006, AMB-027)                                                 
      308 +                                                              
      309 +**Contexto:** a RN-006 compara só despesas de id diferente; a 
          +AMB-027 recusa                                                
      310 +as "demais" de um conjunto citando a primeira. O plano precisa
          + de um algoritmo                                              
      311 +que satisfaça ao mesmo tempo os casos 28 e 51 do §7.          
      312 +**Decisão:**                                                  
      313 +- RN-003: percorre as despesas na ordem. Para cada `id` texto 
          +não vazio,                                                    
      314 +  calcula `id_comparacao`. Se essa chave já apareceu, adiciona
          + `id_repetido`                                                
      315 +  citando o `id` da primeira, como veio.                      
      316 +- RN-006: entre as despesas sem erro de formato, a chave de co
          +nteúdo é                                                      
      317 +  `(data, categoria normalizada, descricao, fornecedor, valor 
          +Decimal,                                                      
      318 +  tem_nota_fiscal)`. A despesa recebe `duplicata de <id da pri
          +meira do                                                      
      319 +  conjunto>` quando alguma despesa **anterior** com a mesma ch
          +ave tem                                                       
      320 +  `id_comparacao` diferente do dela.                          
      321 +- Caso 28 (`x`, `x`, mesmo conteúdo): a segunda só tem anterio
          +r com o mesmo id,                                             
      322 +  então recebe `id_repetido` e não `duplicata`.               
      323 +- Caso 51 (`x`, `y`, `x`): a nº 2 tem anterior `x` ≠ `y`, entã
          +o recebe                                                      
      324 +  `duplicata de x`. A nº 3 tem anterior `y` ≠ `x`, então receb
          +e `id_repetido`                                               
      325 +  e `duplicata de x`.                                         
      326 +                                                              
      327 +**Alternativa descartada:** marcar como duplicata toda despesa
          + do conjunto que                                              
      328 +não é a primeira. Isso contradiz o caso 28.                   
      329 +**Consequência:** esta é a leitura literal das duas frases da 
          +RN-006 ("só entre                                             
      330 +id diferente" e "cita a primeira"), sem regra nova. Os casos 2
          +8, 29, 34 e 51 a                                              
      331 +fixam em teste.                                               
      332 +                                                              
      333  ## 6. Estratégia de testes
      334 
       59 -- **Nível:** <unitário, integração, ponta a ponta — e a propor
          -ção entre eles>                                               
       60 -- **Cada `RN-NNN` da spec tem teste?** <como você garante isso
          ->                                                             
       61 -- **Casos de borda da seção 7 da spec:** <cobertos como>      
       62 -- **Nomenclatura:** <como o nome do teste remete ao requisito 
          -— isso é o que                                                
       63 -  fecha a rastreabilidade na correção>                        
      335 +- **Nível:**                                                  
      336 +  - **Unitário sobre o núcleo (~85%):** cada teste monta uma e
          +ntrada em texto                                               
      337 +    JSON (para passar pela leitura real dos números) e chama  
      338 +    `motor.processar`, sem disco.                             
      339 +  - **Ponta a ponta (~15%):** em `test_cli.py` e `test_exemplo
          +.py`, roda                                                    
      340 +    `python3 -m reembolso calcular …` como processo real, em p
          +asta temporária,                                              
      341 +    e confere arquivo e código de término.                    
      342 +- **Comando:** `python3 -m unittest` (descobre `tests/`).     
      343 +- **Cada `RN-NNN` da spec tem teste?** Sim. Um arquivo por RN,
          + com um teste por                                             
      344 +  item do **Aceite** da RN. O `test_rastreabilidade.py` (DT-01
          +1) falha se                                                   
      345 +  faltar teste para alguma RN ou caso do §7.                  
      346 +- **Casos de borda da seção 7 da spec:** `test_casos_borda.py`
          + tem um teste                                                 
      347 +  por linha do §7, nomeado com o número do caso, que confere o
          + "Comportamento                                               
      348 +  esperado" da tabela. Os casos de linha de comando (52, 53, 5
          +4) ficam em                                                   
      349 +  `test_cli.py` com o mesmo padrão de nome. Quando um caso rep
          +ete um item de                                                
      350 +  Aceite de RN, o teste existe nos dois lugares, de propósito:
          + um rastreia a                                                
      351 +  regra, o outro rastreia o caso.                             
      352 +- **Critérios do §9:**                                        
      353 +  - `test_exemplo.py` compara a saída do exemplo com a do §4.3
          +, valor a valor                                               
      354 +    (números lidos como `Decimal`).                           
      355 +  - `test_invariantes.py` roda todas as entradas de `fixtures/
          +` e verifica que                                              
      356 +    toda despesa aparece uma vez, que o `valor_reembolsavel` f
          +ica entre 0 e o                                               
      357 +    limite e que duas execuções dão bytes iguais.             
      358 +- **Nomenclatura:** `test_<id da spec>_<o que verifica>`, com 
          +IDs em minúsculas                                             
      359 +  e sem hífen.                                                
      360 
      361 +  | Origem na spec | Arquivo | Exemplo de nome |              
      362 +  |---|---|---|                                               
      363 +  | RN-001 … RN-013, Aceite | `test_rnNNN_<tema>.py` | `test_r
          +n008_soma_100_01_sem_nota_recusa_data` |                      
      364 +  | §7, caso N | `test_casos_borda.py` / `test_cli.py` | `test
          +_caso49_soma_exata_100_nao_exige_nota` |                      
      365 +  | §4.3 (exemplo) | `test_exemplo.py` | `test_exemplo_saida_i
          +gual_secao_4_3` |                                             
      366 +  | §9 | `test_invariantes.py` | `test_criterio9_toda_despesa_
          +aparece_uma_vez` |                                            
      367 +                                                              
      368 +  Busca nos dois sentidos: `grep -rn "rn008\|caso49" tests/` l
          +eva da spec ao                                                
      369 +  teste, e o prefixo do nome leva do teste à spec.            
      370 +                                                              
      371 +**Mapa RN → teste** (um teste por item de Aceite):            
      372 +                                                              
      373 +| RN | Arquivo | Itens de Aceite cobertos |                   
      374 +|---|---|---|                                                 
      375 +| RN-001 | `test_rn001_entrada_inteira.py` | 14 (período, orde
          +m da tabela, nulo, brancos, arquivo inexistente, data/competên
          +cia não-texto) |                                              
      376 +| RN-002 | `test_rn002_formato_despesa.py` | 14 (negativo, cas
          +as, 33.330, expoente, vários motivos em ordem, nulo, brancos, 
          +id ausente) |                                                 
      377 +| RN-003 | `test_rn003_id_repetido.py` | 3 |                  
      378 +| RN-004 | `test_rn004_categoria.py` | 5 |                    
      379 +| RN-005 | `test_rn005_periodo.py` | 3 |                      
      380 +| RN-006 | `test_rn006_duplicatas.py` | 7 |                   
      381 +| RN-007 | `test_rn007_recusa_individual.py` | 3 + ordem compl
          +eta dos motivos e mensagens da tabela |                       
      382 +| RN-008 | `test_rn008_nota_fiscal.py` | 6 |                  
      383 +| RN-009 | `test_rn009_limite_diario.py` | 5 |                
      384 +| RN-010 | `test_rn010_sem_ampliacao_viagem.py` | 1 + ausência
          + de qualquer ampliação em `politica.py` |                     
      385 +| RN-011 | `test_rn011_justificativa.py` | 2 + as três frases 
          +de justificativa |                                            
      386 +| RN-012 | `test_rn012_total_completude.py` | 1 (exemplo: 472.
          +10, 14 despesas, 9 + 5) |                                     
      387 +| RN-013 | `test_rn013_dia_da_semana.py` | 1 |                
      388 +                                                              
      389 +**Mapa §7 → teste:** casos 1–51 em `test_casos_borda.py` como 
      390 +`test_casoNN_<resumo>` (ex.: `test_caso01_nota_em_exatamente_1
          +00`,                                                          
      391 +`test_caso48_zero_a_direita_terceira_casa`,                   
      392 +`test_caso51_id_repetido_e_duplicata`). Casos 52–54 em `test_c
          +li.py`                                                        
      393 +(`test_caso52_entrada_inexistente_grava_ilegivel_sucesso`,    
      394 +`test_caso53_saida_nao_gravavel_falha_sem_arquivo`,           
      395 +`test_caso54_comando_fora_da_interface_mostra_uso_falha`).    
      396 +                                                              
      397 +**Testes técnicos do plano** (não são regra de negócio; prefix
          +o `test_dt`):                                                 
      398 +`test_dt002_numero_lido_como_texto`, `test_dt004_fonte_exata_d
          +e_valor`,                                                     
      399 +`test_dt007_saida_sem_float`, `test_dt009_data_rejeita_formato
          +s_iso_alternativos`.                                          
      400 +                                                              
      401  ## 7. Riscos
      402 
      403  | Risco | Probabilidade | O que faço se acontecer |
      404  |---|---|---|
       69 -| | | |                                                       
      405 +| `json.scanner.py_make_scanner` (não documentado) muda numa v
          +ersão futura do Python (DT-004) | baixa | `test_dt004_fonte_ex
          +ata_de_valor` falha primeiro; substituir por um leitor próprio
          + de JSON só para capturar trechos, sem mudar o núcleo |       
      406 +| Máquina do avaliador com Python < 3.10 | baixa | README decl
          +ara a versão; o código evita recursos posteriores a 3.10; `__m
          +ain__` checa a versão e termina com mensagem clara |          
      407 +| `float` entrar por descuido (ex.: `json.loads` padrão num te
          +ste, `Decimal(0.1)`) | média | `test_dt007_saida_sem_float` e 
          +o caso 49; regra de convenção no CLAUDE.md: nunca `float` em d
          +inheiro |                                                     
      408 +| `bool` aceito como número ou número como `bool` | média | DT
          +-002 tira `int`/`float` da árvore; testes `tem_nota_fiscal: 1`
          + → `tipo_invalido` e `valor: true` → `tipo_invalido` |        
      409 +| Mensagem com texto ligeiramente diferente da tabela da spec 
          +| média | textos só em `mensagens.py`; testes comparam a mensa
          +gem inteira, copiada da spec |                                
      410 +| Mudança de requisito do dia 2 tocar várias regras | média | 
          +entra pela spec → `test_rastreabilidade` aponta os testes falt
          +antes → muda só o passo afetado (DT-005) |                    

⏺ Vou conferir três afirmações técnicas que coloquei no plan.

⏺ Bash(python3 -I -c '
      from decimal import Decimal as D; import json…)
  ⎿  Error: Exit code 1
       File "<string>", line 4
         print(f"{D(\"12345.67\"):,.2f}", D("45")==D("45.00"), 
     hash(D("45"))==hash(D("45.00")))
                     ^
     SyntaxError: unexpected character after line continuation character

⏺ Bash(cat > /private/tmp/claude-501/-Users-geanbrandao-IdeaProjects-sdd-desafio
      /604abdbe-b0e9-4623-accf-9352e37f1eb3/scratchpad/v.py <<'EOF'
      from decimal import Decim…)
  ⎿  100.00000000000001 True
     12,345.67 True True
     [60.0]
     2026-07-01

⏺ As quatro afirmações conferem. Agora o CLAUDE.md.

⏺ Bash(python3 - <<'EOF'
      p='CLAUDE.md'…)
  ⎿  # CLAUDE.md

     > Este arquivo é lido pelo Claude Code no início de toda sessão. É ond
     … +13 lines (ctrl+o to expand)
  ⎿  Updated CLAUDE.md +27 -7
      51 
      52  ## Stack e comandos
      53 
      54 -- Linguagem: `<...>`                                           
      55 -- Rodar: `<comando>`                                           
      56 -- Testes: `<comando>`                                          
      57 -- Lint/format: `<comando>`                                     
      54 +- Linguagem: Python 3.10+, **só biblioteca padrão** (sem pip, s
         +em venv). Por quê: `plan.md` DT-001.                           
      55 +- Rodar: `python3 -m reembolso calcular --input exemplos/despes
         +as-exemplo.json --output resultado.json`                       
      56 +- Testes: `python3 -m unittest`                                
      57 +- Lint/format: sem ferramenta externa (evita dependência); PEP 
         +8 por convenção, anotações de tipo em tudo.                    
      58 
      59  ## Convenções de código
      60 
      61 -- `<nomenclatura, estrutura de pastas, tratamento de erro, o qu
         -e for relevante>`                                              
      62 -- Valores monetários: `<como são representados — decimal, centa
         -vos em inteiro, etc.>`                                         
      61 +- Estrutura: `reembolso/` (código) e `tests/` (testes), conform
         +e `plan.md` §2.                                                
      62 +  Núcleo de regras (`motor` e abaixo) é puro: não abre arquivo,
         + não lê `argv`,                                                
      63 +  não escreve no terminal, não chama `sys.exit`. I/O só em `cli
         +`, `leitura`, `escrita`.                                       
      64 +- Limites e categorias da política só em `reembolso/politica.py
         +`; textos de                                                   
      65 +  mensagens só em `reembolso/mensagens.py`, copiados da spec. N
         +unca repetir um                                                
      66 +  número ou uma mensagem da política em outro lugar.           
      67 +- Comentários e docstrings citam o ID da spec (`# RN-008`, `AMB
         +-026`), não                                                    
      68 +  reexplicam a regra.                                          
      69 +- Testes: `test_<id da spec>_<o que verifica>` (ex.: `test_rn00
         +8_...`,                                                        
      70 +  `test_caso49_...`); um teste por item de Aceite e por caso do
         + §7. Ver `plan.md` §6.                                         
      71 +- Erro de entrada não é exceção: vira `EntradaInvalida` ou `Mot
         +ivo` (spec RN-001, RN-007).                                    
      72 +  Exceção só para falha de I/O, tratada na `cli` (códigos 0/1/2
         +, `plan.md` DT-010).                                           
      73 +- Tipos: `bool` testado com `type(v) is bool`; número da entrad
         +a é sempre `NumeroLido`.                                       
      74 +- Valores monetários: `decimal.Decimal`, criado a partir do **t
         +exto** do número                                               
      75 +  no arquivo (`NumeroLido.literal`) ou de constante escrita com
         +o texto                                                        
      76 +  (`Decimal("60.00")`). **Nunca `float`** em dinheiro, nem `Dec
         +imal(<float>)`.                                                
      77 +  Sem arredondamento no núcleo. Saída com duas casas, escrita p
         +elo serializador                                               
      78 +  próprio (`plan.md` DT-007). Formato `R$ 1.480,00` só nas mens
         +agens, sem `locale`.                                           
      79 
      80  ## Fora de escopo
      81 
      66 -- `<o que este projeto explicitamente não faz — evita que o age
         -nte invente feature>`                                          
      82 +- Tudo o que está no §3 da spec (`specs/001-motor-reembolso/spe
         +c.md`). Não                                                    
      83 +  implementar nada dali, nem "de bônus".                       
     … +3 lines (ctrl+o to expand)

⏺ Bash(python3 - <<'EOF'
      p='CLAUDE.md'…)
  ⎿  c4c1d45 docs(plan): preenche CLAUDE.md com stack, comandos, convenções
      e fora de escopo
     6c10cb6 docs(plan): escreve plan.md (Python stdlib, núcleo puro, Decim
     … +4 lines (ctrl+o to expand)
  ⎿  Updated CLAUDE.md +2 -3
      1  # CLAUDE.md
      2 
      3  > Este arquivo é lido pelo Claude Code no início de toda sessão.
          É onde moram as
      4 -> convenções que você não quer repetir em todo prompt.          
      5 -> Substitua os `<...>` e apague o que não usar. Mantenha curto —
        - CLAUDE.md longo                                                
      6 -> é CLAUDE.md ignorado.                                         
      4 +> convenções que você não quer repetir em todo prompt. Mantenha 
        +curto — CLAUDE.md                                               
      5 +> longo é CLAUDE.md ignorado.                                   
      6 
      7  ## O projeto
      8 

⏺ O plan.md está escrito, o CLAUDE.md preenchido e tudo commitado. Nenhum código
  foi escrito.

  Commits

  ┌─────────┬────────────────────────────────────────────────────────────────┐
  │  Hash   │                             Commit                             │
  ├─────────┼────────────────────────────────────────────────────────────────┤
  │ 9d3e6d7 │ docs(spec): AMB-028 cobre comando fora da interface: sua       │
  │         │ decisão (b), D-016 no DECISIONS.md e caso 54 no §7             │
  ├─────────┼────────────────────────────────────────────────────────────────┤
  │ 6c10cb6 │ docs(plan): plan.md                                            │
  ├─────────┼────────────────────────────────────────────────────────────────┤
  │ c4c1d45 │ docs(plan): CLAUDE.md com stack, comandos, convenções,         │
  │         │ dinheiro e fora de escopo (aponta para o §3 da spec)           │
  └─────────┴────────────────────────────────────────────────────────────────┘

  O que está no plan

  - Stack: Python 3.10+ só com biblioteca padrão, testes com unittest. Para
    rodar: python3 -m reembolso calcular --input … --output …. Para testar:
    python3 -m unittest.
  - Arquitetura: o núcleo de regras não faz I/O e segue os passos do §8, um
    módulo por bloco. A leitura do arquivo, a escrita da saída e a CLI ficam nas
    bordas.
  - Política: limites, limiar de nota e categorias ficam só em politica.py. A
    ampliação por viagem não aparece em lugar nenhum do código, e um teste
    confere essa ausência.
  - Testes: cada teste começa pelo ID da spec, como test_rn008_… ou
    test_caso49_…. Há um teste por item de Aceite de cada RN e um por caso do §7
    (1 a 54). Um test_rastreabilidade lê a spec e falha se alguma RN ou caso
    ficar sem teste. Isso ajuda no envelope do dia 2.

  Testei aqui as afirmações técnicas do plan:
  - o json entrega o número como foi escrito ('33.330', '4.5e1');
  - dá para recuperar o trecho exato de [ "2026-07-31" ] para a mensagem da
    AMB-025;
  - 5.12 + 71.51 + 23.37 dá 100.00000000000001 em ponto flutuante e exatamente
    100.00 em Decimal;
  - o date.fromisoformat aceita 20260701, por isso ficou descartado.

  Vale você revisar a DT-012. Ela é o algoritmo de duplicata com id repetido.
  Não cria regra nova: é a leitura literal das duas frases da RN-006, escolhida
  para passar ao mesmo tempo nos casos 28 e 51. Mesmo assim, é a parte do plan
  mais próxima de interpretação. Se você ler a RN-006 de outro jeito, isso é
  questão de spec.

  Para fechar a sessão

  1. /export docs/sessions/04-plan.md
  2. git add docs/sessions/04-plan.md && git commit -m "docs(sessions): exporta 
     sessão 04 — plan"

  O próximo passo é o tasks.md.

✻ Sautéed for 3m 26s · done 3:54 PM

※ recap: O objetivo desta sessão era escrever o plan.md em Python, e ele está pronto e commitado, junto com o CLAUDE.md e a decisão sobre comando fora da interface na spec. Falta você rodar /export docs/sessions/04-plan.md e fazer o commit docs(sessions).