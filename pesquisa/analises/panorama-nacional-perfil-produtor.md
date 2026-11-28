---
titulo: "Panorama nacional do produtor rural: perfil, financiamento e motivos de não obter crédito (Censo Agro 2017)"
tipo: analise
autor: gui-magalhaes
agente: claude-code
criado: 2026-11-27
atualizado: 2026-11-27
status: rascunho
confianca: media
fontes: [2006-ibge-censo-agropecuario, 2017-ibge-censo-agropecuario, 2025-cmn-voto-35-fim-dap, 2019-ibge-sidra-estabelecimentos-tipologia-atividade-area, 2019-ibge-sidra-condicao-produtor-financiamento, 2019-ibge-sidra-leite-de-vaca-tipologia, 2006-ibge-sidra-motivos-nao-obtencao-financiamento, 2019-ibge-censo-agro-2017-agricultura-familiar, 2019-ibge-censo-agro-2017-resultados-definitivos]
tags: [garantias, burocracia, educacao-financeira, endividamento, historico-credito, informalidade, censo-agro, agricultura-familiar]
---

## Pergunta

Antes de pensar em solução: **quantos produtores existem, de que ramo são, que tamanho têm, quantos acessam crédito, quantos não acessam e por quê?** Foco em Brasil e Grandes Regiões, com atenção à agricultura familiar. Os valores do crédito (SICOR/BCB) e Mato Grosso ficam com outras frentes do time.

## Método

- Fonte principal: Censo Agropecuário 2017 no SIDRA/IBGE, tabelas 6754 (estabelecimentos por tipologia, atividade e área), 6895 (estabelecimentos com financiamento) e 6912 (leite de vaca). Detalhes e URLs em [2019-ibge-sidra-estabelecimentos-tipologia-atividade-area], [2019-ibge-sidra-condicao-produtor-financiamento] e [2019-ibge-sidra-leite-de-vaca-tipologia].
- Taxa de financiamento (cálculo do agente) = estabelecimentos com financiamento (T6895) / estabelecimentos totais (T6754) x 100, no mesmo recorte. Pronaf = coluna "recursos de programas de crédito: Pronaf" da T6895. As taxas por condição do produtor já existem em [2019-ibge-sidra-condicao-produtor-financiamento] e não foram refeitas.
- **Motivos da não obtenção:** o Censo 2017 **não publica** essa informação (ver Achados, item 3). Usei as tabelas 828, 1119 e 1887 do **Censo 2006** [2006-ibge-sidra-motivos-nao-obtencao-financiamento], com todas as ressalvas de comparabilidade.
- Todos os arquivos, fórmulas e tratamento estão em `pesquisa/dados/censo-agro-2017-README.md`. Scripts: `scripts/censo-agro-2017-sidra.py` (baixa) e `scripts/censo-agro-2017-derivados.py` (calcula).
- Unidade de análise: **estabelecimento agropecuário**, não pessoa nem CPF. Um produtor pode ter mais de um.

## Achados

### 1. Perfil: quem são os produtores (Censo 2017)

**Número e tipo.** O Brasil tinha 5.073.324 estabelecimentos agropecuários em 2017, em 351,3 milhões de hectares. **A agricultura familiar é a maioria: 3.897.408 estabelecimentos (76,8%), com 80,9 milhões de ha (23,0% da área).** Os 1.175.916 não familiares ocupam 270,4 milhões de ha [2019-ibge-sidra-estabelecimentos-tipologia-atividade-area]. O número de 3,9 milhões e os 77% conferem com [2019-ibge-censo-agro-2017-agricultura-familiar].

**Ramo de atividade (total do Brasil).** A atividade é a de maior valor da produção do estabelecimento [2019-ibge-censo-agro-2017-resultados-definitivos].

