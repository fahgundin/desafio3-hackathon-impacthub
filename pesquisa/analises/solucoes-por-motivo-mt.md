---
titulo: O que pode ajudar a resolver cada motivo de não acesso ao crédito — Mato Grosso
tipo: analise
autor: fahgundin
agente: claude-code
criado: 2026-11-27
atualizado: 2026-11-27
status: rascunho
confianca: media
fontes: [2026-bcb-sicor-mt, 2026-bcb-sicor-microdados-pronaf-ufs, 2017-ibge-censo-agropecuario, 2006-ibge-censo-agropecuario, 2025-mda-portaria-19-caf, 2026-mda-relatorio-gestao-2025, 2025-govbr-servico-inscricao-caf, 2026-govbr-servico-acesso-pronaf, 2025-cpi-onde-estamos-car, 2025-cpi-onde-estamos-car-relatorio-estados, 2026-bcb-mcr-2-9-impedimentos-atualizacao-756, 2025-interpi-pi-titulacao-terras, 2026-imprensa-mt-car-titulacao-credito, 2024-mt-lei-12386-fundaaf, 2026-seaf-mt-fundaaf-mt-produtivo, 2024-pr-lei-22136-fundo-de-aval-rural, 2025-camara-pl-2213-fgo-pronaf, 2025-pr-fidc-agro-parana, 2025-sdr-rs-feaper-troca-troca, 2025-conab-paa-mt, 2025-agenciagov-contrata-brasil-paa, 2026-empaer-mt-ater, 2025-emater-pa-projetos-credito, 2026-agenciagov-bnb-pronaf-agroamigo-2025, 2025-movimentoeconomico-agroamigo-20-anos, 2026-fbb-conexsus-crediambiental, 2026-mda-minha-ater-digital, 2026-acritica-tecnofam-minha-ater-digital, 2026-cnabrasil-senar-ateg-500-mil, 2025-cnabrasil-senar-conecta-produtor, 2022-brasil61-basa-digital-pronaf-b, 2026-mda-plano-safra-25-26-pronaf-mulher, 2024-sefaz-es-nff-produtor-rural, 2021-receita-lcdpr-perguntas-respostas, 2024-mt-agroindustria-familiar-susaf, 2026-imprensa-inadimplencia-pronaf, 2026-agenciagov-desenrola-rural-relancamento, 2025-bcb-proagro-resumo-instrucoes, 2026-mda-simulador-credito-pronaf, 2025-agenciagov-internet-rural-pnad, 2025-mobiletime-tic-domicilios-2025, 2026-imprensa-ce-pronaf-crescimento-agroamigo]
tags: [solucoes, mato-grosso, burocracia, documentacao, regularizacao-fundiaria, garantias, assistencia-tecnica, desenho-produto, aversao-risco-banco, endividamento, educacao-financeira, discriminacao, comercializacao, informalidade]
---

> Complemento de `sintese-motivos-mt.md`. Aquela nota explica **por que** o agricultor familiar de MT não acessa crédito; esta reúne **o que pode ajudar** em cada motivo. Para cada um, separa o que já existe (com fonte), o que falta em MT e as ideias para o hackathon. As ideias estão sempre marcadas como `> Interpretação:`.

## Pergunta
Para cada motivo de não acesso ao crédito em MT, que instrumentos (públicos, privados ou comunitários) já existem, quais têm evidência de resultado, o que falta em MT e onde uma solução do hackathon pode entrar?

## Método
- Cruzamento das análises do repositório:
  - `sintese-motivos-mt.md` (os motivos);
  - `boas-praticas-estaduais-credito-af.md` (outros estados);
  - `plataformas-existentes-pequeno-produtor.md` (gui-magalhaes; plataformas e lacunas de mercado);
  - `regulamentacao-estadual-mt.md` e `mapa-orgaos-mt-credito-rural.md`.
