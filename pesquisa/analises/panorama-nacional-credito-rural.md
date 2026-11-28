---
titulo: "Panorama nacional do crédito rural e do Pronaf: contratos, valores e distribuição por região, finalidade e porte (safras 2022/23 a 2025/26)"
tipo: analise
autor: gui-magalhaes
agente: claude-code
criado: 2026-11-27
atualizado: 2026-11-28
status: rascunho
confianca: media
fontes: [2026-bcb-sicor-mdcr-brasil-uf, 2026-bcb-sicor-mt, 2026-bcb-sicor-microdados-pronaf-ufs, 2026-agenciagov-plano-safra-af-resultados-4-anos, 2025-agenciagov-plano-safra-af-2025-26-r-89-bilhoes, 2024-agenciagov-plano-safra-af-2024-25-r-76-bilhoes, 2024-agenciagov-pronaf-2023-24-crescimento, 2025-agenciagov-balanco-pronaf-2024-25, 2026-mda-plano-safra-af-2026-27, 2022-mapa-cartilha-plano-safra-2022-23, 2025-mapa-apresentacao-plano-safra-2025-26, 2026-mapa-boletim-credito-rural-empresarial-2025-26, 2015-sober-burigo-pronaf-cpf-sobreposicao, 2019-ibge-sidra-estabelecimentos-tipologia-atividade-area, 2019-ibge-sidra-condicao-produtor-financiamento, 2019-ibge-censo-agro-2017-agricultura-familiar, 2019-ibge-sidra-leite-de-vaca-tipologia, 2026-mda-relatorio-gestao-2025]
tags: [pronaf, pronamp, credito-rural, sicor, plano-safra, aversao-risco-banco, desenho-produto]
---

## Pergunta

Antes de desenhar uma solução: **quantos contratos de crédito rural existem, que valor eles movimentam e quanto disso é Pronaf?** Como esse volume se distribui por finalidade, atividade, Grande Região e UF? Qual o ticket médio de quem está no Pronaf e fora dele? O que foi contratado cobre o que o Plano Safra anunciou? E quantos agricultores familiares diferentes o Pronaf alcança, diante dos cerca de 3,9 milhões de estabelecimentos familiares do Censo 2017?

## Método

- **Fonte principal:** Matriz de Dados do Crédito Rural (MDCR/SICOR), Banco Central, via API Olinda [2026-bcb-sicor-mdcr-brasil-uf]. Mesmo recurso e mesma lógica de [2026-bcb-sicor-mt], agora para o Brasil inteiro, agregado por **safra (julho a junho)**. Dados, tratamento e conferências em `pesquisa/dados/sicor-README.md`; todas as tabelas geradas estão em `pesquisa/dados/sicor-resumo.md`.
- **Safras:** 2022/23, 2023/24, 2024/25 e 2025/26 completas. A **2026/27 é parcial** (julho a outubro de 2026) e aparece com `*`, sem comparação direta com as demais.
- **Grupos:** Pronaf = programa 0001; Pronamp = 0050; "Sem programa" = 0999 (crédito de médios e grandes produtores fora de programas, a maior parte do valor); "Outros" = Inovagro, Moderfrota, Funcafé, PCA etc. "Contratos" é a soma das quantidades por finalidade; valores em R$ nominais.
- **Plano Safra:** valores anunciados vêm das fichas do MDA e do MAPA; os contratados, do SICOR. Não são a mesma medida (programação x contratação).
- **CPR** (cédula de produto rural, R$ 205 bi na safra 2025/26 segundo o MAPA [2026-mapa-boletim-credito-rural-empresarial-2025-26]) **não** está nos totais abaixo (ver Limitações).
- Cálculos do agente são indicados como tal; inferências ficam em `> Interpretação:`.

## Achados

### 1. Quantos contratos e que valor: o Pronaf é quase 85% dos contratos e 20% do valor

Brasil, safras completas (SICOR, `pesquisa/dados/sicor-uf-programa-safra.csv`):

| Safra | Contratos totais (mil) | Valor total (R$ bi) | Pronaf: contratos (mil) | Pronaf: valor (R$ bi) | Pronamp: contratos (mil) | Pronamp: valor (R$ bi) | Pronaf % dos contratos | Pronaf % do valor |
|---|---|---|---|---|---|---|---|---|
| 2022/23 | 1.995 | 360,7 | 1.449 | 53,4 | 208 | 49,5 | 72,6% | 14,8% |
| 2023/24 | 2.386 | 422,0 | 1.839 | 62,6 | 190 | 50,5 | 77,1% | 14,8% |
| 2024/25 | 2.328 | 383,5 | 1.834 | 65,5 | 218 | 58,3 | 78,8% | 17,1% |
| 2025/26 | 2.562 | 353,7 | 2.175 | 70,5 | 208 | 62,8 | 84,9% | 19,9% |
| 2026/27* (jul a out/2026) | 872 | 113,3 | 757 | 31,0 | 69 | 23,0 | 86,9% | 27,4% |

O restante do valor está em "sem programa" (R$ 232,9 bi em 2022/23; R$ 192,0 bi em 2025/26, 54% do total) e em "outros programas" (R$ 24,9 bi a R$ 37,6 bi por safra).

