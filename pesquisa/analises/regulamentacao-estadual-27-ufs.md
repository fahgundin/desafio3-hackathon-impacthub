---
titulo: Regulamentação estadual das 27 UFs cruzada com acesso ao crédito, CAF, Pronaf e motivos
tipo: analise
autor: fahgundin
agente: claude-code
criado: 2026-11-28
atualizado: 2026-11-28
status: rascunho
confianca: baixa
fontes: [2017-ibge-censo-agropecuario, 2006-ibge-censo-agropecuario, 2026-bcb-sicor-microdados-pronaf-ufs, 2026-mda-transparencia-caf-planilhas, 2025-cpi-onde-estamos-car-relatorio-estados, 2025-cpi-onde-estamos-sumario-executivo, 2026-cmn-resolucao-5503-impedimentos-socioambientais, 2021-pa-lei-9312-fgppib, 2026-pe-legislacao-agricultura-familiar, 2026-sc-legislacao-agricultura-familiar, 2026-am-legislacao-credito-agricultura-familiar, 2026-to-legislacao-credito-agricultura-familiar, 2026-es-legislacao-agricultura-familiar, 2026-governo-es-caf-incaper-plano-credito-rural, 2026-df-fdr-emater-seagri-credito-rural, 2026-ac-legislacao-credito-agricultura-familiar, 2026-rr-legislacao-credito-agricultura-familiar, 2026-sp-legislacao-agricultura-familiar, 2024-mt-lei-12386-fundaaf, 2024-pr-lei-22136-fundo-de-aval-rural]
tags: [estados, regulacao, garantias, regularizacao-fundiaria, assistencia-tecnica, custo-juros, documentacao, burocracia, mato-grosso]
---

## Pergunta
Que normas e instrumentos **estaduais** abrem ou travam o crédito da agricultura familiar em cada UF? O conjunto de regras de um estado tem relação com o acesso ao crédito, a cobertura do CAF e a evolução do Pronaf?

## Método
- **Levantamento:** 6 subagentes por região, em 28/11/2026, cobriram 11 dimensões por UF: terras, CAR/PRA, ATER, lei de política da AF, fundo de garantia, subvenção de juros, crédito estadual, agroindústria e SIE/SISBI, nota fiscal, compras públicas e licenciamento. Cada UF tem uma análise própria (`regulamentacao-estadual-<uf>.md`) e uma ficha de fonte agrupada. A matriz codificada está em `pesquisa/dados/regulamentacao/regulamentacao_estados.csv`.
- **Status usados:** `sim`, `parcial`, `sim_inativo` (está na lei, mas sem operação comprovada), `nao` (só quando uma fonte afirma que não existe) e `nao_encontrado`. **"Não encontrado" não quer dizer "não existe".**
- **Cruzamento:** `scripts/cruzar_regulamentacao_ufs.py` junta a matriz com quatro bases. Saída em `pesquisa/dados/tratados/regulamentacao_x_indicadores_ufs.csv`.
  - Censo 2017: % de estabelecimentos da AF que obtiveram financiamento e % que recebem ATER (`scripts/coletar_censo_ufs.py`) [2017-ibge-censo-agropecuario].
  - Censo 2006: motivos da não obtenção, só AF, como % de quem não obteve e precisava [2006-ibge-censo-agropecuario].
  - SICOR: contratos Pronaf de 2021 e 2025 [2026-bcb-sicor-microdados-pronaf-ufs].
  - MDA: CAF ativos em out/2026 ÷ estabelecimentos da AF de 2017 [2026-mda-transparencia-caf-planilhas].
- **Estatística:** medianas entre UFs com e sem cada instrumento e correlação de Spearman (ρ). Com n = 27, isso é **descritivo**. Não há controle de região nem inferência causal.
- **Ordem no tempo:** o Censo 2017 é anterior a boa parte das normas (muitas são de 2023–2026). Por isso, a comparação com o Censo mede, no máximo, se estados que já davam mais crédito também regulam mais.

## Achados

### 1. Quantos estados têm cada instrumento