| Atividade econômica | Estabelecimentos | % do total | % dos familiares | % dos não familiares |
|---|---|---|---|---|
| Pecuária e criação de outros animais | 2.476.629 | 48,8 | 47,3 | 53,9 |
| Lavouras temporárias | 1.653.742 | 32,6 | 33,9 | 28,2 |
| Lavouras permanentes | 562.682 | 11,1 | 11,3 | 10,5 |
| Horticultura e floricultura | 154.247 | 3,0 | 3,3 | 2,3 |
| Florestas nativas | 131.706 | 2,6 | 2,9 | 1,6 |
| Florestas plantadas | 62.780 | 1,2 | 1,0 | 2,1 |
| Aquicultura | 19.054 | 0,4 | 0,1 | 1,2 |
| Pesca | 8.775 | 0,2 | 0,2 | 0,1 |
| Sementes e mudas certificadas | 3.709 | 0,07 | 0,06 | 0,1 |
| **Total** | **5.073.324** | **100** | | |

Cálculo do agente: % = atividade / total da tipologia. A **maioria relativa é pecuária (48,8%)** e, somada às lavouras temporárias, os dois ramos reúnem 81,4% dos estabelecimentos. Três ressalvas sobre os ramos que o time citou:

- **Leite:** a classificação por atividade não tem grupo "leite". Pela tabela 6912, **1.176.295 estabelecimentos (23,2% do total) produziram leite de vaca**, sendo 955.160 familiares (24,5% dos familiares) [2019-ibge-sidra-leite-de-vaca-tipologia]. Só 634.480 (53,9%) venderam leite cru; os outros 46% podem consumir o leite em casa ou processá-lo na propriedade (o Censo não diz).
- **Sementes:** "produção de sementes e mudas certificadas" é um nicho (3.709 estabelecimentos, 0,07%). O grupo de "grãos" não existe separado; entra em lavouras temporárias (1,65 milhão, 32,6%).
- **Pecuária** mistura corte, leite e criação de pequenos animais. Não dá para separar mais com as tabelas usadas.

**Tamanho.** Pequeno é a regra: **37,3% dos estabelecimentos têm menos de 5 ha e 64,5% têm menos de 20 ha**, mas esses 64,5% ocupam só 5,2% da área. No extremo oposto, 16.865 estabelecimentos (0,3%) com 2.500 ha ou mais concentram 32,8% da área. Entre os familiares, 68,5% têm menos de 20 ha.

| Faixa de área | Estab. (total) | % total | Estab. familiares | % familiares | Estab. não familiares |
|---|---|---|---|---|---|
| Menos de 5 ha | 1.892.967 | 37,3 | 1.502.687 | 38,6 | 390.280 |
| 5 a menos de 20 ha | 1.381.376 | 27,2 | 1.168.644 | 30,0 | 212.732 |
| 20 a menos de 50 ha | 855.865 | 16,9 | 725.115 | 18,6 | 130.750 |
| 50 a menos de 100 ha | 394.157 | 7,8 | 300.708 | 7,7 | 93.449 |
| 100 a menos de 500 ha | 365.841 | 7,2 | 145.255 | 3,7 | 220.586 |
| 500 a menos de 2.500 ha | 89.216 | 1,8 | 554 | 0,0 | 88.662 |
| 2.500 ha e mais | 16.865 | 0,3 | 51 | 0,0 | 16.814 |
| Produtor sem área | 77.037 | 1,5 | 54.394 | 1,4 | 22.643 |

**Grande Região.** O Nordeste concentra a maior parte dos estabelecimentos (45,8% do total e 47,2% dos familiares).

| Região | Estab. totais | Estab. familiares | % familiar | Familiares com menos de 20 ha | Atividade mais comum entre familiares |
|---|---|---|---|---|---|
| Norte | 580.613 | 480.575 | 82,8 | 46,8% | Pecuária (40,0%) |
| Nordeste | 2.322.719 | 1.838.846 | 79,2 | 77,6% | Pecuária (46,4%) e lavoura temporária (38,1%) |
| Sudeste | 969.415 | 688.945 | 71,1 | 68,4% | Pecuária (51,7%) |
| Sul | 853.314 | 665.767 | 78,0 | 69,2% | Lavoura temporária (49,0%) |
| Centro-Oeste | 347.263 | 223.275 | 64,3 | 39,1% | Pecuária (80,6%) |

> Interpretação: o produtor "típico" do Brasil em 2017 é um **agricultor familiar, com menos de 20 ha, que cria animais ou planta lavoura temporária, e mais provavelmente no Nordeste**. O Sul se distingue pela lavoura temporária e o Centro-Oeste pela pecuária.