- **O Pronaf cresceu e o resto encolheu.** Entre 2022/23 e 2025/26, os contratos do Pronaf subiram 50% (1,45 para 2,17 milhões) e o valor, 32% (R$ 53,4 bi para R$ 70,5 bi). Já o crédito que não é Pronaf teve pico em 2023/24 (R$ 359 bi) e caiu para R$ 283 bi em 2025/26 (cálculo do agente: total menos Pronaf).
- **Conferência com o MDA:** o MDA fala em 1,3 milhão de operações e R$ 49,9 bi em 2022/23 e mais de 2 milhões e R$ 64,5 bi em 2025/26 até maio [2026-agenciagov-plano-safra-af-resultados-4-anos]; as variações (+52% e +29%) são próximas das calculadas aqui (+50% e +32%). Os níveis do SICOR são cerca de 7% a 12% maiores nas duas pontas, em parte porque o MDA corta a safra de 2025/26 em maio.
- **Conferência com o MAPA (2025/26):** o boletim do MAPA para a agricultura empresarial sem Pronaf e sem CPR soma 372.860 contratos e R$ 272,0 bi; o SICOR extraído agora dá 387.611 contratos e R$ 283,6 bi para tudo o que não é Pronaf (+4%), diferença compatível com registros tardios [2026-mapa-boletim-credito-rural-empresarial-2025-26].

> Interpretação: o Pronaf é a política que chega ao maior número de contratos, mas o grosso do dinheiro do crédito rural registrado no SICOR (80% em 2025/26) está fora dele. Em 2025/26, o Pronaf é 85% dos contratos e 20% do valor.

### 2. Finalidade: no Pronaf o custeio encolheu e o investimento dobrou

Contratos (mil) e valor (R$ bi), Pronaf x demais:

| Safra | Grupo | Custeio: contratos | Custeio: valor | Investimento: contratos | Investimento: valor | Comercialização: valor | Industrialização: valor |
|---|---|---|---|---|---|---|---|
| 2022/23 | Pronaf | 603 | 33,3 | 846 | 18,7 | 0,0 | 1,4 |
| 2022/23 | Demais | 366 | 176,5 | 151 | 80,8 | 35,7 | 14,3 |
| 2025/26 | Pronaf | 515 | 32,0 | 1.659 | 36,7 | 0,0 | 1,7 |
| 2025/26 | Demais | 269 | 154,5 | 104 | 56,8 | 38,5 | 33,5 |

- Pronaf: o número de contratos de **custeio caiu 15%** (603 mil para 515 mil) e o valor nominal de custeio caiu 4% (R$ 33,3 bi para R$ 32,0 bi), enquanto os de **investimento dobraram** (846 mil para 1,66 milhão) e o valor quase dobrou (R$ 18,7 bi para R$ 36,7 bi). Em 2025/26, 76% dos contratos do Pronaf são de investimento (cálculo do agente).
- Fora do Pronaf, o custeio (R$ 154,5 bi) e a industrialização (R$ 33,5 bi) concentram o valor; a **comercialização** é praticamente inexistente no Pronaf (valor zero no SICOR) e relevante no restante (R$ 38,5 bi em 2025/26).
- Dentro do Pronaf, o grande motor é o **Microcrédito Produtivo Rural, Grupo B (MCR 10-13)**: 655 mil contratos em 2022/23 e **1,38 milhão em 2025/26 (63% dos contratos do Pronaf, mas 15% do valor)**, com ticket de R$ 7,6 mil. Sem o Grupo B, o Pronaf tem **794 mil contratos em 2022/23 e 796 mil em 2025/26: estagnado** (cálculo do agente, `sicor-resumo.md`, seção 7).

| Subprograma do Pronaf, 2025/26 | Contratos (mil) | Valor (R$ bi) | Ticket (R$ mil) |
|---|---|---|---|
| Custeio (MCR 10-4) | 447 | 30,8 | 68,9 |
| Mais Alimentos (investimento, MCR 10-5) | 197 | 20,4 | 103,5 |
| Microcrédito Grupo B (MCR 10-13) | 1.379 | 10,5 | 7,6 |
| Bioeconomia (MCR 10-16) | 33 | 2,8 | 83,4 |
| Reforma Agrária (MCR 10-3) | 79 | 2,1 | 26,2 |
| Industrialização agroindústria familiar (MCR 10-11) | 0,6 | 1,9 | 3.051,7 |
| Mulher (MCR 10-9) | 16 | 0,6 | 36,9 |
| Agroindústria, investimento (MCR 10-6) | 0,3 | 0,5 | 1.476,1 |
| Cotas-partes (MCR 10-12) | 0,04 | 0,5 | 13.325,4 |
| Semiárido, Agroflorestal, Agroecologia, Jovem (MCR 10-8, 10-7, 10-14, 10-10) | 24 | 0,4 | 15 a 51 |

