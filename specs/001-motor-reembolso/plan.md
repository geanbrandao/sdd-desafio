# Plano Técnico — Motor de Cálculo de Reembolso

**Versão:** 1.4 · **Baseado na spec:** 1.4 (até D-034)

> Aqui mora o COMO. Este arquivo pode e deve falar de linguagem, biblioteca e
> arquitetura. O que ele **não** pode é introduzir regra de negócio nova — se
> apareceu uma, ela pertence à `spec.md`.

**O que mudou da 1.1 para a 1.2** (envelope v4, D-017 a D-032): a política e as
taxas de câmbio passam a ser lidas de arquivo (§4, DT-013, DT-014, DT-015); o
DT-006 cai; entram a tabela do colaborador (RN-014), a conversão de moeda
(RN-015, DT-016) e o único arredondamento do núcleo (DT-003); a CLI ganha
`--politica`/`--cambio` e um novo caso de falha (DT-010); a saída ganha
`tabela`, `origem_limite` e os campos de moeda (DT-007); a rastreabilidade
ganha a substituição de teste (DT-011). Alteradas: DT-003, DT-005, DT-007,
DT-010, DT-011, DT-012. Novas: DT-013 a DT-016.

**Da 1.2 para a 1.3** (D-033): nome repetido depois de normalizado no arquivo
de política ou de câmbio é problema do arquivo (DT-013, DT-016); caso 80 em
`test_cli.py`.

**Da 1.3 para a 1.4** (D-034): data repetida no câmbio é problema do arquivo
(DT-016); caso 81 em `test_cli.py`.

---

## 1. Stack

| Escolha | O quê | Por quê | O que descartei e por quê |
|---|---|---|---|
| Linguagem | Python 3.9+, **só biblioteca padrão** | `python3` já vem no macOS (`/usr/bin/python3`, 3.9.6) e na maioria dos Linux; sem `pip`, sem venv: o README roda sem ajuste (rubrica, critério 5) | Kotlin/JVM: exige JDK 17+ e rede para baixar dependências na primeira execução. Node 22: sem tipo decimal nativo e a leitura do número como escrito (`context.source`) só existe a partir do Node 21. Go (direto ou via Docker): exige Go ou Docker no avaliador, e Docker obriga a montar volumes para os caminhos de `--input`/`--output` (DT-001) |
| Testes | `unittest` (biblioteca padrão) | `python3 -m unittest` sem instalar nada | `pytest`: mais ergonômico, mas é dependência externa |
| Parsing/validação | módulo `json` com leitura do número como texto e captura do texto exato de cada valor (DT-002, DT-004), **para os três arquivos** (entrada, política, câmbio: DT-014); validação escrita à mão, campo a campo, na ordem da spec | as mensagens e a ordem dos motivos são definidas pela spec (RN-001, RN-007); a forma da política e do câmbio é a do §4.4; uma biblioteca de schema imporia mensagens e ordem próprias | `jsonschema`/`pydantic`: dependência externa, mensagens próprias, ordem de erros não controlável |
| Aritmética monetária | `decimal.Decimal` construído a partir do **texto** do número no arquivo; nunca `float`; um único `quantize` meio-para-cima, na conversão de moeda (DT-003) | exato ao centavo (AMB-026, complemento): 5.12 + 71.51 + 23.37 == 100.00; o único arredondamento é o da AMB-036 | `float`: 5.12 + 71.51 + 23.37 = 100.00000000000001, que é "acima de R$ 100,00" e recusaria a data do caso 49. Centavos em `int`: também exato, mas exige converter o texto à mão e arredondar o produto à mão (DT-003) |

## 2. Arquitetura

```
                 ┌───────────────────────────── I/O ──────────────────────────────┐
argv ──► cli ──► leitura(política) ─► politica.validar ─┐
          │      leitura(câmbio)   ─► cambio.validar   ─┤ problema → terminal, código 1
          │      leitura(entrada) ──► [documento lido] ─┴► motor ──► [resultado] ──► escrita ──► arquivo
          │                                              (núcleo puro, recebe
          │                                               Politica e Cambio prontos)
          └─► código de término (0 / 1 / 2) e mensagens no terminal
```

A política e o câmbio são lidos e validados **antes** da entrada (§8, passo 0;
AMB-030). O núcleo nunca lê arquivo: recebe `Politica` e `Cambio` já
validados, como recebe o documento já lido.

Dentro do `motor`, os passos do §8 da spec, um módulo por bloco:

```
motor.processar(documento, politica, cambio)
  1   validacao_entrada  RN-001          → EntradaInvalida(erro) | entrada válida
      politica           RN-014          → TabelaColaborador do centro de custo
  2–7 recusa_individual  RN-002..RN-007, RN-015 (cotação) → avaliação de cada despesa
  8–9 calculo            RN-008..RN-010  → grupos (data × categoria) com situação e valor
  10  resultado          RN-011, RN-012  → justificativas, total, estrutura da saída
```

| Peça | Responsabilidade | Depende de |
|---|---|---|
| `cli` | lê `calcular --input --output [--politica] [--cambio]`; caminhos padrão (DT-015); política ou câmbio com problema → mensagem, código 1 (casos 56–58, 80, 81); erro de comando → uso, código 2 (caso 54); saída não gravável → mensagem, código 1 (caso 53); caso contrário, código 0 | `leitura`, `politica`, `cambio`, `motor`, `escrita` |
| `leitura` | caminho → `ObjetoLido` ou `Ilegivel` (arquivo inexistente, sem leitura, não UTF-8, JSON inválido, raiz não objeto). Serve aos três arquivos (DT-014) | `json` |
| `numeros` | **novo.** Regras de número sobre `NumeroLido` comuns aos três arquivos: expoente, casas como escritas, quantia `Decimal` (AMB-026, §4.4) | — |
| `politica` | **reescrito.** `validar(documento) → Politica \| ProblemaArquivo` (§4.4); `tabela_do_colaborador(politica, centro_custo) → TabelaColaborador` (RN-014, AMB-031, AMB-033, AMB-039) | `numeros`, `mensagens` |
| `cambio` | **novo.** `validar(documento) → Cambio \| ProblemaArquivo` (§4.4); `taxa_vigente(cambio, moeda, data)` (AMB-035, DT-016); `em_reais(valor, taxa)` (AMB-036) | `numeros`, `mensagens` |
| `motor` | orquestra os passos 1–10 na ordem do §8; função pura | módulos do núcleo |
| `validacao_entrada` | RN-001 (tabela, ordem, mensagens) | `mensagens` |
| `recusa_individual` | RN-002 a RN-007 e a cotação da RN-015: formato (com `moeda`), id repetido, categoria contra a tabela do colaborador, período, cotação, duplicata, montagem dos motivos | `politica`, `cambio`, `numeros`, `mensagens` |
| `calculo` | RN-008 (nota por data, limiar da política, valores em reais), RN-009 (limite da tabela do colaborador); RN-010 e RN-013 por ausência | — (recebe a `TabelaColaborador`) |
| `resultado` | RN-011 (justificativas), RN-012 (total, completude), ordenação de grupos pela ordem da tabela do colaborador, `tabela` | `mensagens`, `formatacao` |
| `mensagens` | textos das tabelas da RN-001 e da RN-007, das justificativas da RN-011 e das falhas de execução (saída, política, câmbio) | `formatacao` |
| `formatacao` | `R$ 1.480,00` (AMB-023); texto de valor não-texto nas mensagens (AMB-025) | — |
| `escrita` | serializa o resultado em JSON UTF-8 com números exatos (DT-007) | — |