- Nenhuma busca nova foi feita para esta nota. Toda afirmação factual cita uma ficha existente em `pesquisa/fontes/`.
- **Evidência:** quase nenhum programa citado tem avaliação de impacto independente. "Resultado" quer dizer o número divulgado pelo próprio operador, salvo indicação.

## Achados — motivo por motivo

### 1. Burocracia e documentação (CAF, CAR, papéis, órgãos)
**O problema em uma linha:** até 6 órgãos antes do banco. Só 34% dos estabelecimentos familiares de MT tinham CAF ou DAP válido em fev/2025 [2026-bcb-sicor-microdados-pronaf-ufs], e só 21% do CAR está validado [2025-cpi-onde-estamos-car-relatorio-estados].

| O que ajuda | Onde já existe | Resultado / evidência | Em MT? |
|---|---|---|---|
| Inscrição no CAF gratuita, com validação automática (Receita, CNIS, Incra) | CAF 3.0, MDA, desde mar/2025 [2026-mda-relatorio-gestao-2025, 2025-mda-portaria-19-caf] | Melhora o lado do governo. Para o agricultor, a inscrição continua presencial e em duas etapas [2025-govbr-servico-inscricao-caf] | Sim, mas cerca de 34 mil estabelecimentos familiares seguem sem CAF (**ESTIMATIVA**) [2026-bcb-sicor-microdados-pronaf-ufs] |
| Análise automatizada do CAR e retificação com aceite | ES (65% validado), SP, MS [2025-cpi-onde-estamos-car-relatorio-estados] | A automação acelera, mas a validação para quando há sobreposição a corrigir [2025-cpi-onde-estamos-car] | MT tem automação; 30% dos cadastros têm sobreposição |
| Mutirões de documentação, com entrega conjunta do CAR | PI titula e entrega o CAR junto [2025-interpi-pi-titulacao-terras] | Mais de 10 mil famílias em 3 anos | Não há mutirão estadual de CAF/CAR documentado |
| Nota fiscal do produtor no celular, sem certificado digital | NFF da Sefaz-ES [2024-sefaz-es-nff-produtor-rural] | Elimina um custo clássico; vale desde jan/2025 no ES | **LACUNA:** não verificado em MT |
| Checklist único "o que falta para pedir crédito" | Não encontrado. O gov.br descreve etapas sequenciais com espera de até 1 mês cada [2026-govbr-servico-acesso-pronaf] | — | Não |

> Interpretação — ideias para o hackathon:
> - **"Navegador de prontidão para crédito"**: o agricultor (ou o técnico, por ele) informa CPF, município e o que produz. A ferramenta devolve o que falta (CAF? CAR com pendência? título?), em qual órgão resolver, com qual documento e em que ordem. Rodaria pelo celular e WhatsApp, porque 85% da população rural usa internet, mas só 15% dos domicílios rurais têm computador [2025-agenciagov-internet-rural-pnad, 2025-mobiletime-tic-domicilios-2025].
> - **Mutirão de CAF e CAR com data-limite:** a exigência do Prodes chega aos imóveis de até 4 módulos fiscais em 03/01/2028 [2026-bcb-mcr-2-9-impedimentos-atualizacao-756]. Há uma janela de cerca de 2 anos para regularizar antes que o problema piore.
> - **Métrica de sucesso:** cobertura de CAF válido sobre os estabelecimentos familiares, por município (dado público do MDA, já baixado em `pesquisa/dados/mda/`).

### 2. Terra e garantia (sem título, sem bem para dar em garantia)
**O problema em uma linha:** ocupantes têm 6% de acesso e proprietários 17%. Entre os ocupantes, 25% citavam falta de garantia em 2006 [2017-ibge-censo-agropecuario, 2006-ibge-censo-agropecuario].

