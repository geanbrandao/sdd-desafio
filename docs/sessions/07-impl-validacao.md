▗ ▗   ▖ ▖  Claude Code v2.1.326
           Opus 5.5 · Claude Pro
 ▘▘   ▝▝   ~/IdeaProjects/sdd-desafio


❯ /clear                                                                        

❯ Leia CLAUDE.md, specs/001-motor-reembolso/tasks.md e plan.md, e as seções da  
  spec                                                                          
    citadas em "Atende" das tasks T-005 a T-008. Não leia docs/sessions/ nem    
    docs/ORQUESTRACAO.md.                                                       
                                                                                
  0. Antes das tasks: o test_rastreabilidade (DT-011) só exige um teste por RN, 
  então                                                                         
     a RN-001 já saiu de PENDENTES com a maior parte do seu Aceite sem teste.   
  Me                                                                            
     proponha um teste que leia o tasks.md e falhe se uma task marcada [x]      
  tiver um                                                                      
     nome do "Aceite" sem teste correspondente em tests/. Diga o que muda no    
  plan                                                                          
     (DT-011) e no tasks.md. Se eu aprovar: docs(plan) no DT-011, docs(tasks)   
     criando a T-023 (a numeração continua, sem renumerar) e feat(T-023) com o  
     teste e a suíte verde. Tudo antes da T-005.                                
                                                                                
    Objetivo: implementar as tasks T-005 a T-008, uma por vez, na ordem.        
                                                                                
    Para cada task:                                                             
  1. Escreva primeiro os testes do "Aceite", com os nomes exatos, a partir da   
  spec                                                                          
     (os números do Aceite das RN e do §7), não a partir do código.             
  2. Implemente o mínimo para passar. Tire os IDs da task de PENDENTES.         
  3. Rode /usr/bin/python3 -m unittest. A suíte inteira precisa estar verde.    
  4. Pare e me mostre: testes criados, resultado da suíte e arquivos tocados.   
  Só                                                                            
     commite com meu ok: um commit feat(T-NNN) com código, testes e o [x] da    
  task.                                                                         
                                                                                
    Se um teste do Aceite contradiz a spec, se a spec não basta para decidir um 
    comportamento ou se o plan não funciona como descrito, pare e me diga antes 
  de                                                                            
    escolher. Regra nova é bug de spec e vai para o DECISIONS.md primeiro.      
                                                                                
    No fim: um commit docs(tasks) preenchendo os hashes das tasks da sessão. Me 
  lembre                                                                        
    do /export docs/sessions/07-impl-validacao.md e do commit docs(sessions).   

  Read 2 files, listed 1 directory (ctrl+o to expand)

⏺ Bash(grep -rhoE "def test_[a-z0-9_]+" tests | sort; /usr/bin/python3 -m
      unittest 2>&1 | tail -3; git status --short)
  ⎿  def test_caso18_arquivo_nao_json_ilegivel
     def test_caso52_entrada_inexistente_grava_ilegivel_sucesso
     def test_dt002_numero_lido_como_texto
     … +14 lines (ctrl+o to expand)

⏺ Li o CLAUDE.md, o tasks.md, o plan.md e o test_rastreabilidade.py. A suíte
  está verde (13 testes). As tasks T-001 a T-004 já têm todos os nomes do Aceite
  com teste, então o teste novo entra verde hoje. Ainda não li as seções da
  spec das T-005 a T-008; leio depois do passo 0.

  Passo 0: proposta

  Teste: test_dt011_task_concluida_tem_teste_de_todo_aceite, em
  tests/test_rastreabilidade.py, ao lado dos outros três do DT-011.

  O que ele faz:
  1. Lê o tasks.md e separa os blocos que começam com - [x] **T-NNN**.
  2. Em cada bloco, pega o item - **Aceite:** até o próximo - **, porque ele
     ocupa várias linhas.
  3. Extrai os trechos entre crases que são nomes de teste inteiros
     (test_[a-z0-9_]+). Assim, --input e PENDENTES, que também aparecem entre
     crases no Aceite da T-021, ficam de fora.
  4. Confere cada nome contra os métodos test_* de tests/. Usa o
     nomes_de_teste() que já existe e exige o nome exato, não só o prefixo.
  5. Falha com a lista T-NNN: nome_faltando. Também falha se uma task [x] não
     tiver nenhum nome extraído. Isso evita que o leitor quebre sem avisar se o
     formato do tasks.md mudar.

  Ele não confere qualificações escritas em prosa, como o "com PENDENTES vazia"
  da T-021. Essa parte continua sendo conferida na revisão.

  Mudança no plan (DT-011):
  - Contexto: acrescenta que um teste por RN deixa a RN sair de PENDENTES com a
    maior parte do Aceite sem teste. Foi o que aconteceu com a RN-001 depois da
    T-002.
  - Decisão: acrescenta um segundo teste. Ele lê o tasks.md e, para cada task
    [x], exige um método com cada nome test_* do Aceite.
  - Consequência: marcar [x] exige o Aceite inteiro com teste. Renomear um teste
    que está num Aceite quebra a suíte.
  - Na lista "Testes técnicos do plano" do §6, entra o nome novo.

  Mudança no tasks.md:
  - Nova task T-023, "Rastreabilidade do Aceite das tasks concluídas". Atende
    plan DT-011, e o Aceite é o nome acima. Recomendo pôr no fim da Fase 1
    (Fundação), com o número T-023 e sem renumerar nada. A Fase 5 é reservada ao
    envelope do Dia 2.
  - Em "Regras deste arquivo", no item de rastreabilidade, entra uma frase: task
    marcada [x] com nome do Aceite sem teste faz a suíte falhar.

  Se aprovar, faço os três commits, nesta ordem e cada um com o meu ok:
  docs(plan), docs(tasks) e feat(T-023), este com a suíte verde. O
  docs/ORQUESTRACAO.md modificado não é meu e fica fora de todos.

  Aprova a proposta, com a T-023 no fim da Fase 1?

✻ Worked for 35s · done Saturday 4:50 PM

※ recap: Antes de implementar as tasks T-005 a T-008, propus a T-023: um teste que falha se uma task marcada [x] tiver nome do Aceite sem teste. Falta você aprovar a proposta e a posição da T-023 no fim da Fase 1.

⏺ Remote Control disconnected — JWT refresh failed: no OAuth token — run
  /login

❯ aprovado                                                                      

⏺ Bash(cd /Users/geanbrandao/.claude/projects/-Users-geanbrandao-IdeaProjects-sd
      d-desafio/memory/ && cat comando-commit-completo.md
      uma-pergunta-por-vez.md)
  ⎿  ---
     name: comando-commit-completo
     description: "Ao lembrar o usuário de um commit (ex.: docs(sessions) a
     … +27 lines (ctrl+o to expand)
  ⎿  Shell cwd was reset to /Users/geanbrandao/IdeaProjects/sdd-desafio

⏺ Bash(python3 - <<'EOF'
      from pathlib import Path…)
  ⎿   specs/001-motor-reembolso/plan.md | 19 +++++++++++++++----
      1 file changed, 15 insertions(+), 4 deletions(-)
     126abdd docs(plan): DT-011 exige teste para todo nome do Aceite de tas
     k concluída
  ⎿  Updated specs/001-motor-reembolso/plan.md +15 -4
      304  ### DT-011 — `unittest` com nomes rastreáveis e teste de rastr
           eabilidade
      305 
      306  **Contexto:** rubrica, critério 2: dá para ir de qualquer regr
           a ao teste e
      307 -vice-versa.                                                   
      307 +vice-versa. Exigir só um teste por RN não basta: uma RN sai de
          + `PENDENTES` com                                              
      308 +o primeiro teste e o resto do seu Aceite pode ficar sem teste 
          +(aconteceu com a                                              
      309 +RN-001 depois da T-002).                                      
      310  **Decisão:** nomes de teste começam pelo ID da spec (§6 deste
           plano). Um teste,
      311  `test_rastreabilidade.py`, lê o `spec.md`, extrai os IDs `RN-N
           NN` do §5 e os
      312  números dos casos do §7, e falha se algum não tiver teste com
           o nome
      311 -correspondente.                                               
      313 +correspondente. Um segundo teste, no mesmo arquivo, lê o `task
          +s.md` e, para                                                 
      314 +cada task marcada `[x]`, extrai os nomes `test_*` entre crases
          + do item                                                      
      315 +**Aceite** e falha se algum não existir, com o nome exato, com
          +o método de teste                                             
      316 +em `tests/`. Ele também falha se uma task `[x]` não tiver nenh
          +um nome                                                       
      317 +extraído, para que uma mudança de formato do `tasks.md` não de
          +sligue a                                                      
      318 +checagem em silêncio. Qualificações em prosa do Aceite (ex.: "
          +com `PENDENTES`                                               
      319 +vazia") não são conferidas por ele.                           
      320  **Alternativa descartada:** `pytest` com marcadores, que daria
            mais recursos
      321  mas é dependência externa. Rastreabilidade só por convenção ta
           mbém foi
      322  descartada, porque não avisa quando a spec ganha um caso sem t
           este.
      323  **Consequência:** quando a spec mudar (envelope do dia 2), o t
           este de
      316 -rastreabilidade aponta o que falta testar antes de qualquer có
          -digo.                                                         
      324 +rastreabilidade aponta o que falta testar antes de qualquer có
          +digo. Marcar                                                  
      325 +`[x]` numa task exige o Aceite inteiro com teste, e renomear u
          +m teste citado                                                
      326 +num Aceite quebra a suíte.                                    
      327 
      328  ### DT-012 — Algoritmo de duplicata e id repetido (RN-003, RN-
           006, AMB-027)
      329 
     ...
      417 
      418  **Testes técnicos do plano** (não são regra de negócio; prefix
           o `test_dt`):
      419  `test_dt002_numero_lido_como_texto`, `test_dt004_fonte_exata_d
           e_valor`,
      410 -`test_dt007_saida_sem_float`, `test_dt009_data_rejeita_formato
          -s_iso_alternativos`.                                          
      420 +`test_dt007_saida_sem_float`, `test_dt009_data_rejeita_formato
          +s_iso_alternativos`,                                          
      421 +`test_dt011_task_concluida_tem_teste_de_todo_aceite`.         
      422 
      423  ## 7. Riscos
      424 
  ⎿  PostToolUse:Bash says: Tip: Run /ultrareview before you push to catch bugs 
     with a cloud-based multi-agent review.

