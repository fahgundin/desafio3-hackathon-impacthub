---
titulo: Síntese — por que o agricultor familiar de Mato Grosso não acessa crédito
tipo: analise
autor: fahgundin
agente: claude-code
criado: 2026-11-27
atualizado: 2026-11-27
status: revisao
confianca: media
fontes: [2006-ibge-censo-agropecuario, 2017-ibge-censo-agropecuario, 2024-ibge-pam-ppm, 2026-bcb-sicor-mt, 2026-bcb-sicor-microdados-pronaf-ufs, 2025-mda-portaria-19-caf, 2022-cna-fim-emissao-dap, 2023-cna-pane-caf, 2025-cmn-voto-35-fim-dap, 2026-bcb-mcr-2-9-impedimentos-atualizacao-756, 2025-cpi-onde-estamos-car, 2025-cpi-onde-estamos-car-relatorio-estados, 2026-imprensa-mt-car-titulacao-credito, 2024-mt-lei-12386-fundaaf, 2026-seaf-mt-fundaaf-mt-produtivo, 2026-empaer-mt-ater, 2024-pr-lei-22136-fundo-de-aval-rural, 2026-agenciagov-bnb-pronaf-agroamigo-2025, 2026-mda-plano-safra-25-26-pronaf-mulher, 2026-imprensa-inadimplencia-pronaf, 2025-sdr-rs-feaper-troca-troca, 2026-agenciagov-desenrola-rural-relancamento]
tags: [sintese, mato-grosso, burocracia, garantias, regularizacao-fundiaria, documentacao, assistencia-tecnica, desenho-produto, aversao-risco-banco, endividamento, discriminacao]
---

> Documento-síntese para o pitch. Os detalhes e os números completos estão em: `panorama-credito-rural-mt.md`, `regulamentacao-estadual-mt.md`, `mapa-orgaos-mt-credito-rural.md`, `queda-pronaf-mt-vs-ufs.md`, `boas-praticas-estaduais-credito-af.md` e `pesquisa/barreiras/`.

## Pergunta
Por que a maioria dos agricultores familiares de MT não acessa crédito? Como os motivos se combinam?

## Método
Esta síntese junta três camadas de dados, de épocas diferentes, mais a leitura das regras e órgãos:
1. **Motivo declarado:** Censo Agro 2006, o único censo que publicou essa pergunta [2006-ibge-censo-agropecuario].
2. **Acesso por perfil de estabelecimento:** Censo Agro 2017 [2017-ibge-censo-agropecuario].
3. **Contratos recentes:** BCB/SICOR, 2020–2026 [2026-bcb-sicor-mt, 2026-bcb-sicor-microdados-pronaf-ufs].
4. **Regras e órgãos**, em fichas próprias.

Os trechos marcados como `> Interpretação:` são leitura do time e não constam das fontes.

## Achados

### 0. Ponto de partida
- Em 2017, só **17%** dos estabelecimentos de MT obtiveram financiamento. Entre os familiares, 15,9% [2017-ibge-censo-agropecuario].
- Entre 2021 e 2025, os contratos de Pronaf em MT caíram **34%**, a **pior variação do país**. No mesmo período, o Brasil cresceu 19% [2026-bcb-sicor-microdados-pronaf-ufs].
- Motivos declarados em 2006 por quem precisava de crédito em MT: **burocracia 34%** (o dobro do Brasil), outro motivo 30%, medo de dívida 23%, inadimplência anterior 7%, falta de garantia 5% e "não sabe como" 2% [2006-ibge-censo-agropecuario].

### 1. Burocracia: muitos órgãos e documentos antes de chegar ao banco
- Antes do banco, o agricultor precisa reunir:
  - **CAF**, sem o qual não há Pronaf. O cadastro vale 3 anos e é cruzado com Receita, CNIS e Incra; qualquer inconsistência o bloqueia [2025-mda-portaria-19-caf].
  - **Documento da terra**, emitido pelo Intermat ou pelo Incra.
  - **CAR** na SEMA-MT.
  - **Ausência de supressão de vegetação** após 31/07/2019 sem autorização. Para imóveis de até 4 módulos fiscais, a verificação começa em 03/01/2028 [2026-bcb-mcr-2-9-impedimentos-atualizacao-756].
  - **Projeto técnico**, em geral feito pela Empaer.
  - **GTA e registro sanitário** no INDEA, para quem vende produto animal ou processado.
- Em MT, essas etapas travam mais que em outros estados:
  - só **21%** do CAR está validado, contra 65% no ES; cerca de 30% dos cadastros têm sobreposição [2025-cpi-onde-estamos-car, 2025-cpi-onde-estamos-car-relatorio-estados];
  - em 2026, o Intermat entregou só 551 escrituras rurais [2026-imprensa-mt-car-titulacao-credito].
