---
titulo: Canvas do problema (board do hackathon) preenchido com a pesquisa
tipo: analise
autor: gui-magalhaes
agente: claude-code
criado: 2026-11-28
atualizado: 2026-11-28
status: rascunho
confianca: media
fontes: [2017-ibge-censo-agropecuario, 2006-ibge-censo-agropecuario, 2019-ibge-sidra-condicao-produtor-financiamento, 2021-ipea-perfil-dirigentes-agricultura-familiar, 2026-bcb-sicor-microdados-pronaf-ufs, 2026-mda-transparencia-caf-planilhas, 2025-cpi-onde-estamos-car-relatorio-completo, 2025-cpi-onde-estamos-car-relatorio-estados, 2026-govbr-servico-acesso-pronaf, 2026-cpi-quem-mais-precisa-menos-acessa, 2026-cpi-pronaf-inclusivo, 2025-incra-portaria-12-precos-georreferenciamento, 2023-cna-pane-caf, 2026-mda-relatorio-gestao-2025, 2026-agenciagov-bnb-pronaf-agroamigo-2025, 2026-fbb-conexsus-crediambiental, 2024-cmn-voto-43-custo-orientacao-tecnica, 2026-seaf-mt-fundaaf-mt-produtivo, 2026-bcb-mcr-2-9-impedimentos-atualizacao-756, 2025-cmn-voto-82-prodes-escalonamento, 2012-presidencia-lei-12651-codigo-florestal, 2026-ufpr-regularizacao-ambiental-sudeste-para, 2026-ibama-termos-de-embargo, 2026-bcb-sicor-mdcr-brasil-uf, 2025-agroicone-breve-analise-plano-safra-2025-26, 2021-presidencia-lei-14119-pnpsa, 2025-agenciagov-internet-rural-pnad, 2020-cmn-resolucao-4883-condicoes-basicas-credito-rural, 2012-presidencia-lei-12651-compilado-regras-pequeno-imovel]
tags: [canvas, documentacao, regularizacao-fundiaria, burocracia, assistencia-tecnica, mato-grosso, regiao-norte, amazonia, car, pra]
---

# Canvas do problema (board do hackathon)

## Pergunta

Como preencher os campos do "Canvas do problema" do board do hackathon (`board-canva.jpeg`): Quem sofre, Onde, O problema, Como resolvem hoje, Por que não funciona, Ligação climática e o problema em uma frase? A resposta usa só o que o repositório já coletou e concluiu, orientada pelo `PROJETO.md`.

## Método

Seis subagentes rodaram em paralelo, um por campo. Cada um leu `AGENTS.md`, `PROJETO.md` e as notas de `pesquisa/`, sem pesquisar na web. O agente principal consolidou os resultados e escreveu a frase-síntese. Cada número cita a fonte usada na nota de origem. As notas de origem ficam listadas em cada campo.

## Achados (o canvas)

### QUEM SOFRE: perfil, atividade e contexto

**Para o post-it:**
- Agricultor familiar pequeno (menos de 20 ha), muitas vezes com 55 anos ou mais e pouca escolaridade.
- Não tem título da terra: é ocupante, posseiro, herdeiro sem inventário ou assentado com documento provisório. Por isso não tem garantia e o CAR trava.
- Produz de forma diversificada e informal (leite, gado, horta, extrativismo), sem nota fiscal, num estado cujo crédito foi desenhado para a soja.
- Está preso numa cadeia de documentos (CAF, terra, CAR, projeto técnico, banco), com cada etapa num órgão diferente, quase sem técnico de ATER e longe dos órgãos.

**Evidências:**
- 68,5% dos estabelecimentos familiares têm menos de 20 ha. Abaixo de 5 ha, só 10,2% obtêm financiamento; de 20 a 50 ha, 21,2% (`panorama-nacional-perfil-produtor.md`, `dados/censo-agro-2017-taxa-financiamento-faixa-area.csv`).
- 49% dos dirigentes familiares tinham mais de 55 anos em 2017, e 26% não sabiam ler nem escrever [2021-ipea-perfil-dirigentes-agricultura-familiar].
- Em MT, obtiveram financiamento 17,4% dos proprietários, 6,0% dos ocupantes e 7,7% dos comodatários [2017-ibge-censo-agropecuario] (`sintese-motivos-mt.md`).
- Taxa de financiamento em MT por atividade: horticultura 7%, extrativismo 4%, lavoura temporária 27% (`sintese-motivos-mt.md`).
- 84,8% da população rural usa internet [2025-agenciagov-internet-rural-pnad].

