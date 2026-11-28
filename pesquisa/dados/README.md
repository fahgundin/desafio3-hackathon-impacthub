# Dados

Todos os arquivos desta pasta são **reprodutíveis**. Não edite os CSVs à mão: rode os scripts de novo.

```bash
python3 scripts/coletar_dados_mt.py            # baixa tudo (IBGE ~2 min; BCB ~10+ min, API lenta)
python3 scripts/coletar_dados_mt.py --so ibge  # só IBGE
python3 scripts/analisar_dados_mt.py > pesquisa/dados/tratados/resumo_mt.md
```

Requisito: Python 3 (só biblioteca padrão). Extração em 27/11/2026.

## ibge/ — API SIDRA v3 (`servicodados.ibge.gov.br/api/v3/agregados`)

Formato longo: uma linha por combinação de categorias, com colunas `tabela, periodo, local, variavel, unidade, <classificações>, valor`. Valores `-`, `X` (sigilo) e `...` aparecem como texto; o script de análise os trata como 0.

| Arquivo | Tabela SIDRA | Conteúdo |
|---|---|---|
| censo2017_estab_area_por_grupo_area_atividade | 6754 | Estabelecimentos e área × AF × 20 grupos de área × atividade (MT, BR) |
| censo2017_estab_area_por_condicao_produtor_sexo | 6753 | × condição do produtor × sexo |
| censo2017_financiados_por_grupo_area_programa | 6895 | Obtiveram financiamento × AF × área × programa (Pronaf, Pronamp...) |
| censo2017_financiados_por_agente | 6895 | × agente financeiro |
| censo2017_financiados_por_condicao_atividade | 6895 | × condição do produtor × atividade |
| censo2017_financiados_por_finalidade_area | 6896 | × finalidade (custeio, investimento...) × área |
| censo2017_municipios_mt_estab / _financiados | 6754 / 6895 | Os 141 municípios de MT × AF |
| censo2017_valor_producao_por_tipo | 6897 | Valor da produção × tipo de produção × AF |
| censo2017_orientacao_tecnica_por_area / _municipios_mt_ | 6780 | Orientação técnica recebida × origem (governo, cooperativa...) × AF × área; municípios de MT |
| censo2006_motivo_nao_financiamento_* | 828, 1119 | **Motivo da não obtenção** × área, atividade, condição, AF (2006) |
| pam_lavouras_mt | 5457 | Área, quantidade e valor por lavoura, MT, 2020–2024 |
| ppm_rebanhos_mt | 3939 | Efetivo de rebanhos, MT, 2020–2024 |

Tipologia: `Total`, `Agricultura familiar - sim`, `Agricultura familiar - não` (Lei 11.326).

### Por UF (scripts/coletar_censo_ufs.py, API apisidra, extraído em 2026-11-28)

| arquivo | origem | conteúdo |
|---|---|---|
| ibge/censo2017_ufs_af_credito_ater.csv | SIDRA 6754, 6895, 6780 (tipologia 46304, agricultura familiar) | Estabelecimentos da AF, quantos obtiveram financiamento e quantos recebem orientação técnica (total e do governo), com %, por UF |
| ibge/censo2006_ufs_af_motivos.csv | SIDRA 1119 (só agricultura familiar) | Estabelecimentos da AF que não obtiveram financiamento, por motivo e UF |
| tratados/regulamentacao_x_indicadores_ufs.csv | scripts/cruzar_regulamentacao_ufs.py | Matriz de regulamentação estadual (regulamentacao/) com os indicadores acima, o SICOR 2021/2025 e a cobertura do CAF |

## bcb/ — SICOR (Matriz de Dados do Crédito Rural, API Olinda)

| Arquivo | Endpoint | Conteúdo |
|---|---|---|
| sicor_mt_programa_subprograma | `ProgramaSubprogramaRegiaoUF` | Contratos e valores de custeio, investimento, comercialização e industrialização em MT, por mês, programa, subprograma e fonte, de 2020 em diante |

Detalhes da API que o script já contorna: espaços devem ir como `%20` (não `+`), `$skip=0` provoca HTTP 500 e páginas acima de cerca de 5.000 registros também.
| sicor_ufs_pronaf / sicor_ufs_pronaf_anual | Microdados SICOR (arquivos), não a API | Contratos e valor do Pronaf e do Pronaf Custeio por UF, mensal e anual, 2020–2026. Gerado por `scripts/comparar_ufs_pronaf.py`. Diverge cerca de 7% da API, com a mesma tendência |

## mda/ — CAF e DAP ativos (planilhas de transparência do MDA)

- `caf_dap_ativos_por_uf.csv`: CAFs e DAPs válidos por UF ao longo do tempo.
- `cobertura_caf_por_uf.csv`: cobertura = documentos válidos ÷ estabelecimentos familiares do Censo 2017.

Os dois são gerados por `scripts/comparar_ufs_pronaf.py --caf <pasta>`. As planilhas brutas (21 arquivos) e os microdados do SICOR (cerca de 420 MB) **não são versionados**. O script indica de onde baixá-los.

## tratados/

- `resumo_mt.md`: todas as tabelas-resumo geradas por `analisar_dados_mt.py`.
- `municipios_mt_acesso_credito_af.csv`: taxa de acesso da AF por município (2017).
