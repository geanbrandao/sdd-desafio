▗ ▗   ▖ ▖  Claude Code v2.1.326
           Opus 5.5 · Claude Pro
 ▘▘   ▝▝   ~/IdeaProjects/sdd-desafio


❯ /clear                                                                        

❯ Leia CLAUDE.md, specs/001-motor-reembolso/tasks.md e plan.md, e as seções da  
  spec                                                                          
    citadas em "Atende" das tasks T-024 a T-027. Não leia docs/sessions/ nem    
    docs/ORQUESTRACAO.md.                                                       
                                                                                
    Objetivo: implementar as tasks T-024 a T-027, uma por vez, na ordem.        
                                                                                
    Para cada task:                                                             
  1. Escreva primeiro os testes do "Aceite", com os nomes exatos, a partir da   
  spec                                                                          
     (os números do Aceite das RN e do §7), não a partir do código. Aplique os  
  itens                                                                         
     "Muda" e "Substitui" da task.                                              
  2. Implemente o mínimo para passar. Tire os IDs da task de PENDENTES.         
  3. Rode /usr/bin/python3 -m unittest. A suíte inteira precisa estar verde (as 
     expected failures previstas no tasks.md são permitidas).                   
  4. Pare e me mostre: testes criados ou mudados, resultado da suíte e arquivos 
     tocados. Só commite com meu ok, com o prefixo que o tasks.md indica para a 
     task, junto com o [x] dela.                                                
                                                                                
    Se um teste do Aceite contradiz a spec, se a spec não basta para decidir um 
    comportamento ou se o plan não funciona como descrito, pare e me diga antes 
  de                                                                            
    escolher. Regra nova é bug de spec e vai para o DECISIONS.md primeiro.      
                                                                                
    No fim: um commit docs(tasks) preenchendo os hashes das tasks da sessão. Me 
  lembre                                                                        
    do /export docs/sessions/13-impl-envelope-arquivos-cli.md e do commit       
    docs(sessions).                                                             

⏺ Vou começar lendo CLAUDE.md (já carregado), tasks.md e plan.md.

  Searched for 1 pattern, read 2 files, listed 1 directory · 1 failed (ctrl+o to expand)

⏺ Bash(sed -n 55,140p specs/001-motor-reembolso/spec.md; echo ----; sed -n
      380,422p specs/001-motor-reembolso/spec.md; echo ----; sed -n 671,680p
      specs/001-motor-reemb…)
  ⎿  ## 4. Entrada e saída

     O sistema é acionado com um arquivo de entrada e um caminho de arquivo
     … +210 lines (ctrl+o to expand)

⏺ Bash(sed -n 1079,1210p specs/001-motor-reembolso/spec.md; sed -n 1296,1315p
      specs/001-motor-reembolso/spec.md)
  ⎿  ### AMB-028 — Falhas de execução

     **Tipo:** dado ausente
     … +333 lines (ctrl+o to expand)

⏺ Bash(sed -n 1206,1216p specs/001-motor-reembolso/spec.md; echo; cat
      tests/apoio.py tests/test_rastreabilidade.py)
  ⎿  ## 7. Casos de borda

     Salvo indicação, período 2026-07-01 a 2026-07-31 (competência 2026-07)
     … +292 lines (ctrl+o to expand)

⏺ Li tasks.md, plan.md e as seções da spec para T-024 a T-027. Agora vou rodar a
  suíte e ler o código que a T-024 toca.