**Fronteiras:** o núcleo (`motor` e tudo abaixo dele, inclusive `politica`,
`cambio` e `numeros`) não abre arquivo, não lê `argv`, não escreve no terminal
e não termina o processo. Ele recebe árvores já lidas e devolve estruturas.
Todo I/O fica em `cli`, `leitura` e `escrita`. Uma mudança de regra de negócio
mexe só no núcleo e nos seus testes. Uma mudança de interface (por exemplo,
trocar a CLI por um endpoint) mexe só nas bordas.

**O que a arquitetura absorveu e o que resistiu** (para o relatório): a leitura
de número como texto (DT-002) e a fonte exata dos valores (DT-004) servem sem
mudança aos arquivos de política e câmbio; os passos do §8 como módulos
(DT-005) receberam a cotação como mais um passo; as bordas de I/O ganharam dois
arquivos sem tocar o núcleo. Resistiu: a política como constantes (DT-006),
que estava espalhada em `calculo`, `recusa_individual`, `resultado` e num teste
(`test_rn010_politica_sem_ampliacao`); e a assinatura de `motor.processar`, que
ganha dois parâmetros.

**Estrutura de pastas:**

```
reembolso/
  __main__.py            # python3 -m reembolso → cli.main()
  cli.py  leitura.py  escrita.py                         # I/O
  motor.py  validacao_entrada.py  recusa_individual.py   # núcleo
  calculo.py  resultado.py  mensagens.py  formatacao.py
  politica.py  cambio.py  numeros.py                     # núcleo: arquivos do §4.4
  modelo.py              # estruturas do §3
tests/
  test_rn001_entrada_inteira.py … test_rn015_conversao_moeda.py   # um arquivo por RN
  test_politica.py  test_cambio.py   # §4.4 e DT-013/DT-016 (forma dos arquivos)
  test_casos_borda.py     # um teste por caso do §7
  test_exemplo.py         # saídas do §4.3 (três arquivos)
  test_cli.py             # processo real: códigos de término, casos 52–58, 80 e 81
  test_invariantes.py     # §9: completude, limites, determinismo
  test_rastreabilidade.py # toda RN e todo caso do §7 têm teste (DT-011)
  fixtures/               # entradas, políticas e câmbios de teste em JSON
```

## 3. Modelo de dados

Estruturas em `modelo.py` (as da política e do câmbio em `politica.py` e
`cambio.py`), como `dataclass(frozen=True)`, exceto as da leitura, que
precisam ser `dict`/valor simples.

**Da leitura (fronteira de I/O):**

| Estrutura | Campos | Para quê |
|---|---|---|
| `NumeroLido` | `literal: str` (texto exato do arquivo, ex. `"33.330"`, `"-45.00"`, `"4.5e1"`, `"5.93"`) | casas decimais contadas no texto (AMB-026), expoente detectado no texto (AMB-026, compl. 2), quantia exata por `Decimal(literal)`; a `taxa` da saída "como está no arquivo de câmbio" (§4.3) |
| `ObjetoLido(dict)` | o `dict` normal + `fontes: dict[str, str]` (texto exato de cada valor no arquivo) | mensagens que citam um valor não-texto "como está no arquivo" (AMB-025), ex. `[ "2026-07-31" ]` |
| `Ilegivel` | — | RN-001 item 1; arquivo de política ou câmbio ilegível (AMB-030) |

**Da política e do câmbio (núcleo, `politica.py` e `cambio.py`):**

| Estrutura | Campos principais |
|---|---|
| `ProblemaArquivo` | `problema: str` (texto para o terminal: onde no arquivo e o quê; DT-014) |
| `CategoriaPolitica` | `nome: str` (como no arquivo), `limite: Decimal` |
| `TabelaCentroCusto` | `nome: str` (como no arquivo, AMB-039), `categorias: Dict[str, CategoriaPolitica]` (chave normalizada, ordem do arquivo) |
| `Politica` | `padrao: Dict[str, CategoriaPolitica]`, `centros_custo: Dict[str, TabelaCentroCusto]` (chave normalizada, AMB-031), `limiar_nota_fiscal: Decimal`. **Sem** campo para `acrescimo_em_viagem_percentual`, `vigencia` ou outro campo ignorado (RN-010, AMB-040) |
| `LimiteColaborador` | `nome: str` (como no arquivo), `limite: Decimal`, `origem: "centro_custo" \| "padrao"` |
| `TabelaColaborador` | `nome: str` (`tabela` da saída), `limites: Dict[str, LimiteColaborador]` (chave normalizada; ordem da RN-004: `padrao` e depois as só do centro de custo; inclui limite zero), `categorias_da_politica: FrozenSet[str]` (todas, normalizadas), `limiar_nota_fiscal: Decimal`. Derivados: `reembolsaveis()` (limite > 0, na ordem) e `aceitas()` (nomes como no arquivo, para a mensagem da RN-004) |
| `TaxaUsada` | `taxa: Decimal`, `literal: str` (como no arquivo), `data: date` (`data_taxa`, AMB-035) |
| `Cambio` | `taxas: Dict[str, List[Tuple[date, NumeroLido]]]` (moeda normalizada → datas crescentes; DT-016) |

