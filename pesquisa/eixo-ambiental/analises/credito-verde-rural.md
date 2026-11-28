---
titulo: "Crédito verde no crédito rural: linhas existentes, uso pelo pequeno produtor e por que é baixo"
tipo: analise
autor: gui-magalhaes
agente: claude-code
criado: 2026-11-27
atualizado: 2026-11-28
status: rascunho
confianca: media
fontes: [2026-mda-pronaf-resumo-linhas-2026-27, 2026-cmn-resolucao-5324-encargos-limites-2026-27, 2026-cmn-resolucao-5323-pronaf, 2026-cmn-resolucao-5322-desconto-custeio-2026-27, 2024-cmn-resolucao-5152-desconto-custeio-praticas-sustentaveis, 2023-cmn-resolucao-5078-excecao-pronaf-juros-car, 2023-cmn-resolucao-5102-juros-car, 2026-mapa-filipeta-plano-safra-2026-27, 2026-mda-plano-safra-af-2026-27, 2026-bcb-sicor-mdcr-brasil-uf, 2026-bcb-sicor-mt, 2026-cpi-quem-mais-precisa-menos-acessa, 2026-cpi-pronaf-inclusivo, 2025-agroicone-breve-analise-plano-safra-2025-26, 2025-agfeed-linhas-verdes-plano-safra-adesao, 2025-folhape-desconto-custeio-71-mil-produtores, 2025-ipea-td-3079-abc-agricultura-familiar, 2021-grifos-pronaf-verde-planapo, 2026-mma-bndes-fundo-clima-relatorio-execucao-2025, 2026-bndes-fundo-clima-restauracao-economia-florestal, 2025-agenciagov-eco-invest-balanco, 2026-comprerural-fundos-constitucionais-sustentabilidade, 2026-bndes-fundo-amazonia-relatorio-atividades-2025, 2026-bcb-mcr-2-9-impedimentos-atualizacao-756, 2021-cmn-resolucao-4889-pronaf-mcr-10, 2019-ibge-censo-agro-2017-agricultura-familiar, 2026-fbb-conexsus-crediambiental]
tags: [eixo-ambiental, credito-verde, regularizacao-ambiental, pronaf, assistencia-tecnica, desenho-produto, custo-juros, aversao-risco-banco, regularizacao-fundiaria, documentacao]
---

## Pergunta

Que linhas de crédito e incentivos para práticas sustentáveis existem dentro do crédito rural brasileiro (safras 2023/24 a 2026/27), quanto delas o pequeno produtor e o agricultor familiar usam de fato e por que usam pouco? O que a regularização ambiental (CAR, PRA) dá de vantagem no crédito?

## Método

- Normas lidas no texto oficial do sistema de normativos do BCB (Resoluções CMN 5.078, 5.152, 5.322, 5.323 e 5.324) e nas tabelas do MDA e do Mapa para 2026/27 (PDF baixado, tabela conferida na imagem). O MCR consolidado não abriu no site do BCB; onde a regra vigente é inferida, está dito.
- Uso: extração própria da Matriz de Dados do Crédito Rural (SICOR/BCB), nacional, safras 2022/23 a 2025/26 completas, por programa e subprograma, em 2026-11-27 (`pesquisa/eixo-ambiental/dados/credito-verde-README.md`, script `scripts/credito-verde-sicor.py`). Conferida com o CPI/PUC-Rio, que usa a mesma base: Pronaf 2024/25 de R$ 65,5 bi nos dois [2026-cpi-quem-mais-precisa-menos-acessa].
- Motivos do uso baixo: literatura revisada por pares (Grifos 2021), Ipea (TD 3079, só o sumário), CPI/PUC-Rio, Agroicone e imprensa. Cada fonte tem ficha com confiança.
- Análise das normas (o que exigem, desde quando) é da frente de legislação; aqui as resoluções são citadas só como suporte às linhas, condições e uso.
- Cada linha tem ficha em `pesquisa/eixo-ambiental/iniciativas/`.

## Achados

### 1. Mapa das linhas (2026/27)