> Interpretação: parte do valor do Pronaf não é de agricultor individual. Industrialização, agroindústria e cotas-partes somam cerca de R$ 2,9 bi em 2025/26 com apenas cerca de mil contratos (tickets de R$ 1,5 mi a R$ 13 mi), em geral cooperativas e agroindústrias. As linhas de inclusão (Mulher, Jovem, Agroecologia, Floresta) são marginais: 16 mil contratos de Pronaf Mulher em 2025/26 (0,7% dos contratos), o que é coerente com os R$ 521 milhões de Pronaf Mulher citados pelo MDA [2026-agenciagov-plano-safra-af-resultados-4-anos] (cuja soma com outras linhas para mulheres não foi reconstituída).

### 3. Atividade: o Pronaf tem mais pecuária em contratos; o crédito empresarial tem mais lavoura em valor

| Safra | Grupo | Agrícola: contratos (mil) | Agrícola: valor (R$ bi) | Pecuária: contratos (mil) | Pecuária: valor (R$ bi) |
|---|---|---|---|---|---|
| 2022/23 | Pronaf | 590 | 29,7 | 859 | 23,7 |
| 2022/23 | Demais | 331 | 228,7 | 216 | 78,6 |
| 2025/26 | Pronaf | 819 | 32,5 | 1.355 | 38,0 |
| 2025/26 | Demais | 217 | 193,0 | 170 | 90,3 |

(Atividade 1 = agrícola, 2 = pecuária, ver `sicor-README.md`.) Em 2025/26, **62% dos contratos do Pronaf e 54% do seu valor são de pecuária**; fora do Pronaf, a lavoura tem 68% do valor. Os tickets mostram a diferença de escala: R$ 28 mil (Pronaf pecuária), R$ 40 mil (Pronaf agrícola), R$ 530 mil (demais pecuária) e R$ 888 mil (demais agrícola).

### 3b. Produto: bovinos, soja, milho e café concentram o crédito; leite e hortaliças quase não aparecem

O recurso por produto do SICOR (`sicor-produto-uf-safra.csv`) cobre custeio, investimento e comercialização (sem industrialização); em 2025/26 soma R$ 318,5 bi e 2,56 milhões de contratos, que fecham com o total dos programas menos a industrialização. O Pronaf aparece com R$ 68,7 bi e 2,17 milhões de contratos nesse recorte.

| Produto | Pronaf 2022/23: contratos (mil) | Pronaf 2025/26: contratos (mil) | Pronaf 2025/26: valor (R$ bi) | % do valor do Pronaf | Ticket Pronaf (R$ mil) | Demais 2025/26: contratos (mil) | Demais 2025/26: valor (R$ bi) | % do valor dos demais | Ticket demais (R$ mil) |
|---|---|---|---|---|---|---|---|---|---|
| Bovinos | 481 | 537 | 25,45 | 37,0% | 47 | 130 | 59,93 | 24,0% | 461 |
| Soja | 106 | 66 | 4,46 | 6,5% | 68 | 59 | 49,91 | 20,0% | 846 |
| Milho | 96 | 67 | 3,50 | 5,1% | 52 | 31 | 20,81 | 8,3% | 673 |
| Café | 42 | 50 | 3,44 | 5,0% | 69 | 32 | 18,40 | 7,4% | 583 |
| Trigo | 46 | 13 | 0,73 | 1,1% | 54 | 4 | 2,09 | 0,8% | 469 |
| Arroz | 4 | 4 | 0,36 | 0,5% | 100 | 4 | 4,05 | 1,6% | 987 |
| Mandioca | 8 | 14 | 0,23 | 0,3% | 16 | 1 | 0,52 | 0,2% | 419 |
| Feijão | 6 | 2 | 0,09 | 0,1% | 59 | 1 | 0,91 | 0,4% | 783 |
| Suínos | 21 | 23 | 0,35 | 0,5% | 15 | 3 | 2,51 | 1,0% | 796 |
| Ovinos e caprinos | 65 | 60 | 0,77 | 1,1% | 13 | 0,5 | 0,09 | 0,0% | 189 (ovinos) |
| Hortaliças | 0,1 | 0,2 | 0,02 | 0,0% | 65 | 0,1 | 0,03 | 0,0% | 345 |
| Leite (produto próprio) | 0 | 0 | 0,00 | 0,0% | n/c | 0,2 | 1,99 | 0,8% | 9.389 |

