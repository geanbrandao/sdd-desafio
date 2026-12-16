▗ ▗   ▖ ▖  Claude Code v2.1.326
           Opus 5.5 · Claude Pro
 ▘▘   ▝▝   ~/IdeaProjects/sdd-desafio


❯ /clear                                                                        

❯ Leia CLAUDE.md, specs/001-motor-reembolso/tasks.md e plan.md, e as seções da  
  spec                                                                          
    citadas em "Atende" das tasks T-014 a T-016. Não leia docs/sessions/ nem    
    docs/ORQUESTRACAO.md.                                                       
                                                                                
    Objetivo: implementar as tasks T-014 a T-016, uma por vez, na ordem.        
                                                                                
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
    do /export docs/sessions/09-impl-calculo.md e do commit docs(sessions).     

⏺ Vou ler os documentos de referência.

  Searched for 1 pattern, read 2 files, listed 1 directory (ctrl+o to expand)

⏺ Bash(S=specs/001-motor-reembolso/spec.md; sed -n 48,234p $S)
  ⎿  ## 4. Entrada e saída

     O sistema é acionado com um arquivo de entrada e um caminho de arquivo
     … +184 lines (ctrl+o to expand)

⏺ Bash(S=specs/001-motor-reembolso/spec.md; sed -n 288,498p $S)
  ⎿  ### RN-002 — Formato de cada despesa

     **Regra:** cada despesa é verificada campo a campo, na ordem da tabela
     … +208 lines (ctrl+o to expand)

⏺ Bash(S=specs/001-motor-reembolso/spec.md; sed -n 500,575p $S; sed -n 594,603p
      $S; sed -n 614,623p $S; sed -n 645,654p $S; sed -n 772,784p $S; sed -n
      807,899p $S)
  ⎿  ### AMB-001 — Unidade do limite diário de alimentação e transporte

     **Tipo:** unidade de aplicação
     … +326 lines (ctrl+o to expand)

⏺ Agora o código existente.

  Searched for 1 pattern, read 1 file (ctrl+o to expand)

⏺ Bash(sed -n 1,60p reembolso/recusa_individual.py; echo ----; sed -n 1,50p
      tests/test_casos_borda.py; echo ----; cat tests/test_rn005_periodo.py; cat
      reembolso/mensag…)
  ⎿  """§8, passos 2 a 7: recusa individual de cada despesa (RN-002 a RN-00
     7).
     … +204 lines (ctrl+o to expand)

⏺ Bash(grep -rn "Processado(" reembolso tests; sed -n 60,226p
      reembolso/recusa_individual.py | grep -n "def \|DespesaValida(" ; cat
      reembolso/escrita.py reembolso/cli.…)
  ⎿  reembolso/motor.py:24:    return Processado(
     10:def _formato(despesa: ObjetoLido) -> List[Motivo]:
     23:def _id_saida(despesa: Any) -> Optional[str]:
     … +48 lines (ctrl+o to expand)

⏺ Contexto lido. Começo pela T-014: testes do Aceite primeiro.

⏺ Update(tests/apoio.py)
  ⎿  Added 15 lines
      102      return processar_texto(_texto_json(entrada))
      103 
      104 
      105 +def grupos(*despesas: Any) -> Dict[Tuple[str, str], Grupo]:   
      106 +    """Grupos da saída para estas despesas, por (data AAAA-MM-
          +DD, categoria).                                               
      107 +                                                              
      108 +    Por chave, para o teste não depender da ordem dos grupos (
          +§4.3, T-018).                                                 
      109 +    """                                                       
      110 +    resultado = processar_entrada(entrada_com_despesas(*despes
          +as))                                                          
      111 +    assert isinstance(resultado, Processado), resultado       
      112 +    return {(g.data.isoformat(), g.categoria): g for g in resu
          +ltado.grupos}                                                 
      113 +                                                              
      114 +                                                              
      115 +def ids(grupo: Grupo) -> List[str]:                           
      116 +    """Ids das despesas do grupo, na ordem em que estão nele."
          +""                                                            
      117 +    return [d.id for d in grupo.despesas]                     
      118 +                                                              
      119 +                                                              
      120  RAIZ = Path(__file__).resolve().parent.parent
      121 
      122 

⏺ Update(tests/apoio.py)
  ⎿  Added 2 lines, removed 1 line
       6  import subprocess
       7  import sys
       8  from pathlib import Path
       9 -from typing import Any, Dict, List, Union                      
       9 +from typing import Any, Dict, List, Tuple, Union               
      10 
      11  from reembolso import motor, recusa_individual, validacao_entra
          da
      12  from reembolso.leitura import ler_texto
     ...
      14      AvaliacaoDespesa,
      15      EntradaInvalida,
      16      EntradaValida,
      17 +    Grupo,                                                     
      18      Processado,
      19  )
      20 

⏺ Write(tests/test_rn008_nota_fiscal.py)
  ⎿  Wrote 60 lines to tests/test_rn008_nota_fiscal.py
       1 """RN-008 — Nota fiscal obrigatória na data (AMB-004, AMB-005, A
         MB-006)."""
       2 
       3 import unittest
       4 from decimal import Decimal
       5 
       6 from tests.apoio import despesa, grupos, ids, numero
       7 
       8 
       9 class TestRN008NotaFiscal(unittest.TestCase):
     … +51 lines (ctrl+o to expand)

⏺ Agora os casos 2, 3 e 4 em test_casos_borda.py.

  Searched for 1 pattern (ctrl+o to expand)

⏺ Bash(sed -n 290,305p tests/test_casos_borda.py)
  ⎿                  Motivo("id_repetido", "id repetido: x"),
                     Motivo("duplicata", "duplicata de x")]),
             ])
     … +11 lines (ctrl+o to expand)