### 2. Quem acessa crédito (Censo 2017, ano agrícola 2016/17)

**784.538 estabelecimentos (15,5%) obtiveram financiamento; 4.288.786 (84,5%) não obtiveram** (cálculo do agente). Entre os familiares, 601.191 (15,4%) com e 3.296.217 (84,6%) sem. Entre os não familiares, 15,6%. Ou seja, **a taxa média quase não difere entre familiares e não familiares**. O que muda é a fonte: 44,9% dos familiares financiados usaram Pronaf (270.187), contra 27,7% dos não familiares financiados (50.735).

**Por Grande Região** (cálculo do agente, T6895/T6754):

| Região | Total: com financ. | Taxa total | Familiar: taxa | Familiar: taxa Pronaf | Familiares sem financiamento |
|---|---|---|---|---|---|
| Norte | 54.503 | 9,4% | 9,1% | 2,6% | 436.930 |
| Nordeste | 284.728 | 12,3% | 12,6% | 3,8% | 1.606.690 |
| Sudeste | 143.517 | 14,8% | 14,3% | 7,7% | 590.347 |
| Sul | 246.213 | 28,9% | 29,3% | 18,3% | 470.683 |
| Centro-Oeste | 55.577 | 16,0% | 14,2% | 5,5% | 191.567 |
| **Brasil** | **784.538** | **15,5%** | **15,4%** | **6,9%** | **3.296.217** |

A taxa dos familiares por região reproduz a de [2019-ibge-sidra-condicao-produtor-financiamento]. **O Sul tem 3,2 vezes a taxa do Norte (29,3% contra 9,1%), mas o maior contingente de familiares sem financiamento está no Nordeste (1,61 milhão).**

**Por atividade** (cálculo do agente):

| Atividade | Taxa total | Taxa familiar | Taxa não familiar |
|---|---|---|---|
| Sementes e mudas certificadas | 21,1% | 17,8% | 28,3% |
| Aquicultura | 17,3% | 16,1% | 17,8% |
| Lavouras temporárias | 16,4% | 15,5% | 20,2% |
| Pecuária e outros animais | 16,0% | 16,7% | 13,8% |
| Lavouras permanentes | 13,8% | 13,5% | 15,1% |
| Horticultura e floricultura | 13,0% | 13,0% | 13,1% |
| Florestas nativas | 8,0% | 7,9% | 8,7% |
| Florestas plantadas | 7,7% | 8,1% | 7,1% |
| Pesca | 5,6% | 5,4% | 6,7% |

Os dois ramos majoritários (pecuária e lavoura temporária) têm taxas parecidas (15% a 17% entre familiares). Os ramos com menos acesso são os de menor porte econômico ou menos tradicionais para o crédito: floresta nativa, floresta plantada e pesca (5% a 8%).

**Por faixa de área** (cálculo do agente). Aqui há um gradiente claro:

| Faixa de área | Taxa total | Taxa familiar | Taxa Pronaf (familiar) |
|---|---|---|---|
| Menos de 5 ha | 9,8% | 10,2% | 3,1% |
| 5 a menos de 20 ha | 16,9% | 17,7% | 8,9% |
| 20 a menos de 50 ha | 20,2% | 21,2% | 11,4% |
| 50 a menos de 100 ha | 20,6% | 20,3% | 9,4% |
| 100 a menos de 500 ha | 21,4% | 16,5% | 5,5% |
| 500 a menos de 2.500 ha | 26,2% | 8,7% (48 de 554) | |
| 2.500 ha e mais | 29,9% | | |
| Produtor sem área | 6,1% | 5,9% | 1,5% |

Quem tem menos de 5 ha (37% dos estabelecimentos) e quem não tem área têm as menores taxas de financiamento; a taxa sobe até 20 a 100 ha. Somando os dois grupos, **1,89 milhão de estabelecimentos com menos de 5 ha e 77 mil sem área acessam crédito em 10% ou menos dos casos.** Para a lavoura temporária familiar, o contraste é maior: 8,5% (menos de 5 ha) contra 27,7% (20 a menos de 50 ha) e 29,2% (50 a menos de 100 ha) (`censo-agro-2017-taxa-financiamento-atividade-x-area-brasil.csv`).