- **Bovinos** são o produto mais financiado em contratos e em valor no Pronaf: 25% dos contratos e 37% do valor em 2025/26. O recurso por produto **não separa corte e leite**: o código "Leite" aparece só fora do Pronaf (212 contratos de cerca de R$ 9,4 milhões cada, em geral cooperativas e laticínios). Por isso **não é possível medir a parcela do Pronaf que vai para a cadeia do leite**, que envolve 955.160 estabelecimentos familiares (24,5% dos familiares) no Censo 2017 [2019-ibge-sidra-leite-de-vaca-tipologia] (**LACUNA**).
- **Soja, milho e trigo no Pronaf perderam contratos:** soja -38% (106 mil para 66 mil), milho -30% (96 mil para 67 mil) e trigo cerca de -70% (46 mil para 13 mil) entre 2022/23 e 2025/26 (cálculo do agente). O café, ao contrário, subiu de 42 mil para 50 mil contratos. A queda da soja, do milho e do trigo bate com a do custeio do Pronaf (item 2).
- **Hortaliças** (horticultura e floricultura têm 154.247 estabelecimentos no Censo 2017 [2019-ibge-sidra-estabelecimentos-tipologia-atividade-area]) aparecem com apenas 246 contratos do Pronaf e R$ 16 milhões em 2025/26. Há outros códigos de fruticultura (banana, 10,7 mil contratos; açaí, 9,1 mil; cacau, 8,6 mil), mas todos são pequenos.
- **Ticket por produto:** no Pronaf, de R$ 15 mil (suínos, ovinos, mandioca) a R$ 100 mil (arroz); nos demais, de R$ 419 mil (mandioca) a R$ 9,2 milhões (algodão), com soja a R$ 846 mil e café a R$ 583 mil.
- Itens de infraestrutura pesam em contratos: **residências rurais** (178 mil contratos de R$ 4 mil em média) e **cercas, currais e porteiras** (153 mil contratos na pecuária e 54 mil na agricultura, ticket de R$ 10 a 18 mil) estão entre os maiores números de contratos do Pronaf em 2025/26.

> Interpretação: o Pronaf financia sobretudo pecuária bovina e as grandes lavouras de grão (soja, milho, café), parecidas com o que o crédito empresarial financia. As cadeias típicas da agricultura familiar diversificada (hortaliças, mandioca, feijão, leite) têm muito menos contratos do que o tamanho do público sugere, e o desenho dos códigos (leite dentro de bovinos) impede medir o crédito por cadeia. Não é possível separar, nesses dados, se isso decorre de baixa demanda, de barreiras ou de finalidades enquadradas em outros códigos.


### 4. Grande Região e UF: o valor é do Sul e do Sudeste; os contratos do Pronaf, do Nordeste

Safra 2025/26 (SICOR; ticket em R$ mil):

| Região | Contratos totais (mil) | Valor total (R$ bi) | % do valor total | Pronaf: contratos (mil) | Pronaf: valor (R$ bi) | % dos contratos do Pronaf | % do valor do Pronaf | Ticket Pronaf | Ticket demais |
|---|---|---|---|---|---|---|---|---|---|
| Norte | 140 | 25,0 | 7,1% | 116 | 6,3 | 5,3% | 8,9% | 54 | 788 |
| Nordeste | 1.377 | 38,9 | 11,0% | 1.344 | 15,2 | 61,8% | 21,6% | 11 | 728 |
| Sudeste | 378 | 90,5 | 25,6% | 264 | 12,4 | 12,1% | 17,6% | 47 | 686 |
| Sul | 549 | 117,3 | 33,2% | 399 | 32,9 | 18,3% | 46,8% | 83 | 559 |
| Centro-Oeste | 118 | 82,0 | 23,2% | 51 | 3,6 | 2,4% | 5,1% | 71 | 1.181 |
| **Brasil** | **2.562** | **353,7** | 100% | **2.175** | **70,5** | 100% | 100% | 32 | 731 |

- **Concentração do valor total:** Sul e Sudeste ficam com **58,7% do valor** e 36,2% dos contratos; com o Centro-Oeste, 82%. **PR, MG, RS, MT e SP somam 60,2%; as 10 maiores UFs, 85,9%** (cálculo do agente).
- **Concentração do valor do Pronaf:** a Região Sul tem 46,8% do valor do Pronaf com 18,3% dos contratos; **RS, SC e PR somam 46,8%** e as 5 maiores UFs (RS, SC, PR, MG, BA), 63,7%. O **Nordeste tem 61,8% dos contratos do Pronaf e 21,6% do valor**: ticket de **R$ 11 mil**, contra R$ 83 mil no Sul.
- **Desconcentração em curso:** a fatia do Sul no valor do Pronaf caiu de 60,0% (2022/23) para 46,8% (2025/26) e a do Nordeste subiu de 12,1% para 21,6%, puxada pelo Microcrédito (no Nordeste, 89% dos contratos do Pronaf em 2025/26 são Grupo B, que respondem por 58% do valor da região).
- **Ticket fora do Pronaf:** do Sul (R$ 559 mil) ao Centro-Oeste (R$ 1,18 milhão). O ticket médio dos contratos que não são Pronaf (R$ 731 mil) é **22 vezes** o do Pronaf (R$ 32 mil) (cálculo do agente).

Tabela por UF, safra 2025/26 (valor e contratos; ordenada pelo valor total; `sicor-resumo.md`, seção 6):

