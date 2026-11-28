---
titulo: "Software público, código aberto e APIs: o que já ocupa a jornada até o crédito e o que um protótipo pode reaproveitar"
tipo: analise
autor: cuasare
agente: claude-code
criado: 2026-11-28
atualizado: 2026-11-28
status: rascunho
confianca: media
fontes: [2026-mgi-meu-imovel-rural-to-em-dia, 2026-govbr-servico-to-em-dia, 2026-mgi-meu-imovel-rural-nova-versao, 2026-mda-simulador-pronaf-ferramenta, 2026-mda-simulador-credito-pronaf, 2025-embrapa-raimundo-assistente-whatsapp, 2026-emater-ro-cooperacao-banco-da-amazonia, 2025-emater-pa-sisater-aplicativo, 2026-mda-edital-rede-acesso-desenvolvimento-rural, 2026-bra1-enap-inovacar, 2026-fpa-pl-3123-gestao-risco-credito-rural, 2022-cultivar-bcb-resolucao-204-sicor, 2022-legisweb-resolucao-bcb-204-texto, 2026-conecta-govbr-apis-caf, 2026-conecta-govbr-apis-car, 2026-sfb-geoserver-car-wfs, 2026-bcb-sicor-mdcr-brasil-uf, 2026-teste-apis-publicas-ibge-sicor-brasilapi, 2026-mapa-dados-abertos-zarc-tabua-risco, 2026-embrapa-agroapi-agritec-zarc, 2025-mda-consulta-publica-caf, 2026-basedosdados-documentacao, 2026-govbr-servico-acesso-pronaf, 2026-github-agrobr, 2026-github-geo-credito-rural-sicor, 2026-github-urbanogilson-sicar, 2026-github-meucadastrorural, 2026-github-caf-pre-cadastro, 2026-github-sentinela-rural, 2026-github-cartilha-car, 2026-github-recorte-car, 2026-github-docrural, 2026-github-painel-credito-rural, 2026-github-farmos, 2026-github-litefarm, 2026-github-odk-collect, 2026-github-kobotoolbox-kpi, 2026-github-glific, 2026-github-evolution-api, 2026-github-sped-nfe]
tags: [plataformas-existentes, codigo-aberto, api, dados-abertos, gov-br, regularizacao-fundiaria, documentacao, burocracia, assistencia-tecnica]
---

## Pergunta

1. Que iniciativas públicas, lançadas ou anunciadas em 2025-2026, já resolvem ou podem vir a ocupar o espaço de uma "jornada integrada até o crédito" para o agricultor familiar?
2. Que projetos de código aberto, APIs e dados públicos um protótipo pode reaproveitar, com que licença e que exigência de autenticação?

Complementa [plataformas-existentes-pequeno-produtor](plataformas-existentes-pequeno-produtor.md) e não repete o que está lá.

## Método

- Buscas e leituras na web e consultas à API do GitHub em 2026-11-28.
- Testes simples (um pedido, sem credencial) no WFS do CAR, na API do SICOR, no IBGE e na BrasilAPI; download da página do Simulador do Pronaf.
- Muitas páginas foram lidas por resumo automático; cada ficha informa o que foi só visto em busca ou não abriu.
- Não é exaustivo. Nenhum código de terceiro foi executado.

## Achados

### 1. A principal novidade: o governo já está montando parte da jornada

**Meu Imóvel Rural (MGI)** não aparece na análise anterior e é o concorrente mais direto.

- Reúne CAR, SNCR, SIGEF e CAF, emite o CCIR e permite compartilhar o cadastro com cooperativas, bancos e ATER sem entregar a senha gov.br [2026-mgi-meu-imovel-rural-to-em-dia] [2026-mgi-meu-imovel-rural-nova-versao].
- Em 30/06/2026 ganhou o **"Tô em Dia?"**, que alerta sobre impedimentos sociais, ambientais e climáticos do Manual de Crédito Rural e orienta como resolver ("Fique em dia"), e o **"Produção Certa"** (Zarc, clima e custos por município) [2026-mgi-meu-imovel-rural-to-em-dia].
- Mais de 600 mil acessos em 4.660 municípios no primeiro ano; estão previstos acordos com Contag e CNA/Senar [2026-mgi-meu-imovel-rural-to-em-dia].
- Limites: exige gov.br e imóvel vinculado ao CPF no SICAR; estar "em dia" não garante o crédito [2026-govbr-servico-to-em-dia].

