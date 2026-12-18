▗ ▗   ▖ ▖  Claude Code v2.1.326
           Opus 5.5 · Claude Pro
 ▘▘   ▝▝   ~/IdeaProjects/sdd-desafio


❯ /clear                                                                        

❯ Leia CLAUDE.md, specs/001-motor-reembolso/tasks.md e plan.md, e as seções da  
  spec                                                                          
    citadas em "Atende" das tasks T-032 a T-034. Não leia docs/sessions/ nem    
    docs/ORQUESTRACAO.md.                                                       
                                                                                
    Objetivo: implementar as tasks T-032 a T-034, uma por vez, na ordem.        
                                                                                
    Para cada task:                                                             
  1. Escreva primeiro os testes do "Aceite", com os nomes exatos, a partir da   
  spec                                                                          
     (os números do Aceite das RN e do §7), não a partir do código. Aplique os  
  itens                                                                         
     "Muda" e "Substitui" da task.                                              
  2. Implemente o mínimo para passar. Tire os IDs da task de PENDENTES e o      
     expectedFailure que a task indicar.                                        
  3. Rode /usr/bin/python3 -m unittest. A suíte inteira precisa estar verde.    
  4. Pare e me mostre: testes criados ou mudados, resultado da suíte e arquivos 
     tocados. Só commite com meu ok, com o prefixo que o tasks.md indica para a 
     task, junto com o [x] dela.                                                
                                                                                
    Ao fim da T-033, rode o comando do README para os três arquivos de despesas 
  do                                                                            
    §4.3 e me mostre o total de cada um ao lado do total da spec.               
                                                                                
    Se um teste do Aceite contradiz a spec, se a spec não basta para decidir um 
    comportamento ou se o plan não funciona como descrito, pare e me diga antes 
  de                                                                            
    escolher. Regra nova é bug de spec e vai para o DECISIONS.md primeiro.      
                                                                                
    No fim: um commit docs(tasks) preenchendo os hashes das tasks da sessão. Me 
  lembre                                                                        
    do /export docs/sessions/15-impl-envelope-saida-readme.md e do commit       
    docs(sessions).                                                             

⏺ Vou ler os arquivos indicados.

  Searched for 2 patterns, read 4 files, listed 1 directory (ctrl+o to expand)

⏺ Ainda lendo: tenho tasks, plan e §4 da spec; agora leio RN-011, RN-012,
  AMB-023/038, os casos 75/76 e o §9, e em seguida o código e os testes atuais.

