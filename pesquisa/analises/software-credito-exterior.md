---
titulo: "Software de acesso a crédito para pequenos produtores fora do Brasil"
tipo: analise
autor: cuasare
agente: claude-code
criado: 2026-11-28
atualizado: 2026-11-28
status: rascunho
confianca: media
fontes: [2019-mercycorps-agrifin-digifarm-estudo-caso, 2020-yicaiglobal-mybank-satelite-credito-rural, 2021-downtoearth-agristack-exclusao, 2021-jpal-credito-digital-agricultores-gana, 2021-mercycorps-agrifin-dfs-agricultores-quenia, 2022-inc42-rbi-piloto-kcc-digital, 2024-ifpri-khetscore-avaliacao-odisha, 2025-foodbusinessafrica-kifiya-etiopia, 2025-isf-advisors-viabilidade-credito-pequeno-produtor, 2025-techafricanews-digifarm-jipange, 2026-efdafrica-apollo-securitizacao, 2026-github-kobotoolbox-kpi, 2026-github-openg2p-farmer-registry, 2026-github-openmf-android-client, 2026-niti-satsure-credito-satelite-india, 2026-openspp-farmer-registry, 2026-ruralvoice-uli-registros-de-terra, 2026-thestar-quenia-avenews-credito-transacional, 2026-fbb-conexsus-crediambiental]
tags: [software-exterior, plataformas-existentes, codigo-aberto, garantias, historico-credito, documentacao, burocracia, distancia-bancaria, assistencia-tecnica, desenho-produto]
---

## Pergunta

Já existe, fora do Brasil, software que resolva o problema do agricultor familiar que não consegue crédito (garantias, documentos, histórico, projeto técnico, distância do banco)? O que fracassou, e o que há de código aberto reaproveitável? A parte brasileira está em `pesquisa/analises/plataformas-existentes-pequeno-produtor.md`.

## Método

- Buscas e leituras na web em 2026-11-28 sobre África, Índia, China e código aberto. Cada afirmação cita ficha em `pesquisa/fontes/`.
- "Opera" significa que há registro datado e recente de atividade; não houve teste de nenhum produto nem contato com as empresas.
- **Marketing** marca informação que vem da própria empresa. Várias páginas recusaram acesso (Safaricom, GSMA, PIB, Rabobank, entre outras); o que só apareceu em resumo de busca ficou fora dos achados.
- Não é levantamento exaustivo.

## Achados

### Resposta curta

Não encontramos um software que resolva o conjunto. Há peças que funcionam em contextos específicos: pontuação por satélite e dados alternativos, crédito amarrado à compra da produção e infraestrutura pública que verifica terra e identidade. Nos casos quenianos, o que sobreviveu combina software com insumos, gente em campo e mercado [2021-mercycorps-agrifin-dfs-agricultores-quenia]. **LACUNA:** nenhuma ferramenta encontrada monta o projeto técnico ou a proposta de crédito rural subsidiado a partir do campo; isso é ausência nas buscas feitas, não prova de que não exista.

### Situação das soluções