| UF | Contratos totais (mil) | Valor total (R$ bi) | Contratos Pronaf (mil) | Valor Pronaf (R$ bi) | Pronaf % do valor |
|---|---|---|---|---|---|
| PR | 166 | 50,7 | 102 | 8,7 | 17,2% |
| MG | 277 | 47,2 | 207 | 7,6 | 16,0% |
| RS | 250 | 42,3 | 194 | 14,7 | 34,8% |
| MT | 37 | 40,1 | 17 | 1,6 | 4,0% |
| SP | 46 | 32,6 | 16 | 1,3 | 4,0% |
| GO | 49 | 26,6 | 21 | 1,4 | 5,2% |
| SC | 134 | 24,4 | 103 | 9,5 | 39,1% |
| BA | 354 | 15,5 | 343 | 4,4 | 28,2% |
| MS | 31 | 14,9 | 14 | 0,6 | 4,3% |
| ES | 49 | 9,6 | 37 | 3,3 | 33,8% |
| PA | 56 | 8,6 | 50 | 2,5 | 28,8% |
| TO | 19 | 7,6 | 12 | 0,6 | 7,7% |
| RO | 35 | 6,6 | 26 | 2,2 | 34,1% |
| MA | 160 | 6,4 | 154 | 1,9 | 29,7% |
| PI | 191 | 4,1 | 189 | 1,4 | 34,8% |
| PE | 164 | 3,7 | 160 | 1,9 | 50,8% |
| CE | 194 | 3,2 | 192 | 1,9 | 60,1% |
| SE | 53 | 1,8 | 50 | 1,0 | 57,5% |
| PB | 117 | 1,7 | 116 | 1,1 | 63,0% |
| AL | 63 | 1,5 | 62 | 0,9 | 58,7% |
| RJ | 6 | 1,0 | 4 | 0,3 | 27,9% |
| AC | 13 | 1,0 | 12 | 0,6 | 54,8% |
| RN | 80 | 1,0 | 79 | 0,7 | 72,9% |
| RR | 3 | 0,7 | 3 | 0,2 | 22,6% |
| DF | 0,4 | 0,5 | 0,2 | 0,0 | 1,3% |
| AM | 8 | 0,4 | 8 | 0,1 | 39,8% |
| AP | 5 | 0,1 | 5 | 0,1 | 77,5% |

(A série do Pronaf por UF ao longo dos anos e o teste da hipótese DAP para CAF estão em `pesquisa/analises/queda-pronaf-mt-vs-ufs.md`, de fahgundin, e não são refeitos aqui. Mato Grosso aparece apenas como linha da tabela.)

### 5. Ticket e porte do contrato: quase metade dos contratos do Pronaf é de até R$ 10 mil; fora do Pronaf, 13% dos contratos têm dois terços do valor

Distribuição por faixa de valor do contrato, safra 2025/26 (`sicor-faixa-programa-safra.csv`):

| Faixa de valor do contrato | Pronaf: % dos contratos | Pronaf: % do valor | Demais: % dos contratos | Demais: % do valor |
|---|---|---|---|---|
| Até R$ 10 mil | 46,0% | 5,9% | 0,9% | 0,0% |
| R$ 10 mil a R$ 20 mil | 24,7% | 11,4% | 1,9% | 0,0% |
| R$ 20 mil a R$ 50 mil | 11,1% | 12,1% | 7,8% | 0,4% |
| R$ 50 mil a R$ 100 mil | 10,4% | 23,7% | 13,8% | 1,5% |
| R$ 100 mil a R$ 300 mil | 7,7% | 40,3% | 33,8% | 8,9% |
| R$ 300 mil a R$ 1 milhão | 0,1% | 2,2% | 29,0% | 21,9% |
| R$ 1 milhão a R$ 5 milhões | 0,0% | 1,7% | 11,5% | 30,9% |
| Acima de R$ 5 milhões | 0,0% | 2,8% | 1,2% | 36,4% |

(Soma das faixas do arquivo; percentuais por grupo; faixas agrupadas pelo agente a partir das 13 originais.)

- **Pronaf:** 70,7% dos contratos são de até R$ 20 mil e carregam 17,4% do valor; 97,8% ficam abaixo de R$ 200 mil. Em 2022/23, os contratos de até R$ 10 mil eram 50,6% e a faixa de até R$ 20 mil, 58,6%.
- **Fora do Pronaf:** os **12,7% de contratos acima de R$ 1 milhão ficam com 67% do valor** e os **4.668 contratos acima de R$ 5 milhões (1,2%) ficam com 36% do valor** (R$ 103 bi em 2025/26). Só 10,6% dos contratos têm até R$ 50 mil.

> Interpretação: existem dois mercados paralelos de crédito rural: um de **massa e valor baixo** (Pronaf, 2,2 milhões de contratos) e outro de **poucos contratos grandes** (cerca de 390 mil contratos, dos quais poucos milhares concentram um terço do valor). Para o agricultor familiar de pequeno porte, o crédito privado e empresarial praticamente não existe como alternativa: só 0,9% dos contratos fora do Pronaf são de até R$ 10 mil.

### 6. Plano Safra anunciado x contratado

Pronaf (R$ bi):

| Safra | Anunciado para o Pronaf (fonte) | Contratado no SICOR | Contratado / anunciado |
|---|---|---|---|
| 2022/23 | 53,61 [2022-mapa-cartilha-plano-safra-2022-23] | 53,4 | 99,6% |
| 2023/24 | 71,6 [2024-agenciagov-pronaf-2023-24-crescimento] | 62,6 | 87,4% |
| 2024/25 | 76,0 [2024-agenciagov-plano-safra-af-2024-25-r-76-bilhoes] | 65,5 | 86,2% |
| 2025/26 | 78,2 [2025-agenciagov-plano-safra-af-2025-26-r-89-bilhoes] | 70,5 | 90,1% |
| 2026/27* | 85,2 [2026-mda-plano-safra-af-2026-27] | 31,0 (jul a out/2026) | parcial |

