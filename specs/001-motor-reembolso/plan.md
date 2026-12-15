# Plano Técnico — Motor de Cálculo de Reembolso

**Versão:** 1.1 · **Baseado na spec:** 1.1 (até D-016)

> Aqui mora o COMO. Este arquivo pode e deve falar de linguagem, biblioteca e
> arquitetura. O que ele **não** pode é introduzir regra de negócio nova — se
> apareceu uma, ela pertence à `spec.md`.

---

## 1. Stack

| Escolha | O quê | Por quê | O que descartei e por quê |
|---|---|---|---|
| Linguagem | Python 3.9+, **só biblioteca padrão** | `python3` já vem no macOS (`/usr/bin/python3`, 3.9.6) e na maioria dos Linux; sem `pip`, sem venv: o README roda sem ajuste (rubrica, critério 5) | Kotlin/JVM: exige JDK 17+ e rede para baixar dependências na primeira execução. Node 22: sem tipo decimal nativo e a leitura do número como escrito (`context.source`) só existe a partir do Node 21. Go (direto ou via Docker): exige Go ou Docker no avaliador, e Docker obriga a montar volumes para os caminhos de `--input`/`--output` (DT-001) |
| Testes | `unittest` (biblioteca padrão) | `python3 -m unittest` sem instalar nada | `pytest`: mais ergonômico, mas é dependência externa |
| Parsing/validação | módulo `json` com leitura do número como texto e captura do texto exato de cada valor (DT-002, DT-004); validação escrita à mão, campo a campo, na ordem da spec | as mensagens e a ordem dos motivos são definidas pela spec (RN-001, RN-007); uma biblioteca de schema imporia mensagens e ordem próprias | `jsonschema`/`pydantic`: dependência externa, mensagens próprias, ordem de erros não controlável |
| Aritmética monetária | `decimal.Decimal` construído a partir do **texto** do número no arquivo; nunca `float` | exato ao centavo (AMB-026, complemento): 5.12 + 71.51 + 23.37 == 100.00 | `float`: 5.12 + 71.51 + 23.37 = 100.00000000000001, que é "acima de R$ 100,00" e recusaria a data do caso 49. Centavos em `int`: também exato, mas exige converter o texto à mão; o `Decimal` lê o texto direto (DT-003) |

## 2. Arquitetura

```
                 ┌──────────────────────── I/O ─────────────────────────┐
argv ──► cli ──► leitura ──► [documento lido] ──► motor ──► [resultado] ──► escrita ──► arquivo
          │  (arquivo → árvore JSON                (núcleo puro,             (resultado → texto
          │   com números como texto               sem I/O)                   JSON → arquivo)
          │   e texto-fonte dos valores)
          └─► código de término (0 / 1 / 2) e mensagens no terminal
```

Dentro do `motor`, os passos do §8 da spec, um módulo por bloco:

```
motor.processar(documento)
  1  validacao_entrada   RN-001          → EntradaInvalida(erro) | entrada válida
  2–7 recusa_individual  RN-002..RN-007  → avaliação de cada despesa (motivos em ordem)
  8–9 calculo            RN-008..RN-010  → grupos (data × categoria) com situação e valor
  10 resultado           RN-011, RN-012  → justificativas, total, estrutura da saída
```

| Peça | Responsabilidade | Depende de |
|---|---|---|
| `cli` | lê `calcular --input --output`; erro de comando → uso no terminal, código 2 (caso 54); saída não gravável → mensagem, código 1 (caso 53); caso contrário, código 0 | `leitura`, `motor`, `escrita` |
| `leitura` | caminho → `DocumentoLido` ou `Ilegivel` (arquivo inexistente, sem leitura, não UTF-8, JSON inválido, raiz não objeto: RN-001 item 1, AMB-028) | `json` |
| `motor` | orquestra os passos 1–10 na ordem do §8; função pura | módulos do núcleo |
| `validacao_entrada` | RN-001 (tabela, ordem, mensagens) | `politica`, `mensagens` |
| `recusa_individual` | RN-002 a RN-007: formato, id repetido, categoria, período, duplicata, montagem dos motivos | `politica`, `mensagens` |
| `calculo` | RN-008 (nota por data), RN-009 (limite por grupo); RN-010 e RN-013 por ausência (nenhum ajuste por viagem ou dia da semana) | `politica` |
| `resultado` | RN-011 (justificativas), RN-012 (total, completude), ordenação de grupos | `mensagens`, `formatacao` |
| `politica` | limites, limiar de nota, categorias aceitas e sua ordem (§4) | — |
| `mensagens` | textos das tabelas da RN-001 e da RN-007 e das justificativas da RN-011 | `formatacao` |
| `formatacao` | `R$ 1.480,00` (AMB-023); texto de valor não-texto nas mensagens (AMB-025) | — |
| `escrita` | serializa o resultado em JSON UTF-8 com números exatos (DT-007) | — |