| Instrumento | sim | parcial | só na lei (`sim_inativo`) | não encontrado |
|---|---|---|---|---|
| Titulação estadual recente | 16 | 8 | 0 | 3 |
| PRA regulamentado | 22 | 1 | 0 | 3 (+1 `nao`: PB, em minuta) |
| Análise automatizada do CAR | 7 | 3 | 0 | 17 |
| Lei estadual de ATER | 6 | 3 | 0 | 18 |
| Lei de política da AF | 4 | 5 | 1 | 17 |
| **Fundo de aval ou garantia** | **0** | 2 (PA, PE) | **7** (GO, MT, PR, RS, SE, SP, TO) | 18 |
| Subvenção estadual de juros | 4 (CE, PR, RS, SC) | 0 | 2 (BA, RO) | 21 |
| Crédito estadual próprio | 13 | 7 | 1 | 6 |
| SIE aderido ao SISBI | 10 | 2 | 0 | 15 |
| Lei de agroindústria familiar | 12 | 3 | 0 | 12 |
| Nota fiscal gratuita | 3 | 5 | 0 | 19 |
| Compras públicas da AF | 14 | 1 | 1 | 11 |
| Licenciamento simplificado | 3 | 5 | 0 | 19 |

### 2. Indicadores por UF (ordenados pela taxa de financiamento de 2017)

| UF | Instrumentos (sim/parcial, de 13) | % AF financiada 2017 | % AF com ATER 2017 | CAF 2026 ÷ estab. AF | Contratos Pronaf 2025 por mil estab. AF | Contratos 2021→2025 | Burocracia, 2006 |
|---|---|---|---|---|---|---|---|
| SC | 9 | 31,4% | 54,2% | 57% | 685 | +7,8% | 22,1% |
| RS | 9 | 30,8% | 50,2% | 70% | 660 | −1,7% | 20,3% |
| PR | 10 | 26,1% | 43,8% | 49% | 436 | −6,1% | 20,8% |
| RO | 6 | 20,2% | 17,4% | 84% | 291 | −8,3% | 22,3% |
| RN | 5 | 18,3% | 14,0% | 248% | 824 | +25,2% | 20,2% |
| PB | 1 | 16,9% | 16,8% | 160% | 526 | +18,1% | 8,7% |
| **MT** | **8** | **15,9%** | **12,5%** | **58%** | **159** | **−34,2%** | **33,4%** |
| MG | 9 | 15,6% | 22,7% | 61% | 304 | +14,0% | 16,0% |
| PI | 5 | 14,2% | 2,8% | 146% | 433 | +17,6% | 12,1% |
| MS | 4 | 13,6% | 21,8% | 68% | 231 | +93,6% | 23,5% |
| SP | 8 | 13,4% | 34,7% | 30% | 114 | +8,8% | 22,4% |
| TO | 4 | 13,2% | 10,9% | 83% | 148 | +149,1% | 19,7% |
| ES | 8 | 13,1% | 21,2% | 70% | 366 | +69,3% | 17,5% |
| GO | 8 | 13,1% | 15,7% | 45% | 173 | +9,5% | 19,6% |
| CE | 5 | 12,8% | 10,8% | 145% | 364 | +60,1% | 11,9% |
| BA | 9 | 12,4% | 6,7% | 126% | 338 | +26,0% | 13,7% |
| AL | 3 | 12,3% | 5,1% | 112% | 428 | +10,8% | 12,7% |
| PE | 8 | 11,5% | 6,0% | 144% | 411 | +29,4% | 13,0% |
| SE | 3 | 11,4% | 8,0% | 93% | 416 | +30,8% | 15,4% |
| DF | 5 | 11,2% | 77,0% | 166% | 63 | +174,6% | 24,4% |
| AC | 3 | 9,7% | 10,7% | 110% | 300 | +195,7% | 21,3% |
| MA | 8 | 9,0% | 2,9% | 188% | 436 | +21,1% | 20,2% |
| RR | 4 | 7,3% | 10,6% | 112% | 164 | +75,0% | 40,0% |
| PA | 7 | 6,1% | 4,7% | 99% | 170 | +174,1% | 27,8% |
| RJ | 5 | 6,0% | 21,1% | 32% | 84 | +0,3% | 21,5% |
| AM | 3 | 5,4% | 10,7% | 103% | 84 | +955,0% | 26,2% |
| AP | 2 | 5,2% | 14,1% | 331% | 495 | +401,3% | 46,0% |

Notas da tabela:
- "Instrumentos" conta as 13 colunas de status com valor `sim` ou `parcial`. Como `nao_encontrado` é frequente, a contagem também mede **quanto foi achado** em cada UF.
- A cobertura do CAF passa de 100% em várias UFs porque o CAF conta unidades familiares, e o Censo conta estabelecimentos. Ela não significa cobertura plena.
- AM, AP e AC partem de bases muito pequenas em 2021, o que infla as variações.

### 3. Correlações (Spearman, n = 27)