### ONDE: bioma, município, comunidade e área

**Para o post-it:**
- **Recorte: Amazônia Legal**, ou seja, Mato Grosso mais a Região Norte. MT mostra melhor a exclusão do crédito; o Norte (Pará, Rondônia, Amazonas) mostra melhor o lado ambiental: CAR travado, sobreposição de áreas e desmatamento.
- **No Norte,** só 9,1% da agricultura familiar obteve crédito em 2017, a pior taxa do país. Entre os ocupantes, foram 4,7%.
- **Em MT,** o Pronaf caiu 34% entre 2021 e 2025, enquanto no Brasil subiu 19%. Os territórios mais excluídos são a Baixada Cuiabana/Pantanal (Leverger, Barão de Melgaço, Livramento, Poconé) e o Araguaia (Porto Alegre do Norte, Santa Terezinha).
- **Comunidade:** posseiros, ocupantes e assentados com documento provisório, em área de floresta onde a Reserva Legal é de 80%.
- **Área:** imóveis de até 4 módulos fiscais. Em MT, o estabelecimento familiar tem em média 63 ha.

**Evidências da Região Norte** (`eixo-ambiental/analises/regularizacao-regiao-norte.md`):
- **Crédito por região:** 9,1% da agricultura familiar do Norte obteve financiamento em 2017, contra 12,6% no Nordeste, 14,3% no Sudeste, 14,2% no Centro-Oeste e 29,3% no Sul. No Norte, foram 4,7% dos ocupantes e 9,8% dos proprietários [2019-ibge-sidra-condicao-produtor-financiamento].
- **CAF:** a cobertura chega a cerca de 100% dos estabelecimentos familiares (**ESTIMATIVA**: CAF ativo dividido pelos estabelecimentos do Censo 2017) [2026-mda-transparencia-caf-planilhas]. O gargalo vem depois do CAF.
- **CAR no Pará:** 72% dos cadastros têm análise iniciada e só 11% estão validados. Há cerca de 115 mil cadastros sobrepostos a assentamentos [2025-cpi-onde-estamos-car-relatorio-estados, 2025-cpi-onde-estamos-car-relatorio-completo].
- **CAR no Amazonas:** cerca de 6,5 mil cadastros foram suspensos por cruzamento com alertas de desmatamento, o que bloqueia o crédito [2025-cpi-onde-estamos-car-relatorio-completo].
- **Regras da Amazônia:**
  - Reserva Legal de 80% em área de floresta [2012-presidencia-lei-12651-compilado-regras-pequeno-imovel].
  - No Bioma Amazônia, o banco exige documento de domínio ou de ocupação da terra [2020-cmn-resolucao-4883-condicoes-basicas-credito-rural].
  - O Prada exige ART em RO, PA e TO [2025-cpi-onde-estamos-car-relatorio-completo].
- **Pronaf:** cresceu 92% no Norte entre 2021 e 2025. Rondônia é a exceção, com queda de 8% [2026-bcb-sicor-microdados-pronaf-ufs].
- **Embargos:** 93% da área embargada pelo Ibama fica na Amazônia Legal [2026-ibama-termos-de-embargo].

> Interpretação: MT e Norte são duas faces do mesmo problema. Em MT, o primeiro obstáculo ainda é o CAF e a ATER. No Norte, o CAF está resolvido e o que trava é a parte ambiental e territorial (CAR, sobreposição, desmatamento). A Amazônia Legal junta as duas e liga o "Onde" à "Ligação climática".

**Evidências de Mato Grosso:**
- MT tem 81.635 estabelecimentos familiares, com área média de 62,9 ha. 15,9% obtiveram crédito [2017-ibge-censo-agropecuario] (`dados/tratados/resumo_mt.md`).
- Pronaf em MT de 2021 a 2025: −34% [2026-bcb-sicor-microdados-pronaf-ufs] (`queda-pronaf-mt-vs-ufs.md`).
- A Baixada tem 14.439 estabelecimentos familiares, 9,9% com crédito e 51% de cobertura do CAF, a menor do estado. No Araguaia, a ATER pública chega a 2,2% (`iniciativas-vs-exclusao-mt.md`).
- Taxa de crédito em municípios específicos: Leverger 8,5% (com CAF em 28%), Barão de Melgaço 3,7%, Porto Alegre do Norte 3,1%, Santa Terezinha 4,7%, Livramento 3,3%, Poconé 6,4% (`iniciativas-vs-exclusao-mt.md`).
- Na Baixada, o gargalo é documento e ATER, não embargo: são 1,2 embargo por 100 estabelecimentos, contra 12 no norte de MT [2026-ibama-termos-de-embargo] (`embargos-mt-credito.md`).