- Os R$ 89 bi (2025/26) e R$ 97,3 bi (2026/27) são o **total de políticas** (crédito, seguro, compras públicas, Ater); o comparável com o contratado é só o valor do Pronaf (R$ 78,2 bi e R$ 85,2 bi) [2025-agenciagov-plano-safra-af-2025-26-r-89-bilhoes, 2026-mda-plano-safra-af-2026-27].
- Em 2022/23, o valor de R$ 53,61 bi é o da cartilha de lançamento; a imprensa registrou um reforço de cerca de R$ 6,5 bi em agosto de 2022 (**não verificado em fonte oficial**), o que faria a execução cair para cerca de 89% do valor reforçado.
- O MDA mede um valor contratado menor: R$ 49,9 bi em 2022/23 e R$ 64,5 bi em 2025/26 até maio [2026-agenciagov-plano-safra-af-resultados-4-anos], contra R$ 53,4 bi e R$ 70,5 bi no SICOR (safra inteira).
- **Pronamp** (plano do MAPA): R$ 43,75 bi anunciados em 2022/23 [2022-mapa-cartilha-plano-safra-2022-23], contra R$ 49,5 bi contratados (113%); R$ 65,2 bi em 2024/25 e R$ 69,1 bi em 2025/26 [2025-mapa-apresentacao-plano-safra-2025-26], contra R$ 58,3 bi (89%) e R$ 62,8 bi (91%) contratados. Para 2023/24, a fonte do valor anunciado do Pronamp **não foi localizada** (**LACUNA**).
- O MAPA atribui a execução abaixo do programado "mais a uma restrição de demanda (custo do crédito) do que de oferta" [2026-mapa-boletim-credito-rural-empresarial-2025-26].

> Interpretação: o Pronaf contratou de 86% a 90% do anunciado nas três últimas safras completas, com valores nominais crescentes. O dinheiro anunciado, portanto, não é o gargalo: sobrou de R$ 7,7 bi a R$ 10,5 bi por safra (diferença entre anunciado e contratado em 2023/24 a 2025/26), enquanto 3,3 milhões de estabelecimentos familiares do Censo de 2017 não tinham financiamento (ver item 7).

### 7. Beneficiários únicos do Pronaf: o SICOR agregado só conta contratos

A MDCR conta **contratos**, não pessoas. Não encontramos número oficial de beneficiários únicos por safra; a referência mais próxima é uma fala do MDA: "quase 1 milhão e 700 mil agricultores familiares acessando as várias linhas do Pronaf" na safra 2024/25 [2025-agenciagov-balanco-pronaf-2024-25]. A mesma semana, outra matéria do governo fala em "mais de 1,7 milhão de contratos" para essa safra [2025-agenciagov-plano-safra-af-2025-26-r-89-bilhoes]; o SICOR dá 1,83 milhão de contratos, então **não está claro se o 1,7 milhão são pessoas ou contratos**.

O que a literatura mostra sobre a diferença: em 2013, 2.099.279 contratos do Pronaf correspondiam a 1.476.807 CPF, ou **1,42 contrato por CPF** (sobreposição de 82%) [2015-sober-burigo-pronaf-cpf-sobreposicao].

**ESTIMATIVA:** comparação com o universo do Censo 2017 (3.897.408 estabelecimentos familiares [2019-ibge-sidra-estabelecimentos-tipologia-atividade-area]):

| Cenário | Cálculo | Beneficiários (milhões) | % dos 3,9 milhões |
|---|---|---|---|
| Número do MDA, 2024/25 (se for de pessoas) | 1,7 / 3,897 | 1,7 | 43,6% |
| Contratos de 2024/25 divididos por 1,42 (sobreposição de 2013) | 1,834 / 1,42 | 1,29 | 33,1% |
| Contratos de 2025/26 divididos por 1,42 | 2,175 / 1,42 | 1,53 | 39,3% |
| Teto: um contrato por pessoa, 2025/26 | 2,175 / 3,897 | 2,17 | 55,8% |

- Faixa para os beneficiários do Pronaf em 2024/25: **de 1,3 a 1,7 milhão de pessoas, ou 33% a 44% dos estabelecimentos familiares de 2017**. Para 2025/26 (sem número oficial), de 1,5 a 2,2 milhões (39% a 56%), esta última cifra como teto.
- **Por que não são comparáveis diretamente (diferenças de conceito e de ano):** (a) o Censo 2017 conta estabelecimentos no ano agrícola 2016/17, e o SICOR conta contratos entre 2022 e 2026; (b) o Censo registrou apenas **270.187** estabelecimentos familiares com Pronaf (6,9% dos familiares) [2019-ibge-sidra-condicao-produtor-financiamento], número muito inferior aos 1,4 milhão de contratos de 2022/23: a diferença vem em parte do crescimento do programa (sobretudo o Microcrédito), em parte de a pergunta do Censo ser sobre estabelecimento, e **não foi reconciliada** (o SICOR de 2016/17 não foi extraído aqui: **LACUNA**); (c) a sobreposição de 1,42 é de 2013 e provavelmente é menor hoje, porque o Grupo B tende a ter um contrato por família; (d) o universo de familiares mudou desde 2017: o MDA tem mais de 3,8 milhões de cadastros no CAF [2026-mda-relatorio-gestao-2025], mas o CAF conta unidades familiares, e não estabelecimentos.

