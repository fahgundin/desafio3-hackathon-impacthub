---
titulo: As iniciativas já executadas chegam onde o crédito não chega? — municípios de MT
tipo: analise
autor: fahgundin
agente: claude-code (subagente)
criado: 2026-11-27
atualizado: 2026-11-27
status: revisao
confianca: media
fontes: [2017-ibge-censo-agropecuario, 2026-mda-transparencia-caf-planilhas, 2024-fnde-pnae-dados-agricultura-familiar, 2026-ibge-api-localidades-regioes, 2025-conab-paa-mt, 2026-seaf-mt-fundaaf-mt-produtivo, 2026-empaer-mt-ater, 2026-bcb-sicor-mt, 2026-bcb-sicor-microdados-pronaf-ufs]
tags: [mato-grosso, iniciativas, municipios, caf, pnae, assistencia-tecnica, comercializacao, documentacao, territorio]
---

## Pergunta
As políticas que já existem em MT chegam aos municípios onde a agricultura familiar mais fica sem crédito, como a Baixada Cuiabana, o Pantanal e o Araguaia? Ou se concentram onde o acesso já é maior, como no norte?

## Método
- **Exclusão:** fatia dos estabelecimentos de agricultura familiar (AF) que obtiveram financiamento, por município, no Censo Agro 2017 [2017-ibge-censo-agropecuario].
- **Iniciativas com dado aberto por município** (código IBGE, sem casamento por nome):
  - **CAF e DAP**, documentação para o Pronaf, em fev/2025 e out/2026, incluindo a caracterização (assentados, povos tradicionais), gênero e CAF de pessoa jurídica [2026-mda-transparencia-caf-planilhas];
  - **PNAE**, compras da AF pelas prefeituras e pela rede estadual, em 2021 e 2022 [2024-fnde-pnae-dados-agricultura-familiar];
  - **ATER**, orientação técnica recebida pelos estabelecimentos de AF, no Censo 2017 [2017-ibge-censo-agropecuario].
- **Recorte territorial** sobre as regiões imediatas do IBGE [2026-ibge-api-localidades-regioes]: Baixada Cuiabana/Pantanal (Cuiabá e Cáceres), Araguaia (Confresa–Vila Rica, Água Boa e Barra do Garças), Norte (intermediária de Sinop) e Demais.
- **Base:** 141 municípios. Quartis e correlações usam os 127 com 100 ou mais estabelecimentos de AF.
- **Cálculo:** `scripts/cruzar_iniciativas_municipios_mt.py`. Dados em `pesquisa/dados/iniciativas/` e `pesquisa/dados/tratados/iniciativas_x_exclusao_municipios_mt.csv`.
- **Coberturas do CAF** = cadastros ÷ estabelecimentos de AF de 2017. São **ESTIMATIVA**, porque o denominador é de outro ano.
- **Correlação não é causa.** Os números abaixo mostram coincidência territorial, não efeito das políticas.

## Achados

### 1. As iniciativas chegam menos onde o crédito já não chega
Medianas por quartil de acesso ao crédito da AF em 2017:

| Quartil de acesso | Acesso ao crédito AF | ATER (qualquer) | ATER pública | CAF+DAP fev/25 | CAF out/26 | PNAE % AF 2022 | % de assentados no CAF |
|---|---|---|---|---|---|---|---|
| Q1 (menor acesso) | 6,4% | **6,8%** | 3,2% | **22,9%** | **42,0%** | **16,1%** | 43,6% |
| Q2 | 12,5% | 11,5% | 3,6% | 29,6% | 52,9% | 43,7% | 43,9% |
| Q3 | 17,7% | 13,0% | 6,5% | 35,7% | 61,9% | 27,9% | 59,7% |
| Q4 (maior acesso) | 25,0% | **16,3%** | 4,3% | **40,9%** | **61,9%** | 27,8% | 64,4% |