⏺ Bash(python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  de45979 docs(tasks): cria a T-023 (Aceite de task concluída com teste)
  ⎿  Updated specs/001-motor-reembolso/tasks.md +12
      39    novo da spec sem teste. No envelope, a primeira task nova põe
           os IDs novos em
      40    `PENDENTES`.
      41 
      42 +  Desde a T-023, o mesmo arquivo também falha quando uma task m
         +arcada `[x]` tem                                               
      43 +  no **Aceite** um nome `test_*` sem método de teste com esse n
         +ome exato em                                                   
      44 +  `tests/`.                                                    
      45 +                                                               
      46  ---
      47 
      48  ## Fase 1 — Fundação
     ...
      86      `test_rn001_entrada_inexistente_grava_saida_e_termina_com_s
          ucesso`
      87    - **Commit:** `53056b8`
      88 
      89 +- [ ] **T-023** — Rastreabilidade do Aceite das tasks concluída
         +s                                                              
      90 +  - Criada depois da T-004 (numeração continua, sem renumerar).
         + Teste em                                                      
      91 +    `tests/test_rastreabilidade.py` que lê este arquivo e confe
         +re os nomes do                                                 
      92 +    Aceite de cada task `[x]`.                                 
      93 +  - **Atende:** plan DT-011 (rubrica, critério 2)              
      94 +  - **Aceite:** `test_dt011_task_concluida_tem_teste_de_todo_ac
         +eite`                                                          
      95 +  - **Commit:**                                                
      96 +                                                               
      97  ## Fase 2 — Regras de negócio (na ordem do §8)
      98 
      99  - [ ] **T-005** — RN-001 itens 2 a 4: colaborador e período (pr
          esença e formato)

⏺ Now the test.

⏺ Bash(python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  T-001 ['test_dt011_toda_rn_e_caso_tem_teste_ou_esta_pendente', 'test_d
     t011_pendente_com_teste_sai_da_lista', 'test_dt011_pendentes_existem_n
     a_spec']
     … +10 lines (ctrl+o to expand)
  ⎿  Updated tests/test_rastreabilidade.py +34 -2
       1 -"""DT-011: toda RN do §5 e todo caso do §7 da spec têm teste co
         -m o nome do ID."""                                             
       1 +"""DT-011: toda RN do §5 e todo caso do §7 da spec têm teste co
         +m o nome do ID;                                                
       2 +todo nome do Aceite de task concluída tem teste."""            
       3 
       4  import ast
       5  import re
       6  import unittest
       7  from pathlib import Path
       7 -from typing import List, Set                                   
       8 +from typing import Dict, List, Set                             
       9 
      10  RAIZ = Path(__file__).resolve().parent.parent
      11  SPEC = RAIZ / "specs" / "001-motor-reembolso" / "spec.md"
      12 +TASKS = RAIZ / "specs" / "001-motor-reembolso" / "tasks.md"    
      13  TESTES = RAIZ / "tests"
      14 
      15  # IDs da spec ainda sem teste. Só encolhe: cada task tira os ID
          s que passou a
     ...
      67      return nomes
      68 
      69 
      70 +def aceite_das_tasks_concluidas() -> Dict[str, List[str]]:     
      71 +    """Task marcada [x] → nomes test_* entre crases do item Ace
         +ite."""                                                        
      72 +    texto = TASKS.read_text(encoding="utf-8")                  
      73 +    blocos = re.split(r"^(?=- \[[ x]\] \*\*T-\d{3}\*\*)", texto
         +,                                                              
      74 +                      flags=re.MULTILINE)                      
      75 +    aceites = {}                                               
      76 +    for bloco in blocos:                                       
      77 +        task = re.match(r"- \[x\] \*\*(T-\d{3})\*\*", bloco)   
      78 +        if not task:                                           
      79 +            continue                                           
      80 +        aceite = re.search(r"^  - \*\*Aceite:\*\*(.*?)(?=^  - \
         +*\*)",                                                         
      81 +                           bloco, re.MULTILINE | re.DOTALL)    
      82 +        trecho = aceite.group(1) if aceite else ""             
      83 +        aceites[task.group(1)] = re.findall(r"`(test_[a-z0-9_]+
         +)`", trecho)                                                   
      84 +    return aceites                                             
      85 +                                                               
      86 +                                                               
      87  def tem_teste(id_spec: str, nomes: Set[str]) -> bool:
      88      prefixo = prefixo_do_teste(id_spec)
      89      return any(nome.startswith(prefixo) for nome in nomes)
     … +19 lines (ctrl+o to expand)

⏺ Extraction works. Let me check that it actually fails: mark every task [x] in
  a temporary copy.

⏺ Bash(S=/private/tmp/claude-501/-Users-geanbrandao-IdeaProjects-sdd-desafio/666
      742c6-49bf-4eb5-9780-9763606ca7df/scratchpad && mkdir -p $S && sed 's/^-
      \[ \] \*\*T-/-…)
  ⎿  23 tasks; 160 nomes
     T-021 ['test_caso53_saida_nao_gravavel_falha_sem_arquivo', 'test_caso5
     3_sem_output_falha', 'test_caso54_comando_fora_da_interface_mostra_uso
     … +5 lines (ctrl+o to expand)

⏺ The parser reads all 23 tasks. T-005 comes out with its 17 names, and the
  extras in the T-021 Aceite are left out. Now I mark T-023 [x] and commit.

⏺ Bash(sed -i '' 's/^- \[ \] \*\*T-023\*\*/- [x] **T-023**/'
      specs/001-motor-reembolso/tasks.md && /usr/bin/python3 -m unittest 2>&1 |
      tail -3 && git add tests/test_ra…)
  ⎿  Ran 14 tests in 0.111s

     OK
     … +8 lines (ctrl+o to expand)
  ⎿  Updated specs/001-motor-reembolso/tasks.md +1 -1
      86      `test_rn001_entrada_inexistente_grava_saida_e_termina_com_s
          ucesso`
      87    - **Commit:** `53056b8`
      88 
      89 -- [ ] **T-023** — Rastreabilidade do Aceite das tasks concluída
         -s                                                              
      89 +- [x] **T-023** — Rastreabilidade do Aceite das tasks concluída
         +s                                                              
      90    - Criada depois da T-004 (numeração continua, sem renumerar).
           Teste em
      91      `tests/test_rastreabilidade.py` que lê este arquivo e confe
          re os nomes do
      92      Aceite de cada task `[x]`.

⏺ Passo 0 está feito: são três commits e a suíte está verde com 14 testes. Agora
  a T-005. Vou ler a spec.

  Searched for 1 pattern (ctrl+o to expand)

⏺ Bash(sed -n 48,110p specs/001-motor-reembolso/spec.md && sed -n 234,288p
      specs/001-motor-reembolso/spec.md && sed -n 575,594p
      specs/001-motor-reembolso/spec.md && se…)
  ⎿  ## 4. Entrada e saída

     O sistema é acionado com um arquivo de entrada e um caminho de arquivo
     … +275 lines (ctrl+o to expand)

⏺ Bash(for f in reembolso/leitura.py reembolso/modelo.py reembolso/motor.py
      reembolso/mensagens.py tests/test_rn001_entrada_inteira.py
      tests/test_casos_borda.py tests/…)
  ⎿  === reembolso/leitura.py
     """Leitura do arquivo de entrada (borda de I/O): plan §2, §3, DT-002,
     DT-004."""
     … +254 lines (ctrl+o to expand)

⏺ I've finished reading the T-005 spec sections, which cover everything the task
  needs. Next I'm writing the Aceite tests from the spec's numbers. · summary

  Read 1 file (ctrl+o to expand)

⏺ Now the tests. First the helper in apoio.py:

⏺ Bash(python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  Updated tests/apoio.py +45
       1  """Apoio de teste: entrada em texto JSON → leitura real → motor
           (plan §6)."""
       2 
       3 +import copy                                                    
       4 +import json                                                    
       5  import subprocess
       6  import sys
       7  from pathlib import Path
       8 +from typing import Any, Dict                                   
       9 
      10  from reembolso import motor
      11  from reembolso.leitura import ler_texto
     ...
      17      return motor.processar(ler_texto(texto))
      18 
      19 
      20 +# Entrada válida pela RN-001 (formato do §4.1), base para os te
         +stes mudarem um                                                
      21 +# campo por vez.                                               
      22 +_ENTRADA_VALIDA: Dict[str, Any] = {                            
      23 +    "colaborador": {                                           
      24 +        "id": "c-0417",                                        
      25 +        "nome": "Marina Volpi",                                
      26 +        "centro_custo": "CC-ENG-PLATAFORMA",                   
      27 +    },                                                         
      28 +    "periodo": {                                               
      29 +        "competencia": "2026-07",                              
      30 +        "inicio": "2026-07-01",                                
      31 +        "fim": "2026-07-31",                                   
      32 +    },                                                         
      33 +    "despesas": [                                              
      34 +        {                                                      
      35 +            "id": "d-001",                                     
      36 +            "data": "2026-07-03",                              
      37 +            "categoria": "alimentacao",                        
      38 +            "descricao": "Almoco com cliente",                 
      39 +            "fornecedor": "Restaurante Tavola",                
      40 +            "valor": "<valor>",                                
      41 +            "tem_nota_fiscal": True,                           
      42 +        },                                                     
      43 +    ],                                                         
      44 +}                                                              
      45 +                                                               
     … +19 lines (ctrl+o to expand)
⏺ I'm swapping the placeholder for an integer valor (45). It's valid under §4.1,
  never passes through float, and keeps the helper simpler.

⏺ Bash(python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  40:            "valor": 45,
     41-            "tem_nota_fiscal": True,
     42-        },
     … +5 lines (ctrl+o to expand)
  ⎿  Updated tests/apoio.py +3 -8
      37              "categoria": "alimentacao",
      38              "descricao": "Almoco com cliente",
      39              "fornecedor": "Restaurante Tavola",
      40 -            "valor": "<valor>",                                
      40 +            "valor": 45,                                       
      41              "tem_nota_fiscal": True,
      42          },
      43      ],
     ...
      50 
      51 
      52  def processar_entrada(entrada: Dict[str, Any]) -> EntradaInvali
          da:
      53 -    """Entrada montada em dicionário → texto JSON → leitura rea
         -l → motor.                                                     
      54 -                                                               
      55 -    O texto "<valor>" vira o número 45.00 escrito no JSON, para
         - nenhum valor                                                  
      56 -    passar por float no teste.                                 
      57 -    """                                                        
      58 -    texto = json.dumps(entrada, ensure_ascii=False)            
      59 -    return processar_texto(texto.replace('"<valor>"', "45.00"))
      53 +    """Entrada montada em dicionário (sem float) → texto JSON →
         + motor."""                                                     
      54 +    return processar_texto(json.dumps(entrada, ensure_ascii=Fal
         +se))                                                           
      55 
      56 
      57  RAIZ = Path(__file__).resolve().parent.parent

⏺ Now the RN-001 tests:

⏺ Bash(python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  ----------------------------------------------------------------------
     Ran 31 tests in 0.098s

     FAILED (failures=1, errors=23)
  ⎿  Updated tests/test_casos_borda.py +42 -1
      3  import unittest
      4 
      5  from reembolso.modelo import EntradaInvalida
      6 -from tests.apoio import processar_texto                         
      6 +from tests.apoio import entrada_valida, processar_entrada, proce
        +ssar_texto                                                      
      7 
      8 
      9  class TestCasosBorda(unittest.TestCase):
     ...
      13              EntradaInvalida(erro="arquivo de entrada ilegível")
          ,
      14          )
      15 
      16 +    def test_caso16_varios_erros_informa_so_o_primeiro(self) ->
         + None:                                                         
      17 +        entrada = entrada_valida()                             
      18 +        del entrada["colaborador"]                             
      19 +        del entrada["periodo"]                                 
      20 +        self.assertEqual(                                      
      21 +            processar_entrada(entrada),                        
      22 +            EntradaInvalida(erro="colaborador ausente"),       
      23 +        )                                                      
      24 +                                                               
      25 +    def test_caso39_nome_nulo_ausente(self) -> None:           
      26 +        entrada = entrada_valida()                             
      27 +        entrada["colaborador"]["nome"] = None                  
      28 +        self.assertEqual(                                      
      29 +            processar_entrada(entrada),                        
      30 +            EntradaInvalida(erro="campo 'nome' ausente no colab
         +orador"),                                                      
      31 +        )                                                      
      32 +                                                               
      33 +    def test_caso41_nome_so_espaco_invalido(self) -> None:     
      34 +        entrada = entrada_valida()                             
      35 +        entrada["colaborador"]["nome"] = " "                   
      36 +        self.assertEqual(                                      
      37 +            processar_entrada(entrada),                        
      38 +            EntradaInvalida(erro="campo 'nome' inválido no cola
         +borador"),                                                     
      39 +        )                                                      
      40 +                                                               
      41 +    def test_caso46_ausente_antes_de_invalido(self) -> None:   
      42 +        entrada = entrada_valida()                             
      43 +        entrada["colaborador"] = {"id": 5, "centro_custo": "x"}
      44 +        self.assertEqual(                                      
     … +15 lines (ctrl+o to expand)
  ⎿  Updated tests/test_rn001_entrada_inteira.py +102 -1
       6  from pathlib import Path
       7 
       8  from reembolso.leitura import Ilegivel, ler_arquivo, ler_texto
       9 -from tests.apoio import rodar_cli                              
       9 +from reembolso.modelo import EntradaInvalida                   
      10 +from tests.apoio import (                                      
      11 +    entrada_valida,                                            
      12 +    processar_entrada,                                         
      13 +    processar_texto,                                           
      14 +    rodar_cli,                                                 
      15 +)                                                              
      16 
      17 
      18  class TestRN001Leitura(unittest.TestCase):
     ...
       69          )
       70 
       71 
       72 +class TestRN001ColaboradorEPeriodo(unittest.TestCase):        
       73 +    """RN-001, itens 2 a 4 da tabela (AMB-016, AMB-020, AMB-02
          +1, AMB-024,                                                   
       74 +    AMB-025)."""                                              
       75 +                                                              
       76 +    def assertErro(self, entrada: dict, erro: str) -> None:   
       77 +        self.assertEqual(processar_entrada(entrada), EntradaIn
          +valida(erro=erro))                                            
       78 +                                                              
       79 +    def test_rn001_sem_colaborador_e_periodo_informa_so_colabo
          +rador(                                                        
       80 +        self,                                                 
       81 +    ) -> None:                                                
       82 +        entrada = entrada_valida()                            
       83 +        del entrada["colaborador"]                            
       84 +        del entrada["periodo"]                                
       85 +        self.assertErro(entrada, "colaborador ausente")       
       86 +                                                              
       87 +    def test_rn001_nome_vazio_invalido(self) -> None:         
       88 +        entrada = entrada_valida()                            
       89 +        entrada["colaborador"]["nome"] = ""                   
       90 +        self.assertErro(entrada, "campo 'nome' inválido no col
          +aborador")                                                    
       91 +                                                              
       92 +    def test_rn001_nome_nulo_ausente(self) -> None:           
       93 +        entrada = entrada_valida()                            
       94 +        entrada["colaborador"]["nome"] = None                 
     … +74 lines (ctrl+o to expand)

⏺ Red as expected: 23 errors are NotImplementedError and 1 failure is the
  PENDENTES list. Now the implementation: messages, then validacao_entrada.py,
  then the motor.

⏺ Bash(cat >> reembolso/mensagens.py <<'EOF'…)
  ⎿  ...............................
     ----------------------------------------------------------------------
     Ran 31 tests in 0.129s
     … +2 lines (ctrl+o to expand)
  ⎿  Updated reembolso/mensagens.py +14
       2 
       3  # RN-001, tabela, item 1
       4  ARQUIVO_ILEGIVEL = "arquivo de entrada ilegível"
       5 +                                                               
       6 +# RN-001, tabela, item 2                                       
       7 +COLABORADOR_AUSENTE = "colaborador ausente"                    
       8 +CAMPO_AUSENTE_COLABORADOR = "campo '{campo}' ausente no colabor
         +ador"                                                          
       9 +CAMPO_INVALIDO_COLABORADOR = "campo '{campo}' inválido no colab
         +orador"                                                        
      10 +                                                               
      11 +# RN-001, tabela, item 3                                       
      12 +PERIODO_AUSENTE = "período ausente"                            
      13 +CAMPO_AUSENTE_PERIODO = "campo '{campo}' ausente no período"   
      14 +                                                               
      15 +# RN-001, tabela, item 4 (valor citado como veio: AMB-025)     
      16 +COMPETENCIA_INVALIDA = "competência inválida: {valor}"         
      17 +INICIO_INVALIDO = "data de início inválida: {valor}"           
      18 +FIM_INVALIDO = "data de fim inválida: {valor}"                 
  ⎿  Updated reembolso/motor.py +6 -3
       2 
       3  from typing import Union
       4 
       5 -from reembolso import mensagens                                
       5 +from reembolso import mensagens, validacao_entrada             
       6  from reembolso.leitura import Ilegivel, ObjetoLido
       7  from reembolso.modelo import EntradaInvalida
       8 
       9 
      10  def processar(documento: Union[ObjetoLido, Ilegivel]) -> Entrad
          aInvalida:
      11 -    """§8: passo 1 (RN-001). Os passos 2 a 10 entram nas tasks 
         -T-005 a T-018."""                                              
      11 +    """§8: passo 1 (RN-001). Os passos 2 a 10 entram nas tasks 
         +T-006 a T-018."""                                              
      12      if isinstance(documento, Ilegivel):
      13          return EntradaInvalida(erro=mensagens.ARQUIVO_ILEGIVEL)
            # RN-001, item 1
      14 -    raise NotImplementedError("§8, passos seguintes: T-005 em d
         -iante")                                                        
      14 +    invalida = validacao_entrada.validar(documento)            
      15 +    if invalida is not None:                                   
      16 +        return invalida                                        
      17 +    raise NotImplementedError("§8, passos seguintes: T-006 em d
         +iante")                                                        
  ⎿  Created reembolso/validacao_entrada.py +78
       1 +"""§8, passo 1: validação da entrada inteira (RN-001). Núcleo p
         +uro."""                                                        
       2 +                                                               
       3 +import re                                                      
       4 +from datetime import date                                      
       5 +from typing import Any, Optional                               
       6 +                                                               
       7 +from reembolso import mensagens                                
       8 +from reembolso.leitura import ObjetoLido                       
       9 +from reembolso.modelo import EntradaInvalida                   
      10 +                                                               
      11 +CAMPOS_COLABORADOR = ("id", "nome", "centro_custo")  # RN-001, 
         +item 2                                                         
      12 +CAMPOS_PERIODO = ("competencia", "inicio", "fim")    # RN-001, 
         +item 3                                                         
      13 +                                                               
      14 +_DATA = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")          # DT
         +-009                                                           
      15 +_COMPETENCIA = re.compile(r"[0-9]{4}-(0[1-9]|1[0-2])")     # DT
         +-009                                                           
      16 +                                                               
      17 +                                                               
      18 +def data_real(valor: Any) -> Optional[date]:                   
      19 +    """Texto AAAA-MM-DD que forma uma data do calendário, ou No
         +ne (DT-009)."""                                                
      20 +    if not isinstance(valor, str) or not _DATA.fullmatch(valor)
         +:                                                              
      21 +        return None                                            
      22 +    try:                                                       
      23 +        return date(int(valor[0:4]), int(valor[5:7]), int(valor
         +[8:10]))                                                       
      24 +    except ValueError:                                         
      25 +        return None                                            
      26 +                                                               
      27 +                                                               
      28 +def texto_nao_vazio(valor: Any) -> bool:                       
      29 +    """Texto com algum caractere que não é espaço (AMB-021)."""
      30 +    return isinstance(valor, str) and valor.strip() != ""      
      31 +                                                               
      32 +                                                               
      33 +def _ausente(objeto: ObjetoLido, campo: str) -> bool:          
      34 +    return objeto.get(campo) is None  # nulo conta como ausente
         + (AMB-020)                                                     
      35 +                                                               
      36 +                                                               
      37 +def _citado(objeto: ObjetoLido, campo: str) -> str:            
      38 +    """Valor como veio: texto sem aspas, outro tipo como no arq
         +uivo (AMB-025)."""                                             
      39 +    valor = objeto[campo]                                      
      40 +    return valor if isinstance(valor, str) else objeto.fontes[c
         +ampo]                                                          
     … +38 lines (ctrl+o to expand)
  ⎿  Updated tests/test_rastreabilidade.py +3 -3
      19      "RN-008", "RN-009", "RN-010", "RN-011", "RN-012", "RN-013",
      20      "caso 1", "caso 2", "caso 3", "caso 4", "caso 5", "caso 6",
           "caso 7",
      21      "caso 8", "caso 9", "caso 10", "caso 11", "caso 12", "caso 
          13",
      22 -    "caso 14", "caso 15", "caso 16", "caso 17", "caso 19",     
      22 +    "caso 14", "caso 15", "caso 17", "caso 19",                
      23      "caso 20", "caso 21", "caso 22", "caso 23", "caso 24", "cas
          o 25",
      24      "caso 26", "caso 27", "caso 28", "caso 29", "caso 30", "cas
          o 31",
      25      "caso 32", "caso 33", "caso 34", "caso 35", "caso 36", "cas
          o 37",
      26 -    "caso 38", "caso 39", "caso 40", "caso 41", "caso 42", "cas
         -o 43",                                                         
      27 -    "caso 44", "caso 45", "caso 46", "caso 47", "caso 48", "cas
         -o 49",                                                         
      26 +    "caso 38", "caso 40", "caso 42", "caso 43",                
      27 +    "caso 44", "caso 45", "caso 48", "caso 49",                
      28      "caso 50", "caso 51", "caso 53", "caso 54",
      29  ]
      30 

⏺ Green. Now I mark T-005 [x] and run the suite again. That way the T-023 test
  checks the 17 Aceite names.

⏺ Bash(sed -i '' 's/^- \[ \] \*\*T-005\*\*/- [x] **T-005**/'
      specs/001-motor-reembolso/tasks.md && /usr/bin/python3 -m unittest 2>&1 |
      tail -3 && git status --short)
  ⎿  Ran 31 tests in 0.113s

     OK
     … +8 lines (ctrl+o to expand)
  ⎿  Updated specs/001-motor-reembolso/tasks.md +1 -1
       96 
       97  ## Fase 2 — Regras de negócio (na ordem do §8)
       98 
       99 -- [ ] **T-005** — RN-001 itens 2 a 4: colaborador e período (p
          -resença e formato)                                            
       99 +- [x] **T-005** — RN-001 itens 2 a 4: colaborador e período (p
          +resença e formato)                                            
      100    - `validacao_entrada.py`, datas pelo DT-009.
      101    - **Atende:** RN-001, AMB-016, AMB-020, AMB-021, AMB-024, AM
           B-025; casos 16, 39,
      102      41, 46, 47

⏺ A T-005 está pronta. A suíte está verde e o commit espera o seu ok.

  Testes criados: os 17 nomes do Aceite, com os valores tirados da spec (Aceite
  da RN-001, AMB-024, AMB-025 e §7).
  - tests/test_rn001_entrada_inteira.py: os testes test_rn001_* de colaborador e
    período, mais o test_dt009_data_rejeita_formatos_iso_alternativos.
  - tests/test_casos_borda.py: os casos 16, 39, 41, 46 e 47.

  Dois deles vão além do exemplo literal da spec:
  - test_rn001_fim_lista_citada_como_no_arquivo confere o exemplo da AMB-025 e
    também [ "2026-07-31" ] com espaços. Isso prova que a mensagem cita o valor
    como está no arquivo, como pede a spec, e não reescrito.
  - test_dt009_data_rejeita_formatos_iso_alternativos testa estes formatos de
    data, todos recusados:
    - 20260701;
    - 2026-W27-3;
    - data com hora;
    - 2026-7-1;
    - data com espaço ou quebra de linha na ponta;
    - data com dígitos arábicos.

  Suíte: /usr/bin/python3 -m unittest roda 31 testes e passa. Antes da
  implementação estava vermelha, como esperado: 23 erros e 1 falha.

  Arquivos tocados:
  - reembolso/validacao_entrada.py (novo): itens 2 a 4 da RN-001, na ordem da
    tabela, com data_real, texto_nao_vazio e o valor citado pelo fontes. A T-007
    vai reaproveitar data_real e texto_nao_vazio.
  - reembolso/mensagens.py: mensagens dos itens 2 a 4 da tabela.
  - reembolso/motor.py: chama a validação. Com entrada válida, ainda levanta
    NotImplementedError (T-006 em diante).
  - tests/apoio.py: entrada_valida() e processar_entrada(). O valor da despesa é
    o inteiro 45, para não passar por float.
  - tests/test_rastreabilidade.py: tira os casos 16, 39, 41, 46 e 47 de
    PENDENTES.
  - specs/001-motor-reembolso/tasks.md: T-005 marcada [x].

  Ponto que fica para a T-006: hoje, um colaborador que existe mas não é objeto
  (uma lista, por exemplo) dá "colaborador ausente". Isso é a tabela ao pé da
  letra: a linha diz "existe e é objeto" e só tem essa mensagem. Não pus teste
  próprio porque não está no Aceite.

  Posso commitar feat(T-005): validação de colaborador e período (RN-001 itens 2
  a 4)?

✻ Cogitated for 2m 30s · done 10:19 AM

❯ Pode                                                                          

⏺ Bash(git add reembolso/validacao_entrada.py reembolso/mensagens.py
      reembolso/motor.py tests/apoio.py tests/test_casos_borda.py
      tests/test_rastreabilidade.py tests/te…)
  ⎿  80854c5 feat(T-005): validação de colaborador e período (RN-001 itens
     2 a 4)

⏺ T-005 committed (80854c5). On to T-006. First I read §4.3, to see what "copia
  colaborador e período" means in the output.

⏺ Bash(sed -n 110,232p specs/001-motor-reembolso/spec.md)
  ⎿  ### 4.3 Saída — entrada válida

     O reembolso é informado por data e categoria, não por despesa (AMB-003
     … +120 lines (ctrl+o to expand)

⏺ The §4.3 spec confirms the output keeps only the listed fields for colaborador
  and periodo, and other fields are dropped. I'm writing the tests first. 
  · summary

⏺ Bash(python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  Ran 17 tests in 0.062s

     FAILED (failures=1, errors=4)
  ⎿  Updated tests/test_casos_borda.py +27
      54              EntradaInvalida(erro="data de início inválida: 2026
          0701"),
      55          )
      56 
      57 +    def test_caso14_inicio_fora_da_competencia(self) -> None:  
      58 +        entrada = entrada_valida()                             
      59 +        entrada["periodo"]["inicio"] = "2026-06-25"            
      60 +        self.assertEqual(                                      
      61 +            processar_entrada(entrada),                        
      62 +            EntradaInvalida(erro="período inválido: início 2026
         +-06-25 fora"                                                   
      63 +                                 " da competência 2026-07"),   
      64 +        )                                                      
      65 +                                                               
      66 +    def test_caso15_inicio_depois_do_fim(self) -> None:        
      67 +        entrada = entrada_valida()                             
      68 +        entrada["periodo"]["inicio"] = "2026-07-20"            
      69 +        entrada["periodo"]["fim"] = "2026-07-10"               
      70 +        self.assertEqual(                                      
      71 +            processar_entrada(entrada),                        
      72 +            EntradaInvalida(erro="período inválido: início 2026
         +-07-20"                                                        
      73 +                                 " posterior ao fim 2026-07-10"
         +),                                                             
      74 +        )                                                      
      75 +                                                               
      76 +    def test_caso17_lista_vazia(self) -> None:                 
      77 +        entrada = entrada_valida()                             
      78 +        entrada["despesas"] = []                               
      79 +        self.assertEqual(                                      
      80 +            processar_entrada(entrada),                        
      81 +            EntradaInvalida(erro="nenhuma despesa informada"), 
      82 +        )                                                      
      83 +                                                               
      84 
      85  if __name__ == "__main__":
      86      unittest.main()
  ⎿  Updated tests/test_rn001_entrada_inteira.py +72 -1
       6  from pathlib import Path
       7 
       8  from reembolso.leitura import Ilegivel, ler_arquivo, ler_texto
       9 -from reembolso.modelo import EntradaInvalida                   
       9 +from reembolso.modelo import EntradaInvalida, Processado       
      10  from tests.apoio import (
      11      entrada_valida,
      12      processar_entrada,
     ...
      164                  self.assertErro(entrada, "data de início invál
           ida: " + inicio)
      165 
      166 
      167 +class TestRN001PeriodoEDespesas(unittest.TestCase):           
      168 +    """RN-001, itens 5 a 7 da tabela (AMB-009, complemento; AM
          +B-016)."""                                                    
      169 +                                                              
      170 +    def assertErro(self, entrada: dict, erro: str) -> None:   
      171 +        self.assertEqual(processar_entrada(entrada), EntradaIn
          +valida(erro=erro))                                            
      172 +                                                              
      173 +    def _periodo(self, competencia: str, inicio: str, fim: str
          +) -> dict:                                                    
      174 +        entrada = entrada_valida()                            
      175 +        entrada["periodo"] = {                                
      176 +            "competencia": competencia, "inicio": inicio, "fim
          +": fim,                                                       
      177 +        }                                                     
      178 +        return entrada                                        
      179 +                                                              
      180 +    def test_rn001_inicio_fora_da_competencia(self) -> None:  
      181 +        self.assertErro(                                      
      182 +            self._periodo("2026-07", "2026-06-25", "2026-07-31
          +"),                                                           
      183 +            "período inválido: início 2026-06-25 fora da compe
          +tência 2026-07",                                              
      184 +        )                                                     
      185 +                                                              
      186 +    def test_rn001_fim_fora_da_competencia(self) -> None:     
      187 +        self.assertErro(                                      
      188 +            self._periodo("2026-07", "2026-07-01", "2026-08-01
          +"),                                                           
      189 +            "período inválido: fim 2026-08-01 fora da competên
          +cia 2026-07",                                                 
      190 +        )                                                     
      191 +                                                              
      192 +    def test_rn001_inicio_posterior_ao_fim(self) -> None:     
      193 +        self.assertErro(                                      
      194 +            self._periodo("2026-07", "2026-07-20", "2026-07-10
          +"),                                                           
      195 +            "período inválido: início 2026-07-20 posterior ao 
          +fim 2026-07-10",                                              
     … +44 lines (ctrl+o to expand)

⏺ Red: Processado doesn't exist yet and the module fails to import. Now the
  implementation.

⏺ Bash(cat >> reembolso/mensagens.py <<'EOF'…)
  ⎿  3:import copy
     4:import json
     5:import subprocess
     … +7 lines (ctrl+o to expand)
  ⎿  Updated reembolso/mensagens.py +13
      16  COMPETENCIA_INVALIDA = "competência inválida: {valor}"
      17  INICIO_INVALIDO = "data de início inválida: {valor}"
      18  FIM_INVALIDO = "data de fim inválida: {valor}"
      19 +                                                               
      20 +# RN-001, tabela, item 5                                       
      21 +INICIO_FORA_DA_COMPETENCIA = (                                 
      22 +    "período inválido: início {inicio} fora da competência {com
         +petencia}"                                                     
      23 +)                                                              
      24 +FIM_FORA_DA_COMPETENCIA = (                                    
      25 +    "período inválido: fim {fim} fora da competência {competenc
         +ia}"                                                           
      26 +)                                                              
      27 +INICIO_POSTERIOR_AO_FIM = "período inválido: início {inicio} po
         +sterior ao fim {fim}"                                          
      28 +                                                               
      29 +# RN-001, tabela, itens 6 e 7                                  
      30 +DESPESAS_AUSENTE = "lista de despesas ausente"                 
      31 +NENHUMA_DESPESA = "nenhuma despesa informada"                  
  ⎿  Updated reembolso/modelo.py +18
      1  """Estruturas do núcleo (plan §3). Cada uma entra com a task que
          a usa."""
      2 
      3  from dataclasses import dataclass
      4 +from typing import Any, Dict, List                              
      5 
      6 
      7  @dataclass(frozen=True)
     ...
       9      """RN-001: entrada inteira inválida → saída do §4.2."""
      10 
      11      erro: str
      12 +                                                               
      13 +                                                               
      14 +@dataclass(frozen=True)                                        
      15 +class EntradaValida:                                           
      16 +    """RN-001: entrada que passou pelos itens 2 a 7 da tabela."
         +""                                                             
      17 +                                                               
      18 +    colaborador: Dict[str, str]  # id, nome, centro_custo como 
         +vieram (§4.3)                                                  
      19 +    periodo: Dict[str, str]      # competencia, inicio, fim com
         +o vieram (§4.3)                                                
      20 +    despesas: List[Any]          # itens da lista, ainda sem av
         +aliação (RN-002)                                               
      21 +                                                               
      22 +                                                               
      23 +@dataclass(frozen=True)                                        
      24 +class Processado:                                              
      25 +    """Saída do §4.3. Os demais campos entram nas tasks T-007 e
         +m diante."""                                                   
      26 +                                                               
      27 +    colaborador: Dict[str, str]                                
      28 +    periodo: Dict[str, str]                                    
  ⎿  Updated reembolso/motor.py +9 -7
       4 
       5  from reembolso import mensagens, validacao_entrada
       6  from reembolso.leitura import Ilegivel, ObjetoLido
       7 -from reembolso.modelo import EntradaInvalida                   
       7 +from reembolso.modelo import EntradaInvalida, Processado       
       8 
       9 
      10 -def processar(documento: Union[ObjetoLido, Ilegivel]) -> Entrad
         -aInvalida:                                                     
      11 -    """§8: passo 1 (RN-001). Os passos 2 a 10 entram nas tasks 
         -T-006 a T-018."""                                              
      10 +def processar(                                                 
      11 +    documento: Union[ObjetoLido, Ilegivel],                    
      12 +) -> Union[EntradaInvalida, Processado]:                       
      13 +    """§8: passo 1 (RN-001). Os passos 2 a 10 entram nas tasks 
         +T-007 a T-018."""                                              
      14      if isinstance(documento, Ilegivel):
      15          return EntradaInvalida(erro=mensagens.ARQUIVO_ILEGIVEL)
            # RN-001, item 1
      14 -    invalida = validacao_entrada.validar(documento)            
      15 -    if invalida is not None:                                   
      16 -        return invalida                                        
      17 -    raise NotImplementedError("§8, passos seguintes: T-006 em d
         -iante")                                                        
      16 +    entrada = validacao_entrada.validar(documento)             
      17 +    if isinstance(entrada, EntradaInvalida):                   
      18 +        return entrada                                         
      19 +    return Processado(colaborador=entrada.colaborador, periodo=
         +entrada.periodo)                                               
  ⎿  Updated reembolso/validacao_entrada.py +33 -7
       2 
       3  import re
       4  from datetime import date
       5 -from typing import Any, Optional                               
       5 +from typing import Any, Optional, Union                        
       6 
       7  from reembolso import mensagens
       8  from reembolso.leitura import ObjetoLido
       9 -from reembolso.modelo import EntradaInvalida                   
       9 +from reembolso.modelo import EntradaInvalida, EntradaValida    
      10 
      11  CAMPOS_COLABORADOR = ("id", "nome", "centro_custo")  # RN-001, 
          item 2
      12  CAMPOS_PERIODO = ("competencia", "inicio", "fim")    # RN-001, 
          item 3
     ...
      40      return valor if isinstance(valor, str) else objeto.fontes[c
          ampo]
      41 
      42 
      43 -def validar(documento: ObjetoLido) -> Optional[EntradaInvalida]
         -:                                                              
      44 -    """RN-001, itens 2 a 4, na ordem da tabela (AMB-024); None 
         -se passou."""                                                  
      43 +def validar(documento: ObjetoLido) -> Union[EntradaInvalida, En
         +tradaValida]:                                                  
      44 +    """RN-001, itens 2 a 7, na ordem da tabela (AMB-024)."""   
      45      colaborador = documento.get("colaborador")
      46      if not isinstance(colaborador, ObjetoLido):
      47          return EntradaInvalida(mensagens.COLABORADOR_AUSENTE)
     ...
       69              and _COMPETENCIA.fullmatch(competencia)):
       70          return EntradaInvalida(mensagens.COMPETENCIA_INVALIDA.
           format(
       71              valor=_citado(periodo, "competencia")))
       72 -    if data_real(periodo["inicio"]) is None:                  
       72 +    inicio = data_real(periodo["inicio"])                     
       73 +    if inicio is None:                                        
       74          return EntradaInvalida(mensagens.INICIO_INVALIDO.forma
           t(
       75              valor=_citado(periodo, "inicio")))
       75 -    if data_real(periodo["fim"]) is None:                     
       76 +    fim = data_real(periodo["fim"])                           
       77 +    if fim is None:                                           
       78          return EntradaInvalida(mensagens.FIM_INVALIDO.format(
       79              valor=_citado(periodo, "fim")))
       78 -    return None                                               
       80 +                                                              
       81 +    # Item 5 (AMB-009, complemento): os textos já passaram pel
          +o item 4.                                                     
       82 +    textos = {campo: periodo[campo] for campo in CAMPOS_PERIOD
          +O}                                                            
     … +22 lines (ctrl+o to expand)

⏺ Bash(python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  Ran 40 tests in 0.104s

     OK
     … +9 lines (ctrl+o to expand)
  ⎿  Updated specs/001-motor-reembolso/tasks.md +1 -1
      114      `test_caso46_ausente_antes_de_invalido`, `test_caso47_inic
           io_numero`
      115    - **Commit:**
      116 
      117 -- [ ] **T-006** — RN-001 itens 5 a 7: coerência do período e l
          -ista de despesas                                              
      117 +- [x] **T-006** — RN-001 itens 5 a 7: coerência do período e l
          +ista de despesas                                              
      118    - **Atende:** RN-001, AMB-009 (complemento), AMB-016; casos
           14, 15, 17
      119    - **Aceite:** `test_rn001_inicio_fora_da_competencia`,
      120      `test_rn001_fim_fora_da_competencia`, `test_rn001_inicio_p
           osterior_ao_fim`,
  ⎿  Updated tests/apoio.py +6 -4
       5  import subprocess
       6  import sys
       7  from pathlib import Path
       8 -from typing import Any, Dict                                   
       8 +from typing import Any, Dict, Union                            
       9 
      10  from reembolso import motor
      11  from reembolso.leitura import ler_texto
      12 -from reembolso.modelo import EntradaInvalida                   
      12 +from reembolso.modelo import EntradaInvalida, Processado       
      13 
      14 
      15 -def processar_texto(texto: str) -> EntradaInvalida:            
      15 +def processar_texto(texto: str) -> Union[EntradaInvalida, Proce
         +ssado]:                                                        
      16      """Lê o texto como o arquivo seria lido e chama o motor, se
          m disco."""
      17      return motor.processar(ler_texto(texto))
      18 
     ...
      49      return copy.deepcopy(_ENTRADA_VALIDA)
      50 
      51 
      52 -def processar_entrada(entrada: Dict[str, Any]) -> EntradaInvali
         -da:                                                            
      52 +def processar_entrada(                                         
      53 +    entrada: Dict[str, Any],                                   
      54 +) -> Union[EntradaInvalida, Processado]:                       
      55      """Entrada montada em dicionário (sem float) → texto JSON →
           motor."""
      56      return processar_texto(json.dumps(entrada, ensure_ascii=Fal
          se))
      57 
  ⎿  Updated tests/test_rastreabilidade.py +1 -1
      19      "RN-008", "RN-009", "RN-010", "RN-011", "RN-012", "RN-013",
      20      "caso 1", "caso 2", "caso 3", "caso 4", "caso 5", "caso 6",
           "caso 7",
      21      "caso 8", "caso 9", "caso 10", "caso 11", "caso 12", "caso 
          13",
      22 -    "caso 14", "caso 15", "caso 17", "caso 19",                
      22 +    "caso 19",                                                 
      23      "caso 20", "caso 21", "caso 22", "caso 23", "caso 24", "cas
          o 25",
      24      "caso 26", "caso 27", "caso 28", "caso 29", "caso 30", "cas
          o 31",
      25      "caso 32", "caso 33", "caso 34", "caso 35", "caso 36", "cas
          o 37",

⏺ Suite green. Before reporting, I check line length (PEP 8) in the files I
  touched:

  Read 1 file (ctrl+o to expand)

⏺ Several of the hits come from accented characters, because awk counts bytes.
  Code from before this session also goes past 79, so I'm keeping the current
  style and not reformatting.

  A T-006 está pronta. A suíte está verde e o commit espera o seu ok.

  Testes criados: os 9 nomes do Aceite.
  - tests/test_rn001_entrada_inteira.py: os test_rn001_* dos itens 5 a 7 e o
    test_rn001_entrada_valida_copia_colaborador_e_periodo.
  - tests/test_casos_borda.py: os casos 14, 15 e 17.

  Valores escolhidos fora do Aceite da RN-001 (vêm da tabela da RN-001, do §4.1
  e da AMB-020):
  - test_rn001_fim_fora_da_competencia: o Aceite da RN-001 não tem exemplo para
    fim fora da competência. Usei a mensagem da tabela com fim 2026-08-01.
  - test_rn001_despesas_ausente: cobre três situações. Sem a chave, com null
    (AMB-020) e com um objeto no lugar da lista, porque a linha da tabela é
    "existe e é lista".
  - test_rn001_entrada_valida_copia_colaborador_e_periodo: a entrada tem um
    campo extra (cargo, obs), que fica de fora (§4.1: campo fora da tabela é
    ignorado). Os campos vêm fora de ordem e saem na ordem do §4.3. Um " CC-ENG 
    " sai como veio, sem cortar os espaços. Início igual ao fim é aceito ("não é
    posterior").

  Suíte: /usr/bin/python3 -m unittest roda 40 testes e passa.

  Arquivos tocados:
  - reembolso/validacao_entrada.py: itens 5 a 7. Devolve EntradaValida com as
    cópias e a lista de despesas.
  - reembolso/modelo.py: EntradaValida e Processado, este por enquanto só com
    colaborador e periodo.
  - reembolso/mensagens.py: mensagens dos itens 5 a 7.
  - reembolso/motor.py: devolve Processado quando a entrada é válida.
  - tests/apoio.py: só a anotação de tipo.
  - tests/test_rastreabilidade.py: tira os casos 14, 15 e 17 de PENDENTES.
  - specs/001-motor-reembolso/tasks.md: T-006 marcada [x].

  Duas coisas que o plan não diz e que decidi:
  - EntradaValida é uma estrutura nova. O plan §2 chama o resultado do passo 1
    de "entrada válida" sem nome. No §3, o Processado lista os campos completos.
    Ele vai ganhar recusadas, grupos e o total nas tasks seguintes, seguindo o
    "cada uma entra com a task que a usa" do modelo.py.
  - A CLI ainda quebra com entrada válida. Antes levantava NotImplementedError.
    Agora o erro é outro: a escrita só sabe gravar o §4.2. Isso já estava
    previsto para a T-019 e nenhum teste passa por esse caminho.

  Posso commitar feat(T-006): coerência do período e lista de despesas (RN-001 
  itens 5 a 7)?

✻ Worked for 2m 30s · done 10:21 AM

❯ Pode commitar                                                                 

⏺ Bash(git add reembolso/ tests/apoio.py tests/test_casos_borda.py
      tests/test_rastreabilidade.py tests/test_rn001_entrada_inteira.py
      specs/001-motor-reembolso/tasks.md…)
  ⎿  M  reembolso/mensagens.py
     M  reembolso/modelo.py
     M  reembolso/motor.py
     … +8 lines (ctrl+o to expand)

⏺ T-006 committed (3413554). On to T-007. I read RN-002, RN-007, AMB-012,
  AMB-018 and the cases.

⏺ Bash(sed -n 288,325p specs/001-motor-reembolso/spec.md && sed -n 389,421p
      specs/001-motor-reembolso/spec.md && sed -n 614,623p
      specs/001-motor-reembolso/spec.md && s…)
  ⎿  ### RN-002 — Formato de cada despesa

     **Regra:** cada despesa é verificada campo a campo, na ordem da tabela
     … +211 lines (ctrl+o to expand)

⏺ Covers T-007 fully; valor waits for T-008, and the base expense gets its own
  id and descricao so the RN-006 duplicate rule won't change these tests. The
  RN-007 codes and messages go into mensagens.py. Writing the tests first. 
  · summary

⏺ Bash(python3 - <<'EOF'
      from pathlib import Path…)  ⎿  Ran 33 tests in 0.107s

     FAILED (failures=1, errors=2)
  ⎿  Updated tests/apoio.py +26
      49      return copy.deepcopy(_ENTRADA_VALIDA)
      50 
      51 
      52 +def despesa(n: int, **campos: Any) -> Dict[str, Any]:          
      53 +    """Despesa válida nº n (id e descrição próprios), com campo
         +s trocados.                                                    
      54 +                                                               
      55 +    Um campo com valor AUSENTE é retirado da despesa.          
      56 +    """                                                        
      57 +    item = copy.deepcopy(_ENTRADA_VALIDA["despesas"][0])       
      58 +    item["id"] = "d-{:03d}".format(n)                          
      59 +    item["descricao"] = "Despesa {}".format(n)                 
      60 +    for campo, valor in campos.items():                        
      61 +        if valor is AUSENTE:                                   
      62 +            del item[campo]                                    
      63 +        else:                                                  
      64 +            item[campo] = valor                                
      65 +    return item                                                
      66 +                                                               
      67 +                                                               
      68 +AUSENTE = object()                                             
      69 +                                                               
      70 +                                                               
      71 +def entrada_com_despesas(*despesas: Any) -> Dict[str, Any]:    
      72 +    """Entrada válida com esta lista de despesas."""           
      73 +    entrada = entrada_valida()                                 
      74 +    entrada["despesas"] = list(despesas)                       
      75 +    return entrada                                             
      76 +                                                               
      77 +                                                               
      78  def processar_entrada(
      79      entrada: Dict[str, Any],
      80  ) -> Union[EntradaInvalida, Processado]:
  ⎿  Updated tests/test_casos_borda.py +41 -2
       2 
       3  import unittest
       4 
       5 -from reembolso.modelo import EntradaInvalida                   
       6 -from tests.apoio import entrada_valida, processar_entrada, proc
         -essar_texto                                                    
       5 +from reembolso.modelo import AvaliacaoDespesa, EntradaInvalida,
         + Motivo                                                        
       6 +from tests.apoio import (                                      
       7 +    AUSENTE,                                                   
       8 +    despesa,                                                   
       9 +    entrada_com_despesas,                                      
      10 +    entrada_valida,                                            
      11 +    processar_entrada,                                         
      12 +    processar_texto,                                           
      13 +)                                                              
      14 
      15 
      16  class TestCasosBorda(unittest.TestCase):
     ...
       88              EntradaInvalida(erro="nenhuma despesa informada"),
       89          )
       90 
       91 +    def test_caso23_nota_ausente_nao_assume(self) -> None:    
       92 +        resultado = processar_entrada(                        
       93 +            entrada_com_despesas(despesa(1, tem_nota_fiscal=AU
          +SENTE)))                                                      
       94 +        self.assertEqual(resultado.recusadas, [AvaliacaoDespes
          +a(                                                            
       95 +            1, "d-001",                                       
       96 +            [Motivo("campo_ausente", "campo 'tem_nota_fiscal' 
          +ausente")])])                                                 
       97 +                                                              
       98 +    def test_caso26_id_ausente_posicao_3(self) -> None:       
       99 +        resultado = processar_entrada(entrada_com_despesas(   
      100 +            despesa(1), despesa(2), despesa(3, id=AUSENTE)))  
      101 +        self.assertEqual(resultado.recusadas, [AvaliacaoDespes
          +a(                                                            
      102 +            3, None, [Motivo("campo_ausente", "campo 'id' ause
          +nte")])])                                                     
      103 +                                                              
      104 +    def test_caso38_nota_nula_ausente(self) -> None:          
      105 +        resultado = processar_entrada(                        
      106 +            entrada_com_despesas(despesa(1, tem_nota_fiscal=No
          +ne)))                                                         
      107 +        self.assertEqual(resultado.recusadas, [AvaliacaoDespes
          +a(                                                            
      108 +            1, "d-001",                                       
      109 +            [Motivo("campo_ausente", "campo 'tem_nota_fiscal' 
          +ausente")])])                                                 
      110 +                                                              
     … +15 lines (ctrl+o to expand)
  ⎿  Created tests/test_rn002_formato_despesa.py +90
       1 +"""RN-002 — Formato de cada despesa (mensagens da tabela da RN-
         +007)."""                                                       
       2 +                                                               
       3 +import unittest                                                
       4 +from typing import Any, List                                   
       5 +                                                               
       6 +from reembolso.modelo import AvaliacaoDespesa, Motivo          
       7 +from tests.apoio import (                                      
       8 +    AUSENTE,                                                   
       9 +    despesa,                                                   
      10 +    entrada_com_despesas,                                      
      11 +    processar_entrada,                                         
      12 +)                                                              
      13 +                                                               
      14 +                                                               
      15 +def recusadas(*despesas: Any) -> List[AvaliacaoDespesa]:       
      16 +    return processar_entrada(entrada_com_despesas(*despesas)).r
         +ecusadas                                                       
      17 +                                                               
      18 +                                                               
      19 +class TestRN002FormatoTextoDataNota(unittest.TestCase):        
      20 +    """RN-002: a despesa, `id`, `data`, `categoria`, `descricao
         +`,                                                             
      21 +    `fornecedor` e `tem_nota_fiscal` (AMB-012, AMB-018, AMB-020
         +, AMB-021)."""                                                 
      22 +                                                               
      23 +    def test_rn002_despesa_nao_objeto_so_fora_do_formato(self) 
         +-> None:                                                       
      24 +        self.assertEqual(                                      
      25 +            recusadas(despesa(1), "d-002", 45, ["d-003"], despe
         +sa(5)),                                                        
      26 +            [                                                  
      27 +                AvaliacaoDespesa(                              
      28 +                    posicao=posicao, id_saida=None,            
      29 +                    motivos=[Motivo("despesa_fora_do_formato", 
      30 +                                    "despesa fora do formato")]
         +,                                                              
      31 +                )                                              
      32 +                for posicao in (2, 3, 4)                       
      33 +            ],                                                 
      34 +        )                                                      
      35 +                                                               
      36 +    def test_rn002_tem_nota_nulo_ausente_sem_assumir(self) -> N
         +one:                                                           
      37 +        self.assertEqual(                                      
      38 +            recusadas(despesa(1, tem_nota_fiscal=None)),       
      39 +            [AvaliacaoDespesa(1, "d-001", [Motivo(             
      40 +                "campo_ausente", "campo 'tem_nota_fiscal' ausen
         +te")])],                                                       
     … +50 lines (ctrl+o to expand)

⏺ Red, as expected. Now the implementation:

⏺ Bash(python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  Ran 53 tests in 0.110s

     OK
  ⎿  Updated reembolso/mensagens.py +7
      29  # RN-001, tabela, itens 6 e 7
      30  DESPESAS_AUSENTE = "lista de despesas ausente"
      31  NENHUMA_DESPESA = "nenhuma despesa informada"
      32 +                                                               
      33 +# RN-007, tabela: (código, mensagem) dos motivos de recusa indi
         +vidual                                                         
      34 +DESPESA_FORA_DO_FORMATO = ("despesa_fora_do_formato", "despesa 
         +fora do formato")                                              
      35 +CAMPO_AUSENTE = ("campo_ausente", "campo '{campo}' ausente")   
      36 +TIPO_INVALIDO = ("tipo_invalido", "campo '{campo}' com tipo inv
         +álido")                                                        
      37 +CAMPO_VAZIO = ("campo_vazio", "campo '{campo}' vazio")         
      38 +DATA_INVALIDA = ("data_invalida", "data inválida: {data}")     
  ⎿  Updated reembolso/modelo.py +20 -2
      1  """Estruturas do núcleo (plan §3). Cada uma entra com a task que
          a usa."""
      2 
      3  from dataclasses import dataclass
      4 -from typing import Any, Dict, List                              
      4 +from typing import Any, Dict, List, Optional                    
      5 
      6 
      7  @dataclass(frozen=True)
     ...
      20      despesas: List[Any]          # itens da lista, ainda sem av
          aliação (RN-002)
      21 
      22 
      23 +@dataclass(frozen=True)                                        
      24 +class Motivo:                                                  
      25 +    """RN-007: motivo de recusa individual (código e mensagem d
         +a tabela)."""                                                  
      26 +                                                               
      27 +    codigo: str                                                
      28 +    mensagem: str                                              
      29 +                                                               
      30 +                                                               
      31 +@dataclass(frozen=True)                                        
      32 +class AvaliacaoDespesa:                                        
      33 +    """RN-002 a RN-007: uma despesa da entrada. Recusada ⇔ moti
         +vos não vazio."""                                              
      34 +                                                               
      35 +    posicao: int              # a partir de 1 (AMB-018, decisão
         + 2)                                                            
      36 +    id_saida: Optional[str]   # None quando o id é ausente ou i
         +nválido                                                        
      37 +    motivos: List[Motivo]                                      
      38 +                                                               
      39 +                                                               
      40  @dataclass(frozen=True)
      41  class Processado:
      25 -    """Saída do §4.3. Os demais campos entram nas tasks T-007 e
         -m diante."""                                                   
      42 +    """Saída do §4.3. Os demais campos entram nas tasks T-014 e
         +m diante."""                                                   
      43 
      44      colaborador: Dict[str, str]
      45      periodo: Dict[str, str]
      46 +    recusadas: List[AvaliacaoDespesa]  # despesas_recusadas, or
         +dem da entrada                                                 
  ⎿  Updated reembolso/motor.py +11 -3
      2 
      3  from typing import Union
      4 
      5 -from reembolso import mensagens, validacao_entrada              
      5 +from reembolso import mensagens, recusa_individual, validacao_en
        +trada                                                           
      6  from reembolso.leitura import Ilegivel, ObjetoLido
      7  from reembolso.modelo import EntradaInvalida, Processado
      8 
     ...
      10  def processar(
      11      documento: Union[ObjetoLido, Ilegivel],
      12  ) -> Union[EntradaInvalida, Processado]:
      13 -    """§8: passo 1 (RN-001). Os passos 2 a 10 entram nas tasks 
         -T-007 a T-018."""                                              
      13 +    """§8: passos 1 (RN-001) e 2 (RN-002, sem o valor: T-008). 
      14 +                                                               
      15 +    Os passos 3 a 10 entram nas tasks T-009 a T-018.           
      16 +    """                                                        
      17      if isinstance(documento, Ilegivel):
      18          return EntradaInvalida(erro=mensagens.ARQUIVO_ILEGIVEL)
            # RN-001, item 1
      19      entrada = validacao_entrada.validar(documento)
      20      if isinstance(entrada, EntradaInvalida):
      21          return entrada
      19 -    return Processado(colaborador=entrada.colaborador, periodo=
         -entrada.periodo)                                               
      22 +    avaliacoes = recusa_individual.avaliar(entrada.despesas)   
      23 +    return Processado(                                         
      24 +        colaborador=entrada.colaborador,                       
      25 +        periodo=entrada.periodo,                               
      26 +        recusadas=[a for a in avaliacoes if a.motivos],  # RN-0
         +07                                                             
      27 +    )                                                          
  ⎿  Created reembolso/recusa_individual.py +77
       1 +"""§8, passos 2 a 7: recusa individual de cada despesa (RN-002 
         +a RN-007).                                                     
       2 +                                                               
       3 +Núcleo puro. Os motivos são acumulados na ordem da RN-007.     
       4 +"""                                                            
       5 +                                                               
       6 +from typing import Any, List, Optional, Tuple                  
       7 +                                                               
       8 +from reembolso import mensagens                                
       9 +from reembolso.leitura import ObjetoLido                       
      10 +from reembolso.modelo import AvaliacaoDespesa, Motivo          
      11 +from reembolso.validacao_entrada import data_real, texto_nao_va
         +zio                                                            
      12 +                                                               
      13 +                                                               
      14 +def _motivo(par: Tuple[str, str], **valores: str) -> Motivo:   
      15 +    codigo, mensagem = par                                     
      16 +    return Motivo(codigo, mensagem.format(**valores))          
      17 +                                                               
      18 +                                                               
      19 +def _texto(despesa: ObjetoLido, campo: str, nao_vazio: bool) ->
         + List[Motivo]:                                                 
      20 +    """RN-002: campo de texto (presente, texto e, se pedido, nã
         +o vazio)."""                                                   
      21 +    valor = despesa.get(campo)                                 
      22 +    if valor is None:  # nulo conta como ausente (AMB-020)     
      23 +        return [_motivo(mensagens.CAMPO_AUSENTE, campo=campo)] 
      24 +    if not isinstance(valor, str):                             
      25 +        return [_motivo(mensagens.TIPO_INVALIDO, campo=campo)] 
      26 +    if nao_vazio and not texto_nao_vazio(valor):  # AMB-021    
      27 +        return [_motivo(mensagens.CAMPO_VAZIO, campo=campo)]   
      28 +    return []                                                  
      29 +                                                               
      30 +                                                               
      31 +def _data(despesa: ObjetoLido) -> List[Motivo]:                
      32 +    """RN-002: `data` presente, texto e data real AAAA-MM-DD (D
         +T-009)."""                                                     
      33 +    motivos = _texto(despesa, "data", nao_vazio=False)         
      34 +    if not motivos and data_real(despesa["data"]) is None:     
      35 +        motivos = [_motivo(mensagens.DATA_INVALIDA, data=despes
         +a["data"])]                                                    
      36 +    return motivos                                             
      37 +                                                               
      38 +                                                               
      39 +def _tem_nota_fiscal(despesa: ObjetoLido) -> List[Motivo]:     
      40 +    """RN-002: `tem_nota_fiscal` presente e verdadeiro ou falso
         +."""                                                           
     … +37 lines (ctrl+o to expand)
  ⎿  Updated tests/apoio.py +3 -3
      49      return copy.deepcopy(_ENTRADA_VALIDA)
      50 
      51 
      52 +AUSENTE = object()  # marcador: em despesa(), retira o campo   
      53 +                                                               
      54 +                                                               
      55  def despesa(n: int, **campos: Any) -> Dict[str, Any]:
      56      """Despesa válida nº n (id e descrição próprios), com campo
          s trocados.
      57 
     ...
      68      return item
      69 
      70 
      68 -AUSENTE = object()                                             
      69 -                                                               
      70 -                                                               
      71  def entrada_com_despesas(*despesas: Any) -> Dict[str, Any]:
      72      """Entrada válida com esta lista de despesas."""
      73      entrada = entrada_valida()
  ⎿  … +1 file changed

⏺ Green. Now I mark T-007 [x] and run the suite again with the Aceite check:

⏺ Bash(sed -i '' 's/^- \[ \] \*\*T-007\*\*/- [x] **T-007**/'
      specs/001-motor-reembolso/tasks.md && /usr/bin/python3 -m unittest 2>&1 |
      tail -3 && git status --short)
  ⎿  Ran 53 tests in 0.108s

     OK
     … +9 lines (ctrl+o to expand)
  ⎿  Updated specs/001-motor-reembolso/tasks.md +1 -1
      124      `test_caso17_lista_vazia`
      125    - **Commit:**
      126 
      127 -- [ ] **T-007** — RN-002: despesa não-objeto e campos de texto
          -, data e nota                                                 
      127 +- [x] **T-007** — RN-002: despesa não-objeto e campos de texto
          +, data e nota                                                 
      128    - `recusa_individual.py` com `id`, `data`, `categoria`, `des
           cricao`,
      129      `fornecedor`, `tem_nota_fiscal`; `AvaliacaoDespesa` com `p
           osicao` e
      130      `id_saida`; `despesas_recusadas` na ordem da entrada; mens
           agens de formato da

⏺ A T-007 está pronta. A suíte está verde e o commit espera o seu ok.

  Testes criados: os 13 nomes do Aceite.
  - tests/test_rn002_formato_despesa.py (novo): os 8 testes test_rn002_*.
  - tests/test_casos_borda.py: os casos 23, 26, 38, 40 e 42.

  Cada teste compara a entrada inteira de despesas_recusadas: posicao, id e a
  lista de motivos com código e mensagem completos da tabela da RN-007.

  Valores que vão além do Aceite:
  - test_rn002_despesa_nao_objeto_so_fora_do_formato: usa texto, número e lista
    no meio de duas despesas válidas. Saem só as posições 2, 3 e 4, cada uma com
    o único motivo e id nulo.
  - test_rn002_tem_nota_numero_tipo_invalido: usa 1, 0 e "true". O risco do bool
    está no plan §7.

  Suíte: /usr/bin/python3 -m unittest roda 53 testes e passa.

  Arquivos tocados:
  - reembolso/recusa_individual.py (novo): a despesa e os campos id, data,
    categoria, descricao, fornecedor e tem_nota_fiscal, na ordem da tabela.
    Acumula todos os motivos e calcula o id_saida.
  - reembolso/modelo.py: Motivo e AvaliacaoDespesa, esta por enquanto sem o
    campo despesa, que entra quando os grupos precisarem dele. O Processado
    ganha recusadas.
  - reembolso/mensagens.py: pares (código, mensagem) da RN-007 para os motivos
    de formato.
  - reembolso/motor.py: chama o passo 2.
  - tests/apoio.py: despesa(n, **campos), com id e descrição próprios e o
    marcador AUSENTE para tirar um campo, e entrada_com_despesas(...).
  - tests/test_rastreabilidade.py: tira a RN-002 e os casos 23, 26, 38, 40 e 42
    de PENDENTES.
  - specs/001-motor-reembolso/tasks.md: T-007 marcada [x].

  A RN-002 saiu de PENDENTES sem o valor. Esse buraco é o que o teste da T-023
  cobre: quando a T-008 for marcada [x], o Aceite dela será exigido inteiro.

  Posso commitar feat(T-007): formato da despesa — não-objeto, textos, data e 
  nota (RN-002)?

✻ Crunched for 1m 29s · done 10:24 AM

❯ pode commitar                                                                 

⏺ Bash(git add reembolso/ tests/apoio.py tests/test_casos_borda.py
      tests/test_rastreabilidade.py tests/test_rn002_formato_despesa.py
      specs/001-motor-reembolso/tasks.md…)
  ⎿  3a52a0d feat(T-007): formato da despesa — não-objeto, textos, data e n
     ota (RN-002)

⏺ T-007 committed (3a52a0d). On to T-008. I read AMB-014, AMB-017 and AMB-026:

⏺ Bash(sed -n 635,645p specs/001-motor-reembolso/spec.md && sed -n 667,676p
      specs/001-motor-reembolso/spec.md && sed -n 772,784p
      specs/001-motor-reembolso/spec.md)
  ⎿  ### AMB-014 — Valor com mais de duas casas decimais

     **Tipo:** fronteira
     … +58 lines (ctrl+o to expand)

⏺ Sobre T-008, estou aplicando a regra geral do RN-002 a dois casos que não
  estão no Aceite: 0.000 sai com valor_zero e valor_casas_decimais, e -0.00 sai
  com valor_zero. Também vou adicionar numero("54.90") ao apoio.py para escrever
  os números como literais nos testes. · summary

⏺ Bash(python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  Ran 68 tests in 0.114s

     FAILED (failures=18)
  ⎿  Updated tests/apoio.py +16 -2
      2 
      3  import copy
      4  import json
      5 +import re                                                       
      6  import subprocess
      7  import sys
      8  from pathlib import Path
     ...
      76      return entrada
      77 
      78 
      79 +_MARCA_NUMERO = "§numero§"                                     
      80 +                                                               
      81 +                                                               
      82 +def numero(literal: str) -> str:                               
      83 +    """Número escrito no JSON exatamente como `literal` (ex.: "
         +33.330")."""                                                   
      84 +    return _MARCA_NUMERO + literal                             
      85 +                                                               
      86 +                                                               
      87  def processar_entrada(
      88      entrada: Dict[str, Any],
      89  ) -> Union[EntradaInvalida, Processado]:
      81 -    """Entrada montada em dicionário (sem float) → texto JSON →
         - motor."""                                                     
      82 -    return processar_texto(json.dumps(entrada, ensure_ascii=Fal
         -se))                                                           
      90 +    """Entrada montada em dicionário (sem float) → texto JSON →
         + motor.                                                        
      91 +                                                               
      92 +    Os valores criados por numero() viram o número escrito como
         + veio.                                                         
      93 +    """                                                        
      94 +    texto = json.dumps(entrada, ensure_ascii=False)            
      95 +    texto = re.sub('"' + _MARCA_NUMERO + '([^"]*)"', r"\1", tex
         +to)                                                            
      96 +    return processar_texto(texto)                              
      97 
      98 
      99  RAIZ = Path(__file__).resolve().parent.parent
  ⎿  Updated tests/test_casos_borda.py +41
       8      despesa,
       9      entrada_com_despesas,
      10      entrada_valida,
      11 +    numero,                                                    
      12      processar_entrada,
      13      processar_texto,
      14  )
     ...
      121          self.assertEqual(resultado.recusadas, [AvaliacaoDespes
           a(
      122              1, "d-001", [Motivo("campo_vazio", "campo 'fornece
           dor' vazio")])])
      123 
      124 +    def _recusadas_pelo_valor(self, valor: object) -> list:   
      125 +        return processar_entrada(                             
      126 +            entrada_com_despesas(despesa(1, valor=valor))).rec
          +usadas                                                        
      127 +                                                              
      128 +    def test_caso19_valor_zero(self) -> None:                 
      129 +        self.assertEqual(self._recusadas_pelo_valor(numero("0"
          +)), [                                                         
      130 +            AvaliacaoDespesa(1, "d-001", [                    
      131 +                Motivo("valor_zero", "valor igual a zero")])])
      132 +                                                              
      133 +    def test_caso21_tres_casas_sem_arredondar(self) -> None:  
      134 +        self.assertEqual(self._recusadas_pelo_valor(numero("33
          +.333")), [                                                    
      135 +            AvaliacaoDespesa(1, "d-001", [Motivo(             
      136 +                "valor_casas_decimais",                       
      137 +                "valor com mais de duas casas decimais")])])  
      138 +                                                              
      139 +    def test_caso22_valor_como_texto(self) -> None:           
      140 +        self.assertEqual(self._recusadas_pelo_valor("45,00"), 
          +[                                                             
      141 +            AvaliacaoDespesa(1, "d-001", [Motivo(             
      142 +                "tipo_invalido", "campo 'valor' com tipo invál
          +ido")])])                                                     
      143 +                                                              
      144 +    def test_caso25_varios_erros_em_ordem(self) -> None:      
      145 +        resultado = processar_entrada(entrada_com_despesas(des
          +pesa(                                                         
      146 +            1, data="2026-07-32", valor=numero("0"),          
      147 +            tem_nota_fiscal=AUSENTE)))                        
      148 +        self.assertEqual(                                     
      149 +            [m.codigo for m in resultado.recusadas[0].motivos]
          +,                                                             
      150 +            ["data_invalida", "valor_zero", "campo_ausente"], 
      151 +        )                                                     
      152 +                                                              
      153 +    def test_caso48_zero_a_direita_terceira_casa(self) -> None
          +:                                                             
     … +13 lines (ctrl+o to expand)
  ⎿  Updated tests/test_rn002_formato_despesa.py +60
       8      AUSENTE,
       9      despesa,
      10      entrada_com_despesas,
      11 +    numero,                                                    
      12      processar_entrada,
      13  )
      14 
      15 +NEGATIVO = Motivo("valor_negativo", "valor negativo")          
      16 +ZERO = Motivo("valor_zero", "valor igual a zero")              
      17 +CASAS = Motivo("valor_casas_decimais", "valor com mais de duas 
         +casas decimais")                                               
      18 +VALOR_TIPO = Motivo("tipo_invalido", "campo 'valor' com tipo in
         +válido")                                                       
      19 +                                                               
      20 
      21  def recusadas(*despesas: Any) -> List[AvaliacaoDespesa]:
      22      return processar_entrada(entrada_com_despesas(*despesas)).r
          ecusadas
     ...
       92          )
       93 
       94 
       95 +class TestRN002Valor(unittest.TestCase):                      
       96 +    """RN-002: `valor` (AMB-012, AMB-014, AMB-017, AMB-026).""
          +"                                                             
       97 +                                                              
       98 +    def assertMotivosDoValor(self, valor: Any, motivos: List[M
          +otivo]) -> None:                                              
       99 +        self.assertEqual(                                     
      100 +            recusadas(despesa(1, valor=valor)),               
      101 +            [AvaliacaoDespesa(1, "d-001", motivos)],          
      102 +        )                                                     
      103 +                                                              
      104 +    def test_rn002_d009_valor_negativo(self) -> None:         
      105 +        self.assertMotivosDoValor(numero("-45.00"), [NEGATIVO]
          +)                                                             
      106 +                                                              
      107 +    def test_rn002_d011_mais_de_duas_casas(self) -> None:     
      108 +        self.assertMotivosDoValor(numero("33.333"), [CASAS])  
      109 +                                                              
      110 +    def test_rn002_valores_54_9_54_90_89_validos(self) -> None
          +:                                                             
      111 +        for literal in ["54.9", "54.90", "89"]:               
      112 +            with self.subTest(valor=literal):                 
      113 +                self.assertEqual(                             
      114 +                    recusadas(despesa(1, valor=numero(literal)
          +)), [])                                                       
      115 +                                                              
      116 +    def test_rn002_33_330_casas_como_escritas(self) -> None:  
     … +34 lines (ctrl+o to expand)

⏺ Red (18 failures). Now the implementation:

⏺ Bash(cat >> reembolso/mensagens.py <<'EOF'
      VALOR_NEGATIVO = ("valor_negativo", "valor negativo")…)
  ⎿  PENDENTES = [
         "RN-003", "RN-004", "RN-005", "RN-006", "RN-007",
         "RN-008", "RN-009", "RN-010", "RN-011", "RN-012", "RN-013",
     … +21 lines (ctrl+o to expand)
  ⎿  Updated reembolso/mensagens.py +5
      36  TIPO_INVALIDO = ("tipo_invalido", "campo '{campo}' com tipo inv
          álido")
      37  CAMPO_VAZIO = ("campo_vazio", "campo '{campo}' vazio")
      38  DATA_INVALIDA = ("data_invalida", "data inválida: {data}")
      39 +VALOR_NEGATIVO = ("valor_negativo", "valor negativo")          
      40 +VALOR_ZERO = ("valor_zero", "valor igual a zero")              
      41 +VALOR_CASAS_DECIMAIS = (                                       
      42 +    "valor_casas_decimais", "valor com mais de duas casas decim
         +ais"                                                           
      43 +)                                                              
  ⎿  Updated reembolso/motor.py +1 -1
      10  def processar(
      11      documento: Union[ObjetoLido, Ilegivel],
      12  ) -> Union[EntradaInvalida, Processado]:
      13 -    """§8: passos 1 (RN-001) e 2 (RN-002, sem o valor: T-008). 
      13 +    """§8: passos 1 (RN-001) e 2 (RN-002).                     
      14 
      15      Os passos 3 a 10 entram nas tasks T-009 a T-018.
      16      """
  ⎿  Updated reembolso/recusa_individual.py +22 -1
       3  Núcleo puro. Os motivos são acumulados na ordem da RN-007.
       4  """
       5 
       6 +from decimal import Decimal                                    
       7  from typing import Any, List, Optional, Tuple
       8 
       9  from reembolso import mensagens
       9 -from reembolso.leitura import ObjetoLido                       
      10 +from reembolso.leitura import NumeroLido, ObjetoLido           
      11  from reembolso.modelo import AvaliacaoDespesa, Motivo
      12  from reembolso.validacao_entrada import data_real, texto_nao_va
          zio
      13 
     ...
      37      return motivos
      38 
      39 
      40 +def _valor(despesa: ObjetoLido) -> List[Motivo]:               
      41 +    """RN-002: `valor` presente, número, > 0, até duas casas (D
         +T-002)."""                                                     
      42 +    valor = despesa.get("valor")                               
      43 +    if valor is None:  # AMB-020                               
      44 +        return [_motivo(mensagens.CAMPO_AUSENTE, campo="valor")
         +]                                                              
      45 +    if not isinstance(valor, NumeroLido) or "e" in valor.litera
         +l.lower():                                                     
      46 +        # texto, verdadeiro/falso, lista...; expoente (AMB-026,
         + complemento 2)                                                
      47 +        return [_motivo(mensagens.TIPO_INVALIDO, campo="valor")
         +]                                                              
      48 +    motivos = []                                               
      49 +    quantia = Decimal(valor.literal)                           
      50 +    if quantia < 0:                                            
      51 +        motivos.append(_motivo(mensagens.VALOR_NEGATIVO))  # AM
         +B-012                                                          
      52 +    elif quantia == 0:                                         
      53 +        motivos.append(_motivo(mensagens.VALOR_ZERO))  # AMB-01
         +7                                                              
      54 +    if len(valor.literal.partition(".")[2]) > 2:  # como escrit
         +o (AMB-026)                                                    
      55 +        motivos.append(_motivo(mensagens.VALOR_CASAS_DECIMAIS))
         +  # AMB-014                                                    
      56 +    return motivos                                             
      57 +                                                               
      58 +                                                               
      59  def _tem_nota_fiscal(despesa: ObjetoLido) -> List[Motivo]:
      60      """RN-002: `tem_nota_fiscal` presente e verdadeiro ou falso
          ."""
      61      valor = despesa.get("tem_nota_fiscal")
     ...
      74          + _texto(despesa, "categoria", nao_vazio=False)
      75          + _texto(despesa, "descricao", nao_vazio=True)
      76          + _texto(despesa, "fornecedor", nao_vazio=True)
     … +4 lines (ctrl+o to expand)
  ⎿  Updated specs/001-motor-reembolso/tasks.md +1 -1
      144      `test_caso42_fornecedor_tab_e_quebra`
      145    - **Commit:**
      146 
      147 -- [ ] **T-008** — RN-002: valor (negativo, zero, casas como es
          -critas, expoente, tipo)                                       
      147 +- [x] **T-008** — RN-002: valor (negativo, zero, casas como es
          +critas, expoente, tipo)                                       
      148    - **Atende:** RN-002, AMB-012, AMB-014, AMB-017, AMB-026 (ca
           sas e
      149      complemento 2); casos 19, 21, 22, 25, 48, 50
      150    - **Aceite:** `test_rn002_d009_valor_negativo`,
  ⎿  Updated tests/test_rastreabilidade.py +3 -4
      19      "RN-008", "RN-009", "RN-010", "RN-011", "RN-012", "RN-013",
      20      "caso 1", "caso 2", "caso 3", "caso 4", "caso 5", "caso 6",
           "caso 7",
      21      "caso 8", "caso 9", "caso 10", "caso 11", "caso 12", "caso 
          13",
      22 -    "caso 19",                                                 
      23 -    "caso 20", "caso 21", "caso 22", "caso 24", "caso 25",     
      22 +        "caso 20", "caso 24",                                  
      23      "caso 27", "caso 28", "caso 29", "caso 30", "caso 31",
      24      "caso 32", "caso 33", "caso 34", "caso 35", "caso 36", "cas
          o 37",
      25      "caso 43",
      27 -    "caso 44", "caso 45", "caso 48", "caso 49",                
      28 -    "caso 50", "caso 51", "caso 53", "caso 54",                
      26 +    "caso 44", "caso 45", "caso 49",                           
      27 +    "caso 51", "caso 53", "caso 54",                           
      28  ]
      29 
      30 

⏺ Green. Let me tidy the PENDENTES layout, which ended up misaligned after the
  removals:

⏺ Bash(python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  Ran 68 tests in 0.147s

     OK
  ⎿  Updated tests/test_rastreabilidade.py +4 -6
      19      "RN-008", "RN-009", "RN-010", "RN-011", "RN-012", "RN-013",
      20      "caso 1", "caso 2", "caso 3", "caso 4", "caso 5", "caso 6",
           "caso 7",
      21      "caso 8", "caso 9", "caso 10", "caso 11", "caso 12", "caso 
          13",
      22 -        "caso 20", "caso 24",                                  
      23 -    "caso 27", "caso 28", "caso 29", "caso 30", "caso 31",     
      24 -    "caso 32", "caso 33", "caso 34", "caso 35", "caso 36", "cas
         -o 37",                                                         
      25 -    "caso 43",                                                 
      26 -    "caso 44", "caso 45", "caso 49",                           
      27 -    "caso 51", "caso 53", "caso 54",                           
      22 +    "caso 20", "caso 24", "caso 27", "caso 28", "caso 29", "cas
         +o 30",                                                         
      23 +    "caso 31", "caso 32", "caso 33", "caso 34", "caso 35", "cas
         +o 36",                                                         
      24 +    "caso 37", "caso 43", "caso 44", "caso 45", "caso 49", "cas
         +o 51",                                                         
      25 +    "caso 53", "caso 54",                                      
      26  ]
      27 
      28 

⏺ A T-008 está pronta. A suíte está verde e o commit espera o seu ok.

  Testes criados: os 15 nomes do Aceite.
  - tests/test_rn002_formato_despesa.py: os 9 testes test_rn002_* do valor, numa
    classe nova.
  - tests/test_casos_borda.py: os casos 19, 21, 22, 25, 48 e 50.

  Os valores vêm do Aceite da RN-002, da AMB-026 e do §7. Os números entram no
  JSON escritos exatamente como na spec (54.90, 33.330, -45.333), sem passar por
  float. Valores que acrescentei, todos da própria spec:
  - 45.000 em test_rn002_33_330_casas_como_escritas. É exemplo da AMB-026.
  - 4.5E+1 em test_rn002_expoente_tipo_invalido. O expoente com E maiúsculo
    também precisa ser recusado.
  - false em test_rn002_valor_booleano_tipo_invalido, além de true.

  Suíte: /usr/bin/python3 -m unittest roda 68 testes e passa. Antes da
  implementação eram 18 falhas.

  Arquivos tocados:
  - reembolso/recusa_individual.py: _valor, entre fornecedor e tem_nota_fiscal.
    Verifica ausente ou nulo, depois tipo (não número, ou com expoente), depois
    negativo ou zero, depois casas contadas no texto.
  - reembolso/mensagens.py: os três motivos de valor da RN-007.
  - reembolso/motor.py: só a docstring.
  - tests/apoio.py: a função numero("33.330").
  - tests/test_rastreabilidade.py: tira os casos 19, 21, 22, 25, 48 e 50 de
    PENDENTES e reorganiza as linhas da lista, que ficou com os mesmos itens.
  - specs/001-motor-reembolso/tasks.md: T-008 marcada [x].

  Como avisei antes dos testes, pela regra geral "todos os problemas viram
  motivos", 0.000 sai com valor_zero e valor_casas_decimais, e -0.00 sai só com
  valor_zero. Nenhum dos dois tem teste. Se quiser outra leitura, é mudança de
  spec.

  Posso commitar feat(T-008): valor da despesa — negativo, zero, casas como 
  escritas, expoente e tipo (RN-002)? Depois disso, faço o docs(tasks) com os
  hashes das tasks desta sessão (T-023 e T-005 a T-008).

✻ Churned for 1m 14s · done 10:27 AM

※ recap: Estamos implementando as tasks T-005 a T-008. A T-023 e as tasks T-005 a T-007 já estão commitadas, e a T-008 está pronta, com 68 testes passando. Falta o seu ok para o commit `feat(T-008)`; depois dele, faço o `docs(tasks)` com os hashes. (turn off recaps in /config)

❯ Pode commitar.                                                                

⏺ Bash(git add reembolso/ tests/apoio.py tests/test_casos_borda.py
      tests/test_rastreabilidade.py tests/test_rn002_formato_despesa.py
      specs/001-motor-reembolso/tasks.md…)
  ⎿  361fa50 feat(T-008): valor da despesa — negativo, zero, casas como esc
     ritas, expoente e tipo (RN-002)
     3a52a0d feat(T-007): formato da despesa — não-objeto, textos, data e n
     … +12 lines (ctrl+o to expand)

⏺ Now the docs(tasks) commit with the hashes:

⏺ Bash(python3 - <<'EOF'
      from pathlib import Path…)
  ⎿   specs/001-motor-reembolso/tasks.md | 10 +++++-----
      1 file changed, 5 insertions(+), 5 deletions(-)
     58:  - **Commit:** `d97d7bc`
     … +11 lines (ctrl+o to expand)
  ⎿  Updated specs/001-motor-reembolso/tasks.md +5 -5
      92      Aceite de cada task `[x]`.
      93    - **Atende:** plan DT-011 (rubrica, critério 2)
      94    - **Aceite:** `test_dt011_task_concluida_tem_teste_de_todo_ac
          eite`
      95 -  - **Commit:**                                                
      95 +  - **Commit:** `6694732`                                      
      96 
      97  ## Fase 2 — Regras de negócio (na ordem do §8)
      98 
     ...
      112      `test_caso16_varios_erros_informa_so_o_primeiro`,
      113      `test_caso39_nome_nulo_ausente`, `test_caso41_nome_so_espa
           co_invalido`,
      114      `test_caso46_ausente_antes_de_invalido`, `test_caso47_inic
           io_numero`
      115 -  - **Commit:**                                               
      115 +  - **Commit:** `80854c5`                                     
      116 
      117  - [x] **T-006** — RN-001 itens 5 a 7: coerência do período e l
           ista de despesas
      118    - **Atende:** RN-001, AMB-009 (complemento), AMB-016; casos
           14, 15, 17
     ...
      122      `test_rn001_entrada_valida_copia_colaborador_e_periodo`,
      123      `test_caso14_inicio_fora_da_competencia`, `test_caso15_ini
           cio_depois_do_fim`,
      124      `test_caso17_lista_vazia`
      125 -  - **Commit:**                                               
      125 +  - **Commit:** `3413554`                                     
      126 
      127  - [x] **T-007** — RN-002: despesa não-objeto e campos de texto
           , data e nota
      128    - `recusa_individual.py` com `id`, `data`, `categoria`, `des
           cricao`,
     ...
      142      `test_caso23_nota_ausente_nao_assume`, `test_caso26_id_aus
           ente_posicao_3`,
      143      `test_caso38_nota_nula_ausente`, `test_caso40_descricao_so
           _espacos`,
      144      `test_caso42_fornecedor_tab_e_quebra`
      145 -  - **Commit:**                                               
      145 +  - **Commit:** `3a52a0d`                                     
      146 
      147  - [x] **T-008** — RN-002: valor (negativo, zero, casas como es
           critas, expoente, tipo)
      148    - **Atende:** RN-002, AMB-012, AMB-014, AMB-017, AMB-026 (ca
           sas e
     ...
      157      `test_caso19_valor_zero`, `test_caso21_tres_casas_sem_arre
           dondar`,
      158      `test_caso22_valor_como_texto`, `test_caso25_varios_erros_
           em_ordem`,
      159      `test_caso48_zero_a_direita_terceira_casa`, `test_caso50_v
           alor_com_expoente`
      160 -  - **Commit:**                                               
      160 +  - **Commit:** `361fa50`                                     
      161 
      162  - [ ] **T-009** — RN-003: id repetido
      163    - **Atende:** RN-003, AMB-018 (decisão 2), AMB-019 (decisão
           3, complemento),

⏺ Terminei a sessão: o teste novo de rastreabilidade (T-023) e as tasks T-005 a
  T-008 estão feitos e commitados. A suíte roda 68 testes e passa com
  /usr/bin/python3, e a árvore está limpa.

  ┌─────────┬────────────────────────────────────────────────────────────────┐
  │ Commit  │                             O quê                              │
  ├─────────┼────────────────────────────────────────────────────────────────┤
  │ 126abdd │ docs(plan): DT-011 passa a exigir teste para cada nome do      │
  │         │ Aceite de task concluída                                       │
  ├─────────┼────────────────────────────────────────────────────────────────┤
  │ de45979 │ docs(tasks): cria a T-023                                      │
  ├─────────┼────────────────────────────────────────────────────────────────┤
  │ 6694732 │ feat(T-023): o teste novo de rastreabilidade                   │
  ├─────────┼────────────────────────────────────────────────────────────────┤
  │ 80854c5 │ feat(T-005): RN-001, itens 2 a 4 (colaborador e período)       │
  ├─────────┼────────────────────────────────────────────────────────────────┤
  │ 3413554 │ feat(T-006): RN-001, itens 5 a 7 (coerência do período e lista │
  │         │  de despesas)                                                  │
  ├─────────┼────────────────────────────────────────────────────────────────┤
  │ 3a52a0d │ feat(T-007): RN-002, formato da despesa sem o valor            │
  ├─────────┼────────────────────────────────────────────────────────────────┤
  │ 361fa50 │ feat(T-008): RN-002, valor da despesa                          │
  ├─────────┼────────────────────────────────────────────────────────────────┤
  │ 2a45e97 │ docs(tasks): hashes das cinco tasks                            │
  └─────────┴────────────────────────────────────────────────────────────────┘

  Pontos para a próxima sessão:
  - CLI com entrada válida: ainda quebra, porque a escrita só sabe gravar a
    saída de entrada inválida (§4.2). Já estava previsto para a T-019, e nenhum
    teste passa por esse caminho.
  - Valor 0.000 e -0.00: segui a regra geral "todos os problemas viram motivos".
    0.000 sai com valor_zero e valor_casas_decimais, e -0.00 sai só com
    valor_zero. Nenhum dos dois tem teste. Se quiser outra leitura, é mudança de
    spec.

  Falta só exportar a sessão. No prompt, rode:

  /export docs/sessions/07-impl-validacao.md

  Depois, o commit:

  git add docs/sessions/07-impl-validacao.md && git commit -m "docs(sessions): 
  exporta sessão 07 — implementação da validação (T-023, T-005 a T-008)"

✻ Cogitated for 15s · done 10:34 AM

※ recap: Implementei a validação de entrada e de cada despesa: T-023 e T-005 a T-008 estão commitadas, com 68 testes passando e os hashes registrados. Falta você rodar `/export docs/sessions/07-impl-validacao.md` e fazer o commit `docs(sessions)` que deixei pronto. (turn off recaps in /config)