**Fronteiras:** o núcleo (`motor` e tudo abaixo dele) não abre arquivo, não lê
`argv`, não escreve no terminal e não termina o processo. Ele recebe uma árvore
já lida e devolve uma estrutura de resultado. Todo I/O fica em `cli`,
`leitura` e `escrita`. Uma mudança de regra de negócio mexe só no núcleo e nos
seus testes. Uma mudança de interface (por exemplo, trocar a CLI por um
endpoint) mexe só nas bordas.

**Estrutura de pastas:**

```
reembolso/
  __main__.py            # python3 -m reembolso → cli.main()
  cli.py  leitura.py  escrita.py                         # I/O
  motor.py  validacao_entrada.py  recusa_individual.py   # núcleo
  calculo.py  resultado.py  politica.py  mensagens.py  formatacao.py
  modelo.py              # estruturas do §3
tests/
  test_rn001_entrada_inteira.py … test_rn013_dia_da_semana.py   # um arquivo por RN
  test_casos_borda.py     # um teste por caso do §7
  test_exemplo.py         # saída do §4.3
  test_cli.py             # processo real: códigos de término, casos 52–54
  test_invariantes.py     # §9: completude, limites, determinismo
  test_rastreabilidade.py # toda RN e todo caso do §7 têm teste (DT-011)
  fixtures/               # entradas e saídas esperadas em JSON
```

## 3. Modelo de dados

Estruturas em `modelo.py`, como `dataclass(frozen=True)`, exceto as duas da
leitura, que precisam ser `dict`/valor simples.

**Da leitura (fronteira de I/O):**

| Estrutura | Campos | Para quê |
|---|---|---|
| `NumeroLido` | `literal: str` (texto exato do arquivo, ex. `"33.330"`, `"-45.00"`, `"4.5e1"`) | casas decimais contadas no texto (AMB-026), expoente detectado no texto (AMB-026, compl. 2), quantia exata por `Decimal(literal)` |
| `ObjetoLido(dict)` | o `dict` normal + `fontes: dict[str, str]` (texto exato de cada valor no arquivo) | mensagens que citam um valor não-texto "como está no arquivo" (AMB-025), ex. `[ "2026-07-31" ]` |
| `Ilegivel` | — | RN-001 item 1 |

**Do núcleo:**

| Estrutura | Campos principais |
|---|---|
| `Motivo` | `codigo: str`, `mensagem: str` (tabela da RN-007) |
| `DespesaValida` | `posicao: int`, `id: str` (como veio), `id_comparacao: str` (minúsculas, sem brancos nas pontas: AMB-022), `data: date`, `data_texto: str`, `categoria: str` (normalizada), `descricao: str`, `fornecedor: str`, `valor: Decimal`, `valor_literal: str`, `tem_nota_fiscal: bool` |
| `AvaliacaoDespesa` | `posicao: int`, `id_saida: str \| None` (nulo quando ausente ou inválido), `motivos: list[Motivo]`, `despesa: DespesaValida \| None`. Recusada ⇔ `motivos` não vazio |
| `Grupo` | `data`, `categoria`, `despesas: list[DespesaValida]`, `valor_informado: Decimal`, `limite: Decimal`, `valor_reembolsavel: Decimal`, `situacao: "integral" \| "parcial" \| "recusado"`, `justificativa: str` |
| `EntradaInvalida` | `erro: str` → saída do §4.2 |
| `Processado` | `colaborador`, `periodo` (cópias como vieram), `grupos: list[Grupo]`, `recusadas: list[AvaliacaoDespesa]`, `total_reembolsavel: Decimal` → saída do §4.3 |

A justificativa é um campo do `Grupo` e os motivos são campos da
`AvaliacaoDespesa`. Toda decisão carrega o próprio porquê até a saída. Na
saída, o `valor` de cada despesa é escrito a partir de `valor_literal` ("como
veio", §4.3). Os campos calculados (`valor_informado`, `limite`,
`valor_reembolsavel`, `total_reembolsavel`) são escritos com duas casas.