| O que ajuda | Onde já existe | Resultado / evidência | Em MT? |
|---|---|---|---|
| **Titulação em escala**, gratuita e registrada | Interpi (PI) [2025-interpi-pi-titulacao-terras] | Mais de 10 mil famílias em 3 anos, em 197 de 224 municípios | Intermat: 551 escrituras rurais em 2026 [2026-imprensa-mt-car-titulacao-credito] |
| **Fundo de aval público** | PR, Lei 22.136/2024 [2024-pr-lei-22136-fundo-de-aval-rural]; FGO-Pronaf federal em tramitação [2025-camara-pl-2213-fgo-pronaf] | PR: **sem convênio em vigor em 2024**, ou seja, a lei não bastou. FGO: situação não confirmada | O FUNDAAF permite garantias, mas não opera como aval [2024-mt-lei-12386-fundaaf] |
| **Garantia coletiva ou intermediada** (entidade, cooperativa, integradora) | Troca-Troca/FEAPER-RS [2025-sdr-rs-feaper-troca-troca]; FIDC Agro Paraná [2025-pr-fidc-agro-parana] | RS: 15,5 mil agricultores. PR: R$ 261 mi no 1º fundo | Não |
| **Aval solidário em grupo e agente na ponta** | Agroamigo/BNB [2025-movimentoeconomico-agroamigo-20-anos] | Cerca de 750 mil operações em 2025 [2026-agenciagov-bnb-pronaf-agroamigo-2025] | Não. O BNB não atua em MT |
| **Recebíveis de compra pública como lastro** | PAA da Conab em MT [2025-conab-paa-mt]; Contrata+Brasil [2025-agenciagov-contrata-brasil-paa] | PAA-MT: R$ 80 mi, 215 organizações (2023–2025). **Nenhuma fonte mostra banco aceitando o contrato como garantia** | Existe compra, não existe o vínculo com o crédito |

> Interpretação — ideias para o hackathon:
> - **FUNDAAF como fundo de aval de verdade:** o caso do PR mostra que o gargalo é o **convênio com o banco** (regras de acionamento, cobertura, quem honra). Uma proposta concreta seria uma minuta de regras de acionamento e um piloto com um banco ou cooperativa em 1 ou 2 municípios da Baixada Cuiabana.
> - **"Contrato de venda vira garantia":** registrar contratos do PAA, do PNAE e de cooperativas como histórico de renda e recebível cedível ao banco. **Falta validar com bancos se aceitam.**
> - **Rever a exigência de título no FUNDAAF:** aceitar declaração de posse, CCU do assentamento ou CAR como alternativa, para que o instrumento de inclusão não exclua justamente quem precisa dele.

### 3. Assistência técnica (sem técnico, sem projeto)
**O problema em uma linha:** só 12,5% dos estabelecimentos familiares de MT recebiam orientação técnica (4,5% pública). Onde há mais ATER, o acesso ao crédito é quase o dobro (21% contra 13%, r = 0,34) [2017-ibge-censo-agropecuario].

| O que ajuda | Onde já existe | Resultado / evidência | Em MT? |
|---|---|---|---|
| **Agente de crédito que vai à propriedade** | Agroamigo (BNB) [2025-movimentoeconomico-agroamigo-20-anos] | Escala de cerca de 750 mil operações. A própria fonte diz que o agente é o que segura a inadimplência e que o app não o substitui | Não |
| **Ativadores comunitários pagos por meta** | CrediAmbiental/Conexsus [2026-fbb-conexsus-crediambiental] | R$ 4 mi para 473 famílias; escala pequena | Não aparece em MT |
| **Meta de projetos de crédito para a ATER estadual** | Emater-PA, "Acelera Ater" [2025-emater-pa-projetos-credito] | Cerca de 1.200 famílias e R$ 45 mi em 8 meses; confiança baixa | A Empaer faz projetos do FUNDAAF, sem meta pública de Pronaf [2026-empaer-mt-ater] |
| **ATER privada ou paraestatal em escala** | ATeG/Senar [2026-cnabrasil-senar-ateg-500-mil]; Conecta Produtor [2025-cnabrasil-senar-conecta-produtor] | Mais de 500 mil propriedades e 7.500 técnicos, sem recorte de agricultura familiar | Senar atua em MT; **LACUNA:** alcance na AF de MT |
| **ATER digital** | Minha ATER Digital (MDA) [2026-mda-minha-ater-digital] | Voltada a extensionistas; não monta proposta de crédito [2026-acritica-tecnofam-minha-ater-digital] | Disponível, sem módulo de crédito |
| **Consultor que monta a proposta no campo com tablet** | Basa Digital, Pronaf B [2022-brasil61-basa-digital-pronaf-b] | Cerca de 400 operações em RR (dado de 2022) | **LACUNA:** atuação do Basa em MT |

