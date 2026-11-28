---
titulo: "Censo Agro 2017 (e 2006 para motivos): dados baixados do SIDRA e derivados"
tipo: dado
autor: gui-magalhaes
agente: claude-code
criado: 2026-11-27
atualizado: 2026-11-27
status: rascunho
confianca: alta
fontes: [2019-ibge-sidra-estabelecimentos-tipologia-atividade-area, 2019-ibge-sidra-condicao-produtor-financiamento, 2019-ibge-sidra-leite-de-vaca-tipologia, 2006-ibge-sidra-motivos-nao-obtencao-financiamento, 2019-ibge-censo-agro-2017-resultados-definitivos]
tags: [censo-agro, dados, financiamento, agricultura-familiar]
---

# Censo Agro 2017: dados e tratamento

Origem: IBGE, Sistema IBGE de Recuperação Automática (SIDRA), por meio da API pública `https://apisidra.ibge.gov.br/values/...`. Data de extração: **2026-11-27**. Os códigos de tabela, variável e categoria foram conferidos nos metadados oficiais (`https://servicodados.ibge.gov.br/api/v3/agregados/NNNN/metadados`), não inferidos.

Reprodução: `python -I scripts/censo-agro-2017-sidra.py` (baixa) e depois `python -I scripts/censo-agro-2017-derivados.py` (calcula). Cada linha dos CSVs brutos traz a URL exata da consulta na coluna `url_consulta`.

## Resultado importante sobre a lacuna

**O Censo Agropecuário 2017 não publica o motivo da não obtenção de financiamento.** Busquei por "motivo", "não obtiv" e "financiamento" nos títulos dos 1.407 agregados do Censo Agropecuário no catálogo do IBGE (`https://servicodados.ibge.gov.br/api/v3/agregados`): as únicas tabelas de motivo (828, 1119, 1887, 3622) são de **2006**. Para 2017 existem só as tabelas de quem obteve financiamento (6895 e 6896). As notas técnicas da publicação de 2017 descrevem apenas obtenção, origem e finalidade do financiamento. Por isso os motivos aqui são do Censo 2006 (arquivos `censo-agro-2017-comp2006-*`).

## Arquivos brutos (saída direta da API, formato longo)

| Arquivo | Tabela SIDRA | Conteúdo | Cortes |
|---|---|---|---|
| `censo-agro-2017-t6754-estab-atividade-area.csv` | 6754 (2017) | Estabelecimentos (var. 183) e área em ha (var. 184) | Tipologia (total, não familiar, familiar) x atividade (total da área) e x grupo de área total (total da atividade); Brasil e 5 Grandes Regiões |
| `censo-agro-2017-t6754-estab-atividade-x-area-brasil.csv` | 6754 (2017) | Idem, só número (183) | Atividade x grupo de área, só Brasil |
| `censo-agro-2017-t6895-financiados-atividade-area.csv` | 6895 (2017) | Estabelecimentos que obtiveram financiamento (var. 1990) | Mesmos cortes de 6754, com programa de crédito: total, Pronaf (46576) e fora de programas (111928); agente total; condição do produtor total |
| `censo-agro-2017-t6895-financiados-atividade-x-area-brasil.csv` | 6895 (2017) | Idem | Atividade x grupo de área, só Brasil, programa total |
| `censo-agro-2017-t6912-leite-de-vaca.csv` | 6912 (2017) | Estabelecimentos que produziram leite de vaca (2072) e que venderam leite cru (2377) | Tipologia; Brasil e regiões |
| `censo-agro-2017-comp2006-t828-motivo-atividade-area.csv` | 828 (2006) | Sem financiamento por motivo (var. 1989) | Motivo x atividade e motivo x grupo de área; todos os produtores |
| `censo-agro-2017-comp2006-t1119-motivo-agricultura-familiar.csv` | 1119 (2006) | Sem financiamento por motivo | Agricultura familiar x não familiar; Brasil e regiões |
| `censo-agro-2017-comp2006-t1887-motivo-af-atividade.csv` | 1887 (2006) | Sem financiamento por motivo | Agricultura familiar (Lei 11.326) x atividade; Brasil e regiões |
| `censo-agro-2017-comp2006-t1109-estab-agricultura-familiar.csv` | 1109 (2006) | Total de estabelecimentos (denominador) | Agricultura familiar x condição do produtor |
| `censo-agro-2017-comp2006-t1120-financiados-agricultura-familiar.csv` | 1120 (2006) | Com financiamento (total das finalidades) | Agricultura familiar x não familiar |
| `censo-agro-2017-comp2006-t829-financiados-atividade-area.csv` | 829 (2006) | Com financiamento | Atividade e grupo de área, todos os produtores |

Colunas comuns: `tabela`, `nivel` (Brasil ou Grande Região), `unidade`, `territorio_cod`, `territorio`, `variavel_cod`, `variavel`, `ano`, pares `<classificação>_cod`/`<classificação>`, `valor` (como veio da API; `-`, `X` e `...` indicam zero, dado omitido por sigilo ou não aplicável) e `url_consulta`.

## Arquivos derivados (cálculo do agente)