## 4. Como a política é representada

Os números da política ficam num único módulo, `politica.py`:

```python
LIMITE_DIARIO = {                      # RN-009; a ordem do dict é a ordem dos grupos na saída (§4.3)
    "alimentacao":       Decimal("60.00"),
    "transporte_urbano": Decimal("80.00"),
    "hospedagem":        Decimal("250.00"),
}
CATEGORIAS_ACEITAS = tuple(LIMITE_DIARIO)   # RN-004
LIMIAR_NOTA_FISCAL = Decimal("100.00")      # RN-008: exige nota quando soma da data > limiar
```

A ampliação de 50% em viagem (RN-010) **não** é representada: não há constante,
parâmetro nem ramo de código para ela. O teste da RN-010 garante essa
ausência. Os textos das mensagens ficam em `mensagens.py`, copiados das tabelas
da spec (RN-001, RN-007, RN-011). Cada texto vive num único lugar.

Por que constantes em código e não arquivo de configuração: ver DT-006.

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
e perde as duas coisas.
**Decisão:** `json` com `parse_float=NumeroLido` e `parse_int=NumeroLido`. O
módulo entrega a essas funções o texto exato do literal (verificado:
`'33.330'`, `'4.5e1'`, `'-45.00'`, `'89'`). Regras aplicadas sobre
`literal`:
- expoente: `e` ou `E` no texto → `tipo_invalido`;
- casas: dígitos depois do `.` no texto; mais de 2 → `valor_casas_decimais`;
- quantia: `Decimal(literal)`; `< 0` → `valor_negativo`, `== 0` → `valor_zero`.

`parse_constant` rejeita `NaN`/`Infinity`, que não são JSON válido (RFC 8259):
o arquivo é ilegível (RN-001 item 1).
**Alternativa descartada:** `parse_float=Decimal`. O `Decimal` guarda o zero à
direita, mas reescreve a notação (`4.5e1` vira `4.5E+1`) e números sem ponto
continuariam `int`. O texto bruto é mais simples e completo.
**Consequência:** toda checagem de número fica sobre o texto, sem ambiguidade.
Como nenhum número da entrada vira `int`/`float`, `True`/`False` nunca se
confundem com número (em Python, `bool` é subclasse de `int`). Os tipos são
testados com `type(v) is bool` e `isinstance(v, NumeroLido)`.

### DT-003 — `Decimal` para todo valor monetário

**Contexto:** "valores e somas são exatos ao centavo" (AMB-026, complemento). As
fronteiras de R$ 100,00 (RN-008) e do limite (RN-009) quebram com conta
aproximada (caso 49).
**Decisão:** todo valor monetário do núcleo é `Decimal`, construído do
`literal` ou das constantes de `politica.py` (escritas como texto). Comparações
por valor (`45 == 45.00` em `Decimal`), o que atende à duplicata "como quantia"
(RN-006). Nenhum arredondamento é feito: as entradas têm no máximo duas casas e
somas e `min` não criam casas novas.
**Alternativa descartada:** centavos em `int`, igualmente exato, mas exige
converter texto em centavos à mão e voltar para formatar. `float` é proibido
neste projeto.
**Consequência:** o caso 49 passa por construção. A conversão para número de
saída é feita só na `escrita` (DT-007).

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

### DT-005 — Núcleo puro, I/O nas bordas, passos do §8 explícitos

**Contexto:** a mudança de requisito do dia 2 (rubrica, critério 3) deve entrar
com diff cirúrgico.
**Decisão:** o `motor.processar(documento) -> EntradaInvalida | Processado`
chama os passos do §8 em sequência, um módulo por bloco de regras (tabela do
§2). Os motivos de recusa são acumulados por passo, então a ordem exigida pela
RN-007 sai da própria ordem dos passos. Uma checagem que depende de campo
inválido não é feita (RN-007): cada passo recebe só os campos válidos da
despesa.
**Alternativa descartada:** um script único lendo, calculando e escrevendo.
Menos arquivos, mas a regra fica misturada com I/O e o teste de regra passa a
precisar de arquivo e processo.
**Consequência:** cada RN pode ser testada chamando o núcleo com uma entrada
em texto, sem disco. Uma regra nova vira um passo novo ou uma mudança num passo
só.

### DT-006 — Política em constantes num único módulo