> Interpretação — ideias para o hackathon:
> - **Ferramenta para o intermediário, não só para o agricultor:** o tempo do técnico ou agente para montar cada proposta é o gargalo. Um "copiloto de projeto" (cadastro, checklist de documentos, minuta do projeto técnico e da proposta no formato do banco) pode multiplicar o que cada extensionista da Empaer produz. A conclusão do gui-magalhaes vai na mesma linha: nenhuma plataforma encontrada ajuda a montar a proposta.
> - **Agentes comunitários de crédito em MT:** jovens rurais ou lideranças de associações, treinados e remunerados por proposta aprovada, como no modelo Conexsus, em parceria com Empaer e cooperativas.
> - **Métrica de sucesso:** propostas montadas por técnico por mês; tempo entre o primeiro contato e a liberação.

### 4. Produto e sistema financeiro feitos para outro produtor
**O problema em uma linha:** o Pronaf tem 38% dos contratos e 4% do valor em MT. Horticultura tem 7% de acesso e extrativismo 4%. O Pronaf Mulher teve 40 contratos em 2025 [2026-bcb-sicor-mt, 2017-ibge-censo-agropecuario].

| O que ajuda | Onde já existe | Resultado / evidência | Em MT? |
|---|---|---|---|
| **Busca ativa para linhas de inclusão** | Pronaf Mulher com limite ampliado no Brasil [2026-mda-plano-safra-25-26-pronaf-mulher] | +106% no Brasil; mulheres com 41% das operações | MT: 40 contratos em 2025. Sem programa estadual de busca ativa |
| **Microcrédito orientado de pequeno valor** | Agroamigo e Pronaf B [2025-movimentoeconomico-agroamigo-20-anos] | Escala no Nordeste. CE com Pronaf +52% em 12 meses, causa não isolada [2026-imprensa-ce-pronaf-crescimento-agroamigo] | O Grupo B só aparece em MT em 2025 (739 contratos) [2026-bcb-sicor-mt] |
| **Cooperativas de crédito** | Sicoob e Cresol (ver `plataformas-existentes-pequeno-produtor.md`) | Capilaridade grande, mas ticket médio de cerca de R$ 150 mil, acima do agricultor familiar típico | Cooperativas financiaram 16% dos estabelecimentos atendidos em MT em 2017 [2017-ibge-censo-agropecuario] |
| **Registro sanitário simplificado** (abre a venda formal e a comprovação de renda de quem processa) | SUSAF-MT, Lei 12.387/2024, Lei 13.460/2026 [2024-mt-agroindustria-familiar-susaf] | **LACUNA:** quantos municípios de MT aderiram | Existe; adesão desconhecida |
| **Registro simples de receitas e despesas** (histórico para quem é informal) | Nada gratuito em escala fora da ATeG. LCDPR facultativo abaixo de R$ 4,8 mi [2021-receita-lcdpr-perguntas-respostas] | — | Não |

> Interpretação — ideias para o hackathon:
> - **Campanha de busca ativa para o Pronaf Mulher e o Grupo B em MT**, usando a lista de municípios com mais estabelecimentos dirigidos por mulheres (Censo 2017, SIDRA 6753, já baixada) e os de menor acesso. É barato e o produto já existe; falta quem ofereça.
> - **"Caderneta digital do produtor"** no celular: vendas, despesas e fotos de notas que gerem um histórico simples para o técnico e o banco. Atende produção diversificada (horta, fruta, leite, extrativismo), que o banco não sabe avaliar. **Hipótese:** falta testar se os bancos aceitam.

