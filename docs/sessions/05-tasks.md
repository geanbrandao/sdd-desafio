▗ ▗   ▖ ▖  Claude Code v2.1.326
           Opus 5.5 · Claude Pro
 ▘▘   ▝▝   ~/IdeaProjects/sdd-desafio


❯ /clear                                                                        

❯ Leia CLAUDE.md, RUBRICA.md (critério 2), specs/001-motor-reembolso/spec.md,   
    DECISIONS.md, plan.md e tasks.md (template). Não leia docs/sessions/ nem    
    docs/ORQUESTRACAO.md. Não escreva código.                                   
                                                                                
  0. Correção do plan: o plan diz que python3 vem no macOS e exige 3.10+, mas o 
     /usr/bin/python3 do macOS é 3.9.6. Me proponha baixar o mínimo para 3.9 e  
  diga                                                                          
     o que isso muda no plan (sintaxe evitada, etc.). Se eu aprovar, atualize   
     DT-001, §7 do plan e o CLAUDE.md, com um commit docs(plan).                
  1. Escreva o tasks.md no formato do template: T-001..T-0NN, cada uma do       
  tamanho                                                                       
     de um commit, com "Atende" (RN, AMB e casos do §7) e "Aceite" (os testes   
  do                                                                            
     plan §6 que precisam passar). Fases na ordem do plan: fundação (leitura,   
  modelo,                                                                       
     CLI mínima), regras na ordem do §8, saída, CLI completa, README.           
  2. Toda RN, toda AMB e todo caso do §7 aparecem em alguma task. Preencha a    
  matriz                                                                        
     de Cobertura (regra → task → teste). Deixe a Fase 5 (envelope) vazia.      
  3. A suíte precisa ficar verde a cada commit: diga em que task entra o        
     test_rastreabilidade (DT-011) e como ele não deixa a suíte vermelha antes  
  do fim.                                                                       
  4. Se a ordem ou o tamanho de alguma task depender de uma regra que não está  
  na                                                                            
     spec, pare e me diga.                                                      
  5. Commit docs(tasks). Me lembre do /export docs/sessions/05-tasks.md e do    
  commit                                                                        
     docs(sessions).                                                            

  Read 3 files, listed 1 directory · 1 failed (ctrl+o to expand)

⏺ Li tudo o que foi pedido. Antes de propor o item 0, vou conferir no Python 3.9
  do macOS se as duas escolhas do plan que dependem do módulo json funcionam
  lá.

⏺ Bash(/usr/bin/python3 --version; which -a python3; /usr/bin/python3 - <<'EOF'
      import json, json.scanner, json.decoder…)
  ⎿  Python 3.9.6
     /opt/homebrew/bin/python3
     /usr/bin/python3
     … +4 lines (ctrl+o to expand)

⏺ Conferido no /usr/bin/python3 (3.9.6): a leitura dos números como texto
  funciona ('33.330', '4.5e1', '89' chegam como texto),
  json.scanner.py_make_scanner existe, o argparse aceita allow_abbrev e o
  formato R$ com Decimal funciona. Nenhuma decisão técnica do plan depende de
  3.10. Só um detalhe: neste Mac, python3 aponta para o Homebrew
  (/opt/homebrew/bin/python3), não para o 3.9 do sistema.

  Item 0: baixar o mínimo para Python 3.9

  Proposta: exigir Python 3.9+, que é o /usr/bin/python3 que vem com as Command
  Line Tools do macOS. O motivo continua sendo o do DT-001: o README tem que
  rodar sem nenhum ajuste.

  O que muda no plan:

  1. DT-001 e §1 (linha Linguagem): "Python 3.10+" passa a ser "Python 3.9+". O
     contexto ganha uma frase: o /usr/bin/python3 do macOS é 3.9.6. A
     consequência ganha outra: o 3.9 já não recebe atualizações desde out/2025,
     mas isso pesa pouco porque o projeto usa só a biblioteca padrão e não roda
     como serviço.
  2. Sintaxe que não vamos usar (lista nova no DT-001 e uma linha no CLAUDE.md):
     - X | Y em tipos. Usamos Optional[X] / Union[X, Y] do typing. Também não
       vale isinstance(v, A | B); nesse caso vai uma tupla.
     - match/case.
     - @dataclass(slots=..., kw_only=...), zip(strict=...), typing.TypeAlias.
     - vários with (...) entre parênteses.
     - TestCase.enterContext (é do 3.11).
     - list[str] e dict[str, str] continuam valendo, porque funcionam no 3.9.
  3. §7 Riscos:
     - A linha "Python < 3.10" vira "< 3.9".
     - Linha nova: "um recurso do 3.10+ entra por descuido", com probabilidade
       média, porque o python3 daqui é o do Homebrew. Mitigação: rodar a suíte
       com /usr/bin/python3 -m unittest antes de cada commit.
     - A tabela do §3 usa X | None só como notação, e isso fica como está.
  4. CLAUDE.md: a linha da Stack passa para 3.9+, entra a regra de sintaxe e o
     comando de teste vira /usr/bin/python3 -m unittest (ou python3, quando for
     3.9).

  O DT-009 não muda: o fromisoformat continua descartado, e no 3.9 ele é ainda
  mais restrito.

  Aprova? Com o seu ok, faço o commit docs(plan) e sigo para o tasks.md (itens
  1–5).

✻ Brewed for 42s · done Friday 4:20 PM

※ recap: Estamos escrevendo o tasks.md e, antes disso, corrigindo o plan para exigir Python 3.9+, que é a versão que vem no macOS. Falta só o seu ok à proposta: com ele, atualizo DT-001, §7 e CLAUDE.md, faço o commit docs(plan) e sigo para as tasks.

❯ ok                                                                            