**Contexto:** onde vivem os limites (60 / 80 / 250), o limiar (100) e as
categorias.
**Decisão:** constantes em `politica.py` (§4 deste plano), com `Decimal` a
partir de texto.
**Alternativa descartada:** arquivo de configuração (JSON) lido na execução. A
política faz parte da spec: mudar um limite é mudança de spec, com entrada no
DECISIONS.md e testes novos, não ajuste de operação. Um arquivo externo criaria
mais um ponto de leitura, validação e falha, e um limite poderia mudar sem
passar pela spec.
**Consequência:** mudar um número da política é mudar uma linha e os testes que
citam aquele número. Uma regra com estrutura nova (ex.: limite por viagem) é
código novo, como deve ser.

### DT-007 — Serializador de saída próprio

**Contexto:** o `json.dumps` não escreve `Decimal`. Converter para `float`
reintroduz a conta aproximada e perde os zeros (`60.0`). Converter para texto
muda o tipo do campo (o §4.3 exige número).
**Decisão:** `escrita.py` tem um serializador pequeno para os tipos que a saída
usa (`dict`, `list`, `str`, `bool`, `None`, `int`, `Decimal`, `NumeroLido`).
Textos são escritos com `json.dumps(s, ensure_ascii=False)`. `Decimal` vira
número com duas casas (`60.00`), e `NumeroLido` vira o próprio `literal` (o
`valor` "como veio"). Arquivo em UTF-8, com indentação de 2 espaços e chaves na
ordem das tabelas do §4.
**Alternativa descartada:** subclasse de `float` com `repr` próprio, que não
funciona porque o codificador em C ignora o `repr` da subclasse. Trocar
marcadores no texto depois de serializar é frágil.
**Consequência:** a saída é exata e determinística (§9), com os acentos das
mensagens legíveis no arquivo.

### DT-008 — Formatação `R$` própria, sem `locale`

**Contexto:** AMB-023: `R$ 1.480,00`.
**Decisão:** função em `formatacao.py` que formata o `Decimal` com duas casas e
separador de milhar (`f"{v:,.2f}"`) e troca `,`↔`.`.
**Alternativa descartada:** módulo `locale` com `pt_BR`, porque depende de o
locale estar instalado na máquina do avaliador, o que não é garantido.
**Consequência:** a mesma saída em qualquer máquina.

### DT-009 — Datas validadas por padrão ASCII + calendário

**Contexto:** "data real AAAA-MM-DD" (RN-001, RN-002). O `date.fromisoformat`
do Python 3.11+ aceita outros formatos (`20260701`, `2026-W27-1`), e `\d` em
expressão regular aceita dígitos não ASCII.
**Decisão:** texto que casa por inteiro com `[0-9]{4}-[0-9]{2}-[0-9]{2}` e
que forma uma data com `date(ano, mes, dia)` (que recusa `2026-02-30`).
Competência: `[0-9]{4}-(0[1-9]|1[0-2])`.
**Alternativa descartada:** `date.fromisoformat`, que aceita formatos que a
spec recusa e muda conforme a versão do Python.
**Consequência:** o formato aceito é o da spec, igual em qualquer versão.

### DT-010 — Linha de comando com `argparse` restrito

**Contexto:** §4 e AMB-028: comando fora da interface → uso no terminal, nenhum
arquivo, falha (caso 54). Saída não gravável → falha (caso 53).
**Decisão:** `argparse` com o subcomando `calcular` obrigatório e `--input`,
`--output` obrigatórios, `allow_abbrev=False` (`--inp` não vale) e
`add_help=False` (a interface do §4 não tem `--help`; o uso já aparece em todo
erro de comando). Códigos de término: `0` quando a saída foi gravada (inclusive
`entrada_invalida`), `1` quando a saída não pôde ser gravada, `2` quando o
comando está fora da interface (padrão do `argparse` e de ferramentas como o
`git`). O `--input` é lido antes de abrir o `--output`, mas a saída é gravada
uma única vez, no fim.
**Alternativa descartada:** ler `sys.argv` à mão, o que dá mais código e
mensagens de uso piores.
**Consequência:** os dois tipos de falha da spec ficam distinguíveis pelo
código, e a mensagem de uso é a padrão de terminal.

### DT-011 — `unittest` com nomes rastreáveis e teste de rastreabilidade

