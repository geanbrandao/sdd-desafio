▗ ▗   ▖ ▖  Claude Code v2.1.326
           Opus 5.5 · Claude Pro
 ▘▘   ▝▝   ~/IdeaProjects/sdd-desafio


❯ /clear                                                                        

❯ Leia CLAUDE.md, specs/001-motor-reembolso/spec.md (1.2), DECISIONS.md (D-017  
  a                                                                             
    D-032), plan.md e tasks.md, e exemplos/envelope/. Não leia docs/sessions/   
  nem                                                                           
    docs/ORQUESTRACAO.md. Não escreva código de produção.                       
                                                                                
    Objetivo: levar a spec 1.2 para o plan e criar as tasks da Fase 5.          
                                                                                
  1. Atualize o plan (versão nova, "baseado na spec 1.2"): o que muda em        
     arquitetura, modelo de dados, representação da política (o DT-006 cai),    
     leitura dos arquivos de política e câmbio, conversão e arredondamento, CLI 
  e                                                                             
     testes. Toda DT nova ou alterada traz a alternativa descartada. O plan não 
  cria                                                                          
     regra: se faltar uma, pare e me diga.                                      
  2. Liste os testes existentes que contradizem a spec 1.2, cada um com a       
  entrada D                                                                     
     que o invalidou. Hoje a suíte tem 2 falhas esperadas (test_exemplo e       
     test_rastreabilidade); diga também quais testes passam mas testam regra    
  antiga.                                                                       
  3. Crie as tasks da Fase 5 a partir de T-024, no formato das demais, sem      
  renumerar                                                                     
     nem desmarcar as antigas: cada task com "Atende" (RN, AMB, casos, D-NNN) e 
     "Aceite". Teste antigo que muda entra na task da regra que muda. Atualize  
  a                                                                             
     matriz de Cobertura.                                                       
  4. Proponha como a suíte fica a partir da primeira task da Fase 5 (IDs novos  
  em                                                                            
     PENDENTES, o test_exemplo até o código chegar) e quando volta a ficar      
  verde.                                                                        
     Decisão minha.                                                             
  5. Commits docs(plan) e docs(tasks). Me lembre do /export                     
     docs/sessions/12-envelope-plan-tasks.md e do commit docs(sessions).        

⏺ Vou começar lendo os arquivos indicados.