| Solução | País | O que faz | Barreiras | Opera? | Ressalva |
|---|---|---|---|---|---|
| Apollo Agriculture | Quênia | Crédito com pontuação por satélite e celular | `garantias`, `historico-credito` | Sim, mai/2026 [2026-efdafrica-apollo-securitizacao] | Método é **marketing**; sem juros nem inadimplência |
| DigiFarm (Safaricom) | Quênia | Insumos, crédito, seguro, mercado em celular básico | `historico-credito`, `distancia-bancaria`, `comercializacao` | Sim, nov/2025 [2025-techafricanews-digifarm-jipange] | Números de 2019 não auditados [2019-mercycorps-agrifin-digifarm-estudo-caso] |
| FarmDrive, Tulaa, Agri-Wallet | Quênia | Crédito e pontuação digital | `historico-credito` | **Não**: fecharam em 2020 [2021-mercycorps-agrifin-dfs-agricultores-quenia] | **LACUNA:** se houve retomada depois |
| Avenews | Quênia | Capital de giro por extratos | `garantias`, `informalidade` | Sim, jul/2026 [2026-thestar-quenia-avenews-credito-transacional] | **Marketing**; exige faturamento |
| Kifiya | Etiópia | Crédito sem garantia com IA | `historico-credito`, `garantias` | Anúncio de mar/2025 [2025-foodbusinessafrica-kifiya-etiopia] | **Marketing** |
| KhetScore (Dvara) | Índia | Perfil digital, satélite, seguro | `garantias`, `regularizacao-fundiaria`, `risco-climatico` | Sim, citado em ago/2026 [2024-ifpri-khetscore-avaliacao-odisha] | Avaliação em um distrito |
| SatSure | Índia | Relatório de parcela para o banco | `distancia-bancaria`, `burocracia` | Sim, jun/2026 [2026-niti-satsure-credito-satelite-india] | **Marketing** |
| KCC digital e ULI | Índia | Infraestrutura pública: banco consulta terra, identidade, birô, satélite | `burocracia`, `regularizacao-fundiaria` | Sim, em expansão, jul/2026 [2026-ruralvoice-uli-registros-de-terra] | Não é app isolado; sem resultados publicados nas fontes lidas |
| MYbank (Tomtit) | China | Produtor marca a área; satélite estima a safra | `historico-credito`, `distancia-bancaria` | **LACUNA:** última fonte lida é de 2020 [2020-yicaiglobal-mybank-satelite-credito-rural] | **Marketing** |

### 1. Pontuação alternativa

- Há evidência experimental favorável: com o KhetScore, houve mais crédito formal e seguro, inclusive para quem não tem terra, e menos dificuldade de pagamento [2024-ifpri-khetscore-avaliacao-odisha].
- Também há limite: em Gana, o crédito digital elevou o gasto com insumos em cerca de 11%, sem ganho médio de produção ou lucro, com atraso na entrega [2021-jpal-credito-digital-agricultores-gana].
- No Quênia, bancos resistiam a dados alternativos, e fornecedores desse tipo de dado tinham dificuldade de achar quem pagasse [2021-mercycorps-agrifin-dfs-agricultores-quenia].

> Interpretação: pontuar não basta. É preciso um credor que aceite a pontuação, produto no tempo da safra e proteção contra perda. Um score avulso, sem credor parceiro, é o desenho com pior histórico entre os vistos.

### 2. Perfil digital e infraestrutura pública

- A Índia ataca a verificação documental no lado do banco: o piloto do KCC partia de ida à agência e 2 a 4 semanas de espera [2022-inc42-rbi-piloto-kcc-digital]; a ULI reúne registros de terra e outros dados com consentimento [2026-ruralvoice-uli-registros-de-terra].
- Cadastro ancorado em título de terra pode excluir arrendatários, meeiros e mulheres (alerta de especialistas, não medição) [2021-downtoearth-agristack-exclusao].

### 3. Ferramentas para agentes de campo

- A DigiFarm montou rede de 1.500 agentes de aldeia [2019-mercycorps-agrifin-digifarm-estudo-caso]; DigiFarm e Apollo começaram como autoatendimento e aprenderam que o contato humano continua necessário [2021-mercycorps-agrifin-dfs-agricultores-quenia].
- **LACUNA:** não lemos fonte sobre o aplicativo interno dos agentes de Apollo ou One Acre Fund, nem sobre ferramentas comerciais de originação agrícola.

### 4. Crédito amarrado à comercialização

- A Jipange adianta dinheiro com base nas entregas de chá e desconta no pagamento da fábrica, sem garantia [2025-techafricanews-digifarm-jipange].
- O modelo depende de cadeia organizada; no Quênia, produtos formais favorecem cadeias estruturadas, que envolvem uma minoria dos agricultores [2021-mercycorps-agrifin-dfs-agricultores-quenia].

### 5. Por que fracassa ou não chega

- Escala subcomercial, Covid-19 e crise levaram ao fechamento de fintechs agrícolas puras [2021-mercycorps-agrifin-dfs-agricultores-quenia].
- Prazo de 30 dias não servia ao ciclo da lavoura [2019-mercycorps-agrifin-digifarm-estudo-caso].
- Bancos e agfintechs concentram-se nos mercados mais atrativos; o choque climático muda muito a conta de quem empresta [2025-isf-advisors-viabilidade-credito-pequeno-produtor].

