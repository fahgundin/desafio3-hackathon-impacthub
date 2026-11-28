---
titulo: Embargos ambientais explicam onde falta crédito à agricultura familiar no Brasil?
tipo: analise
autor: fahgundin
agente: claude-code
criado: 2026-11-28
atualizado: 2026-11-28
status: rascunho
confianca: media
fontes: [2026-ibama-termos-de-embargo, 2026-cmn-embargos-credito-rural, 2017-ibge-censo-agropecuario]
tags: [embargo, ibama, regularizacao-fundiaria, estados, amazonia]
---

## Pergunta
Os embargos do Ibama ajudam a explicar onde a agricultura familiar (AF) tem menos acesso ao crédito, por UF e por município?

## Método
- **Embargos:** termos ativos do Ibama (não cancelados e sem desembargo), extraídos em 28/11/2026 [2026-ibama-termos-de-embargo].
- **Crédito:** % dos estabelecimentos da AF que obtiveram financiamento no Censo 2017 (SIDRA 6754 e 6895, por município) [2017-ibge-censo-agropecuario].
- **Recorte:** municípios com pelo menos 20 estabelecimentos da AF (5.465).
- **Script e saídas:** `scripts/embargos_x_credito_brasil.py`, que gera `pesquisa/dados/ibama/embargos_ufs.csv` e `embargos_municipios_brasil.csv`.
- **Estatística:** correlação de Spearman entre embargos por 100 estabelecimentos da AF e a taxa de crédito. É descritiva.

## Achados

### Tamanho
- **92.220 embargos ativos** no país, com 7,1 milhões de ha. A soma por UF dá cerca de 59 mil pessoas físicas; quem tem embargo em mais de uma UF entra mais de uma vez.
- A Amazônia Legal concentra 63% dos embargos e **93% da área embargada**.
- **ESTIMATIVA:** 59 mil pessoas físicas ÷ 3,3 milhões de estabelecimentos da AF sem financiamento ≈ 1,8%. É uma ordem de grandeza: as unidades são diferentes e nem todo embargado é agricultor familiar.

### Por UF (n = 27)

| UF | Embargos por 100 estab. AF | % AF financiada 2017 |
|---|---|---|
| DF | 26,0 | 11,2% |
| RR | 17,3 | 7,3% |
| RO | 14,7 | 20,2% |
| AM | 13,7 | 5,4% |
| AC | 13,6 | 9,7% |
| MT | 9,9 | 15,9% |
| AP | 8,3 | 5,2% |
| PA | 7,5 | 6,1% |
| … | … | … |
| RS | 0,3 | 30,8% |
| PI | 0,2 | 14,2% |

A tabela completa está em `embargos_ufs.csv`. Spearman entre UFs: **−0,41**.

### Por município

| Recorte | Municípios | Com embargo | ρ (embargos × crédito) | Crédito mediano: com / sem embargo |
|---|---|---|---|---|
| Brasil | 5.465 | 3.738 | −0,22 | 12,4% / 15,3% |
| Norte | 448 | 436 | **+0,18** | 8,4% / 3,4% |
| Nordeste | 1.776 | 1.306 | −0,10 | 11,7% / 12,8% |
| Centro-Oeste | 463 | 414 | +0,07 | 13,1% / 13,1% |
| Sudeste | 1.599 | 977 | −0,20 | 11,6% / 13,2% |
| Sul | 1.179 | 605 | −0,22 | 24,5% / 29,7% |

| Quintil de crédito AF | Taxa | % dos estab. AF | % dos embargos | % da área embargada |
|---|---|---|---|---|
| Q1 (menor crédito) | 0,0–6,7% | 18,7% | 30,8% | 38,1% |
| Q2 | 6,7–11,2% | 22,1% | 22,5% | 18,5% |
| Q3 | 11,3–15,8% | 22,4% | 21,4% | 20,4% |
| Q4 | 15,8–23,9% | 20,6% | 16,2% | 16,4% |
| Q5 (maior crédito) | 23,9–78,1% | 16,2% | 9,1% | 6,6% |

## Cruzamentos
- **No retrato nacional, embargo e falta de crédito andam juntos.** O quintil de menor crédito tem 31% dos embargos e 38% da área embargada. Entre UFs, a correlação é −0,41.
- **Dentro de cada região, a relação some ou se inverte.** No Norte, nos municípios com embargo, uma parcela **maior** dos estabelecimentos familiares obteve financiamento em 2017 (8,4% contra 3,4%, medianas). É **uso** do crédito, não oferta: o Censo não separa quem não pediu de quem pediu e teve o crédito negado. Nas outras regiões, a correlação fica entre −0,22 e +0,07.
  > Interpretação: o padrão nacional é efeito de região. A Amazônia tem, ao mesmo tempo, muito embargo e pouco crédito, mas não porque um cause o outro. Lá, o embargo marca a **fronteira de desmatamento com atividade econômica**, onde também há mais crédito. Os municípios amazônicos com menos crédito são os mais isolados, com pouco desmatamento e pouco embargo. É o mesmo padrão encontrado em MT [embargos-mt-credito].
- **O tamanho também não permite que o embargo explique a exclusão em massa.** Cerca de 59 mil pessoas físicas embargadas, contra 3,3 milhões de estabelecimentos familiares sem financiamento.
- **Onde existe, o embargo é um veto total para quem o tem.** Para esse grupo, as saídas são as exceções do MCR 2-9 [2026-cmn-embargos-credito-rural]:
  - investimento só para recuperar a área;
  - exceção transitória até 30/06/2027, para trecho embargado de até 20 ha ou 5% do imóvel;
  - CAR coletivo em assentamentos e povos tradicionais.

## Implicações para a solução
- O embargo **não** deve ser a tese central do pitch sobre exclusão do crédito. Ele é um bloqueio **localizado**: fronteira amazônica, RO, AM, AC, RR, PA e norte de MT.
- Nessas áreas cabe um módulo de "checagem de embargo e caminho de saída" dentro da triagem de prontidão para o crédito.
- A exclusão em massa (Nordeste, Baixada Cuiabana, municípios isolados do Norte) continua pedindo ATER, CAF, terra e um intermediário. Ver `regulamentacao-estadual-27-ufs.md`.

## Limitações
- **Só o Ibama.** Embargos estaduais fora do cadastro do Ibama não entram. Pela regra do MCR, eles também não bloqueiam o crédito.
- **Todos os tipos de embargo.** A contagem inclui embargos que não são por desmatamento (atividade, queimada). Isso explica, por exemplo, o DF, RJ e ES com muitos termos e pouca área. O veto do MCR vale só para desmatamento ilegal.
- **Defasagem e confusão:**
  - A taxa de crédito é de 2017, e os embargos são de 1988 a 2026.
  - Não há controle de outras variáveis, como distância, ATER e tipo de produção.
- **LACUNA:** dados de pedidos de crédito negados por embargo, que nenhuma base pública traz.