**Do núcleo:**

| Estrutura | Campos principais |
|---|---|
| `Motivo` | `codigo: str`, `mensagem: str` (tabela da RN-007) |
| `DespesaValida` | `posicao: int`, `id: str` (como veio), `id_comparacao: str` (AMB-022), `data: date`, `data_texto: str`, `categoria: str` (normalizada), `descricao: str`, `fornecedor: str`, `valor: Decimal`, `valor_literal: str`, `tem_nota_fiscal: bool`, **`moeda: str`** (normalizada; `BRL` quando ausente, AMB-034), **`taxa: Optional[TaxaUsada]`** (`None` em `BRL` ou sem cotação), **`valor_em_reais: Optional[Decimal]`** (RN-015; `None` só quando sem cotação, e aí a despesa é recusada) |
| `AvaliacaoDespesa` | `posicao: int`, `id_saida: Optional[str]`, `motivos: List[Motivo]`, `despesa: Optional[DespesaValida]`. Recusada ⇔ `motivos` não vazio |
| `Grupo` | `data`, `categoria`, `despesas: List[DespesaValida]`, `valor_informado: Decimal` (soma de `valor_em_reais`), `limite: Decimal`, **`origem_limite: str`**, `valor_reembolsavel: Decimal`, `situacao`, `justificativa: str` |
| `EntradaInvalida` | `erro: str` → saída do §4.2 |
| `Processado` | `colaborador`, `periodo` (cópias como vieram), **`tabela: str`**, `grupos: List[Grupo]`, `recusadas: List[AvaliacaoDespesa]`, `total_reembolsavel: Decimal` → saída do §4.3 |

A justificativa é um campo do `Grupo` e os motivos são campos da
`AvaliacaoDespesa`. Toda decisão carrega o próprio porquê até a saída. Na
saída, o `valor` de cada despesa é escrito a partir de `valor_literal` e a
`taxa` a partir de `TaxaUsada.literal` ("como veio", §4.3). Os campos
calculados (`valor_em_reais`, `valor_informado`, `limite`,
`valor_reembolsavel`, `total_reembolsavel`) são escritos com duas casas.

## 4. Como a política é representada

A política **não** está no código (AMB-029, D-017). Ela é lida a cada execução
do arquivo informado em `--politica` (ou do padrão, DT-015), validada pela
forma do §4.4 e convertida numa `Politica` imutável (§3, DT-013). O motor
recebe a `Politica` pronta e, depois da RN-001, pede a
`TabelaColaborador` do centro de custo (RN-014):

```python
def tabela_do_colaborador(politica: Politica, centro_custo: str) -> TabelaColaborador:
    # RN-014: centro de custo comparado normalizado (AMB-031, decisão 2);
    # por categoria, o limite do centro de custo, senão o da padrao (decisão 1);
    # limite zero fica na tabela, não reembolsável (AMB-033);
    # ordem: padrao no arquivo, depois as só do centro de custo (RN-004).
```

Toda pergunta de regra que antes ia às constantes vai à `TabelaColaborador`:
categoria reconhecida e lista de aceitas (RN-004), limite e origem (RN-009,
AMB-039), limiar de nota (RN-008), ordem dos grupos (§4.3).

A ampliação de 50% em viagem (RN-010) **não** é representada: a `Politica` não
tem campo para `acrescimo_em_viagem_percentual`, e nenhum código o lê. O teste
da RN-010 garante essa ausência. O câmbio segue o mesmo desenho em `cambio.py`
(DT-016). Os textos das mensagens ficam em `mensagens.py`, copiados das tabelas
da spec (RN-001, RN-007, RN-011). Cada texto vive num único lugar.

## 5. Decisões técnicas

### DT-001 — Python 3.9+ só com biblioteca padrão

**Contexto:** o README precisa rodar sem ajuste manual (rubrica, critério 5). O
avaliador roda o sistema e os testes na máquina dele. O `/usr/bin/python3` do
macOS (Command Line Tools) é o 3.9.6.
**Decisão:** Python 3.9+, sem nenhuma dependência externa. Sintaxe e recursos
posteriores ao 3.9 não são usados:
- `X | Y` em tipos: usar `Optional[X]` / `Union[X, Y]` do `typing`; em
  `isinstance`, tupla de tipos;
- `match`/`case`;
- `@dataclass(slots=..., kw_only=...)`, `zip(strict=...)`, `typing.TypeAlias`;
- vários gerenciadores num `with (...)` entre parênteses;
- `TestCase.enterContext` (3.11).

`list[str]` e `dict[str, str]` valem (3.9).
**Alternativa descartada:** Kotlin/JVM, porque exige JDK e rede no primeiro
build. Node 22, porque não tem decimal nativo e a leitura do texto do número
depende do Node 21+. Go, porque exige Go instalado; via Docker, troca isso por
exigir Docker e montar volumes para `--input`/`--output`, uma camada a mais
para falhar no avaliador.
**Consequência:** zero instalação. O 3.9 está sem atualizações desde out/2025,
o que pesa pouco: só biblioteca padrão, sem execução como serviço. Por outro lado, a tipagem é dinâmica e erro
de tipo só aparece em teste, o que se compensa com testes por regra e anotações
de tipo.

### DT-002 — Número lido como o texto escrito no arquivo

**Contexto:** a AMB-026 conta casas decimais "como estão escritas", inclusive
`33.330`, e recusa expoente (`4.5e1`). A leitura padrão converte para `float`
e perde as duas coisas. Desde a 1.2, vale também para a política e o câmbio
(§4.4: "os números seguem as definições do §4.1").
**Decisão:** `json` com `parse_float=NumeroLido` e `parse_int=NumeroLido`. O
módulo entrega a essas funções o texto exato do literal (verificado:
`'33.330'`, `'4.5e1'`, `'-45.00'`, `'89'`). Regras aplicadas sobre
`literal`, em `numeros.py` (comuns aos três arquivos):
- expoente: `e` ou `E` no texto → tipo inválido;
- casas: dígitos depois do `.` no texto; mais de 2 → `valor_casas_decimais`
  (entrada) ou arquivo inválido (limite e limiar da política);
- quantia: `Decimal(literal)`; `< 0` → `valor_negativo`, `== 0` → `valor_zero`.