> Interpretação: porte da terra pesa mais no acesso do que o ramo de atividade. Regularização fundiária (condição do produtor) também pesa: produtor sem área 5,9% e ocupante 9,0% entre os familiares, contra 16,2% dos proprietários [2019-ibge-sidra-condicao-produtor-financiamento].

### 3. Por que não obtêm: o que o Censo mostra

**LACUNA: o Censo Agropecuário 2017 não tem tabela com o motivo da não obtenção de financiamento.** O que encontrei no lugar:

1. No catálogo de agregados do IBGE, as quatro tabelas de motivo (828, 1119, 1887 e 3622) são todas do **Censo 2006**; para 2017 há só as tabelas de quem obteve (6895 e 6896).
2. As notas técnicas de 2017 descrevem a pergunta como obtenção, origem dos recursos e finalidade, sem motivo de não obtenção [2019-ibge-censo-agro-2017-resultados-definitivos].
3. Não busquei microdados nem outras pesquisas nesta frente. **LACUNA:** uma fonte primária mais recente de motivos (pesquisa de campo ou outra base) ainda precisa ser levantada.

Por isso os motivos abaixo são de **2006**, 11 anos mais velhos que o Censo 2017 e anteriores à exigência de CAR para crédito (2018) e ao fim da DAP. São o melhor retrato oficial disponível, mas não podem ser lidos como a situação atual.

**Distribuição dos motivos, agricultura familiar, Brasil, 2006** (T1119; % entre os 3.584.982 familiares sem financiamento, cálculo do agente) e mapeamento para a taxonomia (AGENTS.md, seção 7):

| Motivo (IBGE 2006) | Estab. | % dos sem financ. | % de todos os familiares | id da taxonomia |
|---|---|---|---|---|
| Não precisou | 1.795.807 | 50,1 | 41,1 | fora da taxonomia (sem demanda) |
| Medo de contrair dívidas | 783.596 | 21,9 | 17,9 | sem id exato; próximo de `endividamento` (proposta de novo id: `aversao-a-divida`) |
| Outro motivo | 462.606 | 12,9 | 10,6 | não mapeável (pode incluir documentação, fundiário, distância etc.) |
| Burocracia | 301.039 | 8,4 | 6,9 | `burocracia` |
| Falta de pagamento do empréstimo anterior | 116.814 | 3,3 | 2,7 | `endividamento` e `historico-credito` |
| Falta de garantia pessoal | 68.921 | 1,9 | 1,6 | `garantias` |
| Não sabe como conseguir | 56.199 | 1,6 | 1,3 | `educacao-financeira` |
| **Total sem financiamento** | **3.584.982** | **100** | **82,1** | |

Fonte: [2006-ibge-sidra-motivos-nao-obtencao-financiamento]. Para todos os produtores (T828) o padrão é o mesmo: 51,9% "não precisou", 20,7% medo de dívidas, 12,7% outro, 8,4% burocracia, 3,1% inadimplência, 1,8% garantia, 1,5% não sabe como (`censo-agro-2017-comp2006-motivos-atividade.csv`, linha Total).

**Por Grande Região** (agricultura familiar, 2006, % dos sem financiamento, cálculo do agente). Esta tabela é o centro da análise regional:

| Motivo | Norte | Nordeste | Sudeste | Sul | Centro-Oeste |
|---|---|---|---|---|---|
| Não precisou | 45,1 | 40,4 | 63,7 | 71,5 | 53,4 |
| Medo de contrair dívidas | 17,0 | 26,8 | 19,3 | 12,8 | 15,1 |
| Outro motivo | 13,7 | 16,4 | 7,0 | 6,5 | 12,6 |
| Burocracia | 14,2 | 8,2 | 6,3 | 5,9 | 12,4 |
| Falta de pagamento do empréstimo anterior | 3,1 | 4,3 | 1,8 | 1,3 | 3,1 |
| Falta de garantia pessoal | 2,9 | 2,2 | 0,9 | 1,4 | 2,3 |
| Não sabe como conseguir | 4,0 | 1,6 | 0,9 | 0,6 | 1,1 |
| Taxa de sem financiamento em 2006 | 91,2% | 86,5% | 85,3% | 62,5% | 86,9% |