| Linha | Público | Condições | Exigência ambiental ou de regularização | Uso recente (SICOR) | Obstáculos documentados |
|---|---|---|---|---|---|
| [Pronaf Custeio, faixa III](../iniciativas/pronaf-agroecologia.md) | Família até R$ 500 mil, CAF | 1% a.a. para sociobiodiversidade, agroecológicos, em transição e orgânicos; limite R$ 250 mil [2026-cmn-resolucao-5324-encargos-limites-2026-27] | CAF ativo, CAR e vetos do MCR 2-9 [2026-cmn-resolucao-5323-pronaf] [2026-bcb-mcr-2-9-impedimentos-atualizacao-756] | **LACUNA:** o SICOR agregado não separa a faixa III | Custeio concentra soja e milho; só 2% na sociobiodiversidade no Norte (ISA, citado pelo CPI) |
| [Pronaf B Agroecologia e Quintais](../iniciativas/pronaf-agroecologia.md) | Renda até R$ 60 mil | R$ 12 mil (com PNMPO) ou R$ 4 mil; 0,5%; 3 anos; bônus 25% ou 40% [2026-mda-pronaf-resumo-linhas-2026-27] | CAF; CAR | 7.264 operações e R$ 139,8 mi em quintais em 2024/25 [2026-cpi-quem-mais-precisa-menos-acessa] | Tetos baixos; depende de agente |
| [Pronaf Agroecologia](../iniciativas/pronaf-agroecologia.md) | Até R$ 500 mil | 2%; R$ 250 mil ou R$ 450 mil; 5 a 10 anos | Certificação orgânica ou plano/projeto técnico sem sintéticos e transgênicos | 164 contratos e R$ 8,6 mi em 2024/25; 565 e R$ 17,4 mi em 2025/26 | Exigência técnica maior, certificação cara, banco não entende a linha [2021-grifos-pronaf-verde-planapo] |
| [Pronaf Floresta](../iniciativas/pronaf-floresta.md) | Até R$ 500 mil | 2%; R$ 110 mil (SAF), R$ 45 mil (demais), R$ 25 mil (A, A/C, B); prazo até 20 anos | CAF; CAR; laudo de ATER para 2º financiamento | 1.817 contratos e R$ 91 mi em 2024/25; 2.855 e R$ 147 mi em 2025/26 | Sem orçamento próprio, sem treinamento dos agentes, sem ATER [2026-cpi-quem-mais-precisa-menos-acessa] |
| [Pronaf Bioeconomia](../iniciativas/pronaf-bioeconomia.md) | Até R$ 500 mil | 2% (7,5% silvicultura); R$ 250 mil ou R$ 450 mil; carência 5 anos | CAF; CAR; financia "adequação ou regularização" ambiental | 33,5 mil contratos e R$ 2,33 bi em 2024/25 (3,55% do Pronaf); R$ 2,75 bi em 2025/26 | Itens principais são energia, correção de solo e irrigação; exige ATER |
| [Pronaf Semiárido](../iniciativas/pronaf-semiarido-adaptacao-climatica.md) | Até R$ 150 mil (máquinas) ou R$ 500 mil | 2%; R$ 60 mil ou R$ 45 mil; 10 anos | CAF; CAR | 15.229 contratos e R$ 182 mi em 2024/25; 17.855 e R$ 237 mi em 2025/26 | Irrigação depende de água disponível [2025-agroicone-breve-analise-plano-safra-2025-26] |
| [RenovAgro](../iniciativas/renovagro.md) | Produtores e cooperativas; teto R$ 5 mi | 8,5% (Ambiental, pastagens) ou 9,5%; até 12 anos; programado R$ 6,2 bi em 2026/27 [2026-mapa-filipeta-plano-safra-2026-27] | CAR; financia regularização ambiental (Ambiental) | R$ 6,47 bi e 4.648 contratos em 2024/25 (1,7% do crédito rural); Ambiental R$ 113 mi | Juros altos para o pequeno; projeto técnico; foco empresarial |
| [Desconto de custeio por CAR analisado e por práticas](../iniciativas/desconto-juros-custeio-car-e-praticas-sustentaveis.md) | Pronamp e demais (Pronaf excluído) | 0,5 ponto por CAR analisado + 0,5 por prática certificada | CAR analisado ou em PRA; certificação PI, BPA, orgânico ou RenovAgro | Práticas: R$ 3,15 bi e 3.155 contratos em 2024/25; CAR: **LACUNA** | Plataforma tardia, certificações, autorização de dados |
| [Fundos constitucionais (FNO, FNE, FCO)](../iniciativas/fundos-constitucionais-linhas-de-sustentabilidade.md) | Produtores até R$ 16 mi de receita | 7,52% a 8,14% a.a. em sustentabilidade [2026-comprerural-fundos-constitucionais-sustentabilidade] | CAR e vetos | **LACUNA** | Taxa alta frente ao Pronaf |
| [Fundo Clima](../iniciativas/fundo-clima.md) | Empresas, cooperativas, associações; mínimo R$ 3 mi | 1% de custo, 2,3% final na modalidade florestal | CAR; garantias | R$ 1,39 bi aprovado em Florestas Nativas em 2025 | Ticket e garantias |
| [Eco Invest](../iniciativas/eco-invest-brasil.md) | Projetos via 12 bancos | Hedge cambial; leilões | **LACUNA** | Cerca de 14 projetos e R$ 14 bi em 2025 | Escala grande |