### 6. Código aberto

| Projeto | Licença | Serve para | Não faz |
|---|---|---|---|
| OpenG2P Farmer Registry [2026-github-openg2p-farmer-registry] | MPL-2.0 | Cadastro de agricultores | Crédito |
| OpenSPP Farmer Registry [2026-openspp-farmer-registry] | Código aberto sobre Odoo; **LACUNA:** licença não confirmada | Cadastro de agricultor, parcela, cultura | Crédito |
| Mifos X android-client [2026-github-openmf-android-client] | MPL-2.0 | Agente de campo: clientes e empréstimos, offline | Projeto técnico agrícola; exige back-end MifosX |
| KoboToolbox (kpi) [2026-github-kobotoolbox-kpi] | AGPL-3.0 | Formulários e coleta de dados | Lógica de crédito |

Não encontramos pontuação de crédito agrícola de código aberto com uso real comprovado (**LACUNA**).

## Cruzamentos

- Com a análise brasileira: a CrediAmbiental já usa técnicos locais com tablets e KoboCollect [2026-fbb-conexsus-crediambiental], o que se alinha ao padrão de software somado a gente em campo [2021-mercycorps-agrifin-dfs-agricultores-quenia].
- `garantias` e `historico-credito`: respostas vistas foram satélite com seguro [2024-ifpri-khetscore-avaliacao-odisha], desconto na venda [2025-techafricanews-digifarm-jipange] e extratos [2026-thestar-quenia-avenews-credito-transacional].
- `regularizacao-fundiaria`: o satélite mostra o que se planta, mesmo sem posse formal [2024-ifpri-khetscore-avaliacao-odisha]; a integração de registros agiliza quem já está neles [2026-ruralvoice-uli-registros-de-terra] e pode excluir quem não está [2021-downtoearth-agristack-exclusao].

## Implicações para a solução

> Interpretação (hipóteses do agente, a validar com agricultores, técnicos e bancos):

1. **Ferramenta do intermediário** (técnico, cooperativa, agente): cadastro offline, checklist, anexos e minuta de proposta. É o adaptável mais viável para um hackathon; dá para prototipar com KoboToolbox, observando as obrigações da AGPL se o código for modificado e oferecido em rede.
2. **Dossiê de prontidão com dados da parcela**: perfil do agricultor com área, cultura e imagem de satélite como evidência complementar, sem prometer score nem substituir CAF, CAR ou exigências do banco.
3. **Calendário da safra no desenho**: alertas e prazos compatíveis com o ciclo; atraso anula o efeito do crédito [2021-jpal-credito-digital-agricultores-gana].
4. **Compra garantida como lastro**: investigar se contratos do PAA/PNAE ou de cooperativas podem cumprir o papel que a fábrica de chá cumpre na Jipange. **LACUNA:** viabilidade jurídica e aceitação bancária no Brasil.
5. **Não depender de título como porta única**, e prever contestação de dados errados.
6. **Evitar** começar por um score próprio: exige histórico de pagamento, credor disposto e escala que um time de hackathon não tem. Uso de dados pessoais e de transações teria de atender à LGPD (não analisada aqui).

## Limitações

- **LACUNA:** América Latina fora do Brasil não ficou coberta por fonte lida (Verqor, no México, e Agrobanco, no Peru, só apareceram em resumos de busca; situação atual não verificada).
- **LACUNA:** Sudeste Asiático (Ricult e outros), Bangladesh, Paquistão e Filipinas não verificados. Tala não mostrou produto agrícola nos resumos de busca; não analisada. One Acre Fund citado só por fonte de cerca de 2021. FarmCred e outros protótipos no GitHub não foram abertos.
- **LACUNA:** juros, inadimplência e custo por agricultor atuais de Apollo, DigiFarm e Kifiya; números do portal Jan Samarth e do Farmer ID (páginas oficiais ou de imprensa não abriram).
- **LACUNA:** nenhuma avaliação independente de SatSure, MYbank ou Kifiya lida.
- Os contextos diferem do Brasil (dinheiro móvel, cadeias, regras de crédito); nada aqui demonstra que funcionaria com o Pronaf.
