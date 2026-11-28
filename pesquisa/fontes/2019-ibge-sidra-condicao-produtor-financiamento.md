---
titulo: "IBGE/SIDRA - Censo Agro 2017, tabelas 6753 e 6895 (condição do produtor e financiamento)"
tipo: fonte
autor: cuasare
agente: claude-code
criado: 2026-11-27
atualizado: 2026-11-27
status: rascunho
confianca: alta
fontes: []
tags: [regularizacao-fundiaria, censo-agro, dados, financiamento]
---

## Referência

IBGE, Sistema IBGE de Recuperação Automática (SIDRA), Censo Agropecuário 2017. Tabela 6753 (número de estabelecimentos por tipologia e condição do produtor) e tabela 6895 (estabelecimentos que obtiveram financiamento).

- Links: <https://sidra.ibge.gov.br/tabela/6753> e <https://sidra.ibge.gov.br/tabela/6895>
- Consulta usada (Brasil, financiamento): <https://apisidra.ibge.gov.br/values/t/6895/n1/all/v/1990/p/2017/c829/46302,46304/c12542/115947/c218/all/c12517/113601/c12544/115949,46576/c220/110085>
- Consulta usada (Brasil, total de estabelecimentos): <https://apisidra.ibge.gov.br/values/t/6753/n1/all/v/183/p/2017/c829/46302,46304/c221/111195/c218/all/c12564/41145>
- Por Grande Região: as mesmas consultas com `n2/all` e tipologia 46304.
- Data de acesso: 2026-11-27

## Resumo

Cruzamento feito pelo agente: estabelecimentos com financiamento (6895) divididos pelo total de estabelecimentos (6753) em cada condição.

## Dados-chave

**Agricultura familiar, Brasil**

| Condição | Estabelecimentos | % do total | Com financiamento | Taxa | Com Pronaf | Taxa Pronaf |
|---|---|---|---|---|---|---|
| Total | 3.897.408 | 100 | 601.191 | 15,4% | 270.187 | 6,9% |
| Proprietário | 3.156.701 | 81,0 | 512.264 | 16,2% | 232.762 | 7,4% |
| Assentado sem título definitivo | 219.478 | 5,6 | 24.977 | 11,4% | 9.785 | 4,5% |
| Arrendatário | 111.226 | 2,9 | 18.839 | 16,9% | 8.859 | 8,0% |
| Parceiro | 88.643 | 2,3 | 9.859 | 11,1% | 4.204 | 4,7% |
| Comodatário | 183.533 | 4,7 | 24.569 | 13,4% | 11.387 | 6,2% |
| Ocupante | 83.433 | 2,1 | 7.498 | 9,0% | 2.377 | 2,8% |
| Produtor sem área | 54.394 | 1,4 | 3.185 | 5,9% | 813 | 1,5% |

**Todos os estabelecimentos, Brasil:** total 15,5%; proprietário 16,3%; assentado sem título 11,0%; arrendatário 18,8%; parceiro 11,1%; comodatário 12,5%; ocupante 8,9%; sem área 6,1%.

**Agricultura familiar, taxa com financiamento por Grande Região**

| Condição | Norte | Nordeste | Sudeste | Sul | Centro-Oeste |
|---|---|---|---|---|---|
| Total | 9,1% | 12,6% | 14,3% | 29,3% | 14,2% |
| Proprietário | 9,8% | 13,2% | 14,7% | 30,1% | 14,7% |
| Assentado sem título | 7,0% | 10,1% | 15,8% | 17,1% | 13,0% |
| Arrendatário | 8,9% | 10,5% | 12,6% | 34,4% | 13,6% |
| Parceiro | 3,9% | 11,4% | 7,2% | 21,7% | 7,5% |
| Comodatário | 4,9% | 12,3% | 13,3% | 25,0% | 8,6% |
| Ocupante | 4,7% | 9,6% | 10,5% | 11,5% | 12,3% |

## Barreiras relacionadas

regularizacao-fundiaria

## Limitações

- As taxas são cálculo do agente a partir de duas tabelas oficiais, não um indicador publicado pelo IBGE.
- "Obter financiamento" não distingue quem pediu e foi negado de quem não pediu.
- São correlações: renda, região, atividade e porte também variam entre as condições.
- A condição "proprietário" inclui quem tem qualquer área própria (ver [2019-ibge-censo-agro-2017-resultados-definitivos]).
- Dados de 2016/2017, anteriores à exigência de CAR para crédito (2018) e às regras atuais do MCR 2-9.