Fundo Amazônia opera sobretudo com recursos não reembolsáveis e executores públicos ou do terceiro setor [2026-bndes-fundo-amazonia-relatorio-atividades-2025]; não é linha de crédito (ver ficha da outra frente).

### 2. O que a regularização ambiental dá de vantagem no crédito

- **Para médio e grande produtor:** desconto de 0,5 ponto no custeio com CAR analisado e conforme, em PRA ou passível de CRA (desde 2/10/2023), somável a 0,5 ponto por prática certificada (desde 2/1/2025), até 1 ponto [2023-cmn-resolucao-5102-juros-car] [2024-cmn-resolucao-5152-desconto-custeio-praticas-sustentaveis] [2026-cmn-resolucao-5322-desconto-custeio-2026-27].
- **Para o Pronaf: nenhuma vantagem.** O MCR 3-2-6-C(b) excluiu o Pronaf e as cooperativas de produção do desconto por CAR [2023-cmn-resolucao-5078-excecao-pronaf-juros-car]; o 6-E cita só Pronamp e demais; a tabela de 2026/27 do Pronaf não remete a esses itens [2026-cmn-resolucao-5324-encargos-limites-2026-27]. O CPI recomenda justamente dar melhores condições no Pronaf a quem tem CAR regularizado e adesão ao PRA [2026-cpi-quem-mais-precisa-menos-acessa].
- **Para todos, a regularização é condição:** sem CAR ou com CAR cancelado ou suspenso não há crédito, e vetos por embargo, terra indígena, unidade de conservação, floresta pública e desmatamento posterior a 2019 se aplicam [2026-bcb-mcr-2-9-impedimentos-atualizacao-756]. A consulta ao desmatamento (Prodes) é escalonada por porte: 4/1/2027 acima de 15 módulos fiscais, 1/7/2027 de 4 a 15 e 3/1/2028 até 4 módulos, assentamentos e CAR coletivo [2026-bcb-mcr-2-9-impedimentos-atualizacao-756]; o CPI, escrevendo em maio de 2026, previa o Pronaf a partir de 4/1/2027, data anterior ao escalonamento por porte [2026-cpi-quem-mais-precisa-menos-acessa].
- **Crédito que financia a regularização:** Pronaf Mais Alimentos (regularização fundiária, até R$ 40 mil), Pronaf Bioeconomia (adequação ou regularização ambiental), Pronaf Floresta (recomposição de APP e reserva legal) e RenovAgro Ambiental [2026-mda-pronaf-resumo-linhas-2026-27] [2026-cmn-resolucao-5324-encargos-limites-2026-27]. O produtor precisa de CAR e CAF antes, então quem está sem cadastro não usa.
- **LACUNA:** o CPI cita limites de crédito maiores desde 2020 para CAR conforme ou em PRA; a norma não foi localizada.

> Interpretação: o desenho dá cenoura ao grande e porrete ao pequeno. A vantagem financeira da regularização ambiental não chega ao agricultor familiar; para ele o CAR é pedágio. Com juros do Pronaf verde já entre 0,5% e 2%, o incentivo mais útil seria não-financeiro (prioridade, bônus de adimplência, limite maior, ATER paga).

