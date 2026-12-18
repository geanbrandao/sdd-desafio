▗ ▗   ▖ ▖  Claude Code v2.1.326
           Opus 5.5 · Claude Pro
 ▘▘   ▝▝   ~/IdeaProjects/sdd-desafio


❯ /clear                                                                        

❯  Leia CLAUDE.md, specs/001-motor-reembolso/tasks.md e plan.md, e as seções da 
  spec                                                                          
    citadas em "Atende" das tasks T-028 a T-031. Não leia docs/sessions/ nem    
    docs/ORQUESTRACAO.md.                                                       
                                                                                
    Objetivo: implementar as tasks T-028 a T-031, uma por vez, na ordem.        
                                                                                
    Para cada task:                                                             
  1. Escreva primeiro os testes do "Aceite", com os nomes exatos, a partir da   
  spec                                                                          
     (os números do Aceite das RN e do §7), não a partir do código. Aplique os  
  itens                                                                         
     "Muda" e "Substitui" da task.                                              
  2. Implemente o mínimo para passar. Tire os IDs da task de PENDENTES e o      
     expectedFailure que a task indicar.                                        
  3. Rode /usr/bin/python3 -m unittest. A suíte inteira precisa estar verde (as 
     expected failures previstas no tasks.md são permitidas).                   
  4. Pare e me mostre: testes criados ou mudados, resultado da suíte e arquivos 
     tocados. Só commite com meu ok, com o prefixo que o tasks.md indica para a 
     task, junto com o [x] dela.                                                
                                                                                
    Comparação obrigatória na T-028 (é quando o código passa a ler a tabela do  
    colaborador): antes do commit, rode a suíte no commit anterior e na T-028 e 
  me                                                                            
    mostre, teste a teste, os que mudaram de resultado. Para cada teste antigo  
  que                                                                           
    mudou, diga se a mudança está prevista em algum item "Muda" ou "Substitui"  
  da                                                                            
    task. Mudança não prevista: pare, porque a política padrão não está         
    reproduzindo a v3 nesse ponto.                                              
                                                                                
    Se um teste do Aceite contradiz a spec, se a spec não basta para decidir um 
    comportamento ou se o plan não funciona como descrito, pare e me diga antes 
  de                                                                            
    escolher. Regra nova é bug de spec e vai para o DECISIONS.md primeiro.      
                                                                                
    No fim: um commit docs(tasks) preenchendo os hashes das tasks da sessão. Me 
  lembre                                                                        
    do /export docs/sessions/14-impl-envelope-regras.md e do commit             
  docs(sessions).                                                               