> Interpretação: nas estimativas de hoje, de 33% a 44% dos estabelecimentos familiares do Censo 2017 teriam sido alcançados pelo Pronaf em 2024/25 (até 56% em 2025/26, no teto de um contrato por pessoa). Em 2017, o Censo registrou 15,4% dos familiares com algum financiamento e 6,9% com Pronaf. Isso indica que o acesso cresceu muito, o que é plausível pelo Microcrédito, mas não está provado, e **a maioria dos estabelecimentos de 2017 ainda ficaria sem Pronaf em cada safra**. Faltam CPF distintos por safra (**LACUNA**; os microdados do BCB, [2026-bcb-sicor-microdados-pronaf-ufs], podem permitir a contagem, mas não verificamos se trazem identificador do tomador).

### 8. Distribuição por UF e por região do Pronaf frente ao número de familiares (Censo 2017)

**ESTIMATIVA** (contratos e valor do SICOR 2025/26 divididos pelo número de estabelecimentos familiares do Censo 2017 [2019-ibge-sidra-estabelecimentos-tipologia-atividade-area]; anos e conceitos diferentes):

| Região | Estabelecimentos familiares (2017) | Contratos do Pronaf por 100 familiares (2022/23 → 2025/26) | Valor do Pronaf por estabelecimento familiar, R$ (2022/23 → 2025/26) |
|---|---|---|---|
| Norte | 480.575 | 11,8 → 24,2 | 8.474 → 13.006 |
| Nordeste | 1.838.846 | 38,2 → 73,1 | 3.516 → 8.271 |
| Sudeste | 688.945 | 27,3 → 38,3 | 10.875 → 18.035 |
| Sul | 665.767 | 69,1 → 59,9 | 48.108 → 49.490 |
| Centro-Oeste | 223.275 | 18,8 → 23,0 | 14.877 → 16.204 |
| Brasil | 3.897.408 | 37,2 → 55,8 | 13.696 → 18.077 |

> Interpretação: o Sul, com 17% dos estabelecimentos familiares, recebe quase R$ 50 mil de Pronaf por estabelecimento em 2025/26, seis vezes o Nordeste (R$ 8,3 mil) e quase quatro vezes o Norte. O Nordeste teve a maior expansão de contratos (de 38 para 73 por 100 familiares), mas com valores baixos: o Norte e o Centro-Oeste têm a menor cobertura (23 a 24 contratos por 100 familiares). O Sul é a única região onde o número de contratos por 100 familiares **caiu** (69 para 60), o que coincide com a queda de contratos do Pronaf sem Grupo B (-10% em ano civil de 2023 a 2025, ver Cruzamentos).

## Cruzamentos

- **SICOR (BCB) x Plano Safra (MDA e MAPA):** anunciado x contratado (item 6) e conferência dos níveis de contratos e valor (item 1).
- **SICOR x Censo Agro 2017 (outro subagente):** o universo de 3.897.408 familiares e as taxas de financiamento de 2017 [2019-ibge-sidra-estabelecimentos-tipologia-atividade-area, 2019-ibge-sidra-condicao-produtor-financiamento] foram cruzados com contratos e valor do Pronaf por região (itens 7 e 8). Ver também `pesquisa/analises/panorama-nacional-perfil-produtor.md`, que mostra a taxa de acesso por região em 2017 (Sul 29%, Norte 9%): a distribuição do valor do Pronaf de hoje preserva essa ordem.
- **Brasil e regiões x Mato Grosso** (`pesquisa/analises/panorama-credito-rural-mt.md` e `pesquisa/analises/queda-pronaf-mt-vs-ufs.md`, de fahgundin; a série por UF e o teste DAP para CAF ficam com ele). Com os mesmos agregados do SICOR, por **ano civil de 2023 a 2025** (cálculo do agente, `sicor-uf-programa-ano.csv`):

| Recorte | Contratos do Pronaf 2023 → 2025 | Pronaf sem Grupo B | Custeio do Pronaf | Contratos fora do Pronaf | Valor fora do Pronaf |
|---|---|---|---|---|---|
| Brasil | +30% | -4% | -12% | -25% | -16% |
| Mato Grosso | -24% | -28% | -40% | -27% | -18% |
| Região Sul | -10% | -10% | -15% | n/c | n/c |
| Centro-Oeste sem MT | +32% | +22% | -27% | n/c | n/c |