### 3. Quanto se usa

Extração própria do SICOR [2026-bcb-sicor-mdcr-brasil-uf] (valores nominais, contratos e não pessoas):

| Safra | Crédito rural total | Pronaf | Linhas verdes do Pronaf (soma) | % do Pronaf | % do total | RenovAgro | % do total |
|---|---|---|---|---|---|---|---|
| 2023/24 | R$ 422,0 bi | R$ 62,6 bi | R$ 1,66 bi (37.059 contratos) | 2,7% | 0,39% | R$ 5,84 bi | 1,4% |
| 2024/25 | R$ 383,5 bi | R$ 65,5 bi | R$ 2,61 bi (50.695) | 4,0% | 0,68% | R$ 6,47 bi | 1,7% |
| 2025/26 | R$ 353,7 bi | R$ 70,5 bi | R$ 3,15 bi (54.301) | 4,5% | 0,89% | R$ 5,68 bi | 1,6% |

"Linhas verdes" é recorte do agente (Bioeconomia, Semiárido, Floresta e Agroecologia).

- **Bioeconomia é 89% do volume verde do Pronaf em 2024/25** (R$ 2,33 bi de R$ 2,61 bi). Sem ela, Floresta, Semiárido e Agroecologia somam R$ 281 mi, 0,43% do Pronaf (**ESTIMATIVA:** 90,9 + 181,8 + 8,6 = 281,3 mi; 281,3 / 65.535 mi) e 0,57% em 2025/26 (146,5 + 237,5 + 17,4 = 401,4 mi / 70.452 mi).
- Em contratos, as linhas verdes foram 2,8% dos 1,83 milhão de contratos do Pronaf em 2024/25 (**ESTIMATIVA:** 50.695 / 1.833.504). Contra os 3,9 milhões de estabelecimentos familiares [2019-ibge-censo-agro-2017-agricultura-familiar], equivalem a 1,3% (**ESTIMATIVA:** 50.695 / 3.897.329; superestima pessoas, pois um produtor pode ter mais de um contrato).
- O Pronaf tem baixa cobertura geral: 21% dos agricultores familiares (810.191 propriedades) em 2024/25; Custeio mais Mais Alimentos somam cerca de 80% do valor; Grupo B 11,35% [2026-cpi-quem-mais-precisa-menos-acessa] [2026-cpi-pronaf-inclusivo].
- A Agroecologia é residual desde 2004: 86 a 565 contratos por ano em 2022/23 a 2025/26, e menos de 5 por ano em MT [2026-bcb-sicor-mt]. Em 2013-2015, 61 contratos [2021-grifos-pronaf-verde-planapo].
- Linhas verdes do Pronaf em 2004-2011 eram 0,7% do valor do Pronaf [2021-grifos-pronaf-verde-planapo]; a participação de 2024/25 (4,0%) vem quase toda da Bioeconomia.
- RenovAgro: R$ 6,47 bi, mas com teto de R$ 5 milhões por produtor e juros de 8,5% a 9,5%; a base não permite saber quantos contratos são de agricultor familiar (**LACUNA**). O Ipea constata que os subprogramas Pronaf ABC+ têm participação "muito pequena" no Pronaf, "indicando que os agricultores familiares não demandam esse crédito" [2025-ipea-td-3079-abc-agricultura-familiar].
- O desconto por práticas atingiu 3.155 contratos e R$ 3,15 bi em 2024/25, de R$ 8,6 bi equalizáveis [2025-agroicone-breve-analise-plano-safra-2025-26].
- A programação do RenovAgro cai de R$ 8,15 bi (2025/26) para R$ 6,2 bi (2026/27) [2025-agroicone-breve-analise-plano-safra-2025-26] [2026-mapa-filipeta-plano-safra-2026-27], e o RenovAgro Ambiental, o único que financia regularização, tem R$ 0,2 bi.
- Fundos constitucionais, Eco Invest e Fundo Clima: sem dado que isole o produtor pequeno. O Fundo Clima aprovou R$ 12,55 bi em 2025, com R$ 1,39 bi em Florestas Nativas, mas com mínimo de R$ 3 milhões [2026-mma-bndes-fundo-clima-relatorio-execucao-2025] [2026-bndes-fundo-clima-restauracao-economia-florestal].