⏺ Bash(cat CLAUDE.md | head -5 && wc -l specs/001-motor-reembolso/*.md && ls
      reembolso tests && git log --oneline | head -3)
  ⎿  # CLAUDE.md

     > Este arquivo é lido pelo Claude Code no início de toda sessão. É ond
     … +56 lines (ctrl+o to expand)

  Read 3 files · 1 failed (ctrl+o to expand)

⏺ Lendo o resto da spec (AMB-011 em diante, §7 e §8) antes de começar a T-028.

  Read 1 file (ctrl+o to expand)

⏺ Agora o código atual.

⏺ Bash(for f in reembolso/politica.py reembolso/motor.py reembolso/calculo.py
      reembolso/resultado.py reembolso/recusa_individual.py reembolso/modelo.py
      reembolso/escri…)
  ⎿  === reembolso/politica.py
          1  """Política: forma do arquivo (§4.4) e estrutura imutável
     (plan
     §3, §4,
     … +702 lines (ctrl+o to expand)

  Read 1 file, listed 2 directories (ctrl+o to expand)

⏺ Bash(cat -n tests/test_escrita.py tests/test_rn004_categoria.py
      tests/test_rn008_nota_fiscal.py tests/test_rn009_limite_diario.py && sed
      -n 1,105p tests/test_rastrea…)
  ⎿       1  """DT-007 — Escrita da saída processada: números exatos,
     chaves
     na ordem do
          2  §4.3, UTF-8 (AMB-023, AMB-026)."""
     … +394 lines (ctrl+o to expand)

⏺ Bash(grep -n -A7 '"d-014"\|"d-010"\|"d-013"' exemplos/despesas-exemplo.json;
      cat -n reembolso/numeros.py | head -20; grep -n "def \|^[A-Z_]* ="
      reembolso/leitura.py…)
  ⎿  95:      "id": "d-010",
     96-      "data": "2026-07-14",
     97-      "categoria": "hospedagem",
     … +138 lines (ctrl+o to expand)

⏺ Já li tudo o que precisava. Antes de mudar qualquer coisa, gravo o resultado
  da suíte no commit atual para fazer a comparação da T-028.

⏺ Bash(S=/private/tmp/claude-501/-Users-geanbrandao-IdeaProjects-sdd-desafio/95b
      25408-7d07-43fc-a755-4805946247fa/scratchpad && git rev-parse --short HEAD
      && /usr/bin/…)
  ⎿  c07f970
     ----------------------------------------------------------------------
     Ran 191 tests in 1.842s
     … +2 lines (ctrl+o to expand)

⏺ Bash(sed -n 1,40p tests/test_casos_borda.py && grep -n "def
      test_caso5\|^class\|^if __name__" tests/test_casos_borda.py && cat
      ~/.claude/projects/-Users-geanbrandao-…)
  ⎿  """§7 da spec — um teste por caso de borda (casos 1 a 51)."""

     import unittest
     … +102 lines (ctrl+o to expand)

⏺ Começo a T-028 pelo apoio de teste e pelos testes do Aceite.

⏺ Bash(python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  16:from reembolso.cli import POLITICA_PADRAO
     30:    lida = politica.validar(ler_arquivo(str(POLITICA_PADRAO)))
     35:POLITICA = _politica_padrao()
     … +12 lines (ctrl+o to expand)
  ⎿  Updated tests/apoio.py +47 -13
      12  from pathlib import Path
      13  from typing import Any, Dict, List, Optional, Tuple, Union
      14 
      15 -from reembolso import escrita, motor, recusa_individual, valida
         -cao_entrada                                                    
      16 -from reembolso.leitura import Ilegivel, ObjetoLido, ler_texto  
      15 +from reembolso import escrita, motor, politica, recusa_individu
         +al, validacao_entrada                                          
      16 +from reembolso.cli import POLITICA_PADRAO                      
      17 +from reembolso.leitura import Ilegivel, ObjetoLido, ler_arquivo
         +, ler_texto                                                    
      18  from reembolso.modelo import (
      19      AvaliacaoDespesa,
      20      EntradaInvalida,
     ...
      24  )
      25 
      26 
      26 -def processar_texto(texto: str) -> Union[EntradaInvalida, Proce
         -ssado]:                                                        
      27 -    """Lê o texto como o arquivo seria lido e chama o motor, se
         -m disco."""                                                    
      28 -    return motor.processar(ler_texto(texto))                   
      27 +def _politica_padrao() -> politica.Politica:                   
      28 +    """Política padrão, lida uma vez para os testes de regra (p
         +lan DT-005,                                                    
      29 +    DT-015; §7, cabeçalho)."""                                 
      30 +    lida = politica.validar(ler_arquivo(str(POLITICA_PADRAO))) 
      31 +    assert isinstance(lida, politica.Politica), lida           
      32 +    return lida                                                
      33 +                                                               
      34 +                                                               
      35 +POLITICA = _politica_padrao()                                  
      36 +                                                               
      37 +                                                               
      38 +def processar_texto(                                           
      39 +    texto: str, politica_usada: Optional[politica.Politica] = N
         +one,                                                           
      40 +) -> Union[EntradaInvalida, Processado]:                       
      41 +    """Lê o texto como o arquivo seria lido e chama o motor, se
         +m disco.                                                       
      42 +                                                               
      43 +    `politica_usada`: política montada em texto quando o Aceite
         + pede outra;                                                   
      44 +    sem ela, a padrão.                                         
      45 +    """                                                        
      46 +    return motor.processar(ler_texto(texto), politica_usada or 
         +POLITICA)                                                      
      47 
      48 
      49  # Entrada válida pela RN-001 (formato do §4.1), base para os te
          stes mudarem um
     … +63 lines (ctrl+o to expand)

⏺ Write(tests/test_rn014_tabela_colaborador.py)
  ⎿  Wrote 115 lines to tests/test_rn014_tabela_colaborador.py
       1 """RN-014 — Tabela de limites do colaborador (AMB-031, AMB-033, 
         AMB-039),
       2 com `exemplos/envelope/politica-v4.json`."""
       3 
       4 import unittest
       5 from decimal import Decimal
       6 from typing import Any, Dict
       7 
       8 from reembolso.modelo import Processado
       9 from tests.apoio import (
     … +106 lines (ctrl+o to expand)

⏺ Bash(python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  Updated tests/test_rn004_categoria.py -10
       1  """RN-004 — Categoria reconhecida (AMB-013, AMB-021)."""
       2 
       3  import unittest
       4 -from decimal import Decimal                                    
       4 
       5  from reembolso.modelo import AvaliacaoDespesa, Motivo
       6  from tests.apoio import (
       7      avaliar_entrada,
       8      despesa,
       9      entrada_com_despesas,
      11 -    numero,                                                    
      10      processar_entrada,
      13 -    situacoes,                                                 
      11  )
      12 
      13 
     ...
      54              [AvaliacaoDespesa(5, "d-005", [nao_reconhecida("cow
          orking")])],
      55          )
      56 
      60 -    def test_rn004_d014_maiusculas_grupo_alimentacao_60(self) -
         -> None:                                                        
      61 -        self.assertEqual(                                      
      62 -            situacoes(despesa(14, data="2026-07-31", categoria=
         -"ALIMENTACAO",                                                 
      63 -                              valor=numero("61.00"))),         
      64 -            {("2026-07-31", "alimentacao"): ("parcial", Decimal
         -("60.00"))},                                                   
      65 -        )                                                      
      66 -                                                               
      57 
      58  if __name__ == "__main__":
      59      unittest.main()
  ⎿  Updated tests/test_rn008_nota_fiscal.py +52 -7
       1 -"""RN-008 — Nota fiscal obrigatória na data (AMB-004, AMB-005, 
         -AMB-006)."""                                                   
       1 +"""RN-008 — Nota fiscal obrigatória na data (AMB-004, AMB-005, 
         +AMB-006),                                                      
       2 +com o limiar do arquivo de política."""                        
       3 
       4  import unittest
       5  from decimal import Decimal
       6 
       6 -from tests.apoio import despesa, grupos, ids, numero, situacoes
       7 +from tests.apoio import (                                      
       8 +    RAIZ,                                                      
       9 +    despesa,                                                   
      10 +    entrada_com_despesas,                                      
      11 +    grupos,                                                    
      12 +    ids,                                                       
      13 +    numero,                                                    
      14 +    politica_de,                                               
      15 +    processar_entrada,                                         
      16 +    situacoes,                                                 
      17 +)                                                              
      18 +                                                               
      19 +POLITICA_V4 = RAIZ / "exemplos" / "envelope" / "politica-v4.jso
         +n"                                                             
      20 
      21 
      22  class TestRN008NotaFiscal(unittest.TestCase):
     ...
       59              },
       60          )
       61 
       49 -    def test_rn008_d013_hospedagem_sem_nota_recusado(self) -> 
          -None:                                                         
       62 +    def test_rn008_hospedagem_690_sem_nota_recusado(self) -> N
          +one:                                                          
       63          grupo = grupos(
       51 -            despesa(13, data="2026-07-22", categoria="hospedag
          -em",                                                          
       64 +            despesa(1, data="2026-07-22", categoria="hospedage
          +m",                                                           
       65                      valor=numero("690.00"), tem_nota_fiscal=Fa
           lse),
       66          )[("2026-07-22", "hospedagem")]
       54 -        self.assertEqual(ids(grupo), ["d-013"])               
       67 +        self.assertEqual(ids(grupo), ["d-001"])               
       68          self.assertEqual(grupo.situacao, "recusado")
       69          self.assertEqual(grupo.valor_reembolsavel, Decimal("0.
           00"))
       70 
       58 -    def test_rn008_0307_nota_exigida_e_presente_reembolsa_60(s
          -elf) -> None:                                                 
     … +43 lines (ctrl+o to expand)
  ⎿  Updated tests/test_rn009_limite_diario.py +20 -3
      1 -"""RN-009 — Limite diário por data e categoria (AMB-001, AMB-002
        -, AMB-007)."""                                                  
      1 +"""RN-009 — Limite diário por data e categoria (AMB-001, AMB-002
        +, AMB-007),                                                     
      2 +com o limite da tabela do colaborador (RN-014)."""              
      3 
      4  import unittest
      5  from decimal import Decimal
     ...
      21              {("2026-07-03", "alimentacao"): ("integral", Decima
          l("60.00"))},
      22          )
      23 
      23 -    def test_rn009_d010_hospedagem_480_parcial_250(self) -> Non
         -e:                                                             
      24 +    def test_rn009_hospedagem_480_parcial_250(self) -> None:   
      25          self.assertEqual(
      26              situacoes(despesa(
      26 -                10, data="2026-07-14", categoria="hospedagem", 
      27 +                1, data="2026-07-14", categoria="hospedagem",  
      28                  descricao="Hotel Rio - 2 diarias", valor=numero
          ("480.00"))),
      29              {("2026-07-14", "hospedagem"): ("parcial", Decimal(
          "250.00"))},
      30          )
      31 
      32 +    def test_rn009_d014_eng_plataforma_integral_61(self) -> Non
         +e:                                                             
      33 +        self.assertEqual(                                      
      34 +            situacoes(despesa(14, data="2026-07-31", categoria=
         +"ALIMENTACAO",                                                 
      35 +                              valor=numero("61.00")),          
      36 +                      centro_custo="CC-ENG-PLATAFORMA"),       
      37 +            {("2026-07-31", "alimentacao"): ("integral", Decima
         +l("61.00"))},                                                  
      38 +        )                                                      
      39 +                                                               
      40 +    def test_rn009_representacao_cc_comercial_parcial_300(self)
         + -> None:                                                      
      41 +        self.assertEqual(                                      
      42 +            situacoes(despesa(1, categoria="representacao",    
      43 +                              valor=numero("340.00")),         
      44 +                      centro_custo="CC-COMERCIAL"),            
      45 +            {("2026-07-03", "representacao"): ("parcial", Decim
         +al("300.00"))},                                                
      46 +        )                                                      
      47 +                                                               
      48      def test_rn009_duas_hospedagens_mesma_data_um_grupo(self) -
          > None:
      49          g = grupos(
      50              despesa(1, categoria="hospedagem", valor=numero("20
          0.00")),

⏺ Bash(python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  Updated tests/test_escrita.py +6 -3
      55          saida = lido(conteudo)
      56          self.assertEqual(
      57              list(saida),
      58 -            ["status", "colaborador", "periodo", "total_reembol
         -savel",                                                        
      59 -             "grupos", "despesas_recusadas"],                  
      58 +            ["status", "colaborador", "periodo", "tabela",     
      59 +             "total_reembolsavel", "grupos", "despesas_recusada
         +s"],                                                           
      60          )
      61          self.assertEqual(saida["status"], "processado")
      62 +        self.assertEqual(saida["tabela"], "padrao")            
      63          self.assertEqual(list(saida["colaborador"]),
      64                           ["id", "nome", "centro_custo"])
      65          self.assertEqual(list(saida["periodo"]),
     ...
      68          self.assertEqual(
      69              list(grupo),
      70              ["data", "categoria", "despesas", "valor_informado"
          , "limite",
      70 -             "valor_reembolsavel", "situacao", "justificativa"]
         -,                                                              
      71 +             "origem_limite", "valor_reembolsavel", "situacao",
      72 +             "justificativa"],                                 
      73          )
      74 +        self.assertEqual(grupo["origem_limite"], "padrao")     
      75          [recusada] = saida["despesas_recusadas"]
      76          self.assertEqual(list(recusada), ["posicao", "id", "mot
          ivos"])
      77          self.assertEqual(list(recusada["motivos"][0]), ["codigo
          ", "mensagem"])
  ⎿  Updated tests/test_invariantes.py +22 -11
      1  """§9 — invariantes para todas as entradas de exemplo e de tests
         /fixtures/:
      2 -completude (RN-012), limites do reembolso (RN-009) e determinism
        -o."""                                                           
      2 +completude (RN-012), limites do reembolso (RN-009, RN-014) e det
        +erminismo."""                                                   
      3 
      4  import tempfile
      5  import unittest
     ...
      10  from reembolso import motor
      11  from reembolso.leitura import ler_arquivo
      12  from reembolso.modelo import Processado
      13 -from tests.apoio import RAIZ, rodar_cli                        
      13 +from tests.apoio import POLITICA, RAIZ, rodar_cli              
      14 
      15  ENTRADAS: List[Path] = (
      16      [RAIZ / "exemplos" / "despesas-exemplo.json"]
      17      + sorted((RAIZ / "tests" / "fixtures").glob("entrada-*.json
          "))
      18  )
      19 
      20 -# §9: limite da categoria (R$ 60,00, R$ 80,00, R$ 250,00).     
      20 +# §9: limite da categoria na tabela do colaborador (RN-014, Ace
         +ite), por                                                      
      21 +# `tabela` da saída.                                           
      22  LIMITE_DA_SPEC = {
      22 -    "alimentacao": Decimal("60.00"),                           
      23 -    "transporte_urbano": Decimal("80.00"),                     
      24 -    "hospedagem": Decimal("250.00"),                           
      23 +    "padrao": {                                                
      24 +        "alimentacao": Decimal("60.00"),                       
      25 +        "transporte_urbano": Decimal("80.00"),                 
      26 +        "hospedagem": Decimal("250.00"),                       
      27 +    },                                                         
      28 +    "CC-ENG-PLATAFORMA": {                                     
      29 +        "alimentacao": Decimal("75.00"),                       
      30 +        "transporte_urbano": Decimal("80.00"),                 
      31 +        "hospedagem": Decimal("0.00"),                         
      32 +    },                                                         
      33  }
      34 
      35 
      36  def processados() -> List[Tuple[Path, Processado]]:
      37      """(entrada, resultado) das entradas válidas; §9 fala de en
          trada válida."""
      30 -    pares = [(e, motor.processar(ler_arquivo(str(e)))) for e in
         - ENTRADAS]                                                     
     … +22 lines (ctrl+o to expand)
  ⎿  Updated tests/test_rastreabilidade.py +1 -1
      16  # IDs da spec ainda sem teste. Só encolhe: cada task tira os ID
          s que passou a
      17  # testar, no mesmo commit (tasks.md, "Regras deste arquivo").
      18  PENDENTES: List[str] = (
      19 -    ["RN-014", "RN-015"] + ["caso {}".format(n) for n in range(
         -59, 80)]                                                       
      19 +    ["RN-015"] + ["caso {}".format(n) for n in range(62, 77)]  
      20  )
      21 
      22 
  ⎿  Updated tests/test_rn012_total_completude.py +33 -1
       8  from reembolso.leitura import ler_arquivo
       9  from reembolso.modelo import Processado
      10  from tests.apoio import (
      11 +    POLITICA,                                                  
      12      RAIZ,
      13      despesa,
      14      entrada_com_despesas,
      15      ids,
      16      numero,
      17 +    politica_de,                                               
      18      processar_entrada,
      19  )
      20 
     ...
      30  class TestRN012TotalCompletude(unittest.TestCase):
      31      @unittest.expectedFailure  # spec 1.2 (D-021, D-022, D-031)
          ; passa na T-029
      32      def test_rn012_exemplo_total_238_10_e_completude(self) -> N
          one:
      31 -        resultado = motor.processar(ler_arquivo(str(EXEMPLO))) 
      33 +        resultado = motor.processar(ler_arquivo(str(EXEMPLO)), 
         +POLITICA)                                                      
      34          assert isinstance(resultado, Processado), resultado
      35          self.assertEqual(resultado.total_reembolsavel, Decimal(
          "238.10"))
      36          em_grupos = [d.posicao for g in resultado.grupos for d
          in g.despesas]
     ...
      60              ],
      61          )
      62 
      63 +    def test_secao43_ordem_das_categorias_da_tabela_do_colabora
         +dor(                                                           
      64 +            self) -> None:                                     
      65 +        mesma_data = [                                         
      66 +            despesa(1, categoria="representacao"),             
      67 +            despesa(2, categoria="hospedagem"),                
      68 +            despesa(3, categoria="transporte_urbano"),         
      69 +            despesa(4, categoria="alimentacao"),               
      70 +        ]                                                      
      71 +        resultado = processar_entrada(entrada_com_despesas(    
      72 +            *mesma_data, centro_custo="CC-COMERCIAL"))         
      73 +        self.assertEqual(                                      
      74 +            [g.categoria for g in resultado.grupos],           
      75 +            ["alimentacao", "transporte_urbano", "hospedagem", 
      76 +             "representacao"],                                 
      77 +        )                                                      
      78 +        # `padrao` primeiro, na ordem do arquivo; depois as só 
         +do centro de                                                   
     … +17 lines (ctrl+o to expand)

⏺ Bash(python3 - <<'EOF'
      from pathlib import Path…)
  ⎿                          valor=numero("71.51"), tem_nota_fiscal=False),
                     despesa(3, categoria="hospedagem", valor=numero("23.37
     "),
     … +36 lines (ctrl+o to expand)
  ⎿  Updated tests/test_rn012_total_completude.py +2 -1
      84              '"alimentacao": {"limite": 90.00}}}, '
      85              '"nota_fiscal_obrigatoria_acima_de": 100.00}')
      86          resultado = processar_entrada(entrada_com_despesas(
      87 -            *mesma_data[::2] + mesma_data[3:], centro_custo="CC
         --X"), outra)                                                   
      87 +            *[d for d in mesma_data if d["categoria"] != "hospe
         +dagem"],                                                       
      88 +            centro_custo="CC-X"), outra)                       
      89          self.assertEqual(
      90              [g.categoria for g in resultado.grupos],
      91              ["transporte_urbano", "alimentacao", "representacao
          "],

⏺ Bash(python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  ----------------------------------------------------------------------
     Ran 207 tests in 1.903s

     FAILED (failures=1, errors=174, expected failures=2)
  ⎿  Updated tests/test_casos_borda.py +73 -2
       1 -"""§7 da spec — um teste por caso de borda (casos 1 a 51)."""  
       1 +"""§7 da spec — um teste por caso de borda (casos 1 a 51 e 59 a
         + 79)."""                                                       
       2 
       3  import unittest
       4  from decimal import Decimal
       5 
       6  from reembolso.leitura import ler_arquivo
       7 -from reembolso.modelo import AvaliacaoDespesa, EntradaInvalida,
         - Motivo                                                        
       7 +from reembolso.modelo import (                                 
       8 +    AvaliacaoDespesa,                                          
       9 +    EntradaInvalida,                                           
      10 +    Motivo,                                                    
      11 +    Processado,                                                
      12 +)                                                              
      13  from tests.apoio import (
      14      AUSENTE,
      15      RAIZ,
     ...
      478              "reembolsado o limite",
      479          )
      480 
      481 +    def test_caso59_cc_adm_hospedagem_da_padrao(self) -> None:
      482 +        self.assertEqual(                                     
      483 +            situacoes(despesa(1, categoria="hospedagem",      
      484 +                              valor=numero("300.00")),        
      485 +                      centro_custo="CC-ADM"),                 
      486 +            {("2026-07-03", "hospedagem"): ("parcial", Decimal
          +("250.00"))},                                                 
      487 +        )                                                     
      488 +                                                              
      489 +    def test_caso60_centro_custo_caixa_e_espaco(self) -> None:
      490 +        resultado = processar_entrada(entrada_com_despesas(   
      491 +            despesa(1, valor=numero("95.00")), centro_custo=" 
          +cc-comercial "))                                              
      492 +        assert isinstance(resultado, Processado), resultado   
      493 +        [grupo] = resultado.grupos                            
      494 +        self.assertEqual((grupo.situacao, grupo.valor_reembols
          +avel),                                                        
      495 +                         ("parcial", Decimal("90.00")))       
      496 +        self.assertEqual(resultado.colaborador["centro_custo"]
          +,                                                             
      497 +                         " cc-comercial ")                    
      498 +                                                              
      499 +    def test_caso61_centro_custo_fora_da_politica(self) -> Non
          +e:                                                            
      500 +        self.assertEqual(                                     
     … +49 lines (ctrl+o to expand)

⏺ Testes escritos, suíte vermelha como esperado. Agora o código: politica,
  modelo, calculo, resultado, recusa_individual, motor, escrita, cli.

⏺ Bash(python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  ......................................................................
     ..................x..................F................................
     .......................................................x...........
     … +20 lines (ctrl+o to expand)
  ⎿  Updated reembolso/calculo.py +18 -10
       9  from decimal import Decimal
      10  from typing import Dict, List, Set, Tuple
      11 
      12 -from reembolso import politica                                 
      12  from reembolso.modelo import DespesaValida, Grupo
      13 +from reembolso.politica import TabelaColaborador               
      14 
      15  _INTEGRAL = "integral"
      16  _PARCIAL = "parcial"
     ...
      18  _SEM_REEMBOLSO = Decimal("0.00")  # RN-008: grupo recusado reem
          bolsa R$ 0,00
      19 
      20 
      21 -def _datas_sem_nota_obrigatoria(despesas: List[DespesaValida]) 
         --> Set[date]:                                                  
      21 +def _datas_sem_nota_obrigatoria(                               
      22 +    despesas: List[DespesaValida], limiar: Decimal,            
      23 +) -> Set[date]:                                                
      24      """RN-008: datas cuja soma (todas as categorias, valor info
          rmado) passa do
      23 -    limiar (AMB-004, AMB-005) e que têm ao menos uma despesa se
         -m nota."""                                                     
      25 +    limiar da política (AMB-004, AMB-005) e que têm ao menos um
         +a despesa sem                                                  
      26 +    nota."""                                                   
      27      soma: Dict[date, Decimal] = {}
      28      sem_nota: Set[date] = set()
      29      for despesa in despesas:
     ...
      33              sem_nota.add(despesa.data)
      34      return {
      35          data for data in sem_nota
      33 -        if soma[data] > politica.LIMIAR_NOTA_FISCAL            
      36 +        if soma[data] > limiar                                 
      37      }
      38 
      39 
     ...
      45      return _PARCIAL, limite
      46 
      47 
      45 -def calcular(despesas: List[DespesaValida]) -> List[Grupo]:    
      48 +def calcular(                                                  
      49 +    despesas: List[DespesaValida], tabela: TabelaColaborador,  
      50 +) -> List[Grupo]:                                              
      51      """Um grupo por data e categoria (RN-009, AMB-001, AMB-007)
          ; recusados pela
      47 -    RN-008 (AMB-006); os demais, limitados (RN-009)."""        
     … +30 lines (ctrl+o to expand)
  ⎿  Updated reembolso/cli.py +10 -7
       4  import argparse
       5  import sys
       6  from pathlib import Path
       7 -from typing import List, Optional                              
       7 +from typing import List, Optional, Tuple, Union                
       8 
       9  from reembolso import cambio, escrita, leitura, mensagens, moto
          r, politica
      10  from reembolso.modelo import ProblemaArquivo
     ...
      34      return parser
      35 
      36 
      37 -def _problemas(caminho_politica: str, caminho_cambio: str) -> L
         -ist[str]:                                                      
      37 +def _politica_e_problemas(                                     
      38 +    caminho_politica: str, caminho_cambio: str,                
      39 +) -> Tuple[Union[politica.Politica, ProblemaArquivo], List[str]
         +]:                                                             
      40      """§8, passo 0 (AMB-030): os dois arquivos, sempre; uma lin
          ha por
      41      arquivo com problema."""
      42      linhas = []
     ...
      48      if isinstance(lido, ProblemaArquivo):
      49          linhas.append(mensagens.CAMBIO_INVALIDO.format(
      50              caminho=caminho_cambio, problema=lido.problema))
      49 -    return linhas                                              
      51 +    return lida, linhas                                        
      52 
      53 
      54  def main(argv: Optional[List[str]] = None) -> int:
      55      argumentos = _parser().parse_args(argv)  # erro: uso e térm
          ino 2
      54 -    problemas = _problemas(argumentos.politica, argumentos.camb
         -io)                                                            
      55 -    if problemas:                                              
      56 +    lida, problemas = _politica_e_problemas(                   
      57 +        argumentos.politica, argumentos.cambio)                
      58 +    if problemas or not isinstance(lida, politica.Politica):   
      59          for linha in problemas:
      60              print(linha, file=sys.stderr)
      61          return FALHA
      59 -    # A política e o câmbio chegam ao motor na T-028 e na T-031
         -.                                                              
      60 -    resultado = motor.processar(leitura.ler_arquivo(argumentos.
         -input))                                                        
      62 +    # O câmbio chega ao motor na T-031.                        
      63 +    resultado = motor.processar(leitura.ler_arquivo(argumentos.
         +input), lida)                                                  
      64      try:
     … +2 lines (ctrl+o to expand)
  ⎿  Updated reembolso/escrita.py +2
      33          "despesas": [_despesa(d) for d in grupo.despesas],
      34          "valor_informado": grupo.valor_informado,
      35          "limite": grupo.limite,
      36 +        "origem_limite": grupo.origem_limite,                  
      37          "valor_reembolsavel": grupo.valor_reembolsavel,
      38          "situacao": grupo.situacao,
      39          "justificativa": grupo.justificativa,
     ...
      57          "status": "processado",
      58          "colaborador": resultado.colaborador,
      59          "periodo": resultado.periodo,
      60 +        "tabela": resultado.tabela,                            
      61          "total_reembolsavel": resultado.total_reembolsavel,
      62          "grupos": [_grupo(g) for g in resultado.grupos],
      63          "despesas_recusadas": [_recusada(a) for a in resultado.
          recusadas],
  ⎿  Updated reembolso/mensagens.py +3 -2
      42      "valor_casas_decimais", "valor com mais de duas casas decim
          ais"
      43  )
      44  ID_REPETIDO = ("id_repetido", "id repetido: {id}")
      45 -# {aceitas}: politica.CATEGORIAS_ACEITAS separadas por ", "    
      45 +# {aceitas}: categorias da tabela do colaborador (RN-014), nome
         +s como no                                                      
      46 +# arquivo de política, separadas por ", "                      
      47  CATEGORIA_NAO_RECONHECIDA = (
      48      "categoria_nao_reconhecida",
      49      "categoria '{categoria}' não reconhecida; categorias aceita
          s: {aceitas}",
     ...
      54  DUPLICATA = ("duplicata", "duplicata de {id}")
      55 
      56  # RN-011: justificativa do grupo, conforme a situação. Valores 
          já formatados
      56 -# por formatacao.reais (AMB-023); {limiar} é politica.LIMIAR_NO
         -TA_FISCAL.                                                     
      57 +# por formatacao.reais (AMB-023); {limiar} é o limiar de nota d
         +a política.                                                    
      58  JUSTIFICATIVA_INTEGRAL = "soma {soma} dentro do limite de {limi
          te}"
      59  JUSTIFICATIVA_PARCIAL = (
      60      "soma {soma} acima do limite de {limite}; reembolsado o lim
          ite"
  ⎿  Updated reembolso/modelo.py +3 -1
      75      categoria: str                      # normalizada (RN-004)
      76      despesas: List[DespesaValida]       # na ordem da entrada
      77      valor_informado: Decimal            # soma dos valores do g
          rupo
      78 -    limite: Decimal                     # RN-009               
      78 +    limite: Decimal                     # RN-009, tabela do col
         +aborador                                                       
      79 +    origem_limite: str                  # AMB-039              
      80      situacao: str                       # "integral" | "parcial
          " | "recusado"
      81      valor_reembolsavel: Decimal
      82      justificativa: str = ""             # RN-011, preenchida no
           passo 10
     ...
      88 
      89      colaborador: Dict[str, str]
      90      periodo: Dict[str, str]
      91 +    tabela: str                        # RN-014, AMB-039       
      92      grupos: List[Grupo]
      93      recusadas: List[AvaliacaoDespesa]  # despesas_recusadas, or
          dem da entrada
      94      total_reembolsavel: Decimal        # RN-012
  ⎿  … +4 files changed

⏺ A única falha é a esperada: as substituições só valem quando a T-028 está [x].
  Marco o [x] no arquivo (entra no mesmo commit) e rodo de novo.
⏺ Bash(sed -i '' 's/^- \[ \] \*\*T-028\*\*/- [x] **T-028**/'
      specs/001-motor-reembolso/tasks.md && grep -n "T-028\*\*"
      specs/001-motor-reembolso/tasks.md && S=/private…)
  ⎿  427:- [x] **T-028** — RN-014: tabela do colaborador; limites, limiar e
      ordem da política; `tabela` e `origem_limite`
     Ran 207 tests in 1.880s
     … +2 lines (ctrl+o to expand)
  ⎿  Updated specs/001-motor-reembolso/tasks.md +1 -1
      424      `test_dt010_politica_e_cambio_informados_aceitos`
      425    - **Commit:** `d836ce4`
      426 
      427 -- [ ] **T-028** — RN-014: tabela do colaborador; limites, limi
          -ar e ordem da política; `tabela` e `origem_limite`            
      427 +- [x] **T-028** — RN-014: tabela do colaborador; limites, limi
          +ar e ordem da política; `tabela` e `origem_limite`            
      428    - `politica.tabela_do_colaborador`; `motor.processar(documen
           to, politica)`
      429      (DT-005); `calculo`, `resultado` e `recusa_individual` usa
           m a
      430      `TabelaColaborador`; constantes removidas de `politica.py`
           ; `escrita` com