**Por tamanho (todos os produtores, 2006, T828/T829).** O peso de "não precisou" cresce com a área e o do medo de dívidas e da falta de garantia cai:

| Faixa | Sem financ. | Não precisou | Medo de dívidas | Burocracia | Falta de garantia |
|---|---|---|---|---|---|
| Menos de 5 ha | 87,7% | 47,9% | 25,0% | 7,1% | 2,6% |
| 5 a menos de 20 ha | 76,8% | 54,3% | 19,5% | 8,1% | 1,3% |
| 20 a menos de 50 ha | 76,8% | 52,9% | 17,7% | 9,9% | 1,2% |
| 50 a menos de 100 ha | 81,2% | 53,8% | 16,3% | 11,2% | 1,0% |
| 100 a menos de 500 ha | 83,4% | 60,6% | 13,4% | 10,1% | 0,9% |
| 500 a menos de 2.500 ha | 82,2% | 70,3% | 8,1% | 7,9% | 0,7% |
| 2.500 ha e mais | 82,9% | 74,9% | 5,3% | 6,7% | 0,4% |
| Produtor sem área | 89,6% | 45,2% | 24,1% | 7,7% | 3,6% |

**Por atividade (todos os produtores, 2006).** "Não precisou" vai de 37,6% na pesca e 40,7% em florestas nativas a 65,2% na aquicultura. Falta de garantia e não saber como conseguir pesam mais na pesca (6,1% e 6,2%) e em florestas nativas (3,5% e 3,8%) do que na média (1,8% e 1,5%). Entre familiares com lavoura temporária, o medo de dívidas chega a 23,9% (`censo-agro-2017-comp2006-motivos-af-atividade.csv`).

### 4. "Não precisou" x "precisou e não conseguiu" (demanda reprimida)

A fonte permite separar, com limites: o IBGE registra "não precisou" como categoria própria. Cálculo do agente, 2006, agricultura familiar, Brasil (T1119/T1109):

| Grupo | Estabelecimentos | % dos sem financ. | % de todos os familiares |
|---|---|---|---|
| Sem financiamento | 3.584.982 | 100 | 82,1 |
| Disseram "não precisou" | 1.795.807 | 50,1 | 41,1 |
| Qualquer outro motivo (demanda declarada ou latente) | 1.789.175 | 49,9 | 41,0 |
| dos quais: barreira declarada (garantia, não sabe como, burocracia, inadimplência anterior) | 542.973 | 15,1 | 12,4 |
| dos quais: medo de contrair dívidas | 783.596 | 21,9 | 17,9 |
| dos quais: outro motivo | 462.606 | 12,9 | 10,6 |

Em 2006, portanto, **cerca de metade dos familiares sem crédito dizia não precisar, e metade apontava algum motivo**. Mas o bloco "motivo" não é todo "tentou e foi negado":

- **Barreira declarada** (15,1% dos sem financiamento; 12,4% de todos os familiares) é a demanda reprimida mais clara: garantia, burocracia, desconhecimento e inadimplência anterior.
- **Medo de contrair dívidas** (21,9%) é autoexclusão: a pessoa pode ter demanda, mas desiste antes de pedir. Pode refletir experiências ruins, juros altos, risco climático ou falta de informação. O Censo não diz.
- "Outro motivo" (12,9%) é opaco.

A parcela de "não precisou" também é heterogênea por região: **71,5% no Sul, mas 40,4% no Nordeste e 45,1% no Norte.** Nas regiões de menor acesso (Norte e Nordeste), a maioria dos que não têm crédito aponta algum motivo.

**Estimativa para 2017 (ESTIMATIVA, ilustrativa).** O Censo 2017 não separa quem precisou. Se a proporção de 2006 se mantivesse (premissa forte, não testada), aplicada aos 3.296.217 familiares sem financiamento em 2017 [cálculo do agente: familiares totais - familiares com financiamento, T6754 e T6895]:

| Cenário (percentual de 2006 aplicado) | Estimativa de familiares |
|---|---|
| A. Qualquer motivo exceto "não precisou" (49,9%) | cerca de 1,65 milhão |
| B. Barreira declarada + medo de dívidas (37,0%) | cerca de 1,22 milhão |
| C. Só barreira declarada (15,1%) | cerca de 0,50 milhão |

