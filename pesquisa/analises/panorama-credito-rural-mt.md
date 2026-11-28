---
titulo: Panorama do acesso ao crédito rural em Mato Grosso — quem produz, o quê, e quem fica de fora
tipo: analise
autor: fahgundin
agente: claude-code
criado: 2026-11-27
atualizado: 2026-11-27
status: revisao
confianca: alta
fontes: [2026-bcb-sicor-mt, 2022-cna-fim-emissao-dap, 2023-cna-pane-caf, 2025-cmn-voto-35-fim-dap, 2017-ibge-censo-agropecuario, 2006-ibge-censo-agropecuario, 2024-ibge-pam-ppm]
tags: [mato-grosso, censo-agro, agricultura-familiar, financiamento, estrutura-fundiaria, motivos]
---

## Pergunta
Em Mato Grosso, quem são os produtores, o que produzem, de que tamanho são os estabelecimentos, quantos acessam crédito e por que não acessam?

## Método
- Dados oficiais do IBGE (SIDRA), coletados pelo script `scripts/coletar_dados_mt.py` e resumidos pelo `scripts/analisar_dados_mt.py`.
- O resumo completo, com todas as tabelas, está em `pesquisa/dados/tratados/resumo_mt.md`.
- "Acesso" quer dizer que o estabelecimento obteve financiamento no ano do Censo 2017.
- Os motivos vêm do Censo 2006, o último que publicou essa informação.
- Os 20 grupos de área do IBGE foram agregados em 6 faixas.

## Achados

### 1. Os familiares são a maioria dos estabelecimentos e ocupam uma fração mínima da terra
- Agricultura familiar: **81.635 estabelecimentos, 69% do total de MT**.
- Ocupam **9,3% da área**, com média de 63 ha. Os não familiares têm média de 1.344 ha [2017-ibge-censo-agropecuario].
- Os estabelecimentos com **1.000 ha ou mais** são 8% do total e ocupam **80% da área**. No Brasil, essa faixa ocupa 48%.

### 2. Só 1 em cada 6 obteve financiamento, e o acesso depende do tamanho

| Faixa (MT, 2017) | Estabelecimentos | % com financiamento | Brasil |
|---|---|---|---|
| Até 10 ha | 17.927 | **6,1%** | 11,1% |
| 10 a 50 ha | 39.720 | 13,3% | 19,5% |
| 50 a 200 ha | 36.933 | 18,7% | 20,6% |
| 200 a 1.000 ha | 14.328 | 25,7% | 23,2% |
| 1.000 ha e mais | 9.525 | **34,1%** | 28,9% |

> Interpretação: o gradiente de MT é **mais íngreme que o nacional**. Os pequenos de MT acessam menos que os pequenos do Brasil, e os grandes de MT acessam mais. Na prática, o sistema financeiro do estado está orientado ao grande produtor de commodities (barreira `aversao-risco-banco`).

- Agricultura familiar: 15,9% com financiamento, contra 19,6% entre os não familiares.
- **O Pronaf chegou a só 4.637 estabelecimentos, 5,7% da AF de MT.** No Brasil, foram 6,9%.

### 3. O que se produz: pecuária em número, grãos em valor
- **Pecuária** é a atividade principal de **95 mil estabelecimentos (80%)**, dos quais 70,6% são familiares. Desses, 15,9% obtiveram financiamento.
- **Lavouras temporárias** são 16 mil estabelecimentos, com **27,4% de acesso**, o maior entre os ramos.
- Os ramos típicos da agricultura familiar diversificada têm acesso baixo:
  - horticultura (82,6% familiar): **7,3%**;
  - lavouras permanentes: 10,1%;
  - floresta nativa e extrativismo: 4,1%;
  - pesca: 3,7%.
- Na PAM 2024, **soja, milho e algodão somam 95,7% do valor das lavouras** de MT. Mandioca, banana e café juntos ficam abaixo de 1% [2024-ibge-pam-ppm]. O rebanho bovino é de 32,9 milhões de cabeças.