### 4. Por que o uso é baixo

Obstáculos documentados, com fonte:

1. **Falta de ATER especializada e de vínculo entre crédito e assistência.** Sem ATER o agricultor não elabora projetos nem cumpre exigências dos bancos; ATER é o principal determinante do acesso ao Pronaf no Norte e Nordeste; o Plano Safra 2025/26 previu R$ 240 mi de ATER, menos de 0,3% dos R$ 89 bi [2026-cpi-quem-mais-precisa-menos-acessa]. A linha verde "precisa de assistência técnica" [2025-agfeed-linhas-verdes-plano-safra-adesao]. Técnicos formados na lógica convencional [2021-grifos-pronaf-verde-planapo].
2. **Desinteresse e despreparo do banco.** Linhas criadas "sem orçamento específico, sem treinar os agentes e sem vincular à ATER" não são operadas; bancos priorizam produtores capitalizados e com garantias [2026-cpi-quem-mais-precisa-menos-acessa]. Funcionários desconhecem ou resistem às linhas verdes e direcionam o produtor ao Mais Alimentos [2021-grifos-pronaf-verde-planapo] [2025-ipea-td-3079-abc-agricultura-familiar]. Instituição financeira precisa ter interesse em operar [2025-agfeed-linhas-verdes-plano-safra-adesao].
3. **Desenho do produto.** Exigências técnicas maiores que as do Mais Alimentos, que tem juros parecidos [2021-grifos-pronaf-verde-planapo]; Pronaf Agroecologia exige certificação orgânica ou plano simplificado sem sintéticos; limites baixos no Grupo B; classificação "verde" frouxa (Bioeconomia financia solo e irrigação) e ausência de indicadores por linha [2026-cpi-quem-mais-precisa-menos-acessa].
4. **Documentação e regularização como pré-requisito.** CAF ativo e CAR regular são condição do Pronaf [2026-cmn-resolucao-5323-pronaf]; cerca de 40% das famílias da sociobiodiversidade na Amazônia sem CAF ativo (dado do ISA citado pelo CPI); certidões, renda e garantias custosas [2026-cpi-quem-mais-precisa-menos-acessa].
5. **Falta de divulgação.** Desconhecimento dos agricultores sobre as linhas especiais [2021-grifos-pronaf-verde-planapo].
6. **Custo.** Fora do Pronaf, RenovAgro (8,5% a 9,5%) e fundos constitucionais (7,5% a 8,1%) são caros para o pequeno; a Agroicone alerta que a alta de juros pode inviabilizar a transição [2025-agroicone-breve-analise-plano-safra-2025-26].
7. **Plataforma e burocracia do desconto.** A AgroBrasil + Sustentável só ficou pronta em dezembro de 2024 e o produtor precisa autorizar o compartilhamento de dados [2025-agfeed-linhas-verdes-plano-safra-adesao].
8. **Escala dos fundos e do Eco Invest.** Valores mínimos de R$ 3 a 20 milhões no Fundo Clima [2026-bndes-fundo-clima-restauracao-economia-florestal].

Evidência indireta: a CrediAmbiental (Conexsus) usou ativadores locais e levou R$ 4,0 mi a 473 famílias em linhas como Floresta e Agroecologia, o que sugere que o intermediário humano destrava a demanda; é autodescrição, em escala pequena [2026-fbb-conexsus-crediambiental].

> Interpretação: o gargalo não é falta de linha nem de juro baixo, já que o Pronaf verde custa 0,5% a 2%, e sim a oferta (bancos sem incentivo, sem treino e sem meta) e a elaboração do projeto (ATER). O que menos tem fonte é a demanda do agricultor: nenhuma pesquisa com agricultores sobre os motivos foi achada, e o motivo "não demandam" do Ipea é inferência.

## Cruzamentos