### 5. Medo de dívida, inadimplência anterior e risco climático
**O problema em uma linha:** 33% dos estabelecimentos de até 10 ha citavam medo de dívida. A inadimplência anterior bloqueia novos créditos (9% entre assentados) [2006-ibge-censo-agropecuario]. Ainda assim, o Pronaf tem inadimplência baixa: cerca de 3% no BB, contra cerca de 7% no agro, segundo a imprensa [2026-imprensa-inadimplencia-pronaf].

| O que ajuda | Onde já existe | Resultado / evidência | Em MT? |
|---|---|---|---|
| **Renegociação com desconto** | Desenrola Rural [2026-agenciagov-desenrola-rural-relancamento] | Mais de 500 mil atendidos e R$ 23 bi renegociados desde 2025 | Vale em MT. **LACUNA:** quantos foram atendidos em MT |
| **Seguro embutido no custeio** | Proagro Mais [2025-bcb-proagro-resumo-instrucoes] | Exige nota fiscal, coordenadas, datas do Zarc e vistoria | Vale em MT, mas depende de registros que o pequeno não tem |
| **Anistia ou desconto em perda climática** | Troca-Troca/FEAPER-RS [2025-sdr-rs-feaper-troca-troca] | 15,5 mil agricultores (parcela transgênica) | Não |
| **Simulador para entender parcela e juros antes de pedir** | Simulador do Pronaf (MDA) [2026-mda-simulador-credito-pronaf] | Informativo; não inicia o pedido; sem dado de uso | Disponível |
| **Primeiro crédito pequeno para construir confiança** | Pronaf B / Agroamigo | Ver eixo 4 | Grupo B só desde 2025 em MT |

> Interpretação — ideias para o hackathon:
> - **"Simulador do pior cenário":** mostrar ao agricultor quanto ele paga se a safra der certo, se der metade ou se perder tudo com Proagro, em linguagem simples e com áudio. Ataca o medo com informação, não com convencimento.
> - **Encaminhar para o Desenrola Rural** quem tem dívida antiga, como etapa do navegador do eixo 1, já que a inadimplência anterior trava tudo depois.
> - **Registro automático de plantio** (data, coordenadas, foto, nota) para cumprir as exigências do Proagro. É uma lacuna já apontada em `plataformas-existentes-pequeno-produtor.md`.

### 6. Território: exclusão concentrada (Baixada Cuiabana, Pantanal, Araguaia)
**O problema em uma linha:** nesses territórios, 3% a 6% dos estabelecimentos familiares tinham crédito em 2017, contra 28% a 41% no norte de MT [2017-ibge-censo-agropecuario].

> Interpretação — ideias para o hackathon:
> - **Começar o piloto onde a exclusão é maior:** os eixos 1 a 5 aplicados juntos num território, por exemplo N. S. do Livramento, Poconé ou Barão de Melgaço. É lá que a diferença aparece mais rápido e onde a história para o pitch é mais forte.
> - **Aprender com o norte de MT:** entender por que Figueirópolis D'Oeste, Brasnorte e Colíder têm 30% a 40% de acesso (cooperativas? lotes titulados? cadeia do leite?) e o que dá para transferir. **LACUNA:** falta pesquisa qualitativa.
> - **As iniciativas existentes chegam menos a esses territórios:** nos municípios de menor acesso ao crédito, as medianas são ATER de 6,8% (contra 16,3%), CAF de 42% (contra 62%) e PNAE da AF de 16% (contra 28%). Cada território tem um gargalo próprio: na Baixada é documental (menor CAF) e no Araguaia são ATER e mercado (ATER pública de 2,2% e PNAE fraco). Ver `iniciativas-vs-exclusao-mt.md`, que lista os **municípios esquecidos**.
> - A comparação de municípios 2017 × 2020–2026 (subagente A, em andamento) vai mostrar se esses territórios continuam excluídos.

