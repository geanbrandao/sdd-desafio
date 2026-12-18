# Motor de Cálculo de Reembolso

CLI que lê um JSON de despesas corporativas e grava um JSON com o valor
reembolsável de cada data e categoria, a justificativa de cada valor e os
motivos de cada despesa recusada. As regras estão em
[`specs/001-motor-reembolso/spec.md`](specs/001-motor-reembolso/spec.md).

## Requisito

Python **3.9 ou superior**, sem dependências: só a biblioteca padrão, sem
`pip` nem venv. No macOS, o `/usr/bin/python3` das Command Line Tools (3.9)
já basta. Confira a versão com:

```bash
python3 --version
```

## Como rodar

Na raiz do repositório:

```bash
python3 -m reembolso calcular --input exemplos/despesas-exemplo.json --output resultado.json
```

Sem `--politica` e sem `--cambio`, o sistema lê a política
`exemplos/envelope/politica-v4.json` e as taxas `exemplos/envelope/cambio.json`
do repositório, qualquer que seja a pasta de onde o comando roda (spec §4,
AMB-029). Nenhum limite, categoria ou taxa fica no código. Para usar outros
arquivos:

```bash
python3 -m reembolso calcular --input exemplos/envelope/despesas-envelope.json --output resultado.json --politica exemplos/envelope/politica-v4.json --cambio exemplos/envelope/cambio.json
```

Com a política e o câmbio padrão, os três exemplos gravam as saídas do §4.3
da spec:

| Entrada | `total_reembolsavel` |
|---|---|
| `exemplos/despesas-exemplo.json` | 238.10 |
| `exemplos/envelope/despesas-envelope.json` | 1143.26 |
| `exemplos/envelope/despesas-envelope-cc-desconhecido.json` | 373.76 |

Com uma entrada inválida, o arquivo também é gravado, com
`"status": "entrada_invalida"` e o primeiro erro (§4.2).

| Código de término | Quando |
|---|---|
| `0` | a saída foi gravada, inclusive com `entrada_invalida` |
| `1` | nada foi gravado: o arquivo de política ou o de câmbio (informado ou padrão) está ausente, ilegível ou fora do formato do §4.4, com uma linha no terminal por arquivo com problema; ou a saída não pôde ser gravada (caminho não gravável) |
| `2` | comando fora da interface `calcular --input <entrada> --output <saída> [--politica <arquivo>] [--cambio <arquivo>]` (inclusive `--politica` ou `--cambio` sem caminho): mostra o uso e não grava arquivo |

Os dois arquivos são verificados antes da entrada, mesmo que nenhuma despesa
use câmbio (AMB-030). Exemplo de código `1`:

```
erro: arquivo de política /caminho/politica.json: padrao: nenhuma categoria
erro: arquivo de câmbio /caminho/cambio.json: arquivo ilegível
```

## Como testar

```bash
python3 -m unittest
```

No macOS, `/usr/bin/python3 -m unittest` garante o 3.9 quando o `python3` do
caminho é outro (ex.: Homebrew).

A suíte cobre cada item de Aceite das regras RN-001 a RN-015, cada caso de
borda do §7, a forma dos arquivos de política e de câmbio (§4.4), as três
saídas do §4.3 e os critérios do §9. O `tests/test_rastreabilidade.py` falha se
alguma regra ou caso da spec ficar sem teste, ou se uma task concluída citar um
teste que não existe.

## Onde está cada coisa

| Documento | Responde | Conteúdo |
|---|---|---|
| [`spec.md`](specs/001-motor-reembolso/spec.md) (1.4) | **o quê** | entrada, saída e arquivos de política e câmbio (§4), regras `RN-NNN` (§5), ambiguidades da política e decisões `AMB-NNN` (§6), casos de borda (§7), ordem das regras (§8), critérios de aceite (§9) |
| [`plan.md`](specs/001-motor-reembolso/plan.md) (1.4) | **como** | stack, arquitetura, modelo de dados e decisões técnicas `DT-NNN`; no topo, o que mudou em cada versão |
| [`tasks.md`](specs/001-motor-reembolso/tasks.md) | **em que ordem** | tasks `T-NNN`, cada uma com as regras que atende, os testes do Aceite e o commit; a Fase 5 (T-024 a T-034) leva o código ao envelope v4 |
| [`DECISIONS.md`](specs/001-motor-reembolso/DECISIONS.md) | **o que mudou** | log de mudanças da spec (`D-NNN`); o envelope v4 entrou pelas D-017 a D-034 |

Para ir de uma regra ao código, siga a trilha nos dois sentidos:

- **Commit:** o commit cita a task (`feat(T-014): …`).
- **Task:** o `tasks.md` liga a task às regras (`RN-008`, `AMB-005`, casos do §7).
- **Teste:** o nome começa pelo ID (`test_rn008_…`, `test_caso49_…`); `grep -rn "rn008\|caso49" tests/` encontra todos.
- **Código:** comentários e docstrings citam o ID (`# RN-008`).

Código em `reembolso/` (núcleo puro em `motor` e abaixo; I/O só em `cli`,
`leitura` e `escrita`) e testes em `tests/`, conforme o `plan.md` §2.

O enunciado do desafio está em [`DESAFIO.md`](DESAFIO.md).