**ESTIMATIVA:** (familiares 2017 - familiares com financiamento 2017) x percentual de 2006 entre os sem financiamento (`censo-agro-2017-estimativa-demanda-reprimida.csv`, também por região). Serve só para dar ordem de grandeza: de meio milhão a 1,6 milhão de estabelecimentos familiares. Não deve ser citada como dado do Censo.

### 5. 2006 e 2017: o acesso piorou?

Para todos os produtores (comparação mais segura), a taxa de financiamento caiu de 17,8% em 2006 (919.116 de 5.175.636) para 15,5% em 2017. Por região, o Sul caiu de 36,5% para 28,9%, o Centro-Oeste subiu de 13,9% para 16,0% e as demais ficaram quase iguais (cálculo do agente; ver `censo-agro-2017-comp2006-nao-precisou-vs-barreira.csv` e `censo-agro-2017-taxa-financiamento-atividade.csv`). Para familiares, as classificações de 2006 e 2017 são diferentes, então não comparo.

## Cruzamentos

- **Atividade x tipologia x região** (T6754) com **financiamento** (T6895): taxas por atividade, área e região.
- **Financiamento 2017** (T6895) com **motivos 2006** (T828, T1119, T1887): só por categoria comparável (Brasil, região, faixa de área e atividade), nunca por estabelecimento. É uma leitura de contexto, não um nexo causal.
- **Condição do produtor** (taxas já em [2019-ibge-sidra-condicao-produtor-financiamento]) como pano de fundo da barreira `regularizacao-fundiaria`.
- **Leite** (T6912) à parte, sem cruzar com financiamento.
- **Brasil e regiões x Mato Grosso**, com os números do colega fahgundin [2017-ibge-censo-agropecuario] [2006-ibge-censo-agropecuario] e a análise `pesquisa/analises/panorama-credito-rural-mt.md` (ver abaixo).

### Brasil e regiões x Mato Grosso

**Conferência.** Meus números nacionais reproduzem os de MT para o Brasil: taxa de financiamento total 15,5% e Pronaf em 6,9% dos familiares [2017-ibge-censo-agropecuario]; nos motivos de 2006, entre os que não disseram "não precisou", burocracia 17,4%, medo de dívidas 42,9%, outro motivo 26,3%, inadimplência 6,5%, garantia 3,8% e não sabe como 3,0% [2006-ibge-censo-agropecuario] (cálculo do agente a partir da T828, linha Total do Brasil). Duas extrações independentes batem.

**2017: acesso.** MT tem 17,1% de estabelecimentos com financiamento (familiares 15,9%, não familiares 19,6%), acima do Brasil (15,5%; 15,4%; 15,6%) e do Centro-Oeste (16,0%), mas atrás do Sul (28,9%). O Pronaf alcança 5,7% dos familiares de MT, abaixo do Brasil (6,9%), quase igual ao Centro-Oeste (5,5%) e muito abaixo do Sul (18,3%). O gradiente por tamanho é mais íngreme em MT (6,1% até 10 ha, 34,1% com 1.000 ha ou mais) do que no Brasil (a faixa "menos de 5 ha" tem 9,8% e "500 ha e mais" fica entre 26% e 30% nas minhas faixas, que não coincidem com as de MT).

**2006: motivos entre quem não disse "não precisou"** (cálculo do agente, todos os produtores; MT de [2006-ibge-censo-agropecuario]):

| Motivo | MT | Brasil | Norte | Nordeste | Sudeste | Sul | Centro-Oeste |
|---|---|---|---|---|---|---|---|
| Burocracia | **33,8** | 17,4 | 26,0 | 14,1 | 18,6 | 21,4 | 26,9 |
| Medo de contrair dívidas | 22,8 | 42,9 | 30,7 | 44,3 | 51,4 | 43,8 | 31,9 |
| Outro motivo | 30,0 | 26,3 | 25,7 | 27,9 | 20,3 | 23,5 | 28,2 |
| Inadimplência anterior | 6,6 | 6,5 | 5,7 | 7,3 | 4,9 | 4,6 | 6,4 |
| Falta de garantia pessoal | 4,7 | 3,8 | 5,2 | 3,7 | 2,4 | 4,7 | 4,6 |
| Não sabe como conseguir | 2,2 | 3,0 | 6,8 | 2,7 | 2,3 | 2,0 | 2,1 |
| Não precisou (% dos sem financ.) | 50 | 51,9 | 46,1 | 41,0 | 66,0 | 72,2 | 58,3 |