### 7. "Outro motivo" (30% em MT) e desconhecimento
**O problema em uma linha:** quase um terço dos motivos de 2006 não está identificado, e esses dados já têm 20 anos [2006-ibge-censo-agropecuario].

> Interpretação:
> - **Entrevistas de campo** com 15 a 30 agricultores de 2 territórios contrastantes (Baixada e norte) são a solução de pesquisa mais barata para descobrir o "outro motivo" atual e validar as hipóteses acima. Usar a pasta `pesquisa/entrevistas/` (anonimizadas, conforme o AGENTS.md).
> - Perguntas-chave: já tentou crédito? onde parou? quem ajudou? o que o banco pediu? tem CAF, CAR e título? por que não tentou de novo?

## Cruzamentos — mapa motivo × solução

| Solução (ideia) | Burocracia | Terra/garantia | ATER | Produto | Medo/dívida | Território |
|---|---|---|---|---|---|---|
| Navegador de prontidão para crédito | ●●● | ●● | ● | ● | ●● (encaminha ao Desenrola) | ● |
| Copiloto de projeto para o técnico/agente | ●● | | ●●● | ●● | ● | ● |
| Agentes comunitários de crédito | ●● | ● | ●●● | ●● | ●● | ●●● |
| FUNDAAF como fundo de aval + piloto bancário | | ●●● | | ● | ● | ●● |
| Contrato de venda (PAA, PNAE, cooperativa) como lastro | | ●● | | ●● | ● | ● |
| Caderneta digital do produtor | ● | ● | ● | ●●● | ● | |
| Mutirão CAF/CAR antes de 2028 | ●●● | ●● | | | | ●● |
| Busca ativa Pronaf Mulher / Grupo B | ● | | ● | ●●● | ●● | ●● |
| Simulador do pior cenário | | | | ● | ●●● | |

●●● ataca diretamente · ●● ajuda bastante · ● ajuda indiretamente (avaliação do time, não medida)

> Interpretação: as ideias com mais cobertura são o **navegador** e os **agentes comunitários**. As duas atacam o **processo**, que é o eixo dominante em MT. As experiências que funcionaram em escala (Agroamigo, titulação do PI) combinam **um humano na ponta** com **processo simplificado**. Para o hackathon, uma combinação natural seria uma **ferramenta digital (navegador + copiloto) operada por agentes comunitários**, com piloto num território da Baixada Cuiabana.

## Implicações para a solução
1. **Atacar o processo é o que mais rende em MT.** Baixar juros, como fazem PR e SC, beneficia quem já acessa.
2. **A tecnologia deve servir ao intermediário humano.** Ela não substitui o agente: o próprio Agroamigo afirma que o app não substitui o agente [2025-movimentoeconomico-agroamigo-20-anos].
3. **Canal:** celular e WhatsApp, offline-first e com áudio.
4. **Há uma janela temporal:** a exigência ambiental para pequenos começa em 03/01/2028.
5. **Medir com dados públicos:** CAF válido por município (MDA), contratos Pronaf por município (SICOR) e linhas de inclusão em MT.

## Limitações
- As ideias marcadas como `> Interpretação:` são hipóteses do time. Nenhuma foi testada com agricultores ou bancos.
- A maioria das evidências de "resultado" vem do próprio operador (notas de governo e de empresas), não de avaliação independente.
- **LACUNA:** atuação do Basa, do Senar e do Sicredi com a agricultura familiar de MT; adesão dos municípios ao SUSAF-MT; atendimentos do Desenrola Rural em MT.
- **LACUNA:** aceitação, pelos bancos, de contratos de venda e de cadernetas como comprovação de renda ou garantia. É a validação mais importante a fazer com gerentes de banco e de cooperativa.