> Interpretação: as linhas de crédito e o conhecimento dos bancos em MT são calibrados para grão e gado de corte. Quem produz alimento diversificado ou hortaliças fica fora do padrão de análise de risco (barreira `desenho-produto`).

### 4. Posse da terra pesa

| Condição do produtor (MT 2017) | Estabelecimentos | % com financiamento |
|---|---|---|
| Arrendatário | 3.061 | 26,6% |
| Proprietário | 100.926 | 17,4% |
| Assentado sem título definitivo | 11.248 | 14,8% |
| Parceiro | 581 | 10,8% |
| Comodatário | 940 | 7,7% |
| Ocupante | 1.677 | **6,0%** |

Em 2006, **24,8% dos ocupantes** que precisavam de crédito citavam falta de garantia, contra 2,8% dos proprietários [2006-ibge-censo-agropecuario]. Isso reforça as barreiras `garantias` e `regularizacao-fundiaria`, que estão sendo aprofundadas pela outra frente do time.

### 5. Por que não acessam (Censo 2006, MT)
Metade dos que não obtiveram crédito disse que **não precisou** (50%). Entre os que precisavam:

| Motivo | MT | Brasil |
|---|---|---|
| **Burocracia** | **33,8%** | 17,4% |
| Outro motivo | 30,0% | 26,3% |
| Medo de contrair dívidas | 22,8% | **42,9%** |
| Inadimplência anterior | 6,6% | 6,5% |
| Falta de garantia pessoal | 4,7% | 3,8% |
| Não sabe como conseguir | 2,2% | 3,0% |

- Em MT, **burocracia é o motivo número 1**, com o dobro do peso nacional. No Brasil, o primeiro é o medo de dívida.
- Nos estabelecimentos de **até 10 ha**, o medo de dívida (33%) e a falta de garantia (9,3%) pesam mais.
- Nos **assentados**, a inadimplência anterior (9,2%) e "outro motivo" (35%) se destacam, e só 26,8% disseram não precisar. Ou seja, há demanda reprimida.

### 6. Quem empresta e para quê (MT 2017)
- Bancos financiaram **83%** dos estabelecimentos atendidos, cooperativas de crédito 16% e governos 5%.
- Finalidade: investimento (12,7 mil estabelecimentos) supera custeio (10,3 mil). Comercialização é quase inexistente (338).

### 7. Geografia da exclusão (municípios de MT com 300 ou mais estabelecimentos familiares)
- **Menor acesso:** Baixada Cuiabana e Pantanal, com Nossa Senhora do Livramento (3,3%), Barão de Melgaço (3,7%), Jangada, Chapada dos Guimarães, Acorizal, Cuiabá e Poconé (6,4%). Também o Araguaia, com Porto Alegre do Norte (3,1%) e Santa Terezinha (4,7%).
- **Maior acesso:** norte e noroeste, com Figueirópolis D'Oeste (40,6%), Brasnorte (37,1%), Nova Canaã do Norte, Colíder e Matupá (cerca de 29–32%).
- Denise aparece com 0,2% (1 de 426). Esse valor é **suspeito** (possível sigilo ou erro de coleta) e precisa de verificação.
- A lista completa está em `pesquisa/dados/tratados/municipios_mt_acesso_credito_af.csv`.

> Interpretação: as regiões de colonização dirigida do norte, com cooperativas e cadeia de leite e gado estruturadas, acessam mais. As regiões tradicionais (Baixada Cuiabana, Pantanal) e de conflito fundiário (Araguaia) acessam menos. **Hipótese a testar** com dados de agências bancárias e cooperativas por município.