⏺ Suíte verde. Agora a comparação obrigatória, teste a teste, entre o commit
  anterior (c07f970) e a T-028:

⏺ Bash(cd /private/tmp/claude-501/-Users-geanbrandao-IdeaProjects-sdd-desafio/95
      b25408-7d07-43fc-a755-4805946247fa/scratchpad && python3 - <<'EOF'
      import re…)
  ⎿  190 205
     test_caso59_cc_adm_hospedagem_da_padrao: (não existia) -> ok
     test_caso60_centro_custo_caixa_e_espaco: (não existia) -> ok
     … +21 lines (ctrl+o to expand)
  ⎿  Shell cwd was reset to /Users/geanbrandao/IdeaProjects/sdd-desafio

⏺ O parser perdeu os testes com docstring, e eu corrijo isso; depois rodo uma
  comparação mais forte, com os arquivos de teste antigos contra o código novo,
  para ver se a política padrão reproduz a v3. · summary

⏺ Bash(S=/private/tmp/claude-501/-Users-geanbrandao-IdeaProjects-sdd-desafio/95b
      25408-7d07-43fc-a755-4805946247fa/scratchpad && rm -rf $S/velhos && mkdir
      -p $S/velhos…)
  ⎿  Ran 191 tests in 1.873s

     FAILED (failures=9, expected failures=2)
     … +32 lines (ctrl+o to expand)
  ⎿  Shell cwd was reset to /Users/geanbrandao/IdeaProjects/sdd-desafio

⏺ O parser se confundiu com as falhas em subTest; vejo as falhas direto no log:

⏺ Bash(S=/private/tmp/claude-501/-Users-geanbrandao-IdeaProjects-sdd-desafio/95b
      25408-7d07-43fc-a755-4805946247fa/scratchpad; grep -E "^(FAIL|ERROR):"
      $S/velhos.txt; g…)
  ⎿  FAIL: test_dt007_chaves_na_ordem_e_utf8 (tests.test_escrita.TestDT007E
     scrita)
     FAIL: test_criterio9_reembolsavel_entre_zero_e_limite (tests.test_inva
     … +43 lines (ctrl+o to expand)

⏺ Comparação feita. Resumo dos arquivos tocados:

⏺ Bash(git status --short && git diff --stat | tail -1)
  ⎿   M reembolso/calculo.py
      M reembolso/cli.py
      M reembolso/escrita.py
     … +18 lines (ctrl+o to expand)

⏺ T-028 pronta para revisão (ainda sem commit)

  A suíte com /usr/bin/python3 -m unittest passa: 207 testes, OK, 2 expected 
  failures (as previstas: test_exemplo_saida_igual_secao_4_3 até a T-032 e
  test_rn012_exemplo_total_238_10_e_completude até a T-029).

  Testes criados (22 nomes do Aceite)

  - test_rn014_tabela_colaborador.py (arquivo novo): os 7 test_rn014_*.
  - RN-009: test_rn009_d014_eng_plataforma_integral_61,
    test_rn009_representacao_cc_comercial_parcial_300,
    test_rn009_hospedagem_480_parcial_250.
  - RN-008:
    - test_rn008_0307_eng_plataforma_reembolsa_75 e
      test_rn008_hospedagem_690_sem_nota_recusado.
    - test_rn008_limiar_vem_da_politica: troca o limiar no texto da
      politica-v4.json, confere a fronteira em 119.99 e 120.00 e confere o R$ 
      50,00 na justificativa.
  - §4.3: test_secao43_ordem_das_categorias_da_tabela_do_colaborador. Usa o
    CC-COMERCIAL e uma política montada em que a ordem do centro de custo difere
    da padrao.
  - Casos: 59, 60, 61, 77, 78 e 79, em test_casos_borda.py.

  Muda e Substitui

  - Muda:
    - test_criterio9_reembolsavel_entre_zero_e_limite agora confere o limite
      pela tabela do resultado, com os valores do Aceite da RN-014.
    - test_dt007_chaves_na_ordem_e_utf8 agora espera tabela no topo e
      origem_limite no grupo.
    - test_rn012_* e test_invariantes passam a política para o motor.processar.
  - Substitui: os 4 testes antigos saíram e os 4 novos entraram.
  - PENDENTES: saíram RN-014 e os casos 59 a 61 e 77 a 79.

  Comparação obrigatória

  1) Suíte do c07f970 × suíte da T-028. Nenhum teste que existia nos dois
  commits mudou de resultado. As diferenças são só os testes novos (todos ok) e
  os 4 removidos pelo Substitui.

  2) Arquivos de teste antigos rodados contra o código da T-028. Fiz essa
  segunda rodada porque é a que mostra se a política padrão reproduz a v3. Usei
  só o apoio.py novo e a política passada ao motor. Mudaram:

  Teste antigo: test_criterio9_reembolsavel_entre_zero_e_limite
  Resultado: FAIL: exemplo em CC-ENG-PLATAFORMA, 75 ≠ 60 e 0 ≠ 250
  Previsto?: Sim, Muda (D-019, D-022)
  ────────────────────────────────────────
  Teste antigo: test_dt007_chaves_na_ordem_e_utf8
  Resultado: FAIL: chaves tabela/origem_limite
  Previsto?: Sim, Muda (D-028)
  ────────────────────────────────────────
  Teste antigo: test_dt011_task_concluida_tem_teste_de_todo_aceite,
    test_dt011_substituicao_aponta_teste_existente
  Resultado: FAIL: os arquivos antigos não têm os nomes da T-028 e ainda têm
    os substituídos
  Previsto?: Sim, Aceite e Substitui (vem do próprio experimento)

  Os outros ~180 testes antigos passam, inclusive os 4 substituídos: na base
  fora da política eles continuam verdadeiros. Logo, nenhuma mudança fora do
  previsto.

  Até a T-029, com o código desta task, a hospedagem no CC-ENG-PLATAFORMA vira
  um grupo com limite 0, porque a categoria é reconhecida "com qualquer limite".
  É o que a task prevê.

  Arquivos tocados

  - Código: reembolso/ politica.py (sem as constantes; entram TabelaColaborador
    e tabela_do_colaborador), modelo.py, motor.py, calculo.py, resultado.py,
    recusa_individual.py, escrita.py, cli.py, mensagens.py (só comentários).
  - Testes: tests/ apoio.py, test_rn014_tabela_colaborador.py (novo),
    test_rn004_categoria.py, test_rn008_nota_fiscal.py,
    test_rn009_limite_diario.py, test_rn012_total_completude.py,
    test_casos_borda.py, test_escrita.py, test_invariantes.py,
    test_rastreabilidade.py.
  - specs/001-motor-reembolso/tasks.md: só o [x] da T-028.

  Com o seu ok, o commit é:

  git add reembolso tests specs/001-motor-reembolso/tasks.md && git commit -m 
  "feat(T-028): tabela do colaborador (RN-014), limites, limiar e ordem da 
  política, tabela e origem_limite na saída (casos 59–61, 77–79)"

  Posso commitar e seguir para a T-029?

