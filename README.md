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

O `resultado.json` gravado é a saída do §4.3 da spec (`total_reembolsavel`
472.10). Com uma entrada inválida, o arquivo também é gravado, com
`"status": "entrada_invalida"` e o primeiro erro (§4.2).

| Código de término | Quando |
|---|---|
| `0` | a saída foi gravada, inclusive com `entrada_invalida` |
| `1` | a saída não pôde ser gravada (caminho não gravável) |
| `2` | comando fora da interface `calcular --input <entrada> --output <saída>`: mostra o uso e não grava arquivo |

## Como testar

```bash
python3 -m unittest
```

A suíte cobre cada item de Aceite das regras RN-001 a RN-013, cada caso de
borda do §7, a saída do exemplo comparada com o §4.3 e os critérios do §9. O
`tests/test_rastreabilidade.py` falha se alguma regra ou caso da spec ficar sem
teste.

## Onde está cada coisa

| Documento | Responde | Conteúdo |
|---|---|---|
| [`spec.md`](specs/001-motor-reembolso/spec.md) | **o quê** | entrada e saída (§4), regras `RN-NNN` (§5), ambiguidades da política e decisões `AMB-NNN` (§6), casos de borda (§7), ordem das regras (§8), critérios de aceite (§9) |
| [`plan.md`](specs/001-motor-reembolso/plan.md) | **como** | stack, arquitetura, modelo de dados e decisões técnicas `DT-NNN` |
| [`tasks.md`](specs/001-motor-reembolso/tasks.md) | **em que ordem** | tasks `T-NNN`, cada uma com as regras que atende, os testes do Aceite e o commit |
| [`DECISIONS.md`](specs/001-motor-reembolso/DECISIONS.md) | **o que mudou** | log de mudanças da spec |

Para ir de uma regra ao código, siga a trilha nos dois sentidos:

- **Commit:** o commit cita a task (`feat(T-014): …`).
- **Task:** o `tasks.md` liga a task às regras (`RN-008`, `AMB-005`, casos do §7).
- **Teste:** o nome começa pelo ID (`test_rn008_…`, `test_caso49_…`); `grep -rn "rn008\|caso49" tests/` encontra todos.
- **Código:** comentários e docstrings citam o ID (`# RN-008`).

Código em `reembolso/` (núcleo puro em `motor` e abaixo; I/O só em `cli`,
`leitura` e `escrita`) e testes em `tests/`, conforme o `plan.md` §2.

O enunciado do desafio está em [`DESAFIO.md`](DESAFIO.md).
