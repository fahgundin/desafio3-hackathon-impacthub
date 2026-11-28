---
titulo: Ibama — Termos de embargo (dados abertos), recorte de Mato Grosso
tipo: fonte
autor: fahgundin
agente: claude-code
criado: 2026-11-28
atualizado: 2026-11-28
status: consolidado
confianca: alta
fontes: []
tags: [mato-grosso, embargo, ibama, regularizacao-fundiaria, desmatamento]
---

## Referência
- **Publicação:** Ibama, *Fiscalização – Termo de Embargo*, no Portal de Dados Abertos.
- **Página:** https://dadosabertos.ibama.gov.br/dataset/fiscalizacao-termo-de-embargo
- **Arquivo usado:** https://stibamadadosabertosprd.blob.core.windows.net/dados-abertos/dados/TERMOS_DE_EMBARGO/TERMO_EMBARGO/termo_de_embargo.csv (cerca de 215 MB, "Last-Modified" 27/11/2026; baixado em 28/11/2026).
- **Dicionário de dados:** `metadados_termo-de-embargo.csv`, na mesma página.
- **Por que o arquivo bruto não está no repositório:** traz nome e CPF/CNPJ dos embargados. Versionamos só os agregados gerados por `scripts/agregar_embargos_ibama_mt.py`, em `pesquisa/dados/ibama/`.

## Resumo
Lista nacional dos termos de embargo lavrados pelo Ibama (117.453 registros, 13.187 deles em MT). Cada termo traz situação, data, município, área embargada em hectares, origem (Deter/Prodes) e eventual desembargo.

## Dados-chave (MT, extração de 28/11/2026)

| Indicador | Valor |
|---|---|
| Termos válidos (não cancelados nem excluídos) | 12.664 |
| Desembargados | 4.548 |
| **Embargos ativos** | **8.116** |
| Pessoas distintas com embargo ativo (CPF/CNPJ) | 6.105, sendo 5.316 pessoas físicas |
| Área ativa embargada (6.083 termos com área) | **1,52 milhão de ha** |
| Mediana da área embargada por termo | 44,2 ha |
| Termos ativos com menos de 50 ha | 3.231 (53% dos que têm área), somando só 62 mil ha (4% da área) |
| Termos ativos com mais de 2.000 ha | 94, somando 654 mil ha (43% da área) |
| Ativos lavrados desde 2019 | 2.010 |

Tabelas completas em `pesquisa/dados/ibama/embargos_mt_resumo.csv` e `embargos_mt_municipios.csv`.

## Barreiras relacionadas
`regularizacao-fundiaria`, `burocracia`, `endividamento`

## Limitações
- **Só o Ibama.** Não inclui embargos da SEMA-MT nem do ICMBio. O painel Sentinela Rural, que soma as bases, conta 16.377 embargos ativos e 2,2 milhões de ha [2026-sentinelarural-observatorio-mt-car].
- **A área é do trecho embargado, não do imóvel.** Um embargo pequeno pode estar num imóvel grande. Não dá para dizer que "53% dos embargados são pequenos produtores".
- 3.367 termos de MT não têm área preenchida, e 756 ativos não têm CPF/CNPJ.
- Não há campo que identifique agricultura familiar.
