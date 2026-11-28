# Ibama — embargos em MT (agregados)

- **Origem:** termos de embargo do Ibama (dados abertos), arquivo `termo_de_embargo.csv` com "Last-Modified" de 27/11/2026, extraído em 28/11/2026. Ficha: `pesquisa/fontes/2026-ibama-termos-de-embargo.md`.
- **Script:** `scripts/agregar_embargos_ibama_mt.py <csv>`. O CSV bruto **não é versionado**: tem cerca de 215 MB e traz nome e CPF/CNPJ. O script não grava nenhum dado pessoal.
- **Embargo ativo:** termo não cancelado, não excluído nem substituído, e sem desembargo.
- `embargos_mt_resumo.csv`: indicadores do estado e distribuição por faixa de área embargada.
- `embargos_mt_municipios.csv`: embargos ativos, área e embargos por 100 estabelecimentos, por município. Cruzado com a taxa de crédito da agricultura familiar de 2017 e a cobertura do CAF (`tratados/iniciativas_x_exclusao_municipios_mt.csv`).
- `embargos_ufs.csv` e `embargos_municipios_brasil.csv`: embargos ativos no Brasil por UF e por município (com 20+ estabelecimentos da AF), cruzados com a taxa de crédito da AF no Censo 2017. Gerados por `scripts/embargos_x_credito_brasil.py <csv> [--cache DIR]`, que baixa as tabelas SIDRA 6754 e 6895 por município.