- Nos municípios com menos crédito também há **menos assistência técnica** (6,8% contra 16,3%) e **menos documentação**: a cobertura do CAF fica em 42%, contra 62%.
- Correlação com o acesso ao crédito (n = 127, Spearman):
  - ATER: 0,38;
  - cobertura do CAF em out/2026: 0,39;
  - CAF+DAP em fev/2025: 0,34;
  - ATER pública: 0,17;
  - PNAE: 0,14;
  - CAF de pessoa jurídica: 0,05.
> Interpretação: documentação e assistência técnica andam juntas com o crédito. A ATER **pública** quase não varia entre os quartis (3% a 6,5%): é escassa em todo o estado, não só onde há exclusão. Ou seja, quem tem ATER no Q4 a recebe sobretudo de fontes não públicas, como cooperativas, integradoras ou o próprio produtor (ver `mapa-orgaos-mt-credito-rural.md`).

### 2. O CAF de MT é sobretudo de assentados, e o agricultor "comum" ficou de fora
- Em out/2026, **58% dos 47.588 CAFs de pessoa física de MT são de assentados do PNRA** (27.518). No Brasil, a proporção é de cerca de 11% (440.919 de cerca de 4,02 mi) [2026-mda-transparencia-caf-planilhas].
- Os "demais agricultores", que não são assentados nem de povos tradicionais, somam **cerca de 17,1 mil CAFs**. Isso equivale a cerca de **24%** dos estabelecimentos de AF que não são de assentados no Censo 2017. **ESTIMATIVA grosseira:** o denominador desconta só os 11.248 concessionários ou assentados sem título definitivo, porque os assentados já titulados aparecem como proprietários no Censo.
- Nos municípios de maior acesso (Q4), a fatia de assentados no CAF é maior: 64%, contra 44% no Q1. No Araguaia chega a 72%.
> Interpretação: este achado combina com o **salto do CAF em lote em mai/2025** (de 22,4 mil para 45,4 mil em MT) e com a **retomada do Pronaf em 2026 puxada pela linha Reforma Agrária** [2026-bcb-sicor-microdados-pronaf-ufs, 2026-bcb-sicor-mt]. A hipótese é que a documentação tenha chegado aos assentados por uma via institucional (Incra), enquanto o agricultor familiar sem vínculo com a reforma agrária, que precisa procurar sozinho uma entidade emissora, continua sem CAF. **A confirmar com o MDA e o Incra.**

### 3. Recorte regional: cada região tem um gargalo diferente
Médias ponderadas pelo número de estabelecimentos de AF:

| Recorte | Municípios | Estab. AF | Acesso crédito AF 2017 | ATER pública | CAF out/26 | % de assentados no CAF | PNAE % AF 2022 (mediana) | Municípios com PNAE ≥30% |
|---|---|---|---|---|---|---|---|---|
| Baixada Cuiabana/Pantanal | 19 | 14.439 | **9,9%** | 4,6% | **51,0%** (a menor) | 46% | **16,6%** | 41% |
| Araguaia | 30 | 13.236 | 14,7% | **2,2%** (a menor) | 68,6% (a maior) | **72%** | **5,9%** | **11%** |
| Norte | 42 | 31.453 | 19,1% | 3,5% | 58,6% | 58% | 43,8% | 71% |
| Demais | 50 | 22.507 | 16,0% | 7,3% | 56,5% | 55% | 37,4% | 55% |

- **Baixada Cuiabana/Pantanal:** tem o pior acesso ao crédito e a **menor cobertura de CAF** do estado. Aqui o gargalo é documental.
- **Araguaia:** tem a maior cobertura de CAF, puxada pelos assentados, mas a **menor ATER pública (2,2%)** e o **PNAE mais fraco**: só 3 dos 27 municípios com dado atingem 30%. O documento chegou, mas a assistência técnica e o mercado não.
- **Norte:** tem o maior acesso ao crédito e o **PNAE mais forte**, com 71% dos municípios em 30% ou mais.