> Interpretação: um protótipo cujo valor principal seja "checar pendências ambientais antes de ir ao banco" ou "juntar CAR, CCIR e CAF num lugar" já nasce duplicado. O que as fontes lidas não mostram no app: apoio a quem não tem imóvel no SICAR (posseiros sem cadastro, parte de arrendatários e assentados), checklist de documentos pessoais e de renda, projeto técnico, envio de proposta ao banco e acompanhamento da resposta. Isso é ausência nas fontes, não teste do app.

### 2. Outras iniciativas públicas

| Iniciativa | O que faz | Situação | O que não cobre (segundo as fontes lidas) |
|---|---|---|---|
| Simulador do Pronaf (MDA) [2026-mda-simulador-credito-pronaf] [2026-mda-simulador-pronaf-ferramenta] | Indica linhas, bancos e condições; links para CAF, CAR e Meu Imóvel Rural | No ar, versão 2.3 de 12/08/2026, aberta sem login | Não inicia a contratação |
| RAImundo (Embrapa, MAPA, MDA, AZap.AI) [2025-embrapa-raimundo-assistente-whatsapp] | IA no WhatsApp: orientação técnica e explicação de requisitos e documentos do Pronaf, PAA e PNAE | Beta lançado em 13/05/2025 | **LACUNA:** situação em 2026 e uso |
| App Emater-RO + Basa [2026-emater-ro-cooperacao-banco-da-amazonia] | Técnico prepara e envia proposta de Pronaf B na propriedade | Em implantação em abril de 2026 | Restrito a um estado e um banco; **LACUNA:** se foi lançado |
| Sisater Pai Dégua (Emater-PA) [2025-emater-pa-sisater-aplicativo] | Registro de atendimentos no celular do extensionista; gera declarações | Testes finais em nov/2025 | Crédito só indiretamente |
| Edital MDA 02/2026 [2026-mda-edital-rede-acesso-desenvolvimento-rural] | R$ 50 milhões para até 15 projetos de organizações que apoiem CAR, CCIR, CAF, nota fiscal, mercados e projetos do Pronaf | Resultado preliminar publicado; sem resultado final | Não é software |
| InovaCAR (MGI, Enap, FBDS, Impact Hub Brasil) [2026-bra1-enap-inovacar] | R$ 990 mil em prêmios para CAR como bem público digital, com retorno do haCARthon de jun/2026 | Inscrições até 22/01/2027 | Foco no CAR, não no crédito |
| PL 3.123/2025 [2026-fpa-pl-3123-gestao-risco-credito-rural] | Plataforma de dados para análise de risco do crédito rural | Projeto, aprovado só na Comissão de Agricultura da Câmara | Ferramenta para quem empresta |
| Compartilhamento de dados do Sicor (BCB, Res. 204/2022) [2022-cultivar-bcb-resolucao-204-sicor] [2022-legisweb-resolucao-bcb-204-texto] | Produtor autoriza terceiro a ver suas operações por até 180 dias | Em vigor desde 2022 | Exige gov.br prata ou ouro do consulente; só serve a quem já tem operação |

> Interpretação: o edital do MDA mostra que o governo aposta em intermediários (organizações em rede) para exatamente os eixos documentação, mercado e crédito. As entidades selecionadas podem ser usuárias ou parceiras de uma ferramenta.

### 3. Hackathons e projetos abertos de terceiros

Não foi encontrado hackathon de 2025-2026 sobre **acesso ao crédito** da agricultura familiar. O ciclo haCARthon/InovaCAR é sobre o CAR e gerou repositórios abertos:

| Projeto | Para quê | Licença | Último push |
|---|---|---|---|
| Sentinela Rural [2026-github-sentinela-rural] | Pendências do CAR por WhatsApp, com satélite | MIT | 2026-06-29 |
| CARtilha [2026-github-cartilha-car] | CAR em linguagem simples, voz | MIT | 2026-06-29 |
| Recorte CAR [2026-github-recorte-car] | API de consulta ao CAR | Apache-2.0 | 2026-11-24 |
| docrural [2026-github-docrural] | OCR para retificação do CAR | MIT | 2026-11-25 |

Fora do ciclo, o **CAF_pre_cadastro** faz pré-cadastro da família e ajuda o cadastrador a preencher o CAF; a licença é própria e proíbe uso comercial [2026-github-caf-pre-cadastro].

### 4. Código aberto reaproveitável

| Projeto | Serve para | Licença | Último push | Autenticação |
|---|---|---|---|---|
| agrobr [2026-github-agrobr] | Ler SICOR, SICAR, Zarc e outras fontes em Python | MIT | 2026-11-28 | Parte via BigQuery |
| geo-credito-rural/sicor [2026-github-geo-credito-rural-sicor] | Microdados do Sicor e impedimentos | GPL-3.0 | 2026-04-10 | Não informada |
| urbanogilson/SICAR [2026-github-urbanogilson-sicar] | Baixar polígonos do CAR | MIT | 2026-08-16 | Resolve captcha por OCR; checar termos |
| Meu Cadastro Rural [2026-github-meucadastrorural] | Exemplo de consulta do CAR sem backend | MIT | 2026-08-19 | Usa o WFS público |
| Painel de crédito rural [2026-github-painel-credito-rural] | Exemplo de painel com SICOR e SCR.data | MIT | 2026-11-27 | Dados públicos |
| ODK Collect [2026-github-odk-collect] | Formulário de campo no Android | Apache-2.0 | 2026-11-27 | Servidor próprio |
| KoboToolbox kpi [2026-github-kobotoolbox-kpi] | Servidor de formulários | AGPL-3.0 | 2026-11-28 (API do GitHub) | Conta |
| farmOS [2026-github-farmos] | Registro da propriedade | GPL-2.0 | 2026-11-27 | Instância própria |
| LiteFarm [2026-github-litefarm] | Gestão de propriedade diversificada | GPL-3.0 | 2026-11-25 | Conta |
| Glific [2026-github-glific] | Conversas por mensagem para organizações | AGPL-3.0 | 2026-11-27 | Instância própria |
| Evolution API [2026-github-evolution-api] | Integração com WhatsApp | Apache-2.0 com condições | 2026-11-23 | Chave própria |
| sped-nfe [2026-github-sped-nfe] | Emitir NF-e | LGPL-3.0 | 2026-11-23 | Credenciais fiscais |

> Interpretação: GPL e AGPL obrigam a liberar o código derivado em certas condições (a AGPL inclusive no uso como serviço). Isso é conhecimento geral; conferir cada licença antes de adotar.

### 5. APIs e dados públicos

| Fonte | Acesso para um protótipo | Autenticação | Licença | Observação |
|---|---|---|---|---|
| SICOR/MDCR (BCB) [2026-bcb-sicor-mdcr-brasil-uf] | Sim | Nenhuma [2026-teste-apis-publicas-ibge-sicor-brasilapi] | ODbL | Agregado, sem tomador; instável |
| Sicor por produtor [2022-legisweb-resolucao-bcb-204-texto] | Só com consentimento | gov.br prata/ouro | Uso restrito | **LACUNA:** se há API |
| CAR, WFS do SICAR [2026-sfb-geoserver-car-wfs] | Sim (testado) | Nenhuma | **LACUNA** | Situação, área, módulos fiscais e polígono; sem CPF no esquema |
| CAR, APIs do Conecta [2026-conecta-govbr-apis-car] | Não | OAuth2; só órgãos públicos | Não se aplica | Consulta por CPF existe, mas é restrita |
| CAF, APIs do Conecta [2026-conecta-govbr-apis-caf] | Não | Só órgãos públicos | Não se aplica | Situação do CAF por CPF |
| CAF, consulta pública [2025-mda-consulta-publica-caf] | Manual, um a um | **LACUNA** | **LACUNA** | Não é API; não testada |
| Zarc, dados abertos MAPA [2026-mapa-dados-abertos-zarc-tabua-risco] | Sim, CSV | **LACUNA** (não testada) | CC-BY | Portal não abriu no teste |
| Zarc/Agritec (Embrapa) [2026-embrapa-agroapi-agritec-zarc] | Com cadastro | Conta e aplicação | Termos não lidos | Preço com informações divergentes |
| IBGE e BrasilAPI [2026-teste-apis-publicas-ibge-sicor-brasilapi] | Sim | Nenhuma | **LACUNA** para os dados; código da BrasilAPI é MIT | Municípios, UFs |
| Base dos Dados [2026-basedosdados-documentacao] | Sim | BigQuery (1 TB/mês grátis) | **LACUNA** | Atalho para bases tratadas |