- **`regularizacao-fundiaria`** (`pesquisa/barreiras/regularizacao-fundiaria.md`): o CAR e os vetos do MCR 2-9 são condição do crédito verde e do convencional. Mesmo o RenovAgro Ambiental e o Pronaf Bioeconomia, que financiam a adequação, exigem o CAR antes.
- **`documentacao`** (`pesquisa/barreiras/documentacao.md`): CAF ativo é exigido em todas as linhas do Pronaf.
- **`garantias`** (`pesquisa/barreiras/garantias.md`): Fundo Clima e fundos constitucionais pedem garantias reais ou pessoais; no Pronaf para Grupos A, A/C e B a regra de 2021 era garantia pessoal [2021-cmn-resolucao-4889-pronaf-mcr-10].
- **`assistencia-tecnica`**: principal causa documentada do uso baixo; laudo de ATER é exigido na segunda operação do Pronaf Floresta e do Produtivo Orientado.
- **`desenho-produto`**: exigências técnicas e certificação nas linhas verdes, limites baixos, classificação de Bioeconomia.
- **`custo-juros`**: Pronaf verde a 0,5% a 2% contra 8,5% a 9,5% no RenovAgro e 7,5% a 8,1% nos fundos; o desconto de 0,5 ponto é irrelevante para o Pronaf.
- **`aversao-risco-banco`**: bancos preferem produtores capitalizados e as linhas verdes têm baixo ticket e custo operacional alto [2026-cpi-quem-mais-precisa-menos-acessa].
- Cruza com a análise das plataformas existentes (`pesquisa/analises/plataformas-existentes-pequeno-produtor.md`) no papel do intermediário humano (Agroamigo, CrediAmbiental) e com a frente D (regularização como porta de entrada) por ser o pré-requisito de todas as linhas.

## Implicações para a solução

> Interpretação: hipóteses do agente, ainda não validadas com agricultores nem com bancos.

1. **O CAR como porta de entrada serve aos dois eixos, mas o pequeno só ganha acesso, não desconto.** Uma solução que leve o agricultor ao CAR conforme e ao CAF ativo destrava o Pronaf, inclusive as linhas verdes.
2. **Um checklist de elegibilidade verde por perfil** (CAF, CAR, vetos, qual linha e quanto) preenche o espaço entre o Simulador do Pronaf e a proposta, hoje sem ferramenta.
3. **O elo fraco é a elaboração do projeto verde.** Uma ferramenta para o técnico ou o agente (modelos de projeto de SAF, bioinsumos, quintais; checklist de plano simplificado de Agroecologia) mira o gargalo documentado de ATER.
4. **O alvo realista é a Bioeconomia e o Semiárido**, que já têm escala, e o custeio a 1% de agroecológicos e sociobiodiversidade em 2026/27, que ainda não foi medido.
5. **Incentivo para o pequeno:** propor ao desenho de política, não ao produto, que o CAR regularizado dê bônus ou prioridade no Pronaf, o que o CPI já recomenda.

## Limitações

- O MCR consolidado vigente não abriu; a exclusão do Pronaf do desconto por CAR (6-C) foi lida na Res. 5.078/2023 e inferida mantida em 2026/27 por três indícios (5.152, 5.322 e a tabela de 5.324 do Pronaf).
- SICOR conta contratos e não pessoas, não traz marcador de desconto de CAR nem de práticas, não separa a faixa III do custeio, nem o produtor Pronaf dentro do RenovAgro. A safra 2026/27 tem só 4 meses.
- A classificação "linhas verdes do Pronaf" é recorte do agente; Bioeconomia financia itens de baixo valor ambiental. Valores nominais.
- A queda do crédito rural total em 2025/26 na extração (R$ 353,7 bi contra R$ 383,5 bi) não foi investigada.
- Várias fontes são imprensa ou think tank (AgFeed, Folha de Pernambuco, Agroicone, CPI); o Ipea TD 3079 só teve o sumário lido; a fonte dos fundos constitucionais é republicação de imprensa sem a resolução do CMN.
- Não encontrei dado de uso do Fundo Clima, do Eco Invest e das linhas dos fundos constitucionais por produtor pequeno, nem pesquisa com agricultores ou gerentes de banco sobre o motivo do não uso (**LACUNA**).
- Sobre a análise normativa (vigência, para quem, desde quando), ver a frente de legislação.
