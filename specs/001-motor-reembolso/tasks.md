# Tasks — Motor de Cálculo de Reembolso

**Baseado em:** spec 1.4 (até D-034) · plan 1.4 (Fases 1 a 4 escritas sobre a
spec 1.1 e o plan 1.1; a Fase 5 leva o código à 1.2, e as D-033 e D-034 à 1.4)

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
- **Teste antigo que muda (Fase 5):** entra na task da regra que muda, com a
  decisão (D-NNN) que o invalidou. Se o nome continua verdadeiro, o teste
  mantém o nome e muda o conteúdo (item **Muda**). Se o nome fica falso, a task
  troca o teste e registra
  ``**Substitui:** `test_antigo` → `test_novo` (D-NNN)``; o Aceite da task
  antiga não é editado (plan DT-011, substituição).
- **Testes-alvo da Fase 5 (`expectedFailure`):** o teste que já descreve a
  spec 1.2 mas ainda não passa leva `@unittest.expectedFailure` desde a T-024;
  a task em que ele passa tira o decorador (o `unittest` acusa "sucesso
  inesperado" e a suíte falha até isso acontecer).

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

## Fase 5 — Envelope v4 (spec 1.2)

Mudança de requisito do Dia 2 (D-017 a D-032). Numeração continua da T-023; as
tasks antigas não são renumeradas nem desmarcadas. Ordem pelas dependências:
suíte → arquivos do §4.4 → CLI → tabela do colaborador (RN-014) → categoria
(RN-004) → moeda (RN-002, RN-015) → saída → exemplos → README.

- [x] **T-024** — Suíte preparada para a spec 1.2 (só testes: `test(T-024)`)
  - `PENDENTES` com RN-014, RN-015 e os casos 55 a 79. Entrada-base de
    `tests/apoio.py` com centro de custo fora da política
    (`CC-FORA-DA-POLITICA`) e parâmetro `centro_custo` em
    `entrada_com_despesas` para os testes que citam um centro de custo.
    Substituição de teste em `test_rastreabilidade.py` (plan DT-011).
    Testes-alvo com `@unittest.expectedFailure` (regra "Testes-alvo" acima).
  - **Atende:** plan DT-011 (substituição); §7, cabeçalho (D-022: salvo
    indicação, centro de custo fora da política); RN-012 e §4.3 (D-021, D-022,
    D-031)
  - **Muda:** `test_exemplo_saida_igual_secao_4_3` (D-031: sai a conferência
    de 472.10; `expectedFailure` até a T-032).
  - **Substitui:** `test_rn012_exemplo_total_472_10_e_completude` →
    `test_rn012_exemplo_total_238_10_e_completude` (D-021, D-022, D-031;
    `expectedFailure` até a T-029)
  - **Aceite:** `test_dt011_toda_rn_e_caso_tem_teste_ou_esta_pendente` (com os
    IDs novos em `PENDENTES`), `test_dt011_substituicao_aponta_teste_existente`,
    `test_secao7_entrada_base_fora_da_politica`; suíte verde com 2
    *expected failures*
  - **Commit:** `e11f34d`

- [x] **T-025** — Política: leitura e validação do arquivo (§4.4)
  - `numeros.py` (regras de número de `recusa_individual` extraídas, sem mudar
    comportamento); `politica.validar` → `Politica | ProblemaArquivo` (plan
    §3, DT-013, DT-014). As constantes de `politica.py` ficam até a T-028,
    ainda usadas pelas regras.
  - **Atende:** §4.4 (política), AMB-030 (forma), AMB-033 (limite zero
    válido), AMB-040 (vigência não lida), RN-010 (acréscimo não lido), plan
    DT-002, DT-013, DT-014; D-017, D-018, D-021, D-029; AMB-030 (complemento:
    nome repetido depois de normalizado), D-033
  - **Muda:** `test_rn010_politica_sem_ampliacao` (D-017, D-022): deixa de
    conferir as constantes 60/80/250; confere que a `Politica` não tem campo de
    ampliação e que a política v4 com `acrescimo_em_viagem_percentual` 50 e
    com 0 dá a mesma `Politica`.
  - **Aceite:** `test_secao44_politica_v4_valida`,
    `test_secao44_politica_ilegivel`,
    `test_secao44_politica_raiz_padrao_e_centros_invalidos`,
    `test_secao44_politica_categoria_invalida`,
    `test_secao44_politica_limite_negativo_casas_expoente_invalido`,
    `test_secao44_politica_limite_zero_valido`,
    `test_secao44_politica_limiar_invalido`,
    `test_secao44_politica_campos_ignorados`,
    `test_secao44_politica_nome_repetido_normalizado`,
    `test_dt013_nomes_normalizados_e_como_no_arquivo`,
    `test_rn010_politica_sem_ampliacao`
  - **Commit:** `5063796`

- [x] **T-026** — Câmbio: leitura, validação e taxa vigente (§4.4)
  - `cambio.py`: `validar` → `Cambio | ProblemaArquivo`, `taxa_vigente`
    (DT-016) e `em_reais` (DT-003, único arredondamento).
  - **Atende:** §4.4 (câmbio), AMB-030 (com o complemento: moeda repetida na
    mesma data), AMB-035, AMB-036, plan DT-003, DT-009, DT-014, DT-016; D-018,
    D-024, D-025, D-033
  - **Aceite:** `test_secao44_cambio_valido`, `test_secao44_cambio_ilegivel`,
    `test_secao44_cambio_raiz_ou_taxas_invalidas`,
    `test_secao44_cambio_data_nao_real`, `test_secao44_cambio_moeda_vazia`,
    `test_secao44_cambio_taxa_zero_negativa_texto_expoente`,
    `test_secao44_cambio_campos_ignorados`,
    `test_secao44_cambio_moeda_repetida_normalizada`,
    `test_dt016_taxa_da_data_ou_anterior_mais_proxima`,
    `test_dt016_antes_da_primeira_taxa_none`, `test_dt016_moeda_normalizada`,
    `test_dt003_em_reais_meio_centavo_para_cima`
  - **Commit:** `74d3c88`

- [x] **T-027** — CLI: `--politica`, `--cambio`, caminhos padrão e falha de execução
  - A `cli` lê e valida os dois arquivos antes da entrada, mostra uma linha por
    arquivo com problema e termina com 1 (DT-010); caminhos padrão relativos ao
    pacote (DT-015). O motor ainda não recebe a política (T-028).
  - **Atende:** §4, AMB-028 (complemento 2), AMB-029, AMB-030; plan DT-010,
    DT-015; D-017, D-018, D-033, D-034; casos 54, 55, 56, 57, 58, 80, 81.
    Também a data repetida no câmbio (§4.4, D-034), que chegou depois da
    T-026 concluída
  - **Muda:** `test_caso54_comando_fora_da_interface_mostra_uso_falha` (D-017):
    ganha `--politica` sem caminho, `--cambio` sem caminho e `--pol` abreviado.
  - **Aceite:** `test_caso54_comando_fora_da_interface_mostra_uso_falha`,
    `test_caso55_sem_argumentos_le_arquivos_do_repositorio`,
    `test_caso56_politica_ilegivel_falha_sem_arquivo`,
    `test_caso57_cambio_invalido_sem_despesa_estrangeira_falha`,
    `test_caso58_politica_invalida_antes_da_entrada`,
    `test_caso80_nome_repetido_normalizado_falha`,
    `test_caso81_data_repetida_no_cambio_falha`,
    `test_secao44_cambio_data_repetida`,
    `test_dt010_politica_e_cambio_invalidos_mostra_os_dois`,
    `test_dt010_politica_e_cambio_informados_aceitos`
  - **Commit:** `d836ce4`

- [x] **T-028** — RN-014: tabela do colaborador; limites, limiar e ordem da política; `tabela` e `origem_limite`
  - `politica.tabela_do_colaborador`; `motor.processar(documento, politica)`
    (DT-005); `calculo`, `resultado` e `recusa_individual` usam a
    `TabelaColaborador`; constantes removidas de `politica.py`; `escrita` com
    `tabela` e `origem_limite` (DT-007). Até a T-029, a categoria é
    reconhecida quando está na tabela do colaborador, com qualquer limite.
  - **Atende:** RN-014, RN-008 (limiar da política), RN-009 (limite da tabela
    do colaborador), §4.3 (`tabela`, `origem_limite`, ordem das categorias),
    AMB-001, AMB-002, AMB-004, AMB-005, AMB-007 (complementos v4), AMB-031,
    AMB-039, AMB-040; plan DT-005, DT-007, DT-013; D-019, D-022, D-028, D-029;
    casos 59, 60, 61, 77, 78, 79
  - **Muda:** `test_criterio9_reembolsavel_entre_zero_e_limite` (D-019, D-022:
    limite da tabela do colaborador, não 60/80/250);
    `test_dt007_chaves_na_ordem_e_utf8` (D-028: `tabela` no topo,
    `origem_limite` no grupo); testes que chamam `motor.processar` direto
    passam a política.
  - **Substitui:** `test_rn004_d014_maiusculas_grupo_alimentacao_60` →
    `test_rn009_d014_eng_plataforma_integral_61` (D-020, D-022);
    `test_rn008_0307_nota_exigida_e_presente_reembolsa_60` →
    `test_rn008_0307_eng_plataforma_reembolsa_75` (D-022);
    `test_rn009_d010_hospedagem_480_parcial_250` →
    `test_rn009_hospedagem_480_parcial_250` (D-021, D-022: d-010 é recusada na
    v4); `test_rn008_d013_hospedagem_sem_nota_recusado` →
    `test_rn008_hospedagem_690_sem_nota_recusado` (D-021, D-022)
  - **Aceite:** `test_rn014_cc_comercial_limites`,
    `test_rn014_cc_adm_hospedagem_da_padrao`,
    `test_rn014_sem_entrada_usa_padrao`,
    `test_rn014_eng_plataforma_alimentacao_75_transporte_80`,
    `test_rn014_centro_custo_normalizado_saida_como_veio`,
    `test_rn014_sem_entrada_tabela_e_origem_padrao`,
    `test_rn014_cc_adm_origem_por_grupo`,
    `test_rn009_d014_eng_plataforma_integral_61`,
    `test_rn009_representacao_cc_comercial_parcial_300`,
    `test_rn009_hospedagem_480_parcial_250`,
    `test_rn008_0307_eng_plataforma_reembolsa_75`,
    `test_rn008_hospedagem_690_sem_nota_recusado`,
    `test_rn008_limiar_vem_da_politica`,
    `test_secao43_ordem_das_categorias_da_tabela_do_colaborador`,
    `test_criterio9_reembolsavel_entre_zero_e_limite`,
    `test_dt007_chaves_na_ordem_e_utf8`,
    `test_caso59_cc_adm_hospedagem_da_padrao`,
    `test_caso60_centro_custo_caixa_e_espaco`,
    `test_caso61_centro_custo_fora_da_politica`,
    `test_caso77_tabela_padrao_na_saida`, `test_caso78_tabela_mista`,
    `test_caso79_competencia_anterior_a_vigencia`
  - **Commit:** `456f721`

- [x] **T-029** — RN-004: categoria contra a tabela do colaborador; outro centro de custo e limite zero
  - Dois motivos (`categoria_nao_reconhecida`,
    `categoria_fora_do_centro_de_custo`), limite zero não reembolsável, lista
    de aceitas da tabela do colaborador (`padrao` e depois as só do centro de
    custo, nomes como no arquivo).
  - **Atende:** RN-004, RN-007 (código novo e ordem), RN-014 (limite zero;
    categoria fora das duas tabelas), RN-008 (recusada fora da soma), AMB-013
    (complemento v4), AMB-032, AMB-033; D-020, D-021; casos 62, 63, 64, 65
  - **Muda:** `test_rn004_d005_coworking` (D-020, D-021: no CC-ENG-PLATAFORMA,
    aceitas `alimentacao, transporte_urbano`); `test_rn007_mensagens_da_tabela`
    (D-020: ganha `categoria_fora_do_centro_de_custo`);
    `test_rn007_ordem_completa_dos_motivos` (D-020: o código novo no lugar da
    categoria); `test_rn012_exemplo_total_238_10_e_completude` perde o
    `expectedFailure`.
  - **Aceite:** `test_rn004_d014_maiusculas_reconhecida`,
    `test_rn004_d005_coworking`,
    `test_rn004_d010_d013_hospedagem_eng_plataforma_fora_do_cc`,
    `test_rn004_e009_coworking_cc_comercial`,
    `test_rn004_f003_representacao_suporte_fora_do_cc`,
    `test_rn004_representacao_cc_adm_fora_do_cc`,
    `test_rn014_eng_plataforma_hospedagem_nao_reembolsavel`,
    `test_rn014_sem_entrada_representacao_nao_reembolsavel`,
    `test_rn007_mensagens_da_tabela`, `test_rn007_ordem_completa_dos_motivos`,
    `test_rn012_exemplo_total_238_10_e_completude`,
    `test_caso62_categoria_de_outro_centro_de_custo`,
    `test_caso63_categoria_inexistente_lista_com_representacao`,
    `test_caso64_categoria_com_limite_zero`,
    `test_caso65_limite_zero_fora_da_soma_da_nota`
  - **Commit:** `a8d3154`

- [x] **T-030** — RN-002 e RN-006: campo `moeda` (formato e duplicata)
  - `moeda` na RN-002 (ausente ou nula = `BRL`); `DespesaValida.moeda`
    normalizada; chave da duplicata com a moeda (DT-012). Até a T-031, nenhuma
    conversão: as regras seguintes ainda usam `valor`.
  - **Atende:** RN-002, RN-006, AMB-011 (complemento v4), AMB-020, AMB-021,
    AMB-034 (formato); plan DT-012; D-023; caso 69
  - **Aceite:** `test_rn002_moeda_ausente_ou_nula_brl`,
    `test_rn002_moeda_numero_tipo_invalido_espacos_vazio`,
    `test_rn006_moeda_eur_brl_nao_duplicata_ausente_e_brl_duplicata`,
    `test_caso69_moeda_que_nao_e_texto`
  - **Commit:** `46ebde9`

- [x] **T-031** — RN-015: cotação e conversão; nota e limite em reais
  - `motor.processar(documento, politica, cambio)`; passo de cotação em
    `recusa_individual`, entre período e duplicata (DT-005); `taxa` e
    `valor_em_reais` na `DespesaValida`; `calculo` e justificativas somam
    `valor_em_reais`; a CLI passa o câmbio.
  - **Atende:** RN-015, RN-007 (`moeda_sem_cotacao`, ordem e dependência de
    data e moeda válidas), RN-008 e RN-009 em reais, AMB-026 (complemento v4),
    AMB-034, AMB-035, AMB-036, AMB-037; plan DT-003, DT-005, DT-016; D-023,
    D-024, D-025, D-026; casos 66, 67, 68, 70, 71, 72, 73, 74
  - **Muda:** `test_rn007_mensagens_da_tabela` e
    `test_rn007_ordem_completa_dos_motivos` (D-023: ganham `moeda_sem_cotacao`,
    depois de `fora_do_periodo` e antes de `duplicata`).
  - **Aceite:** `test_rn015_e006_gbp_sem_cotacao`,
    `test_rn015_brl_sem_consulta_ao_cambio`,
    `test_rn015_moeda_minuscula_convertida`,
    `test_rn015_moeda_r_cifrao_sem_cotacao`, `test_rn015_e004_sabado_usa_sexta`,
    `test_rn015_meio_centavo_para_cima`,
    `test_rn015_terceira_casa_abaixo_do_meio`, `test_rn015_dia_31_usa_dia_28`,
    `test_rn015_antes_da_primeira_taxa_sem_cotacao`,
    `test_rn008_e005_usd_sem_nota_recusado`,
    `test_rn008_e003_eur_sozinha_nota_nao_exigida`,
    `test_rn007_mensagens_da_tabela`, `test_rn007_ordem_completa_dos_motivos`,
    `test_rn007_sem_cotacao_so_com_data_e_moeda_validas`,
    `test_caso66_moeda_sem_taxa`, `test_caso67_moeda_ausente_ou_nula`,
    `test_caso68_moeda_minuscula`, `test_caso70_estrangeira_fim_de_semana`,
    `test_caso71_estrangeira_antes_da_primeira_taxa`,
    `test_caso72_conversao_meio_centavo`,
    `test_caso73_conversao_abaixo_do_meio`,
    `test_caso74_nota_com_despesa_estrangeira`
  - **Commit:** `07a14aa`

- [x] **T-032** — RN-011: despesa do grupo com moeda, taxa, data da taxa e valor em reais
  - `escrita` com os campos da AMB-038, `taxa` como no arquivo (DT-007).
  - **Atende:** RN-011, §4.3, AMB-023 (complemento v4), AMB-038; plan DT-007;
    D-027; casos 75, 76
  - **Muda:** `test_rn011_grupo_sem_valor_individual` (D-027: chaves `id`,
    `descricao`, `valor`, `moeda`, `valor_em_reais`, `tem_nota_fiscal`);
    `test_exemplo_saida_igual_secao_4_3` perde o `expectedFailure`.
  - **Aceite:** `test_rn011_grupo_sem_valor_individual`,
    `test_rn011_e002_eur_taxa_e_valor_em_reais`,
    `test_rn011_e004_sabado_taxa_de_sexta`,
    `test_rn011_e010_sem_moeda_brl_sem_taxa`, `test_dt007_taxa_como_no_arquivo`,
    `test_exemplo_saida_igual_secao_4_3`,
    `test_caso75_despesa_estrangeira_na_saida`,
    `test_caso76_despesa_em_reais_na_saida`,
    `test_dt011_toda_rn_e_caso_tem_teste_ou_esta_pendente` com `PENDENTES`
    vazia
  - **Commit:** `2fe1167`

- [x] **T-033** — Os três exemplos do §4.3 e os invariantes do §9
  - `test_exemplo.py` com um teste por bloco JSON do §4.3; RN-012 com os dois
    arquivos do envelope; invariantes sobre os três exemplos.
  - **Atende:** §9, §4.3, RN-011 (Aceite 1), RN-012; D-031
  - **Muda:** `test_criterio9_toda_despesa_aparece_uma_vez`,
    `test_criterio9_reembolsavel_entre_zero_e_limite`,
    `test_criterio9_mesma_entrada_mesmos_bytes` (D-031: entradas do envelope).
  - **Aceite:** `test_exemplo_saida_igual_secao_4_3`,
    `test_exemplo_envelope_saida_igual_secao_4_3`,
    `test_exemplo_cc_desconhecido_saida_igual_secao_4_3`,
    `test_rn012_envelope_total_1143_26_e_completude`,
    `test_rn012_cc_desconhecido_total_373_76_e_completude`,
    `test_criterio9_toda_despesa_aparece_uma_vez`,
    `test_criterio9_reembolsavel_entre_zero_e_limite`,
    `test_criterio9_mesma_entrada_mesmos_bytes`
  - **Commit:** `ab8137a`

- [x] **T-034** — README da v4 (`docs(T-034)`)
  - Comando com e sem `--politica`/`--cambio`, código 1 para política ou
    câmbio inválido, mapa spec → plan → tasks na 1.2.
  - **Atende:** AMB-029, AMB-030 (término), rubrica, critério 5; D-017, D-018
  - **Aceite:** os comandos do README, copiados como estão num clone limpo com
    `/usr/bin/python3`, gravam as saídas do §4.3 e deixam a suíte verde
    (`test_exemplo_saida_igual_secao_4_3`,
    `test_caso55_sem_argumentos_le_arquivos_do_repositorio`)
  - **Commit:** `ee3ea05`

---

## Cobertura

Planejada na escrita deste arquivo e conferida ao fechar cada fase. Atualizada
para a spec 1.2 na criação da Fase 5 (linhas novas: RN-014, RN-015, AMB-029 a
AMB-040, casos 55 a 79) e para a 1.3 e a 1.4 com as D-033 e D-034 (casos 80 e 81). Quando uma
regra tem muitos testes, a coluna Teste lista os principais. A lista completa é
o Aceite da task, e `grep -rn "rnNNN\|casoNN" tests/` a encontra.

### Regras de negócio

| Regra da spec | Task | Teste |
|---|---|---|
| RN-001 | T-002, T-003, T-004, T-005, T-006 | `test_rn001_*` (ex.: `test_rn001_inicio_fora_da_competencia`, `test_rn001_presenca_antes_do_tipo`, `test_rn001_entrada_inexistente_grava_saida_e_termina_com_sucesso`) |
| RN-002 | T-007, T-008, T-009, T-015, T-030 | `test_rn002_*` (ex.: `test_rn002_varios_motivos_em_ordem`, `test_rn002_33_330_casas_como_escritas`, `test_rn002_moeda_ausente_ou_nula_brl`) |
| RN-003 | T-009, T-012 | `test_rn003_mesmo_id_com_erro_de_formato_na_primeira`, `test_rn003_caixa_e_espaco_sao_o_mesmo_id`, `test_rn003_conteudo_identico_id_repetido_nao_duplicata` |
| RN-004 | T-010, T-015, T-029 | `test_rn004_*` (ex.: `test_rn004_acento_nao_reconhecida`, `test_rn004_d005_coworking`, `test_rn004_f003_representacao_suporte_fora_do_cc`) |
| RN-005 | T-011 | `test_rn005_d008_fora_do_periodo`, `test_rn005_d014_ultimo_dia_aceito`, `test_rn005_subperiodo` |
| RN-006 | T-012, T-015, T-030 | `test_rn006_*` (ex.: `test_rn006_x_y_x_id_repetido_e_duplicata`, `test_rn006_moeda_eur_brl_nao_duplicata_ausente_e_brl_duplicata`) |
| RN-007 | T-007, T-013, T-015, T-029, T-031 | `test_rn007_ordem_completa_dos_motivos`, `test_rn007_mensagens_da_tabela`, `test_rn007_sem_cotacao_so_com_data_e_moeda_validas` |
| RN-008 | T-014, T-015, T-028, T-029, T-031 | `test_rn008_*` (ex.: `test_rn008_0307_eng_plataforma_reembolsa_75`, `test_rn008_limiar_vem_da_politica`, `test_rn008_e005_usd_sem_nota_recusado`) |
| RN-009 | T-014, T-015, T-028, T-031 | `test_rn009_*` (ex.: `test_rn009_d014_eng_plataforma_integral_61`, `test_rn009_representacao_cc_comercial_parcial_300`) |
| RN-010 | T-016, T-025 | `test_rn010_hospedagem_nao_amplia_alimentacao`, `test_rn010_politica_sem_ampliacao` |
| RN-011 | T-017, T-019, T-020, T-032, T-033 | `test_rn011_justificativa_*`, `test_rn011_e002_eur_taxa_e_valor_em_reais`, `test_rn011_grupo_sem_valor_individual`, `test_exemplo_saida_igual_secao_4_3` |
| RN-012 | T-018, T-020, T-024, T-029, T-033 | `test_rn012_exemplo_total_238_10_e_completude`, `test_rn012_envelope_total_1143_26_e_completude`, `test_rn012_cc_desconhecido_total_373_76_e_completude`, `test_criterio9_toda_despesa_aparece_uma_vez` |
| RN-013 | T-016 | `test_rn013_d012_sabado_integral` |
| RN-014 | T-028, T-029 | `test_rn014_*` (ex.: `test_rn014_cc_adm_hospedagem_da_padrao`, `test_rn014_centro_custo_normalizado_saida_como_veio`, `test_rn014_eng_plataforma_hospedagem_nao_reembolsavel`) |
| RN-015 | T-026, T-031 | `test_rn015_*` (ex.: `test_rn015_meio_centavo_para_cima`, `test_rn015_e004_sabado_usa_sexta`, `test_rn015_e006_gbp_sem_cotacao`) |

### Ambiguidades

| Regra da spec | Task | Teste |
|---|---|---|
| AMB-001 | T-015, T-028 | `test_rn009_dois_almocos_70_parcial_60`, `test_rn009_limites_independentes_por_categoria`, `test_rn009_representacao_cc_comercial_parcial_300` |
| AMB-002 | T-015, T-017, T-028 | `test_caso07_varios_itens_acima_do_limite`, `test_rn011_justificativa_parcial` |
| AMB-003 | T-017, T-019 | `test_rn011_grupo_sem_valor_individual` |
| AMB-004 | T-014, T-015, T-028 | `test_caso01_nota_em_exatamente_100`, `test_caso02_nota_em_100_01`, `test_rn008_limiar_vem_da_politica` |
| AMB-005 | T-014, T-015, T-028, T-031 | `test_caso03_soma_cruza_categorias`, `test_caso04_soma_usa_valor_informado`, `test_rn008_0307_eng_plataforma_reembolsa_75`, `test_caso74_nota_com_despesa_estrangeira` |
| AMB-006 | T-014 | `test_rn008_cruza_categorias_dois_grupos_recusados` |
| AMB-007 | T-015, T-028 | `test_rn009_hospedagem_480_parcial_250`, `test_rn009_duas_hospedagens_mesma_data_um_grupo` |
| AMB-008 | T-016, T-025 | `test_rn010_hospedagem_nao_amplia_alimentacao`, `test_rn010_politica_sem_ampliacao` |
| AMB-009 | T-006, T-011 | `test_rn001_inicio_fora_da_competencia`, `test_rn001_inicio_posterior_ao_fim`, `test_rn005_subperiodo` |
| AMB-010 | T-016 | `test_rn013_d012_sabado_integral` |
| AMB-011 | T-012, T-030 | `test_caso29_duplicata`, `test_rn006_d003_d004_nao_sao_duplicatas`, `test_rn006_moeda_eur_brl_nao_duplicata_ausente_e_brl_duplicata` |
| AMB-012 | T-007, T-008 | `test_rn002_d009_valor_negativo`, `test_rn002_despesa_nao_objeto_so_fora_do_formato` |
| AMB-013 | T-010, T-029 | `test_rn004_espacos_e_maiusculas_reconhecida`, `test_rn004_acento_nao_reconhecida`, `test_rn004_d005_coworking` |
| AMB-014 | T-008 | `test_rn002_d011_mais_de_duas_casas` |
| AMB-015 | T-013, T-015, T-029 | `test_caso05_recusada_fora_da_soma`, `test_rn007_coworking_fora_da_soma_almoco_60`, `test_caso65_limite_zero_fora_da_soma_da_nota` |
| AMB-016 | T-004, T-005, T-006, T-028 | `test_rn001_sem_colaborador_e_periodo_informa_so_colaborador`, `test_rn001_entrada_inexistente_grava_saida_e_termina_com_sucesso`, `test_caso61_centro_custo_fora_da_politica` |
| AMB-017 | T-008 | `test_caso19_valor_zero` |
| AMB-018 | T-007, T-009 | `test_rn002_tem_nota_nulo_ausente_sem_assumir`, `test_rn002_sem_id_na_posicao_3`, `test_caso27_id_repetido_conteudo_diferente` |
| AMB-019 | T-009, T-012, T-013, T-029, T-031 | `test_rn007_ordem_completa_dos_motivos`, `test_rn006_categoria_com_caixa_e_espaco`, `test_rn006_negativas_identicas_sem_duplicata`, `test_rn003_mesmo_id_com_erro_de_formato_na_primeira` |
| AMB-020 | T-005, T-007, T-030 | `test_rn001_nome_nulo_ausente`, `test_rn002_tem_nota_nulo_ausente_sem_assumir`, `test_rn002_moeda_ausente_ou_nula_brl` |
| AMB-021 | T-005, T-007, T-010, T-030 | `test_rn001_nome_so_espacos_invalido`, `test_rn002_fornecedor_tab_e_quebra_vazio`, `test_rn004_quebra_de_linha_e_tabulacao_nas_pontas`, `test_rn002_moeda_numero_tipo_invalido_espacos_vazio` |
| AMB-022 | T-009, T-012 | `test_rn003_caixa_e_espaco_sao_o_mesmo_id`, `test_caso44_id_repetido_caixa_e_espaco` |
| AMB-023 | T-017, T-019, T-032 | `test_rn011_hospedagem_1480_formato_com_milhar`, `test_dt007_campos_calculados_com_duas_casas`, `test_dt007_taxa_como_no_arquivo` |
| AMB-024 | T-005 | `test_rn001_presenca_antes_do_tipo`, `test_rn001_ordem_da_tabela_nao_do_arquivo` |
| AMB-025 | T-002, T-005 | `test_dt004_fonte_exata_de_valor`, `test_rn001_inicio_numero_citado_como_no_arquivo`, `test_rn001_fim_lista_citada_como_no_arquivo` |
| AMB-026 | T-002, T-008, T-015, T-019, T-031 | `test_rn002_33_330_casas_como_escritas`, `test_rn002_expoente_tipo_invalido`, `test_caso49_soma_exata_100_nao_exige_nota`, `test_dt007_saida_sem_float`, `test_caso72_conversao_meio_centavo` |
| AMB-027 | T-012 | `test_rn006_x_y_x_id_repetido_e_duplicata`, `test_caso51_id_repetido_e_duplicata` |
| AMB-028 | T-002, T-004, T-021, T-027 | `test_caso52_entrada_inexistente_grava_ilegivel_sucesso`, `test_caso53_saida_nao_gravavel_falha_sem_arquivo`, `test_caso54_comando_fora_da_interface_mostra_uso_falha` |
| AMB-029 | T-027, T-034 | `test_caso55_sem_argumentos_le_arquivos_do_repositorio`, `test_dt010_politica_e_cambio_informados_aceitos` |
| AMB-030 | T-025, T-026, T-027 | `test_caso56_politica_ilegivel_falha_sem_arquivo`, `test_caso57_cambio_invalido_sem_despesa_estrangeira_falha`, `test_caso58_politica_invalida_antes_da_entrada`, `test_caso80_nome_repetido_normalizado_falha`, `test_caso81_data_repetida_no_cambio_falha`, `test_secao44_*` |
| AMB-031 | T-028 | `test_rn014_cc_adm_hospedagem_da_padrao`, `test_caso60_centro_custo_caixa_e_espaco`, `test_caso61_centro_custo_fora_da_politica` |
| AMB-032 | T-029 | `test_rn004_f003_representacao_suporte_fora_do_cc`, `test_rn004_e009_coworking_cc_comercial`, `test_caso62_categoria_de_outro_centro_de_custo` |
| AMB-033 | T-025, T-029 | `test_secao44_politica_limite_zero_valido`, `test_rn014_eng_plataforma_hospedagem_nao_reembolsavel`, `test_caso64_categoria_com_limite_zero`, `test_caso65_limite_zero_fora_da_soma_da_nota` |
| AMB-034 | T-030, T-031 | `test_rn002_moeda_ausente_ou_nula_brl`, `test_rn015_e006_gbp_sem_cotacao`, `test_rn015_moeda_r_cifrao_sem_cotacao`, `test_caso69_moeda_que_nao_e_texto` |
| AMB-035 | T-026, T-031 | `test_dt016_taxa_da_data_ou_anterior_mais_proxima`, `test_rn015_e004_sabado_usa_sexta`, `test_caso71_estrangeira_antes_da_primeira_taxa` |
| AMB-036 | T-026, T-031 | `test_dt003_em_reais_meio_centavo_para_cima`, `test_caso72_conversao_meio_centavo`, `test_caso73_conversao_abaixo_do_meio` |
| AMB-037 | T-031 | `test_rn008_e005_usd_sem_nota_recusado`, `test_caso74_nota_com_despesa_estrangeira` |
| AMB-038 | T-032 | `test_rn011_e002_eur_taxa_e_valor_em_reais`, `test_caso75_despesa_estrangeira_na_saida`, `test_caso76_despesa_em_reais_na_saida` |
| AMB-039 | T-028 | `test_rn014_sem_entrada_tabela_e_origem_padrao`, `test_rn014_cc_adm_origem_por_grupo`, `test_caso77_tabela_padrao_na_saida`, `test_caso78_tabela_mista` |
| AMB-040 | T-025, T-028 | `test_secao44_politica_campos_ignorados`, `test_caso79_competencia_anterior_a_vigencia` |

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
| 54 | T-021, T-027 | `test_caso54_comando_fora_da_interface_mostra_uso_falha` |
| 55 | T-027 | `test_caso55_sem_argumentos_le_arquivos_do_repositorio` |
| 56 | T-027 | `test_caso56_politica_ilegivel_falha_sem_arquivo` |
| 57 | T-027 | `test_caso57_cambio_invalido_sem_despesa_estrangeira_falha` |
| 58 | T-027 | `test_caso58_politica_invalida_antes_da_entrada` |
| 59 | T-028 | `test_caso59_cc_adm_hospedagem_da_padrao` |
| 60 | T-028 | `test_caso60_centro_custo_caixa_e_espaco` |
| 61 | T-028 | `test_caso61_centro_custo_fora_da_politica` |
| 62 | T-029 | `test_caso62_categoria_de_outro_centro_de_custo` |
| 63 | T-029 | `test_caso63_categoria_inexistente_lista_com_representacao` |
| 64 | T-029 | `test_caso64_categoria_com_limite_zero` |
| 65 | T-029 | `test_caso65_limite_zero_fora_da_soma_da_nota` |
| 66 | T-031 | `test_caso66_moeda_sem_taxa` |
| 67 | T-031 | `test_caso67_moeda_ausente_ou_nula` |
| 68 | T-031 | `test_caso68_moeda_minuscula` |
| 69 | T-030 | `test_caso69_moeda_que_nao_e_texto` |
| 70 | T-031 | `test_caso70_estrangeira_fim_de_semana` |
| 71 | T-031 | `test_caso71_estrangeira_antes_da_primeira_taxa` |
| 72 | T-031 | `test_caso72_conversao_meio_centavo` |
| 73 | T-031 | `test_caso73_conversao_abaixo_do_meio` |
| 74 | T-031 | `test_caso74_nota_com_despesa_estrangeira` |
| 75 | T-032 | `test_caso75_despesa_estrangeira_na_saida` |
| 76 | T-032 | `test_caso76_despesa_em_reais_na_saida` |
| 77 | T-028 | `test_caso77_tabela_padrao_na_saida` |
| 78 | T-028 | `test_caso78_tabela_mista` |
| 79 | T-028 | `test_caso79_competencia_anterior_a_vigencia` |
| 80 | T-027 | `test_caso80_nome_repetido_normalizado_falha` |
| 81 | T-027 | `test_caso81_data_repetida_no_cambio_falha` |
