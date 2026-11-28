---
titulo: Áreas embargadas em MT e o acesso ao crédito rural
tipo: analise
autor: fahgundin
agente: claude-code
criado: 2026-11-28
atualizado: 2026-11-28
status: rascunho
confianca: media
fontes: [2026-ibama-termos-de-embargo, 2026-cmn-embargos-credito-rural, 2026-bcb-mcr-2-9-impedimentos-atualizacao-756, 2026-sema-mt-areas-embargadas, 2026-sentinelarural-observatorio-mt-car, 2017-ibge-censo-agropecuario]
tags: [mato-grosso, embargo, regularizacao-fundiaria, burocracia, ibama, sema]
---

## Pergunta
Quantos produtores de MT têm embargo ambiental que bloqueia o crédito rural, onde eles estão e se o embargo ajuda a explicar a baixa taxa de crédito da agricultura familiar.

## Método
- **Base do Ibama:** termos de embargo em dados abertos, extraídos em 28/11/2026 e agregados por `scripts/agregar_embargos_ibama_mt.py` (sem dado pessoal no repositório) [2026-ibama-termos-de-embargo]. É ativo o termo não cancelado e sem desembargo.
- **Cruzamento por município:** taxa de crédito da AF no Censo 2017 e cobertura do CAF em 2026 (`tratados/iniciativas_x_exclusao_municipios_mt.csv`). Correlação de Spearman, 141 municípios.
- **Regra do crédito:** MCR 2-9, itens 10 a 13, na atualização 756 [2026-cmn-embargos-credito-rural, 2026-bcb-mcr-2-9-impedimentos-atualizacao-756].
- **SEMA-MT:** pesquisa na web; a lista pública não foi obtida [2026-sema-mt-areas-embargadas].

## Achados

### A regra
- O crédito é vedado em imóvel com embargo **federal ou estadual** por uso de área desmatada ilegalmente, **desde que registrado no Cadastro de Autuações Ambientais e Embargos do Ibama** (MCR 2-9, item 10) [2026-cmn-embargos-credito-rural].
- **Exceções:**
  - **Recuperação (item 11):** crédito só de investimento para recuperar a área.
  - **Transitória (item 12, até 30/06/2027):** vale se o produtor pagou as multas, protocolou projeto de recuperação e isolou a área, e se a área embargada é de até 5% do imóvel ou 20 ha, o que for menor.
  - **CAR coletivo (item 13, assentamentos e povos tradicionais):** o veto atinge só a área embargada e o responsável por ela.
- **Não há exceção geral para o pequeno produtor com CAR individual.**

### Os números do Ibama em MT

| Indicador | Valor |
|---|---|
| Embargos ativos | **8.116** termos |
| Pessoas distintas com embargo ativo | **6.105**, sendo 5.316 pessoas físicas |
| Área embargada ativa | **1,52 milhão de ha** |
| Mediana por termo | 44 ha |
| Termos com menos de 50 ha | 3.231, ou 53% dos que têm área; somam só 4% da área |
| Termos com mais de 2.000 ha | 94; somam 43% da área |
| Ativos lavrados desde 2019 | 2.010 |

- Somando Ibama e SEMA, o painel Sentinela conta **16.377 embargos e 2,2 milhões de ha** [2026-sentinelarural-observatorio-mt-car].
- **LACUNA:** o número de embargos só da SEMA-MT e quantos deles estão registrados no cadastro do Ibama.

### Onde estão

| Recorte de MT | Embargos ativos (Ibama) | Por 100 estabelecimentos | Área (mil ha) | Crédito AF 2017 |
|---|---|---|---|---|
| Norte | 5.287 | 12,0 | 869 | 19,1% |
| Araguaia | 1.581 | 8,0 | 380 | 14,7% |
| Demais | 984 | 2,9 | 230 | 16,0% |
| Baixada Cuiabana/Pantanal | 264 | 1,2 | 44 | 9,9% |