⏺ Bash(python3 - <<'EOF'
      import re…)
  ⎿  CLAUDE.md:53:- Linguagem: Python 3.10+, **só biblioteca padrão** (sem
     pip, sem venv). Por quê: `plan.md` DT-001.
     specs/001-motor-reembolso/plan.md:15:| Linguagem | Python 3.9+, **só b
     … +24 lines (ctrl+o to expand)
  ⎿  Updated specs/001-motor-reembolso/plan.md +19 -7
      1  # Plano Técnico — Motor de Cálculo de Reembolso
      2 
      3 -**Versão:** 1.0 · **Baseado na spec:** 1.1 (até D-016)          
      3 +**Versão:** 1.1 · **Baseado na spec:** 1.1 (até D-016)          
      4 
      5  > Aqui mora o COMO. Este arquivo pode e deve falar de linguagem,
          biblioteca e
      6  > arquitetura. O que ele **não** pode é introduzir regra de negó
         cio nova — se
     ...
      12 
      13  | Escolha | O quê | Por quê | O que descartei e por quê |
      14  |---|---|---|---|
      15 -| Linguagem | Python 3.10+, **só biblioteca padrão** | `python3
         -` já vem no macOS e na maioria dos Linux; sem `pip`, sem venv: 
         -o README roda sem ajuste (rubrica, critério 5) | Kotlin/JVM: ex
         -ige JDK 17+ e rede para baixar dependências na primeira execuçã
         -o. Node 22: sem tipo decimal nativo e a leitura do número como 
         -escrito (`context.source`) só existe a partir do Node 21. Go (d
         -ireto ou via Docker): exige Go ou Docker no avaliador, e Docker
         - obriga a montar volumes para os caminhos de `--input`/`--outpu
         -t` (DT-001) |                                                  
      15 +| Linguagem | Python 3.9+, **só biblioteca padrão** | `python3`
         + já vem no macOS (`/usr/bin/python3`, 3.9.6) e na maioria dos L
         +inux; sem `pip`, sem venv: o README roda sem ajuste (rubrica, c
         +ritério 5) | Kotlin/JVM: exige JDK 17+ e rede para baixar depen
         +dências na primeira execução. Node 22: sem tipo decimal nativo 
         +e a leitura do número como escrito (`context.source`) só existe
         + a partir do Node 21. Go (direto ou via Docker): exige Go ou Do
         +cker no avaliador, e Docker obriga a montar volumes para os cam
         +inhos de `--input`/`--output` (DT-001) |                       
      16  | Testes | `unittest` (biblioteca padrão) | `python3 -m unittes
          t` sem instalar nada | `pytest`: mais ergonômico, mas é dependê
          ncia externa |
      17  | Parsing/validação | módulo `json` com leitura do número como
          texto e captura do texto exato de cada valor (DT-002, DT-004);
          validação escrita à mão, campo a campo, na ordem da spec | as m
          ensagens e a ordem dos motivos são definidas pela spec (RN-001,
           RN-007); uma biblioteca de schema imporia mensagens e ordem pr
          óprias | `jsonschema`/`pydantic`: dependência externa, mensagen
          s próprias, ordem de erros não controlável |
      18  | Aritmética monetária | `decimal.Decimal` construído a partir
          do **texto** do número no arquivo; nunca `float` | exato ao cen
          tavo (AMB-026, complemento): 5.12 + 71.51 + 23.37 == 100.00 | `
          float`: 5.12 + 71.51 + 23.37 = 100.00000000000001, que é "acima
           de R$ 100,00" e recusaria a data do caso 49. Centavos em `int`
          : também exato, mas exige converter o texto à mão; o `Decimal`
          lê o texto direto (DT-003) |
     ...
      131 
      132  ## 5. Decisões técnicas
      133 
      134 -### DT-001 — Python 3.10+ só com biblioteca padrão            
      134 +### DT-001 — Python 3.9+ só com biblioteca padrão             
      135 
      136  **Contexto:** o README precisa rodar sem ajuste manual (rubric
           a, critério 5). O
      137 -avaliador roda o sistema e os testes na máquina dele.         
      138 -**Decisão:** Python 3.10+, sem nenhuma dependência externa.   
      137 +avaliador roda o sistema e os testes na máquina dele. O `/usr/
          +bin/python3` do                                               
      138 +macOS (Command Line Tools) é o 3.9.6.                         
      139 +**Decisão:** Python 3.9+, sem nenhuma dependência externa. Sin
          +taxe e recursos                                               
      140 +posteriores ao 3.9 não são usados:                            
      141 +- `X | Y` em tipos: usar `Optional[X]` / `Union[X, Y]` do `typ
          +ing`; em                                                      
      142 +  `isinstance`, tupla de tipos;                               
      143 +- `match`/`case`;                                             
      144 +- `@dataclass(slots=..., kw_only=...)`, `zip(strict=...)`, `ty
          +ping.TypeAlias`;                                              
      145 +- vários gerenciadores num `with (...)` entre parênteses;     
      146 +- `TestCase.enterContext` (3.11).                             
      147 +                                                              
      148 +`list[str]` e `dict[str, str]` valem (3.9).                   
      149  **Alternativa descartada:** Kotlin/JVM, porque exige JDK e red
           e no primeiro
      150  build. Node 22, porque não tem decimal nativo e a leitura do t
           exto do número
      151  depende do Node 21+. Go, porque exige Go instalado; via Docker
           , troca isso por
      152  exigir Docker e montar volumes para `--input`/`--output`, uma
           camada a mais
     … +16 lines (ctrl+o to expand)