| Par | ρ |
|---|---|
| Nº de instrumentos × % AF financiada 2017 | 0,50 |
| Idem, **sem o Sul** (n = 24) | 0,28 |
| % AF com ATER × % AF financiada 2017 | 0,49 |
| Idem, sem o Sul e o DF (n = 23) | 0,41 |
| Nº de instrumentos × variação de contratos 2021→2025 | −0,61 |
| Cobertura do CAF × variação de contratos 2021→2025 | 0,52 |
| Instrumentos do núcleo de crédito (titulação, aval, juros, crédito estadual) × % financiada | 0,32 |

### 4. Comparação de medianas (UFs com o instrumento × sem)

| Instrumento | % AF financiada (com / sem) | Contratos 2025 por mil (com / sem) | Contratos 2021→2025 (com / sem) |
|---|---|---|---|
| Subvenção de juros (4 UFs) | 28,5% / 12,4% | 548 / 300 | +3,0% / +26,0% |
| Lei de ATER (9 UFs) | 12,8% / 13,1% | 433 / 202 | +21,1% / +50,0% |
| Análise automatizada do CAR (10 UFs) | 13,5% / 12,3% | 268 / 364 | +11,4% / +29,4% |
| Crédito estadual (20 UFs) | 13,1% / 11,4% | 321 / 416 | +21,6% / +30,8% |

## Cruzamentos

1. **Garantia: nenhum estado tem fundo de aval da AF comprovadamente operando.**
   - Sete UFs têm o fundo na lei e sem operação comprovada: GO, MT (FUNDAAF), PR, RS, SE, SP (FEAP §4º) e TO [2024-mt-lei-12386-fundaaf, 2024-pr-lei-22136-fundo-de-aval-rural, 2026-sp-legislacao-agricultura-familiar].
   - Os dois parciais têm recorte estreito. Em PE, o fundo cobre só cooperativas e associações [2026-pe-legislacao-agricultura-familiar]. No PA, o FGPPIB vale só para bioeconomia, só no Banpará e cobra comissão do tomador [2021-pa-lei-9312-fgppib].
   - Ao mesmo tempo, "falta de garantia" era motivo pequeno em 2006 (de 2% a 15% de quem precisava).
   > Interpretação: o fundo de aval estadual é a lacuna mais comum do país, mas a garantia não é o motivo declarado dominante. É mais provável que ela trave **depois** que o agricultor chega ao banco, e o Censo não registra recusas.
2. **Subvenção de juros acompanha mais acesso, mas não mais expansão.**
   - As quatro UFs com subvenção ativa (CE, PR, RS, SC) têm mediana de 28,5% de AF financiada, contra 12,4% nas demais.
   - Os contratos dessas UFs cresceram só +3,0% de 2021 a 2025, contra +26,0% nas outras.
   > Interpretação: confirma `boas-praticas-estaduais-credito-af.md`. A subvenção beneficia quem já contrata (o Sul) e não traz quem está fora.
3. **Ter mais regras não explica o acesso; ter ATER explica um pouco mais.**
   - Com o Sul, a correlação entre nº de instrumentos e acesso é 0,50. Sem o Sul, cai para 0,28.
   - A da ATER resiste melhor: 0,41 sem o Sul e o DF.
   - Exemplos que contrariam a regra: o MA tem 8 instrumentos e 9,0% de AF financiada; a PB tem 1 e 16,9%.
   > Interpretação: a norma no papel importa menos que alguém na ponta para executá-la. Isso é coerente com o achado de que os modelos que escalam têm um agente humano.
4. **O gargalo muda de lugar conforme a região.**
   - **Norte e Nordeste:** o CAF cobre de 83% (TO) a 331% (AP) dos estabelecimentos da AF, mas o Pronaf chega a 84–170 contratos por mil no AM, PA, RR e TO. O que trava vem depois do CAF: terra, CAR e projeto.
   - **Sul, Sudeste e Centro-Oeste:** a cobertura do CAF é baixa (SP 30%, RJ 32%, GO 45%, PR 49%, MT 58%). Nesses estados, **o próprio CAF é gargalo**.
   - A cobertura do CAF acompanha a expansão recente do Pronaf (ρ = 0,52).
5. **CAR/PRA: a exigência de 2028 encontra os estados em pontos muito diferentes.**
   - Validação do CAR: ES 65%, SP 42%, PR 40%, MT 21%, MS 16%, CE 16%, PA 11%, MG 3,3%, RJ 1,9% [2025-cpi-onde-estamos-sumario-executivo, 2025-cpi-onde-estamos-car-relatorio-estados].
   - PRA sem regulamento ou em minuta: PB, AL e SE.
   - A verificação de desmatamento para imóveis de até 4 módulos fiscais começa em 03/01/2028 [2026-cmn-resolucao-5503-impedimentos-socioambientais].
   > Interpretação: os estados com CAR pouco validado (MG, RJ, PA) ou PRA atrasado (PB, AL, SE) são os mais expostos a uma nova onda de exclusão a partir de 2028.