⏺ Bash(ls -R specs exemplos reembolso tests | head -80 && wc -l CLAUDE.md
      DECISIONS.md specs/001-motor-reembolso/*.md && git log --oneline | head
      -30)
  ⎿  Error: Exit code 1
     exemplos:
     despesas-exemplo.json
     envelope

     exemplos/envelope:
     00-ENVELOPE-LACRADO.md
     cambio.json
     despesas-envelope-cc-desconhecido.json
     despesas-envelope.json
     … +78 lines (ctrl+o to expand)

  Searched for 1 pattern, read 4 files (ctrl+o to expand)

⏺ Estou lendo o código e os testes atuais para mapear o que a spec 1.2 invalida.
  Em seguida, escrevo o plan.

  Read 1 file, listed 1 directory (ctrl+o to expand)

⏺ Bash(/usr/bin/python3 -m unittest 2>&1 | tail -40; find
      ~/Library/Caches/com.apple.python -path "*sdd-desafio*" -name "*.pyc"
      2>/dev/null | head -2)
  ⎿      self.assertEqual(sem_teste, [], "sem teste e fora de PENDENTES")
     AssertionError: Lists differ: ['RN-014', 'RN-015', 'caso 55', 'caso 56
     ',[248 chars] 79'] != []
     … +39 lines (ctrl+o to expand)

  Searched for 2 patterns, read 2 files (ctrl+o to expand)

⏺ Bash(grep -rn "moeda\|ignorad\|extra\|cargo" tests/*.py | head; sed -n
      200,239p tests/test_rn001_entrada_inteira.py; cat tests/test_leitura.py |
      head -41; cat reembo…)
  ⎿  tests/test_cli.py:55:                                       "--output"
     , str(saida), "--extra"],
     tests/test_rn001_entrada_inteira.py:215:        # §4.1: campo fora da
     … +106 lines (ctrl+o to expand)

⏺ Li o código e os testes; agora confiro na memória como você prefere tratar
  casos de borda antes de decidir se algo vira pergunta.

⏺ Bash(cd /Users/geanbrandao/.claude/projects/-Users-geanbrandao-IdeaProjects-sd
      d-desafio/memory/ && cat nao-extrapolar-casos.md uma-pergunta-por-vez.md
      comando-commit…)
  ⎿  ---
     name: nao-extrapolar-casos
     description: "Em revisão de spec, não perseguir casos de borda cada ve
     … +42 lines (ctrl+o to expand)
  ⎿  Shell cwd was reset to /Users/geanbrandao/IdeaProjects/sdd-desafio

⏺ API Error: Connection lost while your computer was asleep

❯ tente de novo                                                                 

⏺ Retomando: vou escrever o plan 1.2 agora.

⏺ Bash(git status --short && sed -n 1,60p tests/test_casos_borda.py | head -30
      && ls README* && grep -n "politica\|calcular" README.md | head)
  ⎿  """§7 da spec — um teste por caso de borda (casos 1 a 51)."""

     import unittest
     … +30 lines (ctrl+o to expand)

⏺ Agora escrevo o plan 1.2.

⏺ Write(specs/001-motor-reembolso/plan.md)
  ⎿  Added 388 lines, removed 172 lines
       1  # Plano Técnico — Motor de Cálculo de Reembolso
       2 
       3 -**Versão:** 1.1 · **Baseado na spec:** 1.1 (até D-016)         
       3 +**Versão:** 1.2 · **Baseado na spec:** 1.2 (até D-032)         
       4 
       5  > Aqui mora o COMO. Este arquivo pode e deve falar de linguagem
          , biblioteca e
       6  > arquitetura. O que ele **não** pode é introduzir regra de neg
          ócio nova — se
       7  > apareceu uma, ela pertence à `spec.md`.
       8 
       9 +**O que mudou da 1.1 para a 1.2** (envelope v4, D-017 a D-032):
         + a política e as                                               
      10 +taxas de câmbio passam a ser lidas de arquivo (§4, DT-013, DT-0
         +14, DT-015); o                                                 
      11 +DT-006 cai; entram a tabela do colaborador (RN-014), a conversã
         +o de moeda                                                     
      12 +(RN-015, DT-016) e o único arredondamento do núcleo (DT-003); a
         + CLI ganha                                                     
      13 +`--politica`/`--cambio` e um novo caso de falha (DT-010); a saí
         +da ganha                                                       
      14 +`tabela`, `origem_limite` e os campos de moeda (DT-007); a rast
         +reabilidade                                                    
      15 +ganha a substituição de teste (DT-011). Alteradas: DT-003, DT-0
         +05, DT-007,                                                    
      16 +DT-010, DT-011, DT-012. Novas: DT-013 a DT-016.                
      17 +                                                               
      18  ---
      19 
      20  ## 1. Stack
     ...
      23  |---|---|---|---|
      24  | Linguagem | Python 3.9+, **só biblioteca padrão** | `python3`
           já vem no macOS (`/usr/bin/python3`, 3.9.6) e na maioria dos L
          inux; sem `pip`, sem venv: o README roda sem ajuste (rubrica, c
          ritério 5) | Kotlin/JVM: exige JDK 17+ e rede para baixar depen
          dências na primeira execução. Node 22: sem tipo decimal nativo
          e a leitura do número como escrito (`context.source`) só existe
           a partir do Node 21. Go (direto ou via Docker): exige Go ou Do
          cker no avaliador, e Docker obriga a montar volumes para os cam
          inhos de `--input`/`--output` (DT-001) |
      25  | Testes | `unittest` (biblioteca padrão) | `python3 -m unittes
          t` sem instalar nada | `pytest`: mais ergonômico, mas é dependê
          ncia externa |
      17 -| Parsing/validação | módulo `json` com leitura do número como 
         -texto e captura do texto exato de cada valor (DT-002, DT-004); 
         -validação escrita à mão, campo a campo, na ordem da spec | as m
         -ensagens e a ordem dos motivos são definidas pela spec (RN-001,
         - RN-007); uma biblioteca de schema imporia mensagens e ordem pr
         -óprias | `jsonschema`/`pydantic`: dependência externa, mensagen
         -s próprias, ordem de erros não controlável |                   
      18 -| Aritmética monetária | `decimal.Decimal` construído a partir 
         -do **texto** do número no arquivo; nunca `float` | exato ao cen
         -tavo (AMB-026, complemento): 5.12 + 71.51 + 23.37 == 100.00 | `
         -float`: 5.12 + 71.51 + 23.37 = 100.00000000000001, que é "acima
         - de R$ 100,00" e recusaria a data do caso 49. Centavos em `int`
         -: também exato, mas exige converter o texto à mão; o `Decimal` 
         -lê o texto direto (DT-003) |                                   
      26 +| Parsing/validação | módulo `json` com leitura do número como 
         +texto e captura do texto exato de cada valor (DT-002, DT-004), 
         +**para os três arquivos** (entrada, política, câmbio: DT-014); 
         +validação escrita à mão, campo a campo, na ordem da spec | as m
         +ensagens e a ordem dos motivos são definidas pela spec (RN-001,
         + RN-007); a forma da política e do câmbio é a do §4.4; uma bibl
         +ioteca de schema imporia mensagens e ordem próprias | `jsonsche
         +ma`/`pydantic`: dependência externa, mensagens próprias, ordem 
         +de erros não controlável |                                     
      27 +| Aritmética monetária | `decimal.Decimal` construído a partir 
         +do **texto** do número no arquivo; nunca `float`; um único `qua
         +ntize` meio-para-cima, na conversão de moeda (DT-003) | exato a
         +o centavo (AMB-026, complemento): 5.12 + 71.51 + 23.37 == 100.0
         +0; o único arredondamento é o da AMB-036 | `float`: 5.12 + 71.5
         +1 + 23.37 = 100.00000000000001, que é "acima de R$ 100,00" e re
         +cusaria a data do caso 49. Centavos em `int`: também exato, mas
         + exige converter o texto à mão e arredondar o produto à mão (DT
         +-003) |                                                        
      28 
      29  ## 2. Arquitetura
      30 
      31  ```
      23 -                 ┌──────────────────────── I/O ────────────────
         -─────────┐                                                     
      24 -argv ──► cli ──► leitura ──► [documento lido] ──► motor ──► [re
         -sultado] ──► escrita ──► arquivo                               
      25 -          │  (arquivo → árvore JSON                (núcleo puro
         -,             (resultado → texto                               
      26 -          │   com números como texto               sem I/O)    
         -               JSON → arquivo)                                 
      27 -          │   e texto-fonte dos valores)                       
      32 +                 ┌───────────────────────────── I/O ───────────
         +───────────────────┐                                           
      33 +argv ──► cli ──► leitura(política) ─► politica.validar ─┐      
      34 +          │      leitura(câmbio)   ─► cambio.validar   ─┤ probl
         +ema → terminal, código 1                                       
      35 +          │      leitura(entrada) ──► [documento lido] ─┴► moto
         +r ──► [resultado] ──► escrita ──► arquivo                      
      36 +          │                                              (núcle
         +o puro, recebe                                                 
      37 +          │                                               Polit
         +ica e Cambio prontos)                                          
      38            └─► código de término (0 / 1 / 2) e mensagens no term
          inal
      39  ```
      40 
      41 +A política e o câmbio são lidos e validados **antes** da entrad
         +a (§8, passo 0;                                                
      42 +AMB-030). O núcleo nunca lê arquivo: recebe `Politica` e `Cambi
         +o` já                                                          
      43 +validados, como recebe o documento já lido.                    
      44 +                                                               
      45  Dentro do `motor`, os passos do §8 da spec, um módulo por bloco
          :
      46 
      47  ```
      34 -motor.processar(documento)                                     
      35 -  1  validacao_entrada   RN-001          → EntradaInvalida(erro
         -) | entrada válida                                             
      36 -  2–7 recusa_individual  RN-002..RN-007  → avaliação de cada de
         -spesa (motivos em ordem)                                       
      48 +motor.processar(documento, politica, cambio)                   
      49 +  1   validacao_entrada  RN-001          → EntradaInvalida(erro
         +) | entrada válida                                             
      50 +      politica           RN-014          → TabelaColaborador do
         + centro de custo                                               
      51 +  2–7 recusa_individual  RN-002..RN-007, RN-015 (cotação) → ava
         +liação de cada despesa                                         
      52    8–9 calculo            RN-008..RN-010  → grupos (data × categ
          oria) com situação e valor
      38 -  10 resultado           RN-011, RN-012  → justificativas, tota
         -l, estrutura da saída                                          
      53 +  10  resultado          RN-011, RN-012  → justificativas, tota
         +l, estrutura da saída                                          
      54  ```
      55 
      56  | Peça | Responsabilidade | Depende de |
      57  |---|---|---|
      43 -| `cli` | lê `calcular --input --output`; erro de comando → uso
         - no terminal, código 2 (caso 54); saída não gravável → mensagem
         -, código 1 (caso 53); caso contrário, código 0 | `leitura`, `mo
         -tor`, `escrita` |                                              
      44 -| `leitura` | caminho → `DocumentoLido` ou `Ilegivel` (arquivo 
         -inexistente, sem leitura, não UTF-8, JSON inválido, raiz não ob
         -jeto: RN-001 item 1, AMB-028) | `json` |                       
      58 +| `cli` | lê `calcular --input --output [--politica] [--cambio]
         +`; caminhos padrão (DT-015); política ou câmbio com problema → 
         +mensagem, código 1 (casos 56–58); erro de comando → uso, código
         + 2 (caso 54); saída não gravável → mensagem, código 1 (caso 53)
         +; caso contrário, código 0 | `leitura`, `politica`, `cambio`, `
         +motor`, `escrita` |                                            
      59 +| `leitura` | caminho → `ObjetoLido` ou `Ilegivel` (arquivo ine
         +xistente, sem leitura, não UTF-8, JSON inválido, raiz não objet
         +o). Serve aos três arquivos (DT-014) | `json` |                
      60 +| `numeros` | **novo.** Regras de número sobre `NumeroLido` com
         +uns aos três arquivos: expoente, casas como escritas, quantia `
         +Decimal` (AMB-026, §4.4) | — |                                 
      61 +| `politica` | **reescrito.** `validar(documento) → Politica \|
         + ProblemaArquivo` (§4.4); `tabela_do_colaborador(politica, cent
         +ro_custo) → TabelaColaborador` (RN-014, AMB-031, AMB-033, AMB-0
         +39) | `numeros`, `mensagens` |                                 
      62 +| `cambio` | **novo.** `validar(documento) → Cambio \| Problema
         +Arquivo` (§4.4); `taxa_vigente(cambio, moeda, data)` (AMB-035, 
         +DT-016); `em_reais(valor, taxa)` (AMB-036) | `numeros`, `mensag
         +ens` |                                                         
      63  | `motor` | orquestra os passos 1–10 na ordem do §8; função pur
          a | módulos do núcleo |
      46 -| `validacao_entrada` | RN-001 (tabela, ordem, mensagens) | `po
         -litica`, `mensagens` |                                         
      47 -| `recusa_individual` | RN-002 a RN-007: formato, id repetido, 
         -categoria, período, duplicata, montagem dos motivos | `politica
         -`, `mensagens` |                                               
      48 -| `calculo` | RN-008 (nota por data), RN-009 (limite por grupo)
         -; RN-010 e RN-013 por ausência (nenhum ajuste por viagem ou dia
         - da semana) | `politica` |                                     
      49 -| `resultado` | RN-011 (justificativas), RN-012 (total, complet
         -ude), ordenação de grupos | `mensagens`, `formatacao` |        
      50 -| `politica` | limites, limiar de nota, categorias aceitas e su
         -a ordem (§4) | — |                                             
      51 -| `mensagens` | textos das tabelas da RN-001 e da RN-007 e das 
         -justificativas da RN-011 | `formatacao` |                      
      64 +| `validacao_entrada` | RN-001 (tabela, ordem, mensagens) | `me
         +nsagens` |                                                     
      65 +| `recusa_individual` | RN-002 a RN-007 e a cotação da RN-015: 
         +formato (com `moeda`), id repetido, categoria contra a tabela d
         +o colaborador, período, cotação, duplicata, montagem dos motivo
         +s | `politica`, `cambio`, `numeros`, `mensagens` |             
      66 +| `calculo` | RN-008 (nota por data, limiar da política, valore
         +s em reais), RN-009 (limite da tabela do colaborador); RN-010 e
         + RN-013 por ausência | — (recebe a `TabelaColaborador`) |      
      67 +| `resultado` | RN-011 (justificativas), RN-012 (total, complet
         +ude), ordenação de grupos pela ordem da tabela do colaborador, 
         +`tabela` | `mensagens`, `formatacao` |                         
      68 +| `mensagens` | textos das tabelas da RN-001 e da RN-007, das j
         +ustificativas da RN-011 e das falhas de execução (saída, políti
         +ca, câmbio) | `formatacao` |                                   
      69  | `formatacao` | `R$ 1.480,00` (AMB-023); texto de valor não-te
          xto nas mensagens (AMB-025) | — |
      70  | `escrita` | serializa o resultado em JSON UTF-8 com números e
          xatos (DT-007) | — |
      71 
      55 -**Fronteiras:** o núcleo (`motor` e tudo abaixo dele) não abre 
         -arquivo, não lê                                                
      56 -`argv`, não escreve no terminal e não termina o processo. Ele r
         -ecebe uma árvore                                               
      57 -já lida e devolve uma estrutura de resultado. Todo I/O fica em 
         -`cli`,                                                         
      58 -`leitura` e `escrita`. Uma mudança de regra de negócio mexe só 
         -no núcleo e nos                                                
      59 -seus testes. Uma mudança de interface (por exemplo, trocar a CL
         -I por um                                                       
      60 -endpoint) mexe só nas bordas.                                  
      72 +**Fronteiras:** o núcleo (`motor` e tudo abaixo dele, inclusive
         + `politica`,                                                   
      73 +`cambio` e `numeros`) não abre arquivo, não lê `argv`, não escr
         +eve no terminal                                                
      74 +e não termina o processo. Ele recebe árvores já lidas e devolve
         + estruturas.                                                   
      75 +Todo I/O fica em `cli`, `leitura` e `escrita`. Uma mudança de r
         +egra de negócio                                                
      76 +mexe só no núcleo e nos seus testes. Uma mudança de interface (
         +por exemplo,                                                   
      77 +trocar a CLI por um endpoint) mexe só nas bordas.              
      78 
      79 +**O que a arquitetura absorveu e o que resistiu** (para o relat
         +ório): a leitura                                               
      80 +de número como texto (DT-002) e a fonte exata dos valores (DT-0
         +04) servem sem                                                 
      81 +mudança aos arquivos de política e câmbio; os passos do §8 como
         + módulos                                                       
      82 +(DT-005) receberam a cotação como mais um passo; as bordas de I
         +/O ganharam dois                                               
      83 +arquivos sem tocar o núcleo. Resistiu: a política como constant
         +es (DT-006),                                                   
      84 +que estava espalhada em `calculo`, `recusa_individual`, `result
         +ado` e num teste                                               
      85 +(`test_rn010_politica_sem_ampliacao`); e a assinatura de `motor
         +.processar`, que                                               
      86 +ganha dois parâmetros.                                         
      87 +                                                               
      88  **Estrutura de pastas:**
      89 
      90  ```
     ...
       92    __main__.py            # python3 -m reembolso → cli.main()
       93    cli.py  leitura.py  escrita.py                         # I/O
       94    motor.py  validacao_entrada.py  recusa_individual.py   # núc
           leo
       69 -  calculo.py  resultado.py  politica.py  mensagens.py  formata
          -cao.py                                                        
       95 +  calculo.py  resultado.py  mensagens.py  formatacao.py       
       96 +  politica.py  cambio.py  numeros.py                     # núc
          +leo: arquivos do §4.4                                         
       97    modelo.py              # estruturas do §3
       98  tests/
       72 -  test_rn001_entrada_inteira.py … test_rn013_dia_da_semana.py 
          -  # um arquivo por RN                                         
       99 +  test_rn001_entrada_inteira.py … test_rn015_conversao_moeda.p
          +y   # um arquivo por RN                                       
      100 +  test_politica.py  test_cambio.py   # §4.4 e DT-013/DT-016 (f
          +orma dos arquivos)                                            
      101    test_casos_borda.py     # um teste por caso do §7
       74 -  test_exemplo.py         # saída do §4.3                     
       75 -  test_cli.py             # processo real: códigos de término,
          - casos 52–54                                                  
      102 +  test_exemplo.py         # saídas do §4.3 (três arquivos)    
      103 +  test_cli.py             # processo real: códigos de término,
          + casos 52–58                                                  
      104    test_invariantes.py     # §9: completude, limites, determini
           smo
      105    test_rastreabilidade.py # toda RN e todo caso do §7 têm test
           e (DT-011)
       78 -  fixtures/               # entradas e saídas esperadas em JSO
          -N                                                             
      106 +  fixtures/               # entradas, políticas e câmbios de t
          +este em JSON                                                  
      107  ```
      108 
      109  ## 3. Modelo de dados
      110 
       83 -Estruturas em `modelo.py`, como `dataclass(frozen=True)`, exce
          -to as duas da                                                 
       84 -leitura, que precisam ser `dict`/valor simples.               
      111 +Estruturas em `modelo.py` (as da política e do câmbio em `poli
          +tica.py` e                                                    
      112 +`cambio.py`), como `dataclass(frozen=True)`, exceto as da leit
          +ura, que                                                      
      113 +precisam ser `dict`/valor simples.                            
      114 
      115  **Da leitura (fronteira de I/O):**
      116 
      117  | Estrutura | Campos | Para quê |
      118  |---|---|---|
       90 -| `NumeroLido` | `literal: str` (texto exato do arquivo, ex. `
          -"33.330"`, `"-45.00"`, `"4.5e1"`) | casas decimais contadas no
          - texto (AMB-026), expoente detectado no texto (AMB-026, compl.
          - 2), quantia exata por `Decimal(literal)` |                   
      119 +| `NumeroLido` | `literal: str` (texto exato do arquivo, ex. `
          +"33.330"`, `"-45.00"`, `"4.5e1"`, `"5.93"`) | casas decimais c
          +ontadas no texto (AMB-026), expoente detectado no texto (AMB-0
          +26, compl. 2), quantia exata por `Decimal(literal)`; a `taxa` 
          +da saída "como está no arquivo de câmbio" (§4.3) |            
      120  | `ObjetoLido(dict)` | o `dict` normal + `fontes: dict[str, st
           r]` (texto exato de cada valor no arquivo) | mensagens que cit
           am um valor não-texto "como está no arquivo" (AMB-025), ex. `[
            "2026-07-31" ]` |
       92 -| `Ilegivel` | — | RN-001 item 1 |                            
      121 +| `Ilegivel` | — | RN-001 item 1; arquivo de política ou câmbi
          +o ilegível (AMB-030) |                                        
      122 
      123 +**Da política e do câmbio (núcleo, `politica.py` e `cambio.py`
          +):**                                                          
      124 +                                                              
      125 +| Estrutura | Campos principais |                             
      126 +|---|---|                                                     
      127 +| `ProblemaArquivo` | `problema: str` (texto para o terminal: 
          +onde no arquivo e o quê; DT-014) |                            
      128 +| `CategoriaPolitica` | `nome: str` (como no arquivo), `limite
          +: Decimal` |                                                  
      129 +| `TabelaCentroCusto` | `nome: str` (como no arquivo, AMB-039)
          +, `categorias: Dict[str, CategoriaPolitica]` (chave normalizad
          +a, ordem do arquivo) |                                        
      130 +| `Politica` | `padrao: Dict[str, CategoriaPolitica]`, `centro
          +s_custo: Dict[str, TabelaCentroCusto]` (chave normalizada, AMB
          +-031), `limiar_nota_fiscal: Decimal`. **Sem** campo para `acre
          +scimo_em_viagem_percentual`, `vigencia` ou outro campo ignorad
          +o (RN-010, AMB-040) |                                         
      131 +| `LimiteColaborador` | `nome: str` (como no arquivo), `limite
          +: Decimal`, `origem: "centro_custo" \| "padrao"` |            
      132 +| `TabelaColaborador` | `nome: str` (`tabela` da saída), `limi
          +tes: Dict[str, LimiteColaborador]` (chave normalizada; ordem d
          +a RN-004: `padrao` e depois as só do centro de custo; inclui l
          +imite zero), `categorias_da_politica: FrozenSet[str]` (todas, 
          +normalizadas), `limiar_nota_fiscal: Decimal`. Derivados: `reem
          +bolsaveis()` (limite > 0, na ordem) e `aceitas()` (nomes como 
          +no arquivo, para a mensagem da RN-004) |                      
      133 +| `TaxaUsada` | `taxa: Decimal`, `literal: str` (como no arqui
          +vo), `data: date` (`data_taxa`, AMB-035) |                    
      134 +| `Cambio` | `taxas: Dict[str, List[Tuple[date, NumeroLido]]]`
          + (moeda normalizada → datas crescentes; DT-016) |             
      135 +                                                              
      136  **Do núcleo:**
      137 
      138  | Estrutura | Campos principais |
      139  |---|---|
      140  | `Motivo` | `codigo: str`, `mensagem: str` (tabela da RN-007)
            |
       99 -| `DespesaValida` | `posicao: int`, `id: str` (como veio), `id
          -_comparacao: str` (minúsculas, sem brancos nas pontas: AMB-022
          -), `data: date`, `data_texto: str`, `categoria: str` (normaliz
          -ada), `descricao: str`, `fornecedor: str`, `valor: Decimal`, `
          -valor_literal: str`, `tem_nota_fiscal: bool` |                
      100 -| `AvaliacaoDespesa` | `posicao: int`, `id_saida: str \| None`
          - (nulo quando ausente ou inválido), `motivos: list[Motivo]`, `
          -despesa: DespesaValida \| None`. Recusada ⇔ `motivos` não vazi
          -o |                                                           
      101 -| `Grupo` | `data`, `categoria`, `despesas: list[DespesaValida
          -]`, `valor_informado: Decimal`, `limite: Decimal`, `valor_reem
          -bolsavel: Decimal`, `situacao: "integral" \| "parcial" \| "rec
          -usado"`, `justificativa: str` |                               
      141 +| `DespesaValida` | `posicao: int`, `id: str` (como veio), `id
          +_comparacao: str` (AMB-022), `data: date`, `data_texto: str`, 
          +`categoria: str` (normalizada), `descricao: str`, `fornecedor:
          + str`, `valor: Decimal`, `valor_literal: str`, `tem_nota_fisca
          +l: bool`, **`moeda: str`** (normalizada; `BRL` quando ausente,
          + AMB-034), **`taxa: Optional[TaxaUsada]`** (`None` em `BRL` ou
          + sem cotação), **`valor_em_reais: Optional[Decimal]`** (RN-015
          +; `None` só quando sem cotação, e aí a despesa é recusada) |  
      142 +| `AvaliacaoDespesa` | `posicao: int`, `id_saida: Optional[str
          +]`, `motivos: List[Motivo]`, `despesa: Optional[DespesaValida]
          +`. Recusada ⇔ `motivos` não vazio |                           
      143 +| `Grupo` | `data`, `categoria`, `despesas: List[DespesaValida
          +]`, `valor_informado: Decimal` (soma de `valor_em_reais`), `li
          +mite: Decimal`, **`origem_limite: str`**, `valor_reembolsavel:
          + Decimal`, `situacao`, `justificativa: str` |                 
      144  | `EntradaInvalida` | `erro: str` → saída do §4.2 |
      103 -| `Processado` | `colaborador`, `periodo` (cópias como vieram)
          -, `grupos: list[Grupo]`, `recusadas: list[AvaliacaoDespesa]`, 
          -`total_reembolsavel: Decimal` → saída do §4.3 |               
      145 +| `Processado` | `colaborador`, `periodo` (cópias como vieram)
          +, **`tabela: str`**, `grupos: List[Grupo]`, `recusadas: List[A
          +valiacaoDespesa]`, `total_reembolsavel: Decimal` → saída do §4
          +.3 |                                                          
      146 
      147  A justificativa é um campo do `Grupo` e os motivos são campos
           da
      148  `AvaliacaoDespesa`. Toda decisão carrega o próprio porquê até
           a saída. Na
      107 -saída, o `valor` de cada despesa é escrito a partir de `valor_
          -literal` ("como                                               
      108 -veio", §4.3). Os campos calculados (`valor_informado`, `limite
          -`,                                                            
      149 +saída, o `valor` de cada despesa é escrito a partir de `valor_
          +literal` e a                                                  
      150 +`taxa` a partir de `TaxaUsada.literal` ("como veio", §4.3). Os
          + campos                                                       
      151 +calculados (`valor_em_reais`, `valor_informado`, `limite`,    
      152  `valor_reembolsavel`, `total_reembolsavel`) são escritos com d
           uas casas.
      153 
      154  ## 4. Como a política é representada
      155 
      113 -Os números da política ficam num único módulo, `politica.py`: 
      156 +A política **não** está no código (AMB-029, D-017). Ela é lida
          + a cada execução                                              
      157 +do arquivo informado em `--politica` (ou do padrão, DT-015), v
          +alidada pela                                                  
      158 +forma do §4.4 e convertida numa `Politica` imutável (§3, DT-01
          +3). O motor                                                   
      159 +recebe a `Politica` pronta e, depois da RN-001, pede a        
      160 +`TabelaColaborador` do centro de custo (RN-014):              
      161 
      162  ```python
      116 -LIMITE_DIARIO = {                      # RN-009; a ordem do di
          -ct é a ordem dos grupos na saída (§4.3)                       
      117 -    "alimentacao":       Decimal("60.00"),                    
      118 -    "transporte_urbano": Decimal("80.00"),                    
      119 -    "hospedagem":        Decimal("250.00"),                   
      120 -}                                                             
      121 -CATEGORIAS_ACEITAS = tuple(LIMITE_DIARIO)   # RN-004          
      122 -LIMIAR_NOTA_FISCAL = Decimal("100.00")      # RN-008: exige no
          -ta quando soma da data > limiar                               
      163 +def tabela_do_colaborador(politica: Politica, centro_custo: st
          +r) -> TabelaColaborador:                                      
      164 +    # RN-014: centro de custo comparado normalizado (AMB-031, 
          +decisão 2);                                                   
      165 +    # por categoria, o limite do centro de custo, senão o da p
          +adrao (decisão 1);                                            
      166 +    # limite zero fica na tabela, não reembolsável (AMB-033); 
      167 +    # ordem: padrao no arquivo, depois as só do centro de cust
          +o (RN-004).                                                   
      168  ```
      169 
      125 -A ampliação de 50% em viagem (RN-010) **não** é representada: 
          -não há constante,                                             
      126 -parâmetro nem ramo de código para ela. O teste da RN-010 garan
          -te essa                                                       
      127 -ausência. Os textos das mensagens ficam em `mensagens.py`, cop
          -iados das tabelas                                             
      170 +Toda pergunta de regra que antes ia às constantes vai à `Tabel
          +aColaborador`:                                                
      171 +categoria reconhecida e lista de aceitas (RN-004), limite e or
          +igem (RN-009,                                                 
      172 +AMB-039), limiar de nota (RN-008), ordem dos grupos (§4.3).   
      173 +                                                              
      174 +A ampliação de 50% em viagem (RN-010) **não** é representada: 
          +a `Politica` não                                              
      175 +tem campo para `acrescimo_em_viagem_percentual`, e nenhum códi
          +go o lê. O teste                                              
      176 +da RN-010 garante essa ausência. O câmbio segue o mesmo desenh
          +o em `cambio.py`                                              
      177 +(DT-016). Os textos das mensagens ficam em `mensagens.py`, cop
          +iados das tabelas                                             
      178  da spec (RN-001, RN-007, RN-011). Cada texto vive num único lu
           gar.
      179 
      130 -Por que constantes em código e não arquivo de configuração: ve
          -r DT-006.                                                     
      131 -                                                              
      180  ## 5. Decisões técnicas
      181 
      182  ### DT-001 — Python 3.9+ só com biblioteca padrão
     ...
      208 
      209  **Contexto:** a AMB-026 conta casas decimais "como estão escri
           tas", inclusive
      210  `33.330`, e recusa expoente (`4.5e1`). A leitura padrão conver
           te para `float`
      163 -e perde as duas coisas.                                       
      211 +e perde as duas coisas. Desde a 1.2, vale também para a políti
          +ca e o câmbio                                                 
      212 +(§4.4: "os números seguem as definições do §4.1").            
      213  **Decisão:** `json` com `parse_float=NumeroLido` e `parse_int=
           NumeroLido`. O
      214  módulo entrega a essas funções o texto exato do literal (verif
           icado:
      215  `'33.330'`, `'4.5e1'`, `'-45.00'`, `'89'`). Regras aplicadas s
           obre
      167 -`literal`:                                                    
      168 -- expoente: `e` ou `E` no texto → `tipo_invalido`;            
      169 -- casas: dígitos depois do `.` no texto; mais de 2 → `valor_ca
          -sas_decimais`;                                                
      216 +`literal`, em `numeros.py` (comuns aos três arquivos):        
      217 +- expoente: `e` ou `E` no texto → tipo inválido;              
      218 +- casas: dígitos depois do `.` no texto; mais de 2 → `valor_ca
          +sas_decimais`                                                 
      219 +  (entrada) ou arquivo inválido (limite e limiar da política);
      220  - quantia: `Decimal(literal)`; `< 0` → `valor_negativo`, `== 0
           ` → `valor_zero`.
      221 
      222  `parse_constant` rejeita `NaN`/`Infinity`, que não são JSON vá
           lido (RFC 8259):
      173 -o arquivo é ilegível (RN-001 item 1).                         
      223 +o arquivo é ilegível (RN-001 item 1; AMB-030 para política e c
          +âmbio).                                                       
      224  **Alternativa descartada:** `parse_float=Decimal`. O `Decimal`
            guarda o zero à
      225  direita, mas reescreve a notação (`4.5e1` vira `4.5E+1`) e núm
           eros sem ponto
      226  continuariam `int`. O texto bruto é mais simples e completo.
      227  **Consequência:** toda checagem de número fica sobre o texto,
           sem ambiguidade.
      178 -Como nenhum número da entrada vira `int`/`float`, `True`/`Fals
          -e` nunca se                                                   
      179 -confundem com número (em Python, `bool` é subclasse de `int`).
          - Os tipos são                                                 
      180 -testados com `type(v) is bool` e `isinstance(v, NumeroLido)`. 
      228 +Como nenhum número vira `int`/`float`, `True`/`False` nunca se
          + confundem com                                                
      229 +número (em Python, `bool` é subclasse de `int`). Os tipos são 
          +testados com                                                  
      230 +`type(v) is bool` e `isinstance(v, NumeroLido)`. A `taxa` sai 
          +na saída como                                                 
      231 +o seu `literal` (§4.3: "como está no arquivo de câmbio").     
      232 
      182 -### DT-003 — `Decimal` para todo valor monetário              
      233 +### DT-003 — `Decimal` para todo valor monetário; um arredonda
          +mento, na conversão *(alterada na 1.2)*                       
      234 
      235  **Contexto:** "valores e somas são exatos ao centavo" (AMB-026
           , complemento). As
      236  fronteiras de R$ 100,00 (RN-008) e do limite (RN-009) quebram
           com conta
      186 -aproximada (caso 49).                                         
      237 +aproximada (caso 49). Desde a 1.2, o valor convertido é arredo
          +ndado ao                                                      
      238 +centavo, meio centavo para cima, uma vez (AMB-036): 58,265 → 5
          +8,27;                                                         
      239 +85,554 → 85,55.                                               
      240  **Decisão:** todo valor monetário do núcleo é `Decimal`, const
           ruído do
      188 -`literal` ou das constantes de `politica.py` (escritas como te
          -xto). Comparações                                             
      189 -por valor (`45 == 45.00` em `Decimal`), o que atende à duplica
          -ta "como quantia"                                             
      190 -(RN-006). Nenhum arredondamento é feito: as entradas têm no má
          -ximo duas casas e                                             
      191 -somas e `min` não criam casas novas.                          
      192 -**Alternativa descartada:** centavos em `int`, igualmente exat
          -o, mas exige                                                  
      193 -converter texto em centavos à mão e voltar para formatar. `flo
          -at` é proibido                                                
      194 -neste projeto.                                                
      195 -**Consequência:** o caso 49 passa por construção. A conversão 
          -para número de                                                
      196 -saída é feita só na `escrita` (DT-007).                       
      241 +`literal` (da entrada, da política ou do câmbio) ou de constan
          +te escrita como                                               
      242 +texto (`Decimal("0.00")`, `Decimal("0.01")`). Comparações por 
          +valor                                                         
      243 +(`45 == 45.00` em `Decimal`), o que atende à duplicata "como q
          +uantia" (RN-006).                                             
      244 +O único arredondamento é em `cambio.em_reais`:                
      245 +`(valor * taxa).quantize(Decimal("0.01"), rounding=ROUND_HALF_
          +UP)`. Em `BRL`,                                               
      246 +`valor_em_reais` é o próprio `valor` (sem `quantize`). Daí em 
          +diante, somas e                                               
      247 +`min` não criam casas novas.                                  
      248 +**Alternativa descartada:** o arredondamento padrão do context
          +o do `Decimal`                                                
      249 +(`ROUND_HALF_EVEN`, meio para o par), que daria 58,26 no caso 
          +72 e contraria a                                              
      250 +AMB-036. Centavos em `int`: igualmente exato, mas exige conver
          +ter texto em                                                  
      251 +centavos à mão e reimplementar o meio-para-cima. `float` é pro
          +ibido neste                                                   
      252 +projeto.                                                      
      253 +**Consequência:** o caso 49 passa por construção; os casos 72 
          +e 73 fixam o                                                  
      254 +modo de arredondamento. O `quantize` é explícito e local (não 
          +muda o contexto                                               
      255 +global do `Decimal`). A conversão para número de saída é feita
          + só na                                                        
      256 +`escrita` (DT-007). Como a despesa tem valor > 0 (RN-002) e a 
          +taxa é > 0                                                    
      257 +(§4.4), "meio para cima" e `ROUND_HALF_UP` coincidem.         
      258 
      259  ### DT-004 — Texto exato de valores não-texto nas mensagens (A
           MB-025)
      260 
     ...
      275  lento que o em C, sem efeito no tamanho de entrada deste siste
           ma. Depende de
      276  uma função não documentada do módulo `json` (risco no §7, cobe
           rto por teste).
      277 
      217 -### DT-005 — Núcleo puro, I/O nas bordas, passos do §8 explíci
          -tos                                                           
      278 +### DT-005 — Núcleo puro, I/O nas bordas, passos do §8 explíci
          +tos *(alterada na 1.2)*                                       
      279 
      280  **Contexto:** a mudança de requisito do dia 2 (rubrica, critér
           io 3) deve entrar
      220 -com diff cirúrgico.                                           
      221 -**Decisão:** o `motor.processar(documento) -> EntradaInvalida 
          -| Processado`                                                 
      222 -chama os passos do §8 em sequência, um módulo por bloco de reg
          -ras (tabela do                                                
      223 -§2). Os motivos de recusa são acumulados por passo, então a or
          -dem exigida pela                                              
      224 -RN-007 sai da própria ordem dos passos. Uma checagem que depen
          -de de campo                                                   
      225 -inválido não é feita (RN-007): cada passo recebe só os campos 
          -válidos da                                                    
      226 -despesa.                                                      
      281 +com diff cirúrgico. Na 1.2, o núcleo passa a depender de dados
          + que vêm de                                                   
      282 +arquivo (política, câmbio).                                   
      283 +**Decisão:** `motor.processar(documento, politica, cambio) -> 
          +EntradaInvalida |                                             
      284 +Processado` chama os passos do §8 em sequência, um módulo por 
          +bloco de regras                                               
      285 +(tabela do §2). `politica` e `cambio` chegam já validados (pas
          +so 0 do §8 fica                                               
      286 +na `cli`, que é quem lê arquivo). Os motivos de recusa são acu
          +mulados por                                                   
      287 +passo, então a ordem exigida pela RN-007 sai da própria ordem 
          +dos passos; a                                                 
      288 +cotação (RN-015) é um passo entre o período e a duplicata, com
          +o na RN-007. Uma                                              
      289 +checagem que depende de campo inválido não é feita (RN-007): c
          +ada passo recebe                                              
      290 +só os campos válidos da despesa.                              
      291  **Alternativa descartada:** um script único lendo, calculando
           e escrevendo.
      292  Menos arquivos, mas a regra fica misturada com I/O e o teste d
           e regra passa a
      229 -precisar de arquivo e processo.                               
      293 +precisar de arquivo e processo. Na 1.2, também descartado: o m
          +otor receber os                                               
      294 +caminhos e ler a política e o câmbio ele mesmo, que poria I/O 
          +no núcleo e                                                   
      295 +obrigaria todo teste de regra a escrever arquivo.             
      296  **Consequência:** cada RN pode ser testada chamando o núcleo c
           om uma entrada
      231 -em texto, sem disco. Uma regra nova vira um passo novo ou uma 
          -mudança num passo                                             
      297 +em texto, sem disco; os testes de regra usam a `Politica` e o 
          +`Cambio` padrão                                               
      298 +lidos uma vez no `tests/apoio.py`, ou uma política montada em 
          +texto quando o                                                
      299 +Aceite pede outra. Uma regra nova vira um passo novo ou uma mu
          +dança num passo                                               
      300  só.
      301 
      234 -### DT-006 — Política em constantes num único módulo          
      302 +### DT-006 — Política em constantes num único módulo *(cai na 
          +1.2)*                                                         
      303 
      236 -**Contexto:** onde vivem os limites (60 / 80 / 250), o limiar 
          -(100) e as                                                    
      237 -categorias.                                                   
      238 -**Decisão:** constantes em `politica.py` (§4 deste plano), com
          - `Decimal` a                                                  
      239 -partir de texto.                                              
      240 -**Alternativa descartada:** arquivo de configuração (JSON) lid
          -o na execução. A                                              
      241 -política faz parte da spec: mudar um limite é mudança de spec,
          - com entrada no                                               
      242 -DECISIONS.md e testes novos, não ajuste de operação. Um arquiv
          -o externo criaria                                             
      243 -mais um ponto de leitura, validação e falha, e um limite poder
          -ia mudar sem                                                  
      244 -passar pela spec.                                             
      245 -**Consequência:** mudar um número da política é mudar uma linh
          -a e os testes que                                             
      246 -citam aquele número. Uma regra com estrutura nova (ex.: limite
          - por viagem) é                                                
      247 -código novo, como deve ser.                                   
      304 +Substituída pela DT-013 (D-017, AMB-029: "nenhum limite, categ
          +oria ou taxa fica                                             
      305 +escrito no sistema"). O argumento da 1.1 — mudar um limite é m
          +udança de spec —                                              
      306 +deixou de valer: o comunicado v4 diz que a tabela "muda sem av
          +iso" e é mantida                                              
      307 +pelo financeiro. Mantida aqui só como histórico; o código e o 
          +teste que a                                                   
      308 +fixavam (`politica.LIMITE_DIARIO`, `test_rn010_politica_sem_am
          +pliacao`) mudam                                               
      309 +nas tasks T-025 e T-028.                                      
      310 
      249 -### DT-007 — Serializador de saída próprio                    
      311 +### DT-007 — Serializador de saída próprio *(alterada na 1.2)*
      312 
      313  **Contexto:** o `json.dumps` não escreve `Decimal`. Converter
           para `float`
      314  reintroduz a conta aproximada e perde os zeros (`60.0`). Conve
           rter para texto
      253 -muda o tipo do campo (o §4.3 exige número).                   
      315 +muda o tipo do campo (o §4.3 exige número). Na 1.2, a saída ga
          +nha `tabela`,                                                 
      316 +`origem_limite`, `moeda`, `taxa`, `data_taxa` e `valor_em_reai
          +s` (AMB-038,                                                  
      317 +AMB-039), e a `taxa` sai "como está no arquivo de câmbio".    
      318  **Decisão:** `escrita.py` tem um serializador pequeno para os
           tipos que a saída
      319  usa (`dict`, `list`, `str`, `bool`, `None`, `int`, `Decimal`,
           `NumeroLido`).
      320  Textos são escritos com `json.dumps(s, ensure_ascii=False)`. `
           Decimal` vira
      321  número com duas casas (`60.00`), e `NumeroLido` vira o próprio
            `literal` (o
      258 -`valor` "como veio"). Arquivo em UTF-8, com indentação de 2 es
          -paços e chaves na                                             
      259 -ordem das tabelas do §4.                                      
      322 +`valor` e a `taxa` "como vieram"). Arquivo em UTF-8, com inden
          +tação de 2                                                    
      323 +espaços e chaves na ordem das tabelas do §4:                  
      324 +- topo: `status`, `colaborador`, `periodo`, `tabela`, `total_r
          +eembolsavel`,                                                 
      325 +  `grupos`, `despesas_recusadas`;                             
      326 +- grupo: `data`, `categoria`, `despesas`, `valor_informado`, `
          +limite`,                                                      
      327 +  `origem_limite`, `valor_reembolsavel`, `situacao`, `justific
          +ativa`;                                                       
      328 +- despesa do grupo (AMB-038): `id`, `descricao`, `valor`, `moe
          +da`, [`taxa`,                                                 
      329 +  `data_taxa` só se a moeda não é `BRL`], `valor_em_reais`, `t
          +em_nota_fiscal`.                                              
      330 +                                                              
      331  **Alternativa descartada:** subclasse de `float` com `repr` pr
           óprio, que não
      332  funciona porque o codificador em C ignora o `repr` da subclass
           e. Trocar
      262 -marcadores no texto depois de serializar é frágil.            
      333 +marcadores no texto depois de serializar é frágil. Na 1.2, tam
          +bém descartado:                                               
      334 +escrever a `taxa` como `Decimal` com duas casas, que reescreve
          +ria uma taxa com                                              
      335 +mais casas no arquivo e contraria "como está no arquivo de câm
          +bio".                                                         
      336  **Consequência:** a saída é exata e determinística (§9), com o
           s acentos das
      337  mensagens legíveis no arquivo.
      338 
     ...
      343  separador de milhar (`f"{v:,.2f}"`) e troca `,`↔`.`.
      344  **Alternativa descartada:** módulo `locale` com `pt_BR`, porqu
           e depende de o
      345  locale estar instalado na máquina do avaliador, o que não é ga
           rantido.
      273 -**Consequência:** a mesma saída em qualquer máquina.          
      346 +**Consequência:** a mesma saída em qualquer máquina. Com a DT-
          +003, todo valor                                               
      347 +formatado já tem no máximo duas casas: a formatação não arredo
          +nda nada.                                                     
      348 
      349  ### DT-009 — Datas validadas por padrão ASCII + calendário
      350 
      277 -**Contexto:** "data real AAAA-MM-DD" (RN-001, RN-002). O `date
          -.fromisoformat`                                               
      278 -do Python 3.11+ aceita outros formatos (`20260701`, `2026-W27-
          -1`), e `\d` em                                                
      279 -expressão regular aceita dígitos não ASCII.                   
      351 +**Contexto:** "data real AAAA-MM-DD" (RN-001, RN-002; na 1.2 t
          +ambém as chaves                                               
      352 +do câmbio, §4.4). O `date.fromisoformat` do Python 3.11+ aceit
          +a outros                                                      
      353 +formatos (`20260701`, `2026-W27-1`), e `\d` em expressão regul
          +ar aceita dígitos                                             
      354 +não ASCII.                                                    
      355  **Decisão:** texto que casa por inteiro com `[0-9]{4}-[0-9]{2}
           -[0-9]{2}` e
      356  que forma uma data com `date(ano, mes, dia)` (que recusa `2026
           -02-30`).
      282 -Competência: `[0-9]{4}-(0[1-9]|1[0-2])`.                      
      357 +Competência: `[0-9]{4}-(0[1-9]|1[0-2])`. A mesma função (`data
          +_real`) valida                                                
      358 +as datas do câmbio.                                           
      359  **Alternativa descartada:** `date.fromisoformat`, que aceita f
           ormatos que a
      360  spec recusa e muda conforme a versão do Python.
      285 -**Consequência:** o formato aceito é o da spec, igual em qualq
          -uer versão.                                                   
      361 +**Consequência:** o formato aceito é o da spec, igual em qualq
          +uer versão e nos                                              
      362 +dois arquivos.                                                
      363 
      287 -### DT-010 — Linha de comando com `argparse` restrito         
      364 +### DT-010 — Linha de comando com `argparse` restrito *(altera
          +da na 1.2)*                                                   
      365 
      366  **Contexto:** §4 e AMB-028: comando fora da interface → uso no
            terminal, nenhum
      290 -arquivo, falha (caso 54). Saída não gravável → falha (caso 53)
          -.                                                             
      291 -**Decisão:** `argparse` com o subcomando `calcular` obrigatóri
          -o e `--input`,                                                
      292 -`--output` obrigatórios, `allow_abbrev=False` (`--inp` não val
          -e) e                                                          
      293 -`add_help=False` (a interface do §4 não tem `--help`; o uso já
          - aparece em todo                                              
      294 -erro de comando). Códigos de término: `0` quando a saída foi g
          -ravada (inclusive                                             
      295 -`entrada_invalida`), `1` quando a saída não pôde ser gravada, 
          -`2` quando o                                                  
      296 -comando está fora da interface (padrão do `argparse` e de ferr
          -amentas como o                                                
      297 -`git`). O `--input` é lido antes de abrir o `--output`, mas a 
          -saída é gravada                                               
      298 -uma única vez, no fim.                                        
      367 +arquivo, falha (caso 54). Saída não gravável → falha (caso 53)
          +. Na 1.2:                                                     
      368 +`--politica` e `--cambio` opcionais, sem caminho → comando for
          +a da interface                                                
      369 +(AMB-028, complemento 2); política ou câmbio ausente, ilegível
          + ou fora do                                                   
      370 +formato → falha, sem arquivo, verificados antes da entrada e o
          +s dois sempre                                                 
      371 +(AMB-030; casos 56–58).                                       
      372 +**Decisão:** `argparse` com o subcomando `calcular` obrigatóri
          +o; `--input`,                                                 
      373 +`--output` obrigatórios; `--politica` e `--cambio` opcionais, 
          +cada um com um                                                
      374 +valor obrigatório quando aparece (`--politica` sem valor é err
          +o do                                                          
      375 +`argparse`); `allow_abbrev=False` (`--inp`, `--pol` não valem)
          + e                                                            
      376 +`add_help=False`. Ordem na `main`:                            
      377 +1. argumentos (erro → uso, código 2);                         
      378 +2. política e câmbio: `leitura.ler_arquivo` + `politica.valida
          +r` /                                                          
      379 +   `cambio.validar` nos **dois** arquivos; se algum falhar, um
          +a linha por                                                   
      380 +   arquivo com problema no terminal (o caminho e o `ProblemaAr
          +quivo`), nada                                                 
      381 +   gravado, código 1;                                         
      382 +3. entrada, motor, escrita (saída não gravável → código 1).   
      383 +                                                              
      384 +Códigos de término: `0` quando a saída foi gravada (inclusive 
      385 +`entrada_invalida`), `1` quando a execução falhou sem saída (s
          +aída não                                                      
      386 +gravável, política ou câmbio inválido), `2` quando o comando e
          +stá fora da                                                   
      387 +interface. Os textos das falhas de execução ficam em `mensagen
          +s.py`; a spec                                                 
      388 +pede "mensagem que identifica o arquivo e o problema" sem fixa
          +r o texto.                                                    
      389  **Alternativa descartada:** ler `sys.argv` à mão, o que dá mai
           s código e
      300 -mensagens de uso piores.                                      
      301 -**Consequência:** os dois tipos de falha da spec ficam disting
          -uíveis pelo                                                   
      302 -código, e a mensagem de uso é a padrão de terminal.           
      390 +mensagens de uso piores. Na 1.2, também descartados: (a) um có
          +digo próprio                                                  
      391 +(`3`) para política/câmbio inválido — a spec trata os dois cas
          +os de falha de                                                
      392 +execução da mesma forma (AMB-030 remete à AMB-028, decisão 2) 
          +e nenhum                                                      
      393 +consumidor distingue; (b) parar na primeira falha (só a políti
          +ca) — a AMB-030                                               
      394 +diz que os dois são sempre verificados, e mostrar os dois poup
          +a uma rodada a                                                
      395 +quem executa.                                                 
      396 +**Consequência:** os dois tipos de falha da spec (execução e c
          +hamada) ficam                                                 
      397 +distinguíveis pelo código, e a mensagem de uso é a padrão de t
          +erminal. O                                                    
      398 +caso 58 (política inválida e entrada inválida) sai pela ordem 
          +dos passos: a                                                 
      399 +entrada não chega a ser lida.                                 
      400 
      304 -### DT-011 — `unittest` com nomes rastreáveis e teste de rastr
          -eabilidade                                                    
      401 +### DT-011 — `unittest` com nomes rastreáveis, teste de rastre
          +abilidade e substituição de teste *(alterada na 1.2)*         
      402 
      403  **Contexto:** rubrica, critério 2: dá para ir de qualquer regr
           a ao teste e
      404  vice-versa. Exigir só um teste por RN não basta: uma RN sai de
            `PENDENTES` com
      405  o primeiro teste e o resto do seu Aceite pode ficar sem teste
           (aconteceu com a
      309 -RN-001 depois da T-002).                                      
      406 +RN-001 depois da T-002). Na 1.2, alguns testes de tasks conclu
          +ídas ficam com                                                
      407 +nome falso (ex.: `test_rn004_d014_maiusculas_grupo_alimentacao
          +_60`: d-014                                                   
      408 +passa a reembolsar R$ 61,00) e precisam ser trocados sem reesc
          +rever o Aceite                                                
      409 +da task antiga, que é histórico.                              
      410  **Decisão:** nomes de teste começam pelo ID da spec (§6 deste
           plano). Um teste,
      411  `test_rastreabilidade.py`, lê o `spec.md`, extrai os IDs `RN-N
           NN` do §5 e os
      412  números dos casos do §7, e falha se algum não tiver teste com
           o nome
     ...
      417  extraído, para que uma mudança de formato do `tasks.md` não de
           sligue a
      418  checagem em silêncio. Qualificações em prosa do Aceite (ex.: "
           com `PENDENTES`
      419  vazia") não são conferidas por ele.
      420 +                                                              
      421 +**Substituição (1.2):** uma task nova pode ter o item         
      422 +``**Substitui:** `test_antigo` → `test_novo` (D-NNN)``. Para a
          +s tasks `[x]`,                                                
      423 +o teste de rastreabilidade aceita um nome do Aceite antigo que
          + não existe mais                                              
      424 +quando uma substituição de task `[x]` o leva a um nome que exi
          +ste; e falha se                                               
      425 +o nome antigo de uma substituição ainda existir (os dois não c
          +onvivem). Um                                                  
      426 +teste cujo nome continua verdadeiro mantém o nome e muda o con
          +teúdo na task da                                              
      427 +regra que mudou; não precisa de substituição.                 
      428 +                                                              
      429  **Alternativa descartada:** `pytest` com marcadores, que daria
            mais recursos
      430  mas é dependência externa. Rastreabilidade só por convenção ta
           mbém foi
      322 -descartada, porque não avisa quando a spec ganha um caso sem t
          -este.                                                         
      323 -**Consequência:** quando a spec mudar (envelope do dia 2), o t
          -este de                                                       
      324 -rastreabilidade aponta o que falta testar antes de qualquer có
          -digo. Marcar                                                  
      325 -`[x]` numa task exige o Aceite inteiro com teste, e renomear u
          -m teste citado                                                
      326 -num Aceite quebra a suíte.                                    
      431 +descartada, porque não avisa quando a spec ganha um caso sem t
          +este. Na 1.2,                                                 
      432 +também descartados: (a) editar o Aceite das tasks antigas para
          + o nome novo,                                                 
      433 +que apaga do `tasks.md` o que foi aceito naquela task; (b) man
          +ter o nome                                                    
      434 +antigo com conteúdo novo, que deixa um teste com nome falso (`
          +..._60` que                                                   
      435 +confere 61).                                                  
      436 +**Consequência:** quando a spec mudar, o teste de rastreabilid
          +ade aponta o que                                              
      437 +falta testar antes de qualquer código. Marcar `[x]` numa task 
          +exige o Aceite                                                
      438 +inteiro com teste, renomear um teste citado num Aceite quebra 
          +a suíte, e toda                                               
      439 +troca de nome fica registrada, com a decisão que a causou, na 
          +task que a fez.                                               
      440 
      328 -### DT-012 — Algoritmo de duplicata e id repetido (RN-003, RN-
          -006, AMB-027)                                                 
      441 +### DT-012 — Algoritmo de duplicata e id repetido (RN-003, RN-
          +006, AMB-027) *(alterada na 1.2)*                             
      442 
      443  **Contexto:** a RN-006 compara só despesas de id diferente; a
           AMB-027 recusa
      444  as "demais" de um conjunto citando a primeira. O plano precisa
            de um algoritmo
      332 -que satisfaça ao mesmo tempo os casos 28 e 51 do §7.          
      445 +que satisfaça ao mesmo tempo os casos 28 e 51 do §7. Na 1.2, a
          + moeda entra na                                               
      446 +comparação (AMB-011, complemento v4).                         
      447  **Decisão:**
      448  - RN-003: percorre as despesas na ordem. Para cada `id` texto
           não vazio,
      449    calcula `id_comparacao`. Se essa chave já apareceu, adiciona
            `id_repetido`
      450    citando o `id` da primeira, como veio.
      451  - RN-006: entre as despesas sem erro de formato, a chave de co
           nteúdo é
      452    `(data, categoria normalizada, descricao, fornecedor, valor
           Decimal,
      339 -  tem_nota_fiscal)`. A despesa recebe `duplicata de <id da pri
          -meira do                                                      
      340 -  conjunto>` quando alguma despesa **anterior** com a mesma ch
          -ave tem                                                       
      341 -  `id_comparacao` diferente do dela.                          
      453 +  tem_nota_fiscal, moeda normalizada)`, com moeda ausente = `B
          +RL`. A despesa                                                
      454 +  recebe `duplicata de <id da primeira do conjunto>` quando al
          +guma despesa                                                  
      455 +  **anterior** com a mesma chave tem `id_comparacao` diferente
          + do dela.                                                     
      456  - Caso 28 (`x`, `x`, mesmo conteúdo): a segunda só tem anterio
           r com o mesmo id,
      457    então recebe `id_repetido` e não `duplicata`.
      458  - Caso 51 (`x`, `y`, `x`): a nº 2 tem anterior `x` ≠ `y`, entã
           o recebe
     ...
      460    e `duplicata de x`.
      461 
      462  **Alternativa descartada:** marcar como duplicata toda despesa
            do conjunto que
      349 -não é a primeira. Isso contradiz o caso 28.                   
      350 -**Consequência:** esta é a leitura literal das duas frases da 
          -RN-006 ("só entre                                             
      351 -id diferente" e "cita a primeira"), sem regra nova. Os casos 2
          -8, 29, 34 e 51 a                                              
      352 -fixam em teste.                                               
      463 +não é a primeira. Isso contradiz o caso 28. Na 1.2, também des
          +cartado:                                                      
      464 +comparar o `valor_em_reais` em vez de valor + moeda — duas des
          +pesas de moedas                                               
      465 +diferentes poderiam coincidir em reais, e a RN-006 compara a m
          +oeda.                                                         
      466 +**Consequência:** esta é a leitura literal das frases da RN-00
          +6, sem regra                                                  
      467 +nova. Os casos 28, 29, 34 e 51 e o Aceite de moeda da RN-006 a
          + fixam em teste.                                              
      468 
      469 +### DT-013 — Política lida de arquivo e convertida numa estrut
          +ura imutável *(nova na 1.2)*                                  
      470 +                                                              
      471 +**Contexto:** AMB-029: a política vem de arquivo, a cada execu
          +ção; nenhum                                                   
      472 +limite fica no sistema. AMB-030 e §4.4: o arquivo é validado a
          +ntes da entrada.                                              
      473 +RN-014: tabela do colaborador por categoria, com centro de cus
          +to e nomes de                                                 
      474 +categoria comparados normalizados.                            
      475 +**Decisão:** `politica.validar(documento)` percorre o `ObjetoL
          +ido` na ordem do                                              
      476 +§4.4 e devolve `Politica` (§3) ou o primeiro `ProblemaArquivo`
          +. Nomes de centro                                             
      477 +de custo e de categoria são guardados com a chave normalizada 
          +(minúsculas, sem                                              
      478 +brancos nas pontas, AMB-021) e com o nome como no arquivo (par
          +a `tabela`,                                                   
      479 +AMB-039, e para a lista de aceitas, RN-004). Campos fora do §4
          +.4 (`versao`,                                                 
      480 +`vigencia`, `moeda_base`, `periodicidade`, `observacao`,      
      481 +`acrescimo_em_viagem_percentual`) não são lidos. `tabela_do_co
          +laborador` monta                                              
      482 +a `TabelaColaborador` uma vez por execução (§4).              
      483 +**Alternativa descartada:** (a) as constantes da DT-006, que c
          +ontrariam a                                                   
      484 +AMB-029; (b) passar o `ObjetoLido` cru ao núcleo e consultá-lo
          + em cada regra,                                               
      485 +que espalharia a validação e a normalização por `recusa_indivi
          +dual`, `calculo`                                              
      486 +e `resultado` e repetiria a busca a cada despesa; (c) manter a
          +s constantes como                                             
      487 +valor padrão quando falta o arquivo, descartada pela própria s
          +pec (AMB-029).                                                
      488 +**Consequência:** as regras deixam de importar `politica` como
          + módulo de                                                    
      489 +constantes e passam a receber a `TabelaColaborador`; o teste d
          +e cada regra                                                  
      490 +escolhe a política (padrão ou montada em texto). Um campo novo
          + no arquivo que a                                             
      491 +spec não lê não muda nada.                                    
      492 +                                                              
      493 +### DT-014 — Leitura e validação dos arquivos de política e câ
          +mbio *(nova na 1.2)*                                          
      494 +                                                              
      495 +**Contexto:** AMB-030: arquivo ausente, ilegível ou fora do fo
          +rmato do §4.4 é                                               
      496 +falha de execução, com mensagem que identifica o arquivo e o p
          +roblema. §4.4:                                                
      497 +números como no §4.1 (sem expoente; casas como escritas).     
      498 +**Decisão:** a `cli` lê os dois arquivos com o mesmo `leitura.
          +ler_arquivo` da                                               
      499 +entrada (mesmos `NumeroLido`, `ObjetoLido`, `Ilegivel`). A val
          +idação é pura,                                                
      500 +em `politica.validar` e `cambio.validar`, e para no primeiro p
          +roblema de cada                                               
      501 +arquivo. O problema é um texto com o lugar no arquivo e o que 
          +falhou (ex.:                                                  
      502 +`centros_custo.CC-ADM.alimentacao.limite: número negativo`), m
          +ontado com                                                    
      503 +moldes de `mensagens.py`; `Ilegivel` vira "arquivo ilegível". 
          +A `cli`                                                       
      504 +acrescenta o caminho e o tipo do arquivo.                     
      505 +**Alternativa descartada:** (a) `json.load` padrão, que leria 
          +`float` (proibido)                                            
      506 +e aceitaria expoente e zeros à direita; (b) mostrar todos os p
          +roblemas de um                                                
      507 +arquivo, que exigiria acumular erros numa estrutura aninhada p
          +ara um caso que                                               
      508 +quem executa corrige de uma vez; (c) validar com `jsonschema` 
          +(dependência                                                  
      509 +externa).                                                     
      510 +**Consequência:** a leitura e as regras de número são as mesma
          +s nos três                                                    
      511 +arquivos, com os mesmos testes técnicos (DT-002, DT-004). O te
          +xto exato da                                                  
      512 +mensagem é escolha do plano, não da spec: os testes de CLI con
          +ferem o caminho                                               
      513 +do arquivo na mensagem, o código 1 e a ausência do arquivo de 
          +saída, não a                                                  
      514 +frase inteira.                                                
      515 +                                                              
      516 +### DT-015 — Caminhos padrão relativos ao pacote *(nova na 1.2
          +)*                                                            
      517 +                                                              
      518 +**Contexto:** AMB-029: sem `--politica`/`--cambio`, valem     
      519 +`exemplos/envelope/politica-v4.json` e `exemplos/envelope/camb
          +io.json` "do                                                  
      520 +repositório do sistema, qualquer que seja a pasta de onde o co
          +mando roda"                                                   
      521 +(caso 55).                                                    
      522 +**Decisão:** em `cli.py`,                                     
      523 +`RAIZ = Path(__file__).resolve().parent.parent` e os dois padr
          +ões como                                                      
      524 +`RAIZ / "exemplos" / "envelope" / ...`. Os caminhos ficam só n
          +a `cli` (borda);                                              
      525 +o núcleo não os conhece. `tests/apoio.py` usa as mesmas consta
          +ntes para ler a                                               
      526 +política e o câmbio padrão dos testes de regra.               
      527 +**Alternativa descartada:** (a) caminho relativo à pasta atual
          +, que falha no                                                
      528 +caso 55; (b) variável de ambiente, que é interface além do §4;
          + (c)                                                          
      529 +`importlib.resources`, que exige os arquivos dentro do pacote,
          + e eles estão em                                              
      530 +`exemplos/`, onde a spec os põe.                              
      531 +**Consequência:** `python3 -m reembolso calcular --input … --o
          +utput …` funciona                                             
      532 +de qualquer pasta, desde que o pacote rode do clone do reposit
          +ório (como o                                                  
      533 +README manda).                                                
      534 +                                                              
      535 +### DT-016 — Taxa vigente por busca binária nas datas da moeda
          + *(nova na 1.2)*                                              
      536 +                                                              
      537 +**Contexto:** AMB-035: taxa da data da despesa; sem ela, a da 
          +data anterior                                                 
      538 +mais próxima com taxa para a moeda, sem limite de dias; sem ne
          +nhuma,                                                        
      539 +`moeda_sem_cotacao`. RN-015: moedas comparadas normalizadas (m
          +aiúsculas, sem                                                
      540 +brancos nas pontas); `BRL` não consulta o câmbio.             
      541 +**Decisão:** `cambio.validar` monta, para cada moeda normaliza
          +da, a lista                                                   
      542 +`(data, NumeroLido)` em ordem crescente de data. `taxa_vigente
          +(cambio, moeda,                                               
      543 +data)` usa `bisect_right` nas datas e pega a anterior ou igual
          +; se não houver,                                              
      544 +devolve `None` (o motivo `moeda_sem_cotacao` é montado em     
      545 +`recusa_individual`, que conhece a moeda e a data como vieram)
          +. `BRL` nunca                                                 
      546 +chega a `taxa_vigente`.                                       
      547 +**Alternativa descartada:** (a) voltar dia a dia a partir da d
          +ata da despesa,                                               
      548 +que precisa de um limite de dias para terminar e a AMB-035 diz
          + que não há                                                   
      549 +limite; (b) dicionário só por data, como no arquivo, que obrig
          +a a varrer todas                                              
      550 +as datas para achar a anterior com taxa daquela moeda (USD e E
          +UR podem ter                                                  
      551 +datas diferentes).                                            
      552 +**Consequência:** a busca é exata nos casos 70 (sábado → sexta
          +) e 71 (antes da                                              
      553 +primeira taxa → `None`) e não depende da ordem das datas no ar
          +quivo.                                                        
      554 +                                                              
      555  ## 6. Estratégia de testes
      556 
      557  - **Nível:**
      558    - **Unitário sobre o núcleo (~85%):** cada teste monta uma e
           ntrada em texto
      559      JSON (para passar pela leitura real dos números) e chama
      359 -    `motor.processar`, sem disco.                             
      560 +    `motor.processar`, sem disco, com a política e o câmbio pa
          +drão lidos uma                                                
      561 +    vez em `tests/apoio.py` (DT-015) ou com uma política monta
          +da em texto                                                   
      562 +    quando o Aceite pede outra (ex.: limiar diferente).       
      563    - **Ponta a ponta (~15%):** em `test_cli.py` e `test_exemplo
           .py`, roda
      564      `python3 -m reembolso calcular …` como processo real, em p
           asta temporária,
      565      e confere arquivo e código de término.
      363 -- **Comando:** `python3 -m unittest` (descobre `tests/`).     
      566 +- **Entrada-base dos testes:** o §7 fixa "salvo indicação, cen
          +tro de custo fora                                             
      567 +  da política (tabela `padrao`)" (D-022). A entrada-base de `t
          +ests/apoio.py`                                                
      568 +  usa um centro de custo que não está na política padrão; os t
          +estes cujo Aceite                                             
      569 +  cita um centro de custo (CC-ENG-PLATAFORMA, CC-COMERCIAL, CC
          +-ADM,                                                         
      570 +  CC-SUPORTE-N2) o informam explicitamente.                   
      571 +- **Comando:** `/usr/bin/python3 -m unittest` (descobre `tests
          +/`).                                                          
      572  - **Cada `RN-NNN` da spec tem teste?** Sim. Um arquivo por RN,
            com um teste por
      573    item do **Aceite** da RN. O `test_rastreabilidade.py` (DT-01
           1) falha se
      574    faltar teste para alguma RN ou caso do §7.
      575  - **Casos de borda da seção 7 da spec:** `test_casos_borda.py`
            tem um teste
      368 -  por linha do §7, nomeado com o número do caso, que confere o
          - "Comportamento                                               
      369 -  esperado" da tabela. Os casos de linha de comando (52, 53, 5
          -4) ficam em                                                   
      370 -  `test_cli.py` com o mesmo padrão de nome. Quando um caso rep
          -ete um item de                                                
      371 -  Aceite de RN, o teste existe nos dois lugares, de propósito:
          - um rastreia a                                                
      372 -  regra, o outro rastreia o caso.                             
      576 +  por linha do §7, nomeado com o número do caso. Os casos de l
          +inha de comando e                                             
      577 +  de arquivo de política/câmbio (52–58) ficam em `test_cli.py`
          + com o mesmo                                                  
      578 +  padrão de nome. Quando um caso repete um item de Aceite de R
          +N, o teste existe                                             
      579 +  nos dois lugares, de propósito: um rastreia a regra, o outro
          + rastreia o caso.                                             
      580 +- **Forma dos arquivos do §4.4:** `test_politica.py` e `test_c
          +ambio.py`, com                                                
      581 +  prefixo `test_secao44_` (forma válida e inválida) e `test_dt
          +013_`/`test_dt016_`                                           
      582 +  (estrutura e busca de taxa).                                
      583  - **Critérios do §9:**
      374 -  - `test_exemplo.py` compara a saída do exemplo com a do §4.3
          -, valor a valor                                               
      375 -    (números lidos como `Decimal`).                           
      376 -  - `test_invariantes.py` roda todas as entradas de `fixtures/
          -` e verifica que                                              
      377 -    toda despesa aparece uma vez, que o `valor_reembolsavel` f
          -ica entre 0 e o                                               
      378 -    limite e que duas execuções dão bytes iguais.             
      584 +  - `test_exemplo.py` compara as três saídas do §4.3 com as gr
          +avadas pela CLI,                                              
      585 +    valor a valor (números lidos como `Decimal`), lendo os blo
          +cos JSON da                                                   
      586 +    própria spec.                                             
      587 +  - `test_invariantes.py` roda os três exemplos e todas as ent
          +radas de                                                      
      588 +    `fixtures/` e verifica que toda despesa aparece uma vez, q
          +ue o                                                          
      589 +    `valor_reembolsavel` fica entre 0 e o limite **da tabela d
          +o colaborador**                                               
      590 +    (RN-014) e que duas execuções dão bytes iguais.           
      591  - **Nomenclatura:** `test_<id da spec>_<o que verifica>`, com
           IDs em minúsculas
      592    e sem hífen.
      593 
      594    | Origem na spec | Arquivo | Exemplo de nome |
      595    |---|---|---|
      384 -  | RN-001 … RN-013, Aceite | `test_rnNNN_<tema>.py` | `test_r
          -n008_soma_100_01_sem_nota_recusa_data` |                      
      385 -  | §7, caso N | `test_casos_borda.py` / `test_cli.py` | `test
          -_caso49_soma_exata_100_nao_exige_nota` |                      
      386 -  | §4.3 (exemplo) | `test_exemplo.py` | `test_exemplo_saida_i
          -gual_secao_4_3` |                                             
      596 +  | RN-001 … RN-015, Aceite | `test_rnNNN_<tema>.py` | `test_r
          +n015_meio_centavo_para_cima` |                                
      597 +  | §7, caso N | `test_casos_borda.py` / `test_cli.py` | `test
          +_caso72_conversao_meio_centavo` |                             
      598 +  | §4.3 (exemplos) | `test_exemplo.py`, `test_rn012_*` | `tes
          +t_exemplo_saida_igual_secao_4_3` |                            
      599 +  | §4.4 (arquivos) | `test_politica.py`, `test_cambio.py` | `
          +test_secao44_politica_limite_negativo_invalido` |             
      600    | §9 | `test_invariantes.py` | `test_criterio9_toda_despesa_
           aparece_uma_vez` |
      601 
      389 -  Busca nos dois sentidos: `grep -rn "rn008\|caso49" tests/` l
          -eva da spec ao                                                
      602 +  Busca nos dois sentidos: `grep -rn "rn015\|caso72" tests/` l
          +eva da spec ao                                                
      603    teste, e o prefixo do nome leva do teste à spec.
      604 
      605  **Mapa RN → teste** (um teste por item de Aceite):
      606 
      607  | RN | Arquivo | Itens de Aceite cobertos |
      608  |---|---|---|
      396 -| RN-001 | `test_rn001_entrada_inteira.py` | 14 (período, orde
          -m da tabela, nulo, brancos, arquivo inexistente, data/competên
          -cia não-texto) |                                              
      397 -| RN-002 | `test_rn002_formato_despesa.py` | 14 (negativo, cas
          -as, 33.330, expoente, vários motivos em ordem, nulo, brancos, 
          -id ausente) |                                                 
      609 +| RN-001 | `test_rn001_entrada_inteira.py` | 14 |             
      610 +| RN-002 | `test_rn002_formato_despesa.py` | 16 (14 da 1.1 + m
          +oeda ausente/nula + moeda tipo/vazia) |                       
      611  | RN-003 | `test_rn003_id_repetido.py` | 3 |
      399 -| RN-004 | `test_rn004_categoria.py` | 5 |                    
      612 +| RN-004 | `test_rn004_categoria.py` | 9 (com a política v4: t
          +abela do colaborador, dois motivos, limite zero) |            
      613  | RN-005 | `test_rn005_periodo.py` | 3 |
      401 -| RN-006 | `test_rn006_duplicatas.py` | 7 |                   
      402 -| RN-007 | `test_rn007_recusa_individual.py` | 3 + ordem compl
          -eta dos motivos e mensagens da tabela |                       
      403 -| RN-008 | `test_rn008_nota_fiscal.py` | 6 |                  
      404 -| RN-009 | `test_rn009_limite_diario.py` | 5 |                
      405 -| RN-010 | `test_rn010_sem_ampliacao_viagem.py` | 1 + ausência
          - de qualquer ampliação em `politica.py` |                     
      406 -| RN-011 | `test_rn011_justificativa.py` | 2 + as três frases 
          -de justificativa |                                            
      407 -| RN-012 | `test_rn012_total_completude.py` | 1 (exemplo: 472.
          -10, 14 despesas, 9 + 5) |                                     
      614 +| RN-006 | `test_rn006_duplicatas.py` | 8 (7 da 1.1 + moeda) |
      615 +| RN-007 | `test_rn007_recusa_individual.py` | 3 + ordem compl
          +eta dos motivos (com `categoria_fora_do_centro_de_custo` e `mo
          +eda_sem_cotacao`) e mensagens da tabela |                     
      616 +| RN-008 | `test_rn008_nota_fiscal.py` | 8 (6 da 1.1 com a pol
          +ítica v4 + e-005 + e-003) + limiar vindo da política |        
      617 +| RN-009 | `test_rn009_limite_diario.py` | 7 |                
      618 +| RN-010 | `test_rn010_sem_ampliacao_viagem.py` | 1 + `Politic
          +a` sem campo de ampliação, mesmo com `acrescimo_em_viagem_perc
          +entual` no arquivo |                                          
      619 +| RN-011 | `test_rn011_justificativa.py` | 5 + as três frases 
          +de justificativa |                                            
      620 +| RN-012 | `test_rn012_total_completude.py` | 3 (três exemplos
          +) |                                                           
      621  | RN-013 | `test_rn013_dia_da_semana.py` | 1 |
      622 +| RN-014 | `test_rn014_tabela_colaborador.py` | 7 |           
      623 +| RN-015 | `test_rn015_conversao_moeda.py` | 9 |              
      624 
      410 -**Mapa §7 → teste:** casos 1–51 em `test_casos_borda.py` como 
      411 -`test_casoNN_<resumo>` (ex.: `test_caso01_nota_em_exatamente_1
          -00`,                                                          
      412 -`test_caso48_zero_a_direita_terceira_casa`,                   
      413 -`test_caso51_id_repetido_e_duplicata`). Casos 52–54 em `test_c
          -li.py`                                                        
      414 -(`test_caso52_entrada_inexistente_grava_ilegivel_sucesso`,    
      415 -`test_caso53_saida_nao_gravavel_falha_sem_arquivo`,           
      416 -`test_caso54_comando_fora_da_interface_mostra_uso_falha`).    
      625 +**Mapa §7 → teste:** casos 1–51 e 59–79 em `test_casos_borda.p
          +y` como                                                       
      626 +`test_casoNN_<resumo>`. Casos 52–58 em `test_cli.py`.         
      627 
      628  **Testes técnicos do plano** (não são regra de negócio; prefix
           o `test_dt`):
      629  `test_dt002_numero_lido_como_texto`, `test_dt004_fonte_exata_d
           e_valor`,
      420 -`test_dt007_saida_sem_float`, `test_dt009_data_rejeita_formato
          -s_iso_alternativos`,                                          
      421 -`test_dt011_task_concluida_tem_teste_de_todo_aceite`.         
      630 +`test_dt007_saida_sem_float`, `test_dt007_taxa_como_no_arquivo
          +`,                                                            
      631 +`test_dt009_data_rejeita_formatos_iso_alternativos`,          
      632 +`test_dt011_task_concluida_tem_teste_de_todo_aceite`,         
      633 +`test_dt011_substituicao_aponta_teste_existente`,             
      634 +`test_dt013_*`, `test_dt016_*`.                               
      635 
      636  ## 7. Riscos
      637 
     ...
      641  | Máquina do avaliador com Python < 3.9 | baixa | README decla
           ra a versão; o código evita recursos posteriores a 3.9 (DT-001
           ); `__main__` checa a versão e termina com mensagem clara |
      642  | Recurso do 3.10+ entrar por descuido (o `python3` desta máqu
           ina é o do Homebrew, mais novo) | média | suíte rodada com `/u
           sr/bin/python3 -m unittest` (3.9) antes de cada commit |
      643  | `float` entrar por descuido (ex.: `json.loads` padrão num te
           ste, `Decimal(0.1)`) | média | `test_dt007_saida_sem_float` e
           o caso 49; regra de convenção no CLAUDE.md: nunca `float` em d
           inheiro |
      644 +| Arredondamento errado na conversão (meio para o par do conte
          +xto padrão do `Decimal`) | média | `quantize` explícito com `R
          +OUND_HALF_UP` (DT-003); casos 72 e 73 |                       
      645  | `bool` aceito como número ou número como `bool` | média | DT
           -002 tira `int`/`float` da árvore; testes `tem_nota_fiscal: 1`
            → `tipo_invalido` e `valor: true` → `tipo_invalido` |
      646  | Mensagem com texto ligeiramente diferente da tabela da spec
           | média | textos só em `mensagens.py`; testes comparam a mensa
           gem inteira, copiada da spec |
      433 -| Mudança de requisito do dia 2 tocar várias regras | média | 
          -entra pela spec → `test_rastreabilidade` aponta os testes falt
          -antes → muda só o passo afetado (DT-005) |                    
      647 +| Teste de regra antigo passando por coincidência com a políti
          +ca v4 (ex.: entrada-base no CC-ENG-PLATAFORMA, cuja alimentaçã
          +o é R$ 75,00) | alta na transição | entrada-base fora da polít
          +ica (§6); testes que citam centro de custo o informam; teste q
          +ue conferia a premissa antiga é trocado na task da regra (DT-0
          +11, substituição) |                                           
      648 +| Política padrão alterada pelo financeiro quebra os testes de
          + regra (o arquivo "muda sem aviso") | média | os testes de reg
          +ra leem `exemplos/envelope/politica-v4.json`, que é a política
          + da spec (§7, AMB-029); se o arquivo mudar, a spec muda antes 
          +(D-NNN) |                                                     
      649 +| Mudança de requisito tocar várias regras | média | entra pel
          +a spec → `test_rastreabilidade` aponta os testes faltantes → m
          +uda só o passo afetado (DT-005) |                             

⏺ Plan escrito. Commit do plan:

⏺ Bash(git add specs/001-motor-reembolso/plan.md && git commit -q -m
      "docs(plan): plan 1.2 baseado na spec 1.2 — política e câmbio de arquivo,
      RN-014/RN-015, DT-006 ca…)
  ⎿  25a8d66 docs(plan): plan 1.2 baseado na spec 1.2 — política e câmbio d
     e arquivo, RN-014/RN-015, DT-006 cai, DT-013 a DT-016

⏺ Agora as tasks da Fase 5 e a matriz de Cobertura.

⏺ Bash(python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  Traceback (most recent call last):
       File "<stdin>", line 27, in <module>
     FileNotFoundError: [Errno 2] No such file or directory: '/private/tmp/
     … +2 lines (ctrl+o to expand)

  Made 1 scratchpad edit +241 (ctrl+o to expand)

⏺ Bash(python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  4:spec 1.1 e o plan 1.1; a Fase 5 leva o código à 1.2)
     46:- **Teste antigo que muda (Fase 5):** entra na task da regra que mu
     da, com a
     … +5 lines (ctrl+o to expand)
  ⎿  Updated specs/001-motor-reembolso/tasks.md +248 -4
      1  # Tasks — Motor de Cálculo de Reembolso
      2 
      3 -**Baseado em:** spec 1.1 (até D-016) · plan 1.1                 
      3 +**Baseado em:** spec 1.2 (até D-032) · plan 1.2 (Fases 1 a 4 esc
        +ritas sobre a                                                   
      4 +spec 1.1 e o plan 1.1; a Fase 5 leva o código à 1.2)            
      5 
      6  > Cada task é pequena o bastante para virar **um commit**. Se vo
         cê não consegue
      7  > descrever o critério de aceite como "o teste X passa", a task
         está grande demais.
     ...
      43    Desde a T-023, o mesmo arquivo também falha quando uma task m
          arcada `[x]` tem
      44    no **Aceite** um nome `test_*` sem método de teste com esse n
          ome exato em
      45    `tests/`.
      46 +- **Teste antigo que muda (Fase 5):** entra na task da regra qu
         +e muda, com a                                                  
      47 +  decisão (D-NNN) que o invalidou. Se o nome continua verdadeir
         +o, o teste                                                     
      48 +  mantém o nome e muda o conteúdo (item **Muda**). Se o nome fi
         +ca falso, a task                                               
      49 +  troca o teste e registra                                     
      50 +  ``**Substitui:** `test_antigo` → `test_novo` (D-NNN)``; o Ace
         +ite da task                                                    
      51 +  antiga não é editado (plan DT-011, substituição).            
      52 +- **Testes-alvo da Fase 5 (`expectedFailure`):** o teste que já
         + descreve a                                                    
      53 +  spec 1.2 mas ainda não passa leva `@unittest.expectedFailure`
         + desde a T-024;                                                
      54 +  a task em que ele passa tira o decorador (o `unittest` acusa 
         +"sucesso                                                       
      55 +  inesperado" e a suíte falha até isso acontecer).             
      56 
      57  ---
      58 
     ...
      331 
      332  ---
      333 
      323 -## Fase 5 — Envelope (criar no Dia 2)                         
      334 +## Fase 5 — Envelope v4 (spec 1.2)                            
      335 +                                                              
      336 +Mudança de requisito do Dia 2 (D-017 a D-032). Numeração conti
          +nua da T-023; as                                              
      337 +tasks antigas não são renumeradas nem desmarcadas. Ordem pelas
          + dependências:                                                
      338 +suíte → arquivos do §4.4 → CLI → tabela do colaborador (RN-014
          +) → categoria                                                 
      339 +(RN-004) → moeda (RN-002, RN-015) → saída → exemplos → README.
      340 +                                                              
      341 +- [ ] **T-024** — Suíte preparada para a spec 1.2 (só testes: 
          +`test(T-024)`)                                                
      342 +  - `PENDENTES` com RN-014, RN-015 e os casos 55 a 79. Entrada
          +-base de                                                      
      343 +    `tests/apoio.py` com centro de custo fora da política     
      344 +    (`CC-FORA-DA-POLITICA`) e parâmetro `centro_custo` em     
      345 +    `entrada_com_despesas` para os testes que citam um centro 
          +de custo.                                                     
     … +230 lines (ctrl+o to expand)

⏺ Agora a matriz de Cobertura.

⏺ Bash(python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  Ran 158 tests in 1.048s

     FAILED (failures=2)
  ⎿  Updated specs/001-motor-reembolso/tasks.md +68 -27
      573 
      574  ## Cobertura
      575 
      576 -Planejada na escrita deste arquivo e conferida ao fechar cada 
          -fase. Quando uma                                              
      576 +Planejada na escrita deste arquivo e conferida ao fechar cada 
          +fase. Atualizada                                              
      577 +para a spec 1.2 na criação da Fase 5 (linhas novas: RN-014, RN
          +-015, AMB-029 a                                               
      578 +AMB-040, casos 55 a 79). Quando uma                           
      579  regra tem muitos testes, a coluna Teste lista os principais. A
            lista completa é
      580  o Aceite da task, e `grep -rn "rnNNN\|casoNN" tests/` a encont
           ra.
      581 
     ...
      584  | Regra da spec | Task | Teste |
      585  |---|---|---|
      586  | RN-001 | T-002, T-003, T-004, T-005, T-006 | `test_rn001_*`
           (ex.: `test_rn001_inicio_fora_da_competencia`, `test_rn001_pre
           senca_antes_do_tipo`, `test_rn001_entrada_inexistente_grava_sa
           ida_e_termina_com_sucesso`) |
      585 -| RN-002 | T-007, T-008, T-009, T-015 | `test_rn002_*` (ex.: `
          -test_rn002_varios_motivos_em_ordem`, `test_rn002_33_330_casas_
          -como_escritas`, `test_rn002_d009_negativo_nao_abate`) |       
      587 +| RN-002 | T-007, T-008, T-009, T-015, T-030 | `test_rn002_*` 
          +(ex.: `test_rn002_varios_motivos_em_ordem`, `test_rn002_33_330
          +_casas_como_escritas`, `test_rn002_moeda_ausente_ou_nula_brl`)
          + |                                                            
      588  | RN-003 | T-009, T-012 | `test_rn003_mesmo_id_com_erro_de_for
           mato_na_primeira`, `test_rn003_caixa_e_espaco_sao_o_mesmo_id`,
            `test_rn003_conteudo_identico_id_repetido_nao_duplicata` |
      587 -| RN-004 | T-010, T-015 | `test_rn004_*` (ex.: `test_rn004_ace
          -nto_nao_reconhecida`, `test_rn004_d014_maiusculas_grupo_alimen
          -tacao_60`) |                                                  
      589 +| RN-004 | T-010, T-015, T-029 | `test_rn004_*` (ex.: `test_rn
          +004_acento_nao_reconhecida`, `test_rn004_d005_coworking`, `tes
          +t_rn004_f003_representacao_suporte_fora_do_cc`) |             
      590  | RN-005 | T-011 | `test_rn005_d008_fora_do_periodo`, `test_rn
           005_d014_ultimo_dia_aceito`, `test_rn005_subperiodo` |
      589 -| RN-006 | T-012, T-015 | `test_rn006_*` (ex.: `test_rn006_x_y
          -_x_id_repetido_e_duplicata`, `test_rn006_d006_d007_data_reembo
          -lsa_54_90`) |                                                 
      590 -| RN-007 | T-007, T-013, T-015 | `test_rn007_ordem_completa_do
          -s_motivos`, `test_rn007_mensagens_da_tabela`, `test_rn007_cowo
          -rking_fora_da_soma_almoco_60` |                               
      591 -| RN-008 | T-014, T-015 | `test_rn008_*` (ex.: `test_rn008_cru
          -za_categorias_dois_grupos_recusados`, `test_rn008_transporte_1
          -00_sem_nota_parcial_80`) |                                    
      592 -| RN-009 | T-014, T-015 | `test_rn009_*` (ex.: `test_rn009_dua
          -s_hospedagens_mesma_data_um_grupo`, `test_rn009_limites_indepe
          -ndentes_por_categoria`) |                                     
      593 -| RN-010 | T-016 | `test_rn010_hospedagem_nao_amplia_alimentac
          -ao`, `test_rn010_politica_sem_ampliacao` |                    
      594 -| RN-011 | T-017, T-019, T-020 | `test_rn011_justificativa_*`,
          - `test_rn011_hospedagem_1480_formato_com_milhar`, `test_rn011_
          -grupo_sem_valor_individual`, `test_exemplo_saida_igual_secao_4
          -_3` |                                                         
      595 -| RN-012 | T-018, T-020 | `test_rn012_exemplo_total_472_10_e_c
          -ompletude`, `test_criterio9_toda_despesa_aparece_uma_vez` |   
      591 +| RN-006 | T-012, T-015, T-030 | `test_rn006_*` (ex.: `test_rn
          +006_x_y_x_id_repetido_e_duplicata`, `test_rn006_moeda_eur_brl_
          +nao_duplicata_ausente_e_brl_duplicata`) |                     
      592 +| RN-007 | T-007, T-013, T-015, T-029, T-031 | `test_rn007_ord
          +em_completa_dos_motivos`, `test_rn007_mensagens_da_tabela`, `t
          +est_rn007_sem_cotacao_so_com_data_e_moeda_validas` |          
      593 +| RN-008 | T-014, T-015, T-028, T-029, T-031 | `test_rn008_*` 
          +(ex.: `test_rn008_0307_eng_plataforma_reembolsa_75`, `test_rn0
          +08_limiar_vem_da_politica`, `test_rn008_e005_usd_sem_nota_recu
          +sado`) |                                                      
      594 +| RN-009 | T-014, T-015, T-028, T-031 | `test_rn009_*` (ex.: `
          +test_rn009_d014_eng_plataforma_integral_61`, `test_rn009_repre
          +sentacao_cc_comercial_parcial_300`) |                         
      595 +| RN-010 | T-016, T-025 | `test_rn010_hospedagem_nao_amplia_al
          +imentacao`, `test_rn010_politica_sem_ampliacao` |             
      596 +| RN-011 | T-017, T-019, T-020, T-032, T-033 | `test_rn011_jus
          +tificativa_*`, `test_rn011_e002_eur_taxa_e_valor_em_reais`, `t
          +est_rn011_grupo_sem_valor_individual`, `test_exemplo_saida_igu
          +al_secao_4_3` |                                               
      597 +| RN-012 | T-018, T-020, T-024, T-029, T-033 | `test_rn012_exe
          +mplo_total_238_10_e_completude`, `test_rn012_envelope_total_11
          +43_26_e_completude`, `test_rn012_cc_desconhecido_total_373_76_
          +e_completude`, `test_criterio9_toda_despesa_aparece_uma_vez` |
      598  | RN-013 | T-016 | `test_rn013_d012_sabado_integral` |
      599 +| RN-014 | T-028, T-029 | `test_rn014_*` (ex.: `test_rn014_cc_
          +adm_hospedagem_da_padrao`, `test_rn014_centro_custo_normalizad
          +o_saida_como_veio`, `test_rn014_eng_plataforma_hospedagem_nao_
          +reembolsavel`) |                                              
      600 +| RN-015 | T-026, T-031 | `test_rn015_*` (ex.: `test_rn015_mei
          +o_centavo_para_cima`, `test_rn015_e004_sabado_usa_sexta`, `tes
          +t_rn015_e006_gbp_sem_cotacao`) |                              
      601 
      602  ### Ambiguidades
      603 
      604  | Regra da spec | Task | Teste |
     … +90 lines (ctrl+o to expand)

⏺ Fiz os itens 1 a 3. Fiz o commit do plan (25a8d66). O tasks.md está escrito
  mas ainda sem commit, porque a T-024 depende da sua decisão no item 4. A suíte
  continua com as mesmas 2 falhas esperadas.

  1. Plan 1.2 (plan.md, "baseado na spec 1.2 (até D-032)")

  - Arquitetura: a cli lê e valida a política e o câmbio antes da entrada.
    Entram três módulos puros: politica.py (reescrito), cambio.py e numeros.py.
    O núcleo recebe Politica e Cambio já validados e continua sem I/O.
  - Modelo de dados: entram Politica, TabelaColaborador (RN-014), Cambio e
    TaxaUsada. DespesaValida ganha moeda, taxa e valor_em_reais; Grupo ganha
    origem_limite; Processado ganha tabela.
  - DTs: o DT-006 cai e fica só como histórico. Alterei DT-003 (um
    arredondamento, com ROUND_HALF_UP explícito), DT-005, DT-007, DT-010 (código
    1 para política ou câmbio inválido, os dois arquivos sempre verificados),
    DT-011 e DT-012 (moeda na duplicata). São novas DT-013 (política em
    estrutura imutável), DT-014 (leitura e validação dos arquivos), DT-015
    (caminhos padrão relativos ao pacote) e DT-016 (busca da taxa vigente). Cada
    uma traz a alternativa descartada.
  - Nenhuma regra nova. Há uma lacuna pouco provável que não pus no plan: dois
    centros de custo, duas categorias ou duas moedas do arquivo que ficam iguais
    depois da normalização (ex.: CC-ADM e cc-adm). A spec não diz o que
    acontece. Se quiser, trato numa conversa à parte.

  2. Testes que contradizem a spec 1.2

  Falham hoje (2):
  - test_exemplo_saida_igual_secao_4_3: D-031, D-021, D-022, D-027, D-028.
  - test_dt011_toda_rn_e_caso_tem_teste_ou_esta_pendente: não contradiz regra
    nenhuma. RN-014, RN-015 e os casos 55 a 79 (D-017 a D-029) estão sem teste e
    fora de PENDENTES.

  Passam, mas testam regra antiga:

  ┌─────────────────────────────────────────────────────────────┬───────────┐
  │                            Teste                            │  Decisão  │
  ├─────────────────────────────────────────────────────────────┼───────────┤
  │ test_rn012_exemplo_total_472_10_e_completude (472.10; 9 em  │ D-021,    │
  │ grupos + 5 recusadas)                                       │ D-022,    │
  │                                                             │ D-031     │
  ├─────────────────────────────────────────────────────────────┼───────────┤
  │ test_rn004_d014_maiusculas_grupo_alimentacao_60 (agora      │ D-020,    │
  │ integral R$ 61,00)                                          │ D-022     │
  ├─────────────────────────────────────────────────────────────┼───────────┤
  │ test_rn008_0307_nota_exigida_e_presente_reembolsa_60 (agora │ D-022     │
  │  R$ 75,00)                                                  │           │
  ├─────────────────────────────────────────────────────────────┼───────────┤
  │ test_rn004_d005_coworking (no CC-ENG-PLATAFORMA a lista     │ D-020,    │
  │ fica sem hospedagem)                                        │ D-021     │
  ├─────────────────────────────────────────────────────────────┼───────────┤
  │ test_rn007_mensagens_da_tabela (lista antiga; faltam 2      │ D-020,    │
  │ códigos)                                                    │ D-021,    │
  │                                                             │ D-023     │
  ├─────────────────────────────────────────────────────────────┼───────────┤
  │ test_rn010_politica_sem_ampliacao (confere as constantes    │ D-017,    │
  │ 60/80/250)                                                  │ D-022     │
  ├─────────────────────────────────────────────────────────────┼───────────┤
  │ test_rn011_grupo_sem_valor_individual (chaves da despesa)   │ D-027     │
  ├─────────────────────────────────────────────────────────────┼───────────┤
  │ test_dt007_chaves_na_ordem_e_utf8 (sem tabela e             │ D-028     │
  │ origem_limite)                                              │           │
  ├─────────────────────────────────────────────────────────────┼───────────┤
  │ test_criterio9_reembolsavel_entre_zero_e_limite (limite     │ D-019,    │
  │ fixo)                                                       │ D-022     │
  ├─────────────────────────────────────────────────────────────┼───────────┤
  │ test_rn009_d010_... e test_rn008_d013_... (o nome cita      │ D-021,    │
  │ despesas que agora são recusadas)                           │ D-022     │
  └─────────────────────────────────────────────────────────────┴───────────┘

  Há também problemas mais amplos e testes incompletos:
  - Premissa antiga em cerca de 25 testes do núcleo: a entrada-base de
    tests/apoio.py usa o centro de custo CC-ENG-PLATAFORMA. Eles só passam
    porque o código ainda usa os limites únicos da v3. Quando o código ler a
    política, os de hospedagem passam a dar recusa e os de alimentação passam a
    usar limite de R$ 75,00. A correção é uma só, levar a entrada-base para fora
    da política, como manda o cabeçalho do §7 (D-022).
  - Incompletos, sem contradição:
    - test_rn007_ordem_completa_dos_motivos: falta um código (D-020) e falta
      outro (D-023).
    - test_caso54: falta --politica sem caminho (D-017).
    - Invariantes: só rodam o primeiro exemplo (D-031).

  3. Fase 5 (T-024 a T-034) e Cobertura

  - Ordem das tasks:
    - T-024: suíte preparada.
    - T-025 e T-026: política e câmbio (§4.4).
    - T-027: CLI.
    - T-028: RN-014.
    - T-029: RN-004.
    - T-030: moeda no formato.
    - T-031: RN-015.
    - T-032: saída.
    - T-033: os três exemplos.
    - T-034: README.
  - Formato: cada task traz Atende (RN, AMB, casos, D-NNN) e Aceite. Os testes
    antigos que mudam entram na task da regra que muda, num item Muda.
  - Nome que ficaria falso: a task registra Substitui test_antigo → test_novo
    (D-NNN), sem editar a task antiga. É a DT-011 alterada: o teste de
    rastreabilidade passa a aceitar essa troca. A matriz de Cobertura ganhou
    RN-014, RN-015, AMB-029 a AMB-040 e os casos 55 a 79.

  4. Decisão sua: como a suíte fica a partir da T-024

  Proposta (A), a que já está escrita na T-024:
  - IDs novos: a T-024 põe RN-014, RN-015 e os casos 55 a 79 em PENDENTES.
  - Dois testes-alvo: levam @unittest.expectedFailure. São o test_exemplo e o
    test_rn012 com 238.10, este último por substituição.
  - Efeito: a suíte fica verde a cada commit, com o aviso "expected failures".
  - Retirada do decorador: quando o teste passa, o unittest acusa "sucesso
    inesperado" e a suíte falha. Isso obriga a tirar o decorador na task certa.
  - Quando volta a ficar verde:
    - na T-029, cai uma das duas;
    - na T-032, PENDENTES fica vazia e a suíte fica totalmente verde;
    - a T-033 fecha os três exemplos.

  Alternativas:
  - (B) deixar o test_exemplo vermelho até a T-032. Quebra a regra "suíte verde
    a cada commit".
  - (C) usar skip. Fica verde, mas não avisa quando o teste passa a funcionar.

  Fico com a (A) ou prefere outra? Com a sua resposta, ajusto a T-024 se
  precisar e faço o commit docs(tasks).

  Depois desse commit, falta o export da sessão:
  /export docs/sessions/12-envelope-plan-tasks.md
  git add docs/sessions/12-envelope-plan-tasks.md && git commit -m 
  "docs(sessions): exporta sessão 12 — plan 1.2 e tasks da Fase 5 (T-024 a 
  T-034)"
✻ Sautéed for 8m 37s · done 9:24 AM

❯ Vamos seguir com a.                                                           

⏺ Bash(git add specs/001-motor-reembolso/tasks.md && git commit -q -m
      "docs(tasks): Fase 5 (T-024 a T-034) para a spec 1.2; substituição de
      teste, testes-alvo com expe…)
  ⎿  e2bd4e7 docs(tasks): Fase 5 (T-024 a T-034) para a spec 1.2; substitui
     ção de teste, testes-alvo com expectedFailure e Cobertura atualizada
     25a8d66 docs(plan): plan 1.2 baseado na spec 1.2 — política e câmbio d
     e arquivo, RN-014/RN-015, DT-006 cai, DT-013 a DT-016

⏺ Fiz o commit do tasks.md com a opção A, como estava escrita: e2bd4e7
  (docs(tasks)). O do plan já estava feito: 25a8d66 (docs(plan)).

  Falta fechar a sessão:

  /export docs/sessions/12-envelope-plan-tasks.md

  git add docs/sessions/12-envelope-plan-tasks.md && git commit -m 
  "docs(sessions): exporta sessão 12 — plan 1.2 e tasks da Fase 5 (T-024 a 
  T-034)"

  A próxima sessão começa pela T-024.

✻ Crunched for 9s · done 9:28 AM