# Regulamentação estadual — matriz das 27 UFs

- **Arquivo:** `regulamentacao_estados.csv`, uma linha por UF.
- **Origem:** levantamento qualitativo feito em 28/11/2026 por 6 subagentes (claude-code), um por região. A busca foi na web, priorizando portais oficiais. A fonte de cada linha está na coluna `fontes`, com os ids das fichas em `pesquisa/fontes/`. O detalhe de cada UF está em `pesquisa/analises/regulamentacao-estadual-<uf>.md`.
- **Tratamento:** os CSVs parciais de cada região foram concatenados e ordenados por UF, sem alterar os valores.
- **Status:** `sim`, `parcial`, `sim_inativo` (está na lei, mas sem operação comprovada), `nao` (só quando a fonte afirma que não existe) e `nao_encontrado` (não achado, o que **não** quer dizer que não exista).
- **Uso:** `scripts/cruzar_regulamentacao_ufs.py` cruza esta matriz com o Censo, o SICOR e o CAF e gera `../tratados/regulamentacao_x_indicadores_ufs.csv`.
- **Confiança:** em geral baixa. A maior parte das normas veio de resumos de busca.