Todos têm a coluna `formula`. São **cálculos do agente** a partir das tabelas oficiais, não indicadores publicados pelo IBGE. Brasil e Grandes Regiões; "Total", "Não familiar" e "Agricultura familiar" (ou "Agricultura familiar" e "Não familiar" quando a fonte é 2006).

| Arquivo | Conteúdo | Fórmula |
|---|---|---|
| `censo-agro-2017-perfil-atividade.csv` | Estabelecimentos e área por atividade; % da tipologia | atividade / total do território e da tipologia x 100 |
| `censo-agro-2017-participacao-af-atividade.csv` | % de agricultura familiar em cada atividade | estab. familiares da atividade / estab. totais da atividade x 100 |
| `censo-agro-2017-perfil-faixa-area.csv` | Estabelecimentos e área por faixa agregada de área | soma de grupos de área do SIDRA (ver faixas abaixo) |
| `censo-agro-2017-taxa-financiamento-atividade.csv` | Taxa de financiamento e de Pronaf por atividade | T6895 / T6754 x 100 |
| `censo-agro-2017-taxa-financiamento-faixa-area.csv` | Idem por faixa de área | T6895 / T6754 x 100 |
| `censo-agro-2017-taxa-financiamento-atividade-x-area-brasil.csv` | Atividade x faixa de área (Brasil, familiar e não familiar) | T6895 / T6754 x 100 |
| `censo-agro-2017-leite-de-vaca-resumo.csv` | Produtores de leite de vaca e % do total | T6912 / T6754 x 100 |
| `censo-agro-2017-comp2006-nao-precisou-vs-barreira.csv` | 2006: sem financiamento; "não precisou" x demais motivos; barreira declarada | ver abaixo |
| `censo-agro-2017-comp2006-motivos-af-regiao.csv` | 2006: motivos por agricultura familiar e região | motivo / sem financiamento x 100 |
| `censo-agro-2017-comp2006-motivos-atividade.csv` | 2006: motivos por atividade (todos os produtores) | idem; total = com (T829) + sem (T828) |
| `censo-agro-2017-comp2006-motivos-faixa-area.csv` | 2006: motivos por faixa de área (todos os produtores) | idem |
| `censo-agro-2017-comp2006-motivos-af-atividade.csv` | 2006: motivos por atividade, familiar e não familiar (Brasil) | motivo / sem financiamento x 100 (T1887) |
| `censo-agro-2017-estimativa-demanda-reprimida.csv` | **ESTIMATIVA** ilustrativa para 2017 | (estab. 2017 - financiados 2017) x % de 2006 |

Faixas agregadas de área (soma de grupos do SIDRA): menos de 5 ha (grupos de "mais de 0 a menos de 0,1" até "4 a menos de 5"), 5 a menos de 20, 20 a menos de 50, 50 a menos de 100, 100 a menos de 500, 500 a menos de 2.500, 2.500 e mais (em 2017 soma "2.500 a menos de 10.000" e "10.000 e mais"), e "produtor sem área". Quando algum grupo vem omitido (`X`), a faixa fica em branco, para não somar parcial.

Definições do arquivo `...nao-precisou-vs-barreira.csv`:
- *apontou barreira ou outro* = todos os motivos exceto "Não precisou";
- *barreira declarada* = falta de garantia pessoal + não sabe como conseguir + burocracia + falta de pagamento do empréstimo anterior;
- *barreira declarada + medo de dívida* acrescenta "Medo de contrair dívidas".

## Tratamento aplicado e cuidados

1. Nenhum valor foi alterado. Os derivados só somam faixas e dividem. Células omitidas por sigilo ficam em branco nos derivados.
2. Os totais batem com a tabela 6753 da ficha existente: 5.073.324 estabelecimentos, 3.897.408 de agricultura familiar e 601.191 familiares com financiamento. As taxas por região da agricultura familiar (9,1%, 12,6%, 14,3%, 29,3% e 14,2%) reproduzem as da ficha [2019-ibge-sidra-condicao-produtor-financiamento].
3. A soma das 9 atividades é igual ao total em 2017 (5.073.324): todos os estabelecimentos têm atividade atribuída. A atividade é a de maior valor da produção (notas técnicas, "Atividade econômica"), ver [2019-ibge-censo-agro-2017-resultados-definitivos].
4. **2006 x 2017 não são diretamente comparáveis para agricultura familiar.** O IBGE avisa que a classificação de 2017 usa o algoritmo atualizado e que os dados de 2006 foram recalculados nas publicações; as tabelas 1119 e 1887 usam a classificação antiga (MDA/FAO, Lei 11.326). Por isso, para 2006 usamos também os cortes de todos os produtores (T828), que não dependem dessa classificação.
5. Em 2006, "com financiamento" + "sem financiamento" fica 941 estabelecimentos abaixo do total de agricultura familiar (4.366.267 em T1109 contra 780.344 + 3.584.982). Provável efeito de estabelecimentos sem informação; não investiguei.
6. Os motivos de 2006 somam 100% dos que não obtiveram: cada estabelecimento tem um único motivo registrado.
7. A variável de Pronaf usada vem do campo "recursos provenientes de programas governamentais de crédito" (código 46576). O número de familiares com Pronaf (270.187) bate com a ficha existente.