### 4. PNAE: a compra pública garantida fica abaixo da lei nos territórios excluídos
- **Prefeituras de MT, 2022:** 67 de 134 ficaram abaixo dos 30% legais. Em 2021, foram 112 de 136 [2024-fnde-pnae-dados-agricultura-familiar].
- **Rede estadual (SEDUC-MT):** **0% de compra da AF em 2021 e 12,6% em 2022**. Faltaram cerca de R$ 5,5 mi para chegar a 30% em 2022 (**ESTIMATIVA**).
- **Faixas de quartil:** no Q1 de acesso ao crédito, a mediana de compra da AF no PNAE é de **16%**. Nos demais quartis, fica entre 28% e 44%.
- **Escala:** o mercado faltante é pequeno em reais (cerca de R$ 1,5 mi nas prefeituras em 2022, mais cerca de R$ 5,5 mi na rede estadual). Mas é um **contrato com comprador público garantido**, justamente o tipo de lastro proposto em `solucoes-por-motivo-mt.md`, eixo 2.
- **PAA:** não há dado municipal disponível (LACUNA). No total de MT, foram cerca de R$ 80 mi em 2023–2025 para 215 organizações [2025-conab-paa-mt].

### 5. Organização coletiva é rara e não acompanha o crédito
- Só **208 organizações** (associações e cooperativas) têm CAF de pessoa jurídica em MT. Em muitos municípios, nenhuma.
- A correlação com o acesso ao crédito é praticamente nula (ρ = 0,05).
> Interpretação: soluções que dependem de organização coletiva (aval solidário, PAA via associações, FIDC via cooperativas, ver `boas-praticas-estaduais-credito-af.md`) teriam que **construir a organização primeiro** nos territórios excluídos. Isso é especialmente verdade no Araguaia (1,6 CAF de pessoa jurídica por mil estabelecimentos de AF).

### 6. Municípios "esquecidos"
Critério: estão no quartil de menor acesso ao crédito **e** abaixo da mediana estadual em pelo menos 3 de 4 indicadores (ATER pública, cobertura do CAF, CAF de pessoa jurídica por mil, PNAE % AF). Em ordem de número de estabelecimentos de AF:

| Município | Recorte | Estab. AF | Acesso crédito AF | ATER pública | CAF out/26 | PNAE % AF 2022 |
|---|---|---|---|---|---|---|
| Santo Antônio de Leverger | Baixada/Pantanal | 1.465 | 8,5% | 3,2% | 28,1% | 16,1% |
| Rosário Oeste | Baixada/Pantanal | 1.042 | 8,2% | 0,6% | 45,8% | 0,0% |
| Santa Terezinha | Araguaia | 656 | 4,7% | 3,2% | 13,4% | 0,0% |
| Porto Alegre do Norte | Araguaia | 635 | 3,1% | 0,8% | 20,5% | 5,9% |
| Barão de Melgaço | Baixada/Pantanal | 629 | 3,7% | 8,6% | 26,4% | 8,5% |
| Novo São Joaquim | Araguaia | 602 | 9,0% | 2,2% | 27,1% | 0,0% |
| Canabrava do Norte | Araguaia | 578 | 8,3% | 0,7% | 55,4% | 0,0% |
| Barra do Garças | Araguaia | 439 | 7,3% | 2,3% | 44,2% | 22,9% |
| Curvelândia | Baixada/Pantanal | 393 | 2,8% | 1,0% | 23,9% | 8,4% |
| Guiratinga | Demais | 348 | 8,6% | 3,5% | 34,5% | 43,6% |
| Torixoréu | Araguaia | 249 | 1,6% | 4,4% | 14,1% | 14,2% |
| Rio Branco | Baixada/Pantanal | 202 | 6,9% | 1,0% | 50,5% | 5,7% |
| São José do Xingu | Araguaia | 191 | 5,2% | 3,1% | 100,0%* | 0,0% |
| Alto Garças | Demais | 106 | 2,8% | 0,0% | 10,4% | 37,4% |
| Luciara | Araguaia | 103 | 3,9% | 1,9% | 33,0% | – |

\* A cobertura de 100% é coincidência numérica: 191 CAFs para 191 estabelecimentos de AF em 2017.