- **Transição DAP → CAF.** A emissão de DAP acabou em 31/10/2022, o CAF teve falhas em 2023 e a última DAP venceu em jun/2025 [2022-cna-fim-emissao-dap, 2023-cna-pane-caf, 2025-cmn-voto-35-fim-dap].
  - Em fev/2025, só **34%** dos estabelecimentos familiares de MT tinham CAF ou DAP válido. É a 5ª menor cobertura do país; a média nacional era 77% [2026-bcb-sicor-microdados-pronaf-ufs].
  - O Pronaf de MT se descola do Brasil a partir do 2º semestre de 2023 e atinge o mínimo no 1º semestre de 2025.
  - **ESTIMATIVA:** cerca de 34 mil estabelecimentos familiares de MT continuam sem CAF.
  - O teste entre as UFs é **inconclusivo**: a correlação é fraca e há contraexemplos, como SP, RJ e GO. A transição explica *parte* da queda, não toda (ver `queda-pronaf-mt-vs-ufs.md`).
> Interpretação: a burocracia funciona como um custo fixo e regressivo. Pesa pouco num contrato de R$ 2 milhões e muito num de R$ 20 mil. Em MT, a fronteira agrícola (terras devolutas, assentamentos em disputa, passivo ambiental) faz as etapas de terra e ambiente travarem mais que em estados de ocupação antiga.

### 2. Terra e garantia: o problema de quem não é dono

| Condição do produtor (MT, 2017) | Obteve financiamento |
|---|---|
| Proprietário | 17,4% |
| Assentado sem título definitivo | 14,8% |
| Comodatário | 7,7% |
| Ocupante | **6,0%** |

- Em 2006, **25% dos ocupantes** que precisavam de crédito citaram falta de garantia, contra 3% dos proprietários [2006-ibge-censo-agropecuario].
- Sem título, o produtor não tem garantia para oferecer e ainda tem dificuldade de fazer o CAR. A falta do título trava duas exigências ao mesmo tempo.
- **Contradição estadual:** o FUNDAAF exige título ou certidão do Intermat, e o Desenvolve Rural exige CAR [2024-mt-lei-12386-fundaaf]. Os instrumentos de inclusão pedem justamente o que os excluídos não têm.
- **Alternativas** (aval coletivo, penhor de safra, recebíveis do PAA e do PNAE, fundo de aval) quase não aparecem em MT.
  - Alerta vindo do PR: o fundo de aval estadual terminou 2024 sem convênio com bancos em vigor [2024-pr-lei-22136-fundo-de-aval-rural]. Ter a lei não basta.

### 3. Assistência técnica: sem técnico não há projeto, e sem projeto não há crédito
- Em 2017, só **12,5%** dos estabelecimentos familiares de MT receberam orientação técnica, e **4,5%** do governo. No Brasil, os números foram 18,2% e 7,9% [2017-ibge-censo-agropecuario].
- Nos municípios de MT com mais ATER, o acesso médio ao crédito foi de **21%**. Nos de menos ATER, **13%** (r = 0,34).
- Para cerca de 1.200 propostas do FUNDAAF 2026, a Empaer precisou realocar técnicos entre regiões [2026-seaf-mt-fundaaf-mt-produtivo, 2026-empaer-mt-ater].
> Interpretação: a correlação não prova causa, porque cooperativas fortes podem gerar as duas coisas. Mas o mecanismo é plausível. Os modelos que chegaram aos mais pobres em outros estados têm um agente na ponta: o Agroamigo, do BNB, fez cerca de 750 mil operações em 2025 [2026-agenciagov-bnb-pronaf-agroamigo-2025].

### 4. Um sistema financeiro desenhado para outro produtor
- Soja, milho e algodão são **96%** do valor das lavouras de MT [2024-ibge-pam-ppm].
- Em 2025, o Pronaf ficou com 38% dos contratos e só **4% do valor**. As operações sem programa ficaram com 82% do valor, com média de cerca de R$ 2 milhões por contrato [2026-bcb-sicor-mt].
- Acesso ao crédito por atividade principal (2017):

| Atividade | Acesso |
|---|---|
| Lavouras temporárias | 27% |
| Pecuária | 16% |
| Lavouras permanentes | 10% |
| Horticultura | **7%** |
| Floresta nativa e extrativismo | 4% |

- **Linhas de inclusão quase sem uso em MT** [2026-bcb-sicor-mt]:
  - **Pronaf Mulher: 40 contratos em 2025.** MT tem cerca de 15 mil estabelecimentos familiares dirigidos por mulheres, e no Brasil as mulheres já têm 41% das operações do Pronaf [2026-mda-plano-safra-25-26-pronaf-mulher].
  - Pronaf Agroindústria: menos de 10 contratos por ano.
  - Pronaf Agroecologia: menos de 5 por ano.
> Interpretação: analisar um contrato custa quase o mesmo para R$ 20 mil ou R$ 2 milhões, então a agência tem pouco incentivo para buscar o pequeno. Produção diversificada e informal, sem nota nem registro sanitário, é difícil de avaliar. Uma linha com boas regras e uso quase nulo indica falta de oferta ativa, não falta de produto.

