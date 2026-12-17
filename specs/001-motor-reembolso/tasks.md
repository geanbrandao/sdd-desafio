# Tasks — Motor de Cálculo de Reembolso

**Baseado em:** spec 1.1 (até D-016) · plan 1.1

> Cada task é pequena o bastante para virar **um commit**. Se você não consegue
> descrever o critério de aceite como "o teste X passa", a task está grande demais.
>
> Marque `[x]` conforme conclui — ao longo do caminho, não tudo no fim. O histórico
> de quando cada task foi marcada é lido na correção.

**Formato do commit:** `feat(T-003): <descrição>` · `test(T-003): <descrição>` ·
`docs(T-022): <descrição>` (README)

**Regras deste arquivo:**

- **Suíte verde a cada commit:** `/usr/bin/python3 -m unittest` passa antes de
  cada commit (plan DT-001, §7).
- **Nomes de teste:** `test_<id>_<o que verifica>` (plan §6). Os nomes do
  **Aceite** são o contrato: o teste entra com esse nome.
- **Casos do §7 ficam na task da regra.** Os casos de borda do §7 não formam uma
  fase própria (o template sugeria isso). Cada caso entra na task da regra que ele
  exercita, junto com a implementação, para a suíte ficar verde sem teste
  pendente.
- **Aceite que depende de regra posterior:** quando um item de Aceite de uma RN
  só pode ser observado depois de uma regra que vem mais tarde no §8 (ex.: "d-014
  reembolsa R$ 60,00" depende do limite da RN-009), o teste entra na task que
  completa a dependência. O nome continua com o prefixo da RN original
  (`test_rn004_...`), então a busca pela regra o encontra.
- **Rastreabilidade automática (DT-011):** `test_rastreabilidade.py` entra na
  T-001 com uma lista `PENDENTES` que traz todas as RN do §5 e todos os casos do
  §7. Ele falha em três situações:
  1. uma RN ou um caso não tem teste e também não está em `PENDENTES`;
  2. um item de `PENDENTES` já tem teste (cada task tira da lista o que passou a
     testar);
  3. `PENDENTES` cita um ID que não existe na spec.

  A lista só encolhe, e cada task tira dela os seus IDs no mesmo commit. A
  T-021 esvazia a lista. Depois disso, o teste falha para qualquer RN ou caso
  novo da spec sem teste. No envelope, a primeira task nova põe os IDs novos em
  `PENDENTES`.

  Desde a T-023, o mesmo arquivo também falha quando uma task marcada `[x]` tem
  no **Aceite** um nome `test_*` sem método de teste com esse nome exato em
  `tests/`.

---

## Fase 1 — Fundação

- [x] **T-001** — Esqueleto do pacote e teste de rastreabilidade
  - `reembolso/__init__.py`, `tests/__init__.py`,
    `tests/test_rastreabilidade.py` com `PENDENTES` contendo RN-001…RN-013 e os
    casos 1…54.
  - **Atende:** plan DT-011 (rubrica, critério 2)
  - **Aceite:** `test_dt011_toda_rn_e_caso_tem_teste_ou_esta_pendente`,
    `test_dt011_pendente_com_teste_sai_da_lista`,
    `test_dt011_pendentes_existem_na_spec`
  - **Commit:** `d97d7bc`

- [x] **T-002** — Leitura: número como texto e texto-fonte dos valores
  - `leitura.py` + `NumeroLido`, `ObjetoLido`, `Ilegivel` (plan §3, DT-002,
    DT-004). Ilegível: inexistente, sem leitura, não UTF-8, JSON inválido,
    `NaN`/`Infinity`, raiz não objeto.
  - **Atende:** RN-001 (item 1), AMB-028 (decisão 1), AMB-026 (base: valor como
    escrito), AMB-025 (base: texto exato do valor)
  - **Aceite:** `test_dt002_numero_lido_como_texto`,
    `test_dt004_fonte_exata_de_valor`, `test_rn001_arquivo_inexistente_ilegivel`,
    `test_rn001_json_invalido_ilegivel`, `test_rn001_nan_e_infinity_ilegivel`,
    `test_rn001_arquivo_nao_utf8_ilegivel`, `test_rn001_raiz_nao_objeto_ilegivel`
  - **Commit:** `0be7d3d`

- [x] **T-003** — Modelo e motor com o passo 1 mínimo
  - `modelo.py` (estruturas do plan §3), `motor.processar` chamando os passos do
    §8, por enquanto só `Ilegivel` → `EntradaInvalida`; `mensagens.py` com a
    primeira mensagem; apoio de teste que lê um JSON em texto e chama o motor.
  - **Atende:** RN-001 (item 1), §8 (passo 1)
  - **Aceite:** `test_caso18_arquivo_nao_json_ilegivel`
  - **Commit:** `9f78a9c`

- [x] **T-004** — CLI mínima e escrita da saída de entrada inválida
  - `__main__.py`, `cli.py` (`calcular --input --output`), `escrita.py` só para o
    §4.2. Entrada válida ainda não é gravada (T-019).
  - **Atende:** RN-001 (Aceite: entrada inexistente), AMB-016 (decisão 1),
    AMB-028 (decisões 1 e 3), §4.2
  - **Aceite:** `test_caso52_entrada_inexistente_grava_ilegivel_sucesso`,
    `test_rn001_entrada_inexistente_grava_saida_e_termina_com_sucesso`
  - **Commit:** `53056b8`

- [x] **T-023** — Rastreabilidade do Aceite das tasks concluídas
  - Criada depois da T-004 (numeração continua, sem renumerar). Teste em
    `tests/test_rastreabilidade.py` que lê este arquivo e confere os nomes do
    Aceite de cada task `[x]`.
  - **Atende:** plan DT-011 (rubrica, critério 2)
  - **Aceite:** `test_dt011_task_concluida_tem_teste_de_todo_aceite`
  - **Commit:** `6694732`

## Fase 2 — Regras de negócio (na ordem do §8)

- [x] **T-005** — RN-001 itens 2 a 4: colaborador e período (presença e formato)
  - `validacao_entrada.py`, datas pelo DT-009.
  - **Atende:** RN-001, AMB-016, AMB-020, AMB-021, AMB-024, AMB-025; casos 16, 39,
    41, 46, 47
  - **Aceite:** `test_rn001_sem_colaborador_e_periodo_informa_so_colaborador`,
    `test_rn001_nome_vazio_invalido`, `test_rn001_nome_nulo_ausente`,
    `test_rn001_nome_so_espacos_invalido`, `test_rn001_presenca_antes_do_tipo`,
    `test_rn001_ordem_da_tabela_nao_do_arquivo`, `test_rn001_periodo_nulo_ausente`,
    `test_rn001_inicio_31_de_fevereiro_invalido`,
    `test_rn001_inicio_numero_citado_como_no_arquivo`,
    `test_rn001_competencia_true_citada_como_no_arquivo`,
    `test_rn001_fim_lista_citada_como_no_arquivo`,
    `test_dt009_data_rejeita_formatos_iso_alternativos`,
    `test_caso16_varios_erros_informa_so_o_primeiro`,
    `test_caso39_nome_nulo_ausente`, `test_caso41_nome_so_espaco_invalido`,
    `test_caso46_ausente_antes_de_invalido`, `test_caso47_inicio_numero`
  - **Commit:** `80854c5`

- [x] **T-006** — RN-001 itens 5 a 7: coerência do período e lista de despesas
  - **Atende:** RN-001, AMB-009 (complemento), AMB-016; casos 14, 15, 17
  - **Aceite:** `test_rn001_inicio_fora_da_competencia`,
    `test_rn001_fim_fora_da_competencia`, `test_rn001_inicio_posterior_ao_fim`,
    `test_rn001_despesas_ausente`, `test_rn001_despesas_vazia`,
    `test_rn001_entrada_valida_copia_colaborador_e_periodo`,
    `test_caso14_inicio_fora_da_competencia`, `test_caso15_inicio_depois_do_fim`,
    `test_caso17_lista_vazia`
  - **Commit:** `3413554`

- [x] **T-007** — RN-002: despesa não-objeto e campos de texto, data e nota
  - `recusa_individual.py` com `id`, `data`, `categoria`, `descricao`,
    `fornecedor`, `tem_nota_fiscal`; `AvaliacaoDespesa` com `posicao` e
    `id_saida`; `despesas_recusadas` na ordem da entrada; mensagens de formato da
    tabela da RN-007.
  - **Atende:** RN-002, RN-007 (mensagens de formato), AMB-012, AMB-018,
    AMB-020, AMB-021; casos 23, 26, 38, 40, 42
  - **Aceite:** `test_rn002_despesa_nao_objeto_so_fora_do_formato`,
    `test_rn002_tem_nota_nulo_ausente_sem_assumir`,
    `test_rn002_tem_nota_numero_tipo_invalido`,
    `test_rn002_id_nulo_ausente_saida_null`,
    `test_rn002_descricao_so_espacos_vazio`,
    `test_rn002_fornecedor_tab_e_quebra_vazio`,
    `test_rn002_id_so_espacos_vazio_saida_null`,
    `test_rn002_sem_id_na_posicao_3`,
    `test_caso23_nota_ausente_nao_assume`, `test_caso26_id_ausente_posicao_3`,
    `test_caso38_nota_nula_ausente`, `test_caso40_descricao_so_espacos`,
    `test_caso42_fornecedor_tab_e_quebra`
  - **Commit:** `3a52a0d`

- [x] **T-008** — RN-002: valor (negativo, zero, casas como escritas, expoente, tipo)
  - **Atende:** RN-002, AMB-012, AMB-014, AMB-017, AMB-026 (casas e
    complemento 2); casos 19, 21, 22, 25, 48, 50
  - **Aceite:** `test_rn002_d009_valor_negativo`,
    `test_rn002_d011_mais_de_duas_casas`,
    `test_rn002_valores_54_9_54_90_89_validos`,
    `test_rn002_33_330_casas_como_escritas`, `test_rn002_expoente_tipo_invalido`,
    `test_rn002_varios_motivos_em_ordem`, `test_rn002_valor_texto_tipo_invalido`,
    `test_rn002_valor_booleano_tipo_invalido`,
    `test_rn002_negativo_e_casas_nessa_ordem`,
    `test_caso19_valor_zero`, `test_caso21_tres_casas_sem_arredondar`,
    `test_caso22_valor_como_texto`, `test_caso25_varios_erros_em_ordem`,
    `test_caso48_zero_a_direita_terceira_casa`, `test_caso50_valor_com_expoente`
  - **Commit:** `361fa50`

- [x] **T-009** — RN-003: id repetido
  - **Atende:** RN-003, AMB-018 (decisão 2), AMB-019 (decisão 3, complemento),
    AMB-022; casos 27, 44
  - **Aceite:** `test_rn003_mesmo_id_com_erro_de_formato_na_primeira`,
    `test_rn003_caixa_e_espaco_sao_o_mesmo_id`,
    `test_rn002_id_so_espacos_fora_do_id_repetido`,
    `test_caso27_id_repetido_conteudo_diferente`,
    `test_caso44_id_repetido_caixa_e_espaco`
  - **Commit:** `f0806f9`

- [x] **T-010** — RN-004: categoria reconhecida, com `politica.py`
  - `politica.py` com `LIMITE_DIARIO` e `CATEGORIAS_ACEITAS` (plan §4).
  - **Atende:** RN-004, AMB-013, AMB-021 (complemento); casos 35, 36, 43
  - **Aceite:** `test_rn004_espacos_e_maiusculas_reconhecida`,
    `test_rn004_quebra_de_linha_e_tabulacao_nas_pontas`,
    `test_rn004_acento_nao_reconhecida`, `test_rn004_d005_coworking`,
    `test_caso35_categoria_com_acento`, `test_caso36_categoria_espacos_maiusculas`,
    `test_caso43_categoria_quebra_de_linha`
  - **Commit:** `4dda370`

- [x] **T-011** — RN-005: período de competência
  - **Atende:** RN-005, AMB-009; casos 12, 13, 24
  - **Aceite:** `test_rn005_d008_fora_do_periodo`,
    `test_rn005_d014_ultimo_dia_aceito`, `test_rn005_subperiodo`,
    `test_caso12_ultimo_dia_do_periodo`, `test_caso13_subperiodo_do_mes`,
    `test_caso24_data_inexistente_sem_periodo`
  - **Commit:** `d1478f4`

- [x] **T-012** — RN-006: duplicatas (algoritmo do DT-012)
  - **Atende:** RN-006, AMB-011, AMB-019 (decisões 2 e 3), AMB-022 (id
    diferente), AMB-027; casos 28, 29, 30, 31, 32, 33, 34, 51
  - **Aceite:** `test_rn006_d003_d004_nao_sao_duplicatas`,
    `test_rn006_categoria_com_caixa_e_espaco`, `test_rn006_valor_45_e_45_00`,
    `test_rn006_descricao_com_caixa_diferente_nao`,
    `test_rn006_x_y_x_id_repetido_e_duplicata`,
    `test_rn006_negativas_identicas_sem_duplicata`,
    `test_rn003_conteudo_identico_id_repetido_nao_duplicata`,
    `test_caso28_id_repetido_conteudo_igual`, `test_caso29_duplicata`,
    `test_caso30_duplicata_categoria_caixa`, `test_caso31_duplicata_45_e_45_00`,
    `test_caso32_descricao_caixa_nao_duplicata`,
    `test_caso33_duplicatas_com_erro_de_formato`,
    `test_caso34_duplicata_fora_do_periodo`,
    `test_caso51_id_repetido_e_duplicata`
  - **Commit:** `7075c1e`

- [x] **T-013** — RN-007: recusa individual (ordem dos motivos, dependências, separação)
  - **Atende:** RN-007, AMB-015, AMB-019 (decisão 1); caso 37
  - **Aceite:** `test_rn007_coworking_de_abril_categoria_e_periodo`,
    `test_rn007_data_invalida_e_coworking_sem_periodo`,
    `test_rn007_ordem_completa_dos_motivos`, `test_rn007_mensagens_da_tabela`,
    `test_caso37_categoria_e_periodo_errados`
  - **Commit:** `2b69b6a`

- [x] **T-014** — RN-008: grupos por data e categoria e nota fiscal por data
  - `calculo.py`: forma os grupos (RN-009, 1ª frase) e aplica a RN-008;
    `LIMIAR_NOTA_FISCAL` em `politica.py`.
  - **Atende:** RN-008, AMB-004, AMB-005, AMB-006; casos 2, 3, 4
  - **Aceite:** `test_rn008_0607_soma_200_01_sem_nota_recusado`,
    `test_rn008_transporte_100_01_sem_nota_recusado`,
    `test_rn008_cruza_categorias_dois_grupos_recusados`,
    `test_rn008_d013_hospedagem_sem_nota_recusado`,
    `test_caso02_nota_em_100_01`, `test_caso03_soma_cruza_categorias`,
    `test_caso04_soma_usa_valor_informado`
  - **Commit:** `03496df`

- [x] **T-015** — RN-009: limite diário por data e categoria
  - Entram também os itens de Aceite de RN anteriores que dependem do limite.
  - **Atende:** RN-009, AMB-001, AMB-002, AMB-007, AMB-026 (exatidão), AMB-015;
    Aceites dependentes de RN-002, RN-004, RN-006, RN-007, RN-008; casos 1, 5, 6,
    7, 8, 9, 20, 49
  - **Aceite:** `test_rn009_dois_almocos_70_parcial_60`,
    `test_rn009_alimentacao_60_exatos_integral`,
    `test_rn009_d010_hospedagem_480_parcial_250`,
    `test_rn009_duas_hospedagens_mesma_data_um_grupo`,
    `test_rn009_limites_independentes_por_categoria`,
    `test_rn008_0307_nota_exigida_e_presente_reembolsa_60`,
    `test_rn008_transporte_100_sem_nota_parcial_80`,
    `test_rn004_d014_maiusculas_grupo_alimentacao_60`,
    `test_rn006_d006_d007_data_reembolsa_54_90`,
    `test_rn007_coworking_fora_da_soma_almoco_60`,
    `test_rn002_d009_negativo_nao_abate`,
    `test_caso01_nota_em_exatamente_100`, `test_caso05_recusada_fora_da_soma`,
    `test_caso06_soma_no_limite`, `test_caso07_varios_itens_acima_do_limite`,
    `test_caso08_hospedagem_varias_diarias`, `test_caso09_duas_hospedagens`,
    `test_caso20_estorno_nao_abate`, `test_caso49_soma_exata_100_nao_exige_nota`
  - **Commit:** `407fe8d`

- [x] **T-016** — RN-010 e RN-013: sem ampliação por viagem, dia da semana indiferente
  - Regras por ausência: nenhum código novo, só testes (`test(T-016)`).
  - **Atende:** RN-010, RN-013, AMB-008, AMB-010; casos 10, 11
  - **Aceite:** `test_rn010_hospedagem_nao_amplia_alimentacao`,
    `test_rn010_politica_sem_ampliacao`, `test_rn013_d012_sabado_integral`,
    `test_caso10_viagem_nao_amplia`, `test_caso11_fim_de_semana`
  - **Commit:** `f369830`

## Fase 3 — Saída

- [x] **T-017** — RN-011: justificativas e formato `R$`
  - `formatacao.py` (DT-008) e as três frases em `mensagens.py`.
  - **Atende:** RN-011, AMB-002, AMB-003, AMB-023; caso 45
  - **Aceite:** `test_rn011_justificativa_integral`,
    `test_rn011_justificativa_parcial`,
    `test_rn011_justificativa_recusado_ids_da_data_em_ordem`,
    `test_rn011_hospedagem_1480_formato_com_milhar`,
    `test_caso45_valor_de_mil_na_justificativa`
  - **Commit:** `d6aea9b`

- [x] **T-018** — RN-012: total, completude e ordem dos grupos
  - `resultado.py`: total, ordem dos grupos e das despesas (§4.3).
  - **Atende:** RN-012, §4.3 (ordem dos grupos e das despesas)
  - **Aceite:** `test_rn012_exemplo_total_472_10_e_completude`,
    `test_secao43_grupos_por_data_e_ordem_de_categoria`,
    `test_secao43_despesas_do_grupo_na_ordem_da_entrada`
  - **Commit:** `43cd8cc`

- [x] **T-019** — Escrita da saída processada (DT-007)
  - Serializador próprio: `Decimal` com duas casas, `valor` como veio, chaves na
    ordem do §4.3, UTF-8. A CLI passa a gravar entrada válida.
  - **Atende:** §4.3, RN-011 (sem valor individual por despesa), AMB-023
    (números sem formatação), AMB-026 (exatidão na saída)
  - **Aceite:** `test_dt007_saida_sem_float`,
    `test_dt007_valor_da_despesa_como_veio`,
    `test_dt007_campos_calculados_com_duas_casas`,
    `test_dt007_chaves_na_ordem_e_utf8`,
    `test_rn011_grupo_sem_valor_individual`
  - **Commit:** `1874aba`

- [x] **T-020** — Exemplo do §4.3 e invariantes do §9
  - `test_exemplo.py`, `test_invariantes.py`, `tests/fixtures/`.
  - **Atende:** §9, RN-011 (Aceite 1), RN-012
  - **Aceite:** `test_exemplo_saida_igual_secao_4_3`,
    `test_criterio9_toda_despesa_aparece_uma_vez`,
    `test_criterio9_reembolsavel_entre_zero_e_limite`,
    `test_criterio9_mesma_entrada_mesmos_bytes`
  - **Commit:** `2d44ef1`

## Fase 4 — CLI completa e README

- [x] **T-021** — CLI completa: códigos de término, saída não gravável, comando fora da interface
  - `argparse` restrito (DT-010), códigos 0/1/2, checagem de versão no
    `__main__`. `PENDENTES` fica vazia.
  - **Atende:** §4, AMB-028 (decisões 2 e 3, complemento); casos 53, 54
  - **Aceite:** `test_caso53_saida_nao_gravavel_falha_sem_arquivo`,
    `test_caso53_sem_output_falha`,
    `test_caso54_comando_fora_da_interface_mostra_uso_falha` (sem `--input`,
    argumento desconhecido, sem `calcular`, `--inp` abreviado),
    `test_dt010_entrada_invalida_termina_com_0`,
    `test_dt011_toda_rn_e_caso_tem_teste_ou_esta_pendente` com `PENDENTES` vazia
  - **Commit:** `cc8202c`

- [x] **T-022** — README
  - Requisito (Python 3.9+), comando de execução, comando de testes, mapa
    spec → plan → tasks.
  - **Atende:** rubrica, critério 5 (roda pelo README)
  - **Aceite:** os comandos do README, copiados como estão num clone limpo com
    `/usr/bin/python3`, gravam a saída do §4.3 e deixam a suíte verde
    (`test_exemplo_saida_igual_secao_4_3`)
  - **Commit:** `5a19f02`

---

## Fase 5 — Envelope (criar no Dia 2)

<Novas tasks a partir da mudança de requisito. Numeração continua de onde parou —
não reinicie e não renumere as antigas: a numeração é o eixo da rastreabilidade.>

---

## Cobertura

Planejada na escrita deste arquivo e conferida ao fechar cada fase. Quando uma
regra tem muitos testes, a coluna Teste lista os principais. A lista completa é
o Aceite da task, e `grep -rn "rnNNN\|casoNN" tests/` a encontra.

### Regras de negócio

| Regra da spec | Task | Teste |
|---|---|---|
| RN-001 | T-002, T-003, T-004, T-005, T-006 | `test_rn001_*` (ex.: `test_rn001_inicio_fora_da_competencia`, `test_rn001_presenca_antes_do_tipo`, `test_rn001_entrada_inexistente_grava_saida_e_termina_com_sucesso`) |
| RN-002 | T-007, T-008, T-009, T-015 | `test_rn002_*` (ex.: `test_rn002_varios_motivos_em_ordem`, `test_rn002_33_330_casas_como_escritas`, `test_rn002_d009_negativo_nao_abate`) |
| RN-003 | T-009, T-012 | `test_rn003_mesmo_id_com_erro_de_formato_na_primeira`, `test_rn003_caixa_e_espaco_sao_o_mesmo_id`, `test_rn003_conteudo_identico_id_repetido_nao_duplicata` |
| RN-004 | T-010, T-015 | `test_rn004_*` (ex.: `test_rn004_acento_nao_reconhecida`, `test_rn004_d014_maiusculas_grupo_alimentacao_60`) |
| RN-005 | T-011 | `test_rn005_d008_fora_do_periodo`, `test_rn005_d014_ultimo_dia_aceito`, `test_rn005_subperiodo` |
| RN-006 | T-012, T-015 | `test_rn006_*` (ex.: `test_rn006_x_y_x_id_repetido_e_duplicata`, `test_rn006_d006_d007_data_reembolsa_54_90`) |
| RN-007 | T-007, T-013, T-015 | `test_rn007_ordem_completa_dos_motivos`, `test_rn007_mensagens_da_tabela`, `test_rn007_coworking_fora_da_soma_almoco_60` |
| RN-008 | T-014, T-015 | `test_rn008_*` (ex.: `test_rn008_cruza_categorias_dois_grupos_recusados`, `test_rn008_transporte_100_sem_nota_parcial_80`) |
| RN-009 | T-014, T-015 | `test_rn009_*` (ex.: `test_rn009_duas_hospedagens_mesma_data_um_grupo`, `test_rn009_limites_independentes_por_categoria`) |
| RN-010 | T-016 | `test_rn010_hospedagem_nao_amplia_alimentacao`, `test_rn010_politica_sem_ampliacao` |
| RN-011 | T-017, T-019, T-020 | `test_rn011_justificativa_*`, `test_rn011_hospedagem_1480_formato_com_milhar`, `test_rn011_grupo_sem_valor_individual`, `test_exemplo_saida_igual_secao_4_3` |
| RN-012 | T-018, T-020 | `test_rn012_exemplo_total_472_10_e_completude`, `test_criterio9_toda_despesa_aparece_uma_vez` |
| RN-013 | T-016 | `test_rn013_d012_sabado_integral` |

### Ambiguidades

| Regra da spec | Task | Teste |
|---|---|---|
| AMB-001 | T-015 | `test_rn009_dois_almocos_70_parcial_60`, `test_rn009_limites_independentes_por_categoria` |
| AMB-002 | T-015, T-017 | `test_caso07_varios_itens_acima_do_limite`, `test_rn011_justificativa_parcial` |
| AMB-003 | T-017, T-019 | `test_rn011_grupo_sem_valor_individual` |
| AMB-004 | T-014, T-015 | `test_caso01_nota_em_exatamente_100`, `test_caso02_nota_em_100_01` |
| AMB-005 | T-014, T-015 | `test_caso03_soma_cruza_categorias`, `test_caso04_soma_usa_valor_informado`, `test_rn008_0307_nota_exigida_e_presente_reembolsa_60` |
| AMB-006 | T-014 | `test_rn008_cruza_categorias_dois_grupos_recusados` |
| AMB-007 | T-015 | `test_rn009_d010_hospedagem_480_parcial_250`, `test_rn009_duas_hospedagens_mesma_data_um_grupo` |
| AMB-008 | T-016 | `test_rn010_hospedagem_nao_amplia_alimentacao`, `test_rn010_politica_sem_ampliacao` |
| AMB-009 | T-006, T-011 | `test_rn001_inicio_fora_da_competencia`, `test_rn001_inicio_posterior_ao_fim`, `test_rn005_subperiodo` |
| AMB-010 | T-016 | `test_rn013_d012_sabado_integral` |
| AMB-011 | T-012 | `test_caso29_duplicata`, `test_rn006_d003_d004_nao_sao_duplicatas` |
| AMB-012 | T-007, T-008 | `test_rn002_d009_valor_negativo`, `test_rn002_despesa_nao_objeto_so_fora_do_formato` |
| AMB-013 | T-010 | `test_rn004_espacos_e_maiusculas_reconhecida`, `test_rn004_acento_nao_reconhecida`, `test_rn004_d005_coworking` |
| AMB-014 | T-008 | `test_rn002_d011_mais_de_duas_casas` |
| AMB-015 | T-013, T-015 | `test_caso05_recusada_fora_da_soma`, `test_rn007_coworking_fora_da_soma_almoco_60` |
| AMB-016 | T-004, T-005, T-006 | `test_rn001_sem_colaborador_e_periodo_informa_so_colaborador`, `test_rn001_entrada_inexistente_grava_saida_e_termina_com_sucesso` |
| AMB-017 | T-008 | `test_caso19_valor_zero` |
| AMB-018 | T-007, T-009 | `test_rn002_tem_nota_nulo_ausente_sem_assumir`, `test_rn002_sem_id_na_posicao_3`, `test_caso27_id_repetido_conteudo_diferente` |
| AMB-019 | T-009, T-012, T-013 | `test_rn007_ordem_completa_dos_motivos`, `test_rn006_categoria_com_caixa_e_espaco`, `test_rn006_negativas_identicas_sem_duplicata`, `test_rn003_mesmo_id_com_erro_de_formato_na_primeira` |
| AMB-020 | T-005, T-007 | `test_rn001_nome_nulo_ausente`, `test_rn002_tem_nota_nulo_ausente_sem_assumir` |
| AMB-021 | T-005, T-007, T-010 | `test_rn001_nome_so_espacos_invalido`, `test_rn002_fornecedor_tab_e_quebra_vazio`, `test_rn004_quebra_de_linha_e_tabulacao_nas_pontas` |
| AMB-022 | T-009, T-012 | `test_rn003_caixa_e_espaco_sao_o_mesmo_id`, `test_caso44_id_repetido_caixa_e_espaco` |
| AMB-023 | T-017, T-019 | `test_rn011_hospedagem_1480_formato_com_milhar`, `test_dt007_campos_calculados_com_duas_casas` |
| AMB-024 | T-005 | `test_rn001_presenca_antes_do_tipo`, `test_rn001_ordem_da_tabela_nao_do_arquivo` |
| AMB-025 | T-002, T-005 | `test_dt004_fonte_exata_de_valor`, `test_rn001_inicio_numero_citado_como_no_arquivo`, `test_rn001_fim_lista_citada_como_no_arquivo` |
| AMB-026 | T-002, T-008, T-015, T-019 | `test_rn002_33_330_casas_como_escritas`, `test_rn002_expoente_tipo_invalido`, `test_caso49_soma_exata_100_nao_exige_nota`, `test_dt007_saida_sem_float` |
| AMB-027 | T-012 | `test_rn006_x_y_x_id_repetido_e_duplicata`, `test_caso51_id_repetido_e_duplicata` |
| AMB-028 | T-002, T-004, T-021 | `test_caso52_entrada_inexistente_grava_ilegivel_sucesso`, `test_caso53_saida_nao_gravavel_falha_sem_arquivo`, `test_caso54_comando_fora_da_interface_mostra_uso_falha` |

### Casos de borda (§7)

| Caso | Task | Teste |
|---|---|---|
| 1 | T-015 | `test_caso01_nota_em_exatamente_100` |
| 2 | T-014 | `test_caso02_nota_em_100_01` |
| 3 | T-014 | `test_caso03_soma_cruza_categorias` |
| 4 | T-014 | `test_caso04_soma_usa_valor_informado` |
| 5 | T-015 | `test_caso05_recusada_fora_da_soma` |
| 6 | T-015 | `test_caso06_soma_no_limite` |
| 7 | T-015 | `test_caso07_varios_itens_acima_do_limite` |
| 8 | T-015 | `test_caso08_hospedagem_varias_diarias` |
| 9 | T-015 | `test_caso09_duas_hospedagens` |
| 10 | T-016 | `test_caso10_viagem_nao_amplia` |
| 11 | T-016 | `test_caso11_fim_de_semana` |
| 12 | T-011 | `test_caso12_ultimo_dia_do_periodo` |
| 13 | T-011 | `test_caso13_subperiodo_do_mes` |
| 14 | T-006 | `test_caso14_inicio_fora_da_competencia` |
| 15 | T-006 | `test_caso15_inicio_depois_do_fim` |
| 16 | T-005 | `test_caso16_varios_erros_informa_so_o_primeiro` |
| 17 | T-006 | `test_caso17_lista_vazia` |
| 18 | T-003 | `test_caso18_arquivo_nao_json_ilegivel` |
| 19 | T-008 | `test_caso19_valor_zero` |
| 20 | T-015 | `test_caso20_estorno_nao_abate` |
| 21 | T-008 | `test_caso21_tres_casas_sem_arredondar` |
| 22 | T-008 | `test_caso22_valor_como_texto` |
| 23 | T-007 | `test_caso23_nota_ausente_nao_assume` |
| 24 | T-011 | `test_caso24_data_inexistente_sem_periodo` |
| 25 | T-008 | `test_caso25_varios_erros_em_ordem` |
| 26 | T-007 | `test_caso26_id_ausente_posicao_3` |
| 27 | T-009 | `test_caso27_id_repetido_conteudo_diferente` |
| 28 | T-012 | `test_caso28_id_repetido_conteudo_igual` |
| 29 | T-012 | `test_caso29_duplicata` |
| 30 | T-012 | `test_caso30_duplicata_categoria_caixa` |
| 31 | T-012 | `test_caso31_duplicata_45_e_45_00` |
| 32 | T-012 | `test_caso32_descricao_caixa_nao_duplicata` |
| 33 | T-012 | `test_caso33_duplicatas_com_erro_de_formato` |
| 34 | T-012 | `test_caso34_duplicata_fora_do_periodo` |
| 35 | T-010 | `test_caso35_categoria_com_acento` |
| 36 | T-010 | `test_caso36_categoria_espacos_maiusculas` |
| 37 | T-013 | `test_caso37_categoria_e_periodo_errados` |
| 38 | T-007 | `test_caso38_nota_nula_ausente` |
| 39 | T-005 | `test_caso39_nome_nulo_ausente` |
| 40 | T-007 | `test_caso40_descricao_so_espacos` |
| 41 | T-005 | `test_caso41_nome_so_espaco_invalido` |
| 42 | T-007 | `test_caso42_fornecedor_tab_e_quebra` |
| 43 | T-010 | `test_caso43_categoria_quebra_de_linha` |
| 44 | T-009 | `test_caso44_id_repetido_caixa_e_espaco` |
| 45 | T-017 | `test_caso45_valor_de_mil_na_justificativa` |
| 46 | T-005 | `test_caso46_ausente_antes_de_invalido` |
| 47 | T-005 | `test_caso47_inicio_numero` |
| 48 | T-008 | `test_caso48_zero_a_direita_terceira_casa` |
| 49 | T-015 | `test_caso49_soma_exata_100_nao_exige_nota` |
| 50 | T-008 | `test_caso50_valor_com_expoente` |
| 51 | T-012 | `test_caso51_id_repetido_e_duplicata` |
| 52 | T-004 | `test_caso52_entrada_inexistente_grava_ilegivel_sucesso` |
| 53 | T-021 | `test_caso53_saida_nao_gravavel_falha_sem_arquivo`, `test_caso53_sem_output_falha` |
| 54 | T-021 | `test_caso54_comando_fora_da_interface_mostra_uso_falha` |