Ressalvas:
- **Denise** (0,2% de acesso, 0% de ATER, 0% de PNAE) também entra pelo critério. O dado de crédito de 2017 é suspeito (ver `panorama-credito-rural-mt.md`), então ficou fora da tabela até ser verificado.
- **Nossa Senhora do Livramento** e **Poconé** têm acesso muito baixo, mas não entram no critério porque estão acima da mediana em algum indicador. Continuam prioritários pelo volume: 1.129 e 1.684 estabelecimentos de AF.
  - Livramento: 3,3% de acesso, CAF de 56%, PNAE de 17%.
  - Poconé: 6,4% de acesso, ATER pública de 1,2%, PNAE de 39%.

## Cruzamentos
- **Com a síntese** (`sintese-motivos-mt.md`):
  - O padrão territorial confirma que **onde falta crédito também faltam técnico, documento e mercado**. É a cadeia de barreiras descrita na síntese, agora vista no mapa.
  - Cada território tem um elo mais fraco: **documento** na Baixada; **ATER e mercado** no Araguaia.
- **Com a queda do Pronaf** (`queda-pronaf-mt-vs-ufs.md`): o CAF de MT cresceu sobretudo via assentados (58%). Isso é coerente com a queda do Pronaf ter atingido mais o agricultor familiar sem vínculo com a reforma agrária, mas não prova essa relação.
- **Com o SICOR municipal** (subagente A): quando `municipios_mt_sicor_vs_censo.csv` estiver pronto, o script anexa as colunas automaticamente. A pergunta seguinte é se os "esquecidos" de 2017 continuam sem Pronaf em 2025–2026.

## Implicações para a solução
Ligação com `solucoes-por-motivo-mt.md`:
1. **Mutirão de CAF e navegador (eixo 1):** a prioridade é o **agricultor não assentado**, já que só cerca de 24% deles têm CAF (ESTIMATIVA), e o território da **Baixada Cuiabana/Pantanal**, que tem a menor cobertura (51%). A via usada com os assentados (lote institucional) não alcança esse público. É preciso busca ativa.
2. **Contrato de venda como lastro (eixo 2):** o **PNAE abaixo de 30%** é um mercado já previsto em lei e não usado.
   - Onde está o espaço: na rede estadual (cerca de R$ 5,5 mi por ano) e nas prefeituras do Araguaia e do Q1.
   - Proposta: ligar a **chamada pública do PNAE** a uma **proposta de crédito** (custeio para cumprir o contrato).
3. **ATER e agentes comunitários (eixo 3):** o **Araguaia** é o caso mais claro. Tem documento (CAF de 69%), mas tem a menor ATER pública (2,2%). Projetos e agentes de crédito teriam efeito imediato ali.
4. **Organização coletiva:** com só 208 CAFs de pessoa jurídica no estado, qualquer modelo de aval coletivo, PAA ou cooperativa nos territórios excluídos precisa incluir a **formação de associações**.
5. **Território piloto:** a lista de "esquecidos" sugere pilotos em **Santo Antônio de Leverger e Barão de Melgaço** (Baixada/Pantanal) e em **Porto Alegre do Norte e Santa Terezinha** (Araguaia).

## Limitações
- **LACUNA:** faltam dados municipais de PAA (API do MDS fora do ar), FUNDAAF 2026 (sem lista publicada encontrada), termos de cooperação da Empaer e assentamentos do Incra (só PDFs por projeto). Pedido sugerido via LAI: SEAF-MT, Empaer e MDS (SisPAA).
- A ATER é de 2017; o PNAE vai até 2022 (preliminar); o CAF é de 2025–2026. **As datas não se alinham.**
- A cobertura do CAF usa o denominador de 2017 (**ESTIMATIVA**). A aba de gênero conta pessoas, não cadastros.
- Os recortes territoriais são do time, construídos sobre as regiões imediatas do IBGE.
- Correlação não implica causa. Os municípios de maior acesso podem ter mais iniciativas por terem mais organização e renda, e não o contrário.