> Interpretação: MT tem a burocracia mais alta e o medo de dívidas mais baixo de todas as regiões do quadro, e o perfil é próximo do Norte e do Centro-Oeste (burocracia de 26% a 27%). Isso sugere que o padrão "processo antes de medo" é das fronteiras agrícolas do Norte e Centro-Oeste, enquanto o Nordeste e o Sudeste têm perfil de aversão à dívida. É hipótese; os números de MT vêm do colega e os das regiões são meus, com o mesmo universo (todos os produtores, T828), e todos são de 2006.

**Implicação para a escolha de território:** para MT, as soluções de simplificação de processo têm respaldo nos dois níveis (MT e Norte/Centro-Oeste); para o Nordeste (1,6 milhão de familiares sem financiamento), o medo de dívida pede educação financeira. As faixas de área de MT (até 10 ha etc.) e as minhas (menos de 5 ha etc.) são diferentes e não devem ser comparadas linha a linha.

## Implicações para a solução

**Barreiras da taxonomia ordenadas pelo peso medido** (agricultura familiar, Brasil, 2006, % dos familiares sem financiamento; só o que o Censo mede):

| Ordem | id | Peso medido (% dos sem financ.) | Onde pesa mais | Comentário |
|---|---|---|---|---|
| 1 | `burocracia` | 8,4% (301 mil estab.) | Norte 14,2%, Centro-Oeste 12,4% | maior barreira "declarada" |
| 2 | `endividamento` / `historico-credito` | 3,3% (117 mil) | Nordeste 4,3% | mede só quem ficou inadimplente antes; score e nome negativado não são separados |
| 3 | `garantias` | 1,9% (69 mil) | Norte 2,9%, Nordeste 2,2%, Centro-Oeste 2,3% | pesa mais em quem tem menos de 5 ha ou não tem área (2,6% a 3,6% de todos os produtores) |
| 4 | `educacao-financeira` | 1,6% (56 mil) | Norte 4,0% | no Norte é a segunda barreira em peso entre as quatro declaradas |

Fora da taxonomia: **"medo de contrair dívidas" (21,9%) é a maior causa isolada entre os que apontam um motivo.** Não existe id para ela; proponho avaliar `aversao-a-divida` (ver Comentários). Também não medidos pelo Censo: `regularizacao-fundiaria`, `documentacao`, `distancia-bancaria`, `risco-climatico`, `desenho-produto`, `custo-juros`, `discriminacao`, `informalidade`, `aversao-risco-banco` e `comercializacao`. Eles podem estar dentro de "outro motivo" (12,9%) ou de "burocracia" (que no Censo agrega exigências, prazos e documentos). Para `regularizacao-fundiaria`, só há a evidência indireta das taxas por condição do produtor.

> Interpretação: as barreiras que o time mais discute (documentação, garantia, CAR e título) aparecem pequenas no Censo 2006 como motivo principal declarado (garantia 1,9%). Isso pode ser real, pode refletir a época (2006, antes do CAR obrigatório) ou pode ser efeito do desenho da pergunta: com **um só motivo por estabelecimento**, "burocracia" e "outro motivo" provavelmente absorvem exigências de documentação e fundiárias. Não se deve concluir que garantia é irrelevante.

> Interpretação: para o desenho da solução, os dados indicam três públicos diferentes. (1) **O Sul e quem já "não precisa"**: pouco a ganhar com acesso novo, a maioria dos sem crédito diz não precisar. (2) **O Norte e o Nordeste**: menos acesso (9% a 13% de taxa), mais motivos declarados, burocracia no Norte e medo de dívidas no Nordeste. É onde está a maior demanda possível, e o Nordeste sozinho tem 1,6 milhão de familiares sem financiamento. (3) **Quem tem menos de 5 ha ou não tem área**: 1,9 milhão de estabelecimentos com acesso de 10% ou menos, que se agrava por garantias e medo de dívidas.