⏺ Bash(sed -n 50,60p CLAUDE.md)
  ⎿  ## Stack e comandos

     - Linguagem: Python 3.10+, **só biblioteca padrão** (sem pip, sem venv
     … +11 lines (ctrl+o to expand)

⏺ Bash(python3 - <<'EOF'
      p='CLAUDE.md'…)
  ⎿  d512716 docs(plan): baixa o mínimo para Python 3.9 (DT-001, §7, CLAUDE
     .md)
  ⎿  Updated CLAUDE.md +5 -2
      50 
      51  ## Stack e comandos
      52 
      53 -- Linguagem: Python 3.10+, **só biblioteca padrão** (sem pip, s
         -em venv). Por quê: `plan.md` DT-001.                           
      53 +- Linguagem: Python 3.9+ (o `/usr/bin/python3` do macOS), **só 
         +biblioteca padrão**                                            
      54 +  (sem pip, sem venv). Por quê: `plan.md` DT-001. Nada posterio
         +r ao 3.9: sem `X | Y`                                          
      55 +  em tipos (usar `Optional`/`Union`), sem `match`, sem `datacla
         +ss(slots=/kw_only=)`,                                          
      56 +  sem `zip(strict=)`, sem `with (...)` entre parênteses, sem `e
         +nterContext`.                                                  
      57  - Rodar: `python3 -m reembolso calcular --input exemplos/despes
          as-exemplo.json --output resultado.json`
      55 -- Testes: `python3 -m unittest`                                
      58 +- Testes: `/usr/bin/python3 -m unittest` (garante o 3.9; aqui `
         +python3` é o do Homebrew)                                      
      59  - Lint/format: sem ferramenta externa (evita dependência); PEP
          8 por convenção, anotações de tipo em tudo.
      60 
      61  ## Convenções de código

⏺ Plan e CLAUDE.md atualizados (d512716). Agora vou escrever o tasks.md.

⏺ Write(specs/001-motor-reembolso/tasks.md)
  ⎿  Added 395 lines, removed 21 lines
        1  # Tasks — Motor de Cálculo de Reembolso
        2 
        3 +**Baseado em:** spec 1.1 (até D-016) · plan 1.1               
        4 +                                                              
        5  > Cada task é pequena o bastante para virar **um commit**. Se
           você não consegue
        6  > descrever o critério de aceite como "o teste X passa", a tas
           k está grande demais.
        7  >
        8  > Marque `[x]` conforme conclui — ao longo do caminho, não tud
           o no fim. O histórico
        9  > de quando cada task foi marcada é lido na correção.
       10 
        9 -**Formato do commit:** `feat(T-003): <descrição>` · `test(T-00
          -3): <descrição>`                                              
       11 +**Formato do commit:** `feat(T-003): <descrição>` · `test(T-00
          +3): <descrição>` ·                                            
       12 +`docs(T-022): <descrição>` (README)                           
       13 
       14 +**Regras deste arquivo:**                                     
       15 +                                                              
       16 +- **Suíte verde a cada commit:** `/usr/bin/python3 -m unittest
          +` passa antes de                                              
       17 +  cada commit (plan DT-001, §7).                              
       18 +- **Nomes de teste:** `test_<id>_<o que verifica>` (plan §6). 
          +Os nomes do                                                   
       19 +  **Aceite** são o contrato: o teste entra com esse nome.     
       20 +- **Casos do §7 ficam na task da regra.** Os casos de borda do
          + §7 não formam uma                                            
       21 +  fase própria (o template sugeria isso). Cada caso entra na t
          +ask da regra que ele                                          
       22 +  exercita, junto com a implementação, para a suíte ficar verd
          +e sem teste                                                   
       23 +  pendente.                                                   
       24 +- **Aceite que depende de regra posterior:** quando um item de
          + Aceite de uma RN                                             
       25 +  só pode ser observado depois de uma regra que vem mais tarde
          + no §8 (ex.: "d-014                                           
       26 +  reembolsa R$ 60,00" depende do limite da RN-009), o teste en
          +tra na task que                                               
       27 +  completa a dependência. O nome continua com o prefixo da RN 
          +original                                                      
       28 +  (`test_rn004_...`), então a busca pela regra o encontra.    
       29 +- **Rastreabilidade automática (DT-011):** `test_rastreabilida
          +de.py` entra na                                               
       30 +  T-001 com uma lista `PENDENTES` que traz todas as RN do §5 e
          + todos os casos do                                            
       31 +  §7. Ele falha em três situações:                            
       32 +  1. uma RN ou um caso não tem teste e também não está em `PEN
          +DENTES`;                                                      
       33 +  2. um item de `PENDENTES` já tem teste (cada task tira da li
          +sta o que passou a                                            
       34 +     testar);                                                 
       35 +  3. `PENDENTES` cita um ID que não existe na spec.           
       36 +                                                              
       37 +  A lista só encolhe, e cada task tira dela os seus IDs no mes
          +mo commit. A                                                  
       38 +  T-021 esvazia a lista. Depois disso, o teste falha para qual
          +quer RN ou caso                                               
       39 +  novo da spec sem teste. No envelope, a primeira task nova põ
          +e os IDs novos em                                             
       40 +  `PENDENTES`.                                                
       41 +                                                              
       42  ---
       43 
       44  ## Fase 1 — Fundação
       45 
       15 -- [ ] **T-001** — <o que faz>                                 
       16 -  - **Atende:** RN-001                                        
       17 -  - **Aceite:** <o teste que precisa passar>                  
       18 -  - **Commit:** `<hash preenchido depois>`                    
       46 +- [ ] **T-001** — Esqueleto do pacote e teste de rastreabilida
          +de                                                            
       47 +  - `reembolso/__init__.py`, `tests/__init__.py`,             
       48 +    `tests/test_rastreabilidade.py` com `PENDENTES` contendo R
          +N-001…RN-013 e os                                             
       49 +    casos 1…54.                                               
       50 +  - **Atende:** plan DT-011 (rubrica, critério 2)             
       51 +  - **Aceite:** `test_dt011_toda_rn_e_caso_tem_teste_ou_esta_p
          +endente`,                                                     
       52 +    `test_dt011_pendente_com_teste_sai_da_lista`,             
       53 +    `test_dt011_pendentes_existem_na_spec`                    
       54 +  - **Commit:**                                               
       55 
       20 -- [ ] **T-002** — <...>                                       
       21 -  - **Atende:**                                               
       22 -  - **Aceite:**                                               
       56 +- [ ] **T-002** — Leitura: número como texto e texto-fonte dos
          + valores                                                      
       57 +  - `leitura.py` + `NumeroLido`, `ObjetoLido`, `Ilegivel` (pla
          +n §3, DT-002,                                                 
       58 +    DT-004). Ilegível: inexistente, sem leitura, não UTF-8, JS
          +ON inválido,                                                  
       59 +    `NaN`/`Infinity`, raiz não objeto.                        
       60 +  - **Atende:** RN-001 (item 1), AMB-028 (decisão 1), AMB-026 
          +(base: valor como                                             
       61 +    escrito), AMB-025 (base: texto exato do valor)            
       62 +  - **Aceite:** `test_dt002_numero_lido_como_texto`,          
       63 +    `test_dt004_fonte_exata_de_valor`, `test_rn001_arquivo_ine
          +xistente_ilegivel`,                                           
       64 +    `test_rn001_json_invalido_ilegivel`, `test_rn001_nan_e_inf
          +inity_ilegivel`,                                              
       65 +    `test_rn001_arquivo_nao_utf8_ilegivel`, `test_rn001_raiz_n
          +ao_objeto_ilegivel`                                           
       66    - **Commit:**
       67 
       25 -## Fase 2 — Regras de negócio                                 
       68 +- [ ] **T-003** — Modelo e motor com o passo 1 mínimo         
       69 +  - `modelo.py` (estruturas do plan §3), `motor.processar` cha
          +mando os passos do                                            
       70 +    §8, por enquanto só `Ilegivel` → `EntradaInvalida`; `mensa
          +gens.py` com a                                                
       71 +    primeira mensagem; apoio de teste que lê um JSON em texto 
          +e chama o motor.                                              
       72 +  - **Atende:** RN-001 (item 1), §8 (passo 1)                 
       73 +  - **Aceite:** `test_caso18_arquivo_nao_json_ilegivel`       
       74 +  - **Commit:**                                               
       75 
       27 -- [ ] **T-00N** — <...>                                       
       28 -  - **Atende:** RN-00X, AMB-00Y                               
       29 -  - **Aceite:**                                               
       76 +- [ ] **T-004** — CLI mínima e escrita da saída de entrada inv
          +álida                                                         
       77 +  - `__main__.py`, `cli.py` (`calcular --input --output`), `es
          +crita.py` só para o                                           
       78 +    §4.2. Entrada válida ainda não é gravada (T-019).         
       79 +  - **Atende:** RN-001 (Aceite: entrada inexistente), AMB-016 
          +(decisão 1),                                                  
       80 +    AMB-028 (decisões 1 e 3), §4.2                            
       81 +  - **Aceite:** `test_caso52_entrada_inexistente_grava_ilegive
          +l_sucesso`,                                                   
       82 +    `test_rn001_entrada_inexistente_grava_saida_e_termina_com_
          +sucesso`                                                      
       83    - **Commit:**
       84 
       32 -## Fase 3 — Casos de borda                                    
       85 +## Fase 2 — Regras de negócio (na ordem do §8)                
       86 
       34 -- [ ] **T-00N** — <...>                                       
       87 +- [ ] **T-005** — RN-001 itens 2 a 4: colaborador e período (p
          +resença e formato)                                            
       88 +  - `validacao_entrada.py`, datas pelo DT-009.                
       89 +  - **Atende:** RN-001, AMB-016, AMB-020, AMB-021, AMB-024, AM
          +B-025; casos 16, 39,                                          
       90 +    41, 46, 47                                                
       91 +  - **Aceite:** `test_rn001_sem_colaborador_e_periodo_informa_
          +so_colaborador`,                                              
       92 +    `test_rn001_nome_vazio_invalido`, `test_rn001_nome_nulo_au
          +sente`,                                                       
       93 +    `test_rn001_nome_so_espacos_invalido`, `test_rn001_presenc
          +a_antes_do_tipo`,                                             
       94 +    `test_rn001_ordem_da_tabela_nao_do_arquivo`, `test_rn001_p
          +eriodo_nulo_ausente`,                                         
       95 +    `test_rn001_inicio_31_de_fevereiro_invalido`,             
       96 +    `test_rn001_inicio_numero_citado_como_no_arquivo`,        
       97 +    `test_rn001_competencia_true_citada_como_no_arquivo`,     
       98 +    `test_rn001_fim_lista_citada_como_no_arquivo`,            
       99 +    `test_dt009_data_rejeita_formatos_iso_alternativos`,      
      100 +    `test_caso16_varios_erros_informa_so_o_primeiro`,         
      101 +    `test_caso39_nome_nulo_ausente`, `test_caso41_nome_so_espa
          +co_invalido`,                                                 
      102 +    `test_caso46_ausente_antes_de_invalido`, `test_caso47_inic
          +io_numero`                                                    
      103 +  - **Commit:**                                               
      104 
       36 -## Fase 4 — Saída e CLI                                       
      105 +- [ ] **T-006** — RN-001 itens 5 a 7: coerência do período e l
          +ista de despesas                                              
      106 +  - **Atende:** RN-001, AMB-009 (complemento), AMB-016; casos 
          +14, 15, 17                                                    
      107 +  - **Aceite:** `test_rn001_inicio_fora_da_competencia`,      
      108 +    `test_rn001_fim_fora_da_competencia`, `test_rn001_inicio_p
          +osterior_ao_fim`,                                             
      109 +    `test_rn001_despesas_ausente`, `test_rn001_despesas_vazia`
          +,                                                             
      110 +    `test_rn001_entrada_valida_copia_colaborador_e_periodo`,  
      111 +    `test_caso14_inicio_fora_da_competencia`, `test_caso15_ini
          +cio_depois_do_fim`,                                           
      112 +    `test_caso17_lista_vazia`                                 
      113 +  - **Commit:**                                               
      114 
       38 -- [ ] **T-00N** — <...>                                       
      115 +- [ ] **T-007** — RN-002: despesa não-objeto e campos de texto
          +, data e nota                                                 
      116 +  - `recusa_individual.py` com `id`, `data`, `categoria`, `des
          +cricao`,                                                      
      117 +    `fornecedor`, `tem_nota_fiscal`; `AvaliacaoDespesa` com `p
          +osicao` e                                                     
      118 +    `id_saida`; `despesas_recusadas` na ordem da entrada; mens
          +agens de formato da                                           
      119 +    tabela da RN-007.                                         
      120 +  - **Atende:** RN-002, RN-007 (mensagens de formato), AMB-012
          +, AMB-018,                                                    
      121 +    AMB-020, AMB-021; casos 23, 26, 38, 40, 42                
      122 +  - **Aceite:** `test_rn002_despesa_nao_objeto_so_fora_do_form
          +ato`,                                                         
      123 +    `test_rn002_tem_nota_nulo_ausente_sem_assumir`,           
      124 +    `test_rn002_tem_nota_numero_tipo_invalido`,               
      125 +    `test_rn002_id_nulo_ausente_saida_null`,                  
      126 +    `test_rn002_descricao_so_espacos_vazio`,                  
      127 +    `test_rn002_fornecedor_tab_e_quebra_vazio`,               
      128 +    `test_rn002_id_so_espacos_vazio_saida_null`,              
      129 +    `test_rn002_sem_id_na_posicao_3`,                         
      130 +    `test_caso23_nota_ausente_nao_assume`, `test_caso26_id_aus
          +ente_posicao_3`,                                              
      131 +    `test_caso38_nota_nula_ausente`, `test_caso40_descricao_so
          +_espacos`,                                                    
      132 +    `test_caso42_fornecedor_tab_e_quebra`                     
      133 +  - **Commit:**                                               
      134 
      135 +- [ ] **T-008** — RN-002: valor (negativo, zero, casas como es
          +critas, expoente, tipo)                                       
      136 +  - **Atende:** RN-002, AMB-012, AMB-014, AMB-017, AMB-026 (ca
          +sas e                                                         
      137 +    complemento 2); casos 19, 21, 22, 25, 48, 50              
      138 +  - **Aceite:** `test_rn002_d009_valor_negativo`,             
      139 +    `test_rn002_d011_mais_de_duas_casas`,                     
      140 +    `test_rn002_valores_54_9_54_90_89_validos`,               
      141 +    `test_rn002_33_330_casas_como_escritas`, `test_rn002_expoe
          +nte_tipo_invalido`,                                           
      142 +    `test_rn002_varios_motivos_em_ordem`, `test_rn002_valor_te
          +xto_tipo_invalido`,                                           
      143 +    `test_rn002_valor_booleano_tipo_invalido`,                
      144 +    `test_rn002_negativo_e_casas_nessa_ordem`,                
      145 +    `test_caso19_valor_zero`, `test_caso21_tres_casas_sem_arre
          +dondar`,                                                      
      146 +    `test_caso22_valor_como_texto`, `test_caso25_varios_erros_
          +em_ordem`,                                                    
      147 +    `test_caso48_zero_a_direita_terceira_casa`, `test_caso50_v
          +alor_com_expoente`                                            
      148 +  - **Commit:**                                               
      149 +                                                              
      150 +- [ ] **T-009** — RN-003: id repetido                         
      151 +  - **Atende:** RN-003, AMB-018 (decisão 2), AMB-019 (decisão 
          +3, complemento),                                              
      152 +    AMB-022; casos 27, 44                                     
      153 +  - **Aceite:** `test_rn003_mesmo_id_com_erro_de_formato_na_pr
          +imeira`,                                                      
      154 +    `test_rn003_caixa_e_espaco_sao_o_mesmo_id`,               
      155 +    `test_rn002_id_so_espacos_fora_do_id_repetido`,           
      156 +    `test_caso27_id_repetido_conteudo_diferente`,             
      157 +    `test_caso44_id_repetido_caixa_e_espaco`                  
      158 +  - **Commit:**                                               
      159 +                                                              
      160 +- [ ] **T-010** — RN-004: categoria reconhecida, com `politica
          +.py`                                                          
      161 +  - `politica.py` com `LIMITE_DIARIO` e `CATEGORIAS_ACEITAS` (
          +plan §4).                                                     
      162 +  - **Atende:** RN-004, AMB-013, AMB-021 (complemento); casos 
          +35, 36, 43                                                    
      163 +  - **Aceite:** `test_rn004_espacos_e_maiusculas_reconhecida`,
      164 +    `test_rn004_quebra_de_linha_e_tabulacao_nas_pontas`,      
      165 +    `test_rn004_acento_nao_reconhecida`, `test_rn004_d005_cowo
          +rking`,                                                       
      166 +    `test_caso35_categoria_com_acento`, `test_caso36_categoria
          +_espacos_maiusculas`,                                         
      167 +    `test_caso43_categoria_quebra_de_linha`                   
      168 +  - **Commit:**                                               
      169 +                                                              
      170 +- [ ] **T-011** — RN-005: período de competência              
      171 +  - **Atende:** RN-005, AMB-009; casos 12, 13, 24             
      172 +  - **Aceite:** `test_rn005_d008_fora_do_periodo`,            
      173 +    `test_rn005_d014_ultimo_dia_aceito`, `test_rn005_subperiod
          +o`,                                                           
      174 +    `test_caso12_ultimo_dia_do_periodo`, `test_caso13_subperio
          +do_do_mes`,                                                   
      175 +    `test_caso24_data_inexistente_sem_periodo`                
      176 +  - **Commit:**                                               
      177 +                                                              
      178 +- [ ] **T-012** — RN-006: duplicatas (algoritmo do DT-012)    
      179 +  - **Atende:** RN-006, AMB-011, AMB-019 (decisões 2 e 3), AMB
          +-022 (id                                                      
      180 +    diferente), AMB-027; casos 28, 29, 30, 31, 32, 33, 34, 51 
      181 +  - **Aceite:** `test_rn006_d003_d004_nao_sao_duplicatas`,    
      182 +    `test_rn006_categoria_com_caixa_e_espaco`, `test_rn006_val
          +or_45_e_45_00`,                                               
      183 +    `test_rn006_descricao_com_caixa_diferente_nao`,           
      184 +    `test_rn006_x_y_x_id_repetido_e_duplicata`,               
      185 +    `test_rn006_negativas_identicas_sem_duplicata`,           
      186 +    `test_rn003_conteudo_identico_id_repetido_nao_duplicata`, 
      187 +    `test_caso28_id_repetido_conteudo_igual`, `test_caso29_dup
          +licata`,                                                      
      188 +    `test_caso30_duplicata_categoria_caixa`, `test_caso31_dupl
          +icata_45_e_45_00`,                                            
      189 +    `test_caso32_descricao_caixa_nao_duplicata`,              
      190 +    `test_caso33_duplicatas_com_erro_de_formato`,             
      191 +    `test_caso34_duplicata_fora_do_periodo`,                  
      192 +    `test_caso51_id_repetido_e_duplicata`                     
      193 +  - **Commit:**                                               
      194 +                                                              
      195 +- [ ] **T-013** — RN-007: recusa individual (ordem dos motivos
          +, dependências, separação)                                    
      196 +  - **Atende:** RN-007, AMB-015, AMB-019 (decisão 1); caso 37 
      197 +  - **Aceite:** `test_rn007_coworking_de_abril_categoria_e_per
          +iodo`,                                                        
      198 +    `test_rn007_data_invalida_e_coworking_sem_periodo`,       
      199 +    `test_rn007_ordem_completa_dos_motivos`, `test_rn007_mensa
          +gens_da_tabela`,                                              
      200 +    `test_caso37_categoria_e_periodo_errados`                 
      201 +  - **Commit:**                                               
      202 +                                                              
      203 +- [ ] **T-014** — RN-008: grupos por data e categoria e nota f
          +iscal por data                                                
      204 +  - `calculo.py`: forma os grupos (RN-009, 1ª frase) e aplica 
          +a RN-008;                                                     
      205 +    `LIMIAR_NOTA_FISCAL` em `politica.py`.                    
      206 +  - **Atende:** RN-008, AMB-004, AMB-005, AMB-006; casos 2, 3,
          + 4                                                            
      207 +  - **Aceite:** `test_rn008_0607_soma_200_01_sem_nota_recusado
          +`,                                                            
      208 +    `test_rn008_transporte_100_01_sem_nota_recusado`,         
      209 +    `test_rn008_cruza_categorias_dois_grupos_recusados`,      
      210 +    `test_rn008_d013_hospedagem_sem_nota_recusado`,           
      211 +    `test_caso02_nota_em_100_01`, `test_caso03_soma_cruza_cate
          +gorias`,                                                      
      212 +    `test_caso04_soma_usa_valor_informado`                    
      213 +  - **Commit:**                                               
      214 +                                                              
      215 +- [ ] **T-015** — RN-009: limite diário por data e categoria  
      216 +  - Entram também os itens de Aceite de RN anteriores que depe
          +ndem do limite.                                               
      217 +  - **Atende:** RN-009, AMB-001, AMB-002, AMB-007, AMB-026 (ex
          +atidão), AMB-015;                                             
      218 +    Aceites dependentes de RN-002, RN-004, RN-006, RN-007, RN-
          +008; casos 1, 5, 6,                                           
      219 +    7, 8, 9, 20, 49                                           
      220 +  - **Aceite:** `test_rn009_dois_almocos_70_parcial_60`,      
      221 +    `test_rn009_alimentacao_60_exatos_integral`,              
      222 +    `test_rn009_d010_hospedagem_480_parcial_250`,             
      223 +    `test_rn009_duas_hospedagens_mesma_data_um_grupo`,        
      224 +    `test_rn009_limites_independentes_por_categoria`,         
      225 +    `test_rn008_0307_nota_exigida_e_presente_reembolsa_60`,   
      226 +    `test_rn008_transporte_100_sem_nota_parcial_80`,          
      227 +    `test_rn004_d014_maiusculas_grupo_alimentacao_60`,        
      228 +    `test_rn006_d006_d007_data_reembolsa_54_90`,              
      229 +    `test_rn007_coworking_fora_da_soma_almoco_60`,            
      230 +    `test_rn002_d009_negativo_nao_abate`,                     
      231 +    `test_caso01_nota_em_exatamente_100`, `test_caso05_recusad
          +a_fora_da_soma`,                                              
      232 +    `test_caso06_soma_no_limite`, `test_caso07_varios_itens_ac
          +ima_do_limite`,                                               
      233 +    `test_caso08_hospedagem_varias_diarias`, `test_caso09_duas
          +_hospedagens`,                                                
      234 +    `test_caso20_estorno_nao_abate`, `test_caso49_soma_exata_1
          +00_nao_exige_nota`                                            
      235 +  - **Commit:**                                               
      236 +                                                              
      237 +- [ ] **T-016** — RN-010 e RN-013: sem ampliação por viagem, d
          +ia da semana indiferente                                      
      238 +  - Regras por ausência: nenhum código novo, só testes (`test(
          +T-016)`).                                                     
      239 +  - **Atende:** RN-010, RN-013, AMB-008, AMB-010; casos 10, 11
      240 +  - **Aceite:** `test_rn010_hospedagem_nao_amplia_alimentacao`
          +,                                                             
      241 +    `test_rn010_politica_sem_ampliacao`, `test_rn013_d012_saba
          +do_integral`,                                                 
      242 +    `test_caso10_viagem_nao_amplia`, `test_caso11_fim_de_seman
          +a`                                                            
      243 +  - **Commit:**                                               
      244 +                                                              
      245 +## Fase 3 — Saída                                             
      246 +                                                              
      247 +- [ ] **T-017** — RN-011: justificativas e formato `R$`       
      248 +  - `formatacao.py` (DT-008) e as três frases em `mensagens.py
          +`.                                                            
      249 +  - **Atende:** RN-011, AMB-002, AMB-003, AMB-023; caso 45    
      250 +  - **Aceite:** `test_rn011_justificativa_integral`,          
      251 +    `test_rn011_justificativa_parcial`,                       
      252 +    `test_rn011_justificativa_recusado_ids_da_data_em_ordem`, 
      253 +    `test_rn011_hospedagem_1480_formato_com_milhar`,          
      254 +    `test_caso45_valor_de_mil_na_justificativa`               
      255 +  - **Commit:**                                               
      256 +                                                              
      257 +- [ ] **T-018** — RN-012: total, completude e ordem dos grupos
      258 +  - `resultado.py`: total, ordem dos grupos e das despesas (§4
          +.3).                                                          
      259 +  - **Atende:** RN-012, §4.3 (ordem dos grupos e das despesas)
      260 +  - **Aceite:** `test_rn012_exemplo_total_472_10_e_completude`
          +,                                                             
      261 +    `test_secao43_grupos_por_data_e_ordem_de_categoria`,      
      262 +    `test_secao43_despesas_do_grupo_na_ordem_da_entrada`      
      263 +  - **Commit:**                                               
      264 +                                                              
      265 +- [ ] **T-019** — Escrita da saída processada (DT-007)        
      266 +  - Serializador próprio: `Decimal` com duas casas, `valor` co
          +mo veio, chaves na                                            
      267 +    ordem do §4.3, UTF-8. A CLI passa a gravar entrada válida.
      268 +  - **Atende:** §4.3, RN-011 (sem valor individual por despesa
          +), AMB-023                                                    
      269 +    (números sem formatação), AMB-026 (exatidão na saída)     
      270 +  - **Aceite:** `test_dt007_saida_sem_float`,                 
      271 +    `test_dt007_valor_da_despesa_como_veio`,                  
      272 +    `test_dt007_campos_calculados_com_duas_casas`,            
      273 +    `test_dt007_chaves_na_ordem_e_utf8`,                      
      274 +    `test_rn011_grupo_sem_valor_individual`                   
      275 +  - **Commit:**                                               
      276 +                                                              
      277 +- [ ] **T-020** — Exemplo do §4.3 e invariantes do §9         
      278 +  - `test_exemplo.py`, `test_invariantes.py`, `tests/fixtures/
          +`.                                                            
      279 +  - **Atende:** §9, RN-011 (Aceite 1), RN-012                 
      280 +  - **Aceite:** `test_exemplo_saida_igual_secao_4_3`,         
      281 +    `test_criterio9_toda_despesa_aparece_uma_vez`,            
      282 +    `test_criterio9_reembolsavel_entre_zero_e_limite`,        
      283 +    `test_criterio9_mesma_entrada_mesmos_bytes`               
      284 +  - **Commit:**                                               
      285 +                                                              
      286 +## Fase 4 — CLI completa e README                             
      287 +                                                              
      288 +- [ ] **T-021** — CLI completa: códigos de término, saída não 
          +gravável, comando fora da interface                           
      289 +  - `argparse` restrito (DT-010), códigos 0/1/2, checagem de v
          +ersão no                                                      
      290 +    `__main__`. `PENDENTES` fica vazia.                       
      291 +  - **Atende:** §4, AMB-028 (decisões 2 e 3, complemento); cas
          +os 53, 54                                                     
      292 +  - **Aceite:** `test_caso53_saida_nao_gravavel_falha_sem_arqu
          +ivo`,                                                         
      293 +    `test_caso53_sem_output_falha`,                           
      294 +    `test_caso54_comando_fora_da_interface_mostra_uso_falha` (
          +sem `--input`,                                                
      295 +    argumento desconhecido, sem `calcular`, `--inp` abreviado)
          +,                                                             
      296 +    `test_dt010_entrada_invalida_termina_com_0`,              
      297 +    `test_dt011_toda_rn_e_caso_tem_teste_ou_esta_pendente` com
          + `PENDENTES` vazia                                            
      298 +  - **Commit:**                                               
      299 +                                                              
      300 +- [ ] **T-022** — README                                      
      301 +  - Requisito (Python 3.9+), comando de execução, comando de t
          +estes, mapa                                                   
      302 +    spec → plan → tasks.                                      
      303 +  - **Atende:** rubrica, critério 5 (roda pelo README)        
      304 +  - **Aceite:** os comandos do README, copiados como estão num
          + clone limpo com                                              
      305 +    `/usr/bin/python3`, gravam a saída do §4.3 e deixam a suít
          +e verde                                                       
      306 +    (`test_exemplo_saida_igual_secao_4_3`)                    
      307 +  - **Commit:**                                               
      308 +                                                              
      309  ---
      310 
      311  ## Fase 5 — Envelope (criar no Dia 2)
     ...
      317 
      318  ## Cobertura
      319 
       51 -Preencha ao fechar cada fase. É a sua própria checagem de rast
          -reabilidade — e é                                             
       52 -exatamente a matriz que a correção vai montar.                
      320 +Planejada na escrita deste arquivo e conferida ao fechar cada 
          +fase. Quando uma                                              
      321 +regra tem muitos testes, a coluna Teste lista os principais. A
          + lista completa é                                             
      322 +o Aceite da task, e `grep -rn "rnNNN\|casoNN" tests/` a encont
          +ra.                                                           
      323 
      324 +### Regras de negócio                                         
      325 +                                                              
      326  | Regra da spec | Task | Teste |
      327  |---|---|---|
       56 -| RN-001 | T-00X | `<nome do teste>` |                        
       57 -| RN-002 | | |                                                
       58 -| AMB-001 | | |                                               
      328 +| RN-001 | T-002, T-003, T-004, T-005, T-006 | `test_rn001_*` 
          +(19 testes; ex.: `test_rn001_inicio_fora_da_competencia`, `tes
          +t_rn001_presenca_antes_do_tipo`, `test_rn001_entrada_inexisten
          +te_grava_saida_e_termina_com_sucesso`) |                      
      329 +| RN-002 | T-007, T-008, T-009, T-015 | `test_rn002_*` (ex.: `
          +test_rn002_varios_motivos_em_ordem`, `test_rn002_33_330_casas_
          +como_escritas`, `test_rn002_d009_negativo_nao_abate`) |       
      330 +| RN-003 | T-009, T-012 | `test_rn003_mesmo_id_com_erro_de_for
          +mato_na_primeira`, `test_rn003_caixa_e_espaco_sao_o_mesmo_id`,
          + `test_rn003_conteudo_identico_id_repetido_nao_duplicata` |   
      331 +| RN-004 | T-010, T-015 | `test_rn004_*` (ex.: `test_rn004_ace
          +nto_nao_reconhecida`, `test_rn004_d014_maiusculas_grupo_alimen
          +tacao_60`) |                                                  
      332 +| RN-005 | T-011 | `test_rn005_d008_fora_do_periodo`, `test_rn
          +005_d014_ultimo_dia_aceito`, `test_rn005_subperiodo` |        
      333 +| RN-006 | T-012, T-015 | `test_rn006_*` (ex.: `test_rn006_x_y
          +_x_id_repetido_e_duplicata`, `test_rn006_d006_d007_data_reembo
          +lsa_54_90`) |                                                 
      334 +| RN-007 | T-007, T-013, T-015 | `test_rn007_ordem_completa_do
          +s_motivos`, `test_rn007_mensagens_da_tabela`, `test_rn007_cowo
          +rking_fora_da_soma_almoco_60` |                               
      335 +| RN-008 | T-014, T-015 | `test_rn008_*` (ex.: `test_rn008_cru
          +za_categorias_dois_grupos_recusados`, `test_rn008_transporte_1
          +00_sem_nota_parcial_80`) |                                    
      336 +| RN-009 | T-014, T-015 | `test_rn009_*` (ex.: `test_rn009_dua
          +s_hospedagens_mesma_data_um_grupo`, `test_rn009_limites_indepe
          +ndentes_por_categoria`) |                                     
      337 +| RN-010 | T-016 | `test_rn010_hospedagem_nao_amplia_alimentac
          +ao`, `test_rn010_politica_sem_ampliacao` |                    
      338 +| RN-011 | T-017, T-019, T-020 | `test_rn011_justificativa_*`,
          + `test_rn011_hospedagem_1480_formato_com_milhar`, `test_rn011_
          +grupo_sem_valor_individual`, `test_exemplo_saida_igual_secao_4
          +_3` |                                                         
      339 +| RN-012 | T-018, T-020 | `test_rn012_exemplo_total_472_10_e_c
          +ompletude`, `test_criterio9_toda_despesa_aparece_uma_vez` |   
      340 +| RN-013 | T-016 | `test_rn013_d012_sabado_integral` |        
      341 +                                                              
      342 +### Ambiguidades                                              
      343 +                                                              
      344 +| Regra da spec | Task | Teste |                              
      345 +|---|---|---|                                                 
      346 +| AMB-001 | T-015 | `test_rn009_dois_almocos_70_parcial_60`, `
          +test_rn009_limites_independentes_por_categoria` |             
      347 +| AMB-002 | T-015, T-017 | `test_caso07_varios_itens_acima_do_
          +limite`, `test_rn011_justificativa_parcial` |                 
      348 +| AMB-003 | T-017, T-019 | `test_rn011_grupo_sem_valor_individ
          +ual` |                                                        
      349 +| AMB-004 | T-014, T-015 | `test_caso01_nota_em_exatamente_100
          +`, `test_caso02_nota_em_100_01` |                             
      350 +| AMB-005 | T-014, T-015 | `test_caso03_soma_cruza_categorias`
          +, `test_caso04_soma_usa_valor_informado`, `test_rn008_0307_not
          +a_exigida_e_presente_reembolsa_60` |                          
      351 +| AMB-006 | T-014 | `test_rn008_cruza_categorias_dois_grupos_r
          +ecusados` |                                                   
      352 +| AMB-007 | T-015 | `test_rn009_d010_hospedagem_480_parcial_25
          +0`, `test_rn009_duas_hospedagens_mesma_data_um_grupo` |       
      353 +| AMB-008 | T-016 | `test_rn010_hospedagem_nao_amplia_alimenta
          +cao`, `test_rn010_politica_sem_ampliacao` |                   
      354 +| AMB-009 | T-006, T-011 | `test_rn001_inicio_fora_da_competen
          +cia`, `test_rn001_inicio_posterior_ao_fim`, `test_rn005_subper
          +iodo` |                                                       
      355 +| AMB-010 | T-016 | `test_rn013_d012_sabado_integral` |       
      356 +| AMB-011 | T-012 | `test_caso29_duplicata`, `test_rn006_d003_
          +d004_nao_sao_duplicatas` |                                    
      357 +| AMB-012 | T-007, T-008 | `test_rn002_d009_valor_negativo`, `
          +test_rn002_despesa_nao_objeto_so_fora_do_formato` |           
      358 +| AMB-013 | T-010 | `test_rn004_espacos_e_maiusculas_reconheci
          +da`, `test_rn004_acento_nao_reconhecida`, `test_rn004_d005_cow
          +orking` |                                                     
      359 +| AMB-014 | T-008 | `test_rn002_d011_mais_de_duas_casas` |    
      360 +| AMB-015 | T-013, T-015 | `test_caso05_recusada_fora_da_soma`
          +, `test_rn007_coworking_fora_da_soma_almoco_60` |             
      361 +| AMB-016 | T-004, T-005, T-006 | `test_rn001_sem_colaborador_
          +e_periodo_informa_so_colaborador`, `test_rn001_entrada_inexist
          +ente_grava_saida_e_termina_com_sucesso` |                     
      362 +| AMB-017 | T-008 | `test_caso19_valor_zero` |                
      363 +| AMB-018 | T-007, T-009 | `test_rn002_tem_nota_nulo_ausente_s
          +em_assumir`, `test_rn002_sem_id_na_posicao_3`, `test_caso27_id
          +_repetido_conteudo_diferente` |                               
      364 +| AMB-019 | T-009, T-012, T-013 | `test_rn007_ordem_completa_d
          +os_motivos`, `test_rn006_categoria_com_caixa_e_espaco`, `test_
          +rn006_negativas_identicas_sem_duplicata`, `test_rn003_mesmo_id
          +_com_erro_de_formato_na_primeira` |                           
      365 +| AMB-020 | T-005, T-007 | `test_rn001_nome_nulo_ausente`, `te
          +st_rn002_tem_nota_nulo_ausente_sem_assumir` |                 
      366 +| AMB-021 | T-005, T-007, T-010 | `test_rn001_nome_so_espacos_
          +invalido`, `test_rn002_fornecedor_tab_e_quebra_vazio`, `test_r
          +n004_quebra_de_linha_e_tabulacao_nas_pontas` |                
      367 +| AMB-022 | T-009, T-012 | `test_rn003_caixa_e_espaco_sao_o_me
          +smo_id`, `test_caso44_id_repetido_caixa_e_espaco` |           
      368 +| AMB-023 | T-017, T-019 | `test_rn011_hospedagem_1480_formato
          +_com_milhar`, `test_dt007_campos_calculados_com_duas_casas` | 
      369 +| AMB-024 | T-005 | `test_rn001_presenca_antes_do_tipo`, `test
          +_rn001_ordem_da_tabela_nao_do_arquivo` |                      
      370 +| AMB-025 | T-002, T-005 | `test_dt004_fonte_exata_de_valor`, 
          +`test_rn001_inicio_numero_citado_como_no_arquivo`, `test_rn001
          +_fim_lista_citada_como_no_arquivo` |                          
      371 +| AMB-026 | T-002, T-008, T-015, T-019 | `test_rn002_33_330_ca
          +sas_como_escritas`, `test_rn002_expoente_tipo_invalido`, `test
          +_caso49_soma_exata_100_nao_exige_nota`, `test_dt007_saida_sem_
          +float` |                                                      
      372 +| AMB-027 | T-012 | `test_rn006_x_y_x_id_repetido_e_duplicata`
          +, `test_caso51_id_repetido_e_duplicata` |                     
      373 +| AMB-028 | T-002, T-004, T-021 | `test_caso52_entrada_inexist
          +ente_grava_ilegivel_sucesso`, `test_caso53_saida_nao_gravavel_
          +falha_sem_arquivo`, `test_caso54_comando_fora_da_interface_mos
          +tra_uso_falha` |                                              
      374 +                                                              
      375 +### Casos de borda (§7)                                       
      376 +                                                              
      377 +| Caso | Task | Teste |                                       
      378 +|---|---|---|                                                 
      379 +| 1 | T-015 | `test_caso01_nota_em_exatamente_100` |          
      380 +| 2 | T-014 | `test_caso02_nota_em_100_01` |                  
      381 +| 3 | T-014 | `test_caso03_soma_cruza_categorias` |           
      382 +| 4 | T-014 | `test_caso04_soma_usa_valor_informado` |        
      383 +| 5 | T-015 | `test_caso05_recusada_fora_da_soma` |           
      384 +| 6 | T-015 | `test_caso06_soma_no_limite` |                  
      385 +| 7 | T-015 | `test_caso07_varios_itens_acima_do_limite` |    
      386 +| 8 | T-015 | `test_caso08_hospedagem_varias_diarias` |       
      387 +| 9 | T-015 | `test_caso09_duas_hospedagens` |                
      388 +| 10 | T-016 | `test_caso10_viagem_nao_amplia` |              
      389 +| 11 | T-016 | `test_caso11_fim_de_semana` |                  
      390 +| 12 | T-011 | `test_caso12_ultimo_dia_do_periodo` |          
      391 +| 13 | T-011 | `test_caso13_subperiodo_do_mes` |              
      392 +| 14 | T-006 | `test_caso14_inicio_fora_da_competencia` |     
      393 +| 15 | T-006 | `test_caso15_inicio_depois_do_fim` |           
      394 +| 16 | T-005 | `test_caso16_varios_erros_informa_so_o_primeiro
          +` |                                                           
      395 +| 17 | T-006 | `test_caso17_lista_vazia` |                    
      396 +| 18 | T-003 | `test_caso18_arquivo_nao_json_ilegivel` |      
      397 +| 19 | T-008 | `test_caso19_valor_zero` |                     
      398 +| 20 | T-015 | `test_caso20_estorno_nao_abate` |              
      399 +| 21 | T-008 | `test_caso21_tres_casas_sem_arredondar` |      
      400 +| 22 | T-008 | `test_caso22_valor_como_texto` |               
      401 +| 23 | T-007 | `test_caso23_nota_ausente_nao_assume` |        
      402 +| 24 | T-011 | `test_caso24_data_inexistente_sem_periodo` |   
      403 +| 25 | T-008 | `test_caso25_varios_erros_em_ordem` |          
      404 +| 26 | T-007 | `test_caso26_id_ausente_posicao_3` |           
      405 +| 27 | T-009 | `test_caso27_id_repetido_conteudo_diferente` | 
      406 +| 28 | T-012 | `test_caso28_id_repetido_conteudo_igual` |     
      407 +| 29 | T-012 | `test_caso29_duplicata` |                      
      408 +| 30 | T-012 | `test_caso30_duplicata_categoria_caixa` |      
      409 +| 31 | T-012 | `test_caso31_duplicata_45_e_45_00` |           
      410 +| 32 | T-012 | `test_caso32_descricao_caixa_nao_duplicata` |  
      411 +| 33 | T-012 | `test_caso33_duplicatas_com_erro_de_formato` | 
      412 +| 34 | T-012 | `test_caso34_duplicata_fora_do_periodo` |      
      413 +| 35 | T-010 | `test_caso35_categoria_com_acento` |           
      414 +| 36 | T-010 | `test_caso36_categoria_espacos_maiusculas` |   
      415 +| 37 | T-013 | `test_caso37_categoria_e_periodo_errados` |    
      416 +| 38 | T-007 | `test_caso38_nota_nula_ausente` |              
      417 +| 39 | T-005 | `test_caso39_nome_nulo_ausente` |              
      418 +| 40 | T-007 | `test_caso40_descricao_so_espacos` |           
      419 +| 41 | T-005 | `test_caso41_nome_so_espaco_invalido` |        
      420 +| 42 | T-007 | `test_caso42_fornecedor_tab_e_quebra` |        
      421 +| 43 | T-010 | `test_caso43_categoria_quebra_de_linha` |      
      422 +| 44 | T-009 | `test_caso44_id_repetido_caixa_e_espaco` |     
      423 +| 45 | T-017 | `test_caso45_valor_de_mil_na_justificativa` |  
      424 +| 46 | T-005 | `test_caso46_ausente_antes_de_invalido` |      
      425 +| 47 | T-005 | `test_caso47_inicio_numero` |                  
      426 +| 48 | T-008 | `test_caso48_zero_a_direita_terceira_casa` |   
      427 +| 49 | T-015 | `test_caso49_soma_exata_100_nao_exige_nota` |  
      428 +| 50 | T-008 | `test_caso50_valor_com_expoente` |             
      429 +| 51 | T-012 | `test_caso51_id_repetido_e_duplicata` |        
      430 +| 52 | T-004 | `test_caso52_entrada_inexistente_grava_ilegivel
          +_sucesso` |                                                   
      431 +| 53 | T-021 | `test_caso53_saida_nao_gravavel_falha_sem_arqui
          +vo`, `test_caso53_sem_output_falha` |                         
      432 +| 54 | T-021 | `test_caso54_comando_fora_da_interface_mostra_u
          +so_falha` |                                                   

⏺ Vou conferir a cobertura com um script: todo caso e toda AMB devem estar no
  tasks.md, e todo teste citado na matriz deve aparecer no Aceite de alguma
  task.

⏺ Bash(cd /Users/geanbrandao/IdeaProjects/sdd-desafio/specs/001-motor-reembolso
      && sed -i '' 's/`test_rn001_\*` (19 testes; ex\.:/`test_rn001_*` (ex.:/'
      tasks.md && py…)
  ⎿  AMB fora das tasks: []
     RN fora das tasks: []
     casos sem teste nas tasks: []
     … +3 lines (ctrl+o to expand)
  ⎿  Updated specs/001-motor-reembolso/tasks.md +1 -1
      325 
      326  | Regra da spec | Task | Teste |
      327  |---|---|---|
      328 -| RN-001 | T-002, T-003, T-004, T-005, T-006 | `test_rn001_*` 
          -(19 testes; ex.: `test_rn001_inicio_fora_da_competencia`, `tes
          -t_rn001_presenca_antes_do_tipo`, `test_rn001_entrada_inexisten
          -te_grava_saida_e_termina_com_sucesso`) |                      
      328 +| RN-001 | T-002, T-003, T-004, T-005, T-006 | `test_rn001_*` 
          +(ex.: `test_rn001_inicio_fora_da_competencia`, `test_rn001_pre
          +senca_antes_do_tipo`, `test_rn001_entrada_inexistente_grava_sa
          +ida_e_termina_com_sucesso`) |                                 
      329  | RN-002 | T-007, T-008, T-009, T-015 | `test_rn002_*` (ex.: `
           test_rn002_varios_motivos_em_ordem`, `test_rn002_33_330_casas_
           como_escritas`, `test_rn002_d009_negativo_nao_abate`) |
      330  | RN-003 | T-009, T-012 | `test_rn003_mesmo_id_com_erro_de_for
           mato_na_primeira`, `test_rn003_caixa_e_espaco_sao_o_mesmo_id`,
            `test_rn003_conteudo_identico_id_repetido_nao_duplicata` |
      331  | RN-004 | T-010, T-015 | `test_rn004_*` (ex.: `test_rn004_ace
           nto_nao_reconhecida`, `test_rn004_d014_maiusculas_grupo_alimen
           tacao_60`) |

⏺ Os nomes que aparecem duas vezes estão repetidos de propósito: a T-021 confere
  o mesmo teste com PENDENTES vazia, e a T-022 usa o teste do exemplo como
  Aceite. Vou fazer o commit.

⏺ Bash(cd /Users/geanbrandao/IdeaProjects/sdd-desafio && git add
      specs/001-motor-reembolso/tasks.md && git commit -q -m "docs(tasks):
      escreve tasks.md (T-001 a T-022)…)
  ⎿  12f0274 docs(tasks): escreve tasks.md (T-001 a T-022) e matriz de cobe
     rtura
     d512716 docs(plan): baixa o mínimo para Python 3.9 (DT-001, §7, CLAUDE
     … +3 lines (ctrl+o to expand)

⏺ Fiz os dois commits: d512716 (docs(plan), mínimo Python 3.9) e 12f0274
  (docs(tasks)). Não escrevi código.

  1. Tasks. São 22 tasks, da T-001 à T-022. Cada uma tem "Atende" e "Aceite", e
  o Aceite lista os nomes exatos dos testes do plan §6.
  - Fase 1, Fundação (T-001 a T-004): rastreabilidade, leitura (DT-002/DT-004),
    modelo com o motor mínimo, CLI mínima.
  - Fase 2, Regras na ordem do §8 (T-005 a T-016): a RN-001 e a RN-002 viraram
    duas tasks cada, por tamanho. A T-016 (RN-010 e RN-013) só tem testes,
    porque são regras por ausência.
  - Fase 3, Saída (T-017 a T-020): justificativas, total e ordem, escrita,
    exemplo e §9.
  - Fase 4 (T-021 e T-022): CLI completa e README.
  - Fase 5 (envelope): vazia.

  Mudei duas coisas em relação ao template, e as duas estão escritas no topo do
  tasks.md:
  - Não há fase "Casos de borda". Cada caso do §7 entra na task da regra que ele
    exercita. Assim ele é testado no mesmo commit da implementação.
  - Aceite que depende de regra posterior vai para a task que completa a 
    dependência. Exemplo: "d-014 reembolsa R$ 60,00" depende do limite da
    RN-009, então entra na T-015. O nome do teste mantém o prefixo da RN
    original (test_rn004_...). A T-015 concentra seis desses itens.

  2. Cobertura. A matriz tem três tabelas: as 13 RN, as 28 AMB e os 54 casos. Um
  script confirmou que nenhuma RN, AMB ou caso ficou sem task, e que todo teste
  citado na matriz aparece no Aceite de alguma task.

  3. Suíte verde e test_rastreabilidade. O teste entra na T-001 com uma lista
  PENDENTES que traz todas as RN e todos os casos. Ele falha em três situações:
  - um item não tem teste e não está na lista;
  - um item da lista já tem teste;
  - a lista cita um ID que não está na spec.

  Por causa da segunda condição, cada task é obrigada a tirar da lista os seus
  IDs no mesmo commit, e a lista só diminui. Ela fica vazia na T-021; daí em
  diante o teste vale por completo. No envelope, a primeira task nova põe os IDs
  novos na lista.

  4. Regra fora da spec. Não achei nenhuma. A ordem e o tamanho das tasks só
  dependem de regras que já estão na spec. Um ponto que não é regra: entre a
  T-004 e a T-019, a CLI só grava a saída de entrada inválida. Isso não afeta a
  suíte.

  5. Próximos passos:
  1. /export docs/sessions/05-tasks.md
  2. git add docs/sessions/05-tasks.md && git commit -m "docs(sessions): exporta
     sessão 05 — tasks"

✻ Brewed for 4m 59s · done 11:25 AM

※ recap: Estamos planejando o motor de reembolso: o mínimo do plan baixou para Python 3.9 e o tasks.md está escrito e commitado, com 22 tasks e a matriz de cobertura. Próximo passo seu: rodar `/export docs/sessions/05-tasks.md` e fazer o commit `docs(sessions)`.