**Contexto:** rubrica, critério 2: dá para ir de qualquer regra ao teste e
vice-versa. Exigir só um teste por RN não basta: uma RN sai de `PENDENTES` com
o primeiro teste e o resto do seu Aceite pode ficar sem teste (aconteceu com a
RN-001 depois da T-002).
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
**Alternativa descartada:** `pytest` com marcadores, que daria mais recursos
mas é dependência externa. Rastreabilidade só por convenção também foi
descartada, porque não avisa quando a spec ganha um caso sem teste.
**Consequência:** quando a spec mudar (envelope do dia 2), o teste de
rastreabilidade aponta o que falta testar antes de qualquer código. Marcar
`[x]` numa task exige o Aceite inteiro com teste, e renomear um teste citado
num Aceite quebra a suíte.

### DT-012 — Algoritmo de duplicata e id repetido (RN-003, RN-006, AMB-027)

**Contexto:** a RN-006 compara só despesas de id diferente; a AMB-027 recusa
as "demais" de um conjunto citando a primeira. O plano precisa de um algoritmo
que satisfaça ao mesmo tempo os casos 28 e 51 do §7.
**Decisão:**
- RN-003: percorre as despesas na ordem. Para cada `id` texto não vazio,
  calcula `id_comparacao`. Se essa chave já apareceu, adiciona `id_repetido`
  citando o `id` da primeira, como veio.
- RN-006: entre as despesas sem erro de formato, a chave de conteúdo é
  `(data, categoria normalizada, descricao, fornecedor, valor Decimal,
  tem_nota_fiscal)`. A despesa recebe `duplicata de <id da primeira do
  conjunto>` quando alguma despesa **anterior** com a mesma chave tem
  `id_comparacao` diferente do dela.
- Caso 28 (`x`, `x`, mesmo conteúdo): a segunda só tem anterior com o mesmo id,
  então recebe `id_repetido` e não `duplicata`.
- Caso 51 (`x`, `y`, `x`): a nº 2 tem anterior `x` ≠ `y`, então recebe
  `duplicata de x`. A nº 3 tem anterior `y` ≠ `x`, então recebe `id_repetido`
  e `duplicata de x`.

