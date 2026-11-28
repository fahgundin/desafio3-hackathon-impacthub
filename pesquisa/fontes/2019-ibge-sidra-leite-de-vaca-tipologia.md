---
titulo: "IBGE/SIDRA - Censo Agro 2017, tabela 6912 (produtores de leite de vaca por tipologia)"
tipo: fonte
autor: gui-magalhaes
agente: claude-code
criado: 2026-11-27
atualizado: 2026-11-27
status: rascunho
confianca: alta
fontes: []
tags: [censo-agro, dados, agricultura-familiar]
---

## Referência

IBGE, SIDRA, Censo Agropecuário 2017. Tabela 6912: estabelecimentos que produziram leite de vaca, vacas ordenhadas, quantidade e valor produzidos e vendidos de leite cru, por tipologia, condição do produtor em relação às terras e grupos de cabeças de bovinos.

- Link: <https://sidra.ibge.gov.br/tabela/6912>
- Consulta usada (Brasil): <https://apisidra.ibge.gov.br/values/t/6912/n1/all/v/2072,2377/p/2017/c829/46302,46303,46304/c218/46502/c3244/47078>
- Grandes Regiões: a mesma consulta com `n2/all`.
- Data de acesso: 2026-11-27

## Resumo

Única tabela do Censo 2017 que isola o ramo do leite (o grupo de atividade econômica não tem "leite"). Usada só para dimensionar quantos estabelecimentos produzem leite.

## Dados-chave

Brasil, 2017:

| Grupo | Produziram leite de vaca | Venderam leite cru |
|---|---|---|
| Total | 1.176.295 | 634.480 |
| Agricultura familiar | 955.160 | 518.150 |
| Não familiar | 221.135 | 116.330 |

Cálculo do agente: 23,2% dos 5.073.324 estabelecimentos produziram leite de vaca (24,5% dos familiares). Por Grande Região, a parcela de familiares que produz leite vai de 16,0% no Nordeste a 43,0% no Centro-Oeste (ver `pesquisa/dados/censo-agro-2017-leite-de-vaca-resumo.csv`). Venderam leite cru 634.480 de 1.176.295 (53,9%, cálculo do agente).

## Barreiras relacionadas

comercializacao, desenho-produto

## Limitações

- Não cruza com financiamento: não dá para dizer a taxa de crédito dos produtores de leite. **LACUNA:** a tabela 6895 não tem recorte por leite; o produtor de leite fica espalhado entre "pecuária" e outras atividades.
- "Produziu leite" inclui produção só para consumo da família.