### 8. Situação atual (BCB/SICOR, 2020–2026): o Pronaf encolheu em MT
| Ano | Contratos Pronaf | Pronaf Custeio | % do valor total que é Pronaf |
|---|---|---|---|
| 2021 | 21.218 | 12.514 | 5,2% |
| 2022 | 20.378 | **14.090** | 4,9% |
| 2023 | 18.011 | 12.089 | 3,8% |
| 2024 | 15.835 | 9.271 | 4,4% |
| 2025 | **13.634** | **7.288** | 3,8% |
| 2026 (jan–out) | 16.358 | 4.216 | 4,9% |

- Entre 2021 e 2025, os **contratos de Pronaf caíram 36%** e os de Pronaf Custeio caíram 48% em relação a 2022 [2026-bcb-sicor-mt]. No mesmo período, o crédito total de MT ficou **mais concentrado**: menos contratos e valor médio maior, com as operações sem programa passando de R$ 1,1 mi para R$ 2,1 mi por contrato.
- A queda **coincide** com a transição de documentos. A emissão de DAP acabou em 31/10/2022, o sistema do CAF teve falhas em 2023 e a última DAP perdeu a validade em jun/2025 [2022-cna-fim-emissao-dap, 2023-cna-pane-caf, 2025-cmn-voto-35-fim-dap]. Ver `pesquisa/barreiras/documentacao.md`.
  > Interpretação: é uma hipótese forte, mas **não comprovada**. Também pesam no período a Selic alta (custo da equalização e limite de orçamento do Plano Safra) e, depois, as restrições socioambientais do MCR 2-9. O teste seria comparar a queda em MT com a de outras UFs e o número de CAFs ativos em MT ao longo do tempo.
- A retomada de 2026 vem quase toda da linha **Reforma Agrária** (7.092 contratos, contra 361 em 2025). É preciso investigar se está ligada a ações do Incra ou ao Desenrola Rural.
- As **linhas de inclusão praticamente não chegam a MT**: Pronaf Mulher teve 40 contratos em 2025, agroindústria menos de 10 por ano e agroecologia menos de 5 por ano. Isso conversa com os 15 mil estabelecimentos familiares dirigidos por mulheres em MT (Censo 2017).

## Cruzamentos
- Tamanho × acesso × motivo: os menores acessam menos e citam mais medo e falta de garantia.
- Posse × acesso × motivo: ocupantes e comodatários são os mais excluídos e citam falta de garantia.
- Atividade × acesso: horticultura, permanentes e extrativismo, que são da agricultura familiar diversificada, têm acesso de 4% a 10%.
- ATER × acesso: só 12,5% da AF de MT recebia orientação técnica (4,5% do governo). Nos municípios com mais ATER, o acesso médio ao crédito é 21,1%, contra 12,6% nos de menos ATER (r = 0,34). Ver `mapa-orgaos-mt-credito-rural.md`.
- Regulação × motivo: o peso da burocracia em MT é compatível com a cadeia CAR, Intermat, CAF e Empaer descrita em `regulamentacao-estadual-mt.md`.

## Implicações para a solução
1. O público prioritário é o **agricultor familiar de até 50 ha**, com produção diversificada e/ou sem título. Os estabelecimentos de até 50 ha (de todos os tipos) somam 57,6 mil em MT e têm acesso entre 6% e 13%.
2. Em MT, o problema central é o **processo**, mais do que o produto: navegar a documentação e o projeto técnico.
3. **Medo de dívida** pede educação financeira e produtos com seguro ou parcelas flexíveis.
4. Para territórios piloto, a Baixada Cuiabana e o Araguaia têm a maior exclusão e a maior presença de agricultura familiar.

## Limitações
- Os dados de acesso por estabelecimento são de 2017 e os de motivo, de 2006. O SICOR (seção 8) é atual, mas conta contratos, não produtores. Uma pesquisa de campo continua necessária.
- "Obteve financiamento" não separa quem foi recusado de quem não pediu.
- Os motivos de 2006 são anteriores ao CAR e à digitalização bancária. Uma pesquisa de campo precisaria refazer essa pergunta hoje.