**Alternativa descartada:** marcar como duplicata toda despesa do conjunto que
não é a primeira. Isso contradiz o caso 28.
**Consequência:** esta é a leitura literal das duas frases da RN-006 ("só entre
id diferente" e "cita a primeira"), sem regra nova. Os casos 28, 29, 34 e 51 a
fixam em teste.

## 6. Estratégia de testes

- **Nível:**
  - **Unitário sobre o núcleo (~85%):** cada teste monta uma entrada em texto
    JSON (para passar pela leitura real dos números) e chama
    `motor.processar`, sem disco.
  - **Ponta a ponta (~15%):** em `test_cli.py` e `test_exemplo.py`, roda
    `python3 -m reembolso calcular …` como processo real, em pasta temporária,
    e confere arquivo e código de término.
- **Comando:** `python3 -m unittest` (descobre `tests/`).
- **Cada `RN-NNN` da spec tem teste?** Sim. Um arquivo por RN, com um teste por
  item do **Aceite** da RN. O `test_rastreabilidade.py` (DT-011) falha se
  faltar teste para alguma RN ou caso do §7.
- **Casos de borda da seção 7 da spec:** `test_casos_borda.py` tem um teste
  por linha do §7, nomeado com o número do caso, que confere o "Comportamento
  esperado" da tabela. Os casos de linha de comando (52, 53, 54) ficam em
  `test_cli.py` com o mesmo padrão de nome. Quando um caso repete um item de
  Aceite de RN, o teste existe nos dois lugares, de propósito: um rastreia a
  regra, o outro rastreia o caso.
- **Critérios do §9:**
  - `test_exemplo.py` compara a saída do exemplo com a do §4.3, valor a valor
    (números lidos como `Decimal`).
  - `test_invariantes.py` roda todas as entradas de `fixtures/` e verifica que
    toda despesa aparece uma vez, que o `valor_reembolsavel` fica entre 0 e o
    limite e que duas execuções dão bytes iguais.
- **Nomenclatura:** `test_<id da spec>_<o que verifica>`, com IDs em minúsculas
  e sem hífen.

  | Origem na spec | Arquivo | Exemplo de nome |
  |---|---|---|
  | RN-001 … RN-013, Aceite | `test_rnNNN_<tema>.py` | `test_rn008_soma_100_01_sem_nota_recusa_data` |
  | §7, caso N | `test_casos_borda.py` / `test_cli.py` | `test_caso49_soma_exata_100_nao_exige_nota` |
  | §4.3 (exemplo) | `test_exemplo.py` | `test_exemplo_saida_igual_secao_4_3` |
  | §9 | `test_invariantes.py` | `test_criterio9_toda_despesa_aparece_uma_vez` |

  Busca nos dois sentidos: `grep -rn "rn008\|caso49" tests/` leva da spec ao
  teste, e o prefixo do nome leva do teste à spec.

**Mapa RN → teste** (um teste por item de Aceite):

| RN | Arquivo | Itens de Aceite cobertos |
|---|---|---|
| RN-001 | `test_rn001_entrada_inteira.py` | 14 (período, ordem da tabela, nulo, brancos, arquivo inexistente, data/competência não-texto) |
| RN-002 | `test_rn002_formato_despesa.py` | 14 (negativo, casas, 33.330, expoente, vários motivos em ordem, nulo, brancos, id ausente) |
| RN-003 | `test_rn003_id_repetido.py` | 3 |
| RN-004 | `test_rn004_categoria.py` | 5 |
| RN-005 | `test_rn005_periodo.py` | 3 |
| RN-006 | `test_rn006_duplicatas.py` | 7 |
| RN-007 | `test_rn007_recusa_individual.py` | 3 + ordem completa dos motivos e mensagens da tabela |
| RN-008 | `test_rn008_nota_fiscal.py` | 6 |
| RN-009 | `test_rn009_limite_diario.py` | 5 |
| RN-010 | `test_rn010_sem_ampliacao_viagem.py` | 1 + ausência de qualquer ampliação em `politica.py` |
| RN-011 | `test_rn011_justificativa.py` | 2 + as três frases de justificativa |
| RN-012 | `test_rn012_total_completude.py` | 1 (exemplo: 472.10, 14 despesas, 9 + 5) |
| RN-013 | `test_rn013_dia_da_semana.py` | 1 |

**Mapa §7 → teste:** casos 1–51 em `test_casos_borda.py` como
`test_casoNN_<resumo>` (ex.: `test_caso01_nota_em_exatamente_100`,
`test_caso48_zero_a_direita_terceira_casa`,
`test_caso51_id_repetido_e_duplicata`). Casos 52–54 em `test_cli.py`
(`test_caso52_entrada_inexistente_grava_ilegivel_sucesso`,
`test_caso53_saida_nao_gravavel_falha_sem_arquivo`,
`test_caso54_comando_fora_da_interface_mostra_uso_falha`).

**Testes técnicos do plano** (não são regra de negócio; prefixo `test_dt`):
`test_dt002_numero_lido_como_texto`, `test_dt004_fonte_exata_de_valor`,
`test_dt007_saida_sem_float`, `test_dt009_data_rejeita_formatos_iso_alternativos`,
`test_dt011_task_concluida_tem_teste_de_todo_aceite`.

## 7. Riscos

| Risco | Probabilidade | O que faço se acontecer |
|---|---|---|
| `json.scanner.py_make_scanner` (não documentado) muda numa versão futura do Python (DT-004) | baixa | `test_dt004_fonte_exata_de_valor` falha primeiro; substituir por um leitor próprio de JSON só para capturar trechos, sem mudar o núcleo |
| Máquina do avaliador com Python < 3.9 | baixa | README declara a versão; o código evita recursos posteriores a 3.9 (DT-001); `__main__` checa a versão e termina com mensagem clara |
| Recurso do 3.10+ entrar por descuido (o `python3` desta máquina é o do Homebrew, mais novo) | média | suíte rodada com `/usr/bin/python3 -m unittest` (3.9) antes de cada commit |
| `float` entrar por descuido (ex.: `json.loads` padrão num teste, `Decimal(0.1)`) | média | `test_dt007_saida_sem_float` e o caso 49; regra de convenção no CLAUDE.md: nunca `float` em dinheiro |
| `bool` aceito como número ou número como `bool` | média | DT-002 tira `int`/`float` da árvore; testes `tem_nota_fiscal: 1` → `tipo_invalido` e `valor: true` → `tipo_invalido` |
| Mensagem com texto ligeiramente diferente da tabela da spec | média | textos só em `mensagens.py`; testes comparam a mensagem inteira, copiada da spec |
| Mudança de requisito do dia 2 tocar várias regras | média | entra pela spec → `test_rastreabilidade` aponta os testes faltantes → muda só o passo afetado (DT-005) |