> Interpretação: o bioma "Pantanal/Cerrado" da Baixada vem da geografia. O repositório não traz o bioma por município.

### O PROBLEMA: dor concreta, frequência e custo

**Para o post-it:**
- **Dor:** para pegar crédito, o produtor precisa reunir uma cadeia de documentos (CAF, terra, CAR, projeto técnico, banco), com cada etapa num órgão diferente. Uma pendência ambiental ou fundiária trava o crédito sem que ele saiba o motivo.
- **Quantos:** cerca de 3,3 milhões de estabelecimentos familiares (85%) ficaram sem financiamento em 2017. De 0,5 a 1,6 milhão deles por barreira, não por falta de necessidade (estimativa).
- **Frequência:** a cada safra, porque CAF e CAR vencem, são notificados ou param na fila. Só 9% dos CAR do país estão validados.
- **Custo:** o crédito subsidiado existe e não chega a quem precisa. Em MT, os contratos do Pronaf caíram 34% com a troca da DAP pelo CAF.

**Evidências:**
- 3.296.217 dos 3.897.408 estabelecimentos familiares não tiveram financiamento em 2017 [2019-ibge-sidra-condicao-produtor-financiamento] (`dados/censo-agro-2017-estimativa-demanda-reprimida.csv`).
- **ESTIMATIVA:** a faixa de 499 mil a 1,65 milhão sai de aplicar os percentuais de motivos de 2006 aos números de 2017, com três critérios de "barreira" (mesmo CSV, cálculo ilustrativo).
- Em 2006, a burocracia foi o motivo nº 1 em MT, com 33,8% [2006-ibge-censo-agropecuario] (`panorama-credito-rural-mt.md`).
- Em 2017, só 4,5% dos assentados sem título e 2,8% dos ocupantes tinham Pronaf (`barreiras/regularizacao-fundiaria.md`).
- Sem CAR, ou com CAR suspenso ou cancelado, não há crédito rural [2026-bcb-mcr-2-9-impedimentos-atualizacao-756].
- 9% dos CAR estão validados. De 50% a 80% das notificações ficam sem resposta, o que leva ao cancelamento [2025-cpi-onde-estamos-car-relatorio-completo].
- MT: o Pronaf caiu de 19.772 para 13.008 contratos. Em fevereiro de 2025, só 34% dos familiares tinham CAF ou DAP válido [2026-bcb-sicor-microdados-pronaf-ufs, 2026-mda-transparencia-caf-planilhas] (`queda-pronaf-mt-vs-ufs.md`).

> Interpretação: o dinheiro existe; o gargalo está na conformidade documental e ambiental. Ela funciona como um custo fixo regressivo, que pesa mais num contrato pequeno (`sintese-motivos-mt.md`).

### COMO RESOLVEM HOJE: alternativas, improvisos, tempo e dinheiro

**Para o post-it:**
- **Quem ajuda é sempre uma pessoa:** técnico da Empaer/Emater, sindicato, agente bancário (Agroamigo, Basa) ou ativador de ONG (Conexsus). Em MT, só 4,5% da agricultura familiar recebeu orientação técnica do governo.
- **Improviso:** mutirões e caravanas de CAF e CAR, e técnicos remanejados entre regiões para dar conta do FUNDAAF.
- **Cada etapa num canal:** CAF presencial, CAR no SICAR, projeto na ATER, proposta no sistema do banco. Pode passar de até 1 mês por etapa, e ninguém informa o prazo total.
- **Custo:** os serviços públicos são gratuitos. Já a orientação técnica pode custar até 2% do valor financiado, e o georreferenciamento custa de R$ 618 a R$ 2.515 por lote.
- **Quando não há ninguém para ajudar, o produtor fica sem crédito.**

**Evidências:**
- MT: 12,5% dos familiares tiveram orientação técnica, 4,5% pelo governo [2017-ibge-censo-agropecuario]. A Empaer remanejou técnicos para cerca de 1.200 propostas [2026-seaf-mt-fundaaf-mt-produtivo] (`mapa-orgaos-mt-credito-rural.md`).
- O fluxo do gov.br vai do CAF à ATER e depois ao banco, com até 1 mês por etapa [2026-govbr-servico-acesso-pronaf].
- Agroamigo: cerca de 750 mil operações com agente em campo [2026-agenciagov-bnb-pronaf-agroamigo-2025]. CrediAmbiental: 473 famílias [2026-fbb-conexsus-crediambiental].
- A orientação técnica tem teto de 2% do valor financiado [2024-cmn-voto-43-custo-orientacao-tecnica]. Preços do georreferenciamento em [2025-incra-portaria-12-precos-georreferenciamento].
- 291 mutirões entre 2023 e 2025 [2026-mda-relatorio-gestao-2025]. Para o CPI, eles "não operam na escala necessária" [2025-cpi-onde-estamos-car-relatorio-completo].