> Interpretação: como o medo de dívidas e a falta de informação somam mais que garantia e burocracia, soluções de **educação financeira, crédito de baixo valor e de aprendizagem e acompanhamento (assistência técnica)** atacam o maior bloco de barreiras comportamentais; soluções de **simplificação de processo** atacam o maior bloco de barreiras declaradas (burocracia). Hipótese a validar em entrevistas, não conclusão.

Para validar nas próximas etapas: (a) um motivo mais recente que 2006; (b) a taxa de recusa de pedidos (quem pediu e foi negado), que o Censo não dá; (c) o recorte de leite e grãos com financiamento.

## Limitações

- **Motivos são de 2006.** O Censo 2017 não os traz. Qualquer leitura para hoje exige suposição de estabilidade (ver Estimativa). Depois de 2006 vieram a exigência de CAR para crédito (2018) [2019-ibge-sidra-condicao-produtor-financiamento] e o fim da DAP [2025-cmn-voto-35-fim-dap].
- **Um motivo por estabelecimento**, autodeclarado. "Não precisou" não prova ausência de demanda, e "falta de garantia pessoal" não diferencia garantia real de aval. A formulação exata das opções de 2006 não foi consultada no questionário.
- **Comparabilidade da agricultura familiar:** 2006 (Lei 11.326, algoritmo antigo) e 2017 (Decreto 9.064/2017 e algoritmo atualizado) são diferentes. O IBGE recalculou 2006 em publicações próprias [2019-ibge-censo-agro-2017-resultados-definitivos]; as tabelas de motivo não foram recalculadas. Usei também os cortes de todos os produtores para checar.
- **"Obteve financiamento"** em 2017 não inclui refinanciamentos e não distingue quem pediu e foi negado de quem não pediu [2019-ibge-sidra-condicao-produtor-financiamento]. A unidade é o estabelecimento, não a pessoa. Período de referência: 01/10/2016 a 30/09/2017.
- **Atividade** é a de maior valor de produção. Não existe recorte de leite nem de grãos nas tabelas de financiamento (**LACUNA**).
- **Taxas por faixa de área** com poucos estabelecimentos (familiares com 500 ha ou mais) são instáveis; algumas células vêm omitidas por sigilo e ficam em branco.
- **Valores (R$) do crédito** não são tratados aqui; ver análise do SICOR/BCB do outro subagente.
- Esta análise é nacional e regional; Mato Grosso, com recorte por município, está em `pesquisa/analises/panorama-credito-rural-mt.md` (fahgundin). Também não cobre sexo, raça ou cooperativismo.

## Comentários

- (gui-magalhaes/claude-code, 2026-11-27): sugiro ao time avaliar a inclusão do id `aversao-a-divida` (ou `medo-de-divida`) na taxonomia da seção 7 do AGENTS.md, já que "medo de contrair dívidas" é o maior motivo isolado entre os que apontam algum motivo no Censo 2006 e não tem id. Não alterei o AGENTS.md.
- (gui-magalhaes/claude-code, 2026-11-27): a ficha [2019-ibge-censo-agro-2017-resultados-definitivos] pode receber uma linha dizendo que as notas técnicas (seção "Financiamentos, empréstimos e garantia de preços") não trazem o motivo da não obtenção. Não editei a ficha porque o autor é outro.
- (gui-magalhaes/claude-code, 2026-11-27): a ficha [2006-ibge-censo-agropecuario] (fahgundin) cita o CAR como de 2012 e diz que a classificação de agricultura familiar difere da de 2017; confere com o que achei. Os percentuais de motivo "entre os que precisaram" (Brasil 17,4% burocracia, 42,9% medo de dívidas) reproduzem o que calculei da T828 por outra via. Há também recortes por Grande Região e por atividade em `pesquisa/dados/censo-agro-2017-comp2006-motivos-*.csv` que podem servir de comparação para MT.
- (cuasare/claude-code, 2026-11-27): pelo Manual do Recenseador de 2006, falta de documentação deveria ser marcada em "burocracia", e falta de terra ou máquinas em "falta de garantia pessoal", não em "outro motivo" [2006-ibge-censo-agro-questionario-manual]. Detalhes em `outro-motivo-censo-2006.md`.