O crédito AF de 2017 é ponderado pelos estabelecimentos familiares de cada município.

- Municípios com mais embargos ativos: Colniza (1.104), Aripuanã (455), Querência (296), Nova Bandeirantes (294) e Juína (293).
- Feliz Natal tem 60 embargos por 100 estabelecimentos.
- Correlação entre embargos por 100 estabelecimentos e a taxa de crédito da AF em 2017: **+0,18** (n = 141). Ou seja, há um pouco **mais** embargo onde uma parcela **maior** da AF obteve financiamento (uso do crédito, não oferta).

## Cruzamentos
- **O embargo não explica onde falta crédito em MT.**
  - A Baixada Cuiabana tem a menor taxa de crédito da AF entre os recortes (9,9%, com municípios entre 3% e 6%) e também o menor número de embargos (1,2 por 100 estabelecimentos).
  - O Araguaia é o caso misto: tem crédito abaixo da média (14,7%) e muito embargo (8 por 100 estabelecimentos). Ali o embargo pode pesar junto com a falta de ATER pública, que é de 2,2% [iniciativas-vs-exclusao-mt].
  - O embargo está na fronteira do desmatamento (Norte e Araguaia), onde a parcela da AF que obteve financiamento é até maior.
- **Onde atinge, o bloqueio é total.**
  - **ESTIMATIVA:** são 5.316 pessoas físicas com embargo ativo do Ibama, contra 118.679 estabelecimentos no Censo 2017. Isso dá cerca de 4,5%. As unidades são diferentes (pessoa × estabelecimento), e embargos estaduais fora do cadastro do Ibama não entram na conta.
  - Nos municípios do Norte, a proporção sobe para 12 a 60 por 100 estabelecimentos.
- **Metade dos termos é de trecho pequeno.** 53% dos termos têm menos de 50 ha, mas é a área do trecho embargado, não do imóvel.
  > Interpretação: parte desses produtores pode caber na exceção do item 12 (até 20 ha ou 5% do imóvel), que vale até 30/06/2027. É uma janela concreta para devolver crédito a quem pagar a multa, recuperar e isolar a área.
- **2028 soma uma segunda camada.** 2.010 embargos ativos são de 2019 em diante. A partir de 03/01/2028, imóveis de até 4 módulos fiscais também passam pela verificação do Prodes (desmatamento após 31/07/2019) [2026-bcb-mcr-2-9-impedimentos-atualizacao-756], mesmo sem embargo.

## Implicações para a solução
1. **Triagem de embargo antes do banco:** consultar o CPF e o CAR na lista do Ibama e dizer ao produtor se há embargo e qual saída ele tem. As saídas são o desembargo, a exceção do item 12 até jun/2027, o crédito de recuperação (item 11) e o PRA.
2. **Foco geográfico:** um serviço de "destravar embargo" faz sentido no Norte e no Araguaia. Na Baixada Cuiabana, a prioridade continua sendo ATER, CAF e terra.
3. **Mutirão para os embargos pequenos** antes de 30/06/2027, com SEMA, Empaer e sindicatos.

## Limitações
- Ficaram de fora os embargos só da SEMA-MT e do ICMBio. A lista pública da SEMA não foi obtida.
- A área embargada não é o tamanho do imóvel, e nenhuma base marca se o embargado é agricultor familiar.
- O cruzamento municipal usa o crédito de 2017, enquanto os embargos são de 1988 a 2026.
- **LACUNA:** quantos pedidos de crédito foram negados por embargo (bancos e cooperativas), e qual é o fluxo atual de desembargo na SEMA-MT.
- **A CONFERIR:** a ficha do MCR [2026-bcb-mcr-2-9-impedimentos-atualizacao-756] cita a Resolução CMN **5.303/2026** como a dos prazos do Prodes. A ficha `2026-cmn-resolucao-5503-impedimentos-socioambientais` usa o número 5.503. Um dos dois está errado.
