---
titulo: Mapa de órgãos — quem influencia o acesso ao crédito do pequeno produtor em Mato Grosso
tipo: analise
autor: fahgundin
agente: claude-code
criado: 2026-11-27
atualizado: 2026-11-27
status: rascunho
confianca: media
fontes: [2017-ibge-censo-agropecuario, 2024-mt-lei-12386-fundaaf, 2026-seaf-mt-fundaaf-mt-produtivo, 2024-sudeco-fco-mt, 2026-empaer-mt-ater, 2025-conab-paa-mt, 2024-mt-agroindustria-familiar-susaf, 2026-imprensa-mt-car-titulacao-credito, 2026-bcb-mcr-2-9-impedimentos-atualizacao-756]
tags: [mato-grosso, orgaos, seaf, empaer, indea, intermat, sema, desenvolve-mt, fco, conab, incra]
---

## Pergunta
Além de MAPA, SDA, MDA e SEMA, quais órgãos interferem no acesso do pequeno produtor de MT ao crédito, e em que ponto do caminho cada um entra?

## Método
Busca na web em 27/11/2026 e dados do Censo Agro 2017 (SIDRA 6780, orientação técnica, cruzada com a 6895, financiamento, por município). Os números estão em `pesquisa/dados/tratados/resumo_mt.md`, seção 7b.

## Achados — órgãos por função

| Órgão | Esfera | Papel no acesso ao crédito | Barreira que toca |
|---|---|---|---|
| **MAPA** | Federal | Plano Safra (Pronamp e linhas empresariais), seguro rural (PSR), Zarc | `custo-juros`, `risco-climatico` |
| **SDA/MAPA** | Federal | Registro de insumos, SIF e trânsito interestadual | `comercializacao` |
| **MDA** | Federal | Pronaf, CAF, Garantia-Safra, Desenrola Rural, PAA | `documentacao`, `endividamento` |
| **Incra (SR-13/MT)** | Federal | Assentamentos, créditos de instalação, CCU e título, CAR de perímetro | `regularizacao-fundiaria` |
| **Conab (Sureg MT)** | Federal | PAA, ou seja, compra garantida que serve de lastro de renda | `comercializacao`, `informalidade` |
| **Sudeco / FCO** | Federal (regional) | FCO, a principal fonte subsidiada do Centro-Oeste, operada por BB, Sicredi e Sicoob | `aversao-risco-banco` |
| **BCB / CMN** | Federal | Regras do MCR, impedimentos socioambientais, SICOR | `burocracia`, `regularizacao-fundiaria` |
| **SEMA-MT** | Estadual | CAR (SIMCAR), licenciamento, ASV, PRA e embargos | `regularizacao-fundiaria`, `burocracia` |
| **SEAF-MT** | Estadual | FUNDAAF (crédito subsidiado e subvenção) e MT Produtivo (Banco Mundial) | `garantias`, `custo-juros` |
| **Empaer-MT** | Estadual | ATER pública: projeto técnico, declarações e acompanhamento | `assistencia-tecnica` |
| **INDEA-MT** | Estadual | Defesa sanitária (GTA, vacinação) e registro de agroindústria (SIAPP, SUSAF) | `comercializacao`, `informalidade` |
| **Intermat** | Estadual | Titulação de terras estaduais e assentamentos estaduais | `regularizacao-fundiaria`, `garantias` |
| **Desenvolve MT** | Estadual | Agência de fomento: Desenvolve Rural e operação do FUNDAAF | `garantias`, `custo-juros` |
| **SEDEC-MT / CDE** | Estadual | Prioridades estaduais do FCO e incentivos | `aversao-risco-banco` |
| **SEFAZ-MT** | Estadual | ICMS ecológico e da agricultura familiar (critério que incentiva convênios Empaer–prefeitura) e nota fiscal do produtor | `informalidade` |
| **Prefeituras** | Municipal | SIM (inspeção), secretarias de agricultura, convênios com a Empaer e compras do PNAE | `comercializacao`, `assistencia-tecnica` |

## Achados com dados

### ATER é escassa em MT e anda junto com o crédito
- Em 2017, só **12,5%** dos estabelecimentos familiares de MT receberam orientação técnica, contra 18,2% no Brasil. **Só 4,5% receberam do governo**, contra 7,9% no Brasil [2017-ibge-censo-agropecuario].
- Entre 127 municípios de MT, a fatia da AF com orientação técnica tem **correlação de 0,34** com a fatia da AF com financiamento.
  - Nos 25% de municípios com mais ATER, o acesso médio ao crédito é **21,1%**.
  - Nos 25% com menos ATER, é **12,6%**.
  > Interpretação: a correlação é moderada e **não prova causa**. ATER e crédito podem ter um fator em comum, como cooperativas, cadeia organizada ou renda maior. Ainda assim, é coerente com o papel da Empaer de elaborar o projeto exigido pelo banco [2026-empaer-mt-ater].
- Na força-tarefa do FUNDAAF, a Empaer precisou **realocar técnicos entre regiões** para atender cerca de 1.210 propostas. Isso é sinal de capacidade apertada [2026-seaf-mt-fundaaf-mt-produtivo].

### O dinheiro público estadual é pequeno diante do público
- O FUNDAAF, no Edital 001/2026, atendeu 1.210 propostas, cerca de **1,5%** dos 81,6 mil estabelecimentos familiares (**ESTIMATIVA**, porque os anos são diferentes).
- No FCO em MT, a média por operação é de cerca de R$ 500 mil (**ESTIMATIVA** a partir de R$ 18,55 bi em 36.856 operações entre 2019 e 2024). Isso aponta para um uso concentrado em operações grandes [2024-sudeco-fco-mt].

### Comercialização garantida existe, mas é pequena
- O PAA da Conab em MT somou cerca de R$ 80 mi em 3 anos para 215 organizações [2025-conab-paa-mt]. Compra pública pode virar **comprovação de renda e garantia** (cessão de recebíveis), mas hoje alcança poucas organizações.

## Cruzamentos
- **Burocracia** é o principal motivo em MT, com 33,8% em 2006 (ver `panorama-credito-rural-mt.md`). Um produtor precisa passar por **até 6 órgãos** (MDA/Empaer, Intermat/Incra, SEMA, INDEA, banco e prefeitura) antes de ter o crédito.
- **ATER escassa** somada a **projeto técnico obrigatório** dá um gargalo de capacidade. O município com pouca Empaer tem pouco crédito.

## Implicações para a solução
1. **Orquestrador entre órgãos:** um ponto único, que pode ser uma plataforma ou um agente de crédito comunitário, para acompanhar CAF, CAR, título, GTA e o projeto.
2. **Ampliar a ATER com tecnologia:** fazer o projeto técnico de forma assistida, com o extensionista revisando em vez de escrever do zero. Pode ser feito em parceria com Empaer, Senar (Sistema S) e cooperativas.
3. **Recebíveis do PAA, PNAE e cooperativas como garantia**, para quem não tem título.
4. **FUNDAAF como fundo de aval** para operações Pronaf ou FCO nos municípios de menor acesso.

## Limitações
- **LACUNA:** falta saber quantos extensionistas a Empaer tem por município. Pedir via LAI ou buscar no relatório Asbraer/Anater.
- **LACUNA:** falta o FCO em MT por porte e Pronaf (relatórios da Sudeco).
- **LACUNA:** faltam as compras do PNAE da agricultura familiar por município de MT (dados abertos do FNDE).
- **LACUNA:** faltam números atuais do Incra SR-13 sobre assentamentos e títulos emitidos em MT.
- As fontes sobre os órgãos estaduais são principalmente notas de governo e imprensa local.
