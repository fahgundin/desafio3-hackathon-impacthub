---
titulo: "IBGE/SIDRA - Censo Agro 2006, tabelas 828, 1119 e 1887 (motivo da não obtenção de financiamento)"
tipo: fonte
autor: gui-magalhaes
agente: claude-code
criado: 2026-11-27
atualizado: 2026-11-27
status: rascunho
confianca: alta
fontes: []
tags: [garantias, burocracia, educacao-financeira, endividamento, censo-agro, dados]
---

## Referência

IBGE, SIDRA, Censo Agropecuário 2006. Tabelas de estabelecimentos que **não obtiveram financiamento**, por motivo da não obtenção:

- Tabela 828, por condição do produtor, atividade e grupos de área: <https://sidra.ibge.gov.br/tabela/828>
- Tabela 1119, por agricultura familiar e não familiar: <https://sidra.ibge.gov.br/tabela/1119>
- Tabela 1887, por agricultura familiar (Lei 11.326), condição do produtor e atividade: <https://sidra.ibge.gov.br/tabela/1887>
- Denominadores: tabela 1109 (total de estabelecimentos, agricultura familiar), 1120 (com financiamento, agricultura familiar) e 829 (com financiamento, atividade e área).
- Metadados: <https://servicodados.ibge.gov.br/api/v3/agregados/1119/metadados> (e demais números).
- Consulta de exemplo (motivo, Brasil): <https://apisidra.ibge.gov.br/values/t/1119/n1/all/v/1989/p/2006/c12541/all/c12896/all>
- Data de acesso: 2026-11-27

**Relação com outra ficha:** a ficha [2006-ibge-censo-agropecuario] (fahgundin) cobre as tabelas 828 e 1119 com foco em Mato Grosso x Brasil. Esta ficha cobre as mesmas tabelas em **nível Brasil e Grande Região**, acrescenta a tabela 1887 (agricultura familiar x atividade) e as tabelas de denominador (1109, 1120 e 829), usadas para calcular a taxa de quem não obteve financiamento. Citar as duas conforme o recorte: MT na do colega, Brasil e regiões nesta.

## Resumo

É a **única fonte do Censo Agropecuário** com o motivo de o estabelecimento não ter obtido financiamento. O Censo 2017 não tem tabela equivalente (ver `pesquisa/dados/censo-agro-2017-README.md` e as notas técnicas em [2019-ibge-censo-agro-2017-resultados-definitivos]). Os motivos são excludentes: cada estabelecimento tem um só, e a soma fecha o total. Categorias do IBGE: falta de garantia pessoal; não sabe como conseguir; burocracia; falta de pagamento do empréstimo anterior; medo de contrair dívidas; outro motivo; não precisou.

## Dados-chave

Brasil, 2006, agricultura familiar (classificação de 2006, Lei 11.326), tabelas 1119, 1109 e 1120:

| Item | Estabelecimentos | % dos sem financiamento |
|---|---|---|
| Total de estabelecimentos (T1109) | 4.366.267 | |
| Com financiamento (T1120) | 780.344 | |
| Sem financiamento (T1119) | 3.584.982 | 100,0 |
| Não precisou | 1.795.807 | 50,1 |
| Medo de contrair dívidas | 783.596 | 21,9 |
| Outro motivo | 462.606 | 12,9 |
| Burocracia | 301.039 | 8,4 |
| Falta de pagamento do empréstimo anterior | 116.814 | 3,3 |
| Falta de garantia pessoal | 68.921 | 1,9 |
| Não sabe como conseguir | 56.199 | 1,6 |

Os percentuais são cálculo do agente (motivo / total de sem financiamento). Todos os produtores, Brasil (T828): 4.254.939 sem financiamento, dos quais 51,9% "não precisou".

## Barreiras relacionadas

garantias, educacao-financeira, burocracia, endividamento, historico-credito

## Limitações

- **Dados de 2006**, anteriores ao Pronaf atual, ao CAR obrigatório para crédito e ao fim da DAP. Não representam 2017 nem hoje.
- Um só motivo por estabelecimento: a pessoa que teve duas dificuldades responde pela principal. Isso subestima barreiras secundárias.
- A categoria "falta de garantia pessoal" mede a garantia **pessoal** como o produtor a declarou. Não separa garantia real (bens, terra) de aval. A formulação exata da pergunta no questionário de 2006 não foi consultada.
- "Medo de contrair dívidas" e "outro motivo" não correspondem a ids da taxonomia (AGENTS.md, seção 7).
- A agricultura familiar de 2006 nessas tabelas usa o algoritmo antigo e não é diretamente comparável à de 2017 (o IBGE recalculou 2006 nas publicações, ver [2019-ibge-censo-agro-2017-resultados-definitivos]). O corte de todos os produtores (T828) não tem esse problema.
- Autodeclaração: "não precisou" não prova ausência de demanda.
