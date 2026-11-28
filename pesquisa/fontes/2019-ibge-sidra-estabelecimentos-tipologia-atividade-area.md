---
titulo: "IBGE/SIDRA - Censo Agro 2017, tabela 6754 (estabelecimentos por tipologia, atividade e grupos de área)"
tipo: fonte
autor: gui-magalhaes
agente: claude-code
criado: 2026-11-27
atualizado: 2026-11-27
status: rascunho
confianca: alta
fontes: []
tags: [censo-agro, dados, agricultura-familiar, informalidade]
---

## Referência

IBGE, Sistema IBGE de Recuperação Automática (SIDRA), Censo Agropecuário 2017. Tabela 6754: número e área dos estabelecimentos agropecuários, por tipologia, condição legal das terras, grupos de atividade econômica e grupos de área total.

- Link: <https://sidra.ibge.gov.br/tabela/6754>
- Metadados: <https://servicodados.ibge.gov.br/api/v3/agregados/6754/metadados>
- Consulta (Brasil, por atividade): <https://apisidra.ibge.gov.br/values/t/6754/n1/all/v/183,184/p/2017/c829/46302,46303,46304/c221/111195/c12517/all/c220/110085>
- Consulta (Brasil, por grupo de área): <https://apisidra.ibge.gov.br/values/t/6754/n1/all/v/183,184/p/2017/c829/46302,46303,46304/c221/111195/c12517/113601/c220/all>
- Grandes Regiões: as mesmas consultas com `n2/all`.
- Data de acesso: 2026-11-27. As consultas abriram sem erro e os totais batem com a ficha [2019-ibge-sidra-condicao-produtor-financiamento].

**Relação com outra ficha:** a ficha [2017-ibge-censo-agropecuario] (fahgundin) usa as tabelas 6753, 6754, 6895, 6896 e 6897 para Mato Grosso (municípios). Esta ficha trata só da 6754 em **nível Brasil e Grande Região**, por atividade e por grupo de área, e serve de denominador das taxas nacionais. Os dados de MT ficam na ficha do colega.

## Resumo

Tabela do Censo 2017 que cruza a tipologia (agricultura familiar sim/não, Pronaf B/V, Pronamp) com a atividade econômica do estabelecimento e com o grupo de área total. Serve de denominador para as taxas de financiamento por atividade e por faixa de área. Os dados baixados e os derivados estão em `pesquisa/dados/` (ver `censo-agro-2017-README.md`).

## Dados-chave

Brasil, 2017 (cálculos de % são do agente, ver README dos dados):

| Grupo | Estabelecimentos | % do total | Área (ha) |
|---|---|---|---|
| Total | 5.073.324 | 100,0 | 351.289.816 |
| Agricultura familiar | 3.897.408 | 76,8 | 80.891.084 |
| Não familiar | 1.175.916 | 23,2 | 270.398.732 |

Por atividade econômica (total de estabelecimentos): pecuária e criação de outros animais 2.476.629 (48,8%); lavouras temporárias 1.653.742 (32,6%); lavouras permanentes 562.682 (11,1%); horticultura e floricultura 154.247 (3,0%); florestas nativas 131.706; florestas plantadas 62.780; aquicultura 19.054; pesca 8.775; sementes e mudas certificadas 3.709.

Por faixa de área (total): menos de 5 ha 1.892.967 (37,3% dos estabelecimentos e 1,0% da área); 5 a menos de 20 ha 1.381.376; 20 a menos de 50 ha 855.865; 2.500 ha e mais 16.865 (0,3% dos estabelecimentos e 32,8% da área); produtores sem área 77.037.

## Barreiras relacionadas

informalidade, aversao-risco-banco, desenho-produto

## Limitações

- A atividade econômica é a de maior valor da produção (predominância simples), segundo as notas técnicas em [2019-ibge-censo-agro-2017-resultados-definitivos]. Um produtor de leite que vende mais gado cai em "pecuária". Não há grupo "leite" nesta tabela; leite está na [2019-ibge-sidra-leite-de-vaca-tipologia].
- Os grupos de atividade não distinguem grãos de outras lavouras temporárias.
- Alguns cruzamentos pequenos (por exemplo, agricultura familiar com 2.500 ha e mais) vêm omitidos por sigilo (`X`) e ficam em branco nos derivados.
- Agricultura familiar segue o Decreto 9.064/2017 e o algoritmo do Censo 2017 [2019-ibge-censo-agro-2017-agricultura-familiar].