6. **MT: tem normas acima da mediana, mas o pior resultado.**
   - MT tem 8 instrumentos: FUNDAAF, Desenvolve Rural, SUSAF, licenciamento simplificado (Lei 13.349/2026) e compras da AF (Lei 10.638/2017).
   - Mesmo assim, tem a maior queda de contratos do país (−34,2%) e a 3ª maior taxa de "burocracia" em 2006 (33,4%), atrás só do AP (46,0%) e de RR (40,0%).
   > Interpretação: em MT o problema é de execução e de cadeia de documentos, não de falta de lei. O aval do FUNDAAF está previsto e não opera.
7. **Modelos estaduais que podem ser transferidos (todos sem avaliação de impacto):**
   - **SC, Financia Agro:** empréstimo direto do estado pelo FDR, juro zero se pago em dia, só avalista pessoal, projeto da Epagri [2026-sc-legislacao-agricultura-familiar].
   - **AM, balcão único no Idam:** CAF, CAR, cartão do produtor e projeto no mesmo lugar, com financiamento da Afeam [2026-am-legislacao-credito-agricultura-familiar].
   - **TO, Ruraltins + Agência de Fomento + Basa:** busca ativa das famílias; os contratos subiram 149% em 2021–2025 [2026-to-legislacao-credito-agricultura-familiar].
   - **ES, "o estado faz o documento":** o Idaf apoia o CAR de imóveis de até 4 módulos fiscais e o Incaper emitiu cerca de 61% dos CAF de 2025. O ES tem 65% do CAR validado e +69% em contratos [2026-es-legislacao-agricultura-familiar, 2026-governo-es-caf-incaper-plano-credito-rural].
   - **DF, Emater como correspondente bancário** [2026-df-fdr-emater-seagri-credito-rural].
8. **Atalhos legais têm risco jurídico.** Três tentativas de destravar o crédito por dispensa ou convalidação foram barradas ou contestadas na Justiça [2026-ac-legislacao-credito-agricultura-familiar, 2026-rr-legislacao-credito-agricultura-familiar, 2026-to-legislacao-credito-agricultura-familiar]:
   - AC: dispositivos da Portaria IMAC 211/2024 suspensos.
   - RR: títulos do Iteraima na faixa de fronteira suspensos.
   - TO: Lei 3.525/2019 questionada no STF.

## Implicações para a solução
1. **Executar, não legislar.** A solução deve operar sobre normas que já existem (fundos de aval parados, crédito estadual, compras da AF). A proposta é um "operador" que ligue ATER, banco e fundo, em vez de propor lei nova.
2. **Fundo de aval que funcione:** convênio com o banco, regra de acionamento simples e meta pública de operações. As sete UFs com fundo na lei (MT entre elas) são o público de uma proposta replicável.
3. **Checklist de prontidão diferente por região:** onde o CAF é gargalo (Sul, Sudeste, Centro-Oeste), começar pelo enquadramento; onde não é (Norte, Nordeste), começar por terra, CAR e projeto.
4. **Janela de 2028:** priorizar mutirões de CAR nas UFs com validação baixa e PRA atrasado.
5. **Para MT especificamente:** combinar o balcão único do AM com o crédito direto de SC, usando o FUNDAAF como aval e a Empaer como agente.

## Limitações
- **Confiança baixa:** quase todas as normas vieram de resumos de busca. Poucas foram lidas na íntegra (PA 9.312/2021; PE 19.186/2026 e Decreto 55.494/2023; resoluções do CEDERURAL de SC; RS 16.360/2025; RO 5.952/2025). Números de leis e decretos precisam ser conferidos nos portais das assembleias. Ver a seção Limitações de cada análise estadual.
- **`nao_encontrado` é muito frequente** (ATER, nota fiscal, licenciamento, fundo). A contagem de instrumentos mistura o que existe com o que se conseguiu achar.
- **Defasagem temporal:** o Censo 2017 e os motivos de 2006 são anteriores à maior parte das normas. A comparação mais atual é com o SICOR 2021→2025, que conta contratos e não pessoas.
- **n = 27 e sem controle de região, cultura ou preço** (ex.: o café no ES). As correlações são descritivas.
- **LACUNA:** CAR validado em 18 UFs (sugestão: Painel da Regularização Ambiental do SFB); operações efetivamente garantidas pelos fundos de aval; contratos e inadimplência do Financia Agro SC e do FEDAF do CE.