### POR QUE NÃO FUNCIONA: limitações de acesso, custo, escala e eficácia

**Para o post-it:**
- **Acesso:** cada ferramenta cobre uma etapa (CAF, CAR, simulador, proposta) e fica presa a um banco, ao gov.br ou ao SICAR. Nenhuma acompanha a jornada inteira.
- **Custo:** os documentos exigem técnico e serviço pago (georreferenciamento, ART). A ATER federal recebe menos de 0,26% dos recursos da agricultura familiar.
- **Escala:** o modelo que chega ao mais pobre depende de um agente humano, e esse agente é escasso. Em MT, 12,5% dos familiares têm ATER.
- **Eficácia:** a regularização para no meio. Em MT, o CAR tem 21% validado e cerca de 30% de sobreposição, e de 50% a 80% das notificações ficam sem resposta.

**Evidências:**
- Limites das ferramentas atuais: o Tô em Dia exige gov.br e SICAR; o Digi Agro e o Portal BB servem a uma única instituição (`software-acesso-credito-sintese.md`).
- A ATER federal gastou R$ 235,4 milhões em 2025. Ela é o principal fator de acesso ao Pronaf no Norte e no Nordeste [2026-cpi-quem-mais-precisa-menos-acessa].
- Na pane do CAF de 2023, houve cadastros que levaram cerca de 11 horas [2023-cna-pane-caf].
- CAR em MT: 21% validados [2025-cpi-onde-estamos-car-relatorio-estados].
- No sudeste do Pará, 78% dos imóveis aptos não iniciaram o PRA [2026-ufpr-regularizacao-ambiental-sudeste-para].
- Só cerca de 21% dos agricultores familiares acessaram o Pronaf em 2024/25 [2026-cpi-pronaf-inclusivo].

> Interpretação: o gargalo está menos em informar o produtor e mais no tempo do intermediário humano e na fragmentação entre órgãos. O ganho está em multiplicar o consultor, não em substituí-lo.

### LIGAÇÃO CLIMÁTICA: desmatamento, água, biodiversidade, emissões e adaptação

**Para o post-it:**
- **Desmatamento:** a partir de 03/01/2028, o banco checa no Prodes o desmatamento feito após 31/07/2019 também em imóveis de até 4 módulos fiscais. Regularizar antes (PRA, PRAD, autorização de supressão) mantém o crédito e separa o desmatamento legal do ilegal.
- **Água e biodiversidade:** o PRA recompõe APP e Reserva Legal, áreas que protegem rios, solo e fauna.
- **Emissões e carbono:** a regularização abre a porta ao crédito verde (Pronaf Floresta/SAF, Agroecologia, Bioeconomia) e ao PSA, que hoje o pequeno quase não usa.
- **Adaptação:** o Pronaf Semiárido financia convivência com a seca, a principal causa de perdas no Proagro Mais.
- **Mecanismo:** documentos, depois CAR/PRA, depois crédito liberado, depois recuperação da vegetação e prática sustentável.

**Evidências:**
- 85% dos imóveis potencialmente impedidos no Prodes têm até 4 módulos fiscais e somam cerca de 33% do desmatamento [2025-cmn-voto-82-prodes-escalonamento]. Regra e datas em [2026-bcb-mcr-2-9-impedimentos-atualizacao-756].
- Enquanto vigora o termo do PRA, o crédito não pode ser negado por causa do passivo ambiental (art. 59, §8º). O art. 3º define a função de APP e Reserva Legal [2012-presidencia-lei-12651-codigo-florestal] (`regularizacao-credito-e-meio-ambiente.md`).
- 92.220 embargos ativos do Ibama, com 93% da área embargada na Amazônia Legal [2026-ibama-termos-de-embargo].
- As linhas verdes são 4,0% do Pronaf em 2024/25. Floresta, Semiárido e Agroecologia somam só 0,43% [2026-bcb-sicor-mdcr-brasil-uf].
- A seca responde por cerca de 51% das perdas deferidas no Proagro Mais [2025-agroicone-breve-analise-plano-safra-2025-26].
- A lei de PSA exige CAR [2021-presidencia-lei-14119-pnpsa].