`parse_constant` rejeita `NaN`/`Infinity`, que não são JSON válido (RFC 8259):
o arquivo é ilegível (RN-001 item 1; AMB-030 para política e câmbio).
**Alternativa descartada:** `parse_float=Decimal`. O `Decimal` guarda o zero à
direita, mas reescreve a notação (`4.5e1` vira `4.5E+1`) e números sem ponto
continuariam `int`. O texto bruto é mais simples e completo.
**Consequência:** toda checagem de número fica sobre o texto, sem ambiguidade.
Como nenhum número vira `int`/`float`, `True`/`False` nunca se confundem com
número (em Python, `bool` é subclasse de `int`). Os tipos são testados com
`type(v) is bool` e `isinstance(v, NumeroLido)`. A `taxa` sai na saída como
o seu `literal` (§4.3: "como está no arquivo de câmbio").

### DT-003 — `Decimal` para todo valor monetário; um arredondamento, na conversão *(alterada na 1.2)*

**Contexto:** "valores e somas são exatos ao centavo" (AMB-026, complemento). As
fronteiras de R$ 100,00 (RN-008) e do limite (RN-009) quebram com conta
aproximada (caso 49). Desde a 1.2, o valor convertido é arredondado ao
centavo, meio centavo para cima, uma vez (AMB-036): 58,265 → 58,27;
85,554 → 85,55.
**Decisão:** todo valor monetário do núcleo é `Decimal`, construído do
`literal` (da entrada, da política ou do câmbio) ou de constante escrita como
texto (`Decimal("0.00")`, `Decimal("0.01")`). Comparações por valor
(`45 == 45.00` em `Decimal`), o que atende à duplicata "como quantia" (RN-006).
O único arredondamento é em `cambio.em_reais`:
`(valor * taxa).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)`. Em `BRL`,
`valor_em_reais` é o próprio `valor` (sem `quantize`). Daí em diante, somas e
`min` não criam casas novas.
**Alternativa descartada:** o arredondamento padrão do contexto do `Decimal`
(`ROUND_HALF_EVEN`, meio para o par), que daria 58,26 no caso 72 e contraria a
AMB-036. Centavos em `int`: igualmente exato, mas exige converter texto em
centavos à mão e reimplementar o meio-para-cima. `float` é proibido neste
projeto.
**Consequência:** o caso 49 passa por construção; os casos 72 e 73 fixam o
modo de arredondamento. O `quantize` é explícito e local (não muda o contexto
global do `Decimal`). A conversão para número de saída é feita só na
`escrita` (DT-007). Como a despesa tem valor > 0 (RN-002) e a taxa é > 0
(§4.4), "meio para cima" e `ROUND_HALF_UP` coincidem.

### DT-004 — Texto exato de valores não-texto nas mensagens (AMB-025)

**Contexto:** "data de fim inválida: <valor>" cita um valor não-texto "escrito
como está no arquivo". Depois de lido, `["2026-07-31"]` é uma lista e o
espaçamento original se perde.
**Decisão:** um decodificador `json.JSONDecoder` com `parse_object` próprio.
Ele envolve a leitura de cada valor de um objeto, guarda o trecho do arquivo
entre o início e o fim do valor e devolve `ObjetoLido` com `fontes[chave]`.
Usa o leitor em Python puro do módulo (`json.scanner.py_make_scanner`), o
único que aceita `parse_object` próprio. Verificado: `"fim": [ "2026-07-31" ]`
→ `fontes["fim"] == '[ "2026-07-31" ]'`.
**Alternativa descartada:** (a) reescrever o valor com `json.dumps` compacto,
mais simples, mas que diverge do arquivo quando há espaços entre os elementos e
contraria "como está no arquivo"; (b) escrever um leitor de JSON próprio, que
seria mais código e mais risco do que envolver o do módulo.
**Consequência:** a mensagem cita o texto exato. O leitor em Python puro é mais
lento que o em C, sem efeito no tamanho de entrada deste sistema. Depende de
uma função não documentada do módulo `json` (risco no §7, coberto por teste).

### DT-005 — Núcleo puro, I/O nas bordas, passos do §8 explícitos *(alterada na 1.2)*

**Contexto:** a mudança de requisito do dia 2 (rubrica, critério 3) deve entrar
com diff cirúrgico. Na 1.2, o núcleo passa a depender de dados que vêm de
arquivo (política, câmbio).
**Decisão:** `motor.processar(documento, politica, cambio) -> EntradaInvalida |
Processado` chama os passos do §8 em sequência, um módulo por bloco de regras
(tabela do §2). `politica` e `cambio` chegam já validados (passo 0 do §8 fica
na `cli`, que é quem lê arquivo). Os motivos de recusa são acumulados por
passo, então a ordem exigida pela RN-007 sai da própria ordem dos passos; a
cotação (RN-015) é um passo entre o período e a duplicata, como na RN-007. Uma
checagem que depende de campo inválido não é feita (RN-007): cada passo recebe
só os campos válidos da despesa.
**Alternativa descartada:** um script único lendo, calculando e escrevendo.
Menos arquivos, mas a regra fica misturada com I/O e o teste de regra passa a
precisar de arquivo e processo. Na 1.2, também descartado: o motor receber os
caminhos e ler a política e o câmbio ele mesmo, que poria I/O no núcleo e
obrigaria todo teste de regra a escrever arquivo.
**Consequência:** cada RN pode ser testada chamando o núcleo com uma entrada
em texto, sem disco; os testes de regra usam a `Politica` e o `Cambio` padrão
lidos uma vez no `tests/apoio.py`, ou uma política montada em texto quando o
Aceite pede outra. Uma regra nova vira um passo novo ou uma mudança num passo
só.

### DT-006 — Política em constantes num único módulo *(cai na 1.2)*