> Interpretação: **MT é exceção no Pronaf, mas acompanha o país no restante.** A queda de MT no crédito fora do Pronaf (-27% dos contratos) é igual à do Brasil (-25%): esse movimento é nacional. A queda do Pronaf (-24%, contra +30% do Brasil) e do custeio do Pronaf (-40%, contra -12%) é muito maior em MT. Mas o custeio do Pronaf caiu em quase todo o país, e o Pronaf sem o Grupo B estagnou no Brasil (-4%), então "Pronaf em queda" não é só um fenômeno de MT: **o crescimento nacional do Pronaf foi em microcrédito**. Os números de MT conferem com os de [2026-bcb-sicor-mt] (18.011, 15.835 e 13.634 contratos do Pronaf em 2023, 2024 e 2025) e a diferença para os microdados de [2026-bcb-sicor-microdados-pronaf-ufs] é de nível (esses contam contrato distinto), não de tendência.
- **Beneficiários x contratos:** [2015-sober-burigo-pronaf-cpf-sobreposicao] dá a razão contratos por CPF; [2025-agenciagov-balanco-pronaf-2024-25] dá uma estimativa oficial de pessoas.

## Implicações para a solução

Onde o crédito **não chega** (leitura dos dados acima; hipóteses, não conclusões):

1. **Pequeno porte e valores baixos:** o crédito de massa é o Pronaf, e 71% dos seus contratos têm até R$ 20 mil. Fora dele, praticamente não há contrato pequeno (só 10,6% abaixo de R$ 50 mil). Uma solução que dependa de crédito privado para quem financia pouco encontra um mercado quase vazio.
2. **Custeio do Pronaf encolhendo e investimento crescendo:** o custeio, que financia a safra, caiu 15% em número de contratos entre 2022/23 e 2025/26; o crescimento do Pronaf está em investimento e microcrédito. Quem precisa de capital de giro de ciclo (lavoura e leite) tem menos acesso do que antes (barreira `desenho-produto`).
3. **Regiões:** o Norte e o Centro-Oeste têm a menor cobertura do Pronaf por estabelecimento familiar (cerca de 23 a 24 contratos por 100 familiares); o Nordeste, a maior em número de contratos, mas com o menor valor por estabelecimento (R$ 8,3 mil por ano) e 89% dos contratos em microcrédito. O Sul já tem alta cobertura de Pronaf, mas a quantidade de contratos por familiar caiu.
4. **Faixas:** quem precisa de R$ 20 mil a R$ 100 mil (investimento em máquinas, ordenha, irrigação) depende do Pronaf Mais Alimentos (ticket médio de R$ 103 mil), com apenas 197 mil contratos por safra para cerca de 3,9 milhões de estabelecimentos familiares.
5. **Atividade:** 62% dos contratos do Pronaf são de pecuária. A lavoura familiar (inclusive hortifrúti e permanentes) tem menos contratos que a pecuária no Pronaf; no restante, a lavoura domina o valor (68%).
6. **Alcance real:** o número de pessoas atendidas pelo Pronaf provavelmente fica entre 1,3 e 2,2 milhões, ou 33% a 56% do universo de 2017. Sem CPF por safra, **a meta de uma solução deveria ser medida em beneficiários únicos, não em contratos**.
7. **O dinheiro anunciado não é o gargalo:** o Pronaf deixou de contratar R$ 7,7 bi a R$ 10,5 bi por safra (2023/24 a 2025/26) em relação ao anunciado, e o MAPA atribui a execução menor à demanda (custo do crédito). O foco da solução fica mais em **acesso** (documentação, garantias, processo e confiança) do que em **oferta de recursos**.

## Limitações

- **Contratos não são pessoas.** Um agricultor pode ter vários contratos na safra (1,42 por CPF em 2013). Os valores por estabelecimento dos itens 7 e 8 misturam SICOR de 2022 a 2026 e Censo de 2017.
- **API do BCB:** instável, com dados que podem ser revistos; o resumo de março a outubro de 2026 (safra 2026/27 parcial) é incompleto e sujeito à sazonalidade (custeio concentrado no início da safra).
- **Contagem de contratos:** soma das quantidades por finalidade da API agregada. Os microdados do BCB, com contrato distinto, dão número menor (1,45 milhão para o Pronaf em 2025, contra 2,04 milhões na API) [2026-bcb-sicor-microdados-pronaf-ufs]; os números do MDA batem com a API. A causa da diferença não foi investigada (**LACUNA**). Os **tickets médios do Pronaf** (R$ 32 mil) dependem dessa escolha e seriam maiores com contratos distintos.
- **CPR:** o recurso usado não inclui as CPR (R$ 205 bi no boletim do MAPA para 2025/26). O total do SICOR daqui (R$ 353,7 bi) **não é** o total do boletim (R$ 477,2 bi com CPR). Não confirmamos na documentação oficial se as CPR são registradas no SICOR em outro recurso. Ver `sicor-README.md`.
- **Valores nominais:** a comparação entre safras não corrige a inflação; a queda do custeio do Pronaf em termos reais é maior do que a nominal citada.
- **Anunciado x contratado:** o valor anunciado é a programação (teto), e o de 2022/23 foi reforçado durante a safra, segundo a imprensa (não verificado).
- **Atividade e programa:** o dicionário de atividade (1 e 2) não consta da documentação aberta. Programas truncados em 20 caracteres; usamos o código.
- **Beneficiários únicos:** apenas estimativa (item 7).
- **Mato Grosso, Pronaf por UF ao longo do tempo e causas da queda** estão com fahgundin.