⏺ Bash(S=specs/001-motor-reembolso/spec.md; sed -n 684,713p $S; echo ----; sed
      -n 1033,1042p $S; echo ----; sed -n 1095,1116p $S; echo ----; sed -n
      1183,1200p $S; echo…)
  ⎿  ### RN-011 — Reembolso informado por grupo, com justificativa

     **Regra:** o valor reembolsável é informado por grupo (data e categori
     … +202 lines (ctrl+o to expand)

⏺ Agora o código e os testes atuais que a T-032 toca.

  Searched for 2 patterns, listed 1 directory (ctrl+o to expand)

⏺ Bash(sed -n 44,64p reembolso/cambio.py; cat tests/test_invariantes.py | head
      -80; cat tests/test_rn012_total_completude.py)
  ⎿  def _objeto(valor: Any, lugar: str) -> ObjetoLido:
         if valor is None:  # nulo conta como ausente (AMB-020)
             raise _Problema(lugar, mensagens.PROBLEMA_AUSENTE)
     … +209 lines (ctrl+o to expand)

  Searched for 1 pattern (ctrl+o to expand)

⏺ Tenho o contexto para a T-032; vou escrever os testes do Aceite, com um
  cambio_usado opcional nos helpers do apoio.py para cobrir a taxa do §4.4. 
  · summary

⏺ Bash(python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  Updated tests/apoio.py +19 -6
      52 
      53  def processar_texto(
      54      texto: str, politica_usada: Optional[politica.Politica] = N
          one,
      55 +    cambio_usado: Optional[cambio.Cambio] = None,              
      56  ) -> Union[EntradaInvalida, Processado]:
      57      """Lê o texto como o arquivo seria lido e chama o motor, se
          m disco.
      58 
      58 -    `politica_usada`: política montada em texto quando o Aceite
         - pede outra;                                                   
      59 -    sem ela, a padrão.                                         
      59 +    `politica_usada` e `cambio_usado`: montados em texto quando
         + o Aceite pede                                                 
      60 +    outros; sem eles, os padrão.                               
      61      """
      62      return motor.processar(
      62 -        ler_texto(texto), politica_usada or POLITICA, CAMBIO)  
      63 +        ler_texto(texto), politica_usada or POLITICA, cambio_us
         +ado or CAMBIO)                                                 
      64 
      65 
      66  # Entrada válida pela RN-001 (formato do §4.1), base para os te
          stes mudarem um
     ...
      151  def processar_entrada(
      152      entrada: Dict[str, Any],
      153      politica_usada: Optional[politica.Politica] = None,
      154 +    cambio_usado: Optional[cambio.Cambio] = None,             
      155  ) -> Union[EntradaInvalida, Processado]:
      156      """Entrada montada em dicionário (sem float) → texto JSON 
           → motor."""
      155 -    return processar_texto(_texto_json(entrada), politica_usad
          -a)                                                            
      157 +    return processar_texto(_texto_json(entrada), politica_usad
          +a, cambio_usado)                                              
      158 
      159 
      160  def politica_de(texto: str) -> politica.Politica:
     ...
      164      return lida
      165 
      166 
      165 -def gravado(*despesas: Any, centro_custo: Optional[str] = None
          -) -> bytes:                                                   
      167 +def cambio_de(texto: str) -> cambio.Cambio:                   
      168 +    """Câmbio montado em texto JSON (plan §6), já validado."""
      169 +    lido = cambio.validar(ler_texto(texto))                   
      170 +    assert isinstance(lido, cambio.Cambio), lido              
      171 +    return lido                                               
      172 +                                                              
      173 +                                                              
     … +12 lines (ctrl+o to expand)

⏺ Agora os testes da RN-011 (Muda + três novos):

⏺ Bash(python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  98:AUSENTE = object()  # marcador: em despesa(), retira o campo
     104:    Um campo com valor AUSENTE é retirado da despesa.
     110:        if valor is AUSENTE:
  ⎿  Updated tests/test_rn011_justificativa.py +36 -1
      3 
      4  import unittest
      5  from decimal import Decimal
      6 +from typing import Any, Dict                                    
      7 
      8  from tests.apoio import despesa, gravado, grupos, lido, numero
      9 
     ...
       69          for item in grupo["despesas"]:
       70              with self.subTest(id=item["id"]):
       71                  self.assertEqual(
       71 -                    list(item), ["id", "descricao", "valor", "
          -tem_nota_fiscal"])                                            
       72 +                    list(item),                               
       73 +                    ["id", "descricao", "valor", "moeda", "val
          +or_em_reais",                                                 
       74 +                     "tem_nota_fiscal"])                      
       75          self.assertEqual(grupo["valor_reembolsavel"], Decimal(
           "60.00"))
       76 
       77 +    def _despesa_na_saida(self, item: Dict[str, Any]) -> Any: 
       78 +        """A despesa do único grupo da saída, chaves na ordem 
          +(AMB-038)."""                                                 
       79 +        [grupo] = lido(gravado(item, centro_custo="CC-COMERCIA
          +L"))["grupos"]                                                
       80 +        [saida] = grupo["despesas"]                           
       81 +        return saida                                          
       82 +                                                              
       83 +    def test_rn011_e002_eur_taxa_e_valor_em_reais(self) -> Non
          +e:                                                            
       84 +        saida = self._despesa_na_saida(despesa(               
       85 +            2, data="2026-07-14", valor=numero("22.00"), moeda
          +="EUR"))                                                      
       86 +        self.assertEqual(list(saida.items())[2:7], [          
       87 +            ("valor", Decimal("22.00")), ("moeda", "EUR"),    
       88 +            ("taxa", Decimal("5.93")), ("data_taxa", "2026-07-
          +14"),                                                         
       89 +            ("valor_em_reais", Decimal("130.46")),            
       90 +        ])                                                    
       91 +                                                              
       92 +    def test_rn011_e004_sabado_taxa_de_sexta(self) -> None:   
       93 +        saida = self._despesa_na_saida(despesa(               
       94 +            4, data="2026-07-18", valor=numero("30.00"), moeda
          +="EUR"))                                                      
       95 +        self.assertEqual(                                     
       96 +            (saida["taxa"], saida["data_taxa"], saida["valor_e
          +m_reais"]),                                                   
       97 +            (Decimal("5.96"), "2026-07-17", Decimal("178.80"))
          +)                                                             
       98 +                                                              
       99 +    def test_rn011_e010_sem_moeda_brl_sem_taxa(self) -> None: 
      100 +        saida = self._despesa_na_saida(despesa(               
     … +11 lines (ctrl+o to expand)

⏺ Agora os casos 75/76 e o test_dt007_taxa_como_no_arquivo:

⏺ Bash(sed -n 1,40p tests/test_casos_borda.py; grep -n "def test_caso74" -A20
      tests/test_casos_borda.py; grep -n "def test_caso77"
      tests/test_casos_borda.py)
  ⎿  """§7 da spec — um teste por caso de borda (casos 1 a 51 e 59 a 79).""
     "
     … +59 lines (ctrl+o to expand)

⏺ Bash(python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  - ['id', 'descricao', 'valor', 'tem_nota_fiscal']
     + ['id', 'descricao', 'valor', 'moeda', 'valor_em_reais', 'tem_nota_fi
     scal']
     … +27 lines (ctrl+o to expand)
  ⎿  Updated tests/test_casos_borda.py +21
      17      despesa,
      18      entrada_com_despesas,
      19      entrada_valida,
      20 +    gravado,                                                   
      21      grupos,
      22 +    lido,                                                      
      23      numero,
      24      processar_entrada,
      25      processar_texto,
     ...
      636              1, "d-001", [Motivo("tipo_invalido",
      637                                  "campo 'moeda' com tipo inváli
           do")])])
      638 
      639 +    def test_caso75_despesa_estrangeira_na_saida(self) -> None
          +:                                                             
      640 +        [grupo] = lido(gravado(despesa(                       
      641 +            4, data="2026-07-18", moeda="EUR", valor=numero("3
          +0.00"))))["grupos"]                                           
      642 +        [saida] = grupo["despesas"]                           
      643 +        self.assertEqual(                                     
      644 +            (saida["moeda"], saida["taxa"], saida["data_taxa"]
          +,                                                             
      645 +             saida["valor_em_reais"]),                        
      646 +            ("EUR", Decimal("5.96"), "2026-07-17", Decimal("17
          +8.80")),                                                      
      647 +        )                                                     
      648 +        self.assertEqual(grupo["valor_informado"], Decimal("17
          +8.80"))                                                       
      649 +                                                              
      650 +    def test_caso76_despesa_em_reais_na_saida(self) -> None:  
      651 +        [grupo] = lido(gravado(despesa(1, valor=numero("45.00"
          +))))["grupos"]                                                
      652 +        [saida] = grupo["despesas"]                           
      653 +        self.assertEqual(saida["moeda"], "BRL")               
      654 +        self.assertEqual(saida["valor_em_reais"], saida["valor
          +"])                                                           
      655 +        self.assertNotIn("taxa", saida)                       
      656 +        self.assertNotIn("data_taxa", saida)                  
      657 +                                                              
      658      def test_caso77_tabela_padrao_na_saida(self) -> None:
      659          resultado = processar_entrada(entrada_com_despesas(
      660              despesa(1),
  ⎿  Updated tests/test_escrita.py +14 -1
      3 
      4  import unittest
      5 
      6 -from tests.apoio import despesa, gravado, lido, numero          
      6 +from tests.apoio import cambio_de, despesa, gravado, lido, numer
        +o                                                               
      7 
      8 
      9  class TestDT007Escrita(unittest.TestCase):
     ...
      45              with self.subTest(trecho=trecho):
      46                  self.assertIn(trecho, texto)
      47 
      48 +    def test_dt007_taxa_como_no_arquivo(self) -> None:         
      49 +        # §4.3: a `taxa` não é valor monetário; sai como no câm
         +bio, mesmo com                                                 
      50 +        # mais ou menos de duas casas.                         
      51 +        outro = cambio_de('{"taxas": {"2026-07-03": '          
      52 +                          '{"EUR": 5.9312, "USD": 5.4}}}')     
      53 +        texto = gravado(                                       
      54 +            despesa(1, moeda="EUR", valor=numero("10.00")),    
      55 +            despesa(2, moeda="USD", valor=numero("10.00")),    
      56 +            cambio_usado=outro,                                
      57 +        ).decode("utf-8")                                      
      58 +        self.assertIn('"taxa": 5.9312,', texto)                
      59 +        self.assertIn('"taxa": 5.4,', texto)                   
      60 +                                                               
      61      def test_dt007_chaves_na_ordem_e_utf8(self) -> None:
      62          conteudo = gravado(
      63              despesa(1, valor=numero("101.00"), tem_nota_fiscal=
          False),
  ⎿  Updated tests/test_exemplo.py -1
      25 
      26 
      27  class TestExemplo(unittest.TestCase):
      28 -    @unittest.expectedFailure  # spec 1.2 (D-031); passa na T-0
         -32                                                             
      28      def test_exemplo_saida_igual_secao_4_3(self) -> None:
      29          with tempfile.TemporaryDirectory() as pasta:
      30              saida = Path(pasta) / "resultado.json"
  ⎿  Updated tests/test_rastreabilidade.py +1 -3
      15 
      16  # IDs da spec ainda sem teste. Só encolhe: cada task tira os ID
          s que passou a
      17  # testar, no mesmo commit (tasks.md, "Regras deste arquivo").
      18 -PENDENTES: List[str] = (                                       
      19 -    ["caso 75", "caso 76"]                                     
      20 -)                                                              
      18 +PENDENTES: List[str] = []                                      
      19 
      20 
      21  def _secao(texto: str, inicio: str, fim: str) -> str:

⏺ Bash(/usr/bin/python3 -m unittest 2>&1 | grep -E "^(FAIL|ERROR):")
  ⎿  ERROR: test_caso75_despesa_estrangeira_na_saida (tests.test_casos_bord
     a.TestCasosBorda)
     ERROR: test_caso76_despesa_em_reais_na_saida (tests.test_casos_borda.T
     … +15 lines (ctrl+o to expand)

⏺ Vermelho pelos motivos esperados (campos ainda ausentes). Agora a
  implementação em escrita._despesa:

⏺ Update(reembolso/escrita.py)
  ⎿  Added 10 lines, removed 3 lines
      17 
      18 
      19  def _despesa(despesa: DespesaValida) -> Dict[str, Any]:
      20 -    """§4.3, RN-011: campos como vieram, sem valor reembolsável
         - próprio."""                                                   
      21 -    return {                                                   
      20 +    """§4.3, RN-011: campos na ordem da AMB-038, sem valor reem
         +bolsável                                                       
      21 +    próprio; `taxa` como no arquivo de câmbio (DT-007)."""     
      22 +    saida: Dict[str, Any] = {                                  
      23          "id": despesa.id,
      24          "descricao": despesa.descricao,
      25          "valor": NumeroLido(despesa.valor_literal),
      25 -        "tem_nota_fiscal": despesa.tem_nota_fiscal,            
      26 +        "moeda": despesa.moeda,                                
      27      }
      28 +    if despesa.taxa is not None:  # só fora de BRL (AMB-038)   
      29 +        saida["taxa"] = NumeroLido(despesa.taxa.literal)       
      30 +        saida["data_taxa"] = despesa.taxa.data.isoformat()     
      31 +    saida["valor_em_reais"] = despesa.valor_em_reais           
      32 +    saida["tem_nota_fiscal"] = despesa.tem_nota_fiscal         
      33 +    return saida                                               
      34 
      35 
      36  def _grupo(grupo: Grupo) -> Dict[str, Any]:

⏺ Bash(/usr/bin/python3 -m unittest 2>&1 | grep -E
      "^(FAIL|ERROR):|^Ran|^OK|^FAILED")
  ⎿  Ran 248 tests in 1.992s
     OK

⏺ Bash(sed -i '' 's/        return valor.literal  # `valor` como veio (§4.3)/
          return valor.literal  # `valor` e `taxa` como vieram (§4.3)/'
      reembolso/escrita.py…)
  ⎿  OK
      M reembolso/escrita.py
      M tests/apoio.py
     … +14 lines (ctrl+o to expand)
  ⎿  Updated reembolso/escrita.py +1 -1
      92      if isinstance(valor, Decimal):
      93          return "{:.2f}".format(valor)  # até duas casas no núcl
          eo (DT-003)
      94      if isinstance(valor, NumeroLido):
      95 -        return valor.literal  # `valor` como veio (§4.3)       
      95 +        return valor.literal  # `valor` e `taxa` como vieram (§
         +4.3)                                                           
      96      if isinstance(valor, dict):
      97          return _itens(
      98              [json.dumps(k, ensure_ascii=False) + ": " + _json(v
          , nivel + 1)

⏺ A T-032 está pronta e a suíte inteira passa. Não commitei nada: preciso do seu
  ok.

  T-032: RN-011, despesa do grupo com moeda, taxa, data da taxa e valor em reais

  Testes mudados (Muda)
  - test_rn011_grupo_sem_valor_individual: as chaves esperadas agora são id, 
    descricao, valor, moeda, valor_em_reais, tem_nota_fiscal (D-027).
  - test_exemplo_saida_igual_secao_4_3: perdeu o @expectedFailure e passa
    comparando com o primeiro bloco do §4.3 (total 238.10).

  Testes novos (Aceite, com os números da spec)

  ┌───────────────────────────────────────────┬──────────────────────────────┐
  │                   Teste                   │           Confere            │
  ├───────────────────────────────────────────┼──────────────────────────────┤
  │                                           │ valor 22.00, moeda EUR, taxa │
  │ test_rn011_e002_eur_taxa_e_valor_em_reais │  5.93, data_taxa 2026-07-14, │
  │                                           │  valor_em_reais 130.46,      │
  │                                           │ nesta ordem (CC-COMERCIAL)   │
  ├───────────────────────────────────────────┼──────────────────────────────┤
  │                                           │ taxa 5.96, data_taxa         │
  │ test_rn011_e004_sabado_taxa_de_sexta      │ 2026-07-17, valor_em_reais   │
  │                                           │ 178.80                       │
  ├───────────────────────────────────────────┼──────────────────────────────┤
  │                                           │ valor 88.00, moeda BRL,      │
  │ test_rn011_e010_sem_moeda_brl_sem_taxa    │ valor_em_reais 88.00, sem    │
  │                                           │ taxa nem data_taxa           │
  ├───────────────────────────────────────────┼──────────────────────────────┤
  │                                           │ com um câmbio montado em     │
  │ test_dt007_taxa_como_no_arquivo           │ texto, as taxas 5.9312 e 5.4 │
  │                                           │  saem exatamente como estão  │
  │                                           │ no arquivo                   │
  ├───────────────────────────────────────────┼──────────────────────────────┤
  │                                           │ EUR, 5.96, 2026-07-17,       │
  │ test_caso75_despesa_estrangeira_na_saida  │ 178.80, e valor_informado do │
  │                                           │  grupo 178.80                │
  ├───────────────────────────────────────────┼──────────────────────────────┤
  │                                           │ moeda BRL, valor_em_reais    │
  │ test_caso76_despesa_em_reais_na_saida     │ igual a valor, sem taxa nem  │
  │                                           │ data_taxa                    │
  └───────────────────────────────────────────┴──────────────────────────────┘

  A lista PENDENTES (casos 75 e 76) ficou vazia, como o Aceite pede para
  test_dt011_toda_rn_e_caso_tem_teste_ou_esta_pendente.

  Suíte (/usr/bin/python3 -m unittest): 248 testes, OK. Antes da implementação,
  falharam os 9 esperados.

  Arquivos tocados
  - reembolso/escrita.py: a função _despesa monta os campos na ordem da AMB-038.
    taxa e data_taxa só aparecem quando a despesa tem taxa (fora de BRL), e a
    taxa sai como no arquivo (DT-007).
  - tests/apoio.py: processar_texto, processar_entrada e gravado ganharam um
    parâmetro opcional cambio_usado, e entrou a função cambio_de(texto), no
    molde de politica_usada e politica_de. Só o test_dt007_taxa_como_no_arquivo
    usa isso.
  - Testes: tests/test_rn011_justificativa.py, tests/test_casos_borda.py,
    tests/test_escrita.py, tests/test_exemplo.py e
    tests/test_rastreabilidade.py.

  Com o seu ok, marco [x] na T-032 do tasks.md e rodo:

  git add reembolso/escrita.py tests/apoio.py tests/test_casos_borda.py
  tests/test_escrita.py tests/test_exemplo.py tests/test_rastreabilidade.py
  tests/test_rn011_justificativa.py specs/001-motor-reembolso/tasks.md
  git commit -m "feat(T-032): despesa do grupo com moeda, taxa, data_taxa e 
  valor_em_reais (RN-011, AMB-038, DT-007; casos 75 e 76)"

✻ Sautéed for 1m 52s · done 11:10 AM

❯ ok                                                                            

⏺ Bash(sed -i '' 's/^- \[ \] \*\*T-032\*\*/- [x] **T-032**/'
      specs/001-motor-reembolso/tasks.md && grep -n "T-032\*\*"
      specs/001-motor-reembolso/tasks.md && /usr/bin/p…)
  ⎿  547:- [x] **T-032** — RN-011: despesa do grupo com moeda, taxa, data d
     a taxa e valor em reais
     OK
     … +2 lines (ctrl+o to expand)
  ⎿  Updated specs/001-motor-reembolso/tasks.md +1 -1
      544      `test_caso74_nota_com_despesa_estrangeira`
      545    - **Commit:** `07a14aa`
      546 
      547 -- [ ] **T-032** — RN-011: despesa do grupo com moeda, taxa, da
          -ta da taxa e valor em reais                                   
      547 +- [x] **T-032** — RN-011: despesa do grupo com moeda, taxa, da
          +ta da taxa e valor em reais                                   
      548    - `escrita` com os campos da AMB-038, `taxa` como no arquivo
            (DT-007).
      549    - **Atende:** RN-011, §4.3, AMB-023 (complemento v4), AMB-03
           8; plan DT-007;
      550      D-027; casos 75, 76
⏺ Commit 2fe1167 feito. Sigo para a T-033.

⏺ Bash(sed -n 80,120p tests/test_invariantes.py; ls tests/fixtures; grep -n
      "CC-COMERCIAL" -A6 exemplos/envelope/politica-v4.json | head -10)
  ⎿                      for vez in (1, 2):
                             saida = Path(pasta) / "{}-{}.json".format(
                                 entrada.stem, vez)
     … +21 lines (ctrl+o to expand)

⏺ Estou escrevendo os testes da T-033: um em test_exemplo.py por bloco do §4.3,
  mais os dois RN-012 do envelope e os invariantes. · summary

⏺ Write(tests/test_exemplo.py)
  ⎿  Added 35 lines, removed 18 lines
      1 -"""§4.3 e §9 — a saída do exemplo, pela CLI, é a do §4.3 (RN-011
        -, Aceite 1;                                                     
      2 -RN-012)."""                                                     
      1 +"""§4.3 e §9 — as saídas dos três exemplos, pela CLI sem `--poli
        +tica` e sem                                                     
      2 +`--cambio`, são as do §4.3 (RN-011, Aceite 1; RN-012; D-031)."""
      3 
      4  import json
      5  import re
     ...
      12  from tests.apoio import RAIZ, rodar_cli
      13 
      14  SPEC = RAIZ / "specs" / "001-motor-reembolso" / "spec.md"
      15 -EXEMPLO = RAIZ / "exemplos" / "despesas-exemplo.json"          
      15 +EXEMPLO = "exemplos/despesas-exemplo.json"                     
      16 +ENVELOPE = "exemplos/envelope/despesas-envelope.json"          
      17 +CC_DESCONHECIDO = "exemplos/envelope/despesas-envelope-cc-desco
         +nhecido.json"                                                  
      18 
      19 
      18 -def saida_da_spec() -> Any:                                    
      19 -    """Bloco JSON do exemplo do §4.3, lido da própria spec (sem
         - cópia)."""                                                    
      20 +def saida_da_spec(entrada: str) -> Any:                        
      21 +    """Bloco JSON do §4.3 cujo título cita `entrada`, lido da p
         +rópria spec                                                    
      22 +    (sem cópia)."""                                            
      23      texto = SPEC.read_text(encoding="utf-8")
      21 -    secao = texto.split("\n### 4.3 ", 1)[1].split("\n## 5. ", 1
         -)[0]                                                           
      22 -    bloco = re.search(r"```json\n(.*?)\n```", secao, re.DOTALL)
      23 -    assert bloco, "exemplo do §4.3 não encontrado na spec"     
      24 -    return json.loads(bloco.group(1), parse_float=Decimal)     
      24 +    secao = texto.split("\n### 4.3 ", 1)[1].split("\n### 4.4 ",
         + 1)[0]                                                         
      25 +    padrao = (r"\*\*Exemplo — saída para `" + re.escape(entrada
         +)                                                              
      26 +              + r"`\*\*.*?```json\n(.*?)\n```")                
      27 +    blocos = re.findall(padrao, secao, re.DOTALL)              
      28 +    assert len(blocos) == 1, "exemplo do §4.3 não encontrado: "
         + + entrada                                                     
      29 +    return json.loads(blocos[0], parse_float=Decimal)          
      30 
      31 
      32 +def saida_gravada(entrada: str) -> Any:                        
      33 +    """Saída gravada pela CLI com política e câmbio padrão (§9)
         +."""                                                           
      34 +    with tempfile.TemporaryDirectory() as pasta:               
      35 +        saida = Path(pasta) / "resultado.json"                 
      36 +        processo = rodar_cli("calcular", "--input", str(RAIZ / 
         +entrada),                                                      
      37 +                             "--output", str(saida))           
      38 +        assert processo.returncode == 0, processo.stderr       
      39 +        return json.loads(saida.read_text(encoding="utf-8"),   
      40 +                          parse_float=Decimal)                 
      41 +                                                               
      42 +                                                               
      43  class TestExemplo(unittest.TestCase):
      44 +    # Números como Decimal: comparados como quantia (110.5 == 1
         +10.50).                                                        
      45 +                                                               
      46      def test_exemplo_saida_igual_secao_4_3(self) -> None:
      29 -        with tempfile.TemporaryDirectory() as pasta:           
      30 -            saida = Path(pasta) / "resultado.json"             
      31 -            processo = rodar_cli("calcular", "--input", str(EXE
         -MPLO),                                                         
      32 -                                 "--output", str(saida))       
      33 -            self.assertEqual(processo.returncode, 0, processo.s
         -tderr)                                                         
      34 -            gravada = json.loads(saida.read_text(encoding="utf-
         -8"),                                                           
      35 -                                 parse_float=Decimal)          
      36 -        # Números como Decimal: comparados como quantia (110.5 
         -== 110.50).                                                    
      37 -        self.assertEqual(gravada, saida_da_spec())             
      47 +        self.assertEqual(saida_gravada(EXEMPLO), saida_da_spec(
         +EXEMPLO))                                                      
      48 
      49 +    def test_exemplo_envelope_saida_igual_secao_4_3(self) -> No
         +ne:                                                            
      50 +        self.assertEqual(saida_gravada(ENVELOPE), saida_da_spec
         +(ENVELOPE))                                                    
      51 
      52 +    def test_exemplo_cc_desconhecido_saida_igual_secao_4_3(self
         +) -> None:                                                     
      53 +        self.assertEqual(saida_gravada(CC_DESCONHECIDO),       
      54 +                         saida_da_spec(CC_DESCONHECIDO))       
      55 +                                                               
      56 +                                                               
      57  if __name__ == "__main__":
      58      unittest.main()

  Searched for 1 pattern (ctrl+o to expand)

⏺ Agora RN-012 e invariantes:

⏺ Bash(python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  """§9 — invariantes para todas as entradas de exemplo e de tests/fixtu
     res/:
     completude (RN-012), limites do reembolso (RN-009, RN-014) e determini
     … +11 lines (ctrl+o to expand)
  ⎿  Updated tests/test_invariantes.py +10 -2
      13  from tests.apoio import CAMBIO, POLITICA, RAIZ, rodar_cli
      14 
      15  ENTRADAS: List[Path] = (
      16 -    [RAIZ / "exemplos" / "despesas-exemplo.json"]              
      16 +    [RAIZ / "exemplos" / "despesas-exemplo.json",              
      17 +     RAIZ / "exemplos" / "envelope" / "despesas-envelope.json",
      18 +     RAIZ / "exemplos" / "envelope" / "despesas-envelope-cc-des
         +conhecido.json"]                                               
      19      + sorted((RAIZ / "tests" / "fixtures").glob("entrada-*.json
          "))
      20  )
      21 
     ...
      32          "transporte_urbano": Decimal("80.00"),
      33          "hospedagem": Decimal("0.00"),
      34      },
      35 +    "CC-COMERCIAL": {                                          
      36 +        "alimentacao": Decimal("90.00"),                       
      37 +        "transporte_urbano": Decimal("150.00"),                
      38 +        "hospedagem": Decimal("400.00"),                       
      39 +        "representacao": Decimal("300.00"),                    
      40 +    },                                                         
      41  }
      42 
      43 
     ...
      56  class TestInvariantes(unittest.TestCase):
      57      def test_criterio9_toda_despesa_aparece_uma_vez(self) -> No
          ne:
      58          lidos = processados()
      51 -        self.assertGreaterEqual(len(lidos), 3)                 
      59 +        self.assertGreaterEqual(len(lidos), 5)                 
      60          for entrada, resultado in lidos:
      61              with self.subTest(entrada=entrada.name):
      62                  posicoes = (
  ⎿  Updated tests/test_rn012_total_completude.py +24 -8
      3 
      4  import unittest
      5  from decimal import Decimal
      6 +from pathlib import Path                                        
      7 
      8  from reembolso import motor
      9  from reembolso.leitura import ler_arquivo
     ...
      21  )
      22 
      23  EXEMPLO = RAIZ / "exemplos" / "despesas-exemplo.json"
      24 +ENVELOPE = RAIZ / "exemplos" / "envelope" / "despesas-envelope.
         +json"                                                          
      25 +CC_DESCONHECIDO = (RAIZ / "exemplos" / "envelope"              
      26 +                   / "despesas-envelope-cc-desconhecido.json") 
      27 
      28 
      29  def _processado(*despesas: object) -> Processado:
     ...
      33 
      34 
      35  class TestRN012TotalCompletude(unittest.TestCase):
      32 -    def test_rn012_exemplo_total_238_10_e_completude(self) -> N
         -one:                                                           
      33 -        resultado = motor.processar(ler_arquivo(str(EXEMPLO)), 
         -POLITICA, CAMBIO)                                              
      36 +    def assertTotalECompletude(self, entrada: Path, total: str,
      37 +                               em_grupos: int, recusadas: int) 
         +-> None:                                                       
      38 +        """Política e câmbio padrão (RN-012, Aceite)."""       
      39 +        resultado = motor.processar(ler_arquivo(str(entrada)), 
         +POLITICA, CAMBIO)                                              
      40          assert isinstance(resultado, Processado), resultado
      35 -        self.assertEqual(resultado.total_reembolsavel, Decimal(
         -"238.10"))                                                     
      36 -        em_grupos = [d.posicao for g in resultado.grupos for d 
         -in g.despesas]                                                 
      37 -        recusadas = [a.posicao for a in resultado.recusadas]   
      38 -        self.assertEqual(len(em_grupos), 7)                    
      39 -        self.assertEqual(len(recusadas), 7)                    
      40 -        self.assertEqual(sorted(em_grupos + recusadas), list(ra
         -nge(1, 15)))                                                   
      41 +        self.assertEqual(resultado.total_reembolsavel, Decimal(
         +total))                                                        
      42 +        nos_grupos = [d.posicao for g in resultado.grupos for d
         + in g.despesas]                                                
      43 +        nas_recusadas = [a.posicao for a in resultado.recusadas
         +]                                                              
      44 +        self.assertEqual(len(nos_grupos), em_grupos)           
      45 +        self.assertEqual(len(nas_recusadas), recusadas)        
      46 +        self.assertEqual(sorted(nos_grupos + nas_recusadas),   
      47 +                         list(range(1, em_grupos + recusadas + 
         +1)))                                                           
      48 +                                                               
     … +11 lines (ctrl+o to expand)

⏺ Suíte verde: 252 testes. A T-033 só precisou de testes, sem mudança de código:
  a saída já fica completa com a T-032. Agora rodo o comando do README nos três
  arquivos:

⏺ Bash(D=/private/tmp/claude-501/-Users-geanbrandao-IdeaProjects-sdd-desafio/64f
      ba4ca-3efd-4798-8d25-116400a05ce9/scratchpad; for f in
      exemplos/despesas-exemplo.json e…)
  ⎿  exemplos/despesas-exemplo.json -> código 0 ->   "total_reembolsavel":
     238.10,
     exemplos/envelope/despesas-envelope.json -> código 0 ->   "total_reemb
     … +3 lines (ctrl+o to expand)

⏺ A T-033 está pronta e a suíte inteira passa. Ela só precisou de testes: a
  saída já ficou completa com a T-032. Não commitei: espero o seu ok.

  T-033: os três exemplos do §4.3 e os invariantes do §9

  Testes criados ou mudados

  Teste: test_exemplo_saida_igual_secao_4_3
  O que mudou: Mesmo conteúdo. O bloco JSON agora é localizado pelo nome do
    arquivo de entrada citado no título do exemplo no §4.3, e não por ser o
    primeiro bloco da seção.
  ────────────────────────────────────────
  Teste: test_exemplo_envelope_saida_igual_secao_4_3
  O que mudou: Novo: roda a CLI sem --politica e --cambio e compara com o 2º
    bloco do §4.3.
  ────────────────────────────────────────
  Teste: test_exemplo_cc_desconhecido_saida_igual_secao_4_3
  O que mudou: Novo: mesma comparação com o 3º bloco.
  ────────────────────────────────────────
  Teste: test_rn012_envelope_total_1143_26_e_completude
  O que mudou: Novo: total 1143.26; 10 despesas, 8 em grupos e 2 recusadas,
    cada uma uma vez.
  ────────────────────────────────────────
  Teste: test_rn012_cc_desconhecido_total_373_76_e_completude
  O que mudou: Novo: total 373.76; 4 despesas, 3 em grupos e 1 recusada.
  ────────────────────────────────────────
  Teste: test_rn012_exemplo_total_238_10_e_completude
  O que mudou: Mesmos números (238.10, 7 + 7). Passou a usar um assert comum
    aos três.
  ────────────────────────────────────────
  Teste: test_criterio9_* (os três, Muda)
  O que mudou: ENTRADAS ganhou as duas entradas do envelope. A tabela de
    limites ganhou o CC-COMERCIAL (90 / 150 / 400 / 300, valores do §4.3). O
    mínimo de entradas processadas passou de 3 para 5.

  Suíte (/usr/bin/python3 -m unittest): 252 testes, OK.

  Comando do README nos três arquivos (python3 -m reembolso calcular --input … 
  --output …, terminou com código 0 nos três):

  ┌──────────────────────────────────────────────────────┬─────────┬─────────┐
  │                       Entrada                        │ Total   │ Total   │
  │                                                      │ gravado │ da spec │
  ├──────────────────────────────────────────────────────┼─────────┼─────────┤
  │ exemplos/despesas-exemplo.json                       │ 238.10  │ 238.10  │
  ├──────────────────────────────────────────────────────┼─────────┼─────────┤
  │ exemplos/envelope/despesas-envelope.json             │ 1143.26 │ 1143.26 │
  ├──────────────────────────────────────────────────────┼─────────┼─────────┤
  │ exemplos/envelope/despesas-envelope-cc-desconhecido. │ 373.76  │ 373.76  │
  │ json                                                 │         │         │
  └──────────────────────────────────────────────────────┴─────────┴─────────┘

  Arquivos tocados: tests/test_exemplo.py, tests/test_rn012_total_completude.py
  e tests/test_invariantes.py.

  O tasks.md define o prefixo docs(T-022) só para o README; para esta task, que
  só tem testes, ele permite test(T-033). Com o seu ok, marco [x] na T-033 e
  rodo:

  git add tests/test_exemplo.py tests/test_rn012_total_completude.py
  tests/test_invariantes.py specs/001-motor-reembolso/tasks.md
  git commit -m "test(T-033): três exemplos do §4.3, RN-012 do envelope e 
  invariantes do §9 com as entradas do envelope"

✻ Brewed for 55s · done 11:11 AM

❯ ok                                                                            
  ⎿  You've hit your 5-hour limit · resets 12:20pm (America/Sao_Paulo)

⏺ Usage limit reached · continuing automatically at 12:20pm · esc to 
  cancel

⏺ Usage limit reset · Continuing automatically

⏺ Bash(git status --short && git log --oneline -1)
  ⎿   M tests/test_exemplo.py
      M tests/test_invariantes.py
      M tests/test_rn012_total_completude.py
     … +2 lines (ctrl+o to expand)

❯ Tenta novamente                                                               

⏺ Bash(sed -i '' 's/^- \[ \] \*\*T-033\*\*/- [x] **T-033**/'
      specs/001-motor-reembolso/tasks.md && grep -n "T-033\*\*"
      specs/001-motor-reembolso/tasks.md && /usr/bin/p…)
  ⎿  564:- [x] **T-033** — Os três exemplos do §4.3 e os invariantes do §9
     OK
     ab8137a test(T-033): três exemplos do §4.3, RN-012 do envelope e invar
     iantes do §9 com as entradas do envelope
  ⎿  Updated specs/001-motor-reembolso/tasks.md +1 -1
      561      `test_dt011_toda_rn_e_caso_tem_teste_ou_esta_pendente` com
            `PENDENTES`
      562      vazia
      563 
      564 -- [ ] **T-033** — Os três exemplos do §4.3 e os invariantes do
          - §9                                                           
      564 +- [x] **T-033** — Os três exemplos do §4.3 e os invariantes do
          + §9                                                           
      565    - `test_exemplo.py` com um teste por bloco JSON do §4.3; RN-
           012 com os dois
      566      arquivos do envelope; invariantes sobre os três exemplos.
      567    - **Atende:** §9, §4.3, RN-011 (Aceite 1), RN-012; D-031

⏺ T-033 commitada (ab8137a). Sigo para a T-034 (README). Leio o README inteiro:

⏺ Bash(cat -n README.md | sed -n 40,200p; grep -n "mensagens\|PROBLEMA\|FALHA"
      reembolso/mensagens.py | head -20; grep -n "def main" -A50
      reembolso/cli.py | head -70)
  ⎿      40  ```
         41
         42  A suíte cobre cada item de Aceite das regras RN-001 a RN-013,
     ca
     … +58 lines (ctrl+o to expand)

⏺ Bash(D=/private/tmp/claude-501/-Users-geanbrandao-IdeaProjects-sdd-desafio/64f
      ba4ca-3efd-4798-8d25-116400a05ce9/scratchpad; echo '{"padrao": {}}' >
      $D/pol.json; pyth…)
  ⎿  erro: arquivo de política /private/tmp/claude-501/-Users-geanbrandao-I
     deaProjects-sdd-desafio/64fba4ca-3efd-4798-8d25-116400a05ce9/scratchpa
     d/pol.json: padrao: nenhuma categoria
     … +31 lines (ctrl+o to expand)

⏺ Escrevo o README da v4: comando com e sem --politica/--cambio, os códigos de
  término com o caso de política ou câmbio inválido, e o mapa spec → plan →
  tasks.

⏺ Bash(cat -n README.md | sed -n 1,40p)
  ⎿       1  # Motor de Cálculo de Reembolso
          2
          3  CLI que lê um JSON de despesas corporativas e grava um JSON
     com
     … +37 lines (ctrl+o to expand)

❯ travou?                                                                       

⏺ Não travou: vou escrever o README agora.

⏺ Bash(python3 - <<'EOF'
      from pathlib import Path…)
  ⎿   README.md | 54 ++++++++++++++++++++++++++++++++++++++++++------------
      1 file changed, 42 insertions(+), 12 deletions(-)
  ⎿  Updated README.md +42 -12
      23  python3 -m reembolso calcular --input exemplos/despesas-exemplo
          .json --output resultado.json
      24  ```
      25 
      26 -O `resultado.json` gravado é a saída do §4.3 da spec (`total_re
         -embolsavel`                                                    
      27 -472.10). Com uma entrada inválida, o arquivo também é gravado, 
         -com                                                            
      26 +Sem `--politica` e sem `--cambio`, o sistema lê a política     
      27 +`exemplos/envelope/politica-v4.json` e as taxas `exemplos/envel
         +ope/cambio.json`                                               
      28 +do repositório, qualquer que seja a pasta de onde o comando rod
         +a (spec §4,                                                    
      29 +AMB-029). Nenhum limite, categoria ou taxa fica no código. Para
         + usar outros                                                   
      30 +arquivos:                                                      
      31 +                                                               
      32 +```bash                                                        
      33 +python3 -m reembolso calcular --input exemplos/envelope/despesa
         +s-envelope.json --output resultado.json --politica exemplos/env
         +elope/politica-v4.json --cambio exemplos/envelope/cambio.json  
      34 +```                                                            
      35 +                                                               
      36 +Com a política e o câmbio padrão, os três exemplos gravam as sa
         +ídas do §4.3                                                   
      37 +da spec:                                                       
      38 +                                                               
      39 +| Entrada | `total_reembolsavel` |                             
      40 +|---|---|                                                      
      41 +| `exemplos/despesas-exemplo.json` | 238.10 |                  
      42 +| `exemplos/envelope/despesas-envelope.json` | 1143.26 |       
      43 +| `exemplos/envelope/despesas-envelope-cc-desconhecido.json` | 
         +373.76 |                                                       
      44 +                                                               
      45 +Com uma entrada inválida, o arquivo também é gravado, com      
      46  `"status": "entrada_invalida"` e o primeiro erro (§4.2).
      47 
      48  | Código de término | Quando |
      49  |---|---|
      50  | `0` | a saída foi gravada, inclusive com `entrada_invalida` |
      33 -| `1` | a saída não pôde ser gravada (caminho não gravável) |  
      34 -| `2` | comando fora da interface `calcular --input <entrada> -
         --output <saída>`: mostra o uso e não grava arquivo |           
      51 +| `1` | nada foi gravado: o arquivo de política ou o de câmbio 
         +(informado ou padrão) está ausente, ilegível ou fora do formato
         + do §4.4, com uma linha no terminal por arquivo com problema; o
         +u a saída não pôde ser gravada (caminho não gravável) |        
      52 +| `2` | comando fora da interface `calcular --input <entrada> -
         +-output <saída> [--politica <arquivo>] [--cambio <arquivo>]` (i
         +nclusive `--politica` ou `--cambio` sem caminho): mostra o uso 
         +e não grava arquivo |                                          
      53 +                                                               
      54 +Os dois arquivos são verificados antes da entrada, mesmo que ne
         +nhuma despesa                                                  
      55 +use câmbio (AMB-030). Exemplo de código `1`:                   
      56 +                                                               
      57 +```                                                            
      58 +erro: arquivo de política /caminho/politica.json: padrao: nenhu
         +ma categoria                                                   
     … +36 lines (ctrl+o to expand)

⏺ Agora verifico o Aceite: rodo os comandos do README, exatamente como estão
  escritos, num clone limpo e com /usr/bin/python3.

⏺ Bash(D=/private/tmp/claude-501/-Users-geanbrandao-IdeaProjects-sdd-desafio/64f
      ba4ca-3efd-4798-8d25-116400a05ce9/scratchpad/clone; rm -rf $D && git clone
      -q . $D && c…)
  ⎿  código 0 ->   "total_reembolsavel": 238.10,
     código 0 ->   "total_reembolsavel": 1143.26,
     exemplos/envelope/despesas-envelope-cc-desconhecido.json código 0 ->
     … +4 lines (ctrl+o to expand)
  ⎿  Shell cwd was reset to /Users/geanbrandao/IdeaProjects/sdd-desafio

⏺ Bash(/usr/bin/python3 -m unittest 2>&1 | tail -1; rm -rf
      /private/tmp/claude-501/-Users-geanbrandao-IdeaProjects-sdd-desafio/64fba4
      ca-3efd-4798-8d25-116400a05ce9/scr…)  ⎿  OK
      M README.md

⏺ Não travou: a T-034 está pronta e a suíte passa. Não commitei: espero o seu
  ok.

  T-034: README da v4

  O que mudou no README.md
  - Como rodar:
    - O comando sem --politica/--cambio usa os arquivos padrão do repositório,
      de qualquer pasta (AMB-029).
    - Entrou um exemplo de comando com --politica e --cambio.
    - Entrou uma tabela com os totais dos três exemplos do §4.3 (238.10,
      1143.26, 373.76). Ela substitui o 472.10 antigo.
  - Códigos de término:
    - O 1 agora cobre política ou câmbio ausente, ilegível ou fora do formato do
      §4.4, com uma linha por arquivo no terminal. Os dois arquivos são
      verificados antes da entrada (AMB-030).
    - O 2 traz a interface completa e o caso de --politica/--cambio sem caminho.
    - Entrou um exemplo real de saída com código 1.
  - Como testar: inclui a dica de /usr/bin/python3 e a cobertura atualizada:
    RN-001 a RN-015, §4.4, os três exemplos do §4.3 e §9.
  - Mapa spec → plan → tasks: versões da spec e do plan, a Fase 5 (T-024 a
    T-034) e as D-017 a D-034.

  Aceite verificado: num clone limpo, com /usr/bin/python3, os dois comandos
  copiados do README gravaram totais de 238.10 e 1143.26. A entrada
  cc-desconhecido, rodada com o mesmo comando, gravou 373.76. Todos terminaram
  com código 0, e a suíte no clone deu 252 testes, OK. No repositório, a suíte
  também dá OK.

  Decisão sua: a task pede o "mapa spec → plan → tasks na 1.2", mas spec e plan
  já estão na 1.4 (D-033 e D-034). Escrevi 1.4 no mapa, que é a versão real dos
  documentos. Se preferir citar a 1.2, eu troco.

  Arquivo tocado: README.md.

  Com o seu ok, marco [x] na T-034 e rodo:

  git add README.md specs/001-motor-reembolso/tasks.md
  git commit -m "docs(T-034): README da v4 — --politica/--cambio, código 1 para 
  política ou câmbio inválido, totais dos três exemplos e mapa spec → plan → 
  tasks"

  Depois vem o commit docs(tasks) com os hashes de T-032 a T-034.

✻ Worked for 43m 9s · done 1:10 PM

❯ ok                                                                            

⏺ Bash(sed -i '' 's/^- \[ \] \*\*T-034\*\*/- [x] **T-034**/'
      specs/001-motor-reembolso/tasks.md && /usr/bin/python3 -m unittest 2>&1 |
      tail -1 && git add README.md spe…)
  ⎿  OK
     ee3ea05 docs(T-034): README da v4 — --politica/--cambio, código 1 para
      política ou câmbio inválido, totais dos três exemplos e mapa spec → p
     … +5 lines (ctrl+o to expand)
  ⎿  Updated specs/001-motor-reembolso/tasks.md +1 -1
      577      `test_criterio9_reembolsavel_entre_zero_e_limite`,
      578      `test_criterio9_mesma_entrada_mesmos_bytes`
      579 
      580 -- [ ] **T-034** — README da v4 (`docs(T-034)`)                
      580 +- [x] **T-034** — README da v4 (`docs(T-034)`)                
      581    - Comando com e sem `--politica`/`--cambio`, código 1 para p
           olítica ou
      582      câmbio inválido, mapa spec → plan → tasks na 1.2.
      583    - **Atende:** AMB-029, AMB-030 (término), rubrica, critério
           5; D-017, D-018

⏺ Agora os hashes no tasks.md (linha - **Commit:** no fim de cada task, como nas
  anteriores):

⏺ Bash(python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  Traceback (most recent call last):
       File "<stdin>", line 8, in <module>
     AssertionError:     `test_criterio9_mesma_entrada_mesmos_bytes`
     … +2 lines (ctrl+o to expand)

⏺ Bash(grep -n "test_criterio9_mesma_entrada_mesmos_bytes"
      specs/001-motor-reembolso/tasks.md; sed -n 576,590p
      specs/001-motor-reembolso/tasks.md | cat -A | head -15)
  ⎿  306:    `test_criterio9_mesma_entrada_mesmos_bytes`
     570:    `test_criterio9_mesma_entrada_mesmos_bytes` (D-031: entradas d
     o envelope).
     … +3 lines (ctrl+o to expand)

⏺ O texto aparece também na T-020 (linha 306). Uso âncoras com o contexto
  anterior:

⏺ Bash(python3 - <<'EOF'
      from pathlib import Path…)
  ⎿  diff --git a/specs/001-motor-reembolso/tasks.md b/specs/001-motor-reem
     bolso/tasks.md
     index 0f25fae..024c735 100644
     … +26 lines (ctrl+o to expand)
  ⎿  Updated specs/001-motor-reembolso/tasks.md +3
      560      `test_caso76_despesa_em_reais_na_saida`,
      561      `test_dt011_toda_rn_e_caso_tem_teste_ou_esta_pendente` com
            `PENDENTES`
      562      vazia
      563 +  - **Commit:** `2fe1167`                                     
      564 
      565  - [x] **T-033** — Os três exemplos do §4.3 e os invariantes do
            §9
      566    - `test_exemplo.py` com um teste por bloco JSON do §4.3; RN-
           012 com os dois
     ...
      577      `test_criterio9_toda_despesa_aparece_uma_vez`,
      578      `test_criterio9_reembolsavel_entre_zero_e_limite`,
      579      `test_criterio9_mesma_entrada_mesmos_bytes`
      580 +  - **Commit:** `ab8137a`                                     
      581 
      582  - [x] **T-034** — README da v4 (`docs(T-034)`)
      583    - Comando com e sem `--politica`/`--cambio`, código 1 para p
           olítica ou
     ...
      587      `/usr/bin/python3`, gravam as saídas do §4.3 e deixam a su
           íte verde
      588      (`test_exemplo_saida_igual_secao_4_3`,
      589      `test_caso55_sem_argumentos_le_arquivos_do_repositorio`)
      590 +  - **Commit:** `ee3ea05`                                     
      591 
      592  ---
      593 

⏺ Bash(git add specs/001-motor-reembolso/tasks.md && git commit -q -m
      "docs(tasks): hashes dos commits das tasks T-032 a T-034" && git log
      --oneline -4 && git status -…)
  ⎿  eef31fe docs(tasks): hashes dos commits das tasks T-032 a T-034
     ee3ea05 docs(T-034): README da v4 — --politica/--cambio, código 1 para
      política ou câmbio inválido, totais dos três exemplos e mapa spec → p
     … +5 lines (ctrl+o to expand)

⏺ As tasks T-032 a T-034 estão concluídas e commitadas, e o diretório de
  trabalho está limpo. A suíte (/usr/bin/python3 -m unittest) passa com 252
  testes.

  ┌─────────┬────────────────────────────────────────────────────────────────┐
  │ Commit  │                              Task                              │
  ├─────────┼────────────────────────────────────────────────────────────────┤
  │ 2fe1167 │ feat(T-032): despesa do grupo com moeda, taxa, data_taxa e     │
  │         │ valor_em_reais; casos 75 e 76; PENDENTES vazia                 │
  ├─────────┼────────────────────────────────────────────────────────────────┤
  │ ab8137a │ test(T-033): três exemplos do §4.3, RN-012 do envelope e       │
  │         │ critérios do §9 com as entradas do envelope                    │
  ├─────────┼────────────────────────────────────────────────────────────────┤
  │ ee3ea05 │ docs(T-034): README da v4                                      │
  ├─────────┼────────────────────────────────────────────────────────────────┤
  │ eef31fe │ docs(tasks): hashes dos commits das tasks T-032 a T-034        │
  └─────────┴────────────────────────────────────────────────────────────────┘

  A Fase 5 está fechada. Os três exemplos gravam os totais da spec (238.10,
  1143.26 e 373.76), conferidos também num clone limpo com /usr/bin/python3.

  Para fechar a sessão, faltam dois passos seus:

  /export docs/sessions/15-impl-envelope-saida-readme.md

  git add docs/sessions/15-impl-envelope-saida-readme.md
  git commit -m "docs(sessions): exporta sessão 15 — T-032 a T-034 (saída com 
  moeda, três exemplos do §4.3, README da v4)"

✻ Crunched for 27s · done 1:12 PM