### 5. Medo de dívida e inadimplência
- O medo de contrair dívida foi citado por 23% em MT e 43% no Brasil. Sobe para **33%** nos estabelecimentos de até 10 ha [2006-ibge-censo-agropecuario].
- A inadimplência anterior bloqueia novos créditos: 7% em MT e 9% entre os assentados.
- A inadimplência do Pronaf é baixa: cerca de 3% no BB, contra cerca de 7% no agro em geral [2026-imprensa-inadimplencia-pronaf] (confiança baixa).
> Interpretação: o medo é racional para quem não tem reserva nem seguro, mas funciona mais como **autoexclusão** do que como risco real para o banco. O que reduz o medo: parcelas ajustadas à safra, seguro embutido, valores iniciais pequenos (o microcrédito Grupo B só aparece em MT em 2025), anistia em perda climática, como no Troca-Troca do RS [2025-sdr-rs-feaper-troca-troca], e renegociação, como o Desenrola Rural [2026-agenciagov-desenrola-rural-relancamento].

### 6. Geografia: onde a exclusão se concentra
Municípios com 300 ou mais estabelecimentos familiares, em 2017 [2017-ibge-censo-agropecuario]:

| Região | Exemplos | Estabelecimentos familiares com crédito |
|---|---|---|
| Baixada Cuiabana e Pantanal | N. S. do Livramento, Barão de Melgaço, Poconé, Chapada | 3% a 6% |
| Araguaia | Porto Alegre do Norte, Santa Terezinha | 3% a 5% |
| Norte | Figueirópolis D'Oeste, Brasnorte, Colíder, Nova Canaã do Norte | 28% a 41% |

> Interpretação: o norte foi colonizado com lotes titulados, cooperativas e cadeias de leite e gado organizadas. A Baixada tem ocupação tradicional antiga, pouca documentação da terra e comunidades tradicionais. O Araguaia tem histórico de conflito fundiário. A geografia resume os eixos anteriores: onde faltam título, técnico e cooperativa, falta crédito.
>
> Hipótese aberta (subagente B): MT e RO, as únicas UFs fora do Sul com queda no Pronaf, são fronteira amazônica, onde as regras ambientais do crédito pesam mais. Teste possível: comparar os municípios de MT no bioma Amazônia com os do Cerrado.

## Cruzamentos — como os motivos se encadeiam

```
Sem título da terra ──► sem garantia ──────────────────┐
        │                                              │
        └──► CAR travado ──► impedimento ambiental ────┤
                                                       ├──► SEM CRÉDITO
Sem CAF (34% de cobertura em 2025) ──► fora do Pronaf ─┤
                                                       │
Sem técnico (12,5% com ATER) ──► sem projeto ──────────┤
                                                       │
Produção diversificada/informal ──► banco não avalia, ─┤
  sem nota para comprovar renda                        │
                                                       │
Medo de dívida / inadimplência anterior ──► nem tenta ─┘
```

> Interpretação: basta um elo falhar para o crédito não sair. O mais excluído costuma acumular vários: é pequeno, sem título, com produção diversificada, longe da cidade e sem técnico. Atacar um elo só, por exemplo baixando juros como fazem PR e SC, tende a ter pouco efeito sobre quem está fora.

## Implicações para a solução
> O detalhamento, motivo por motivo (o que já existe, o que falta em MT, ideias e matriz), está em `solucoes-por-motivo-mt.md`.

1. **Atacar o processo, não só o produto.** Um "navegador" que acompanhe a cadeia CAF → terra → CAR → projeto → banco, com um agente humano ou comunitário na ponta.
2. **Garantia para quem não tem título:** aval coletivo, recebíveis de compras públicas e cooperativas, e o FUNDAAF operando como fundo de aval com convênio bancário de verdade.
3. **Escalar a ATER para projetos de crédito:** projeto técnico assistido por tecnologia, com o extensionista revisando em vez de escrever do zero.
4. **Mutirão de CAF e CAR** para os cerca de 34 mil estabelecimentos familiares sem CAF, antes que a exigência ambiental chegue aos pequenos, em jan/2028.
5. **Busca ativa para as linhas paradas**, como Pronaf Mulher, Agroindústria e Grupo B.
6. **Território piloto:** Baixada Cuiabana ou Araguaia, onde a exclusão é maior.

## Limitações
- **As camadas de dados são de épocas diferentes:** motivos de 2006, acesso de 2017 e contratos de 2020 a 2026. A cadeia acima é uma síntese coerente, mas não foi medida de uma só vez.
- O SICOR conta contratos, não pessoas. A API e os microdados divergem em cerca de 7%, com a mesma tendência.
- "Outro motivo" responde por 30% em MT e é uma caixa-preta. **LACUNA:** é preciso fazer entrevistas de campo para atualizar os motivos. A pasta `pesquisa/entrevistas/` já existe para isso.
- A comparação entre municípios de 2017 e hoje está em andamento (subagente A).