⏺ Bash(/usr/bin/python3 -m unittest 2>&1 | tail -15; grep -rn "CC-ENG-PLATAFORMA
      \|centro_custo\|entrada_com_despesas\|472\|entrada_valida()" tests/*.py |
      grep -v "^tes…)
  ⎿  -  'caso 70',
     -  'caso 71',
     -  'caso 72',
     … +75 lines (ctrl+o to expand)

⏺ A suíte está vermelha hoje (rastreabilidade: IDs da spec 1.2 fora de
  PENDENTES). A T-024 corrige isso. Vou ler os testes que ela muda e as decisões
  D-021, D-022 e D-031.

  Searched for 1 pattern (ctrl+o to expand)

⏺ Bash(sed -n 1,333p specs/001-motor-reembolso/DECISIONS.md | grep -n "^## D-0";
      awk '/^## D-031/,/^## D-030/' specs/001-motor-reembolso/DECISIONS.md; awk
      '/^## D-022/…)
  ⎿  13:## D-032 — Conferência à mão da spec 1.2: §8 e AMB-019 alinhados ·
     `2026-12-17`
     32:## D-031 — Saídas esperadas da v4: exemplo refeito e os dois arquiv
     … +100 lines (ctrl+o to expand)

⏺ O plano da T-024 está pronto; vou marcá-la como [x] no tasks.md antes de rodar
  a suíte, porque a renomeação da T-018 só fica verde assim, tudo no mesmo
  commit. · summary

⏺ Bash(head -12 exemplos/despesas-exemplo.json; cat
      exemplos/envelope/politica-v4.json; sed -n 1,30p
      tests/test_casos_borda.py)
  ⎿  {
       "colaborador": {
         "id": "c-0417",
     … +68 lines (ctrl+o to expand)

⏺ Agora escrevo os testes e mudanças da T-024.

⏺ Bash(/usr/bin/python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  8:from decimal import Decimal
     24:    return json.loads(bloco.group(1), parse_float=Decimal)
     36:                                 parse_float=Decimal)
     … +2 lines (ctrl+o to expand)
  ⎿  Updated tests/apoio.py +13 -5
       9  from collections import OrderedDict
      10  from decimal import Decimal
      11  from pathlib import Path
      12 -from typing import Any, Dict, List, Tuple, Union               
      12 +from typing import Any, Dict, List, Optional, Tuple, Union     
      13 
      14  from reembolso import escrita, motor, recusa_individual, valida
          cao_entrada
      15  from reembolso.leitura import ler_texto
     ...
      28 
      29 
      30  # Entrada válida pela RN-001 (formato do §4.1), base para os te
          stes mudarem um
      31 -# campo por vez.                                               
      31 +# campo por vez. Centro de custo fora da política (§7, cabeçalh
         +o; D-022).                                                     
      32  _ENTRADA_VALIDA: Dict[str, Any] = {
      33      "colaborador": {
      34          "id": "c-0417",
      35          "nome": "Marina Volpi",
      36 -        "centro_custo": "CC-ENG-PLATAFORMA",                   
      36 +        "centro_custo": "CC-FORA-DA-POLITICA",                 
      37      },
      38      "periodo": {
      39          "competencia": "2026-07",
     ...
      78      return item
      79 
      80 
      81 -def entrada_com_despesas(*despesas: Any) -> Dict[str, Any]:    
      82 -    """Entrada válida com esta lista de despesas."""           
      81 +def entrada_com_despesas(                                      
      82 +    *despesas: Any, centro_custo: Optional[str] = None,        
      83 +) -> Dict[str, Any]:                                           
      84 +    """Entrada válida com esta lista de despesas.              
      85 +                                                               
      86 +    `centro_custo`: para os testes que citam um centro de custo
         + (plan §6);                                                    
      87 +    sem ele, o da entrada-base, fora da política.              
      88 +    """                                                        
      89      entrada = entrada_valida()
      90      entrada["despesas"] = list(despesas)
      91 +    if centro_custo is not None:                               
      92 +        entrada["colaborador"]["centro_custo"] = centro_custo  
      93      return entrada
     … +2 lines (ctrl+o to expand)
  ⎿  Updated tests/test_exemplo.py +1 -1
      25 
      26 
      27  class TestExemplo(unittest.TestCase):
      28 +    @unittest.expectedFailure  # spec 1.2 (D-031); passa na T-0
         +32                                                             
      29      def test_exemplo_saida_igual_secao_4_3(self) -> None:
      30          with tempfile.TemporaryDirectory() as pasta:
      31              saida = Path(pasta) / "resultado.json"
     ...
      36                                   parse_float=Decimal)
      37          # Números como Decimal: comparados como quantia (110.5 
          == 110.50).
      38          self.assertEqual(gravada, saida_da_spec())
      38 -        self.assertEqual(gravada["total_reembolsavel"], Decimal
         -("472.10"))                                                    
      39 
      40 
      41  if __name__ == "__main__":
  ⎿  Updated tests/test_rn012_total_completude.py +5 -4
      26 
      27 
      28  class TestRN012TotalCompletude(unittest.TestCase):
      29 -    def test_rn012_exemplo_total_472_10_e_completude(self) -> N
         -one:                                                           
      29 +    @unittest.expectedFailure  # spec 1.2 (D-021, D-022, D-031)
         +; passa na T-029                                               
      30 +    def test_rn012_exemplo_total_238_10_e_completude(self) -> N
         +one:                                                           
      31          resultado = motor.processar(ler_arquivo(str(EXEMPLO)))
      32          assert isinstance(resultado, Processado), resultado
      32 -        self.assertEqual(resultado.total_reembolsavel, Decimal(
         -"472.10"))                                                     
      33 +        self.assertEqual(resultado.total_reembolsavel, Decimal(
         +"238.10"))                                                     
      34          em_grupos = [d.posicao for g in resultado.grupos for d
          in g.despesas]
      35          recusadas = [a.posicao for a in resultado.recusadas]
      35 -        self.assertEqual(len(em_grupos), 9)                    
      36 -        self.assertEqual(len(recusadas), 5)                    
      36 +        self.assertEqual(len(em_grupos), 7)                    
      37 +        self.assertEqual(len(recusadas), 7)                    
      38          self.assertEqual(sorted(em_grupos + recusadas), list(ra
          nge(1, 15)))
      39 
      40      def test_secao43_grupos_por_data_e_ordem_de_categoria(self)
           -> None:

⏺ Agora a rastreabilidade: PENDENTES, leitura do Substitui e o teste novo.

⏺ Bash(/usr/bin/python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  Updated tests/test_rastreabilidade.py +46 -12
       1  """DT-011: toda RN do §5 e todo caso do §7 da spec têm teste co
          m o nome do ID;
       2 -todo nome do Aceite de task concluída tem teste."""            
       2 +todo nome do Aceite de task concluída tem teste, salvo o trocad
         +o por uma                                                      
       3 +substituição de task concluída."""                             
       4 
       5  import ast
       6  import re
       7  import unittest
       8  from pathlib import Path
       8 -from typing import Dict, List, Set                             
       9 +from typing import Dict, List, Set, Tuple                      
      10 
      11  RAIZ = Path(__file__).resolve().parent.parent
      12  SPEC = RAIZ / "specs" / "001-motor-reembolso" / "spec.md"
     ...
      15 
      16  # IDs da spec ainda sem teste. Só encolhe: cada task tira os ID
          s que passou a
      17  # testar, no mesmo commit (tasks.md, "Regras deste arquivo").
      17 -PENDENTES: List[str] = []                                      
      18 +PENDENTES: List[str] = (                                       
      19 +    ["RN-014", "RN-015"] + ["caso {}".format(n) for n in range(
         +55, 80)]                                                       
      20 +)                                                              
      21 
      22 
      23  def _secao(texto: str, inicio: str, fim: str) -> str:
     ...
      58      return nomes
      59 
      60 
      58 -def aceite_das_tasks_concluidas() -> Dict[str, List[str]]:     
      59 -    """Task marcada [x] → nomes test_* entre crases do item Ace
         -ite."""                                                        
      61 +def _itens_das_tasks_concluidas(item: str) -> Dict[str, str]:  
      62 +    """Task marcada [x] → texto do seu item `**<item>:**` ("" s
         +e não tem)."""                                                 
      63      texto = TASKS.read_text(encoding="utf-8")
      64      blocos = re.split(r"^(?=- \[[ x]\] \*\*T-\d{3}\*\*)", texto
          ,
      65                        flags=re.MULTILINE)
      63 -    aceites = {}                                               
      66 +    itens = {}                                                 
      67      for bloco in blocos:
      68          task = re.match(r"- \[x\] \*\*(T-\d{3})\*\*", bloco)
      69          if not task:
      70              continue
     … +59 lines (ctrl+o to expand)

⏺ Agora o teste do cabeçalho do §7, em test_casos_borda.py:

⏺ Bash(/usr/bin/python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  .............................................................x........
     ......................................................................
     ................x...
     … +4 lines (ctrl+o to expand)
  ⎿  Updated specs/001-motor-reembolso/tasks.md +1 -1
      338  suíte → arquivos do §4.4 → CLI → tabela do colaborador (RN-014
           ) → categoria
      339  (RN-004) → moeda (RN-002, RN-015) → saída → exemplos → README.
      340 
      341 -- [ ] **T-024** — Suíte preparada para a spec 1.2 (só testes: 
          -`test(T-024)`)                                                
      341 +- [x] **T-024** — Suíte preparada para a spec 1.2 (só testes: 
          +`test(T-024)`)                                                
      342    - `PENDENTES` com RN-014, RN-015 e os casos 55 a 79. Entrada
           -base de
      343      `tests/apoio.py` com centro de custo fora da política
      344      (`CC-FORA-DA-POLITICA`) e parâmetro `centro_custo` em
  ⎿  Updated tests/test_casos_borda.py +24
       3  import unittest
       4  from decimal import Decimal
       5 
       6 +from reembolso.leitura import ler_arquivo                      
       7  from reembolso.modelo import AvaliacaoDespesa, EntradaInvalida,
           Motivo
       8  from tests.apoio import (
       9      AUSENTE,
      10 +    RAIZ,                                                      
      11      avaliar_entrada,
      12      despesa,
      13      entrada_com_despesas,
     ...
      20  )
      21 
      22 
      23 +POLITICA_V4 = RAIZ / "exemplos" / "envelope" / "politica-v4.jso
         +n"                                                             
      24 +                                                               
      25 +                                                               
      26 +class TestSecao7Cabecalho(unittest.TestCase):                  
      27 +    def test_secao7_entrada_base_fora_da_politica(self) -> None
         +:                                                              
      28 +        # §7: "salvo indicação, colaborador de centro de custo 
         +fora da                                                        
      29 +        # política"; comparação normalizada como na RN-014.    
      30 +        politica = ler_arquivo(str(POLITICA_V4))               
      31 +        centros = {c.strip().lower() for c in politica["centros
         +_custo"]}                                                      
      32 +        base = entrada_valida()["colaborador"]["centro_custo"] 
      33 +        self.assertNotIn(base.strip().lower(), centros)        
      34 +        self.assertEqual(                                      
      35 +            entrada_com_despesas(despesa(1))["colaborador"]["ce
         +ntro_custo"],                                                  
      36 +            base,                                              
      37 +        )                                                      
      38 +        self.assertEqual(                                      
      39 +            entrada_com_despesas(despesa(1), centro_custo="CC-A
         +DM")                                                           
      40 +            ["colaborador"]["centro_custo"],                   
      41 +            "CC-ADM",                                          
      42 +        )                                                      
      43 +                                                               
      44 +                                                               
      45  class TestCasosBorda(unittest.TestCase):
      46      def test_caso18_arquivo_nao_json_ilegivel(self) -> None:
      47          self.assertEqual(

⏺ Suíte verde com as 2 expected failures. Vou conferir se a substituição é mesmo
  lida (e não se a checagem passa por acaso):

⏺ Bash(/usr/bin/python3 -c "
      from tests.test_rastreabilidade import *…)
  ⎿  [('T-024', 'test_rn012_exemplo_total_472_10_e_completude', 'test_rn012
     _exemplo_total_238_10_e_completude')]
     ['test_dt011_toda_rn_e_caso_tem_teste_ou_esta_pendente', 'test_dt011_s
     … +11 lines (ctrl+o to expand)

⏺ A T-024 está pronta e esperando seu ok para o commit.

  Testes criados
  - test_dt011_substituicao_aponta_teste_existente
    (tests/test_rastreabilidade.py): para cada Substitui de uma task [x], o
    teste novo precisa existir e o antigo não pode existir mais.
  - test_secao7_entrada_base_fora_da_politica (tests/test_casos_borda.py):
    confere que o centro de custo da entrada-base não está em centros_custo da
    politica-v4.json, comparando normalizado. Também confere o parâmetro
    centro_custo= de entrada_com_despesas.

  Testes mudados
  - test_dt011_toda_rn_e_caso_tem_teste_ou_esta_pendente: PENDENTES agora traz
    RN-014, RN-015 e os casos 55 a 79.
  - test_dt011_task_concluida_tem_teste_de_todo_aceite: aceita um nome antigo do
    Aceite quando uma substituição de task [x] o leva a um teste que existe.
  - test_exemplo_saida_igual_secao_4_3 (Muda): saiu a conferência de 472.10 e
    entrou @expectedFailure (até a T-032).
  - Substitui: test_rn012_exemplo_total_472_10_e_completude virou
    test_rn012_exemplo_total_238_10_e_completude. Ele confere 238.10, 7 despesas
    em grupos e 7 recusadas, e leva @expectedFailure até a T-029.

  Suíte: Ran 160 tests … OK (expected failures=2). Antes da task estava
  vermelha, com IDs da spec 1.2 fora de PENDENTES.

  Arquivos tocados: tests/apoio.py (entrada-base com CC-FORA-DA-POLITICA e o
  parâmetro centro_custo), tests/test_rastreabilidade.py,
  tests/test_casos_borda.py, tests/test_exemplo.py,
  tests/test_rn012_total_completude.py e specs/001-motor-reembolso/tasks.md ([x]
  da T-024).

  Já marquei o [x] da T-024 antes de rodar a suíte. Sem ele, o Aceite da T-018
  fica sem o teste antigo e a suíte falha, porque só vale a substituição de task
  [x].

  Comando de commit, com o prefixo test(T-024) que o tasks.md pede para esta
  task:

  git add tests/apoio.py tests/test_rastreabilidade.py tests/test_casos_borda.py
  tests/test_exemplo.py tests/test_rn012_total_completude.py 
  specs/001-motor-reembolso/tasks.md && git commit -m "test(T-024): suíte 
  preparada para a spec 1.2 — PENDENTES com RN-014/RN-015 e casos 55–79, 
  entrada-base fora da política, substituição de teste e testes-alvo com 
  expectedFailure"

  Posso commitar e seguir para a T-025?

✻ Crunched for 1m 49s · done 9:32 AM

❯ Pode                                                                          

⏺ Bash(git add tests/apoio.py tests/test_rastreabilidade.py
      tests/test_casos_borda.py tests/test_exemplo.py
      tests/test_rn012_total_completude.py specs/001-motor-reembo…)
  ⎿  e11f34d test(T-024): suíte preparada para a spec 1.2 — PENDENTES com R
     N-014/RN-015 e casos 55–79, entrada-base fora da política, substituiçã
     o de teste e testes-alvo com expectedFailure  ⎿  Interrupted · What should Claude do instead?

❯ Fez a troca da entrada base ? preciso ver os testes antes e depois da trocar, 
  para garantir que nenhum teste antigo começou a falhar                        

⏺ A troca no commit e11f34d mudou CC-ENG-PLATAFORMA para CC-FORA-DA-POLITICA em
  tests/apoio.py. Agora vou comparar os testes entre o commit a06e981 e o atual,
  e também com só essa entrada revertida. · summary

⏺ Bash(S=/private/tmp/claude-501/-Users-geanbrandao-IdeaProjects-sdd-desafio/8b5
      5855e-f2c9-4c1a-a561-1c7492fcd6e2/scratchpad
      rm -rf $S/antes $S/revertida…)
  ⎿  Error: Exit code 1
     36:        "centro_custo": "CC-ENG-PLATAFORMA",
          158 /private/tmp/claude-501/-Users-geanbrandao-IdeaProjects-sdd-desafi
     o/8b55855e-f2c9-4c1a-a561-1c7492fcd6e2/scratchpad/r_antes.txt
          160 /private/tmp/claude-501/-Users-geanbrandao-IdeaProjects-sdd-desafi
     o/8b55855e-f2c9-4c1a-a561-1c7492fcd6e2/scratchpad/r_depois.txt
          160 /private/tmp/claude-501/-Users-geanbrandao-IdeaProjects-sdd-desafi
     o/8b55855e-f2c9-4c1a-a561-1c7492fcd6e2/scratchpad/r_revertida.txt
          478 total
     == resultados antes (a06e981), não-ok:
     test_dt011_toda_rn_e_caso_tem_teste_ou_esta_pendente ... FAIL
     test_exemplo_saida_igual_secao_4_3 ... FAIL
     == resultados depois (e11f34d), não-ok:
     … +22 lines (ctrl+o to expand)

⏺ Bash(S=/private/tmp/claude-501/-Users-geanbrandao-IdeaProjects-sdd-desafio/8b5
      5855e-f2c9-4c1a-a561-1c7492fcd6e2/scratchpad; git worktree remove --force
      $S/antes; git…)
  ⎿  /Users/geanbrandao/IdeaProjects/sdd-desafio  e11f34d [main]

⏺ A troca da entrada-base não fez nenhum teste antigo começar a falhar. A T-024
  está commitada (e11f34d, antes da sua interrupção).

  Rodei com /usr/bin/python3 -v e comparei o resultado de cada teste:

  Antes (a06e981) contra depois (e11f34d): das 158 linhas, só estas mudaram:

  ┌─────────────────────────────────────────────────┬────────┬───────────────┐
  │                      Teste                      │ Antes  │    Depois     │
  ├─────────────────────────────────────────────────┼────────┼───────────────┤
  │ test_dt011_toda_rn_e_caso_tem_teste_ou_esta_pen │ FAIL   │ ok            │
  │ dente                                           │        │               │
  ├─────────────────────────────────────────────────┼────────┼───────────────┤
  │ test_exemplo_saida_igual_secao_4_3              │ FAIL   │ expected      │
  │                                                 │        │ failure       │
  ├─────────────────────────────────────────────────┼────────┼───────────────┤
  │ test_rn012_exemplo_total_472_10_e_completude    │ ok     │ (substituído) │
  ├─────────────────────────────────────────────────┼────────┼───────────────┤
  │ test_rn012_exemplo_total_238_10_e_completude    │ (novo) │ expected      │
  │                                                 │        │ failure       │
  ├─────────────────────────────────────────────────┼────────┼───────────────┤
  │ test_dt011_substituicao_aponta_teste_existente  │ (novo) │ ok            │
  ├─────────────────────────────────────────────────┼────────┼───────────────┤
  │ test_secao7_entrada_base_fora_da_politica       │ (novo) │ ok            │
  └─────────────────────────────────────────────────┴────────┴───────────────┘

  Os outros testes já existentes dão ok nas duas versões.

  Isolando só a troca: rodei a suíte atual com a entrada-base revertida para
  CC-ENG-PLATAFORMA. A única diferença é o
  test_secao7_entrada_base_fora_da_politica, que falha com a base antiga, como
  deve. Nenhum teste de regra mudou de resultado.

  Isso era esperado. O código ainda ignora o centro_custo (a tabela do
  colaborador só entra na T-028), então a troca protege os testes daqui para
  frente, sem efeito hoje.

  Duas observações:
  - O test_exemplo_saida_igual_secao_4_3 já falhava antes da T-024. O exemplo do
    §4.3 foi refeito na spec 1.2 (D-031, total 238.10). A T-024 só pôs nele o
    expectedFailure previsto.
  - O total 472.10 deixa de ser conferido em qualquer teste. A T-029 volta a
    conferir o total do exemplo (238.10) quando o
    test_rn012_exemplo_total_238_10_e_completude perder o expectedFailure.

  As comparações rodaram em cópias temporárias do repositório, já removidas. O
  working tree está limpo.

  Sigo para a T-025?

✻ Brewed for 25s · done 9:36 AM

❯ sim                                                                           

⏺ Começo a T-025 lendo o código que ela toca.

  Searched for 1 pattern, read 1 file (ctrl+o to expand)

⏺ Bash(cd /Users/geanbrandao/.claude/projects/-Users-geanbrandao-IdeaProjects-sd
      d-desafio/memory/ && cat nao-extrapolar-casos.md uma-pergunta-por-vez.md)
  ⎿  ---
     name: nao-extrapolar-casos
     description: "Em revisão de spec, não perseguir casos de borda cada ve
     … +27 lines (ctrl+o to expand)
  ⎿  Shell cwd was reset to /Users/geanbrandao/IdeaProjects/sdd-desafio

⏺ Duas escolhas de forma ficam em aberto no plan, e sigo com elas no relatório:
  ProblemaArquivo vai em modelo.py, e as mensagens seguem o molde lugar: o quê
  do DT-014, em mensagens.py. · summary

⏺ Bash(grep -n "def \|^from\|^import" reembolso/validacao_entrada.py | head; sed
      -n 1,30p reembolso/modelo.py)
  ⎿  3:import re
     4:from datetime import date
     5:from typing import Any, Optional, Union
     … +37 lines (ctrl+o to expand)

⏺ Primeiro, os testes do Aceite da T-025 (tests/test_politica.py) e o Muda da
  RN-010:

⏺ Bash(/usr/bin/python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  ----------------------------------------------------------------------
     Ran 161 tests in 1.105s

     FAILED (errors=2, expected failures=2)
  ⎿  Updated tests/apoio.py +6 -1
      12  from typing import Any, Dict, List, Optional, Tuple, Union
      13 
      14  from reembolso import escrita, motor, recusa_individual, valida
          cao_entrada
      15 -from reembolso.leitura import ler_texto                        
      15 +from reembolso.leitura import Ilegivel, ObjetoLido, ler_texto  
      16  from reembolso.modelo import (
      17      AvaliacaoDespesa,
      18      EntradaInvalida,
     ...
      107      return re.sub('"' + _MARCA_NUMERO + '([^"]*)"', r"\1", tex
           to)
      108 
      109 
      110 +def ler_json(dados: Dict[str, Any]) -> Union[ObjetoLido, Ilegi
          +vel]:                                                         
      111 +    """Dicionário (sem float; números com numero()) → leitura 
          +real (DT-002)."""                                             
      112 +    return ler_texto(_texto_json(dados))                      
      113 +                                                              
      114 +                                                              
      115  def processar_entrada(
      116      entrada: Dict[str, Any],
      117  ) -> Union[EntradaInvalida, Processado]:
  ⎿  Created tests/test_politica.py +261
        1 +"""§4.4 — forma do arquivo de política; plan DT-013 (Politica 
          +com nomes                                                     
        2 +normalizados e como no arquivo)."""                           
        3 +                                                              
        4 +import copy                                                   
        5 +import unittest                                               
        6 +from decimal import Decimal                                   
        7 +from typing import Any, Dict                                  
        8 +                                                              
        9 +from reembolso import mensagens, politica                     
       10 +from reembolso.leitura import Ilegivel, ler_arquivo, ler_texto
       11 +from reembolso.modelo import ProblemaArquivo                  
       12 +from reembolso.politica import CategoriaPolitica, Politica, Ta
          +belaCentroCusto                                               
       13 +from tests.apoio import AUSENTE, RAIZ, ler_json, numero       
       14 +                                                              
       15 +POLITICA_V4 = RAIZ / "exemplos" / "envelope" / "politica-v4.js
          +on"                                                           
       16 +                                                              
       17 +_BASE: Dict[str, Any] = {                                     
       18 +    "padrao": {                                               
       19 +        "alimentacao": {"limite": numero("60.00")},           
       20 +        "transporte_urbano": {"limite": numero("80.00")},     
       21 +    },                                                        
       22 +    "centros_custo": {                                        
       23 +        "CC-ADM": {"alimentacao": {"limite": numero("45.00")}}
          +,                                                             
       24 +    },                                                        
       25 +    "nota_fiscal_obrigatoria_acima_de": numero("100.00"),     
       26 +}                                                             
       27 +                                                              
       28 +                                                              
       29 +def base() -> Dict[str, Any]:                                 
       30 +    return copy.deepcopy(_BASE)                               
       31 +                                                              
       32 +                                                              
       33 +def validar(dados: Dict[str, Any]) -> Any:                    
       34 +    return politica.validar(ler_json(dados))                  
       35 +                                                              
       36 +                                                              
       37 +def problema(lugar: str, molde: str) -> ProblemaArquivo:      
       38 +    return ProblemaArquivo(mensagens.PROBLEMA_NO_ARQUIVO.forma
          +t(                                                            
       39 +        lugar=lugar, problema=molde))                         
       40 +                                                              
     … +221 lines (ctrl+o to expand)
  ⎿  Updated tests/test_rn010_sem_ampliacao_viagem.py +18 -17
       1  """RN-010 — Sem ampliação de limites por viagem (AMB-008)."""
       2 
       3  import unittest
       4 +from dataclasses import fields                                 
       5  from decimal import Decimal
       6 
       7  from reembolso import politica
       7 -from tests.apoio import despesa, numero, situacoes             
       8 +from reembolso.leitura import ler_texto                        
       9 +from tests.apoio import RAIZ, despesa, numero, situacoes       
      10 +                                                               
      11 +POLITICA_V4 = RAIZ / "exemplos" / "envelope" / "politica-v4.jso
         +n"                                                             
      12 
      13 
      14  class TestRN010SemAmpliacaoViagem(unittest.TestCase):
     ...
      25          )
      26 
      27      def test_rn010_politica_sem_ampliacao(self) -> None:
      24 -        """Plan §4: nenhuma constante nem parâmetro de ampliaçã
         -o."""                                                          
      25 -        publicos = {                                           
      26 -            nome for nome in vars(politica)                    
      27 -            if not nome.startswith("_") and nome != "Decimal"  
      28 -        }                                                      
      29 -        self.assertEqual(                                      
      30 -            publicos,                                          
      31 -            {"LIMITE_DIARIO", "CATEGORIAS_ACEITAS", "LIMIAR_NOT
         -A_FISCAL"},                                                    
      32 -        )                                                      
      28 +        """Plan §4, DT-013: a Politica não tem campo de ampliaç
         +ão, e o                                                        
      29 +        `acrescimo_em_viagem_percentual` do arquivo não muda na
         +da (D-017,                                                     
      30 +        D-022)."""                                             
      31          self.assertEqual(
      34 -            politica.LIMITE_DIARIO,                            
      35 -            {                                                  
      36 -                "alimentacao": Decimal("60.00"),               
      37 -                "transporte_urbano": Decimal("80.00"),         
      38 -                "hospedagem": Decimal("250.00"),               
      39 -            },                                                 
      32 +            [campo.name for campo in fields(politica.Politica)]
         +,                                                              
      33 +            ["padrao", "centros_custo", "limiar_nota_fiscal"], 
      34          )
     … +12 lines (ctrl+o to expand)

⏺ Testes vermelhos, como esperado: os dois módulos ainda não existem. Agora a
  implementação: numeros.py, ProblemaArquivo, os moldes de mensagem e
  politica.validar.

⏺ Bash(cat > reembolso/numeros.py <<'EOF'
      """Regras de número sobre NumeroLido, comuns à entrada, à política e ao
      câmbio…)
  ⎿  .............................................................x........
     ......................................................................
     .........................x...
     … +4 lines (ctrl+o to expand)
  ⎿  Updated reembolso/mensagens.py +15
      66  # §4, AMB-028 (2): saída sem onde gravar. A spec pede "uma mens
          agem de erro no
      67  # terminal" sem fixar o texto.
      68  SAIDA_NAO_GRAVAVEL = "erro: não foi possível gravar a saída em 
          {caminho}: {motivo}"
      69 +                                                               
      70 +# §4.4, AMB-030: problema no arquivo de política ou de câmbio. 
         +A spec pede                                                    
      71 +# mensagem "que identifica o arquivo e o problema" sem fixar o 
         +texto (plan                                                    
      72 +# DT-014). {lugar}: caminho no arquivo, nomes como no arquivo  
      73 +# (ex.: centros_custo.CC-ADM.alimentacao.limite).              
      74 +PROBLEMA_ARQUIVO_ILEGIVEL = "arquivo ilegível"                 
      75 +PROBLEMA_NO_ARQUIVO = "{lugar}: {problema}"                    
      76 +PROBLEMA_AUSENTE = "ausente"                                   
      77 +PROBLEMA_NAO_OBJETO = "não é objeto"                           
      78 +PROBLEMA_SEM_CATEGORIA = "nenhuma categoria"                   
      79 +PROBLEMA_NOME_VAZIO = "categoria com nome vazio"               
      80 +PROBLEMA_NAO_NUMERO = "não é número"                           
      81 +PROBLEMA_EXPOENTE = "número com expoente"                      
      82 +PROBLEMA_NEGATIVO = "número negativo"                          
      83 +PROBLEMA_CASAS_DECIMAIS = "número com mais de duas casas decima
         +is"                                                            
  ⎿  Updated reembolso/modelo.py +8
       6  from typing import Any, Dict, List, Optional
       7 
       8 
       9 +@dataclass(frozen=True)                                        
      10 +class ProblemaArquivo:                                         
      11 +    """§4.4, AMB-030: primeiro problema do arquivo de política 
         +ou de câmbio                                                   
      12 +    (texto para o terminal: onde no arquivo e o quê; plan DT-01
         +4)."""                                                         
      13 +                                                               
      14 +    problema: str                                              
      15 +                                                               
      16 +                                                               
      17  @dataclass(frozen=True)
      18  class EntradaInvalida:
      19      """RN-001: entrada inteira inválida → saída do §4.2."""
  ⎿  Created reembolso/numeros.py +27
       1 +"""Regras de número sobre NumeroLido, comuns à entrada, à polít
         +ica e ao câmbio                                                
       2 +(§4.1, §4.4; AMB-026; plan DT-002)."""                         
       3 +                                                               
       4 +from decimal import Decimal                                    
       5 +from typing import Any                                         
       6 +                                                               
       7 +from reembolso.leitura import NumeroLido                       
       8 +                                                               
       9 +                                                               
      10 +def eh_numero(valor: Any) -> bool:                             
      11 +    """Número lido do arquivo (texto, bool, lista... não são)."
         +""                                                             
      12 +    return isinstance(valor, NumeroLido)                       
      13 +                                                               
      14 +                                                               
      15 +def tem_expoente(numero: NumeroLido) -> bool:                  
      16 +    """AMB-026, complemento 2: número com expoente é tipo invál
         +ido."""                                                        
      17 +    return "e" in numero.literal.lower()                       
      18 +                                                               
      19 +                                                               
      20 +def mais_de_duas_casas(numero: NumeroLido) -> bool:            
      21 +    """AMB-026: casas contadas como escritas, zeros à direita i
         +ncluídos."""                                                   
      22 +    return len(numero.literal.partition(".")[2]) > 2           
      23 +                                                               
      24 +                                                               
      25 +def quantia(numero: NumeroLido) -> Decimal:                    
      26 +    """Valor exato, a partir do texto do arquivo (DT-002, DT-00
         +3)."""                                                         
      27 +    return Decimal(numero.literal)                             
  ⎿  Updated reembolso/politica.py +118 -1
        1 -"""Números e categorias da política (plan §4, DT-006). Único l
          -ugar onde vivem."""                                           
        1 +"""Política: forma do arquivo (§4.4) e estrutura imutável (pla
          +n §3, §4,                                                     
        2 +DT-013, DT-014). Núcleo puro: recebe o documento já lido.     
        3 
        4 +As constantes do fim do módulo (DT-006) ficam até a T-028, ain
          +da usadas                                                     
        5 +pelas regras.                                                 
        6 +"""                                                           
        7 +                                                              
        8 +from dataclasses import dataclass                             
        9  from decimal import Decimal
       10 +from typing import Any, Dict, Union                           
       11 +                                                              
       12 +from reembolso import mensagens, numeros                      
       13 +from reembolso.leitura import ObjetoLido                      
       14 +from reembolso.modelo import ProblemaArquivo                  
       15 +from reembolso.validacao_entrada import texto_nao_vazio       
       16 +                                                              
       17 +                                                              
       18 +@dataclass(frozen=True)                                       
       19 +class CategoriaPolitica:                                      
       20 +    nome: str  # como no arquivo (RN-004, lista de aceitas)   
       21 +    limite: Decimal  # zero: não reembolsável (AMB-033)       
       22 +                                                              
       23 +                                                              
       24 +@dataclass(frozen=True)                                       
       25 +class TabelaCentroCusto:                                      
       26 +    nome: str  # como no arquivo (`tabela` da saída, AMB-039) 
       27 +    categorias: Dict[str, CategoriaPolitica]  # chave normaliz
          +ada, ordem do arquivo                                         
       28 +                                                              
       29 +                                                              
       30 +@dataclass(frozen=True)                                       
       31 +class Politica:                                               
       32 +    """Sem campo para `acrescimo_em_viagem_percentual` (RN-010
          +) nem para                                                    
       33 +    `vigencia` (AMB-040) ou outro campo fora do §4.4."""      
       34 +                                                              
       35 +    padrao: Dict[str, CategoriaPolitica]                      
       36 +    centros_custo: Dict[str, TabelaCentroCusto]  # chave norma
          +lizada (AMB-031)                                              
       37 +    limiar_nota_fiscal: Decimal  # RN-008                     
       38 +                                                              
       39 +                                                              
     … +85 lines (ctrl+o to expand)
  ⎿  Updated reembolso/recusa_individual.py +6 -6
       6  from decimal import Decimal
       7  from typing import Any, Dict, List, Optional, Tuple
       8 
       9 -from reembolso import mensagens, politica                      
      10 -from reembolso.leitura import NumeroLido, ObjetoLido           
       9 +from reembolso import mensagens, numeros, politica             
      10 +from reembolso.leitura import ObjetoLido                       
      11  from reembolso.modelo import AvaliacaoDespesa, DespesaValida, M
          otivo
      12  from reembolso.validacao_entrada import data_real, texto_nao_va
          zio
      13 
     ...
      42      valor = despesa.get("valor")
      43      if valor is None:  # AMB-020
      44          return [_motivo(mensagens.CAMPO_AUSENTE, campo="valor")
          ]
      45 -    if not isinstance(valor, NumeroLido) or "e" in valor.litera
         -l.lower():                                                     
      45 +    if not numeros.eh_numero(valor) or numeros.tem_expoente(val
         +or):                                                           
      46          # texto, verdadeiro/falso, lista...; expoente (AMB-026,
           complemento 2)
      47          return [_motivo(mensagens.TIPO_INVALIDO, campo="valor")
          ]
      48      motivos = []
      49 -    quantia = Decimal(valor.literal)                           
      49 +    quantia = numeros.quantia(valor)                           
      50      if quantia < 0:
      51          motivos.append(_motivo(mensagens.VALOR_NEGATIVO))  # AM
          B-012
      52      elif quantia == 0:
      53          motivos.append(_motivo(mensagens.VALOR_ZERO))  # AMB-01
          7
      54 -    if len(valor.literal.partition(".")[2]) > 2:  # como escrit
         -o (AMB-026)                                                    
      54 +    if numeros.mais_de_duas_casas(valor):  # como escrito (AMB-
         +026)                                                           
      55          motivos.append(_motivo(mensagens.VALOR_CASAS_DECIMAIS))
            # AMB-014
      56      return motivos
      57 
     ...
      163          categoria=normalizar_categoria(despesa["categoria"]),
      164          descricao=despesa["descricao"],
      165          fornecedor=despesa["fornecedor"],
      166 -        valor=Decimal(despesa["valor"].literal),              
      166 +        valor=numeros.quantia(despesa["valor"]),              
      167          valor_literal=despesa["valor"].literal,
      168          tem_nota_fiscal=despesa["tem_nota_fiscal"],
      169      )

⏺ Suíte verde. Marco o [x] da T-025 e confiro se a rastreabilidade acha todos os
  nomes do Aceite:

⏺ Bash(sed -i '' 's/^- \[ \] \*\*T-025\*\* —/- [x] **T-025** —/'
      specs/001-motor-reembolso/tasks.md && grep -n "T-025\*\*"
      specs/001-motor-reembolso/tasks.md && /usr/b…)
  ⎿  361:- [x] **T-025** — Política: leitura e validação do arquivo (§4.4)
     Ran 169 tests in 1.071s
     … +10 lines (ctrl+o to expand)
  ⎿  Updated specs/001-motor-reembolso/tasks.md +1 -1
      358      `test_secao7_entrada_base_fora_da_politica`; suíte verde c
           om 2
      359      *expected failures*
      360 
      361 -- [ ] **T-025** — Política: leitura e validação do arquivo (§4
          -.4)                                                           
      361 +- [x] **T-025** — Política: leitura e validação do arquivo (§4
          +.4)                                                           
      362    - `numeros.py` (regras de número de `recusa_individual` extr
           aídas, sem mudar
      363      comportamento); `politica.validar` → `Politica | ProblemaA
           rquivo` (plan
      364      §3, DT-013, DT-014). As constantes de `politica.py` ficam
           até a T-028,

⏺ A T-025 está pronta e a suíte está verde. Falta uma decisão sua sobre uma
  lacuna da spec, explicada no fim.

  Testes criados (tests/test_politica.py), um por nome do Aceite:
  - test_secao44_politica_v4_valida: a politica-v4.json vira a Politica
    esperada, com valores, nomes e ordem do arquivo.
  - test_secao44_politica_ilegivel: arquivo inexistente, não JSON, NaN ou raiz
    que não é objeto dão "arquivo ilegível".
  - test_secao44_politica_raiz_padrao_e_centros_invalidos: padrao ou
    centros_custo ausente, nulo ou que não é objeto; tabela sem categoria;
    centros_custo vazio é válido.
  - test_secao44_politica_categoria_invalida: nome vazio ou só com espaços;
    valor que não é objeto; limite ausente, nulo, texto ou bool.
  - test_secao44_politica_limite_negativo_casas_expoente_invalido: -45.00,
    45.001, 45.000, 4.5e1 e 45E0, na padrao e num centro de custo.
  - test_secao44_politica_limite_zero_valido: 0, 0.0 e 0.00 são válidos; 54.9,
    54.90 e 89 também.
  - test_secao44_politica_limiar_invalido: ausente, nulo, texto, bool, negativo,
    três casas, expoente; limiar 0 é válido.
  - test_secao44_politica_campos_ignorados: versao, vigencia inválida,
    moeda_base, acrescimo_em_viagem_percentual e observacao, mesmo com conteúdo
    estranho, dão a mesma Politica.
  - test_dt013_nomes_normalizados_e_como_no_arquivo: a chave fica normalizada, o
    nome fica como no arquivo e a ordem é mantida.

  Teste mudado (test_rn010_politica_sem_ampliacao, item Muda): não confere mais
  as constantes 60/80/250. Agora confere que os campos da Politica são só
  padrao, centros_custo e limiar_nota_fiscal, e que a v4 com
  acrescimo_em_viagem_percentual 50 e com 0 dá a mesma Politica.

  Suíte: Ran 169 tests … OK (expected failures=2). Os testes da RN-002 seguem
  verdes depois de extrair as regras de número para numeros.py, então o
  comportamento não mudou.

  Arquivos tocados:
  - novos: reembolso/numeros.py e tests/test_politica.py;
  - mudados: reembolso/politica.py (validar e as estruturas; as constantes ficam
    até a T-028), reembolso/recusa_individual.py (passa a usar numeros),
    reembolso/modelo.py (ProblemaArquivo), reembolso/mensagens.py (moldes
    PROBLEMA_*), tests/apoio.py (ler_json),
    tests/test_rn010_sem_ampliacao_viagem.py e o [x] da T-025 no tasks.md.

  Escolhas de forma que fiz:
  - ProblemaArquivo ficou em modelo.py, porque política e câmbio usam a mesma
    estrutura. O plan o põe junto de politica.py e cambio.py.
  - A padrao e cada centro de custo são validados por inteiro, nessa ordem, e o
    limiar vem por último. O relatório mostra só o primeiro problema.

  Lacuna da spec: o §4.4 e a RN-014 não dizem o que fazer quando dois nomes do
  mesmo arquivo ficam iguais depois de normalizados. Por exemplo, "CC-ADM" e
  "cc-adm" em centros_custo, ou "alimentacao" e " Alimentacao " na mesma tabela.
  Hoje o código fica com o limite do último nome, na posição do primeiro. Não
  há teste para isso.

  Acho difícil essa repetição acontecer num arquivo mantido pelo financeiro. Se
  quiser tratar, a leitura natural é "arquivo fora do formato" (falha de
  execução), mas seria regra nova e iria primeiro para o DECISIONS.md. Minha
  sugestão é deixar como está e registrar depois, se você achar que vale.

  Comando de commit, com o prefixo feat(T-025):

  git add reembolso/numeros.py reembolso/politica.py 
  reembolso/recusa_individual.py reembolso/modelo.py reembolso/mensagens.py 
  tests/apoio.py tests/test_politica.py tests/test_rn010_sem_ampliacao_viagem.py
  specs/001-motor-reembolso/tasks.md && git commit -m "feat(T-025): política 
  lida e validada pela forma do §4.4 — numeros.py, politica.validar → Politica |
  ProblemaArquivo, RN-010 sem campo de ampliação"

  Posso commitar e seguir para a T-026?

✻ Churned for 2m 31s · done 9:39 AM

❯ Deixa eu ver se entendi. Caso venha 2 ocorrencias de categoria ou CC, cada    
  uma com seu dado especifico, mas uma em maiusculo e outra minuscula ? S ou N? 

⏺ Sim. Por exemplo, o arquivo traz "CC-ADM": {...} e "cc-adm": {...}, cada um
  com limites próprios. Depois de normalizados, os dois viram o mesmo centro de
  custo (cc-adm), e a spec não diz qual vale.

  Hoje o código fica com os dados do último e o põe na posição do primeiro, sem
  aviso. O mesmo acontece com duas categorias na mesma tabela, como
  "alimentacao" e "Alimentacao".

✻ Crunched for 4s · done 9:42 AM

❯ Ou seja, se os 2 virarem a mesma coisa (pois são), o certo é erro no formato. 
  Pois sempre olhamos/comparamos as coisas normalizadas, por exemplo, sempre    
  olhar tudo em minusculo (se não me engano). Visto isso, seria um erro de      
  duplicidade não?                                                              

⏺ Bash(sed -n 1,31p specs/001-motor-reembolso/DECISIONS.md; sed -n 1,13p
      specs/001-motor-reembolso/spec.md)
  ⎿  # Log de Decisões e Mudanças de Spec

     > Uma entrada **toda vez** que a spec mudar. Este arquivo é a prova de
     … +40 lines (ctrl+o to expand)

⏺ Isso. Na spec, centro de custo, categoria e moeda são sempre comparados
  normalizados (minúsculas ou maiúsculas, sem espaços nas pontas). Então
  "CC-ADM" e "cc-adm" no mesmo arquivo são o mesmo nome escrito duas vezes, e o
  arquivo está fora do formato. Pela AMB-030, isso é falha de execução: mensagem
  no terminal, nada gravado, código 1.

  Como é regra nova, o caminho é registrar na spec antes de mexer no código.
  Rascunho:

  D-033 — Nome repetido depois de normalizado: arquivo fora do formato (§4.4)

  - §4.4, política: dois centros de custo com o mesmo nome normalizado tornam o
    arquivo inválido. O mesmo vale para duas categorias com o mesmo nome
    normalizado dentro da mesma tabela (padrao ou um centro de custo).
  - §4.4, câmbio: proponho estender a regra a duas moedas com o mesmo nome
    normalizado na mesma data ("usd" e "USD" em 2026-07-14). A RN-015 também
    compara a moeda normalizada, então é o mesmo raciocínio.
  - §7: um caso novo (nº 80), "política com centro de custo repetido em caixa
    diferente → erro no terminal; nenhum arquivo; falha".
  - Alternativas descartadas: manter o último (o que o código faz hoje, sem
    aviso); manter o primeiro. As duas escolhem um limite em silêncio entre dois
    valores que o financeiro escreveu.

  Impacto nas tasks:
  - O caso 80 e a política entram na T-025: um teste a mais no Aceite
    (test_secao44_politica_nome_repetido_normalizado) e um no test_cli depois
    (test_caso80_…, na T-027).
  - A parte do câmbio entra na T-026
    (test_secao44_cambio_moeda_repetida_normalizada).

  Ordem dos commits:
  1. docs(spec): spec, versão 1.3, e DECISIONS.md.
  2. docs(tasks): Aceites da T-025, T-026 e T-027.
  3. feat(T-025): o código e o teste.

  Antes eu precisaria tirar o [x] da T-025 do working tree.

  O registro fica assim, incluindo a moeda repetida no câmbio? Com seu ok,
  escrevo a spec e o DECISIONS.md e te mostro antes do commit.

✻ Baked for 18s · done 9:44 AM

❯ ok                                                                            

⏺ Bash(sed -i '' 's/^- \[x\] \*\*T-025\*\* —/- [ ] **T-025** —/'
      specs/001-motor-reembolso/tasks.md && git diff --stat specs/; grep -n
      "1\.2\|1\.1\b\|Histórico\|versão…)
  ⎿  3:**Versão:** 1.2 · **Status:** pronta para planejamento (envelope v4
     absorvido) · **Última alteração:** 2026-12-17
     313:      "justificativa": "soma R$ 1.200,00 acima do limite de R$ 400
     … +67 lines (ctrl+o to expand)
  ⎿  Updated specs/001-motor-reembolso/tasks.md +1 -1
      358      `test_secao7_entrada_base_fora_da_politica`; suíte verde c
           om 2
      359      *expected failures*
      360 
      361 -- [x] **T-025** — Política: leitura e validação do arquivo (§4
          -.4)                                                           
      361 +- [ ] **T-025** — Política: leitura e validação do arquivo (§4
          +.4)                                                           
      362    - `numeros.py` (regras de número de `recusa_individual` extr
           aídas, sem mudar
      363      comportamento); `politica.validar` → `Politica | ProblemaA
           rquivo` (plan
      364      §3, DT-013, DT-014). As constantes de `politica.py` ficam
           até a T-028,

⏺ Escrevo a spec (1.3) e o DECISIONS.md:
⏺ Bash(/usr/bin/python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  diff --git a/specs/001-motor-reembolso/spec.md b/specs/001-motor-reemb
     olso/spec.md
     index f337b76..868546b 100644
     … +82 lines (ctrl+o to expand)
  ⎿  Updated specs/001-motor-reembolso/DECISIONS.md +28
      10 
      11  ---
      12 
      13 +## D-033 — Nome repetido depois de normalizado: arquivo fora do
         + formato (AMB-030, complemento) · `2026-12-18`                 
      14 +                                                               
      15 +**Gatilho:** implementação da T-025 (sessão 13): o §4.4 não diz
         +ia o que                                                       
      16 +fazer quando dois nomes do arquivo ficam iguais depois de norma
         +lizados                                                        
      17 +(`"CC-ADM"` e `"cc-adm"` em `centros_custo`; `"alimentacao"` e 
      18 +`" Alimentacao "` na mesma tabela), cada um com valores próprio
         +s. O código                                                    
      19 +ficava com o último sem aviso.                                 
      20 +                                                               
      21 +**O que mudou na spec:** AMB-030 ganha complemento (de: indefin
         +ido → para:                                                    
      22 +centro de custo, categoria na mesma tabela ou moeda na mesma da
         +ta do câmbio                                                   
      23 +repetidos depois de normalizados tornam o arquivo inválido, fal
         +ha de                                                          
      24 +execução). §4.4: frase de abertura e linhas `centros_custo`, ca
         +tegoria e                                                      
      25 +`taxas`. §7: caso 80. Versão 1.3.                              
      26 +                                                               
      27 +**Por quê:** a spec sempre compara esses nomes normalizados (RN
         +-014, AMB-013,                                                 
      28 +RN-015); repetidos, são o mesmo nome com dois valores, e o sist
         +ema não tem                                                    
      29 +como saber qual vale. Alternativas descartadas: vale o último (
         +comportamento                                                  
      30 +do código antes desta decisão); vale o primeiro.               
      31 +                                                               
      32 +**O que isso invalidou:** nada já testado.                     
      33 +                                                               
      34 +**Tasks afetadas:** T-025 (política: nome repetido), T-026 (câm
         +bio: moeda                                                     
      35 +repetida na mesma data), T-027 (caso 80 pela CLI).             
      36 +                                                               
      37 +**Custo:** 2 arquivos (spec.md, DECISIONS.md).                 
      38 +                                                               
      39 +---                                                            
      40 +                                                               
      41  ## D-032 — Conferência à mão da spec 1.2: §8 e AMB-019 alinhado
          s · `2026-12-17`
      42 
      43  **Gatilho:** conferência à mão das despesas dos três arquivos d
          e exemplo contra
  ⎿  Updated specs/001-motor-reembolso/spec.md +11 -5
      1  # Spec — Motor de Cálculo de Reembolso
      2 
      3 -**Versão:** 1.2 · **Status:** pronta para planejamento (envelope
        - v4 absorvido) · **Última alteração:** 2026-12-17               
      3 +**Versão:** 1.3 · **Status:** pronta para planejamento (envelope
        + v4 absorvido) · **Última alteração:** 2026-12-18               
      4 
      5  > **Regra de ouro deste arquivo:** ele descreve o QUÊ e o PORQUÊ
         . Nenhuma linha
      6  > aqui pode citar linguagem, biblioteca, classe, função ou estru
         tura de pasta.
     ...
      396  dela são ignorados — na política, entre outros, `versao`, `vig
           encia` (AMB-040),
      397  `moeda_base`, `periodicidade`, `observacao` e `acrescimo_em_vi
           agem_percentual`
      398  (RN-010); no câmbio, `moeda_base`, `fonte` e `observacao`. Os
           números seguem as
      399 -definições do §4.1 (sem expoente; casas contadas como escritas
          -).                                                            
      399 +definições do §4.1 (sem expoente; casas contadas como escritas
          +). Nomes que                                                  
      400 +o sistema compara normalizados (centro de custo e categoria na
          + política, moeda                                              
      401 +no câmbio) não podem se repetir depois de normalizados no mesm
          +o lugar do                                                    
      402 +arquivo (AMB-030, complemento).                               
      403 
      404  **Política** (`exemplos/envelope/politica-v4.json`):
      405 
     ...
      407  |---|---|
      408  | (raiz) | é objeto |
      409  | `padrao` | é objeto com ao menos uma categoria |
      407 -| `centros_custo` | é objeto; cada valor é objeto com ao menos
          - uma categoria |                                              
      408 -| cada categoria (em `padrao` e em cada centro de custo) | nom
          -e é texto não vazio; valor é objeto com `limite` número maior 
          -ou igual a zero, até duas casas decimais (zero: categoria não 
          -reembolsável, AMB-033) |                                      
      410 +| `centros_custo` | é objeto; cada valor é objeto com ao menos
          + uma categoria; nenhum nome de centro de custo se repete em mi
          +núsculas e sem espaços nas pontas |                           
      411 +| cada categoria (em `padrao` e em cada centro de custo) | nom
          +e é texto não vazio, que não se repete na mesma tabela em minú
          +sculas e sem espaços nas pontas; valor é objeto com `limite` n
          +úmero maior ou igual a zero, até duas casas decimais (zero: ca
          +tegoria não reembolsável, AMB-033) |                          
      412  | `nota_fiscal_obrigatoria_acima_de` | número maior ou igual a
            zero, até duas casas decimais |
      413 
      414  **Câmbio** (`exemplos/envelope/cambio.json`):
     ...
      416  | Campo | Válido quando |
      417  |---|---|
      418  | (raiz) | é objeto |
      416 -| `taxas` | é objeto; cada chave é data real AAAA-MM-DD; cada 
          -valor é objeto em que cada chave é texto não vazio (a moeda) e
          - cada valor é número maior que zero |                         
      419 +| `taxas` | é objeto; cada chave é data real AAAA-MM-DD; cada 
          +valor é objeto em que cada chave é texto não vazio (a moeda), 
          +que não se repete na mesma data em maiúsculas e sem espaços na
          +s pontas, e cada valor é número maior que zero |              
      420 
      421  ## 5. Regras de negócio
      422 
     ...
      1108  **Decisão (1):** é falha de execução, como a saída sem onde g
            ravar (AMB-028, decisão 2): o sistema mostra no terminal uma
            mensagem de erro que identifica o arquivo e o problema, não g
            rava arquivo de saída e termina com falha. Vale para o arquiv
            o informado no argumento e para o arquivo padrão. Os dois arq
            uivos são verificados antes da entrada: com política ou câmbi
            o inválido, nada é gravado, mesmo que a entrada também seja i
            nválida. A forma válida de cada arquivo está no §4.4.
      1109  **Decisão (2):** o câmbio é sempre verificado. Um arquivo de
            câmbio inválido é falha mesmo que todas as despesas sejam em
            BRL e nenhuma taxa seja usada.
      1110  **Justificativa:** o sistema não deve terminar com sucesso qu
            ando algo falhou; o problema não está nas despesas do colabor
            ador, e uma saída `entrada_invalida` mandaria corrigir a entr
            ada errada. Um arquivo informado com erro é erro de quem exec
            utou, seja ele usado ou não. Alternativas descartadas: gravar
             `entrada_invalida` com mensagem própria; exigir o câmbio só
            quando alguma despesa não está em BRL.
      1111 +**Decisão (complemento — nome repetido depois de normalizado)
           +:** centro de custo, categoria e moeda são comparados normali
           +zados (RN-014, AMB-013, RN-015). Dois centros de custo da pol
           +ítica com o mesmo nome normalizado, duas categorias da mesma 
           +tabela com o mesmo nome normalizado, ou duas moedas da mesma 
           +data do câmbio com o mesmo nome normalizado são o mesmo nome 
           +escrito duas vezes, com valores próprios: o arquivo está fora
           + do formato do §4.4 (decisão 1). Exemplo: `"CC-ADM"` e `"cc-a
           +dm"` em `centros_custo` → falha de execução.                 
     … +11 lines (ctrl+o to expand)

⏺ Spec e DECISIONS.md escritos, falta só o commit. Vou conferir a suíte com a
  spec nova:

⏺ Bash(/usr/bin/python3 -m unittest tests.test_rastreabilidade 2>&1 | grep -E
      "caso 80|FAIL|OK|Ran")
  ⎿  FAIL: test_dt011_toda_rn_e_caso_tem_teste_ou_esta_pendente (tests.test
     _rastreabilidade.TestRastreabilidade)
     AssertionError: Lists differ: ['caso 80'] != []
     … +4 lines (ctrl+o to expand)

⏺ Escrevi a D-033. A rastreabilidade já pegou o caso 80 como ID novo da spec,
  sem teste e fora de PENDENTES, como deve.

  O que mudou na spec (versão 1.3, 2026-12-18):
  - §4.4, abertura: nomes comparados normalizados (centro de custo e categoria
    na política, moeda no câmbio) não podem se repetir depois de normalizados no
    mesmo lugar do arquivo.
  - §4.4, tabela da política: centros_custo ganha "nenhum nome de centro de
    custo se repete em minúsculas e sem espaços nas pontas". A linha da
    categoria ganha "que não se repete na mesma tabela".
  - §4.4, tabela do câmbio: taxas ganha "a moeda não se repete na mesma data em
    maiúsculas e sem espaços nas pontas".
  - AMB-030: novo complemento "nome repetido depois de normalizado", com
    exemplo, justificativa e alternativas descartadas (vale o último; vale o
    primeiro).
  - §7: caso 80, "política com "CC-ADM" e "cc-adm" → erro no terminal pela
    política; nenhum arquivo; falha".

  DECISIONS.md: entrada D-033, com gatilho, o que mudou, por quê, o que
  invalidou (nada já testado), tasks afetadas (T-025, T-026, T-027) e custo.

  Um ponto antes do commit: a regra do tasks.md é suíte verde a cada commit. Um
  docs(spec) só com a spec deixa a suíte vermelha por causa do caso 80. Proponho
  levar junto, no mesmo commit, uma linha em tests/test_rastreabilidade.py:
  "caso 80" entra em PENDENTES. O arquivo não tem mudança da T-025, então o
  stage fica limpo.

  git add specs/001-motor-reembolso/spec.md 
  specs/001-motor-reembolso/DECISIONS.md tests/test_rastreabilidade.py && git 
  commit -m "docs(spec): spec 1.3 — nome repetido depois de normalizado na 
  política ou no câmbio é arquivo fora do formato (D-033, AMB-030 complemento, 
  caso 80)"

  Depois vêm dois commits:
  - docs(plan): plan "baseado na spec 1.3 (até D-033)"; no §6, casos 52–58 e 80
    em test_cli.py.
  - docs(tasks): cabeçalho 1.3; T-025 com
    test_secao44_politica_nome_repetido_normalizado e D-033 no Atende; T-026 com
    test_secao44_cambio_moeda_repetida_normalizada; T-027 com
    test_caso80_nome_repetido_normalizado_falha; linha 80 na Cobertura e AMB-030
    atualizada.

  Por último volta o feat(T-025), já com o teste novo.

  Posso incluir o "caso 80" em PENDENTES nesse commit e fazê-lo?

✻ Churned for 46s · done 9:49 AM

❯ pode                                                                          

⏺ Bash(/usr/bin/python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  OK (expected failures=2)
     71de190 docs(spec): spec 1.3 — nome repetido depois de normalizado na
     política ou no câmbio é arquivo fora do formato (D-033, AMB-030 comple
     mento, caso 80)
  ⎿  Updated tests/test_rastreabilidade.py +1 -1
      16  # IDs da spec ainda sem teste. Só encolhe: cada task tira os ID
          s que passou a
      17  # testar, no mesmo commit (tasks.md, "Regras deste arquivo").
      18  PENDENTES: List[str] = (
      19 -    ["RN-014", "RN-015"] + ["caso {}".format(n) for n in range(
         -55, 80)]                                                       
      19 +    ["RN-014", "RN-015"] + ["caso {}".format(n) for n in range(
         +55, 81)]                                                       
      20  )
      21 
      22 

⏺ 71de190 commitado. Agora o plan:

  Searched for 1 pattern (ctrl+o to expand)

⏺ Bash(sed -n 474,482p specs/001-motor-reembolso/plan.md; sed -n 541,545p
      specs/001-motor-reembolso/plan.md; sed -n 575,578p
      specs/001-motor-reembolso/plan.md)
  ⎿  categoria comparados normalizados.
     **Decisão:** `politica.validar(documento)` percorre o `ObjetoLido` na
     ordem do
     … +19 lines (ctrl+o to expand)

⏺ Bash(/usr/bin/python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  632:**Mapa §7 → teste:** casos 1–51 e 59–79 em `test_casos_borda.py` c
     omo
  ⎿  Updated specs/001-motor-reembolso/plan.md +15 -8
      1  # Plano Técnico — Motor de Cálculo de Reembolso
      2 
      3 -**Versão:** 1.2 · **Baseado na spec:** 1.2 (até D-032)          
      3 +**Versão:** 1.3 · **Baseado na spec:** 1.3 (até D-033)          
      4 
      5  > Aqui mora o COMO. Este arquivo pode e deve falar de linguagem,
          biblioteca e
      6  > arquitetura. O que ele **não** pode é introduzir regra de negó
         cio nova — se
     ...
      15  ganha a substituição de teste (DT-011). Alteradas: DT-003, DT-0
          05, DT-007,
      16  DT-010, DT-011, DT-012. Novas: DT-013 a DT-016.
      17 
      18 +**Da 1.2 para a 1.3** (D-033): nome repetido depois de normaliz
         +ado no arquivo                                                 
      19 +de política ou de câmbio é problema do arquivo (DT-013, DT-016)
         +; caso 80 em                                                   
      20 +`test_cli.py`.                                                 
      21 +                                                               
      22  ---
      23 
      24  ## 1. Stack
     ...
      59 
      60  | Peça | Responsabilidade | Depende de |
      61  |---|---|---|
      58 -| `cli` | lê `calcular --input --output [--politica] [--cambio]
         -`; caminhos padrão (DT-015); política ou câmbio com problema → 
         -mensagem, código 1 (casos 56–58); erro de comando → uso, código
         - 2 (caso 54); saída não gravável → mensagem, código 1 (caso 53)
         -; caso contrário, código 0 | `leitura`, `politica`, `cambio`, `
         -motor`, `escrita` |                                            
      62 +| `cli` | lê `calcular --input --output [--politica] [--cambio]
         +`; caminhos padrão (DT-015); política ou câmbio com problema → 
         +mensagem, código 1 (casos 56–58, 80); erro de comando → uso, có
         +digo 2 (caso 54); saída não gravável → mensagem, código 1 (caso
         + 53); caso contrário, código 0 | `leitura`, `politica`, `cambio
         +`, `motor`, `escrita` |                                        
      63  | `leitura` | caminho → `ObjetoLido` ou `Ilegivel` (arquivo ine
          xistente, sem leitura, não UTF-8, JSON inválido, raiz não objet
          o). Serve aos três arquivos (DT-014) | `json` |
      64  | `numeros` | **novo.** Regras de número sobre `NumeroLido` com
          uns aos três arquivos: expoente, casas como escritas, quantia `
          Decimal` (AMB-026, §4.4) | — |
      65  | `politica` | **reescrito.** `validar(documento) → Politica \|
           ProblemaArquivo` (§4.4); `tabela_do_colaborador(politica, cent
          ro_custo) → TabelaColaborador` (RN-014, AMB-031, AMB-033, AMB-0
          39) | `numeros`, `mensagens` |
     ...
      104    test_politica.py  test_cambio.py   # §4.4 e DT-013/DT-016 (f
           orma dos arquivos)
      105    test_casos_borda.py     # um teste por caso do §7
      106    test_exemplo.py         # saídas do §4.3 (três arquivos)
      103 -  test_cli.py             # processo real: códigos de término,
          - casos 52–58                                                  
      107 +  test_cli.py             # processo real: códigos de término,
          + casos 52–58 e 80                                             
      108    test_invariantes.py     # §9: completude, limites, determini
           smo
      109    test_rastreabilidade.py # toda RN e todo caso do §7 têm test
           e (DT-011)
      110    fixtures/               # entradas, políticas e câmbios de t
           este em JSON
     ...
      372  `--politica` e `--cambio` opcionais, sem caminho → comando for
           a da interface
      373  (AMB-028, complemento 2); política ou câmbio ausente, ilegível
            ou fora do
      374  formato → falha, sem arquivo, verificados antes da entrada e o
           s dois sempre
      371 -(AMB-030; casos 56–58).                                       
      375 +(AMB-030; casos 56–58 e 80).                                  
      376  **Decisão:** `argparse` com o subcomando `calcular` obrigatóri
           o; `--input`,
      377  `--output` obrigatórios; `--politica` e `--cambio` opcionais,
           cada um com um
     … +36 lines (ctrl+o to expand)

⏺ Bash(/usr/bin/python3 - <<'EOF'
      from pathlib import Path…)
  ⎿   specs/001-motor-reembolso/plan.md  | 23 +++++++++++++++--------
      specs/001-motor-reembolso/tasks.md | 22 ++++++++++++++--------
      2 files changed, 29 insertions(+), 16 deletions(-)
     OK (expected failures=2)
  ⎿  Updated specs/001-motor-reembolso/tasks.md +14 -8
      1  # Tasks — Motor de Cálculo de Reembolso
      2 
      3 -**Baseado em:** spec 1.2 (até D-032) · plan 1.2 (Fases 1 a 4 esc
        -ritas sobre a                                                   
      4 -spec 1.1 e o plan 1.1; a Fase 5 leva o código à 1.2)            
      3 +**Baseado em:** spec 1.3 (até D-033) · plan 1.3 (Fases 1 a 4 esc
        +ritas sobre a                                                   
      4 +spec 1.1 e o plan 1.1; a Fase 5 leva o código à 1.2, e a D-033 à
        + 1.3)                                                           
      5 
      6  > Cada task é pequena o bastante para virar **um commit**. Se vo
         cê não consegue
      7  > descrever o critério de aceite como "o teste X passa", a task
         está grande demais.
     ...
      365      ainda usadas pelas regras.
      366    - **Atende:** §4.4 (política), AMB-030 (forma), AMB-033 (lim
           ite zero
      367      válido), AMB-040 (vigência não lida), RN-010 (acréscimo nã
           o lido), plan
      368 -    DT-002, DT-013, DT-014; D-017, D-018, D-021, D-029        
      368 +    DT-002, DT-013, DT-014; D-017, D-018, D-021, D-029; AMB-03
          +0 (complemento:                                               
      369 +    nome repetido depois de normalizado), D-033               
      370    - **Muda:** `test_rn010_politica_sem_ampliacao` (D-017, D-02
           2): deixa de
      371      conferir as constantes 60/80/250; confere que a `Politica`
            não tem campo de
      372      ampliação e que a política v4 com `acrescimo_em_viagem_per
           centual` 50 e
     ...
      379      `test_secao44_politica_limite_zero_valido`,
      380      `test_secao44_politica_limiar_invalido`,
      381      `test_secao44_politica_campos_ignorados`,
      382 +    `test_secao44_politica_nome_repetido_normalizado`,        
      383      `test_dt013_nomes_normalizados_e_como_no_arquivo`,
      384      `test_rn010_politica_sem_ampliacao`
      385 
      386  - [ ] **T-026** — Câmbio: leitura, validação e taxa vigente (§
           4.4)
      387    - `cambio.py`: `validar` → `Cambio | ProblemaArquivo`, `taxa
           _vigente`
      388      (DT-016) e `em_reais` (DT-003, único arredondamento).
      387 -  - **Atende:** §4.4 (câmbio), AMB-030, AMB-035, AMB-036, plan
          - DT-003, DT-009,                                              
      388 -    DT-014, DT-016; D-018, D-024, D-025                       
      389 +  - **Atende:** §4.4 (câmbio), AMB-030 (com o complemento: moe
          +da repetida na                                                
      390 +    mesma data), AMB-035, AMB-036, plan DT-003, DT-009, DT-014
          +, DT-016; D-018,                                              
      391 +    D-024, D-025, D-033                                       
      392    - **Aceite:** `test_secao44_cambio_valido`, `test_secao44_ca
           mbio_ilegivel`,
      393      `test_secao44_cambio_raiz_ou_taxas_invalidas`,
      394      `test_secao44_cambio_data_nao_real`, `test_secao44_cambio_
           moeda_vazia`,
      395      `test_secao44_cambio_taxa_zero_negativa_texto_expoente`,
      396      `test_secao44_cambio_campos_ignorados`,
      397 +    `test_secao44_cambio_moeda_repetida_normalizada`,         
      398      `test_dt016_taxa_da_data_ou_anterior_mais_proxima`,
     … +37 lines (ctrl+o to expand)

⏺ Plan e tasks editados, suíte verde (OK (expected failures=2)). Ainda não
  commitei: são dois commits, e o seu "pode" valia para o da spec.

  plan.md (1.3, baseado na spec 1.3 até D-033):
  - novo parágrafo "Da 1.2 para a 1.3";
  - DT-013: nome repetido depois de normalizado no mesmo objeto da política vira
    ProblemaArquivo;
  - DT-016: moeda repetida na mesma data do câmbio vira ProblemaArquivo;
  - "casos 56–58" vira "56–58 e 80" na tabela da cli e no DT-010; "52–58" vira
    "52–58 e 80" na estrutura de pastas e no §6.

  tasks.md (cabeçalho: spec 1.3, plan 1.3):
  - T-025: D-033 no Atende; Aceite ganha
    test_secao44_politica_nome_repetido_normalizado.
  - T-026: D-033 no Atende; Aceite ganha
    test_secao44_cambio_moeda_repetida_normalizada.
  - T-027: caso 80 e D-033 no Atende; Aceite ganha
    test_caso80_nome_repetido_normalizado_falha.
  - Cobertura: a linha da AMB-030 ganha o teste do caso 80, e entra a linha do
    caso 80 (T-027).

  git add specs/001-motor-reembolso/plan.md && git commit -m "docs(plan): plan 
  1.3 — nome repetido depois de normalizado é problema do arquivo (DT-013, 
  DT-016; D-033); caso 80 em test_cli"
  git add specs/001-motor-reembolso/tasks.md && git commit -m "docs(tasks): 
  D-033 nas tasks T-025, T-026 e T-027 (nome repetido, caso 80) e na Cobertura"

  Posso fazer os dois commits e voltar à T-025 com o teste novo?

✻ Baked for 46s · done 9:50 AM

❯ ok                                                                            

⏺ Bash(git add specs/001-motor-reembolso/plan.md && git commit -q -m
      "docs(plan): plan 1.3 — nome repetido depois de normalizado é problema do
      arquivo (DT-013, DT-016;…)
  ⎿  0ec67c2 docs(tasks): D-033 nas tasks T-025, T-026 e T-027 (nome repeti
     do, caso 80) e na Cobertura
     d61e264 docs(plan): plan 1.3 — nome repetido depois de normalizado é p
     … +4 lines (ctrl+o to expand)

⏺ Commits estão feitos; volto à T-025 para o teste do nome repetido. Para
  detectar a repetição, o ObjetoLido passará a guardar também a lista de chaves
  na ordem do arquivo, pois o dict só guarda a última ocorrência. · summary

⏺ Bash(/usr/bin/python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  Ran 10 tests in 0.004s

     FAILED (errors=5)
  ⎿  Updated tests/test_politica.py +41
      231          self.assertEqual(validar(dados), validar(base()))
      232          self.assertIsInstance(validar(base()), Politica)
      233 
      234 +    def test_secao44_politica_nome_repetido_normalizado(self) 
          +-> None:                                                      
      235 +        # AMB-030, complemento (D-033): o mesmo nome normaliza
          +do duas vezes no                                              
      236 +        # mesmo objeto, cada um com o seu valor.              
      237 +        def centros(dados: Dict[str, Any]) -> None:           
      238 +            dados["centros_custo"]["cc-adm"] = {              
      239 +                "alimentacao": {"limite": numero("50.00")}}   
      240 +                                                              
      241 +        def centros_espaco(dados: Dict[str, Any]) -> None:    
      242 +            dados["centros_custo"][" CC-ADM\t"] = {           
      243 +                "alimentacao": {"limite": numero("50.00")}}   
      244 +                                                              
      245 +        def padrao(dados: Dict[str, Any]) -> None:            
      246 +            dados["padrao"]["Alimentacao "] = {"limite": numer
          +o("70.00")}                                                   
      247 +                                                              
      248 +        def no_centro(dados: Dict[str, Any]) -> None:         
      249 +            dados["centros_custo"]["CC-ADM"]["ALIMENTACAO"] = 
          +{                                                             
      250 +                "limite": numero("50.00")}                    
      251 +                                                              
      252 +        for muda, lugar in (                                  
      253 +            (centros, "centros_custo.cc-adm"),                
      254 +            (centros_espaco, "centros_custo. CC-ADM\t"),      
      255 +            (padrao, "padrao.Alimentacao "),                  
      256 +            (no_centro, "centros_custo.CC-ADM.ALIMENTACAO"),  
      257 +        ):                                                    
      258 +            with self.subTest(lugar=lugar):                   
      259 +                dados = base()                                
      260 +                muda(dados)                                   
      261 +                self.assertEqual(validar(dados), problema(    
      262 +                    lugar, mensagens.PROBLEMA_NOME_REPETIDO)) 
      263 +        # nome repetido exatamente igual no texto do arquivo  
      264 +        texto = (                                             
      265 +            '{"padrao": {"alimentacao": {"limite": 60.00}},'  
      266 +            ' "centros_custo": {"CC-ADM": {"alimentacao": {"li
          +mite": 45.00}},'                                              
      267 +            ' "CC-ADM": {"alimentacao": {"limite": 50.00}}},' 
      268 +            ' "nota_fiscal_obrigatoria_acima_de": 100.00}'    
      269 +        )                                                     
      270 +        self.assertEqual(politica.validar(ler_texto(texto)), p
          +roblema(                                                      
     … +7 lines (ctrl+o to expand)

⏺ Vermelho, como esperado. Agora a implementação:

⏺ Bash(/usr/bin/python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  Ran 170 tests in 1.478s

     OK (expected failures=2)
     … +10 lines (ctrl+o to expand)
  ⎿  Updated reembolso/leitura.py +6 -1
      15 
      16 
      17  class ObjetoLido(dict):
      18 -    """Objeto JSON com o texto exato de cada valor no arquivo (
         -DT-004, AMB-025)."""                                           
      18 +    """Objeto JSON com o texto exato de cada valor no arquivo (
         +DT-004, AMB-025).                                              
      19 +                                                               
      20 +    `chaves`: todas as chaves na ordem do arquivo, inclusive as
         + repetidas, que                                                
      21 +    o dict guarda uma vez só (AMB-030, complemento).           
      22 +    """                                                        
      23 
      24      def __init__(self, pares: List[Tuple[str, Any]], fontes: Di
          ct[str, str]):
      25          super().__init__(pares)
      26          self.fontes = fontes
      27 +        self.chaves = [chave for chave, _ in pares]            
      28 
      29 
      30  @dataclass(frozen=True)
  ⎿  Updated reembolso/mensagens.py +1
      77  PROBLEMA_NAO_OBJETO = "não é objeto"
      78  PROBLEMA_SEM_CATEGORIA = "nenhuma categoria"
      79  PROBLEMA_NOME_VAZIO = "categoria com nome vazio"
      80 +PROBLEMA_NOME_REPETIDO = "nome repetido"  # AMB-030, complement
         +o                                                              
      81  PROBLEMA_NAO_NUMERO = "não é número"
      82  PROBLEMA_EXPOENTE = "número com expoente"
      83  PROBLEMA_NEGATIVO = "número negativo"
  ⎿  Updated reembolso/politica.py +19 -6
       7 
       8  from dataclasses import dataclass
       9  from decimal import Decimal
      10 -from typing import Any, Dict, Union                            
      10 +from typing import Any, Dict, List, Union                      
      11 
      12  from reembolso import mensagens, numeros
      13  from reembolso.leitura import ObjetoLido
     ...
      59      return valor
      60 
      61 
      62 +def _nomes(objeto: ObjetoLido, lugar: str) -> List[str]:       
      63 +    """Nomes do objeto, na ordem do arquivo; um nome repetido d
         +epois de                                                       
      64 +    normalizado é problema (AMB-030, complemento)."""          
      65 +    vistos = set()                                             
      66 +    for nome in objeto.chaves:                                 
      67 +        chave = normalizar_nome(nome)                          
      68 +        if chave in vistos:                                    
      69 +            raise _Problema(lugar + "." + nome,                
      70 +                            mensagens.PROBLEMA_NOME_REPETIDO)  
      71 +        vistos.add(chave)                                      
      72 +    return objeto.chaves                                       
      73 +                                                               
      74 +                                                               
      75  def _quantia(valor: Any, lugar: str) -> Decimal:
      76      """§4.4: número maior ou igual a zero, até duas casas (§4.1
          )."""
      77      if valor is None:
     ...
       95      if not tabela:
       96          raise _Problema(lugar, mensagens.PROBLEMA_SEM_CATEGORI
           A)
       97      categorias = {}
       85 -    for nome, categoria in tabela.items():                    
       98 +    for nome in _nomes(tabela, lugar):                        
       99          if not texto_nao_vazio(nome):  # AMB-021
      100              raise _Problema(lugar, mensagens.PROBLEMA_NOME_VAZ
           IO)
      101          lugar_categoria = lugar + "." + nome
       89 -        limite = _quantia(_objeto(categoria, lugar_categoria).
          -get("limite"),                                                
      102 +        limite = _quantia(_objeto(tabela[nome], lugar_categori
          +a).get("limite"),                                             
      103                            lugar_categoria + ".limite")
      104          categorias[normalizar_nome(nome)] = CategoriaPolitica(
           nome, limite)
      105      return categorias
     … +13 lines (ctrl+o to expand)
  ⎿  Updated specs/001-motor-reembolso/tasks.md +1 -1
      358      `test_secao7_entrada_base_fora_da_politica`; suíte verde c
           om 2
      359      *expected failures*
      360 
      361 -- [ ] **T-025** — Política: leitura e validação do arquivo (§4
          -.4)                                                           
      361 +- [x] **T-025** — Política: leitura e validação do arquivo (§4
          +.4)                                                           
      362    - `numeros.py` (regras de número de `recusa_individual` extr
           aídas, sem mudar
      363      comportamento); `politica.validar` → `Politica | ProblemaA
           rquivo` (plan
      364      §3, DT-013, DT-014). As constantes de `politica.py` ficam
           até a T-028,

⏺ A T-025 está pronta de novo, agora com a D-033, e a suíte está verde.

  O que mudou desde a última vez:
  - Teste novo: test_secao44_politica_nome_repetido_normalizado. Cobre "CC-ADM"
    com "cc-adm", "CC-ADM" com " CC-ADM\t", "alimentacao" com "Alimentacao " na
    padrao, "alimentacao" com "ALIMENTACAO" num centro de custo, e "CC-ADM"
    repetido igual no texto do arquivo. Também confere que a mesma categoria na
    padrao e num centro de custo não conta como repetição.
  - reembolso/leitura.py: o ObjetoLido ganhou chaves, a lista de chaves na ordem
    do arquivo, com as repetidas. Sem isso, a repetição literal não era
    detectável. A entrada não usa esse campo, então o comportamento dela não
    muda.
  - reembolso/politica.py: _nomes percorre as chaves e acusa a primeira cujo
    nome normalizado já apareceu. A mensagem fica no formato
    centros_custo.cc-adm: nome repetido.
  - reembolso/mensagens.py: novo molde PROBLEMA_NOME_REPETIDO.

  Suíte: Ran 170 tests … OK (expected failures=2).

  Arquivos do commit:
  - novos: reembolso/numeros.py e tests/test_politica.py;
  - mudados: reembolso/politica.py, reembolso/leitura.py,
    reembolso/recusa_individual.py, reembolso/modelo.py, reembolso/mensagens.py,
    tests/apoio.py, tests/test_rn010_sem_ampliacao_viagem.py e o [x] da T-025
    no tasks.md.

  Os testes e a implementação anteriores da T-025 continuam iguais.

  git add reembolso/numeros.py reembolso/politica.py reembolso/leitura.py 
  reembolso/recusa_individual.py reembolso/modelo.py reembolso/mensagens.py 
  tests/apoio.py tests/test_politica.py tests/test_rn010_sem_ampliacao_viagem.py
  specs/001-motor-reembolso/tasks.md && git commit -m "feat(T-025): política 
  lida e validada pela forma do §4.4 — numeros.py, politica.validar → Politica |
  ProblemaArquivo, nome repetido depois de normalizado (D-033), RN-010 sem 
  campo de ampliação"

  Posso commitar e seguir para a T-026?

✻ Crunched for 43s · done 9:51 AM

❯ pode                                                                          

⏺ Bash(git add reembolso/numeros.py reembolso/politica.py reembolso/leitura.py
      reembolso/recusa_individual.py reembolso/modelo.py reembolso/mensagens.py
      tests/apoio.py…)
  ⎿  5063796 feat(T-025): política lida e validada pela forma do §4.4 — num
     eros.py, politica.validar → Politica | ProblemaArquivo, nome repetido
     depois de normalizado (D-033), RN-010 sem campo de ampliação
     … +30 lines (ctrl+o to expand)

⏺ 5063796 commitado. Começo a T-026: primeiro os testes do Aceite
  (tests/test_cambio.py).

⏺ Bash(cat > tests/test_cambio.py <<'EOF'
      """§4.4 — forma do arquivo de câmbio; plan DT-016 (taxa vigente) e
      DT-003…)
  ⎿  Ran 1 test in 0.000s

     FAILED (errors=1)
  ⎿  Created tests/test_cambio.py +234
        1 +"""§4.4 — forma do arquivo de câmbio; plan DT-016 (taxa vigent
          +e) e DT-003                                                   
        2 +(valor em reais, único arredondamento)."""                    
        3 +                                                              
        4 +import copy                                                   
        5 +import unittest                                               
        6 +from datetime import date                                     
        7 +from decimal import Decimal                                   
        8 +from typing import Any, Dict                                  
        9 +                                                              
       10 +from reembolso import cambio, mensagens                       
       11 +from reembolso.cambio import Cambio, TaxaUsada                
       12 +from reembolso.leitura import Ilegivel, NumeroLido, ler_arquiv
          +o, ler_texto                                                  
       13 +from reembolso.modelo import ProblemaArquivo                  
       14 +from tests.apoio import AUSENTE, RAIZ, ler_json, numero       
       15 +                                                              
       16 +CAMBIO = RAIZ / "exemplos" / "envelope" / "cambio.json"       
       17 +                                                              
       18 +_BASE: Dict[str, Any] = {                                     
       19 +    "taxas": {                                                
       20 +        "2026-07-13": {"USD": numero("5.42"), "EUR": numero("5
          +.91")},                                                       
       21 +        "2026-07-14": {"USD": numero("5.44")},                
       22 +    },                                                        
       23 +}                                                             
       24 +                                                              
       25 +                                                              
       26 +def base() -> Dict[str, Any]:                                 
       27 +    return copy.deepcopy(_BASE)                               
       28 +                                                              
       29 +                                                              
       30 +def validar(dados: Dict[str, Any]) -> Any:                    
       31 +    return cambio.validar(ler_json(dados))                    
       32 +                                                              
       33 +                                                              
       34 +def problema(lugar: str, molde: str) -> ProblemaArquivo:      
       35 +    return ProblemaArquivo(mensagens.PROBLEMA_NO_ARQUIVO.forma
          +t(                                                            
       36 +        lugar=lugar, problema=molde))                         
       37 +                                                              
       38 +                                                              
       39 +def padrao() -> Cambio:                                       
       40 +    lido = cambio.validar(ler_arquivo(str(CAMBIO)))           
     … +194 lines (ctrl+o to expand)

⏺ Vermelho, como esperado: o módulo cambio ainda não existe. Antes de
  implementar, enxugo a tabela de arredondamento. Ficam só os casos que
  distinguem "meio para cima" de "meio para o par":

⏺ Bash(/usr/bin/python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  ............
     ----------------------------------------------------------------------
     Ran 12 tests in 0.003s
     … +2 lines (ctrl+o to expand)
  ⎿  Created reembolso/cambio.py +117
        1 +"""Câmbio: forma do arquivo (§4.4), taxa vigente (AMB-035, pla
          +n DT-016) e                                                   
        2 +valor em reais (AMB-036, plan DT-003). Núcleo puro: recebe o d
          +ocumento já                                                   
        3 +lido."""                                                      
        4 +                                                              
        5 +from bisect import bisect_right                               
        6 +from dataclasses import dataclass                             
        7 +from datetime import date                                     
        8 +from decimal import ROUND_HALF_UP, Decimal                    
        9 +from typing import Any, Dict, List, Optional, Tuple, Union    
       10 +                                                              
       11 +from reembolso import mensagens, numeros                      
       12 +from reembolso.leitura import NumeroLido, ObjetoLido          
       13 +from reembolso.modelo import ProblemaArquivo                  
       14 +from reembolso.validacao_entrada import data_real, texto_nao_v
          +azio                                                          
       15 +                                                              
       16 +                                                              
       17 +@dataclass(frozen=True)                                       
       18 +class TaxaUsada:                                              
       19 +    taxa: Decimal                                             
       20 +    literal: str  # como no arquivo (§4.3, `taxa`)            
       21 +    data: date    # `data_taxa` (AMB-035)                     
       22 +                                                              
       23 +                                                              
       24 +@dataclass(frozen=True)                                       
       25 +class Cambio:                                                 
       26 +    # moeda normalizada → (data, taxa) em ordem crescente de d
          +ata (DT-016)                                                  
       27 +    taxas: Dict[str, List[Tuple[date, NumeroLido]]]           
       28 +                                                              
       29 +                                                              
       30 +def normalizar_moeda(moeda: str) -> str:                      
       31 +    """RN-015 (AMB-021): maiúsculas e sem espaços nas pontas."
          +""                                                            
       32 +    return moeda.strip().upper()                              
       33 +                                                              
       34 +                                                              
       35 +class _Problema(Exception):                                   
       36 +    """Interrompe a validação no primeiro problema do arquivo 
          +(DT-014)."""                                                  
       37 +                                                              
       38 +    def __init__(self, lugar: str, problema: str) -> None:    
       39 +        super().__init__(lugar)                               
       40 +        self.texto = mensagens.PROBLEMA_NO_ARQUIVO.format(    
     … +77 lines (ctrl+o to expand)
  ⎿  Updated reembolso/mensagens.py +3
      82  PROBLEMA_EXPOENTE = "número com expoente"
      83  PROBLEMA_NEGATIVO = "número negativo"
      84  PROBLEMA_CASAS_DECIMAIS = "número com mais de duas casas decima
          is"
      85 +PROBLEMA_NAO_POSITIVO = "número não é maior que zero"          
      86 +PROBLEMA_DATA_INVALIDA = "não é data real AAAA-MM-DD"          
      87 +PROBLEMA_MOEDA_VAZIA = "moeda com nome vazio"                  
  ⎿  Updated tests/test_cambio.py +1 -4
      214  class TestDT003EmReais(unittest.TestCase):
      215      def test_dt003_em_reais_meio_centavo_para_cima(self) -> No
           ne:
      216          for valor, taxa, reais in (
      217 -            ("10.75", "5.42", "58.27"),   # 58,265 → 58,27 (AM
          -B-036)                                                        
      217 +            ("10.75", "5.42", "58.27"),   # 58,265 → 58,27 (me
          +io para o par: 58,26)                                         
      218              ("14.55", "5.88", "85.55"),   # 85,554 → 85,55
      219              ("30.00", "5.96", "178.80"),
      220              ("0.01", "0.5", "0.01"),      # 0,005 → 0,01
      221              ("0.01", "0.4", "0.00"),      # 0,004 → 0,00
      222 -            ("10.25", "5.42", "55.56"),   # 55,555 → 55,56 (me
          -io para o par: 55,56)                                         
      223 -            ("10.65", "5.42", "57.72"),   # 57,723 → 57,72    
      224 -            ("2.25", "1.1", "2.48"),      # 2,475 → 2,48 (meio
          - para o par: 2,48)                                            
      222              ("1.05", "1.3", "1.37"),      # 1,365 → 1,37 (meio
            para o par: 1,36)
      223          ):
      224              with self.subTest(valor=valor, taxa=taxa):
⏺ Os testes do câmbio passam. Marco o [x] da T-026 e rodo a suíte inteira:

⏺ Bash(sed -i '' 's/^- \[ \] \*\*T-026\*\* —/- [x] **T-026** —/'
      specs/001-motor-reembolso/tasks.md && /usr/bin/python3 -m unittest 2>&1 |
      tail -3; git status --short)
  ⎿  Ran 182 tests in 1.017s

     OK (expected failures=2)
     … +4 lines (ctrl+o to expand)
  ⎿  Updated specs/001-motor-reembolso/tasks.md +1 -1
      383      `test_dt013_nomes_normalizados_e_como_no_arquivo`,
      384      `test_rn010_politica_sem_ampliacao`
      385 
      386 -- [ ] **T-026** — Câmbio: leitura, validação e taxa vigente (§
          -4.4)                                                          
      386 +- [x] **T-026** — Câmbio: leitura, validação e taxa vigente (§
          +4.4)                                                          
      387    - `cambio.py`: `validar` → `Cambio | ProblemaArquivo`, `taxa
           _vigente`
      388      (DT-016) e `em_reais` (DT-003, único arredondamento).
      389    - **Atende:** §4.4 (câmbio), AMB-030 (com o complemento: moe
           da repetida na

⏺ A T-026 está pronta e a suíte está verde.

  Testes criados (tests/test_cambio.py), um por nome do Aceite:
  - test_secao44_cambio_valido: o cambio.json vira o Cambio esperado, com USD e
    EUR, as 12 datas em ordem e a taxa como escrita (5.90).
  - test_secao44_cambio_ilegivel: arquivo inexistente, não JSON, Infinity ou
    raiz que não é objeto dão "arquivo ilegível".
  - test_secao44_cambio_raiz_ou_taxas_invalidas: taxas ausente, nulo ou que não
    é objeto; data cujo valor não é objeto; taxas vazio e data vazia são
    válidos.
  - test_secao44_cambio_data_nao_real: 2026-02-30, 2026-7-13, 20260713,
    2026-07-13T00:00, 13/07/2026 e dígitos fora do ASCII.
  - test_secao44_cambio_moeda_vazia: "", " " e "\t\n".
  - test_secao44_cambio_taxa_zero_negativa_texto_expoente: 0, 0.00, -5.44,
    "5.44", "5,44", true, nulo, 5.44e0 e 544E-2. Taxa com 4 casas é válida,
    porque o §4.4 não limita as casas da taxa.
  - test_secao44_cambio_campos_ignorados: moeda_base, fonte e observacao, mesmo
    com conteúdo estranho.
  - test_secao44_cambio_moeda_repetida_normalizada (D-033): "USD" com usd, " USD
    " e "Usd\t", e "USD" repetido literalmente. A mesma moeda em datas
    diferentes é válida.
  - test_dt016_taxa_da_data_ou_anterior_mais_proxima: data exata, sábado usando
    sexta (5,96), domingo, dia 31 usando o 28. Também cobre arquivo fora da
    ordem de data, com USD e EUR em datas diferentes.
  - test_dt016_antes_da_primeira_taxa_none: USD em 10/07, EUR em 12/07, GBP e R$
    dão None.
  - test_dt016_moeda_normalizada: " eur " no arquivo é achada por EUR, eur e " 
    Eur\n".
  - test_dt003_em_reais_meio_centavo_para_cima: 58,265 → 58,27, 85,554 → 85,55,
    0,005 → 0,01, 0,004 → 0,00 e 1,365 → 1,37. Esses valores reprovam o
    arredondamento "meio para o par" (que daria 58,26 e 1,36), e o resultado sai
    sempre com duas casas.

  Suíte: Ran 182 tests … OK (expected failures=2).

  Arquivos tocados: novos reembolso/cambio.py e tests/test_cambio.py;
  reembolso/mensagens.py ganhou PROBLEMA_NAO_POSITIVO, PROBLEMA_DATA_INVALIDA e
  PROBLEMA_MOEDA_VAZIA; e o [x] da T-026 no tasks.md.

  Escolha de forma: cambio.py tem os próprios _Problema e _objeto, iguais aos de
  politica.py, e não importa de lá. Assim o câmbio não depende da política,
  como no plan §2. São umas 15 linhas repetidas.

  Lacuna parecida com a D-033: a mesma data escrita duas vezes no cambio.json,
  com taxas diferentes. A D-033 cobre só a moeda repetida dentro da mesma data,
  e datas não são normalizadas. Hoje vale a última, sem aviso. Não tratei. Se
  você quiser a mesma resposta (arquivo fora do formato), vira uma D-034 depois
  deste commit.

  git add reembolso/cambio.py reembolso/mensagens.py tests/test_cambio.py 
  specs/001-motor-reembolso/tasks.md && git commit -m "feat(T-026): câmbio lido 
  e validado pela forma do §4.4 — cambio.validar → Cambio | ProblemaArquivo, 
  taxa_vigente (DT-016), em_reais meio para cima (DT-003), moeda repetida 
  (D-033)"

  Posso commitar?

✻ Baked for 1m 41s · done 9:55 AM

※ recap: Estamos implementando as tasks T-024 a T-027 da spec 1.3. T-024 e T-025 estão commitadas, e a T-026 (câmbio) está pronta com a suíte verde, só falta o commit. Preciso do seu ok para commitar a T-026 e seguir para a T-027.

❯ sim                                                                           

⏺ Bash(git add reembolso/cambio.py reembolso/mensagens.py tests/test_cambio.py
      specs/001-motor-reembolso/tasks.md && git commit -q -m "feat(T-026):
      câmbio lido e valid…)
  ⎿  74d3c88 feat(T-026): câmbio lido e validado pela forma do §4.4 — cambi
     o.validar → Cambio | ProblemaArquivo, taxa_vigente (DT-016), em_reais
     meio para cima (DT-003), moeda repetida (D-033)

⏺ A T-026 está commitada (74d3c88).

  Antes da T-027, falta você decidir a lacuna do câmbio: a mesma data escrita
  duas vezes no cambio.json, por exemplo "2026-07-13": {"USD": 5.42} e de novo
  "2026-07-13": {"USD": 5.50}. Hoje o sistema usa a última taxa, sem aviso.

  Pela mesma lógica da D-033, seria arquivo fora do formato (falha de execução).
  A diferença é que a data não passa por normalização, então só conta a
  repetição literal da chave.

  Registro isso como D-034 (spec, plan e tasks, com teste na T-026 e um caso no
  §7) ou deixo como está?

✻ Sautéed for 6s · done 10:39 AM

❯ é arquivo fora do formato tbm. Duplicidade.                                   

⏺ Vou registrar como D-034. A T-026 já está [x] e o Aceite de task concluída não
  se edita, então o teste do arquivo de câmbio e o caso novo do §7 (81) entram
  na T-027, que já trata o caso 80 pela CLI.

⏺ Bash(/usr/bin/python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  Traceback (most recent call last):
       File "<stdin>", line 55, in <module>
       File "<stdin>", line 5, in editar
     … +7 lines (ctrl+o to expand)
  ⎿  Updated specs/001-motor-reembolso/DECISIONS.md +24
      10 
      11  ---
      12 
      13 +## D-034 — Data repetida no câmbio: arquivo fora do formato (AM
         +B-030, complemento) · `2026-12-18`                             
      14 +                                                               
      15 +**Gatilho:** implementação da T-026 (sessão 13): a D-033 cobria
         + a moeda                                                       
      16 +repetida na mesma data, mas não a mesma data escrita duas vezes
         + em `taxas`,                                                   
      17 +cada uma com as suas taxas. O código ficava com a última sem av
         +iso.                                                           
      18 +                                                               
      19 +**O que mudou na spec:** complemento da AMB-030 estendido à dat
         +a repetida no                                                  
      20 +câmbio (de: indefinido → para: arquivo fora do formato, falha d
         +e execução).                                                   
      21 +§4.4: frase de abertura e linha `taxas`. §7: caso 81. Versão 1.
         +4.                                                             
      22 +                                                               
      23 +**Por quê:** é a mesma duplicidade da D-033: duas taxas para o 
         +mesmo dia e                                                    
      24 +moeda, sem como saber qual vale. A data não é normalizada; cont
         +a a repetição                                                  
      25 +da chave como escrita. Alternativas descartadas: vale a última;
         + vale a                                                        
      26 +primeira.                                                      
      27 +                                                               
      28 +**O que isso invalidou:** nada já testado.                     
      29 +                                                               
      30 +**Tasks afetadas:** T-027 (câmbio com data repetida e caso 81 p
         +ela CLI; a                                                     
      31 +T-026 já está concluída).                                      
      32 +                                                               
      33 +**Custo:** 2 arquivos (spec.md, DECISIONS.md).                 
      34 +                                                               
      35 +---                                                            
      36 +                                                               
      37  ## D-033 — Nome repetido depois de normalizado: arquivo fora do
           formato (AMB-030, complemento) · `2026-12-18`
      38 
      39  **Gatilho:** implementação da T-025 (sessão 13): o §4.4 não diz
          ia o que
  ⎿  Updated specs/001-motor-reembolso/spec.md +6 -3
      1  # Spec — Motor de Cálculo de Reembolso
      2 
      3 -**Versão:** 1.3 · **Status:** pronta para planejamento (envelope
        - v4 absorvido) · **Última alteração:** 2026-12-18               
      3 +**Versão:** 1.4 · **Status:** pronta para planejamento (envelope
        + v4 absorvido) · **Última alteração:** 2026-12-18               
      4 
      5  > **Regra de ouro deste arquivo:** ele descreve o QUÊ e o PORQUÊ
         . Nenhuma linha
      6  > aqui pode citar linguagem, biblioteca, classe, função ou estru
         tura de pasta.
     ...
      399  definições do §4.1 (sem expoente; casas contadas como escritas
           ). Nomes que
      400  o sistema compara normalizados (centro de custo e categoria na
            política, moeda
      401  no câmbio) não podem se repetir depois de normalizados no mesm
           o lugar do
      402 -arquivo (AMB-030, complemento).                               
      402 +arquivo, nem uma data do câmbio pode aparecer duas vezes (AMB-
          +030,                                                          
      403 +complemento).                                                 
      404 
      405  **Política** (`exemplos/envelope/politica-v4.json`):
      406 
     ...
      417  | Campo | Válido quando |
      418  |---|---|
      419  | (raiz) | é objeto |
      419 -| `taxas` | é objeto; cada chave é data real AAAA-MM-DD; cada 
          -valor é objeto em que cada chave é texto não vazio (a moeda), 
          -que não se repete na mesma data em maiúsculas e sem espaços na
          -s pontas, e cada valor é número maior que zero |              
      420 +| `taxas` | é objeto; cada chave é data real AAAA-MM-DD, que n
          +ão se repete; cada valor é objeto em que cada chave é texto nã
          +o vazio (a moeda), que não se repete na mesma data em maiúscul
          +as e sem espaços nas pontas, e cada valor é número maior que z
          +ero |                                                         
      421 
      422  ## 5. Regras de negócio
      423 
     ...
      1110  **Decisão (2):** o câmbio é sempre verificado. Um arquivo de
            câmbio inválido é falha mesmo que todas as despesas sejam em
            BRL e nenhuma taxa seja usada.
      1111  **Justificativa:** o sistema não deve terminar com sucesso qu
            ando algo falhou; o problema não está nas despesas do colabor
            ador, e uma saída `entrada_invalida` mandaria corrigir a entr
            ada errada. Um arquivo informado com erro é erro de quem exec
            utou, seja ele usado ou não. Alternativas descartadas: gravar
             `entrada_invalida` com mensagem própria; exigir o câmbio só
            quando alguma despesa não está em BRL.
      1112  **Decisão (complemento — nome repetido depois de normalizado)
            :** centro de custo, categoria e moeda são comparados normali
            zados (RN-014, AMB-013, RN-015). Dois centros de custo da pol
            ítica com o mesmo nome normalizado, duas categorias da mesma
            tabela com o mesmo nome normalizado, ou duas moedas da mesma
            data do câmbio com o mesmo nome normalizado são o mesmo nome
            escrito duas vezes, com valores próprios: o arquivo está fora
             do formato do §4.4 (decisão 1). Exemplo: `"CC-ADM"` e `"cc-a
            dm"` em `centros_custo` → falha de execução.
      1113 +A mesma regra vale para uma data escrita duas vezes em `taxas
           +` do câmbio: duas listas de taxas para o mesmo dia.          
      1114  **Justificativa (complemento):** o sistema não tem como saber
             qual dos dois valores o financeiro quis; escolher um em silê
            ncio aplicaria um limite ou uma taxa que pode estar errado. A
            lternativas descartadas: vale o último do arquivo; vale o pri
            meiro.
      1115  **Regra afetada:** §4, §4.4; AMB-016; AMB-028
      1116 
     ...
      1300  | 78 | Tabela mista | CC-ADM; alimentação R$ 40,00 e hospedag
            em R$ 300,00 em datas diferentes | `"tabela": "CC-ADM"`; alim
            entação `origem_limite` `centro_custo` (limite R$ 45,00); hos
            pedagem `padrao` (R$ 250,00) | RN-014 |
      1301  | 79 | Competência anterior à vigência | competência 2026-06
            (período de junho), política com `vigencia` 2026-07-01 | proc
            essada normalmente com a política informada | §4.4, AMB-040 |
      1302  | 80 | Nome repetido depois de normalizado | política com `"C
            C-ADM"` e `"cc-adm"` em `centros_custo` | erro no terminal pe
            la política; nenhum arquivo; termina com falha | §4.4, AMB-03
            0 |
      1303 +| 81 | Data repetida no câmbio | câmbio com `"2026-07-13"` du
           +as vezes em `taxas`, com taxas diferentes | erro no terminal 
           +pelo câmbio; nenhum arquivo; termina com falha | §4.4, AMB-03
           +0 |                                                          
      1304 
      1305  ## 8. Ordem de aplicação das regras
      1306 
  ⎿  Updated tests/test_rastreabilidade.py +1 -1
      16  # IDs da spec ainda sem teste. Só encolhe: cada task tira os ID
          s que passou a
      17  # testar, no mesmo commit (tasks.md, "Regras deste arquivo").
      18  PENDENTES: List[str] = (
      19 -    ["RN-014", "RN-015"] + ["caso {}".format(n) for n in range(
         -55, 81)]                                                       
      19 +    ["RN-014", "RN-015"] + ["caso {}".format(n) for n in range(
         +55, 82)]                                                       
      20  )
      21 
      22 

⏺ O âncora do plan não era único, e o plan e o tasks não foram gravados. Refaço
  os dois com um âncora específico:

⏺ Bash(/usr/bin/python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  OK (expected failures=2)
      specs/001-motor-reembolso/DECISIONS.md | 24 ++++++++++++++++++++++++
      specs/001-motor-reembolso/plan.md      | 19 ++++++++++++-------
     … +14 lines (ctrl+o to expand)
  ⎿  Updated specs/001-motor-reembolso/plan.md +12 -7
      1  # Plano Técnico — Motor de Cálculo de Reembolso
      2 
      3 -**Versão:** 1.3 · **Baseado na spec:** 1.3 (até D-033)          
      3 +**Versão:** 1.4 · **Baseado na spec:** 1.4 (até D-034)          
      4 
      5  > Aqui mora o COMO. Este arquivo pode e deve falar de linguagem,
          biblioteca e
      6  > arquitetura. O que ele **não** pode é introduzir regra de negó
         cio nova — se
     ...
      19  de política ou de câmbio é problema do arquivo (DT-013, DT-016)
          ; caso 80 em
      20  `test_cli.py`.
      21 
      22 +**Da 1.3 para a 1.4** (D-034): data repetida no câmbio é proble
         +ma do arquivo                                                  
      23 +(DT-016); caso 81 em `test_cli.py`.                            
      24 +                                                               
      25  ---
      26 
      27  ## 1. Stack
     ...
      62 
      63  | Peça | Responsabilidade | Depende de |
      64  |---|---|---|
      62 -| `cli` | lê `calcular --input --output [--politica] [--cambio]
         -`; caminhos padrão (DT-015); política ou câmbio com problema → 
         -mensagem, código 1 (casos 56–58, 80); erro de comando → uso, có
         -digo 2 (caso 54); saída não gravável → mensagem, código 1 (caso
         - 53); caso contrário, código 0 | `leitura`, `politica`, `cambio
         -`, `motor`, `escrita` |                                        
      65 +| `cli` | lê `calcular --input --output [--politica] [--cambio]
         +`; caminhos padrão (DT-015); política ou câmbio com problema → 
         +mensagem, código 1 (casos 56–58, 80, 81); erro de comando → uso
         +, código 2 (caso 54); saída não gravável → mensagem, código 1 (
         +caso 53); caso contrário, código 0 | `leitura`, `politica`, `ca
         +mbio`, `motor`, `escrita` |                                    
      66  | `leitura` | caminho → `ObjetoLido` ou `Ilegivel` (arquivo ine
          xistente, sem leitura, não UTF-8, JSON inválido, raiz não objet
          o). Serve aos três arquivos (DT-014) | `json` |
      67  | `numeros` | **novo.** Regras de número sobre `NumeroLido` com
          uns aos três arquivos: expoente, casas como escritas, quantia `
          Decimal` (AMB-026, §4.4) | — |
      68  | `politica` | **reescrito.** `validar(documento) → Politica \|
           ProblemaArquivo` (§4.4); `tabela_do_colaborador(politica, cent
          ro_custo) → TabelaColaborador` (RN-014, AMB-031, AMB-033, AMB-0
          39) | `numeros`, `mensagens` |
     ...
      107    test_politica.py  test_cambio.py   # §4.4 e DT-013/DT-016 (f
           orma dos arquivos)
      108    test_casos_borda.py     # um teste por caso do §7
      109    test_exemplo.py         # saídas do §4.3 (três arquivos)
      107 -  test_cli.py             # processo real: códigos de término,
          - casos 52–58 e 80                                             
      110 +  test_cli.py             # processo real: códigos de término,
          + casos 52–58, 80 e 81                                         
      111    test_invariantes.py     # §9: completude, limites, determini
           smo
      112    test_rastreabilidade.py # toda RN e todo caso do §7 têm test
           e (DT-011)
      113    fixtures/               # entradas, políticas e câmbios de t
           este em JSON
     ...
      375  `--politica` e `--cambio` opcionais, sem caminho → comando for
           a da interface
      376  (AMB-028, complemento 2); política ou câmbio ausente, ilegível
            ou fora do
      377  formato → falha, sem arquivo, verificados antes da entrada e o
           s dois sempre
      375 -(AMB-030; casos 56–58 e 80).                                  
      378 +(AMB-030; casos 56–58, 80 e 81).                              
      379  **Decisão:** `argparse` com o subcomando `calcular` obrigatóri
           o; `--input`,
      380  `--output` obrigatórios; `--politica` e `--cambio` opcionais,
           cada um com um
      381  valor obrigatório quando aparece (`--politica` sem valor é err
           o do
     … +26 lines (ctrl+o to expand)
  ⎿  Updated specs/001-motor-reembolso/tasks.md +10 -5
      1  # Tasks — Motor de Cálculo de Reembolso
      2 
      3 -**Baseado em:** spec 1.3 (até D-033) · plan 1.3 (Fases 1 a 4 esc
        -ritas sobre a                                                   
      4 -spec 1.1 e o plan 1.1; a Fase 5 leva o código à 1.2, e a D-033 à
        - 1.3)                                                           
      3 +**Baseado em:** spec 1.4 (até D-034) · plan 1.4 (Fases 1 a 4 esc
        +ritas sobre a                                                   
      4 +spec 1.1 e o plan 1.1; a Fase 5 leva o código à 1.2, e as D-033 
        +e D-034 à 1.4)                                                  
      5 
      6  > Cada task é pequena o bastante para virar **um commit**. Se vo
         cê não consegue
      7  > descrever o critério de aceite como "o teste X passa", a task
         está grande demais.
     ...
      404      arquivo com problema e termina com 1 (DT-010); caminhos pa
           drão relativos ao
      405      pacote (DT-015). O motor ainda não recebe a política (T-02
           8).
      406    - **Atende:** §4, AMB-028 (complemento 2), AMB-029, AMB-030;
            plan DT-010,
      407 -    DT-015; D-017, D-018, D-033; casos 54, 55, 56, 57, 58, 80 
      407 +    DT-015; D-017, D-018, D-033, D-034; casos 54, 55, 56, 57, 
          +58, 80, 81.                                                   
      408 +    Também a data repetida no câmbio (§4.4, D-034), que chegou
          + depois da                                                    
      409 +    T-026 concluída                                           
      410    - **Muda:** `test_caso54_comando_fora_da_interface_mostra_us
           o_falha` (D-017):
      411      ganha `--politica` sem caminho, `--cambio` sem caminho e `
           --pol` abreviado.
      412    - **Aceite:** `test_caso54_comando_fora_da_interface_mostra_
           uso_falha`,
     ...
      415      `test_caso57_cambio_invalido_sem_despesa_estrangeira_falha
           `,
      416      `test_caso58_politica_invalida_antes_da_entrada`,
      417      `test_caso80_nome_repetido_normalizado_falha`,
      418 +    `test_caso81_data_repetida_no_cambio_falha`,              
      419 +    `test_secao44_cambio_data_repetida`,                      
      420      `test_dt010_politica_e_cambio_invalidos_mostra_os_dois`,
      421      `test_dt010_politica_e_cambio_informados_aceitos`
      422 
     ...
      584 
      585  Planejada na escrita deste arquivo e conferida ao fechar cada
           fase. Atualizada
      586  para a spec 1.2 na criação da Fase 5 (linhas novas: RN-014, RN
           -015, AMB-029 a
      583 -AMB-040, casos 55 a 79) e para a 1.3 com a D-033 (caso 80). Qu
          -ando uma                                                      
      587 +AMB-040, casos 55 a 79) e para a 1.3 e a 1.4 com as D-033 e D-
          +034 (casos 80 e 81). Quando uma                               
      588  regra tem muitos testes, a coluna Teste lista os principais. A
            lista completa é
      589  o Aceite da task, e `grep -rn "rnNNN\|casoNN" tests/` a encont
           ra.
      590 
     ...
      641  | AMB-027 | T-012 | `test_rn006_x_y_x_id_repetido_e_duplicata`
           , `test_caso51_id_repetido_e_duplicata` |
      642  | AMB-028 | T-002, T-004, T-021, T-027 | `test_caso52_entrada_
           inexistente_grava_ilegivel_sucesso`, `test_caso53_saida_nao_gr
           avavel_falha_sem_arquivo`, `test_caso54_comando_fora_da_interf
           ace_mostra_uso_falha` |
      643  | AMB-029 | T-027, T-034 | `test_caso55_sem_argumentos_le_arqu
           ivos_do_repositorio`, `test_dt010_politica_e_cambio_informados
           _aceitos` |
      640 -| AMB-030 | T-025, T-026, T-027 | `test_caso56_politica_ilegiv
          -el_falha_sem_arquivo`, `test_caso57_cambio_invalido_sem_despes
          -a_estrangeira_falha`, `test_caso58_politica_invalida_antes_da_
          -entrada`, `test_caso80_nome_repetido_normalizado_falha`, `test
          -_secao44_*` |                                                 
      644 +| AMB-030 | T-025, T-026, T-027 | `test_caso56_politica_ilegiv
          +el_falha_sem_arquivo`, `test_caso57_cambio_invalido_sem_despes
          +a_estrangeira_falha`, `test_caso58_politica_invalida_antes_da_
          +entrada`, `test_caso80_nome_repetido_normalizado_falha`, `test
          +_caso81_data_repetida_no_cambio_falha`, `test_secao44_*` |    
     … +7 lines (ctrl+o to expand)

⏺ Registrei a D-034 em todos os documentos. A suíte segue verde (OK (expected 
  failures=2)), e nada foi commitado ainda.

  spec.md (versão 1.4):
  - §4.4, abertura: "…nem uma data do câmbio pode aparecer duas vezes".
  - §4.4, linha taxas: "cada chave é data real AAAA-MM-DD, que não se repete".
  - AMB-030, complemento: "A mesma regra vale para uma data escrita duas vezes
    em taxas do câmbio".
  - §7: caso 81, "câmbio com "2026-07-13" duas vezes, com taxas diferentes →
    erro no terminal pelo câmbio; nenhum arquivo; falha".

  DECISIONS.md: entrada D-034, com gatilho, mudança, porquê (a data não é
  normalizada: conta a repetição como escrita), alternativas descartadas e tasks
  afetadas (T-027).

  tests/test_rastreabilidade.py: "caso 81" entra em PENDENTES, para a suíte
  ficar verde no commit da spec.

  plan.md (1.4):
  - novo parágrafo "Da 1.3 para a 1.4";
  - DT-016: a data repetida, conferida em ObjetoLido.chaves, vira
    ProblemaArquivo;
  - as citações de casos passam a incluir o 81.

  tasks.md (cabeçalho 1.4):
  - T-027: ganha D-034, o caso 81 e a nota "data repetida no câmbio, que chegou
    depois da T-026 concluída".
  - Aceite da T-027: test_caso81_data_repetida_no_cambio_falha e
    test_secao44_cambio_data_repetida.
  - Cobertura: a linha da AMB-030 ganha o teste do caso 81, e entra a linha do
    caso 81.

  git add specs/001-motor-reembolso/spec.md 
  specs/001-motor-reembolso/DECISIONS.md tests/test_rastreabilidade.py && git 
  commit -m "docs(spec): spec 1.4 — data repetida no câmbio é arquivo fora do 
  formato (D-034, AMB-030 complemento, caso 81)"
  git add specs/001-motor-reembolso/plan.md && git commit -m "docs(plan): plan 
  1.4 — data repetida no câmbio é problema do arquivo (DT-016; D-034); caso 81 
  em test_cli"
  git add specs/001-motor-reembolso/tasks.md && git commit -m "docs(tasks): 
  D-034 na T-027 (data repetida no câmbio, caso 81) e na Cobertura"

  Posso fazer os três commits e começar a T-027?

✻ Cogitated for 51s · done 10:41 AM

❯ ok                                                                            

⏺ Bash(git add specs/001-motor-reembolso/spec.md
      specs/001-motor-reembolso/DECISIONS.md tests/test_rastreabilidade.py &&
      git commit -q -m "docs(spec): spec 1.4 — data…)
  ⎿  84be76a docs(tasks): D-034 na T-027 (data repetida no câmbio, caso 81)
      e na Cobertura
     feca23d docs(plan): plan 1.4 — data repetida no câmbio é problema do a
     … +133 lines (ctrl+o to expand)

⏺ Docs commitados (205ee44, feca23d, 84be76a). Começo a T-027 conferindo se a
  entrada de exemplo tem moeda, por causa do caso 57 ("todas as despesas em
  BRL"):

  Listed 1 directory (ctrl+o to expand)

⏺ A entrada de exemplo não tem moeda, então todas as despesas estão em BRL e ela
  serve para o caso 57. Agora os testes da T-027:

⏺ Bash(/usr/bin/python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  22:    "CC-ADM": {
     ERROR: test_secao44_cambio_data_repetida (tests.test_cambio.TestSecao4
     4Cambio)
     … +24 lines (ctrl+o to expand)
  ⎿  Updated tests/apoio.py +11 -3
      2 
      3  import copy
      4  import json
      5 +import os                                                       
      6  import re
      7  import subprocess
      8  import sys
     ...
      161  RAIZ = Path(__file__).resolve().parent.parent
      162 
      163 
      163 -def rodar_cli(*argumentos: str) -> "subprocess.CompletedProces
          -s[str]":                                                      
      164 -    """Roda `python3 -m reembolso <argumentos>` como processo 
          -real (plan §6)."""                                            
      164 +def rodar_cli(                                                
      165 +    *argumentos: str, pasta: Optional[Path] = None,           
      166 +) -> "subprocess.CompletedProcess[str]":                      
      167 +    """Roda `python3 -m reembolso <argumentos>` como processo 
          +real (plan §6).                                               
      168 +                                                              
      169 +    `pasta`: de onde o comando roda (caso 55); o pacote vem do
          + repositório.                                                 
      170 +    """                                                       
      171 +    ambiente = dict(os.environ, PYTHONPATH=str(RAIZ))         
      172      return subprocess.run(
      173          [sys.executable, "-m", "reembolso", *argumentos],
      167 -        cwd=str(RAIZ),                                        
      174 +        cwd=str(pasta or RAIZ),                               
      175 +        env=ambiente,                                         
      176          capture_output=True,
      177          text=True,
      178      )
  ⎿  Updated tests/test_cambio.py +8
      158          # a mesma moeda em datas diferentes não é repetição
      159          self.assertIsInstance(validar(base()), Cambio)
      160 
      161 +    def test_secao44_cambio_data_repetida(self) -> None:      
      162 +        # AMB-030, complemento (D-034): a mesma data duas veze
          +s em `taxas`                                                  
      163 +        texto = ('{"taxas": {"2026-07-13": {"USD": 5.42},'    
      164 +                 ' "2026-07-14": {"USD": 5.44},'              
      165 +                 ' "2026-07-13": {"USD": 5.50}}}')            
      166 +        self.assertEqual(cambio.validar(ler_texto(texto)), pro
          +blema(                                                        
      167 +            "taxas.2026-07-13", mensagens.PROBLEMA_DATA_REPETI
          +DA))                                                          
      168 +                                                              
      169 
      170  class TestDT016TaxaVigente(unittest.TestCase):
      171      def test_dt016_taxa_da_data_ou_anterior_mais_proxima(self)
            -> None:
  ⎿  Updated tests/test_cli.py +133 -1
      1 -"""§4 e AMB-028: a CLI como processo real (casos 52 a 54 do §7).
        -"""                                                             
      1 +"""§4, AMB-028 e AMB-030: a CLI como processo real (casos 52 a 5
        +8, 80 e 81                                                      
      2 +do §7)."""                                                      
      3 
      4  import json
      5 +import subprocess                                               
      6  import tempfile
      7  import unittest
      8  from pathlib import Path
     ...
      10  from tests.apoio import RAIZ, rodar_cli
      11 
      12  EXEMPLO = str(RAIZ / "exemplos" / "despesas-exemplo.json")
      13 +POLITICA_V4 = RAIZ / "exemplos" / "envelope" / "politica-v4.jso
         +n"                                                             
      14 +CAMBIO = RAIZ / "exemplos" / "envelope" / "cambio.json"        
      15 +                                                               
      16 +POLITICA_LIMITE_NEGATIVO = POLITICA_V4.read_text(encoding="utf-
         +8").replace(                                                   
      17 +    '"alimentacao": { "limite": 45.00', '"alimentacao": { "limi
         +te": -45.00')                                                  
      18 
      19 
      20  class TestCli(unittest.TestCase):
     ...
      25      def tearDown(self) -> None:
      26          self._pasta.cleanup()
      27 
      28 +    def arquivo(self, nome: str, texto: str) -> str:           
      29 +        caminho = self.pasta / nome                            
      30 +        caminho.write_text(texto, encoding="utf-8")            
      31 +        return str(caminho)                                    
      32 +                                                               
      33 +    def assert_falha_sem_saida(                                
      34 +        self, processo: "subprocess.CompletedProcess[str]", sai
         +da: Path,                                                      
      35 +        *caminhos: str,                                        
      36 +    ) -> None:                                                 
      37 +        """AMB-030: erro no terminal com o arquivo, nada gravad
         +o, código 1                                                    
      38 +        (DT-010, DT-014: o texto exato do problema é do plano).
         +"""                                                            
      39 +        self.assertEqual(processo.returncode, 1, processo.stder
         +r)                                                             
      40 +        for caminho in caminhos:                               
      41 +            self.assertIn(caminho, processo.stderr)            
      42 +        self.assertNotIn("Traceback", processo.stderr)         
      43 +        self.assertFalse(saida.exists())                       
      44 +                                                               
     … +123 lines (ctrl+o to expand)

⏺ Os testes dependentes da implementação estão falhando, mas o caso 55 e os
  novos itens do caso 54 já passam por um motivo errado, pois a CLI ainda não lê
  arquivo e rejeita --politica. Agora vou cuidar da CLI e da data repetida no
  câmbio. · summary

⏺ Bash(/usr/bin/python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  Ran 26 tests in 1.218s
     OK
  ⎿  Updated reembolso/cambio.py +6 -2
      65  def _validar(documento: ObjetoLido) -> Cambio:
      66      taxas: Dict[str, List[Tuple[date, NumeroLido]]] = {}
      67      por_data = _objeto(documento.get("taxas"), "taxas")
      68 -    for chave_data, moedas in por_data.items():                
      68 +    datas_vistas = set()                                       
      69 +    for chave_data in por_data.chaves:                         
      70          lugar = "taxas." + chave_data
      71          data = data_real(chave_data)  # DT-009
      72          if data is None:
      73              raise _Problema(lugar, mensagens.PROBLEMA_DATA_INVA
          LIDA)
      73 -        objeto = _objeto(moedas, lugar)                        
      74 +        if chave_data in datas_vistas:  # AMB-030, complemento 
         +(D-034)                                                        
      75 +            raise _Problema(lugar, mensagens.PROBLEMA_DATA_REPE
         +TIDA)                                                          
      76 +        datas_vistas.add(chave_data)                           
      77 +        objeto = _objeto(por_data[chave_data], lugar)          
      78          vistas = set()
      79          for moeda in objeto.chaves:
      80              if not texto_nao_vazio(moeda):  # AMB-021
  ⎿  Updated reembolso/cli.py +37 -6
       1 -"""Linha de comando `calcular --input --output` (spec §4, AMB-0
         -28; plan                                                       
       2 -DT-010)."""                                                    
       1 +"""Linha de comando `calcular --input --output [--politica] [--
         +cambio]`                                                       
       2 +(spec §4, AMB-028, AMB-029, AMB-030; plan DT-010, DT-015)."""  
       3 
       4  import argparse
       5  import sys
       6 +from pathlib import Path                                       
       7  from typing import List, Optional
       8 
       8 -from reembolso import escrita, leitura, mensagens, motor       
       9 +from reembolso import cambio, escrita, leitura, mensagens, moto
         +r, politica                                                    
      10 +from reembolso.modelo import ProblemaArquivo                   
      11 
      10 -SUCESSO = 0            # saída gravada, inclusive entrada_inval
         -ida (AMB-028, 3)                                               
      11 -SAIDA_NAO_GRAVADA = 1  # AMB-028, decisão 2 (caso 53)          
      12 +SUCESSO = 0      # saída gravada, inclusive entrada_invalida (A
         +MB-028, 3)                                                     
      13 +FALHA = 1        # sem saída: não gravável (caso 53); política 
         +ou câmbio                                                      
      14 +                 # inválido (AMB-030, casos 56–58, 80, 81)     
      15  # 2: comando fora da interface, término padrão do argparse (cas
          o 54)
      16 
      17 +# DT-015: do repositório do sistema, qualquer que seja a pasta 
         +atual (AMB-029)                                                
      18 +RAIZ = Path(__file__).resolve().parent.parent                  
      19 +POLITICA_PADRAO = RAIZ / "exemplos" / "envelope" / "politica-v4
         +.json"                                                         
      20 +CAMBIO_PADRAO = RAIZ / "exemplos" / "envelope" / "cambio.json" 
      21 +                                                               
      22 
      23  def _parser() -> argparse.ArgumentParser:
      24      """Só a interface do §4: sem --help, sem abreviação (DT-010
          )."""
     ...
      29          "calcular", add_help=False, allow_abbrev=False)
      30      calcular.add_argument("--input", required=True)
      31      calcular.add_argument("--output", required=True)
      32 +    calcular.add_argument("--politica", default=str(POLITICA_PA
         +DRAO))                                                         
      33 +    calcular.add_argument("--cambio", default=str(CAMBIO_PADRAO
         +))                                                             
      34      return parser
      35 
      36 
      37 +def _problemas(caminho_politica: str, caminho_cambio: str) -> L
         +ist[str]:                                                      
      38 +    """§8, passo 0 (AMB-030): os dois arquivos, sempre; uma lin
         +ha por                                                         
      39 +    arquivo com problema."""                                   
     … +29 lines (ctrl+o to expand)
  ⎿  Updated reembolso/mensagens.py +6
      67  # terminal" sem fixar o texto.
      68  SAIDA_NAO_GRAVAVEL = "erro: não foi possível gravar a saída em 
          {caminho}: {motivo}"
      69 
      70 +# §4, AMB-030: política ou câmbio com problema; uma linha por a
         +rquivo, com o                                                  
      71 +# caminho e o ProblemaArquivo (plan DT-010, DT-014).           
      72 +POLITICA_INVALIDA = "erro: arquivo de política {caminho}: {prob
         +lema}"                                                         
      73 +CAMBIO_INVALIDO = "erro: arquivo de câmbio {caminho}: {problema
         +}"                                                             
      74 +                                                               
      75  # §4.4, AMB-030: problema no arquivo de política ou de câmbio. 
          A spec pede
      76  # mensagem "que identifica o arquivo e o problema" sem fixar o 
          texto (plan
      77  # DT-014). {lugar}: caminho no arquivo, nomes como no arquivo
     ...
      90  PROBLEMA_NAO_POSITIVO = "número não é maior que zero"
      91  PROBLEMA_DATA_INVALIDA = "não é data real AAAA-MM-DD"
      92  PROBLEMA_MOEDA_VAZIA = "moeda com nome vazio"
      93 +PROBLEMA_DATA_REPETIDA = "data repetida"  # AMB-030, complement
         +o (D-034)                                                      

⏺ Testes da CLI e do câmbio verdes. Agora vejo a saída real no terminal, tiro os
  casos testados de PENDENTES, marco o [x] e rodo a suíte inteira:

⏺ Bash(S=/private/tmp/claude-501/-Users-geanbrandao-IdeaProjects-sdd-desafio/8b5
      5855e-f2c9-4c1a-a561-1c7492fcd6e2/scratchpad; echo '[]' > $S/c.json;
      /usr/bin/python3 -…)
  ⎿  erro: arquivo de política /private/tmp/claude-501/-Users-geanbrandao-I
     deaProjects-sdd-desafio/8b55855e-f2c9-4c1a-a561-1c7492fcd6e2/scratchpa
     d/nao-existe.json: arquivo ilegível
     … +18 lines (ctrl+o to expand)
  ⎿  Updated specs/001-motor-reembolso/tasks.md +1 -1
      399      `test_dt016_antes_da_primeira_taxa_none`, `test_dt016_moed
           a_normalizada`,
      400      `test_dt003_em_reais_meio_centavo_para_cima`
      401 
      402 -- [ ] **T-027** — CLI: `--politica`, `--cambio`, caminhos padr
          -ão e falha de execução                                        
      402 +- [x] **T-027** — CLI: `--politica`, `--cambio`, caminhos padr
          +ão e falha de execução                                        
      403    - A `cli` lê e valida os dois arquivos antes da entrada, mos
           tra uma linha por
      404      arquivo com problema e termina com 1 (DT-010); caminhos pa
           drão relativos ao
      405      pacote (DT-015). O motor ainda não recebe a política (T-02
           8).
  ⎿  Updated tests/test_rastreabilidade.py +1 -1
      16  # IDs da spec ainda sem teste. Só encolhe: cada task tira os ID
          s que passou a
      17  # testar, no mesmo commit (tasks.md, "Regras deste arquivo").
      18  PENDENTES: List[str] = (
      19 -    ["RN-014", "RN-015"] + ["caso {}".format(n) for n in range(
         -55, 82)]                                                       
      19 +    ["RN-014", "RN-015"] + ["caso {}".format(n) for n in range(
         +59, 80)]                                                       
      20  )
      21 
      22 

⏺ A T-027 está pronta e a suíte está verde.

  Testes criados:
  - test_caso55_sem_argumentos_le_arquivos_do_repositorio: roda de uma pasta
    fora do repositório que tem exemplos/envelope/politica-v4.json e cambio.json
    inválidos. O resultado é código 0 e saída processado, o que prova que os
    padrões vêm do repositório, não da pasta atual.
  - test_caso56_politica_ilegivel_falha_sem_arquivo: --politica inexistente e
    --politica que não é JSON.
  - test_caso57_cambio_invalido_sem_despesa_estrangeira_falha: câmbio sem taxas,
    com a entrada de exemplo, que está toda em BRL.
  - test_caso58_politica_invalida_antes_da_entrada: limite negativo e entrada
    sem colaborador. Só a política aparece no erro.
  - test_caso80_nome_repetido_normalizado_falha: "cc-adm" e "CC-ADM" na
    política.
  - test_caso81_data_repetida_no_cambio_falha: "2026-07-13" duas vezes no
    câmbio.
  - test_secao44_cambio_data_repetida (test_cambio.py): a mesma data duas vezes
    vira taxas.2026-07-13: data repetida.
  - test_dt010_politica_e_cambio_invalidos_mostra_os_dois: duas linhas no
    terminal, política primeiro, cada uma com o seu caminho.
  - test_dt010_politica_e_cambio_informados_aceitos: os dois argumentos, em
    qualquer ordem, ou só um deles, dão código 0 e a saída gravada.

  Nos casos de falha, os testes conferem código 1, o caminho do arquivo no
  terminal, a ausência de Traceback e nenhum arquivo de saída. É o que o DT-014
  pede: o texto exato do problema é escolha do plano.

  Teste mudado (test_caso54_comando_fora_da_interface_mostra_uso_falha, item
  Muda): ganhou --politica sem caminho, --cambio sem caminho e --pol abreviado.
  Antes desta task esses itens já passavam, mas só porque a CLI ainda não
  conhecia --politica. Agora falham pelo motivo certo, com o mesmo código 2 e a
  forma de uso.

  Saída real no terminal, com política inexistente e câmbio []:

  erro: arquivo de política …/nao-existe.json: arquivo ilegível
  erro: arquivo de câmbio …/c.json: arquivo ilegível
  código 1   (nenhum arquivo de saída)

  Suíte: Ran 191 tests … OK (expected failures=2). Os casos 55–58, 80 e 81
  saíram de PENDENTES, que agora tem RN-014, RN-015 e os casos 59 a 79.

  Arquivos tocados:
  - reembolso/cli.py: --politica e --cambio, caminhos padrão pela pasta do
    pacote (DT-015) e os dois arquivos verificados antes da entrada. O código 1
    passou a se chamar FALHA, e o motor ainda não recebe a política (isso entra
    na T-028).
  - reembolso/cambio.py: data repetida (D-034).
  - reembolso/mensagens.py: POLITICA_INVALIDA, CAMBIO_INVALIDO e
    PROBLEMA_DATA_REPETIDA.
  - testes: tests/apoio.py (rodar_cli ganha pasta= e PYTHONPATH apontando para o
    repositório), tests/test_cli.py, tests/test_cambio.py e
    tests/test_rastreabilidade.py.
  - o [x] da T-027 no tasks.md.

  git add reembolso/cli.py reembolso/cambio.py reembolso/mensagens.py 
  tests/apoio.py tests/test_cli.py tests/test_cambio.py 
  tests/test_rastreabilidade.py specs/001-motor-reembolso/tasks.md && git commit
  -m "feat(T-027): CLI com --politica e --cambio, caminhos padrão do 
  repositório e falha de execução por arquivo inválido (casos 54–58, 80, 81; 
  D-034)"

  Posso commitar? Depois vem o docs(tasks) com os hashes da T-024 a T-027.

✻ Crunched for 1m 34s · done 10:44 AM

❯ pode                                                                          

⏺ Bash(git add reembolso/cli.py reembolso/cambio.py reembolso/mensagens.py
      tests/apoio.py tests/test_cli.py tests/test_cambio.py
      tests/test_rastreabilidade.py specs/00…)
  ⎿  d836ce4 feat(T-027): CLI com --politica e --cambio, caminhos padrão do
      repositório e falha de execução por arquivo inválido (casos 54–58, 80
     , 81; D-034)
     … +11 lines (ctrl+o to expand)

⏺ A T-027 está commitada (d836ce4). Agora preencho os hashes no tasks.md:
⏺ Bash(/usr/bin/python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  diff --git a/specs/001-motor-reembolso/tasks.md b/specs/001-motor-reem
     bolso/tasks.md
     index 253e2a2..ea924b0 100644
     … +34 lines (ctrl+o to expand)
  ⎿  Updated specs/001-motor-reembolso/tasks.md +4
      357      IDs novos em `PENDENTES`), `test_dt011_substituicao_aponta
           _teste_existente`,
      358      `test_secao7_entrada_base_fora_da_politica`; suíte verde c
           om 2
      359      *expected failures*
      360 +  - **Commit:** `e11f34d`                                     
      361 
      362  - [x] **T-025** — Política: leitura e validação do arquivo (§4
           .4)
      363    - `numeros.py` (regras de número de `recusa_individual` extr
           aídas, sem mudar
     ...
      383      `test_secao44_politica_nome_repetido_normalizado`,
      384      `test_dt013_nomes_normalizados_e_como_no_arquivo`,
      385      `test_rn010_politica_sem_ampliacao`
      386 +  - **Commit:** `5063796`                                     
      387 
      388  - [x] **T-026** — Câmbio: leitura, validação e taxa vigente (§
           4.4)
      389    - `cambio.py`: `validar` → `Cambio | ProblemaArquivo`, `taxa
           _vigente`
     ...
      400      `test_dt016_taxa_da_data_ou_anterior_mais_proxima`,
      401      `test_dt016_antes_da_primeira_taxa_none`, `test_dt016_moed
           a_normalizada`,
      402      `test_dt003_em_reais_meio_centavo_para_cima`
      403 +  - **Commit:** `74d3c88`                                     
      404 
      405  - [x] **T-027** — CLI: `--politica`, `--cambio`, caminhos padr
           ão e falha de execução
      406    - A `cli` lê e valida os dois arquivos antes da entrada, mos
           tra uma linha por
     ...
      422      `test_secao44_cambio_data_repetida`,
      423      `test_dt010_politica_e_cambio_invalidos_mostra_os_dois`,
      424      `test_dt010_politica_e_cambio_informados_aceitos`
      425 +  - **Commit:** `d836ce4`                                     
      426 
      427  - [ ] **T-028** — RN-014: tabela do colaborador; limites, limi
           ar e ordem da política; `tabela` e `origem_limite`
      428    - `politica.tabela_do_colaborador`; `motor.processar(documen
           to, politica)`

⏺ O commit docs(tasks) estava no seu pedido inicial, então faço agora:

⏺ Bash(git add specs/001-motor-reembolso/tasks.md && git commit -q -m
      "docs(tasks): hashes dos commits das tasks T-024 a T-027" && git log
      --oneline a06e981..HEAD && g…)
  ⎿  3ae6424 docs(tasks): hashes dos commits das tasks T-024 a T-027
     d836ce4 feat(T-027): CLI com --politica e --cambio, caminhos padrão do
      repositório e falha de execução por arquivo inválido (casos 54–58, 80
     … +19 lines (ctrl+o to expand)

⏺ As tasks T-024 a T-027 estão concluídas e commitadas. A suíte está verde (Ran 
  191 tests … OK (expected failures=2)) e o working tree está limpo.

  Commits da sessão:

  ┌────────────────────┬────────────────────────────────────────────────────┐
  │       Commit       │                       O quê                        │
  ├────────────────────┼────────────────────────────────────────────────────┤
  │ e11f34d            │ T-024: suíte preparada para a spec 1.2             │
  ├────────────────────┼────────────────────────────────────────────────────┤
  │ 71de190, d61e264,  │ D-033 (nome repetido depois de normalizado) na     │
  │ 0ec67c2            │ spec 1.3, no plan e nas tasks                      │
  ├────────────────────┼────────────────────────────────────────────────────┤
  │ 5063796            │ T-025: política lida e validada                    │
  ├────────────────────┼────────────────────────────────────────────────────┤
  │ 74d3c88            │ T-026: câmbio, taxa vigente e conversão para reais │
  ├────────────────────┼────────────────────────────────────────────────────┤
  │ 205ee44, feca23d,  │ D-034 (data repetida no câmbio) na spec 1.4, no    │
  │ 84be76a            │ plan e nas tasks                                   │
  ├────────────────────┼────────────────────────────────────────────────────┤
  │ d836ce4            │ T-027: CLI com --politica e --cambio               │
  ├────────────────────┼────────────────────────────────────────────────────┤
  │ 3ae6424            │ docs(tasks): hashes da T-024 a T-027               │
  └────────────────────┴────────────────────────────────────────────────────┘

  Fora do previsto nas tasks:
  - Duas lacunas da spec viraram decisão sua e foram registradas antes do
    código: D-033 (caso 80) e D-034 (caso 81).
  - O ObjetoLido passou a guardar chaves, a lista de chaves com as repetidas.
    Sem isso, a repetição literal de um nome no arquivo não era detectável.

  Para a T-028:
  - PENDENTES ainda tem RN-014, RN-015 e os casos 59 a 79.
  - Os dois expectedFailure seguem previstos:
    test_rn012_exemplo_total_238_10_e_completude até a T-029 e
    test_exemplo_saida_igual_secao_4_3 até a T-032.

  Para fechar a sessão:
  1. /export docs/sessions/13-impl-envelope-arquivos-cli.md
  2. Logo depois, o commit:

  git add docs/sessions/13-impl-envelope-arquivos-cli.md && git commit -m 
  "docs(sessions): exporta sessão 13 — T-024 a T-027 (suíte 1.2, política, 
  câmbio, CLI) e D-033/D-034"

✻ Sautéed for 21s · done 10:47 AM