Substituída pela DT-013 (D-017, AMB-029: "nenhum limite, categoria ou taxa fica
escrito no sistema"). O argumento da 1.1 — mudar um limite é mudança de spec —
deixou de valer: o comunicado v4 diz que a tabela "muda sem aviso" e é mantida
pelo financeiro. Mantida aqui só como histórico; o código e o teste que a
fixavam (`politica.LIMITE_DIARIO`, `test_rn010_politica_sem_ampliacao`) mudam
nas tasks T-025 e T-028.

### DT-007 — Serializador de saída próprio *(alterada na 1.2)*

**Contexto:** o `json.dumps` não escreve `Decimal`. Converter para `float`
reintroduz a conta aproximada e perde os zeros (`60.0`). Converter para texto
muda o tipo do campo (o §4.3 exige número). Na 1.2, a saída ganha `tabela`,
`origem_limite`, `moeda`, `taxa`, `data_taxa` e `valor_em_reais` (AMB-038,
AMB-039), e a `taxa` sai "como está no arquivo de câmbio".
**Decisão:** `escrita.py` tem um serializador pequeno para os tipos que a saída
usa (`dict`, `list`, `str`, `bool`, `None`, `int`, `Decimal`, `NumeroLido`).
Textos são escritos com `json.dumps(s, ensure_ascii=False)`. `Decimal` vira
número com duas casas (`60.00`), e `NumeroLido` vira o próprio `literal` (o
`valor` e a `taxa` "como vieram"). Arquivo em UTF-8, com indentação de 2
espaços e chaves na ordem das tabelas do §4:
- topo: `status`, `colaborador`, `periodo`, `tabela`, `total_reembolsavel`,
  `grupos`, `despesas_recusadas`;
- grupo: `data`, `categoria`, `despesas`, `valor_informado`, `limite`,
  `origem_limite`, `valor_reembolsavel`, `situacao`, `justificativa`;
- despesa do grupo (AMB-038): `id`, `descricao`, `valor`, `moeda`, [`taxa`,
  `data_taxa` só se a moeda não é `BRL`], `valor_em_reais`, `tem_nota_fiscal`.

**Alternativa descartada:** subclasse de `float` com `repr` próprio, que não
funciona porque o codificador em C ignora o `repr` da subclasse. Trocar
marcadores no texto depois de serializar é frágil. Na 1.2, também descartado:
escrever a `taxa` como `Decimal` com duas casas, que reescreveria uma taxa com
mais casas no arquivo e contraria "como está no arquivo de câmbio".
**Consequência:** a saída é exata e determinística (§9), com os acentos das
mensagens legíveis no arquivo.

### DT-008 — Formatação `R$` própria, sem `locale`

**Contexto:** AMB-023: `R$ 1.480,00`.
**Decisão:** função em `formatacao.py` que formata o `Decimal` com duas casas e
separador de milhar (`f"{v:,.2f}"`) e troca `,`↔`.`.
**Alternativa descartada:** módulo `locale` com `pt_BR`, porque depende de o
locale estar instalado na máquina do avaliador, o que não é garantido.
**Consequência:** a mesma saída em qualquer máquina. Com a DT-003, todo valor
formatado já tem no máximo duas casas: a formatação não arredonda nada.

### DT-009 — Datas validadas por padrão ASCII + calendário

**Contexto:** "data real AAAA-MM-DD" (RN-001, RN-002; na 1.2 também as chaves
do câmbio, §4.4). O `date.fromisoformat` do Python 3.11+ aceita outros
formatos (`20260701`, `2026-W27-1`), e `\d` em expressão regular aceita dígitos
não ASCII.
**Decisão:** texto que casa por inteiro com `[0-9]{4}-[0-9]{2}-[0-9]{2}` e
que forma uma data com `date(ano, mes, dia)` (que recusa `2026-02-30`).
Competência: `[0-9]{4}-(0[1-9]|1[0-2])`. A mesma função (`data_real`) valida
as datas do câmbio.
**Alternativa descartada:** `date.fromisoformat`, que aceita formatos que a
spec recusa e muda conforme a versão do Python.
**Consequência:** o formato aceito é o da spec, igual em qualquer versão e nos
dois arquivos.

### DT-010 — Linha de comando com `argparse` restrito *(alterada na 1.2)*

**Contexto:** §4 e AMB-028: comando fora da interface → uso no terminal, nenhum
arquivo, falha (caso 54). Saída não gravável → falha (caso 53). Na 1.2:
`--politica` e `--cambio` opcionais, sem caminho → comando fora da interface
(AMB-028, complemento 2); política ou câmbio ausente, ilegível ou fora do
formato → falha, sem arquivo, verificados antes da entrada e os dois sempre
(AMB-030; casos 56–58, 80 e 81).
**Decisão:** `argparse` com o subcomando `calcular` obrigatório; `--input`,
`--output` obrigatórios; `--politica` e `--cambio` opcionais, cada um com um
valor obrigatório quando aparece (`--politica` sem valor é erro do
`argparse`); `allow_abbrev=False` (`--inp`, `--pol` não valem) e
`add_help=False`. Ordem na `main`:
1. argumentos (erro → uso, código 2);
2. política e câmbio: `leitura.ler_arquivo` + `politica.validar` /
   `cambio.validar` nos **dois** arquivos; se algum falhar, uma linha por
   arquivo com problema no terminal (o caminho e o `ProblemaArquivo`), nada
   gravado, código 1;
3. entrada, motor, escrita (saída não gravável → código 1).

Códigos de término: `0` quando a saída foi gravada (inclusive
`entrada_invalida`), `1` quando a execução falhou sem saída (saída não
gravável, política ou câmbio inválido), `2` quando o comando está fora da
interface. Os textos das falhas de execução ficam em `mensagens.py`; a spec
pede "mensagem que identifica o arquivo e o problema" sem fixar o texto.
**Alternativa descartada:** ler `sys.argv` à mão, o que dá mais código e
mensagens de uso piores. Na 1.2, também descartados: (a) um código próprio
(`3`) para política/câmbio inválido — a spec trata os dois casos de falha de
execução da mesma forma (AMB-030 remete à AMB-028, decisão 2) e nenhum
consumidor distingue; (b) parar na primeira falha (só a política) — a AMB-030
diz que os dois são sempre verificados, e mostrar os dois poupa uma rodada a
quem executa.
**Consequência:** os dois tipos de falha da spec (execução e chamada) ficam
distinguíveis pelo código, e a mensagem de uso é a padrão de terminal. O
caso 58 (política inválida e entrada inválida) sai pela ordem dos passos: a
entrada não chega a ser lida.

### DT-011 — `unittest` com nomes rastreáveis, teste de rastreabilidade e substituição de teste *(alterada na 1.2)*

**Contexto:** rubrica, critério 2: dá para ir de qualquer regra ao teste e
vice-versa. Exigir só um teste por RN não basta: uma RN sai de `PENDENTES` com
o primeiro teste e o resto do seu Aceite pode ficar sem teste (aconteceu com a
RN-001 depois da T-002). Na 1.2, alguns testes de tasks concluídas ficam com
nome falso (ex.: `test_rn004_d014_maiusculas_grupo_alimentacao_60`: d-014
passa a reembolsar R$ 61,00) e precisam ser trocados sem reescrever o Aceite
da task antiga, que é histórico.
**Decisão:** nomes de teste começam pelo ID da spec (§6 deste plano). Um teste,
`test_rastreabilidade.py`, lê o `spec.md`, extrai os IDs `RN-NNN` do §5 e os
números dos casos do §7, e falha se algum não tiver teste com o nome
correspondente. Um segundo teste, no mesmo arquivo, lê o `tasks.md` e, para
cada task marcada `[x]`, extrai os nomes `test_*` entre crases do item
**Aceite** e falha se algum não existir, com o nome exato, como método de teste
em `tests/`. Ele também falha se uma task `[x]` não tiver nenhum nome
extraído, para que uma mudança de formato do `tasks.md` não desligue a
checagem em silêncio. Qualificações em prosa do Aceite (ex.: "com `PENDENTES`
vazia") não são conferidas por ele.

**Substituição (1.2):** uma task nova pode ter o item
``**Substitui:** `test_antigo` → `test_novo` (D-NNN)``. Para as tasks `[x]`,
o teste de rastreabilidade aceita um nome do Aceite antigo que não existe mais
quando uma substituição de task `[x]` o leva a um nome que existe; e falha se
o nome antigo de uma substituição ainda existir (os dois não convivem). Um
teste cujo nome continua verdadeiro mantém o nome e muda o conteúdo na task da
regra que mudou; não precisa de substituição.

**Alternativa descartada:** `pytest` com marcadores, que daria mais recursos
mas é dependência externa. Rastreabilidade só por convenção também foi
descartada, porque não avisa quando a spec ganha um caso sem teste. Na 1.2,
também descartados: (a) editar o Aceite das tasks antigas para o nome novo,
que apaga do `tasks.md` o que foi aceito naquela task; (b) manter o nome
antigo com conteúdo novo, que deixa um teste com nome falso (`..._60` que
confere 61).
**Consequência:** quando a spec mudar, o teste de rastreabilidade aponta o que
falta testar antes de qualquer código. Marcar `[x]` numa task exige o Aceite
inteiro com teste, renomear um teste citado num Aceite quebra a suíte, e toda
troca de nome fica registrada, com a decisão que a causou, na task que a fez.

### DT-012 — Algoritmo de duplicata e id repetido (RN-003, RN-006, AMB-027) *(alterada na 1.2)*

**Contexto:** a RN-006 compara só despesas de id diferente; a AMB-027 recusa
as "demais" de um conjunto citando a primeira. O plano precisa de um algoritmo
que satisfaça ao mesmo tempo os casos 28 e 51 do §7. Na 1.2, a moeda entra na
comparação (AMB-011, complemento v4).
**Decisão:**
- RN-003: percorre as despesas na ordem. Para cada `id` texto não vazio,
  calcula `id_comparacao`. Se essa chave já apareceu, adiciona `id_repetido`
  citando o `id` da primeira, como veio.
- RN-006: entre as despesas sem erro de formato, a chave de conteúdo é
  `(data, categoria normalizada, descricao, fornecedor, valor Decimal,
  tem_nota_fiscal, moeda normalizada)`, com moeda ausente = `BRL`. A despesa
  recebe `duplicata de <id da primeira do conjunto>` quando alguma despesa
  **anterior** com a mesma chave tem `id_comparacao` diferente do dela.
- Caso 28 (`x`, `x`, mesmo conteúdo): a segunda só tem anterior com o mesmo id,
  então recebe `id_repetido` e não `duplicata`.
- Caso 51 (`x`, `y`, `x`): a nº 2 tem anterior `x` ≠ `y`, então recebe
  `duplicata de x`. A nº 3 tem anterior `y` ≠ `x`, então recebe `id_repetido`
  e `duplicata de x`.

**Alternativa descartada:** marcar como duplicata toda despesa do conjunto que
não é a primeira. Isso contradiz o caso 28. Na 1.2, também descartado:
comparar o `valor_em_reais` em vez de valor + moeda — duas despesas de moedas
diferentes poderiam coincidir em reais, e a RN-006 compara a moeda.
**Consequência:** esta é a leitura literal das frases da RN-006, sem regra
nova. Os casos 28, 29, 34 e 51 e o Aceite de moeda da RN-006 a fixam em teste.

### DT-013 — Política lida de arquivo e convertida numa estrutura imutável *(nova na 1.2)*

**Contexto:** AMB-029: a política vem de arquivo, a cada execução; nenhum
limite fica no sistema. AMB-030 e §4.4: o arquivo é validado antes da entrada.
RN-014: tabela do colaborador por categoria, com centro de custo e nomes de
categoria comparados normalizados.
**Decisão:** `politica.validar(documento)` percorre o `ObjetoLido` na ordem do
§4.4 e devolve `Politica` (§3) ou o primeiro `ProblemaArquivo`. Nomes de centro
de custo e de categoria são guardados com a chave normalizada (minúsculas, sem
brancos nas pontas, AMB-021) e com o nome como no arquivo (para `tabela`,
AMB-039, e para a lista de aceitas, RN-004). Um nome cuja chave normalizada
já apareceu no mesmo objeto (centro de custo em `centros_custo`, categoria na
mesma tabela) é `ProblemaArquivo` (AMB-030, complemento; D-033). Campos fora do §4.4 (`versao`,
`vigencia`, `moeda_base`, `periodicidade`, `observacao`,
`acrescimo_em_viagem_percentual`) não são lidos. `tabela_do_colaborador` monta
a `TabelaColaborador` uma vez por execução (§4).
**Alternativa descartada:** (a) as constantes da DT-006, que contrariam a
AMB-029; (b) passar o `ObjetoLido` cru ao núcleo e consultá-lo em cada regra,
que espalharia a validação e a normalização por `recusa_individual`, `calculo`
e `resultado` e repetiria a busca a cada despesa; (c) manter as constantes como
valor padrão quando falta o arquivo, descartada pela própria spec (AMB-029).
**Consequência:** as regras deixam de importar `politica` como módulo de
constantes e passam a receber a `TabelaColaborador`; o teste de cada regra
escolhe a política (padrão ou montada em texto). Um campo novo no arquivo que a
spec não lê não muda nada.

### DT-014 — Leitura e validação dos arquivos de política e câmbio *(nova na 1.2)*

**Contexto:** AMB-030: arquivo ausente, ilegível ou fora do formato do §4.4 é
falha de execução, com mensagem que identifica o arquivo e o problema. §4.4:
números como no §4.1 (sem expoente; casas como escritas).
**Decisão:** a `cli` lê os dois arquivos com o mesmo `leitura.ler_arquivo` da
entrada (mesmos `NumeroLido`, `ObjetoLido`, `Ilegivel`). A validação é pura,
em `politica.validar` e `cambio.validar`, e para no primeiro problema de cada
arquivo. O problema é um texto com o lugar no arquivo e o que falhou (ex.:
`centros_custo.CC-ADM.alimentacao.limite: número negativo`), montado com
moldes de `mensagens.py`; `Ilegivel` vira "arquivo ilegível". A `cli`
acrescenta o caminho e o tipo do arquivo.
**Alternativa descartada:** (a) `json.load` padrão, que leria `float` (proibido)
e aceitaria expoente e zeros à direita; (b) mostrar todos os problemas de um
arquivo, que exigiria acumular erros numa estrutura aninhada para um caso que
quem executa corrige de uma vez; (c) validar com `jsonschema` (dependência
externa).
**Consequência:** a leitura e as regras de número são as mesmas nos três
arquivos, com os mesmos testes técnicos (DT-002, DT-004). O texto exato da
mensagem é escolha do plano, não da spec: os testes de CLI conferem o caminho
do arquivo na mensagem, o código 1 e a ausência do arquivo de saída, não a
frase inteira.

### DT-015 — Caminhos padrão relativos ao pacote *(nova na 1.2)*

**Contexto:** AMB-029: sem `--politica`/`--cambio`, valem
`exemplos/envelope/politica-v4.json` e `exemplos/envelope/cambio.json` "do
repositório do sistema, qualquer que seja a pasta de onde o comando roda"
(caso 55).
**Decisão:** em `cli.py`,
`RAIZ = Path(__file__).resolve().parent.parent` e os dois padrões como
`RAIZ / "exemplos" / "envelope" / ...`. Os caminhos ficam só na `cli` (borda);
o núcleo não os conhece. `tests/apoio.py` usa as mesmas constantes para ler a
política e o câmbio padrão dos testes de regra.
**Alternativa descartada:** (a) caminho relativo à pasta atual, que falha no
caso 55; (b) variável de ambiente, que é interface além do §4; (c)
`importlib.resources`, que exige os arquivos dentro do pacote, e eles estão em
`exemplos/`, onde a spec os põe.
**Consequência:** `python3 -m reembolso calcular --input … --output …` funciona
de qualquer pasta, desde que o pacote rode do clone do repositório (como o
README manda).

### DT-016 — Taxa vigente por busca binária nas datas da moeda *(nova na 1.2)*

**Contexto:** AMB-035: taxa da data da despesa; sem ela, a da data anterior
mais próxima com taxa para a moeda, sem limite de dias; sem nenhuma,
`moeda_sem_cotacao`. RN-015: moedas comparadas normalizadas (maiúsculas, sem
brancos nas pontas); `BRL` não consulta o câmbio.
**Decisão:** `cambio.validar` monta, para cada moeda normalizada, a lista
`(data, NumeroLido)` em ordem crescente de data; duas moedas com a mesma chave
normalizada na mesma data são `ProblemaArquivo` (AMB-030, complemento; D-033),
e também a mesma data escrita duas vezes, conferida em `ObjetoLido.chaves`
(D-034). `taxa_vigente(cambio, moeda,
data)` usa `bisect_right` nas datas e pega a anterior ou igual; se não houver,
devolve `None` (o motivo `moeda_sem_cotacao` é montado em
`recusa_individual`, que conhece a moeda e a data como vieram). `BRL` nunca
chega a `taxa_vigente`.
**Alternativa descartada:** (a) voltar dia a dia a partir da data da despesa,
que precisa de um limite de dias para terminar e a AMB-035 diz que não há
limite; (b) dicionário só por data, como no arquivo, que obriga a varrer todas
as datas para achar a anterior com taxa daquela moeda (USD e EUR podem ter
datas diferentes).
**Consequência:** a busca é exata nos casos 70 (sábado → sexta) e 71 (antes da
primeira taxa → `None`) e não depende da ordem das datas no arquivo.

## 6. Estratégia de testes

- **Nível:**
  - **Unitário sobre o núcleo (~85%):** cada teste monta uma entrada em texto
    JSON (para passar pela leitura real dos números) e chama
    `motor.processar`, sem disco, com a política e o câmbio padrão lidos uma
    vez em `tests/apoio.py` (DT-015) ou com uma política montada em texto
    quando o Aceite pede outra (ex.: limiar diferente).
  - **Ponta a ponta (~15%):** em `test_cli.py` e `test_exemplo.py`, roda
    `python3 -m reembolso calcular …` como processo real, em pasta temporária,
    e confere arquivo e código de término.
- **Entrada-base dos testes:** o §7 fixa "salvo indicação, centro de custo fora
  da política (tabela `padrao`)" (D-022). A entrada-base de `tests/apoio.py`
  usa um centro de custo que não está na política padrão; os testes cujo Aceite
  cita um centro de custo (CC-ENG-PLATAFORMA, CC-COMERCIAL, CC-ADM,
  CC-SUPORTE-N2) o informam explicitamente.
- **Comando:** `/usr/bin/python3 -m unittest` (descobre `tests/`).
- **Cada `RN-NNN` da spec tem teste?** Sim. Um arquivo por RN, com um teste por
  item do **Aceite** da RN. O `test_rastreabilidade.py` (DT-011) falha se
  faltar teste para alguma RN ou caso do §7.
- **Casos de borda da seção 7 da spec:** `test_casos_borda.py` tem um teste
  por linha do §7, nomeado com o número do caso. Os casos de linha de comando e
  de arquivo de política/câmbio (52–58, 80 e 81) ficam em `test_cli.py` com o mesmo
  padrão de nome. Quando um caso repete um item de Aceite de RN, o teste existe
  nos dois lugares, de propósito: um rastreia a regra, o outro rastreia o caso.
- **Forma dos arquivos do §4.4:** `test_politica.py` e `test_cambio.py`, com
  prefixo `test_secao44_` (forma válida e inválida) e `test_dt013_`/`test_dt016_`
  (estrutura e busca de taxa).
- **Critérios do §9:**
  - `test_exemplo.py` compara as três saídas do §4.3 com as gravadas pela CLI,
    valor a valor (números lidos como `Decimal`), lendo os blocos JSON da
    própria spec.
  - `test_invariantes.py` roda os três exemplos e todas as entradas de
    `fixtures/` e verifica que toda despesa aparece uma vez, que o
    `valor_reembolsavel` fica entre 0 e o limite **da tabela do colaborador**
    (RN-014) e que duas execuções dão bytes iguais.
- **Nomenclatura:** `test_<id da spec>_<o que verifica>`, com IDs em minúsculas
  e sem hífen.

  | Origem na spec | Arquivo | Exemplo de nome |
  |---|---|---|
  | RN-001 … RN-015, Aceite | `test_rnNNN_<tema>.py` | `test_rn015_meio_centavo_para_cima` |
  | §7, caso N | `test_casos_borda.py` / `test_cli.py` | `test_caso72_conversao_meio_centavo` |
  | §4.3 (exemplos) | `test_exemplo.py`, `test_rn012_*` | `test_exemplo_saida_igual_secao_4_3` |
  | §4.4 (arquivos) | `test_politica.py`, `test_cambio.py` | `test_secao44_politica_limite_negativo_invalido` |
  | §9 | `test_invariantes.py` | `test_criterio9_toda_despesa_aparece_uma_vez` |

  Busca nos dois sentidos: `grep -rn "rn015\|caso72" tests/` leva da spec ao
  teste, e o prefixo do nome leva do teste à spec.

**Mapa RN → teste** (um teste por item de Aceite):

| RN | Arquivo | Itens de Aceite cobertos |
|---|---|---|
| RN-001 | `test_rn001_entrada_inteira.py` | 14 |
| RN-002 | `test_rn002_formato_despesa.py` | 16 (14 da 1.1 + moeda ausente/nula + moeda tipo/vazia) |
| RN-003 | `test_rn003_id_repetido.py` | 3 |
| RN-004 | `test_rn004_categoria.py` | 9 (com a política v4: tabela do colaborador, dois motivos, limite zero) |
| RN-005 | `test_rn005_periodo.py` | 3 |
| RN-006 | `test_rn006_duplicatas.py` | 8 (7 da 1.1 + moeda) |
| RN-007 | `test_rn007_recusa_individual.py` | 3 + ordem completa dos motivos (com `categoria_fora_do_centro_de_custo` e `moeda_sem_cotacao`) e mensagens da tabela |
| RN-008 | `test_rn008_nota_fiscal.py` | 8 (6 da 1.1 com a política v4 + e-005 + e-003) + limiar vindo da política |
| RN-009 | `test_rn009_limite_diario.py` | 7 |
| RN-010 | `test_rn010_sem_ampliacao_viagem.py` | 1 + `Politica` sem campo de ampliação, mesmo com `acrescimo_em_viagem_percentual` no arquivo |
| RN-011 | `test_rn011_justificativa.py` | 5 + as três frases de justificativa |
| RN-012 | `test_rn012_total_completude.py` | 3 (três exemplos) |
| RN-013 | `test_rn013_dia_da_semana.py` | 1 |
| RN-014 | `test_rn014_tabela_colaborador.py` | 7 |
| RN-015 | `test_rn015_conversao_moeda.py` | 9 |

**Mapa §7 → teste:** casos 1–51 e 59–79 em `test_casos_borda.py` como
`test_casoNN_<resumo>`. Casos 52–58, 80 e 81 em `test_cli.py`.

**Testes técnicos do plano** (não são regra de negócio; prefixo `test_dt`):
`test_dt002_numero_lido_como_texto`, `test_dt004_fonte_exata_de_valor`,
`test_dt007_saida_sem_float`, `test_dt007_taxa_como_no_arquivo`,
`test_dt009_data_rejeita_formatos_iso_alternativos`,
`test_dt011_task_concluida_tem_teste_de_todo_aceite`,
`test_dt011_substituicao_aponta_teste_existente`,
`test_dt013_*`, `test_dt016_*`.

## 7. Riscos

| Risco | Probabilidade | O que faço se acontecer |
|---|---|---|
| `json.scanner.py_make_scanner` (não documentado) muda numa versão futura do Python (DT-004) | baixa | `test_dt004_fonte_exata_de_valor` falha primeiro; substituir por um leitor próprio de JSON só para capturar trechos, sem mudar o núcleo |
| Máquina do avaliador com Python < 3.9 | baixa | README declara a versão; o código evita recursos posteriores a 3.9 (DT-001); `__main__` checa a versão e termina com mensagem clara |
| Recurso do 3.10+ entrar por descuido (o `python3` desta máquina é o do Homebrew, mais novo) | média | suíte rodada com `/usr/bin/python3 -m unittest` (3.9) antes de cada commit |
| `float` entrar por descuido (ex.: `json.loads` padrão num teste, `Decimal(0.1)`) | média | `test_dt007_saida_sem_float` e o caso 49; regra de convenção no CLAUDE.md: nunca `float` em dinheiro |
| Arredondamento errado na conversão (meio para o par do contexto padrão do `Decimal`) | média | `quantize` explícito com `ROUND_HALF_UP` (DT-003); casos 72 e 73 |
| `bool` aceito como número ou número como `bool` | média | DT-002 tira `int`/`float` da árvore; testes `tem_nota_fiscal: 1` → `tipo_invalido` e `valor: true` → `tipo_invalido` |
| Mensagem com texto ligeiramente diferente da tabela da spec | média | textos só em `mensagens.py`; testes comparam a mensagem inteira, copiada da spec |
| Teste de regra antigo passando por coincidência com a política v4 (ex.: entrada-base no CC-ENG-PLATAFORMA, cuja alimentação é R$ 75,00) | alta na transição | entrada-base fora da política (§6); testes que citam centro de custo o informam; teste que conferia a premissa antiga é trocado na task da regra (DT-011, substituição) |
| Política padrão alterada pelo financeiro quebra os testes de regra (o arquivo "muda sem aviso") | média | os testes de regra leem `exemplos/envelope/politica-v4.json`, que é a política da spec (§7, AMB-029); se o arquivo mudar, a spec muda antes (D-NNN) |
| Mudança de requisito tocar várias regras | média | entra pela spec → `test_rastreabilidade` aponta os testes faltantes → muda só o passo afetado (DT-005) |