⏺ Update(tests/test_casos_borda.py)
  ⎿  Added 40 lines
      297              [(1, ["categoria_nao_reconhecida", "fora_do_period
           o"])],
      298          )
      299 
      300 +    @staticmethod                                             
      301 +    def _situacoes(*despesas: Any) -> Dict[Tuple[str, str], Tu
          +ple[str, Any]]:                                               
      302 +        """(data, categoria) → (situacao, valor_reembolsavel) 
          +de cada grupo."""                                             
      303 +        return {                                              
      304 +            chave: (g.situacao, g.valor_reembolsavel)         
      305 +            for chave, g in grupos(*despesas).items()         
      306 +        }                                                     
      307 
      308 +    def test_caso02_nota_em_100_01(self) -> None:             
      309 +        self.assertEqual(                                     
      310 +            self._situacoes(despesa(                          
      311 +                1, categoria="transporte_urbano", valor=numero
          +("100.01"),                                                   
      312 +                tem_nota_fiscal=False)),                      
      313 +            {("2026-07-03", "transporte_urbano"):             
      314 +                ("recusado", Decimal("0.00"))},               
      315 +        )                                                     
      316 +                                                              
      317 +    def test_caso03_soma_cruza_categorias(self) -> None:      
      318 +        self.assertEqual(                                     
      319 +            self._situacoes(                                  
      320 +                despesa(1, categoria="alimentacao", valor=nume
          +ro("50.00")),                                                 
      321 +                despesa(2, categoria="transporte_urbano",     
      322 +                        valor=numero("60.00"), tem_nota_fiscal
          +=False),                                                      
      323 +            ),                                                
      324 +            {                                                 
      325 +                ("2026-07-03", "alimentacao"): ("recusado", De
          +cimal("0.00")),                                               
      326 +                ("2026-07-03", "transporte_urbano"):          
      327 +                    ("recusado", Decimal("0.00")),            
      328 +            },                                                
      329 +        )                                                     
      330 +                                                              
      331 +    def test_caso04_soma_usa_valor_informado(self) -> None:   
      332 +        g = grupos(                                           
      333 +            despesa(1, valor=numero("72.50"), tem_nota_fiscal=
          +False),                                                       
      334 +            despesa(2, valor=numero("38.00"), tem_nota_fiscal=
          +False),                                                       
      335 +        )[("2026-07-03", "alimentacao")]                      
      336 +        self.assertEqual(g.valor_informado, Decimal("110.50"))
      337 +        self.assertEqual(g.situacao, "recusado")              
      338 +        self.assertEqual(g.valor_reembolsavel, Decimal("0.00")
          +)                                                             
      339 +                                                              
      340 +                                                              
      341  if __name__ == "__main__":
      342      unittest.main()

⏺ Update(tests/test_casos_borda.py)
  ⎿  Added 3 lines
      1  """§7 da spec — um teste por caso de borda (casos 1 a 51)."""
      2 
      3  import unittest
      4 +from decimal import Decimal                                     
      5 +from typing import Any, Dict, Tuple                             
      6 
      7  from reembolso.modelo import AvaliacaoDespesa, EntradaInvalida,
         Motivo
      8  from tests.apoio import (
     ...
      11      despesa,
      12      entrada_com_despesas,
      13      entrada_valida,
      14 +    grupos,                                                    
      15      numero,
      16      processar_entrada,
      17      processar_texto,

⏺ Bash(grep -n "typing\|def _codigos" -A3 tests/test_casos_borda.py | head;
      /usr/bin/python3 -m unittest 2>&1 | tail -5)
  ⎿  5:from typing import Any, Dict, Tuple
     6-
     7-from reembolso.modelo import AvaliacaoDespesa, EntradaInvalida, Moti
     … +14 lines (ctrl+o to expand)

⏺ Vermelho como esperado (falta Grupo). Agora a implementação: politica.py,
  modelo.py, calculo.py, motor.py.

⏺ Bash(cat >> reembolso/politica.py <<'EOF'
      LIMIAR_NOTA_FISCAL = Decimal("100.00")  # RN-008: exige nota quando soma
      da data > limiar…)
  ⎿  def _periodo(despesa: Any, periodo: Dict[str, str]) -> List[Motivo]:
         """§8, passo 5 (RN-005): toda despesa com data válida; pontas incl
     uídas."""
     … +84 lines (ctrl+o to expand)
  ⎿  Updated reembolso/politica.py +1
       9      "hospedagem": Decimal("250.00"),
      10  }
      11  CATEGORIAS_ACEITAS = tuple(LIMITE_DIARIO)  # RN-004
      12 +LIMIAR_NOTA_FISCAL = Decimal("100.00")  # RN-008: exige nota qu
         +ando soma da data > limiar                                     

⏺ Bash(python3 - <<'EOF'
      from pathlib import Path…)  ⎿  63:class Grupo:
  ⎿  Updated reembolso/modelo.py +18 -1
      59      despesa: Optional[DespesaValida] = field(default=None, comp
          are=False)
      60 
      61 
      62 +@dataclass(frozen=True)                                        
      63 +class Grupo:                                                   
      64 +    """RN-009: despesas não recusadas de uma data e categoria. 
      65 +                                                               
      66 +    `situacao` e `valor_reembolsavel` ficam None quando a RN-00
         +8 não recusa a                                                 
      67 +    data: o limite (RN-009) entra na T-015; `justificativa`, na
         + T-017.                                                        
      68 +    """                                                        
      69 +                                                               
      70 +    data: date                                                 
      71 +    categoria: str                      # normalizada (RN-004) 
      72 +    despesas: List[DespesaValida]       # na ordem da entrada  
      73 +    valor_informado: Decimal            # soma dos valores do g
         +rupo                                                           
      74 +    situacao: Optional[str]             # "recusado" (RN-008)  
      75 +    valor_reembolsavel: Optional[Decimal]                      
      76 +                                                               
      77 +                                                               
      78  @dataclass(frozen=True)
      79  class Processado:
      64 -    """Saída do §4.3. Os demais campos entram nas tasks T-014 e
         -m diante."""                                                   
      80 +    """Saída do §4.3. Os demais campos entram nas tasks T-015 e
         +m diante."""                                                   
      81 
      82      colaborador: Dict[str, str]
      83      periodo: Dict[str, str]
      84 +    grupos: List[Grupo]                                        
      85      recusadas: List[AvaliacaoDespesa]  # despesas_recusadas, or
          dem da entrada

⏺ Write(reembolso/calculo.py)
  ⎿  Wrote 51 lines to reembolso/calculo.py
      1 """§8, passos 8 e 9: grupos por data e categoria (RN-009, 1ª fras
        e) e nota
      2 fiscal por data (RN-008).
      3 
      4 Núcleo puro. Recebe só despesas não recusadas individualmente (AM
        B-015).
      5 """
      6 
      7 from datetime import date
      8 from decimal import Decimal
     … +43 lines (ctrl+o to expand)

⏺ Bash(python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  """Orquestra os passos do §8 da spec (plan §2, DT-005). Núcleo puro.""
     "
     … +9 lines (ctrl+o to expand)
  ⎿  Updated reembolso/motor.py +6 -3
      2 
      3  from typing import Union
      4 
      5 -from reembolso import mensagens, recusa_individual, validacao_en
        -trada                                                           
      5 +from reembolso import calculo, mensagens, recusa_individual, val
        +idacao_entrada                                                  
      6  from reembolso.leitura import Ilegivel, ObjetoLido
      7  from reembolso.modelo import EntradaInvalida, Processado
      8 
     ...
      10  def processar(
      11      documento: Union[ObjetoLido, Ilegivel],
      12  ) -> Union[EntradaInvalida, Processado]:
      13 -    """§8: passos 1 (RN-001) e 2 (RN-002).                     
      13 +    """§8: passos 1 (RN-001), 2 a 7 (RN-002 a RN-007) e 8 (RN-0
         +08).                                                           
      14 
      15 -    Os passos 3 a 10 entram nas tasks T-009 a T-018.           
      15 +    O passo 9 entra na T-015; o 10, nas tasks T-017 e T-018.   
      16      """
      17      if isinstance(documento, Ilegivel):
      18          return EntradaInvalida(erro=mensagens.ARQUIVO_ILEGIVEL)
            # RN-001, item 1
     ...
      21          return entrada
      22      avaliacoes = recusa_individual.avaliar(
      23          entrada.despesas, entrada.periodo)
      24 +    aceitas = [a.despesa for a in avaliacoes                   
      25 +               if not a.motivos and a.despesa is not None]  # R
         +N-007                                                          
      26      return Processado(
      27          colaborador=entrada.colaborador,
      28          periodo=entrada.periodo,
      29 +        grupos=calculo.calcular(aceitas),                      
      30          recusadas=[a for a in avaliacoes if a.motivos],  # RN-0
          07
      31      )

⏺ Agora tiro RN-008 e casos 2, 3, 4 de PENDENTES e rodo a suíte.

⏺ Bash(python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  ----------------------------------------------------------------------
     Ran 113 tests in 0.140s

     OK
  ⎿  Updated tests/test_rastreabilidade.py +2 -2
      15  # IDs da spec ainda sem teste. Só encolhe: cada task tira os ID
          s que passou a
      16  # testar, no mesmo commit (tasks.md, "Regras deste arquivo").
      17  PENDENTES = [
      18 -    "RN-008", "RN-009", "RN-010", "RN-011", "RN-012", "RN-013",
      19 -    "caso 1", "caso 2", "caso 3", "caso 4", "caso 5", "caso 6",
         - "caso 7",                                                     
      18 +    "RN-009", "RN-010", "RN-011", "RN-012", "RN-013",          
      19 +    "caso 1", "caso 5", "caso 6", "caso 7",                    
      20      "caso 8", "caso 9", "caso 10", "caso 11", "caso 20",
      21      "caso 45", "caso 49", "caso 53", "caso 54",
      22  ]

⏺ Bash(awk 'length > 79 {print FILENAME": "FNR": "length}' reembolso/*.py
      tests/apoio.py tests/test_rn008_nota_fiscal.py tests/test_casos_borda.py;
      sed -i '' 's/^- \[…)
  ⎿  reembolso/calculo.py: 24: 81
     reembolso/calculo.py: 34: 82
     reembolso/leitura.py: 1: 82
     … +33 lines (ctrl+o to expand)
  ⎿  Updated specs/001-motor-reembolso/tasks.md +1 -1
      212      `test_caso37_categoria_e_periodo_errados`
      213    - **Commit:** `2b69b6a`
      214 
      215 -- [ ] **T-014** — RN-008: grupos por data e categoria e nota f
          -iscal por data                                                
      215 +- [x] **T-014** — RN-008: grupos por data e categoria e nota f
          +iscal por data                                                
      216    - `calculo.py`: forma os grupos (RN-009, 1ª frase) e aplica
           a RN-008;
      217      `LIMIAR_NOTA_FISCAL` em `politica.py`.
      218    - **Atende:** RN-008, AMB-004, AMB-005, AMB-006; casos 2, 3,
            4

⏺ Update(reembolso/calculo.py)
  ⎿  Added 2 lines, removed 1 line
      21      soma: Dict[date, Decimal] = {}
      22      sem_nota: Set[date] = set()
      23      for despesa in despesas:
      24 -        soma[despesa.data] = soma.get(despesa.data, Decimal("0"
         -)) + despesa.valor                                             
      24 +        anterior = soma.get(despesa.data, Decimal("0"))        
      25 +        soma[despesa.data] = anterior + despesa.valor          
      26          if not despesa.tem_nota_fiscal:
      27              sem_nota.add(despesa.data)
      28      return {

⏺ Bash(/usr/bin/python3 -m unittest 2>&1 | tail -3; find
      ~/Library/Caches/com.apple.python -path "*sdd-desafio*" -name "*.pyc"
      2>/dev/null | wc -l)
  ⎿  Ran 113 tests in 0.149s

     OK
           26

⏺ T-014 pronta para revisão.

  Testes criados (nomes exatos do Aceite):
  - tests/test_rn008_nota_fiscal.py (novo):
    test_rn008_0607_soma_200_01_sem_nota_recusado,
    test_rn008_transporte_100_01_sem_nota_recusado,
    test_rn008_cruza_categorias_dois_grupos_recusados,
    test_rn008_d013_hospedagem_sem_nota_recusado
  - tests/test_casos_borda.py: test_caso02_nota_em_100_01,
    test_caso03_soma_cruza_categorias, test_caso04_soma_usa_valor_informado

  Suíte: /usr/bin/python3 -m unittest → 113 testes, todos OK.

  Arquivos tocados:
  - reembolso/calculo.py (novo): forma os grupos por data e categoria e aplica a
    RN-008. A soma da data junta todas as categorias, usa o valor informado e
    só despesas não recusadas.
  - reembolso/politica.py: LIMIAR_NOTA_FISCAL = Decimal("100.00")
  - reembolso/modelo.py: Grupo novo; Processado ganha grupos
  - reembolso/motor.py: passo 8 ligado
  - tests/apoio.py: helpers grupos() (grupos por (data, categoria)) e ids()
  - tests/test_rastreabilidade.py: RN-008 e casos 2, 3 e 4 saíram de PENDENTES
  - tasks.md: T-014 marcada [x]

  Uma escolha provisória: nesta task, um grupo que a RN-008 não recusa fica com
  situacao e valor_reembolsavel = None. Quem preenche esses dois campos é a
  RN-009, na T-015, e nessa task eles deixam de aceitar None. Os testes da T-014
  só olham grupos recusados, então nenhum teste depende do None. A ordem dos
  grupos também não é testada aqui; ela fica para a T-018.

  Se estiver ok, o commit é este:

  git add reembolso/calculo.py reembolso/politica.py reembolso/modelo.py 
  reembolso/motor.py tests/apoio.py tests/test_rn008_nota_fiscal.py 
  tests/test_casos_borda.py tests/test_rastreabilidade.py 
  specs/001-motor-reembolso/tasks.md
  git commit -m "feat(T-014): grupos por data e categoria e nota fiscal 
  obrigatória por data (RN-008)"

✻ Baked for 2m 3s · done 10:17 AM

※ recap: I'm implementing T-014 to T-016 one at a time. T-014 (nota fiscal por data, RN-008) is done and the suite is green with 113 tests. Next, you approve the commit command I gave, and then I start T-015.

❯ ok. Pode commitar.                                                            

⏺ Bash(git add reembolso/calculo.py reembolso/politica.py reembolso/modelo.py
      reembolso/motor.py tests/apoio.py tests/test_rn008_nota_fiscal.py
      tests/test_casos_borda.…)
  ⎿  03496df feat(T-014): grupos por data e categoria e nota fiscal obrigat
     ória por data (RN-008)

⏺ Commit 03496df feito. Seguindo para a T-015.

⏺ Bash(grep -n '"d-009"' -A6 exemplos/despesas-exemplo.json; cat
      tests/test_rn004_categoria.py | sed -n 1,25p; sed -n 1,30p
      tests/test_rn006_duplicatas.py; sed -n 1,30…)
  ⎿  86:      "id": "d-009",
     87-      "data": "2026-07-11",
     88-      "categoria": "transporte_urbano",
     … +114 lines (ctrl+o to expand)

⏺ Escrevo os testes do Aceite da T-015. Antes, levo o helper situacoes para
  apoio.py, porque vários arquivos vão usá-lo.

⏺ Bash(python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  OK
  ⎿  Updated tests/apoio.py +9
       5  import re
       6  import subprocess
       7  import sys
       8 +from decimal import Decimal                                    
       9  from pathlib import Path
      10  from typing import Any, Dict, List, Tuple, Union
      11 
     ...
      114      return {(g.data.isoformat(), g.categoria): g for g in resu
           ltado.grupos}
      115 
      116 
      117 +def situacoes(*despesas: Any) -> Dict[Tuple[str, str], Tuple[s
          +tr, Decimal]]:                                                
      118 +    """(data, categoria) → (situacao, valor_reembolsavel) de c
          +ada grupo."""                                                 
      119 +    return {                                                  
      120 +        chave: (g.situacao, g.valor_reembolsavel)             
      121 +        for chave, g in grupos(*despesas).items()             
      122 +    }                                                         
      123 +                                                              
      124 +                                                              
      125  def ids(grupo: Grupo) -> List[str]:
      126      """Ids das despesas do grupo, na ordem em que estão nele."
           ""
      127      return [d.id for d in grupo.despesas]
  ⎿  Updated tests/test_casos_borda.py +3 -11
      2 
      3  import unittest
      4  from decimal import Decimal
      5 -from typing import Any, Dict, Tuple                             
      5 
      6  from reembolso.modelo import AvaliacaoDespesa, EntradaInvalida,
         Motivo
      7  from tests.apoio import (
     ...
      14      numero,
      15      processar_entrada,
      16      processar_texto,
      17 +    situacoes,                                                 
      18  )
      19 
      20 
     ...
      300              [(1, ["categoria_nao_reconhecida", "fora_do_period
           o"])],
      301          )
      302 
      303 -    @staticmethod                                             
      304 -    def _situacoes(*despesas: Any) -> Dict[Tuple[str, str], Tu
          -ple[str, Any]]:                                               
      305 -        """(data, categoria) → (situacao, valor_reembolsavel) 
          -de cada grupo."""                                             
      306 -        return {                                              
      307 -            chave: (g.situacao, g.valor_reembolsavel)         
      308 -            for chave, g in grupos(*despesas).items()         
      309 -        }                                                     
      310 -                                                              
      303      def test_caso02_nota_em_100_01(self) -> None:
      304          self.assertEqual(
      313 -            self._situacoes(despesa(                          
      305 +            situacoes(despesa(                                
      306                  1, categoria="transporte_urbano", valor=numero
           ("100.01"),
      307                  tem_nota_fiscal=False)),
      308              {("2026-07-03", "transporte_urbano"):
     ...
      311 
      312      def test_caso03_soma_cruza_categorias(self) -> None:
      313          self.assertEqual(
      322 -            self._situacoes(                                  
      314 +            situacoes(                                        
      315                  despesa(1, categoria="alimentacao", valor=nume
           ro("50.00")),
      316                  despesa(2, categoria="transporte_urbano",
      317                          valor=numero("60.00"), tem_nota_fiscal
           =False),

⏺ Write(tests/test_rn009_limite_diario.py)
  ⎿  Wrote 60 lines to tests/test_rn009_limite_diario.py
       1 """RN-009 — Limite diário por data e categoria (AMB-001, AMB-002
         , AMB-007)."""
       2 
       3 import unittest
       4 from decimal import Decimal
       5 
       6 from tests.apoio import despesa, grupos, ids, numero, situacoes
       7 
       8 
       9 class TestRN009LimiteDiario(unittest.TestCase):
     … +51 lines (ctrl+o to expand)

  Searched for 1 pattern (ctrl+o to expand)

⏺ Agora os Aceites dependentes do limite, nos arquivos das RN de origem (RN-008,
  RN-004, RN-006, RN-007, RN-002).

⏺ Bash(python3 - <<'EOF'
      from pathlib import Path…)
  ⎿   tests/apoio.py                        |  9 +++++++++
      tests/test_casos_borda.py             | 14 +++-----------
      tests/test_rn002_formato_despesa.py   | 17 +++++++++++++++++
     … +5 lines (ctrl+o to expand)
  ⎿  Updated tests/test_rn002_formato_despesa.py +17
      1  """RN-002 — Formato de cada despesa (mensagens da tabela da RN-0
         07)."""
      2 
      3  import unittest
      4 +from decimal import Decimal                                     
      5  from typing import Any, List
      6 
      7  from reembolso.modelo import AvaliacaoDespesa, Motivo
     ...
       9      AUSENTE,
      10      despesa,
      11      entrada_com_despesas,
      12 +    ids,                                                       
      13      numero,
      14      processar_entrada,
      15  )
     ...
      155          self.assertMotivosDoValor(numero("-45.333"), [NEGATIVO
           , CASAS])
      156 
      157 
      158 +    def test_rn002_d009_negativo_nao_abate(self) -> None:     
      159 +        corrida = despesa(1, data="2026-07-11", categoria="tra
          +nsporte_urbano",                                              
      160 +                          valor=numero("80.00"))              
      161 +        d009 = despesa(9, data="2026-07-11", categoria="transp
          +orte_urbano",                                                 
      162 +                       descricao="Estorno de corrida cancelada
          +",                                                            
      163 +                       valor=numero("-45.00"), tem_nota_fiscal
          +=False)                                                       
      164 +        resultado = processar_entrada(entrada_com_despesas(cor
          +rida, d009))                                                  
      165 +        self.assertEqual(resultado.recusadas,                 
      166 +                         [AvaliacaoDespesa(2, "d-009", [NEGATI
          +VO])])                                                        
      167 +        [grupo] = resultado.grupos                            
      168 +        self.assertEqual(ids(grupo), ["d-001"])               
      169 +        self.assertEqual(grupo.valor_informado, Decimal("80.00
          +"))                                                           
      170 +        self.assertEqual(grupo.situacao, "integral")          
      171 +        self.assertEqual(grupo.valor_reembolsavel, Decimal("80
          +.00"))                                                        
      172 +                                                              
      173  if __name__ == "__main__":
      174      unittest.main()
  ⎿  Updated tests/test_rn004_categoria.py +10
       1  """RN-004 — Categoria reconhecida (AMB-013, AMB-021)."""
       2 
       3  import unittest
       4 +from decimal import Decimal                                    
       5 
       6  from reembolso.modelo import AvaliacaoDespesa, Motivo
       7  from tests.apoio import (
       8      avaliar_entrada,
       9      despesa,
      10      entrada_com_despesas,
      11 +    numero,                                                    
      12      processar_entrada,
      13 +    situacoes,                                                 
      14  )
      15 
      16 
     ...
      58          )
      59 
      60 
      61 +    def test_rn004_d014_maiusculas_grupo_alimentacao_60(self) -
         +> None:                                                        
      62 +        self.assertEqual(                                      
      63 +            situacoes(despesa(14, data="2026-07-31", categoria=
         +"ALIMENTACAO",                                                 
      64 +                              valor=numero("61.00"))),         
      65 +            {("2026-07-31", "alimentacao"): ("parcial", Decimal
         +("60.00"))},                                                   
      66 +        )                                                      
      67 +                                                               
      68  if __name__ == "__main__":
      69      unittest.main()
  ⎿  Updated tests/test_rn006_duplicatas.py +24 -1
       1  """RN-006 — Duplicatas (AMB-011, AMB-019, AMB-022, AMB-027; pla
          n DT-012)."""
       2 
       3  import unittest
       4 +from decimal import Decimal                                    
       5  from typing import Any, List
       6 
       7  from reembolso.modelo import AvaliacaoDespesa, Motivo
       7 -from tests.apoio import despesa, entrada_com_despesas, numero, 
         -processar_entrada                                              
       8 +from tests.apoio import (                                      
       9 +    despesa,                                                   
      10 +    entrada_com_despesas,                                      
      11 +    ids,                                                       
      12 +    numero,                                                    
      13 +    processar_entrada,                                         
      14 +)                                                              
      15 
      16 
      17  def recusadas(*despesas: Any) -> List[AvaliacaoDespesa]:
     ...
       84          )
       85 
       86 
       87 +    def test_rn006_d006_d007_data_reembolsa_54_90(self) -> Non
          +e:                                                            
       88 +        d006 = almoco(6, data="2026-07-09", valor=numero("54.9
          +0"))                                                          
       89 +        d007 = almoco(7, data="2026-07-09", valor=numero("54.9
          +0"))                                                          
       90 +        resultado = processar_entrada(entrada_com_despesas(d00
          +6, d007))                                                     
       91 +        self.assertEqual(                                     
       92 +            resultado.recusadas,                              
       93 +            [AvaliacaoDespesa(2, "d-007", [duplicata_de("d-006
          +")])],                                                        
       94 +        )                                                     
       95 +        [grupo] = resultado.grupos                            
       96 +        self.assertEqual(                                     
       97 +            (grupo.data.isoformat(), grupo.categoria, ids(grup
          +o)),                                                          
       98 +            ("2026-07-09", "alimentacao", ["d-006"]),         
       99 +        )                                                     
      100 +        self.assertEqual(grupo.situacao, "integral")          
      101 +        self.assertEqual(grupo.valor_reembolsavel, Decimal("54
          +.90"))                                                        
      102 +                                                              
      103  if __name__ == "__main__":
      104      unittest.main()
  ⎿  Updated tests/test_rn007_recusa_individual.py +15
      1  """RN-007 — Recusa individual: motivos, ordem e dependências (AM
         B-019)."""
      2 
      3  import unittest
      4 +from decimal import Decimal                                     
      5  from typing import Any, Dict, List
      6 
      7  from reembolso.modelo import AvaliacaoDespesa
     ...
       9      AUSENTE,
      10      despesa,
      11      entrada_com_despesas,
      12 +    ids,                                                       
      13      numero,
      14      processar_entrada,
      15  )
     ...
       90          })
       91 
       92 
       93 +    def test_rn007_coworking_fora_da_soma_almoco_60(self) -> N
          +one:                                                          
       94 +        almoco = despesa(1, valor=numero("60.00"), tem_nota_fi
          +scal=True)                                                    
       95 +        coworking = despesa(2, categoria="coworking", valor=nu
          +mero("50.00"),                                                
       96 +                            tem_nota_fiscal=False)            
       97 +        resultado = processar_entrada(entrada_com_despesas(alm
          +oco, coworking))                                              
       98 +        self.assertEqual([(a.posicao, codigos(a)) for a in res
          +ultado.recusadas],                                            
       99 +                         [(2, ["categoria_nao_reconhecida"])])
      100 +        [grupo] = resultado.grupos                            
      101 +        self.assertEqual(ids(grupo), ["d-001"])               
      102 +        self.assertEqual(grupo.valor_informado, Decimal("60.00
          +"))                                                           
      103 +        self.assertEqual(grupo.situacao, "integral")  # nenhum
          +a nota exigida                                                
      104 +        self.assertEqual(grupo.valor_reembolsavel, Decimal("60
          +.00"))                                                        
      105 +                                                              
      106  if __name__ == "__main__":
      107      unittest.main()
  ⎿  Updated tests/test_rn008_nota_fiscal.py +19 -1
      3  import unittest
      4  from decimal import Decimal
      5 
      6 -from tests.apoio import despesa, grupos, ids, numero            
      6 +from tests.apoio import despesa, grupos, ids, numero, situacoes 
      7 
      8 
      9  class TestRN008NotaFiscal(unittest.TestCase):
     ...
      56          self.assertEqual(grupo.valor_reembolsavel, Decimal("0.0
          0"))
      57 
      58 
      59 +    def test_rn008_0307_nota_exigida_e_presente_reembolsa_60(se
         +lf) -> None:                                                   
      60 +        self.assertEqual(                                      
      61 +            situacoes(                                         
      62 +                despesa(1, valor=numero("72.50"), tem_nota_fisc
         +al=True),                                                      
      63 +                despesa(2, valor=numero("38.00"), tem_nota_fisc
         +al=True),                                                      
      64 +            ),                                                 
      65 +            {("2026-07-03", "alimentacao"): ("parcial", Decimal
         +("60.00"))},                                                   
      66 +        )                                                      
      67 +                                                               
      68 +    def test_rn008_transporte_100_sem_nota_parcial_80(self) -> 
         +None:                                                          
      69 +        self.assertEqual(                                      
      70 +            situacoes(despesa(                                 
      71 +                1, categoria="transporte_urbano", valor=numero(
         +"100.00"),                                                     
      72 +                tem_nota_fiscal=False)),                       
      73 +            {("2026-07-03", "transporte_urbano"):              
      74 +                ("parcial", Decimal("80.00"))},                
      75 +        )                                                      
      76 +                                                               
      77  if __name__ == "__main__":
      78      unittest.main()

⏺ A inserção deixou o espaçamento errado: linha em branco a mais antes do teste
  novo e a menos antes do if __name__. Corrijo nos cinco arquivos.

⏺ Bash(python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  diff --git a/tests/test_rn002_formato_despesa.py b/tests/test_rn002_fo
     rmato_despesa.py
     index 8703ac1..29b3e1c 100644
     … +39 lines (ctrl+o to expand)
  ⎿  Updated tests/test_rn002_formato_despesa.py +1 -1
      154      def test_rn002_negativo_e_casas_nessa_ordem(self) -> None:
      155          self.assertMotivosDoValor(numero("-45.333"), [NEGATIVO
           , CASAS])
      156 
      157 -                                                              
      157      def test_rn002_d009_negativo_nao_abate(self) -> None:
      158          corrida = despesa(1, data="2026-07-11", categoria="tra
           nsporte_urbano",
      159                            valor=numero("80.00"))
     ...
      169          self.assertEqual(grupo.situacao, "integral")
      170          self.assertEqual(grupo.valor_reembolsavel, Decimal("80
           .00"))
      171 
      172 +                                                              
      173  if __name__ == "__main__":
      174      unittest.main()
  ⎿  Updated tests/test_rn004_categoria.py +1 -1
      57              [AvaliacaoDespesa(5, "d-005", [nao_reconhecida("cow
          orking")])],
      58          )
      59 
      60 -                                                               
      60      def test_rn004_d014_maiusculas_grupo_alimentacao_60(self) -
          > None:
      61          self.assertEqual(
      62              situacoes(despesa(14, data="2026-07-31", categoria=
          "ALIMENTACAO",
     ...
      64              {("2026-07-31", "alimentacao"): ("parcial", Decimal
          ("60.00"))},
      65          )
      66 
      67 +                                                               
      68  if __name__ == "__main__":
      69      unittest.main()
  ⎿  Updated tests/test_rn006_duplicatas.py +1 -1
      83               AvaliacaoDespesa(2, "d-002", negativo)],
      84          )
      85 
      86 -                                                               
      86      def test_rn006_d006_d007_data_reembolsa_54_90(self) -> None
          :
      87          d006 = almoco(6, data="2026-07-09", valor=numero("54.90
          "))
      88          d007 = almoco(7, data="2026-07-09", valor=numero("54.90
          "))
     ...
       99          self.assertEqual(grupo.situacao, "integral")
      100          self.assertEqual(grupo.valor_reembolsavel, Decimal("54
           .90"))
      101 
      102 +                                                              
      103  if __name__ == "__main__":
      104      unittest.main()
  ⎿  Updated tests/test_rn007_recusa_individual.py +1 -1
      89              "duplicata": "duplicata de d-001",
      90          })
      91 
      92 -                                                               
      92      def test_rn007_coworking_fora_da_soma_almoco_60(self) -> No
          ne:
      93          almoco = despesa(1, valor=numero("60.00"), tem_nota_fis
          cal=True)
      94          coworking = despesa(2, categoria="coworking", valor=num
          ero("50.00"),
     ...
      102          self.assertEqual(grupo.situacao, "integral")  # nenhum
           a nota exigida
      103          self.assertEqual(grupo.valor_reembolsavel, Decimal("60
           .00"))
      104 
      105 +                                                              
      106  if __name__ == "__main__":
      107      unittest.main()
  ⎿  Updated tests/test_rn008_nota_fiscal.py +1 -1
      55          self.assertEqual(grupo.situacao, "recusado")
      56          self.assertEqual(grupo.valor_reembolsavel, Decimal("0.0
          0"))
      57 
      58 -                                                               
      58      def test_rn008_0307_nota_exigida_e_presente_reembolsa_60(se
          lf) -> None:
      59          self.assertEqual(
      60              situacoes(
     ...
      73                  ("parcial", Decimal("80.00"))},
      74          )
      75 
      76 +                                                               
      77  if __name__ == "__main__":
      78      unittest.main()

⏺ Agora os casos 1, 5, 6, 7, 8, 9, 20 e 49 do §7.

⏺ Bash(python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  Ran 132 tests in 0.151s

     FAILED (failures=19, errors=1)
  ⎿  Updated tests/test_casos_borda.py +93
      332          self.assertEqual(g.situacao, "recusado")
      333          self.assertEqual(g.valor_reembolsavel, Decimal("0.00")
           )
      334 
      335 +    def test_caso01_nota_em_exatamente_100(self) -> None:     
      336 +        self.assertEqual(                                     
      337 +            situacoes(despesa(                                
      338 +                1, categoria="transporte_urbano", valor=numero
          +("100.00"),                                                   
      339 +                tem_nota_fiscal=False)),                      
      340 +            {("2026-07-03", "transporte_urbano"):             
      341 +                ("parcial", Decimal("80.00"))},               
      342 +        )                                                     
      343 +                                                              
      344 +    def test_caso05_recusada_fora_da_soma(self) -> None:      
      345 +        resultado = processar_entrada(entrada_com_despesas(   
      346 +            despesa(1, valor=numero("60.00")),                
      347 +            despesa(2, categoria="coworking", valor=numero("50
          +.00"),                                                        
      348 +                    tem_nota_fiscal=False),                   
      349 +        ))                                                    
      350 +        self.assertEqual([a.posicao for a in resultado.recusad
          +as], [2])                                                     
      351 +        [grupo] = resultado.grupos                            
      352 +        self.assertEqual(grupo.valor_informado, Decimal("60.00
          +"))                                                           
      353 +        self.assertEqual(                                     
      354 +            (grupo.situacao, grupo.valor_reembolsavel),       
      355 +            ("integral", Decimal("60.00")),                   
      356 +        )                                                     
      357 +                                                              
      358 +    def test_caso06_soma_no_limite(self) -> None:             
      359 +        self.assertEqual(                                     
      360 +            situacoes(despesa(1, valor=numero("60.00"))),     
      361 +            {("2026-07-03", "alimentacao"): ("integral", Decim
          +al("60.00"))},                                                
      362 +        )                                                     
      363 +                                                              
      364 +    def test_caso07_varios_itens_acima_do_limite(self) -> None
          +:                                                             
      365 +        resultado = processar_entrada(entrada_com_despesas(   
      366 +            despesa(1, valor=numero("40.00")),                
      367 +            despesa(2, valor=numero("30.00")),                
      368 +        ))                                                    
      369 +        self.assertEqual(resultado.recusadas, [])             
      370 +        [grupo] = resultado.grupos                            
      371 +        self.assertEqual(                                     
     … +59 lines (ctrl+o to expand)

⏺ Vermelho, como esperado: 19 falhas e 1 erro (limite ainda não existe).
  Implemento a RN-009.

⏺ Bash(python3 - <<'EOF'
      from pathlib import Path…)  ⎿  Ran 132 tests in 0.157s

     OK
     … +5 lines (ctrl+o to expand)
  ⎿  Updated reembolso/calculo.py +25 -7
      1 -"""§8, passos 8 e 9: grupos por data e categoria (RN-009, 1ª fra
        -se) e nota                                                      
      2 -fiscal por data (RN-008).                                       
      1 +"""§8, passos 8 e 9: nota fiscal por data (RN-008) e limite por 
        +data e                                                          
      2 +categoria (RN-009).                                             
      3 
      4  Núcleo puro. Recebe só despesas não recusadas individualmente (A
         MB-015).
      5 +RN-010 e RN-013 por ausência: nenhum ajuste por viagem nem por d
        +ia da semana.                                                   
      6  """
      7 
      8  from datetime import date
     ...
      12  from reembolso import politica
      13  from reembolso.modelo import DespesaValida, Grupo
      14 
      15 +_INTEGRAL = "integral"                                         
      16 +_PARCIAL = "parcial"                                           
      17  _RECUSADO = "recusado"
      18  _SEM_REEMBOLSO = Decimal("0.00")  # RN-008: grupo recusado reem
          bolsa R$ 0,00
      19 
     ...
      34      }
      35 
      36 
      37 +def _situacao(soma: Decimal, limite: Decimal) -> Tuple[str, Dec
         +imal]:                                                         
      38 +    """RN-009: até o limite (inclusive) reembolsa a soma; acima
         +, o limite                                                     
      39 +    (AMB-002)."""                                              
      40 +    if soma <= limite:                                         
      41 +        return _INTEGRAL, soma                                 
      42 +    return _PARCIAL, limite                                    
      43 +                                                               
      44 +                                                               
      45  def calcular(despesas: List[DespesaValida]) -> List[Grupo]:
      35 -    """Um grupo por data e categoria (RN-009); recusados pela R
         -N-008 (AMB-006)."""                                            
      46 +    """Um grupo por data e categoria (RN-009, AMB-001, AMB-007)
         +; recusados pela                                               
      47 +    RN-008 (AMB-006); os demais, limitados (RN-009)."""        
      48      por_chave: Dict[Tuple[date, str], List[DespesaValida]] = {}
      49      for despesa in despesas:
      50          por_chave.setdefault((despesa.data, despesa.categoria),
           []).append(
     ...
      52      recusadas = _datas_sem_nota_obrigatoria(despesas)
      53      grupos = []
      54      for (data, categoria), do_grupo in por_chave.items():
      43 -        recusado = data in recusadas                           
     … +19 lines (ctrl+o to expand)
  ⎿  Updated reembolso/modelo.py +4 -4
      63  class Grupo:
      64      """RN-009: despesas não recusadas de uma data e categoria.
      65 
      66 -    `situacao` e `valor_reembolsavel` ficam None quando a RN-00
         -8 não recusa a                                                 
      67 -    data: o limite (RN-009) entra na T-015; `justificativa`, na
         - T-017.                                                        
      66 +    `justificativa` entra na T-017.                            
      67      """
      68 
      69      data: date
      70      categoria: str                      # normalizada (RN-004)
      71      despesas: List[DespesaValida]       # na ordem da entrada
      72      valor_informado: Decimal            # soma dos valores do g
          rupo
      74 -    situacao: Optional[str]             # "recusado" (RN-008)  
      75 -    valor_reembolsavel: Optional[Decimal]                      
      73 +    limite: Decimal                     # RN-009               
      74 +    situacao: str                       # "integral" | "parcial
         +" | "recusado"                                                 
      75 +    valor_reembolsavel: Decimal                                
      76 
      77 
      78  @dataclass(frozen=True)
  ⎿  Updated reembolso/motor.py +2 -2
      10  def processar(
      11      documento: Union[ObjetoLido, Ilegivel],
      12  ) -> Union[EntradaInvalida, Processado]:
      13 -    """§8: passos 1 (RN-001), 2 a 7 (RN-002 a RN-007) e 8 (RN-0
         -08).                                                           
      13 +    """§8: passos 1 (RN-001), 2 a 7 (RN-002 a RN-007), 8 e 9 (R
         +N-008 a RN-010).                                               
      14 
      15 -    O passo 9 entra na T-015; o 10, nas tasks T-017 e T-018.   
      15 +    O passo 10 entra nas tasks T-017 e T-018.                  
      16      """
      17      if isinstance(documento, Ilegivel):
      18          return EntradaInvalida(erro=mensagens.ARQUIVO_ILEGIVEL)
            # RN-001, item 1
  ⎿  Updated specs/001-motor-reembolso/tasks.md +1 -1
      224      `test_caso04_soma_usa_valor_informado`
      225    - **Commit:**
      226 
      227 -- [ ] **T-015** — RN-009: limite diário por data e categoria  
      227 +- [x] **T-015** — RN-009: limite diário por data e categoria  
      228    - Entram também os itens de Aceite de RN anteriores que depe
           ndem do limite.
      229    - **Atende:** RN-009, AMB-001, AMB-002, AMB-007, AMB-026 (ex
           atidão), AMB-015;
      230      Aceites dependentes de RN-002, RN-004, RN-006, RN-007, RN-
           008; casos 1, 5, 6,
  ⎿  Updated tests/test_rastreabilidade.py +3 -4
      15  # IDs da spec ainda sem teste. Só encolhe: cada task tira os ID
          s que passou a
      16  # testar, no mesmo commit (tasks.md, "Regras deste arquivo").
      17  PENDENTES = [
      18 -    "RN-009", "RN-010", "RN-011", "RN-012", "RN-013",          
      19 -    "caso 1", "caso 5", "caso 6", "caso 7",                    
      20 -    "caso 8", "caso 9", "caso 10", "caso 11", "caso 20",       
      21 -    "caso 45", "caso 49", "caso 53", "caso 54",                
      18 +    "RN-010", "RN-011", "RN-012", "RN-013",                    
      19 +    "caso 10", "caso 11",                                      
      20 +    "caso 45", "caso 53", "caso 54",                           
      21  ]
      22 
      23 

⏺ Suíte verde. Confiro o comprimento das linhas nos arquivos que mudaram.

⏺ Bash(python3 -c "
      import sys…)
  ⎿  reembolso/modelo.py 52 80
     reembolso/motor.py 18 81
     tests/apoio.py 95 80
     … +24 lines (ctrl+o to expand)

⏺ Bash(sed -n 18p reembolso/motor.py; sed -n 95p tests/apoio.py; sed -n 97p
      tests/test_rn007_recusa_individual.py)
  ⎿          return EntradaInvalida(erro=mensagens.ARQUIVO_ILEGIVEL)  # RN-
     001, item 1
         """Dicionário (sem float) → texto JSON; numero() vira o número com
     … +3 lines (ctrl+o to expand)

⏺ Bash(python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  OK
  ⎿  Updated tests/test_rn007_recusa_individual.py +4 -2
       94          coworking = despesa(2, categoria="coworking", valor=nu
           mero("50.00"),
       95                              tem_nota_fiscal=False)
       96          resultado = processar_entrada(entrada_com_despesas(alm
           oco, coworking))
       97 -        self.assertEqual([(a.posicao, codigos(a)) for a in res
          -ultado.recusadas],                                            
       98 -                         [(2, ["categoria_nao_reconhecida"])])
       97 +        self.assertEqual(                                     
       98 +            [(a.posicao, codigos(a)) for a in resultado.recusa
          +das],                                                         
       99 +            [(2, ["categoria_nao_reconhecida"])],             
      100 +        )                                                     
      101          [grupo] = resultado.grupos
      102          self.assertEqual(ids(grupo), ["d-001"])
      103          self.assertEqual(grupo.valor_informado, Decimal("60.00
           "))

⏺ T-015 pronta para revisão.

  Testes criados (nomes exatos do Aceite):
  - tests/test_rn009_limite_diario.py (novo):
    test_rn009_dois_almocos_70_parcial_60,
    test_rn009_alimentacao_60_exatos_integral,
    test_rn009_d010_hospedagem_480_parcial_250,
    test_rn009_duas_hospedagens_mesma_data_um_grupo,
    test_rn009_limites_independentes_por_categoria
  - Aceites de regras anteriores que dependem do limite, cada um no arquivo da
    sua RN:
    - test_rn008_0307_nota_exigida_e_presente_reembolsa_60
    - test_rn008_transporte_100_sem_nota_parcial_80
    - test_rn004_d014_maiusculas_grupo_alimentacao_60
    - test_rn006_d006_d007_data_reembolsa_54_90
    - test_rn007_coworking_fora_da_soma_almoco_60
    - test_rn002_d009_negativo_nao_abate
  - tests/test_casos_borda.py: test_caso01_nota_em_exatamente_100,
    test_caso05_recusada_fora_da_soma, test_caso06_soma_no_limite,
    test_caso07_varios_itens_acima_do_limite,
    test_caso08_hospedagem_varias_diarias, test_caso09_duas_hospedagens,
    test_caso20_estorno_nao_abate, test_caso49_soma_exata_100_nao_exige_nota

  Suíte: 132 testes, todos OK. Antes da implementação, 19 falhavam e 1 dava
  erro.

  Arquivos tocados:
  - reembolso/calculo.py: aplica o limite aos grupos que a RN-008 não recusou.
    Soma até o limite, inclusive, dá integral; acima disso, parcial com o valor
    do limite.
  - reembolso/modelo.py: o Grupo ganha limite, e situacao e valor_reembolsavel
    deixam de aceitar None (era o provisório da T-014).
  - reembolso/motor.py: docstring atualizada.
  - tests/apoio.py: helper situacoes(), que saiu do test_casos_borda.py para ser
    usado nos outros arquivos também.
  - Testes: os arquivos de RN-002, 004, 006, 007, 008 e 009 e o
    test_casos_borda.py.
  - tests/test_rastreabilidade.py: RN-009 e os casos 1, 5, 6, 7, 8, 9, 20 e 49
    saíram de PENDENTES.
  - tasks.md: T-015 marcada [x].

  Uma montagem que vale você conferir: o Aceite da RN-002 diz que o d-009 "não
  abate nada", mas não diz de quê. No teste, coloquei uma corrida de R$ 80,00 na
  mesma data e categoria do d-009 (11/07, transporte). O d-009 é recusado, o
  grupo continua com valor_informado 80.00 e reembolsa 80.00. O caso 20 segue a
  mesma montagem.

  Se estiver ok, o commit é este:

  git add reembolso/calculo.py reembolso/modelo.py reembolso/motor.py 
  tests/apoio.py tests/test_rn009_limite_diario.py 
  tests/test_rn002_formato_despesa.py tests/test_rn004_categoria.py 
  tests/test_rn006_duplicatas.py tests/test_rn007_recusa_individual.py 
  tests/test_rn008_nota_fiscal.py tests/test_casos_borda.py 
  tests/test_rastreabilidade.py specs/001-motor-reembolso/tasks.md
  git commit -m "feat(T-015): limite diário por data e categoria (RN-009) e 
  Aceites dependentes do limite"

✻ Brewed for 1m 45s · done 10:27 AM

※ recap: Estamos implementando as tasks T-014 a T-016 do motor de reembolso. A T-014 já foi commitada, e a T-015 (limite diário) está pronta com a suíte verde; falta o seu ok para eu commitar e seguir para a T-016.

❯ ok                                                                            

⏺ Bash(git add reembolso/calculo.py reembolso/modelo.py reembolso/motor.py
      tests/apoio.py tests/test_rn009_limite_diario.py
      tests/test_rn002_formato_despesa.py tests/t…)
  ⎿  407fe8d feat(T-015): limite diário por data e categoria (RN-009) e Ace
     ites dependentes do limite

⏺ Commit 407fe8d feito. Seguindo para a T-016, que pela task só tem testes, sem
  código novo.

⏺ Bash(cat > tests/test_rn010_sem_ampliacao_viagem.py <<'EOF'
      """RN-010 — Sem ampliação de limites por viagem (AMB-008)."""…)
  ⎿  Saturday

     OK
     … +5 lines (ctrl+o to expand)
  ⎿  Updated specs/001-motor-reembolso/tasks.md +1 -1
      246      `test_caso20_estorno_nao_abate`, `test_caso49_soma_exata_1
           00_nao_exige_nota`
      247    - **Commit:**
      248 
      249 -- [ ] **T-016** — RN-010 e RN-013: sem ampliação por viagem, d
          -ia da semana indiferente                                      
      249 +- [x] **T-016** — RN-010 e RN-013: sem ampliação por viagem, d
          +ia da semana indiferente                                      
      250    - Regras por ausência: nenhum código novo, só testes (`test(
           T-016)`).
      251    - **Atende:** RN-010, RN-013, AMB-008, AMB-010; casos 10, 11
      252    - **Aceite:** `test_rn010_hospedagem_nao_amplia_alimentacao`
           ,
  ⎿  Updated tests/test_casos_borda.py +15
      425              },
      426          )
      427 
      428 +    def test_caso10_viagem_nao_amplia(self) -> None:          
      429 +        self.assertEqual(                                     
      430 +            situacoes(                                        
      431 +                despesa(1, categoria="hospedagem", valor=numer
          +o("200.00")),                                                 
      432 +                despesa(2, categoria="alimentacao", valor=nume
          +ro("85.00")),                                                 
      433 +            )[("2026-07-03", "alimentacao")],                 
      434 +            ("parcial", Decimal("60.00")),                    
      435 +        )                                                     
      436 +                                                              
      437 +    def test_caso11_fim_de_semana(self) -> None:              
      438 +        self.assertEqual(                                     
      439 +            situacoes(despesa(1, data="2026-07-18", valor=nume
          +ro("47.20"))),                                                
      440 +            {("2026-07-18", "alimentacao"): ("integral", Decim
          +al("47.20"))},                                                
      441 +        )                                                     
      442 +                                                              
      443 
      444  if __name__ == "__main__":
      445      unittest.main()
  ⎿  Updated tests/test_rastreabilidade.py +1 -2
      15  # IDs da spec ainda sem teste. Só encolhe: cada task tira os ID
          s que passou a
      16  # testar, no mesmo commit (tasks.md, "Regras deste arquivo").
      17  PENDENTES = [
      18 -    "RN-010", "RN-011", "RN-012", "RN-013",                    
      19 -    "caso 10", "caso 11",                                      
      18 +    "RN-011", "RN-012",                                        
      19      "caso 45", "caso 53", "caso 54",
      20  ]
      21 
  ⎿  Created tests/test_rn010_sem_ampliacao_viagem.py +44
       1 +"""RN-010 — Sem ampliação de limites por viagem (AMB-008)."""  
       2 +                                                               
       3 +import unittest                                                
       4 +from decimal import Decimal                                    
       5 +                                                               
       6 +from reembolso import politica                                 
       7 +from tests.apoio import despesa, numero, situacoes             
       8 +                                                               
       9 +                                                               
      10 +class TestRN010SemAmpliacaoViagem(unittest.TestCase):          
      11 +    def test_rn010_hospedagem_nao_amplia_alimentacao(self) -> N
         +one:                                                           
      12 +        self.assertEqual(                                      
      13 +            situacoes(                                         
      14 +                despesa(1, categoria="hospedagem", valor=numero
         +("200.00")),                                                   
      15 +                despesa(2, categoria="alimentacao", valor=numer
         +o("85.00")),                                                   
      16 +            ),                                                 
      17 +            {                                                  
      18 +                ("2026-07-03", "hospedagem"): ("integral", Deci
         +mal("200.00")),                                                
      19 +                ("2026-07-03", "alimentacao"): ("parcial", Deci
         +mal("60.00")),                                                 
      20 +            },                                                 
      21 +        )                                                      
      22 +                                                               
      23 +    def test_rn010_politica_sem_ampliacao(self) -> None:       
      24 +        """Plan §4: nenhuma constante nem parâmetro de ampliaçã
         +o."""                                                          
      25 +        publicos = {                                           
      26 +            nome for nome in vars(politica)                    
      27 +            if not nome.startswith("_") and nome != "Decimal"  
      28 +        }                                                      
      29 +        self.assertEqual(                                      
      30 +            publicos,                                          
      31 +            {"LIMITE_DIARIO", "CATEGORIAS_ACEITAS", "LIMIAR_NOT
         +A_FISCAL"},                                                    
      32 +        )                                                      
      33 +        self.assertEqual(                                      
      34 +            politica.LIMITE_DIARIO,                            
      35 +            {                                                  
      36 +                "alimentacao": Decimal("60.00"),               
      37 +                "transporte_urbano": Decimal("80.00"),         
      38 +                "hospedagem": Decimal("250.00"),               
      39 +            },                                                 
      40 +        )                                                      
     … +4 lines (ctrl+o to expand)
  ⎿  Created tests/test_rn013_dia_da_semana.py +20
       1 +"""RN-013 — Dia da semana e feriados não importam (AMB-010)."""
       2 +                                                               
       3 +import unittest                                                
       4 +from decimal import Decimal                                    
       5 +                                                               
       6 +from tests.apoio import despesa, numero, situacoes             
       7 +                                                               
       8 +                                                               
       9 +class TestRN013DiaDaSemana(unittest.TestCase):                 
      10 +    def test_rn013_d012_sabado_integral(self) -> None:         
      11 +        self.assertEqual(                                      
      12 +            situacoes(despesa(12, data="2026-07-18",           
      13 +                              descricao="Almoco de sabado - pla
         +ntao",                                                         
      14 +                              valor=numero("47.20"))),         
      15 +            {("2026-07-18", "alimentacao"): ("integral", Decima
         +l("47.20"))},                                                  
      16 +        )                                                      
      17 +                                                               
      18 +                                                               
      19 +if __name__ == "__main__":                                     
      20 +    unittest.main()                                            

⏺ Os testes de ausência já passam; agora faço uma mutação rápida (limite de
  alimentação 60 → 90) para confirmar que eles conseguem falhar, e depois
  restauro e limpo o cache .pyc. · summary

⏺ Bash(cp reembolso/politica.py
      /private/tmp/claude-501/-Users-geanbrandao-IdeaProjects-sdd-desafio/5574f8
      f8-27ec-4070-9ceb-5db861024465/scratchpad/politica.bak && sed…)
  ⎿  FAIL: test_rn010_hospedagem_nao_amplia_alimentacao (tests.test_rn010_s
     em_ampliacao_viagem.TestRN010SemAmpliacaoViagem)
     FAIL: test_rn010_politica_sem_ampliacao (tests.test_rn010_sem_ampliaca
     … +8 lines (ctrl+o to expand)

⏺ T-016 pronta para revisão. Como a task previa, não tem código novo, só testes.

  Testes criados (nomes exatos do Aceite):
  - tests/test_rn010_sem_ampliacao_viagem.py (novo):
    - test_rn010_hospedagem_nao_amplia_alimentacao: hospedagem de R$ 200,00 e
      alimentação de R$ 85,00 na mesma data, com nota. A alimentação fica
      parcial com R$ 60,00, e não R$ 90,00.
    - test_rn010_politica_sem_ampliacao: confere que politica.py só tem
      LIMITE_DIARIO, CATEGORIAS_ACEITAS e LIMIAR_NOTA_FISCAL, e que os limites
      são 60/80/250. Uma constante de ampliação criada depois quebra esse teste.
  - tests/test_rn013_dia_da_semana.py (novo): test_rn013_d012_sabado_integral.
    Conferi que 2026-07-18 cai num sábado.
  - tests/test_casos_borda.py: test_caso10_viagem_nao_amplia,
    test_caso11_fim_de_semana

  Suíte: 137 testes, todos OK.

  Checagem de que os testes conseguem falhar: mudei por um momento o limite de
  alimentação para R$ 90,00, que é a "ampliação de 50%". Os dois testes da
  RN-010 e o do caso 10 falharam. Depois restaurei o arquivo e apaguei o cache
  .pyc; reembolso/ está sem nenhuma alteração.

  Arquivos tocados: os dois arquivos de teste novos, tests/test_casos_borda.py,
  tests/test_rastreabilidade.py (RN-010, RN-013 e os casos 10 e 11 saíram de
  PENDENTES) e tasks.md (T-016 marcada [x]).

  Um conflito de convenção: seu prompt pede commit feat(T-NNN), mas a T-016 no
  tasks.md diz test(T-016), porque o commit não tem código. Sugiro seguir o
  tasks.md:

  git add tests/test_rn010_sem_ampliacao_viagem.py 
  tests/test_rn013_dia_da_semana.py tests/test_casos_borda.py 
  tests/test_rastreabilidade.py specs/001-motor-reembolso/tasks.md
  git commit -m "test(T-016): sem ampliação por viagem (RN-010) e dia da semana 
  indiferente (RN-013)"

  Commito assim ou prefere feat(T-016)?

✻ Baked for 37s · done 10:38 AM

❯ Pode ser.                                                                     

⏺ Bash(git add tests/test_rn010_sem_ampliacao_viagem.py
      tests/test_rn013_dia_da_semana.py tests/test_casos_borda.py
      tests/test_rastreabilidade.py specs/001-motor-reemb…)
  ⎿  f369830 test(T-016): sem ampliação por viagem (RN-010) e dia da semana
      indiferente (RN-013)
     407fe8d feat(T-015): limite diário por data e categoria (RN-009) e Ace
     … +5 lines (ctrl+o to expand)

⏺ Agora o commit docs(tasks) com os hashes das três tasks.

⏺ Bash(python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  diff --git a/specs/001-motor-reembolso/tasks.md b/specs/001-motor-reem
     bolso/tasks.md
     index 3e3dc51..e828335 100644
     … +29 lines (ctrl+o to expand)
  ⎿  Updated specs/001-motor-reembolso/tasks.md +3 -3
      222      `test_rn008_d013_hospedagem_sem_nota_recusado`,
      223      `test_caso02_nota_em_100_01`, `test_caso03_soma_cruza_cate
           gorias`,
      224      `test_caso04_soma_usa_valor_informado`
      225 -  - **Commit:**                                               
      225 +  - **Commit:** `03496df`                                     
      226 
      227  - [x] **T-015** — RN-009: limite diário por data e categoria
      228    - Entram também os itens de Aceite de RN anteriores que depe
           ndem do limite.
     ...
      244      `test_caso06_soma_no_limite`, `test_caso07_varios_itens_ac
           ima_do_limite`,
      245      `test_caso08_hospedagem_varias_diarias`, `test_caso09_duas
           _hospedagens`,
      246      `test_caso20_estorno_nao_abate`, `test_caso49_soma_exata_1
           00_nao_exige_nota`
      247 -  - **Commit:**                                               
      247 +  - **Commit:** `407fe8d`                                     
      248 
      249  - [x] **T-016** — RN-010 e RN-013: sem ampliação por viagem, d
           ia da semana indiferente
      250    - Regras por ausência: nenhum código novo, só testes (`test(
           T-016)`).
     ...
      252    - **Aceite:** `test_rn010_hospedagem_nao_amplia_alimentacao`
           ,
      253      `test_rn010_politica_sem_ampliacao`, `test_rn013_d012_saba
           do_integral`,
      254      `test_caso10_viagem_nao_amplia`, `test_caso11_fim_de_seman
           a`
      255 -  - **Commit:**                                               
      255 +  - **Commit:** `f369830`                                     
      256 
      257  ## Fase 3 — Saída
      258 

⏺ Diff conferido e suíte verde. Este é o último commit da sessão:

⏺ Bash(git add specs/001-motor-reembolso/tasks.md && git commit -q -m
      "docs(tasks): registra hashes dos commits de T-014 a T-016" && git log
      --oneline -1 && git status…)
  ⎿  29e1ba2 docs(tasks): registra hashes dos commits de T-014 a T-016

⏺ T-014, T-015 e T-016 estão commitadas, e a suíte passa inteira com
  /usr/bin/python3 -m unittest (137 testes).

  ┌─────────┬────────────────────────────────────────────────────────────────┐
  │ Commit  │                          O que entrou                          │
  ├─────────┼────────────────────────────────────────────────────────────────┤
  │ 03496df │ feat(T-014): grupos por data e categoria e nota fiscal         │
  │         │ obrigatória por data (RN-008)                                  │
  ├─────────┼────────────────────────────────────────────────────────────────┤
  │ 407fe8d │ feat(T-015): limite diário por data e categoria (RN-009) e os  │
  │         │ Aceites de regras anteriores que dependiam dele                │
  ├─────────┼────────────────────────────────────────────────────────────────┤
  │ f369830 │ test(T-016): sem ampliação por viagem (RN-010) e dia da semana │
  │         │  indiferente (RN-013)                                          │
  ├─────────┼────────────────────────────────────────────────────────────────┤
  │ 29e1ba2 │ docs(tasks): hashes dos três commits no tasks.md               │
  └─────────┴────────────────────────────────────────────────────────────────┘

  Ainda ficam em PENDENTES: RN-011, RN-012 e os casos 45, 53 e 54. Eles entram
  nas T-017, T-018 e T-021. A sessão não criou nenhuma regra nova, então não
  houve entrada no DECISIONS.md.

  Para fechar a sessão, rode:

  /export docs/sessions/09-impl-calculo.md

  E depois commite o export:

  git add docs/sessions/09-impl-calculo.md
  git commit -m "docs(sessions): exporta sessão 09 — implementação do cálculo 
  (T-014 a T-016)"

✻ Worked for 15s · done 10:39 AM

※ recap: A sessão 09 implementava as tasks T-014 a T-016 do motor de reembolso, e as três estão commitadas com a suíte verde. Falta você rodar /export docs/sessions/09-impl-calculo.md e fazer o commit docs(sessions).