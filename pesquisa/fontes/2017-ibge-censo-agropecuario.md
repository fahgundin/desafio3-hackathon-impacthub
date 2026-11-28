---
titulo: Censo Agropecuário 2017 — resultados definitivos (IBGE/SIDRA)
tipo: fonte
autor: fahgundin
agente: claude-code
criado: 2026-11-27
atualizado: 2026-11-27
status: revisao
confianca: alta
fontes: []
tags: [censo-agro, ibge, estrutura-fundiaria, financiamento, agricultura-familiar, mato-grosso]
---

## Referência
IBGE. *Censo Agropecuário 2017 — resultados definitivos*. Banco de dados SIDRA, tabelas 6753, 6754, 6895, 6896 e 6897. API: `https://servicodados.ibge.gov.br/api/v3/agregados/{tabela}`. Acessado em 27/11/2026 pelo script `scripts/coletar_dados_mt.py`. As URLs exatas estão em `pesquisa/dados/README.md`.

## Resumo
É o censo mais recente de todos os estabelecimentos agropecuários. Diz se cada estabelecimento **obteve financiamento em 2017**, separando por agricultura familiar (Lei 11.326), tamanho, atividade, condição de posse da terra, agente financeiro, finalidade e programa (Pronaf, Pronamp). Os dados saem por município.

## Dados-chave (MT)
- 118.679 estabelecimentos e 54,9 milhões de ha. Desses, **81.635 (69%) são de agricultura familiar e ocupam só 9,3% da área** (5,1 milhões de ha).
- **17,1% obtiveram financiamento**. Entre os familiares foram 15,9%; entre os não familiares, 19,6%. No Brasil o total foi 15,5%.
- O Pronaf chegou a **4.637 estabelecimentos familiares (5,7% da AF de MT)**.
- O acesso cresce com o tamanho: **6,1% até 10 ha e 34,1% com 1.000 ha ou mais**.
- Detalhamento: `pesquisa/dados/tratados/resumo_mt.md`.

## Barreiras relacionadas
`regularizacao-fundiaria`, `garantias`, `aversao-risco-banco`, `desenho-produto`, `distancia-bancaria`

## Limitações
- O censo **não publicou o motivo da não obtenção** em 2017. Só o de 2006 tem essa informação (ver [2006-ibge-censo-agropecuario]).
- O dado mede "obteve financiamento no ano de referência". Não separa quem tentou e não conseguiu de quem não tentou.
- Os dados são de 2017, antes dos Planos Safra recentes e das novas regras ambientais do crédito.
- O IBGE oculta valores com poucos informantes por sigilo; o script os trata como 0.