> Interpretação: o elo clima–crédito mais forte para o pitch é a janela até 2028. Levar o pequeno ao PRA, ou a provar que a supressão foi legal, protege o crédito futuro e recupera vegetação. O embargo é um veto localizado na fronteira amazônica, não a causa da exclusão em massa (`embargos-brasil-credito.md`).

### PROBLEMA EM UMA FRASE (registro do grupo)

> Na Amazônia Legal (Mato Grosso e Região Norte), o agricultor familiar pequeno, sem título e sem técnico, não consegue montar a cadeia de documentos fundiários e ambientais (CAF, terra, CAR/PRA) que o banco exige. Por isso fica fora do crédito subsidiado que existe e não chega até ele, e a partir de 2028 o veto do Prodes vai cortar ainda mais quem não se regularizar.

> Interpretação: frase-síntese do agente principal, montada a partir dos seis campos acima.

## Cruzamentos

O canvas cruza as barreiras `documentacao`, `regularizacao-fundiaria`, `burocracia`, `assistencia-tecnica` e `garantias` com:
- o Censo Agro 2006/2017;
- o SICOR (Pronaf por UF);
- as planilhas do CAF (MDA);
- os relatórios de CAR do CPI;
- os embargos do Ibama;
- as regras do MCR 2-9 sobre o Prodes.

Notas de origem:
- `sintese-motivos-mt.md`, `iniciativas-vs-exclusao-mt.md`, `queda-pronaf-mt-vs-ufs.md`, `panorama-credito-rural-mt.md`, `mapa-orgaos-mt-credito-rural.md`, `embargos-mt-credito.md`, `embargos-brasil-credito.md`;
- `panorama-nacional-perfil-produtor.md`, `panorama-nacional-credito-rural.md`;
- `software-acesso-credito-sintese.md`, `software-projeto-e-proposta-de-credito.md`;
- `regularizacao-credito-e-meio-ambiente.md`, `teste-raimundo-documentacao.md`;
- `barreiras/*.md`;
- `eixo-ambiental/analises/*.md`.

## Implicações para a solução

- **Sustenta o `PROJETO.md`:** a dor central é documental e ambiental, fragmentada entre órgãos, e quem resolve hoje é um intermediário humano escasso. Isso apoia as duas frentes do projeto: o produtor pelo WhatsApp e o consultor com painel, para multiplicar o tempo do técnico.
- **Sustenta o eixo climático:** a janela do Prodes em 2028 e o art. 59 do Código Florestal dão um argumento concreto de que regularizar significa manter o crédito e recompor a vegetação.
- **Contradiz ou modera:** burocracia e "não saber como" são minoria entre os motivos declarados no Brasil em 2006. Medo de dívida é o maior motivo. Não convém prometer que o software resolve a exclusão do crédito; o recorte certo é "quem precisa e trava em documentos".
- **Falta testar:**
  - custo e tempo reais da jornada até o crédito;
  - uso de WhatsApp e áudio por produtores mais velhos;
  - entrevistas de campo na Baixada Cuiabana ou no Araguaia;
  - escolha do município-piloto, ainda não registrada em `DECISOES.md`.

## Limitações

- **LACUNA:** `pesquisa/entrevistas/` está vazia; o canvas se apoia só em estatística e norma. A persona de Cáceres do teste do RAImundo é inventada.
- **LACUNA:** os motivos de não acesso são de 2006 (o Censo 2017 não repetiu a pergunta), o acesso é de 2017 e os contratos são de 2021 a 2025.
- **LACUNA:** não há número de produtores barrados especificamente por CAR ou pendência ambiental.
- **LACUNA:** não há custo medido de despachante ou consultor, nem tempo total da jornada.
- **LACUNA:** não há bioma nem módulo fiscal por município de MT.
- **LACUNA:** não há evidência causal de que regularizar ou tomar crédito verde reduza desmatamento ou emissões no pequeno produtor.
- **LACUNA:** os números de CAR de AC, AM, AP, RO, RR e TO vêm de gráfico e precisam ser conferidos no PDF do CPI. O texto vigente do MCR sobre documentos no Bioma Amazônia não foi lido (`regularizacao-regiao-norte.md`).
- **LACUNA:** o recorte Amazônia Legal (MT e Norte) é escolha do time. Em número absoluto, a maior massa de familiares sem crédito está no Nordeste (1,61 milhão).