## Cruzamentos

- O fluxo oficial do Pronaf é CAF, projeto com ATER e banco [2026-govbr-servico-acesso-pronaf]. Cobertura atual: orientação (Simulador, RAImundo), regularidade do imóvel (Tô em Dia) e envio de proposta apenas em arranjos locais (Emater-RO). Nenhuma ferramenta lida percorre as três etapas.
- `regularizacao-fundiaria`: é onde há mais software e dados abertos (Meu Imóvel Rural, CAR, haCARthon, InovaCAR).
- `documentacao`: o dado do CAF é restrito a órgãos públicos; um protótipo privado depende de o agricultor informar ou mostrar o documento.
- `historico-credito`: o consentimento do Sicor não ajuda quem nunca teve crédito.

> Interpretação: o espaço que parece menos ocupado é (a) um **diagnóstico de prontidão que não exige CAR nem gov.br forte** e diz o que falta, onde resolver e o que levar; (b) uma **pasta da proposta para o intermediário** (técnico, sindicato, cooperativa, entidades do edital do MDA), com coleta offline; (c) **acompanhamento do pedido** depois da entrega. Não duplicar o Tô em Dia: encaminhar o agricultor a ele.

> Interpretação: para um protótipo de hackathon, o conjunto viável sem credencial é WFS do CAR (pelo código do imóvel), dados agregados do SICOR (contexto local), Zarc em CSV, municípios do IBGE e formulário offline. Qualquer promessa de "puxar tudo pelo CPF" não se sustenta fora de um órgão público.

## Implicações para a solução

1. Posicionar a solução como complemento do Meu Imóvel Rural, não como substituto.
2. Antes de decidir, testar o app com quem tem conta gov.br e imóvel, e perguntar a técnicos e agricultores o que ele não resolve.
3. Acompanhar o que o MGI anuncia: o app ganha funções rápido (março e junho de 2026) e pode avançar sobre checklist ou proposta. Não foi encontrado anúncio disso.
4. Não depender de APIs do Conecta; não contornar captcha.
5. Tratar CPF, CAF e dados da família conforme a LGPD, com o mínimo de dados.

## Limitações

- **LACUNA:** Meu Imóvel Rural não foi testado; não há dado de uso por agricultor familiar, roteiro futuro, código aberto ou API para terceiros.
- **LACUNA:** Emater de outros estados, bancos públicos e apps estaduais não foram varridos (o BNB e o BASA aparecem em fichas de outras frentes).
- **LACUNA:** vencedores do haCARthon (o resultado preliminar da Enap devolveu erro 410) e edital do InovaCAR.
- **LACUNA:** termos de uso do WFS do CAR; plano atual da AgroAPI; disponibilidade do portal de dados do MAPA.
- **LACUNA:** Registrato/SCR para o produtor, Open Finance rural e emissão de nota de produtor por API não foram verificados.
- Não encontrar uma iniciativa nas buscas não prova que ela não exista.

## Comentários

- (cuasare/claude-code, 2026-11-28): o espaço apontado em "pasta da proposta" e "acompanhamento" é menor do que parece; ver ajustes em [software-acesso-credito-sintese](software-acesso-credito-sintese.md).
