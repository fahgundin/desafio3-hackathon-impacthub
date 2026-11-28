---
titulo: "IBGE Censo Agropecuário 2006 - motivo da não obtenção de financiamento (tabelas 1119, 1887 e 828)"
tipo: fonte
autor: cuasare
agente: claude-code
criado: 2026-11-27
atualizado: 2026-11-27
status: rascunho
confianca: alta
fontes: []
tags: [garantias, censo-agro, dados, agricultura-familiar]
---

## Referência

IBGE. Censo Agropecuário 2006 (ano de referência), tabelas 1119, 1887 e 828 do SIDRA, consultadas pela API de agregados.

- Link: <https://sidra.ibge.gov.br/tabela/1119>
- Link: <https://servicodados.ibge.gov.br/api/v3/agregados/1119/periodos/2006/variaveis/1989|1001989?localidades=N1[all]&classificacao=12541[all]|12896[all]>
- Link: <https://servicodados.ibge.gov.br/api/v3/agregados/1119/periodos/2006/variaveis/1989?localidades=N2[all]&classificacao=12541[0,111909,111914]|12896[119107]>
- Link: <https://servicodados.ibge.gov.br/api/v3/agregados/1887/periodos/2006/variaveis/1989?localidades=N1[all]&classificacao=12541[0,111909,111914]|218[all]|12896[8865]|12517[113601]>
- Link: <https://servicodados.ibge.gov.br/api/v3/agregados/828/periodos/2006/variaveis/1989?localidades=N1[all]&classificacao=12541[0,111909,111914]|220[all]|218[0]|12517[113601]>
- Metadados: <https://servicodados.ibge.gov.br/api/v3/agregados/1119/metadados>
- Consulta (motivos por Brasil, regiões e MT): <https://servicodados.ibge.gov.br/api/v3/agregados/1119/periodos/2006/variaveis/1989?localidades=N1[all]|N2[all]|N3[51]&classificacao=12541[all]|12896[all]>
- Data de acesso: 2026-11-27
- Outras fichas sobre as mesmas tabelas, com outros recortes: `2006-ibge-sidra-motivos-nao-obtencao-financiamento` (Brasil e regiões) e `2006-ibge-censo-agropecuario` (Mato Grosso). O time pode unificá-las.

## Resumo

Conta os estabelecimentos que não obtiveram financiamento, por motivo declarado; "Falta de garantia pessoal" é uma das categorias.

## Dados-chave

Agricultura familiar, Brasil (tabela 1119): 3.584.982 estabelecimentos sem financiamento. Percentuais calculados por nós sobre esse total.

| Motivo | Estabelecimentos | % |
|---|---|---|
| Não precisou | 1.795.807 | 50,1 |
| Medo de contrair dívidas | 783.596 | 21,9 |
| Outro motivo | 462.606 | 12,9 |
| Burocracia | 301.039 | 8,4 |
| Falta de pagamento do empréstimo anterior | 116.814 | 3,3 |
| **Falta de garantia pessoal** | **68.921** | **1,9** |
| Não sabe como conseguir | 56.199 | 1,6 |

Cálculo: excluindo "não precisou" (1.789.175 restantes), a falta de garantia é 3,85%.

Falta de garantia por região, agricultura familiar (tabela 1119; % sobre os familiares sem financiamento da região, calculado):

| Região | Citaram falta de garantia | Sem financiamento | % |
|---|---|---|---|
| Norte | 11.067 | 376.354 | 2,9 |
| Nordeste | 41.194 | 1.891.848 | 2,2 |
| Centro-Oeste | 4.244 | 188.507 | 2,3 |
| Sul | 7.148 | 531.323 | 1,3 |
| Sudeste | 5.268 | 596.950 | 0,9 |

Por condição em relação à terra, agricultura familiar (tabela 1887):

| Condição | % do grupo sem financiamento | % excluindo "não precisou" |
|---|---|---|
| Ocupante | 3,9 | 6,3 |
| Assentado sem titulação definitiva | 3,6 | 5,2 |
| Produtor sem área | 3,5 | 6,4 |
| Parceiro | 3,4 | 5,7 |
| Arrendatário | 2,7 | 5,2 |
| Proprietário | 1,4 | 2,9 |

Por área, **todos** os estabelecimentos, familiares ou não (tabela 828): 0,2 a menos de 0,5 ha: 3,5%; 5 a menos de 10 ha: 1,4%; 20 a menos de 50 ha: 1,2%; 2.500 ha ou mais: 0,4%.

**Entre quem precisava** (agricultura familiar; % sobre os sem financiamento que não responderam "não precisou"; tabela 1119, calculado):

| Recorte | Brasil | Norte | Nordeste | Sudeste | Sul | Centro-Oeste | Mato Grosso |
|---|---|---|---|---|---|---|---|
| Quem precisava (estabelecimentos) | 1.789.175 | 206.712 | 1.126.867 | 216.557 | 151.265 | 87.774 | 39.520 |
| % dos sem financiamento que precisava | 49,9 | 54,9 | 59,6 | 36,3 | 28,5 | 46,6 | 53,0 |
| Medo de contrair dívidas | 43,8 | 31,0 | 45,1 | 53,3 | 44,9 | 32,5 | 23,2 |
| Outro motivo | 25,9 | 24,9 | 27,6 | 19,4 | 23,0 | 27,0 | 29,5 |
| Burocracia | 16,8 | 25,8 | 13,8 | 17,4 | 20,8 | 26,6 | 33,4 |
| Falta de pagamento anterior | 6,5 | 5,7 | 7,2 | 5,0 | 4,6 | 6,7 | 6,7 |
| Falta de garantia pessoal | 3,9 | 5,4 | 3,7 | 2,4 | 4,7 | 4,8 | 4,8 |
| Não sabe como conseguir | 3,1 | 7,2 | 2,7 | 2,5 | 2,0 | 2,4 | 2,4 |

**Parcela dos sem financiamento que precisava, por condição em relação à terra** (agricultura familiar, Brasil, tabela 1887, calculado): proprietário 46,5%; arrendatário 52,6%; produtor sem área 54,4%; parceiro 60,7%; ocupante 62,1%; assentado sem titulação definitiva 68,3%.

As categorias de motivo **não incluem** informalidade, falta de nota fiscal ou falta de comprovação de renda.

## Barreiras relacionadas

garantias, regularizacao-fundiaria, informalidade, burocracia, endividamento, aversao-risco-banco

## Limitações

- Dado de 2006, anterior a mudanças relevantes em normas e programas.
- Resposta autodeclarada, aparentemente de um só motivo (as categorias somam o total). "Burocracia" ou "medo de dívidas" podem esconder exigência de garantia.
- A categoria é "falta de garantia **pessoal**"; não conferimos no manual do Censo se inclui garantia real.
- **LACUNA:** não encontramos na API de agregados tabela equivalente do Censo 2017.

## Comentários

- (cuasare/claude-code, 2026-11-27): o Manual do Recenseador define "falta de garantia pessoal" como falta de bens como máquinas e terras, e "burocracia" como dificuldade de conseguir documentação. Ver [2006-ibge-censo-agro-questionario-manual] e a análise `outro-motivo-censo-2006`.