✻ Cogitated for 5m 12s · done 10:56 AM

❯ ok, pode commitar e seguir para a T-029                                       

⏺ Bash(git add reembolso tests specs/001-motor-reembolso/tasks.md && git commit
      -q -m "feat(T-028): tabela do colaborador (RN-014), limites, limiar e
      ordem da política…)
  ⎿  456f721 feat(T-028): tabela do colaborador (RN-014), limites, limiar e
      ordem da política, tabela e origem_limite na saída (casos 59–61, 77–7
     9)

⏺ Commit 456f721 feito. Indo para a T-029. Primeiro leio os testes da RN-007 e
  da RN-004 que mudam.

⏺ Bash(cat -n tests/test_rn007_recusa_individual.py && sed -n 1,40p
      tests/test_rn004_categoria.py && grep -n "def test_caso3[57]\|def
      test_caso05\|def test_caso43" -A1…)
  ⎿       1  """RN-007 — Recusa individual: motivos, ordem e dependências
     (AM
     B-019)."""
          2
     … +206 lines (ctrl+o to expand)

⏺ Agora os testes da T-029: RN-004, RN-014, RN-007, RN-012 e casos 62 a 65.

⏺ Bash(python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  FAIL: test_caso62_categoria_de_outro_centro_de_custo (tests.test_casos
     _borda.TestCasosBorda)
     FAIL: test_caso64_categoria_com_limite_zero (tests.test_casos_borda.Te
     … +17 lines (ctrl+o to expand)
  ⎿  Updated tests/test_casos_borda.py +45
      503              {("2026-07-03", "alimentacao"): ("integral", Decim
           al("58.00"))},
      504          )
      505 
      506 +    def test_caso62_categoria_de_outro_centro_de_custo(self) -
          +> None:                                                       
      507 +        resultado = processar_entrada(entrada_com_despesas(   
      508 +            despesa(1, categoria="representacao", valor=numero
          +("190.00")),                                                  
      509 +            centro_custo="CC-SUPORTE-N2"))                    
      510 +        self.assertEqual(resultado.recusadas, [AvaliacaoDespes
          +a(                                                            
      511 +            1, "d-001", [Motivo(                              
      512 +                "categoria_fora_do_centro_de_custo",          
      513 +                "categoria 'representacao' não reembolsável no
          + centro de "                                                  
      514 +                "custo CC-SUPORTE-N2")])])                    
      515 +                                                              
      516 +    def test_caso63_categoria_inexistente_lista_com_representa
          +cao(                                                          
      517 +            self) -> None:                                    
      518 +        resultado = processar_entrada(entrada_com_despesas(   
      519 +            despesa(1, categoria="coworking"), centro_custo="C
          +C-COMERCIAL"))                                                
      520 +        self.assertEqual(resultado.recusadas, [AvaliacaoDespes
          +a(                                                            
      521 +            1, "d-001", [Motivo(                              
      522 +                "categoria_nao_reconhecida",                  
      523 +                "categoria 'coworking' não reconhecida; catego
          +rias aceitas: "                                               
      524 +                "alimentacao, transporte_urbano, hospedagem, r
          +epresentacao")])])                                            
      525 +                                                              
      526 +    def test_caso64_categoria_com_limite_zero(self) -> None:  
      527 +        resultado = processar_entrada(entrada_com_despesas(   
      528 +            despesa(1, categoria="hospedagem", valor=numero("4
          +80.00")),                                                     
      529 +            centro_custo="CC-ENG-PLATAFORMA"))                
      530 +        self.assertEqual(                                     
      531 +            [(a.posicao, [m.codigo for m in a.motivos])       
      532 +             for a in resultado.recusadas],                   
      533 +            [(1, ["categoria_fora_do_centro_de_custo"])],     
      534 +        )                                                     
      535 +        self.assertEqual(resultado.grupos, [])                
      536 +                                                              
      537 +    def test_caso65_limite_zero_fora_da_soma_da_nota(self) -> 
          +None:                                                         
      538 +        resultado = processar_entrada(entrada_com_despesas(   
      539 +            despesa(1, categoria="hospedagem", valor=numero("3
          +00.00")),                                                     
      540 +            despesa(2, categoria="alimentacao", valor=numero("
          +50.00"),                                                      
      541 +                    tem_nota_fiscal=False),                   
      542 +            centro_custo="CC-ENG-PLATAFORMA"))                
     … +11 lines (ctrl+o to expand)
  ⎿  Updated tests/test_rastreabilidade.py +1 -1
      16  # IDs da spec ainda sem teste. Só encolhe: cada task tira os ID
          s que passou a
      17  # testar, no mesmo commit (tasks.md, "Regras deste arquivo").
      18  PENDENTES: List[str] = (
      19 -    ["RN-015"] + ["caso {}".format(n) for n in range(62, 77)]  
      19 +    ["RN-015"] + ["caso {}".format(n) for n in range(66, 77)]  
      20  )
      21 
      22 
  ⎿  Updated tests/test_rn004_categoria.py +81 -8
       1 -"""RN-004 — Categoria reconhecida (AMB-013, AMB-021)."""       
       1 +"""RN-004 — Categoria reconhecida contra a tabela do colaborado
         +r (AMB-013,                                                    
       2 +AMB-021, AMB-032, AMB-033), com `exemplos/envelope/politica-v4.
         +json`."""                                                      
       3 
       4  import unittest
       5 +from typing import Any, List                                   
       6 
       5 -from reembolso.modelo import AvaliacaoDespesa, Motivo          
       7 +from reembolso.modelo import AvaliacaoDespesa, Motivo, Processa
         +do                                                             
       8  from tests.apoio import (
       9      avaliar_entrada,
      10      despesa,
      11      entrada_com_despesas,
      12 +    numero,                                                    
      13      processar_entrada,
      14  )
      15 
     ...
      19          entrada_com_despesas(despesa(1, categoria=categoria)))[
          0]
      20 
      21 
      19 -def nao_reconhecida(categoria: str) -> Motivo:                 
      22 +def nao_reconhecida(                                           
      23 +    categoria: str, aceitas: str = "alimentacao, transporte_urb
         +ano, hospedagem",                                              
      24 +) -> Motivo:                                                   
      25      return Motivo(
      26          "categoria_nao_reconhecida",
      27          "categoria '" + categoria + "' não reconhecida; categor
          ias aceitas: "
      23 -        "alimentacao, transporte_urbano, hospedagem",          
      28 +        + aceitas,                                             
      29      )
      30 
      31 
      32 +def fora_do_cc(categoria: str, centro_custo: str) -> Motivo:   
      33 +    return Motivo(                                             
      34 +        "categoria_fora_do_centro_de_custo",                   
      35 +        "categoria '" + categoria + "' não reembolsável no cent
         +ro de custo "                                                  
      36 +        + centro_custo,                                        
      37 +    )                                                          
      38 +                                                               
      39 +                                                               
     … +81 lines (ctrl+o to expand)
  ⎿  Updated tests/test_rn007_recusa_individual.py +28 -18
      39      def test_rn007_ordem_completa_dos_motivos(self) -> None:
      40          # Duplicata só existe sem erro de formato (RN-006): a o
          rdem completa
      41          # é vista em duas despesas, uma com formato e outra com
           duplicata.
      42 -        abril = {"categoria": "coworking", "data": "2026-04-15"
         -,                                                              
      43 -                 "descricao": "Almoco"}                        
      44 -        self.assertEqual(                                      
      45 -            [codigos(a) for a in recusadas(                    
      46 -                despesa(1, id="x", **abril),                   
      47 -                despesa(2, id="y", **abril),                   
      48 -                despesa(3, id="x", **abril),                   
      49 -                despesa(4, id="y", valor=numero("-45.00"), **ab
         -ril),                                                          
      50 -            )],                                                
      51 -            [                                                  
      52 -                ["categoria_nao_reconhecida", "fora_do_periodo"
         -],                                                             
      53 -                ["categoria_nao_reconhecida", "fora_do_periodo"
         -, "duplicata"],                                                
      54 -                ["id_repetido", "categoria_nao_reconhecida",   
      55 -                 "fora_do_periodo", "duplicata"],              
      56 -                ["valor_negativo", "id_repetido",              
      57 -                 "categoria_nao_reconhecida", "fora_do_periodo"
         -],                                                             
      58 -            ],                                                 
      59 -        )                                                      
      42 +        # Os dois códigos de categoria ocupam o mesmo lugar, nu
         +nca juntos.                                                    
      43 +        for categoria, codigo in (                             
      44 +            ("coworking", "categoria_nao_reconhecida"),        
      45 +            ("representacao", "categoria_fora_do_centro_de_cust
         +o"),                                                           
      46 +        ):                                                     
      47 +            abril = {"categoria": categoria, "data": "2026-04-1
         +5",                                                            
      48 +                     "descricao": "Almoco"}                    
      49 +            with self.subTest(codigo=codigo):                  
      50 +                self.assertEqual(                              
      51 +                    [codigos(a) for a in recusadas(            
      52 +                        despesa(1, id="x", **abril),           
      53 +                        despesa(2, id="y", **abril),           
      54 +                        despesa(3, id="x", **abril),           
      55 +                        despesa(4, id="y", valor=numero("-45.00
         +"), **abril),                                                  
      56 +                    )],                                        
      57 +                    [                                          
      58 +                        [codigo, "fora_do_periodo"],           
      59 +                        [codigo, "fora_do_periodo", "duplicata"
         +],                                                             
      60 +                        ["id_repetido", codigo, "fora_do_period
         +o",                                                            
     … +24 lines (ctrl+o to expand)
  ⎿  Updated tests/test_rn012_total_completude.py -1
      28 
      29 
      30  class TestRN012TotalCompletude(unittest.TestCase):
      31 -    @unittest.expectedFailure  # spec 1.2 (D-021, D-022, D-031)
         -; passa na T-029                                               
      31      def test_rn012_exemplo_total_238_10_e_completude(self) -> N
          one:
      32          resultado = motor.processar(ler_arquivo(str(EXEMPLO)),
          POLITICA)
      33          assert isinstance(resultado, Processado), resultado
  ⎿  … +1 file changed

⏺ Os 12 testes vermelhos agora são o esperado. Estou acrescentando
  categorias_da_politica, reembolsaveis() e aceitas() a TabelaColaborador, e a
  RN-004 com seus dois motivos; recusa_individual.avaliar também passa a receber
  o centro de custo. · summary

⏺ Bash(python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  Ran 218 tests in 1.892s
     OK (expected failures=1)
      M reembolso/mensagens.py
     … +11 lines (ctrl+o to expand)
  ⎿  Updated reembolso/mensagens.py +7 -2
      42      "valor_casas_decimais", "valor com mais de duas casas decim
          ais"
      43  )
      44  ID_REPETIDO = ("id_repetido", "id repetido: {id}")
      45 -# {aceitas}: categorias da tabela do colaborador (RN-014), nome
         -s como no                                                      
      46 -# arquivo de política, separadas por ", "                      
      45 +# {aceitas}: categorias da tabela do colaborador com limite mai
         +or que zero                                                    
      46 +# (RN-004), nomes como no arquivo de política, separadas por ",
         + "                                                             
      47  CATEGORIA_NAO_RECONHECIDA = (
      48      "categoria_nao_reconhecida",
      49      "categoria '{categoria}' não reconhecida; categorias aceita
          s: {aceitas}",
      50  )
      51 +CATEGORIA_FORA_DO_CENTRO_DE_CUSTO = (                          
      52 +    "categoria_fora_do_centro_de_custo",                       
      53 +    "categoria '{categoria}' não reembolsável no centro de cust
         +o "                                                            
      54 +    "{centro_custo}",                                          
      55 +)                                                              
      56  FORA_DO_PERIODO = (
      57      "fora_do_periodo", "data {data} fora do período {inicio} a 
          {fim}"
      58  )
  ⎿  Updated reembolso/motor.py +3 -3
      25      entrada = validacao_entrada.validar(documento)
      26      if isinstance(entrada, EntradaInvalida):
      27          return entrada
      28 -    tabela = tabela_do_colaborador(                            
      29 -        politica, entrada.colaborador["centro_custo"])  # RN-01
         -4                                                              
      28 +    centro_custo = entrada.colaborador["centro_custo"]         
      29 +    tabela = tabela_do_colaborador(politica, centro_custo)  # R
         +N-014                                                          
      30      avaliacoes = recusa_individual.avaliar(
      31 -        entrada.despesas, entrada.periodo, tabela)             
      31 +        entrada.despesas, entrada.periodo, tabela, centro_custo
         +)                                                              
      32      aceitas = [a.despesa for a in avaliacoes
      33                 if not a.motivos and a.despesa is not None]  # R
          N-007
      34      return resultado.montar(
  ⎿  Updated reembolso/politica.py +17 -3
       5 
       6  from dataclasses import dataclass
       7  from decimal import Decimal
       8 -from typing import Any, Dict, List, Union                      
       8 +from typing import Any, Dict, FrozenSet, List, Union           
       9 
      10  from reembolso import mensagens, numeros
      11  from reembolso.leitura import ObjetoLido
     ...
      54      RN-004 (`padrao` e depois as só do centro de custo)."""
      55 
      56      nome: str  # `tabela` da saída (AMB-039)
      57 -    limites: Dict[str, LimiteColaborador]                      
      57 +    limites: Dict[str, LimiteColaborador]  # inclui limite zero
         + (AMB-033)                                                     
      58 +    categorias_da_politica: FrozenSet[str]  # todas, normalizad
         +as (AMB-032)                                                   
      59      limiar_nota_fiscal: Decimal  # RN-008
      60 
      61 +    def reembolsaveis(self) -> Dict[str, LimiteColaborador]:   
      62 +        """RN-004: categorias com limite maior que zero, na ord
         +em."""                                                         
      63 +        return {chave: limite for chave, limite in self.limites
         +.items()                                                       
      64 +                if limite.limite > 0}                          
      65 +                                                               
      66 +    def aceitas(self) -> List[str]:                            
      67 +        """RN-004: lista de aceitas da mensagem, nomes como no 
         +arquivo."""                                                    
      68 +        return [limite.nome for limite in self.reembolsaveis().
         +values()]                                                      
      69 +                                                               
      70 
      71  def normalizar_nome(nome: str) -> str:
      72      """AMB-013, AMB-021, AMB-031: minúsculas e sem espaços nas 
          pontas."""
     ...
      184              limites[chave] = LimiteColaborador(
      185                  categoria.nome, categoria.limite, ORIGEM_CENTR
           O_CUSTO)
      186      nome = centro.nome if centro is not None else TABELA_PADRA
           O
      177 -    return TabelaColaborador(nome, limites, politica.limiar_no
          -ta_fiscal)                                                    
      187 +    todas = set(politica.padrao)                              
      188 +    for tabela in politica.centros_custo.values():            
      189 +        todas.update(tabela.categorias)                       
      190 +    return TabelaColaborador(nome, limites, frozenset(todas), 
      191 +                             politica.limiar_nota_fiscal)     
  ⎿  Updated reembolso/recusa_individual.py +17 -7
      123      return categoria.strip().lower()
      124 
      125 
      126 -def _categoria(despesa: Any, tabela: TabelaColaborador) -> Lis
          -t[Motivo]:                                                    
      126 +def _categoria(despesa: Any, tabela: TabelaColaborador,       
      127 +               centro_custo: str) -> List[Motivo]:            
      128      """§8, passo 4 (RN-004): toda despesa com `categoria` text
           o, contra a
      128 -    tabela do colaborador (RN-014)."""                        
      129 +    tabela do colaborador (RN-014). Limite zero ou categoria s
          +ó de outro                                                    
      130 +    centro de custo: fora do centro de custo (AMB-032, AMB-033
          +)."""                                                         
      131      if not isinstance(despesa, ObjetoLido):
      132          return []
      133      categoria = despesa.get("categoria")
      132 -    if (not isinstance(categoria, str)                        
      133 -            or normalizar_categoria(categoria) in tabela.limit
          -es):                                                          
      134 +    if not isinstance(categoria, str):                        
      135          return []
      136 +    normalizada = normalizar_categoria(categoria)             
      137 +    if normalizada in tabela.reembolsaveis():                 
      138 +        return []                                             
      139 +    if (normalizada in tabela.limites                         
      140 +            or normalizada in tabela.categorias_da_politica): 
      141 +        return [_motivo(mensagens.CATEGORIA_FORA_DO_CENTRO_DE_
          +CUSTO,                                                        
      142 +                        categoria=categoria, centro_custo=cent
          +ro_custo)]                                                    
      143      return [_motivo(
      144          mensagens.CATEGORIA_NAO_RECONHECIDA,
      145          categoria=categoria,
      138 -        aceitas=", ".join(l.nome for l in tabela.limites.value
          -s()),                                                         
      146 +        aceitas=", ".join(tabela.aceitas()),                  
      147      )]
      148 
      149 
     ...
      206 
      207  def avaliar(
      208      despesas: List[Any], periodo: Dict[str, str], tabela: Tabe
           laColaborador,
      209 +    centro_custo: str,                                        
      210  ) -> List[AvaliacaoDespesa]:
      211      """Avalia cada despesa, na ordem da entrada (§8, passos 2 
           a 7).
      212 
      213      Cada passo devolve os motivos de todas as despesas; somado
           s na ordem dos
     … +14 lines (ctrl+o to expand)
  ⎿  Updated specs/001-motor-reembolso/tasks.md +1 -1
      470      `test_caso77_tabela_padrao_na_saida`, `test_caso78_tabela_
           mista`,
      471      `test_caso79_competencia_anterior_a_vigencia`
      472 
      473 -- [ ] **T-029** — RN-004: categoria contra a tabela do colabor
          -ador; outro centro de custo e limite zero                     
      473 +- [x] **T-029** — RN-004: categoria contra a tabela do colabor
          +ador; outro centro de custo e limite zero                     
      474    - Dois motivos (`categoria_nao_reconhecida`,
      475      `categoria_fora_do_centro_de_custo`), limite zero não reem
           bolsável, lista
      476      de aceitas da tabela do colaborador (`padrao` e depois as
           só do centro de
  ⎿  … +1 file changed

⏺ T-029 pronta para revisão (ainda sem commit)

  A suíte com /usr/bin/python3 -m unittest passa: 218 testes, OK, 1 expected 
  failure (só test_exemplo_saida_igual_secao_4_3, que fica até a T-032). O
  test_rn012_exemplo_total_238_10_e_completude perdeu o expectedFailure e passa:
  total 238.10, com 7 despesas em grupos e 7 recusadas.

  Testes criados

  - RN-004:
    - test_rn004_d014_maiusculas_reconhecida
    - test_rn004_d010_d013_hospedagem_eng_plataforma_fora_do_cc: as duas
      recusadas e nenhum grupo.
    - test_rn004_e009_coworking_cc_comercial,
      test_rn004_f003_representacao_suporte_fora_do_cc,
      test_rn004_representacao_cc_adm_fora_do_cc
  - RN-014: test_rn014_eng_plataforma_hospedagem_nao_reembolsavel,
    test_rn014_sem_entrada_representacao_nao_reembolsavel.
  - Casos: 62, 63, 64 e 65. O 65 confere que a hospedagem de limite zero fica
    fora da soma da nota: a alimentação de R$ 50,00 sem nota sai integral.

  Itens "Muda"

  - test_rn004_d005_coworking: agora usa o CC-ENG-PLATAFORMA, e a lista de
    aceitas é alimentacao, transporte_urbano.
  - test_rn007_mensagens_da_tabela: ganha categoria_fora_do_centro_de_custo
    (representacao na entrada-base, "…no centro de custo CC-FORA-DA-POLITICA").
  - test_rn007_ordem_completa_dos_motivos: o mesmo cenário roda com coworking e
    com representacao, e o código novo fica no lugar do de categoria.
  - test_rn012_exemplo_total_238_10_e_completude: sem o expectedFailure.
  - PENDENTES: saíram os casos 62 a 65.

  Código

  - politica.py: a TabelaColaborador ganha categorias_da_politica,
    reembolsaveis() e aceitas(), como no plan §3.
  - recusa_individual.py: com limite maior que zero, a categoria é reconhecida.
    Com limite zero, ou se ela só existe em outro centro de custo, o motivo é
    categoria_fora_do_centro_de_custo. Se não existe em nenhuma tabela, é
    categoria_nao_reconhecida, com a lista das categorias de limite maior que
    zero.
  - mensagens.py: ganha a mensagem nova.
  - motor.py: a mensagem nova cita o centro de custo "como veio" (RN-007), e a
    TabelaColaborador não guarda esse valor. Por isso o motor passa a mandar o
    centro_custo como veio para o recusa_individual.avaliar. O plan não fixa
    essa assinatura, então isso não contradiz o plan.

  Arquivos tocados

  - Código: reembolso/ politica.py, recusa_individual.py, mensagens.py,
    motor.py.
  - Testes: tests/ apoio.py, test_rn004_categoria.py,
    test_rn007_recusa_individual.py, test_rn012_total_completude.py,
    test_rn014_tabela_colaborador.py, test_casos_borda.py,
    test_rastreabilidade.py.
  - specs/001-motor-reembolso/tasks.md: só o [x] da T-029.

  Com o seu ok, o commit é:

  git add reembolso tests specs/001-motor-reembolso/tasks.md && git commit -m 
  "feat(T-029): categoria contra a tabela do colaborador, 
  categoria_fora_do_centro_de_custo e limite zero não reembolsável (casos 
  62–65)"

  Posso commitar e seguir para a T-030?

✻ Baked for 1m 30s · done 10:58 AM

❯ ok                                                                            

⏺ Bash(git add reembolso tests specs/001-motor-reembolso/tasks.md && git commit
      -q -m "feat(T-029): categoria contra a tabela do colaborador,
      categoria_fora_do_centro_…)
  ⎿  a8d3154 feat(T-029): categoria contra a tabela do colaborador, categor
     ia_fora_do_centro_de_custo e limite zero não reembolsável (casos 62–65
     )
     … +84 lines (ctrl+o to expand)

⏺ Commit a8d3154 feito. Indo para a T-030: o campo moeda no formato (RN-002) e
  na chave da duplicata (RN-006).

⏺ Bash(sed -n 30,112p tests/test_rn002_formato_despesa.py && sed -n 44,60p
      tests/test_rn006_duplicatas.py && grep -n "def test_caso50" -A8
      tests/test_casos_borda.py)
  ⎿      def test_rn002_despesa_nao_objeto_so_fora_do_formato(self) -> None
     :
             self.assertEqual(
     … +105 lines (ctrl+o to expand)

⏺ Bash(python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  ERROR: test_rn002_moeda_ausente_ou_nula_brl (tests.test_rn002_formato_
     despesa.TestRN002Moeda) (moeda=<object object at 0x1001c0c20>)
     ERROR: test_rn002_moeda_ausente_ou_nula_brl (tests.test_rn002_formato_
     … +11 lines (ctrl+o to expand)
  ⎿  Updated tests/test_casos_borda.py +7
      548              ("alimentacao", Decimal("50.00"), "integral", Deci
           mal("50.00")),
      549          )
      550 
      551 +    def test_caso69_moeda_que_nao_e_texto(self) -> None:      
      552 +        resultado = processar_entrada(entrada_com_despesas(   
      553 +            despesa(1, moeda=numero("978"))))                 
      554 +        self.assertEqual(resultado.recusadas, [AvaliacaoDespes
          +a(                                                            
      555 +            1, "d-001", [Motivo("tipo_invalido",              
      556 +                                "campo 'moeda' com tipo inváli
          +do")])])                                                      
      557 +                                                              
      558      def test_caso77_tabela_padrao_na_saida(self) -> None:
      559          resultado = processar_entrada(entrada_com_despesas(
      560              despesa(1),
  ⎿  Updated tests/test_rastreabilidade.py +2 -1
      16  # IDs da spec ainda sem teste. Só encolhe: cada task tira os ID
          s que passou a
      17  # testar, no mesmo commit (tasks.md, "Regras deste arquivo").
      18  PENDENTES: List[str] = (
      19 -    ["RN-015"] + ["caso {}".format(n) for n in range(66, 77)]  
      19 +    ["RN-015"] + ["caso {}".format(n) for n in (66, 67, 68, 70,
         + 71, 72, 73,                                                   
      20 +                                                 74, 75, 76)]  
      21  )
      22 
      23 
  ⎿  Updated tests/test_rn002_formato_despesa.py +25
       7  from reembolso.modelo import AvaliacaoDespesa, Motivo
       8  from tests.apoio import (
       9      AUSENTE,
      10 +    avaliar_entrada,                                           
      11      despesa,
      12      entrada_com_despesas,
      13      ids,
     ...
      102          )
      103 
      104 
      105 +class TestRN002Moeda(unittest.TestCase):                      
      106 +    """RN-002: `moeda` (AMB-020, AMB-021, AMB-034)."""        
      107 +                                                              
      108 +    def test_rn002_moeda_ausente_ou_nula_brl(self) -> None:   
      109 +        for moeda in (AUSENTE, None):                         
      110 +            with self.subTest(moeda=moeda):                   
      111 +                [avaliacao] = avaliar_entrada(                
      112 +                    entrada_com_despesas(despesa(1, moeda=moed
          +a)))                                                          
      113 +                self.assertEqual(avaliacao.motivos, [])       
      114 +                self.assertEqual(avaliacao.despesa.moeda, "BRL
          +")                                                            
      115 +                                                              
      116 +    def test_rn002_moeda_numero_tipo_invalido_espacos_vazio(se
          +lf) -> None:                                                  
      117 +        for moeda, motivo in (                                
      118 +            (numero("978"), Motivo("tipo_invalido",           
      119 +                                   "campo 'moeda' com tipo inv
          +álido")),                                                     
      120 +            ("  ", Motivo("campo_vazio", "campo 'moeda' vazio"
          +)),                                                           
      121 +        ):                                                    
      122 +            with self.subTest(moeda=moeda):                   
      123 +                self.assertEqual(                             
      124 +                    recusadas(despesa(1, moeda=moeda)),       
      125 +                    [AvaliacaoDespesa(1, "d-001", [motivo])], 
      126 +                )                                             
      127 +                                                              
      128 +                                                              
      129  class TestRN002Valor(unittest.TestCase):
      130      """RN-002: `valor` (AMB-012, AMB-014, AMB-017, AMB-026).""
           "
      131 
  ⎿  Updated tests/test_rn006_duplicatas.py +10
       6 
       7  from reembolso.modelo import AvaliacaoDespesa, Motivo
       8  from tests.apoio import (
       9 +    AUSENTE,                                                   
      10      despesa,
      11      entrada_com_despesas,
      12      ids,
     ...
      49              [AvaliacaoDespesa(2, "d-002", [duplicata_de("d-001"
          )])],
      50          )
      51 
      52 +    def test_rn006_moeda_eur_brl_nao_duplicata_ausente_e_brl_du
         +plicata(                                                       
      53 +            self) -> None:                                     
      54 +        self.assertEqual(                                      
      55 +            recusadas(almoco(1, moeda="EUR"), almoco(2, moeda="
         +BRL")), [])                                                    
      56 +        self.assertEqual(                                      
      57 +            recusadas(almoco(1, moeda=AUSENTE), almoco(2, moeda
         +="brl")),                                                      
      58 +            [AvaliacaoDespesa(2, "d-002", [duplicata_de("d-001"
         +)])],                                                          
      59 +        )                                                      
      60 +                                                               
      61      def test_rn006_valor_45_e_45_00(self) -> None:
      62          self.assertEqual(
      63              recusadas(almoco(1, valor=numero("45")),

⏺ Vermelho como esperado. O despesa(moeda=AUSENTE) do apoio falha porque a base
  não tem moeda; ajusto o apoio para aceitar a retirada de um campo que já não
  existe. Depois implemento.

⏺ Bash(python3 - <<'EOF'
      from pathlib import Path…)  ⎿  Ran 222 tests in 1.932s
     OK (expected failures=1)
      M reembolso/modelo.py
     … +7 lines (ctrl+o to expand)
  ⎿  Updated reembolso/modelo.py +1
      53      valor: Decimal        # Decimal(valor_literal), DT-003
      54      valor_literal: str    # como veio (DT-002)
      55      tem_nota_fiscal: bool
      56 +    moeda: str            # normalizada; BRL quando ausente (AM
         +B-034)                                                         
      57 
      58 
      59  @dataclass(frozen=True)
  ⎿  Updated reembolso/recusa_individual.py +21 -2
      67      return []
      68 
      69 
      70 +MOEDA_AUSENTE = "BRL"  # AMB-034: moeda ausente ou nula vale BR
         +L                                                              
      71 +                                                               
      72 +                                                               
      73 +def normalizar_moeda(moeda: str) -> str:                       
      74 +    """RN-015 (AMB-021, AMB-034): maiúsculas e sem espaços nas 
         +pontas."""                                                     
      75 +    return moeda.strip().upper()                               
      76 +                                                               
      77 +                                                               
      78 +def _moeda(despesa: ObjetoLido) -> List[Motivo]:               
      79 +    """RN-002: `moeda` ausente (vale BRL) ou texto não vazio (A
         +MB-034)."""                                                    
      80 +    if despesa.get("moeda") is None:  # AMB-020                
      81 +        return []                                              
      82 +    return _texto(despesa, "moeda", nao_vazio=True)            
      83 +                                                               
      84 +                                                               
      85  def _formato(despesa: ObjetoLido) -> List[Motivo]:
      86      """RN-002: todos os erros de formato, na ordem dos campos d
          a tabela."""
      87      return (
     ...
      92          + _texto(despesa, "fornecedor", nao_vazio=True)
      93          + _valor(despesa)
      94          + _tem_nota_fiscal(despesa)
      95 +        + _moeda(despesa)                                      
      96      )
      97 
      98 
     ...
      192          valor=numeros.quantia(despesa["valor"]),
      193          valor_literal=despesa["valor"].literal,
      194          tem_nota_fiscal=despesa["tem_nota_fiscal"],
      195 +        moeda=normalizar_moeda(despesa.get("moeda") or MOEDA_A
          +USENTE),                                                      
      196      )
      197 
      198 
      199  def _duplicatas(
      200      validas: List[Optional[DespesaValida]],
      201  ) -> List[List[Motivo]]:
      185 -    """§8, passo 6 (RN-006, plan DT-012): só despesas sem erro
          - de formato.                                                  
      202 +    """§8, passo 6 (RN-006, plan DT-012): só despesas sem erro
          + de formato;                                                  
     … +13 lines (ctrl+o to expand)
  ⎿  Updated specs/001-motor-reembolso/tasks.md +1 -1
      499      `test_caso64_categoria_com_limite_zero`,
      500      `test_caso65_limite_zero_fora_da_soma_da_nota`
      501 
      502 -- [ ] **T-030** — RN-002 e RN-006: campo `moeda` (formato e du
          -plicata)                                                      
      502 +- [x] **T-030** — RN-002 e RN-006: campo `moeda` (formato e du
          +plicata)                                                      
      503    - `moeda` na RN-002 (ausente ou nula = `BRL`); `DespesaValid
           a.moeda`
      504      normalizada; chave da duplicata com a moeda (DT-012). Até
           a T-031, nenhuma
      505      conversão: as regras seguintes ainda usam `valor`.
  ⎿  Updated tests/apoio.py +1 -1
      91      item["descricao"] = "Despesa {}".format(n)
      92      for campo, valor in campos.items():
      93          if valor is AUSENTE:
      94 -            del item[campo]                                    
      94 +            item.pop(campo, None)  # ex.: `moeda`, que a base n
         +ão traz                                                        
      95          else:
      96              item[campo] = valor
      97      return item

⏺ T-030 pronta para revisão (ainda sem commit)

  A suíte com /usr/bin/python3 -m unittest passa: 222 testes, OK, 1 expected 
  failure (test_exemplo_saida_igual_secao_4_3, até a T-032).

  Testes criados

  - test_rn002_moeda_ausente_ou_nula_brl: sem moeda ou com moeda: null, a
    despesa é válida e a moeda fica BRL.
  - test_rn002_moeda_numero_tipo_invalido_espacos_vazio: 978 dá "campo 'moeda'
    com tipo inválido"; "  " dá "campo 'moeda' vazio".
  - test_rn006_moeda_eur_brl_nao_duplicata_ausente_e_brl_duplicata: EUR e BRL
    não são duplicatas; sem moeda e "brl" são ("duplicata de d-001").
  - test_caso69_moeda_que_nao_e_texto.
  - PENDENTES: saiu o caso 69. Ficam RN-015 e os casos 66 a 68 e 70 a 76.

  Código

  - recusa_individual.py:
    - moeda vira o último campo da RN-002. Se vier ausente ou nula, a despesa é
      válida; se vier, precisa ser texto não vazio.
    - normalizar_moeda põe em maiúsculas e tira os espaços das pontas, e a moeda
      ausente vale BRL.
    - A moeda normalizada entra na chave da duplicata (DT-012).
  - modelo.py: DespesaValida.moeda.
  - Como a task pede, ainda não há conversão: as regras seguintes continuam
    usando valor até a T-031.

  Ajuste no apoio

  No tests/apoio.py, despesa(..., moeda=AUSENTE) falhava porque a despesa-base
  não traz moeda. Agora a retirada de um campo que já não existe é aceita.

  Arquivos tocados

  - Código: reembolso/ recusa_individual.py, modelo.py.
  - Testes: tests/ apoio.py, test_rn002_formato_despesa.py,
    test_rn006_duplicatas.py, test_casos_borda.py, test_rastreabilidade.py.
  - specs/001-motor-reembolso/tasks.md: só o [x] da T-030.

  Com o seu ok, o commit é:

  git add reembolso tests specs/001-motor-reembolso/tasks.md && git commit -m 
  "feat(T-030): campo moeda no formato da despesa (RN-002) e na chave da 
  duplicata (RN-006) (caso 69)"

  Posso commitar e seguir para a T-031?

✻ Crunched for 44s · done 10:59 AM

❯ Sim                                                                           

⏺ Bash(git add reembolso tests specs/001-motor-reembolso/tasks.md && git commit
      -q -m "feat(T-030): campo moeda no formato da despesa (RN-002) e na chave
      da duplicata…)
  ⎿  46ebde9 feat(T-030): campo moeda no formato da despesa (RN-002) e na c
     have da duplicata (RN-006) (caso 69)
          1  """Câmbio: forma do arquivo (§4.4), taxa vigente (AMB-035,
     plan
     … +165 lines (ctrl+o to expand)

⏺ Commit 46ebde9 feito. Indo para a T-031 (RN-015: cotação e conversão; nota e
  limite em reais). Escrevo primeiro os testes.

⏺ Write(tests/test_rn015_conversao_moeda.py)
  ⎿  Wrote 103 lines to tests/test_rn015_conversao_moeda.py
       1 """RN-015 — Conversão de moeda (AMB-034, AMB-035, AMB-036), com
       2 `exemplos/envelope/cambio.json`."""
       3 
       4 import unittest
       5 from datetime import date
       6 from decimal import Decimal
       7 from typing import Any
       8 
       9 from reembolso.modelo import DespesaValida, Motivo, Processado
      10 from tests.apoio import AUSENTE, despesa, entrada_com_despesas,
     … +94 lines (~4 KB) (ctrl+o to expand)

⏺ Bash(python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  ERROR: test_caso67_moeda_ausente_ou_nula (tests.test_casos_borda.TestC
     asosBorda) (moeda=<object object at 0x102444c20>)
     ERROR: test_caso67_moeda_ausente_ou_nula (tests.test_casos_borda.TestC
     … +35 lines (ctrl+o to expand)
  ⎿  Updated tests/test_casos_borda.py +79
      548              ("alimentacao", Decimal("50.00"), "integral", Deci
           mal("50.00")),
      549          )
      550 
      551 +    def test_caso66_moeda_sem_taxa(self) -> None:             
      552 +        resultado = processar_entrada(entrada_com_despesas(   
      553 +            despesa(1, data="2026-07-21", moeda="GBP", valor=n
          +umero("55.00")),                                              
      554 +            despesa(2, data="2026-07-21", valor=numero("50.00"
          +),                                                            
      555 +                    tem_nota_fiscal=False),                   
      556 +        ))                                                    
      557 +        self.assertEqual(resultado.recusadas, [AvaliacaoDespes
          +a(                                                            
      558 +            1, "d-001", [Motivo("moeda_sem_cotacao",          
      559 +                                "sem taxa de câmbio para GBP e
          +m 2026-07-21")])])                                            
      560 +        # Fora das somas: R$ 50,00 na data, nota não exigida. 
      561 +        self.assertEqual(                                     
      562 +            [(g.valor_informado, g.situacao) for g in resultad
          +o.grupos],                                                    
      563 +            [(Decimal("50.00"), "integral")],                 
      564 +        )                                                     
      565 +                                                              
      566 +    def test_caso67_moeda_ausente_ou_nula(self) -> None:      
      567 +        for moeda in (AUSENTE, None):                         
      568 +            with self.subTest(moeda=moeda):                   
      569 +                [grupo] = grupos(despesa(                     
      570 +                    1, data="2026-07-01", moeda=moeda,        
      571 +                    valor=numero("45.00"))).values()          
      572 +                [aceita] = grupo.despesas                     
      573 +                self.assertEqual(                             
      574 +                    (aceita.moeda, aceita.taxa, aceita.valor_e
          +m_reais),                                                     
      575 +                    ("BRL", None, Decimal("45.00")),          
      576 +                )                                             
      577 +                                                              
      578 +    def test_caso68_moeda_minuscula(self) -> None:            
      579 +        [grupo] = grupos(despesa(1, data="2026-07-14", moeda="
          +eur",                                                         
      580 +                                 valor=numero("10.00"))).value
          +s()                                                           
      581 +        [aceita] = grupo.despesas                             
      582 +        self.assertEqual(                                     
      583 +            (aceita.moeda, aceita.taxa.literal, aceita.valor_e
          +m_reais),                                                     
      584 +            ("EUR", "5.93", Decimal("59.30")),                
      585 +        )                                                     
      586 +                                                              
      587 +    def test_caso70_estrangeira_fim_de_semana(self) -> None:  
     … +45 lines (ctrl+o to expand)
  ⎿  Updated tests/test_rastreabilidade.py +1 -2
      16  # IDs da spec ainda sem teste. Só encolhe: cada task tira os ID
          s que passou a
      17  # testar, no mesmo commit (tasks.md, "Regras deste arquivo").
      18  PENDENTES: List[str] = (
      19 -    ["RN-015"] + ["caso {}".format(n) for n in (66, 67, 68, 70,
         - 71, 72, 73,                                                   
      20 -                                                 74, 75, 76)]  
      19 +    ["caso 75", "caso 76"]                                     
      20  )
      21 
      22 
  ⎿  Updated tests/test_rn007_recusa_individual.py +26 -5
      45              ("representacao", "categoria_fora_do_centro_de_cust
          o"),
      46          ):
      47              abril = {"categoria": categoria, "data": "2026-04-1
          5",
      48 -                     "descricao": "Almoco"}                    
      48 +                     "descricao": "Almoco", "moeda": "GBP"}    
      49              with self.subTest(codigo=codigo):
      50                  self.assertEqual(
      51                      [codigos(a) for a in recusadas(
     ...
      55                          despesa(4, id="y", valor=numero("-45.00
          "), **abril),
      56                      )],
      57                      [
      58 -                        [codigo, "fora_do_periodo"],           
      59 -                        [codigo, "fora_do_periodo", "duplicata"
         -],                                                             
      60 -                        ["id_repetido", codigo, "fora_do_period
         -o",                                                            
      58 +                        [codigo, "fora_do_periodo", "moeda_sem_
         +cotacao"],                                                     
      59 +                        [codigo, "fora_do_periodo", "moeda_sem_
         +cotacao",                                                      
      60                           "duplicata"],
      61 +                        ["id_repetido", codigo, "fora_do_period
         +o",                                                            
      62 +                         "moeda_sem_cotacao", "duplicata"],    
      63                          ["valor_negativo", "id_repetido", codig
          o,
      63 -                         "fora_do_periodo"],                   
      64 +                         "fora_do_periodo", "moeda_sem_cotacao"
         +],                                                             
      65                      ],
      66                  )
      67 
     ...
      76              despesa(1, categoria="coworking", data="2026-04-15"
          ),
      77              despesa(7, descricao="Almoco"),
      78              despesa(8, categoria="representacao"),
      79 +            despesa(9, moeda="GBP"),                           
      80          ):
      81              for motivo in avaliacao.motivos:
      82                  mensagens[motivo.codigo] = motivo.mensagem
     ...
       98                  "custo CC-FORA-DA-POLITICA",
       99              "fora_do_periodo":
      100                  "data 2026-04-15 fora do período 2026-07-01 a 
           2026-07-31",
      101 +            "moeda_sem_cotacao": "sem taxa de câmbio para GBP 
          +em 2026-07-03",                                               
      102              "duplicata": "duplicata de d-001",
      103          })
      104 
      105 +    def test_rn007_sem_cotacao_so_com_data_e_moeda_validas(sel
          +f) -> None:                                                   
     … +20 lines (ctrl+o to expand)
  ⎿  Updated tests/test_rn008_nota_fiscal.py +23
       78              {("2026-07-03", "alimentacao"): ("parcial", Decima
           l("75.00"))},
       79          )
       80 
       81 +    def test_rn008_e005_usd_sem_nota_recusado(self) -> None:  
       82 +        # USD 40,00 × 5,50 = R$ 220,00 > R$ 100,00 (AMB-037). 
       83 +        grupo = grupos(                                       
       84 +            despesa(5, data="2026-07-20", categoria="transport
          +e_urbano",                                                    
       85 +                    moeda="USD", valor=numero("40.00"), tem_no
          +ta_fiscal=False),                                             
       86 +            centro_custo="CC-COMERCIAL",                      
       87 +        )[("2026-07-20", "transporte_urbano")]                
       88 +        self.assertEqual(                                     
       89 +            (grupo.valor_informado, grupo.situacao, grupo.valo
          +r_reembolsavel),                                              
       90 +            (Decimal("220.00"), "recusado", Decimal("0.00")), 
       91 +        )                                                     
       92 +                                                              
       93 +    def test_rn008_e003_eur_sozinha_nota_nao_exigida(self) -> 
          +None:                                                         
       94 +        # EUR 14,50 × 5,88 = R$ 85,26, sozinha na data: até R$
          + 100,00.                                                      
       95 +        self.assertEqual(                                     
       96 +            situacoes(                                        
       97 +                despesa(3, data="2026-07-15", moeda="EUR",    
       98 +                        valor=numero("14.50"), tem_nota_fiscal
          +=False),                                                      
       99 +                centro_custo="CC-COMERCIAL",                  
      100 +            ),                                                
      101 +            {("2026-07-15", "alimentacao"): ("integral", Decim
          +al("85.26"))},                                                
      102 +        )                                                     
      103 +                                                              
      104      def test_rn008_limiar_vem_da_politica(self) -> None:
      105          """§4.4 `nota_fiscal_obrigatoria_acima_de`: o limiar é
            o do arquivo
      106          de política, também na justificativa (RN-011)."""
  ⎿  Updated tests/test_rn015_conversao_moeda.py +8 -4
       7  from typing import Any
       8 
       9  from reembolso.modelo import DespesaValida, Motivo, Processado
      10 -from tests.apoio import AUSENTE, despesa, entrada_com_despesas,
         - numero, \                                                     
      11 -    processar_entrada                                          
      10 +from tests.apoio import (                                      
      11 +    AUSENTE,                                                   
      12 +    despesa,                                                   
      13 +    entrada_com_despesas,                                      
      14 +    numero,                                                    
      15 +    processar_entrada,                                         
      16 +)                                                              
      17 
      18 
      19  def processado(*despesas: Any) -> Processado:
     ...
      25  def convertida(**campos: Any) -> DespesaValida:
      26      """A única despesa, aceita, como está no seu grupo."""
      27      resultado = processado(despesa(1, **campos))
      23 -    self_check = [a.motivos for a in resultado.recusadas]      
      24 -    assert self_check == [], self_check                        
      28 +    assert resultado.recusadas == [], resultado.recusadas      
      29      [grupo] = resultado.grupos
      30      [aceita] = grupo.despesas
      31      assert grupo.valor_informado == aceita.valor_em_reais

⏺ O teste em vermelho estava certo; agora implemento a etapa de cotação entre
  período e duplicata, adiciono taxa e valor_em_reais à DespesaValida, e passo o
  câmbio pelo motor e pela CLI. · summary

  Searched for 1 pattern (ctrl+o to expand)

⏺ Bash(python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  FAIL: test_rn006_moeda_eur_brl_nao_duplicata_ausente_e_brl_duplicata (
     tests.test_rn006_duplicatas.TestRN006Duplicatas)
     AssertionError: Lists differ: [AvaliacaoDespesa(posicao=1, id_saida='d
     … +3 lines (ctrl+o to expand)
  ⎿  Updated reembolso/calculo.py +9 -3
      18  _SEM_REEMBOLSO = Decimal("0.00")  # RN-008: grupo recusado reem
          bolsa R$ 0,00
      19 
      20 
      21 +def _em_reais(despesa: DespesaValida) -> Decimal:              
      22 +    """RN-015: valor em reais, usado na nota (AMB-037) e no lim
         +ite."""                                                        
      23 +    assert despesa.valor_em_reais is not None  # sem cotação é 
         +recusada                                                       
      24 +    return despesa.valor_em_reais                              
      25 +                                                               
      26 +                                                               
      27  def _datas_sem_nota_obrigatoria(
      28      despesas: List[DespesaValida], limiar: Decimal,
      29  ) -> Set[date]:
      24 -    """RN-008: datas cuja soma (todas as categorias, valor info
         -rmado) passa do                                                
      30 +    """RN-008: datas cuja soma (todas as categorias, valor em r
         +eais) passa do                                                 
      31      limiar da política (AMB-004, AMB-005) e que têm ao menos um
          a despesa sem
      32      nota."""
      33      soma: Dict[date, Decimal] = {}
      34      sem_nota: Set[date] = set()
      35      for despesa in despesas:
      36          anterior = soma.get(despesa.data, Decimal("0"))
      31 -        soma[despesa.data] = anterior + despesa.valor          
      37 +        soma[despesa.data] = anterior + _em_reais(despesa)     
      38          if not despesa.tem_nota_fiscal:
      39              sem_nota.add(despesa.data)
      40      return {
     ...
      65          despesas, tabela.limiar_nota_fiscal)
      66      grupos = []
      67      for (data, categoria), do_grupo in por_chave.items():
      62 -        soma = sum((d.valor for d in do_grupo), Decimal("0"))  
      68 +        soma = sum((_em_reais(d) for d in do_grupo), Decimal("0
         +"))                                                            
      69          limite = tabela.limites[categoria]
      70          if data in recusadas:
      71              situacao, reembolsavel = _RECUSADO, _SEM_REEMBOLSO
  ⎿  Updated reembolso/cli.py +9 -7
      34      return parser
      35 
      36 
      37 -def _politica_e_problemas(                                     
      37 +def _arquivos_e_problemas(                                     
      38      caminho_politica: str, caminho_cambio: str,
      39 -) -> Tuple[Union[politica.Politica, ProblemaArquivo], List[str]
         -]:                                                             
      39 +) -> Tuple[Union[politica.Politica, ProblemaArquivo],          
      40 +           Union[cambio.Cambio, ProblemaArquivo], List[str]]:  
      41      """§8, passo 0 (AMB-030): os dois arquivos, sempre; uma lin
          ha por
      42      arquivo com problema."""
      43      linhas = []
     ...
      49      if isinstance(lido, ProblemaArquivo):
      50          linhas.append(mensagens.CAMBIO_INVALIDO.format(
      51              caminho=caminho_cambio, problema=lido.problema))
      51 -    return lida, linhas                                        
      52 +    return lida, lido, linhas                                  
      53 
      54 
      55  def main(argv: Optional[List[str]] = None) -> int:
      56      argumentos = _parser().parse_args(argv)  # erro: uso e térm
          ino 2
      56 -    lida, problemas = _politica_e_problemas(                   
      57 +    lida, lido, problemas = _arquivos_e_problemas(             
      58          argumentos.politica, argumentos.cambio)
      58 -    if problemas or not isinstance(lida, politica.Politica):   
      59 +    if (problemas or not isinstance(lida, politica.Politica)   
      60 +            or not isinstance(lido, cambio.Cambio)):           
      61          for linha in problemas:
      62              print(linha, file=sys.stderr)
      63          return FALHA
      62 -    # O câmbio chega ao motor na T-031.                        
      63 -    resultado = motor.processar(leitura.ler_arquivo(argumentos.
         -input), lida)                                                  
      64 +    resultado = motor.processar(                               
      65 +        leitura.ler_arquivo(argumentos.input), lida, lido)     
      66      try:
      67          escrita.gravar(resultado, argumentos.output)
      68      except OSError as erro:
  ⎿  Updated reembolso/mensagens.py +3
      56  FORA_DO_PERIODO = (
      57      "fora_do_periodo", "data {data} fora do período {inicio} a 
          {fim}"
      58  )
      59 +MOEDA_SEM_COTACAO = (                                          
      60 +    "moeda_sem_cotacao", "sem taxa de câmbio para {moeda} em {d
         +ata}"                                                          
      61 +)                                                              
      62  DUPLICATA = ("duplicata", "duplicata de {id}")
      63 
      64  # RN-011: justificativa do grupo, conforme a situação. Valores 
          já formatados
  ⎿  Updated reembolso/modelo.py +9 -2
       3  from dataclasses import dataclass, field
       4  from datetime import date
       5  from decimal import Decimal
       6 -from typing import Any, Dict, List, Optional                   
       6 +from typing import TYPE_CHECKING, Any, Dict, List, Optional    
       7 +                                                               
       8 +if TYPE_CHECKING:  # cambio importa modelo (ProblemaArquivo)   
       9 +    from reembolso.cambio import TaxaUsada                     
      10 
      11 
      12  @dataclass(frozen=True)
     ...
      57      valor_literal: str    # como veio (DT-002)
      58      tem_nota_fiscal: bool
      59      moeda: str            # normalizada; BRL quando ausente (AM
          B-034)
      60 +    taxa: Optional["TaxaUsada"]  # None em BRL ou sem cotação (
         +RN-015)                                                        
      61 +    # RN-015: `valor` em BRL; convertido (AMB-036) nas outras m
         +oedas; None só                                                 
      62 +    # sem cotação, e aí a despesa é recusada                   
      63 +    valor_em_reais: Optional[Decimal]                          
      64 
      65 
      66  @dataclass(frozen=True)
     ...
      82      data: date
      83      categoria: str                      # normalizada (RN-004)
      84      despesas: List[DespesaValida]       # na ordem da entrada
      78 -    valor_informado: Decimal            # soma dos valores do g
         -rupo                                                           
      85 +    valor_informado: Decimal            # soma de valor_em_reai
         +s (RN-015)                                                     
      86      limite: Decimal                     # RN-009, tabela do col
          aborador
      87      origem_limite: str                  # AMB-039
      88      situacao: str                       # "integral" | "parcial
          " | "recusado"
  ⎿  Updated reembolso/motor.py +4 -2
       9      resultado,
      10      validacao_entrada,
      11  )
      12 +from reembolso.cambio import Cambio                            
      13  from reembolso.leitura import Ilegivel, ObjetoLido
      14  from reembolso.modelo import EntradaInvalida, Processado
      15  from reembolso.politica import Politica, tabela_do_colaborador
     ...
      17 
      18  def processar(
      19      documento: Union[ObjetoLido, Ilegivel], politica: Politica,
      20 +    cambio: Cambio,                                            
      21  ) -> Union[EntradaInvalida, Processado]:
      22      """§8: passos 1 (RN-001, com a tabela do colaborador da RN-
          014), 2 a 7
      23      (RN-002 a RN-007), 8 e 9 (RN-008 a RN-010) e 10 (RN-011, RN
          -012).
      22 -    `politica` chega já validada (passo 0, plan DT-005)."""    
      24 +    `politica` e `cambio` chegam já validados (passo 0, plan DT
         +-005)."""                                                      
      25      if isinstance(documento, Ilegivel):
      26          return EntradaInvalida(erro=mensagens.ARQUIVO_ILEGIVEL)
            # RN-001, item 1
      27      entrada = validacao_entrada.validar(documento)
     ...
      30      centro_custo = entrada.colaborador["centro_custo"]
      31      tabela = tabela_do_colaborador(politica, centro_custo)  # R
          N-014
      32      avaliacoes = recusa_individual.avaliar(
      31 -        entrada.despesas, entrada.periodo, tabela, centro_custo
         -)                                                              
      33 +        entrada.despesas, entrada.periodo, tabela, centro_custo
         +, cambio)                                                      
      34      aceitas = [a.despesa for a in avaliacoes
      35                 if not a.motivos and a.despesa is not None]  # R
          N-007
      36      return resultado.montar(
  ⎿  … +5 files changed

⏺ A falha é dos dados do teste T-030, que usa 2026-07-03, antes da primeira taxa
  de EUR; vou mover as duas despesas para 2026-07-14, que tem cotação. 
  · summary

⏺ Bash(python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  Ran 242 tests in 1.976s
     OK (expected failures=1)
      M reembolso/calculo.py
     … +15 lines (ctrl+o to expand)
  ⎿  Updated tests/test_rn006_duplicatas.py +3 -1
      51 
      52      def test_rn006_moeda_eur_brl_nao_duplicata_ausente_e_brl_du
          plicata(
      53              self) -> None:
      54 +        # 2026-07-14 tem taxa de EUR (RN-015): só a duplicata é
         + conferida.                                                    
      55          self.assertEqual(
      55 -            recusadas(almoco(1, moeda="EUR"), almoco(2, moeda="
         -BRL")), [])                                                    
      56 +            recusadas(almoco(1, data="2026-07-14", moeda="EUR")
         +,                                                              
      57 +                      almoco(2, data="2026-07-14", moeda="BRL")
         +), [])                                                         
      58          self.assertEqual(
      59              recusadas(almoco(1, moeda=AUSENTE), almoco(2, moeda
          ="brl")),
      60              [AvaliacaoDespesa(2, "d-002", [duplicata_de("d-001"
          )])],

⏺ A suíte passa. Confiro também, fora da suíte, os totais dos dois exemplos do
  envelope pela CLI. Ainda não são Aceite desta task (a T-033 os testa), mas
  mostram se a conversão bate com a spec:

⏺ Bash(S=/private/tmp/claude-501/-Users-geanbrandao-IdeaProjects-sdd-desafio/95b
      25408-7d07-43fc-a755-4805946247fa/scratchpad && for e in despesas-envelope
      despesas-env…)
  ⎿  despesas-envelope: 0   "total_reembolsavel": 1143.26,
     despesas-envelope-cc-desconhecido: 0   "total_reembolsavel": 373.76,

⏺ T-031 pronta para revisão (ainda sem commit)

  A suíte com /usr/bin/python3 -m unittest passa: 242 testes, OK, 1 expected 
  failure (test_exemplo_saida_igual_secao_4_3, até a T-032). Pela CLI, fora da
  suíte, os exemplos do envelope já dão os totais da spec: 1143.26 e 373.76.

  Testes criados (22 nomes do Aceite)

  - test_rn015_conversao_moeda.py (arquivo novo), os 9 test_rn015_*:
    - GBP sem cotação, e "R$" também sem cotação.
    - BRL e moeda ausente sem consulta ao câmbio, em 2026-07-01: antes da
      primeira taxa e sem BRL no arquivo. Se houvesse consulta, a despesa seria
      recusada.
    - "eur" convertida a 5.93.
    - Sábado usa a taxa de sexta (5.96, R$ 178,80).
    - Conversões: 58,265 → 58,27 e 85,554 → 85,55.
    - Dia 31 usa a taxa do dia 28.
    - Antes da primeira taxa: sem cotação.
  - RN-008:
    - test_rn008_e005_usd_sem_nota_recusado: R$ 220,00, recusado.
    - test_rn008_e003_eur_sozinha_nota_nao_exigida: R$ 85,26, integral no
      CC-COMERCIAL.
  - RN-007: test_rn007_sem_cotacao_so_com_data_e_moeda_validas.
    - Com data inválida, moeda 978 ou moeda vazia, não há cotação.
    - Com valor negativo, a cotação é verificada mesmo assim: a regra só depende
      de data e moeda.
  - Casos: 66, 67, 68 e 70 a 74.

  Itens "Muda"

  - test_rn007_ordem_completa_dos_motivos: as despesas de abril passam a ter
    moeda: "GBP", e moeda_sem_cotacao aparece depois de fora_do_periodo e antes
    de duplicata.
  - test_rn007_mensagens_da_tabela: ganha "sem taxa de câmbio para GBP em
    2026-07-03".
  - PENDENTES: ficam só os casos 75 e 76 (T-032).

  Duas mudanças em testes fora do "Muda"

  1. test_rn006_moeda_eur_brl_nao_duplicata_ausente_e_brl_duplicata (é da
     T-030). Ele usava a data-base 2026-07-03, anterior à primeira taxa de EUR.
     Com a cotação ligada, a despesa em EUR passou a receber moeda_sem_cotacao.
     Mudei só a data para 2026-07-14. O teste continua conferindo o que o nome
     diz, e não há conflito com a spec. A T-030 dizia "até a T-031, nenhuma
     conversão", e eu não previ isso ao escrever o teste.
  2. test_invariantes e test_rn012_*: só passam o câmbio ao motor.processar, que
     ganhou o parâmetro.

  Código

  - recusa_individual.py:
    - Ganha o passo _cotacao, entre o período e a duplicata. Ele só roda com
      data e moeda válidas, e BRL não consulta o câmbio.
    - _despesa_valida preenche taxa e valor_em_reais (o arredondamento é o
      cambio.em_reais).
    - O normalizar_moeda que criei na T-030 saiu; agora usa o do cambio.py, que
      já existia.
  - modelo.py: DespesaValida.taxa e valor_em_reais. A importação de TaxaUsada
    está protegida por TYPE_CHECKING, porque cambio importa modelo.
  - calculo.py: a nota e o limite somam valor_em_reais.
  - motor.py: a assinatura passa a ser processar(documento, politica, cambio).
  - cli.py: passa o câmbio ao motor.
  - mensagens.py: ganha MOEDA_SEM_COTACAO.

  Arquivos tocados

  - Código: reembolso/ calculo.py, cli.py, mensagens.py, modelo.py, motor.py,
    recusa_individual.py.
  - Testes: tests/ apoio.py, test_rn015_conversao_moeda.py (novo),
    test_casos_borda.py, test_invariantes.py, test_rastreabilidade.py,
    test_rn006_duplicatas.py, test_rn007_recusa_individual.py,
    test_rn008_nota_fiscal.py, test_rn012_total_completude.py.
  - specs/001-motor-reembolso/tasks.md: só o [x] da T-031.

  Com o seu ok, o commit é:

  git add reembolso tests specs/001-motor-reembolso/tasks.md && git commit -m 
  "feat(T-031): cotação e conversão de moeda (RN-015), nota e limite em reais, 
  moeda_sem_cotacao (casos 66–68, 70–74)"

  Esta é a última task da sessão. Depois do seu ok, faço o commit e o
  docs(tasks) com os hashes da T-028 à T-031.

✻ Churned for 2m 22s · done 11:03 AM

❯ ok                                                                            

⏺ Bash(git add reembolso tests specs/001-motor-reembolso/tasks.md && git commit
      -q -m "feat(T-031): cotação e conversão de moeda (RN-015), nota e limite
      em reais, moed…)
  ⎿  07a14aa feat(T-031): cotação e conversão de moeda (RN-015), nota e lim
     ite em reais, moeda_sem_cotacao (casos 66–68, 70–74)
     46ebde9 feat(T-030): campo moeda no formato da despesa (RN-002) e na c
     … +15 lines (ctrl+o to expand)

⏺ Commit 07a14aa feito. Agora preencho os hashes no tasks.md:

⏺ Bash(python3 - <<'EOF'
      import re…)
  ⎿  diff --git a/specs/001-motor-reembolso/tasks.md b/specs/001-motor-reem
     bolso/tasks.md
     index 135608e..2e9c78a 100644
     … +34 lines (ctrl+o to expand)
  ⎿  Updated specs/001-motor-reembolso/tasks.md +4
      469      `test_caso61_centro_custo_fora_da_politica`,
      470      `test_caso77_tabela_padrao_na_saida`, `test_caso78_tabela_
           mista`,
      471      `test_caso79_competencia_anterior_a_vigencia`
      472 +  - **Commit:** `456f721`                                     
      473 
      474  - [x] **T-029** — RN-004: categoria contra a tabela do colabor
           ador; outro centro de custo e limite zero
      475    - Dois motivos (`categoria_nao_reconhecida`,
     ...
      499      `test_caso63_categoria_inexistente_lista_com_representacao
           `,
      500      `test_caso64_categoria_com_limite_zero`,
      501      `test_caso65_limite_zero_fora_da_soma_da_nota`
      502 +  - **Commit:** `a8d3154`                                     
      503 
      504  - [x] **T-030** — RN-002 e RN-006: campo `moeda` (formato e du
           plicata)
      505    - `moeda` na RN-002 (ausente ou nula = `BRL`); `DespesaValid
           a.moeda`
     ...
      511      `test_rn002_moeda_numero_tipo_invalido_espacos_vazio`,
      512      `test_rn006_moeda_eur_brl_nao_duplicata_ausente_e_brl_dupl
           icata`,
      513      `test_caso69_moeda_que_nao_e_texto`
      514 +  - **Commit:** `46ebde9`                                     
      515 
      516  - [x] **T-031** — RN-015: cotação e conversão; nota e limite e
           m reais
      517    - `motor.processar(documento, politica, cambio)`; passo de c
           otação em
     ...
      542      `test_caso72_conversao_meio_centavo`,
      543      `test_caso73_conversao_abaixo_do_meio`,
      544      `test_caso74_nota_com_despesa_estrangeira`
      545 +  - **Commit:** `07a14aa`                                     
      546 
      547  - [ ] **T-032** — RN-011: despesa do grupo com moeda, taxa, da
           ta da taxa e valor em reais
      548    - `escrita` com os campos da AMB-038, `taxa` como no arquivo
            (DT-007).

⏺ Bash(git add specs/001-motor-reembolso/tasks.md && git commit -q -m
      "docs(tasks): hashes dos commits das tasks T-028 a T-031" && git log
      --oneline -1 && git status -…)
  ⎿  70c2887 docs(tasks): hashes dos commits das tasks T-028 a T-031

⏺ Terminei as tasks T-028 a T-031. Cada uma foi commitada com o seu ok, junto
  com o [x] dela:

  ┌───────────────────────────┬─────────┐
  │           Task            │ Commit  │
  ├───────────────────────────┼─────────┤
  │ T-028                     │ 456f721 │
  ├───────────────────────────┼─────────┤
  │ T-029                     │ a8d3154 │
  ├───────────────────────────┼─────────┤
  │ T-030                     │ 46ebde9 │
  ├───────────────────────────┼─────────┤
  │ T-031                     │ 07a14aa │
  ├───────────────────────────┼─────────┤
  │ docs(tasks) com os hashes │ 70c2887 │
  └───────────────────────────┴─────────┘

  A suíte final tem 242 testes e passa, com 1 expected failure:
  test_exemplo_saida_igual_secao_4_3, prevista até a T-032. Na lista de
  PENDENTES sobram só os casos 75 e 76, que também são da T-032. A árvore de
  trabalho está limpa.

  Na T-031, o test_rn006_moeda_eur_brl_nao_duplicata_ausente_e_brl_duplicata,
  escrito na T-030, precisou mudar de data para continuar verdadeiro. Esse
  ajuste não estava em nenhum item "Muda" e pode valer citar no log da
  orquestração.

  Para fechar a sessão, rode:

  /export docs/sessions/14-impl-envelope-regras.md

  e depois:

  git add docs/sessions/14-impl-envelope-regras.md && git commit -m 
  "docs(sessions): exporta sessão 14 — T-028 a T-031 (tabela do colaborador, 
  categoria por centro de custo, moeda e conversão)"

✻ Churned for 15s · done 11:05 AM