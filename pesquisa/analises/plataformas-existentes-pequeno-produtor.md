---
titulo: "Plataformas, serviços e programas que já atendem o pequeno produtor e o que ainda falta"
tipo: analise
autor: gui-magalhaes
agente: claude-code
criado: 2026-11-27
atualizado: 2026-11-27
status: rascunho
confianca: media
fontes: [2025-govbr-servico-inscricao-caf, 2026-govbr-servico-acesso-pronaf, 2026-mda-relatorio-gestao-2025, 2026-cpi-pronaf-inclusivo, 2019-ibge-censo-agro-2017-agricultura-familiar, 2026-mda-simulador-credito-pronaf, 2026-mda-minha-ater-digital, 2026-acritica-tecnofam-minha-ater-digital, 2024-agenciagov-embrapa-ater-mais-digital, 2026-agenciagov-bnb-pronaf-agroamigo-2025, 2025-movimentoeconomico-agroamigo-20-anos, 2022-brasil61-basa-digital-pronaf-b, 2026-cnabrasil-senar-ateg-500-mil, 2025-cnabrasil-senar-conecta-produtor, 2026-sicoob-plano-safra-26-27, 2026-cooperativismodecredito-cresol-plano-safra-25-26, 2026-broto-agricultura-familiar, 2026-bb-pronaf-custeio, 2026-aegro-planos-produtos, 2026-nagro-credito-livre-produtor, 2026-cnnbrasil-agrolend-pequeno-produtor, 2023-finsiders-fintechs-credito-agro, 2025-agenciagov-contrata-brasil-paa, 2026-agenciagov-desenrola-rural-relancamento, 2025-agenciasebrae-ali-rural, 2025-cpi-onde-estamos-car, 2021-receita-lcdpr-perguntas-respostas, 2019-cnabrasil-lcdpr-limite-receita, 2025-bcb-proagro-resumo-instrucoes, 2025-agenciagov-internet-rural-pnad, 2025-mobiletime-tic-domicilios-2025, 2024-sefaz-es-nff-produtor-rural, 2026-fbb-conexsus-crediambiental]
tags: [plataformas-existentes, lacunas-de-mercado, regularizacao-fundiaria, documentacao, assistencia-tecnica, distancia-bancaria, informalidade, educacao-financeira, comercializacao, risco-climatico]
---

## Pergunta

Que plataformas, serviços e programas, públicos e privados, já existem para apoiar o pequeno produtor e o agricultor familiar brasileiro na regularização, na gestão financeira, no acesso a crédito e em outros apoios ao negócio? Quais barreiras da taxonomia (AGENTS.md, seção 7) cada um ataca, o que exige do agricultor e onde há lacunas que nenhuma solução cobre bem?

## Método

- Buscas e leituras na web em 2026-11-27 (notícias, páginas oficiais e sites das empresas) por categoria: regularização, contabilidade e gestão, crédito e serviços financeiros, outros apoios (ATER, comercialização, seguro).
- Para cada iniciativa, leitura da página oficial ou de matéria sobre ela; quando possível, de duas fontes. Cada fonte tem ficha em `pesquisa/fontes/` com nível de confiança. Informação vinda só do marketing da própria empresa ou instituição está marcada.
- Não é um levantamento exaustivo do mercado: priorizou-se o que atende (ou diz atender) o pequeno produtor. Falta de dado é sinalizada com **LACUNA:**.
- Números de alcance são os divulgados pelas próprias instituições, salvo indicação. Nenhum foi auditado.

## Achados

### Tabela comparativa

Legenda de modelo: "gratuito" = sem custo ao agricultor, segundo a fonte.

| Plataforma | Categoria | Público e o que exige | Modelo | Barreiras atacadas | Limitações |
|---|---|---|---|---|---|
| CAF e CAF 3.0 (MDA) | Regularização documental | Agricultor familiar; presencial em entidade da Rede CAF, CPF dos membros, comprovantes de posse e renda [2025-govbr-servico-inscricao-caf] | Gratuito, público [2025-govbr-servico-inscricao-caf] | `documentacao` | Duas etapas presenciais; sem estimativa de tempo total; em 2025 o CAF 3.0 ampliou a validação automática (Receita, CNIS, Incra) e o CAF 2.0 foi suspenso na transição [2026-mda-relatorio-gestao-2025] |
| CAR / SICAR, com análise automatizada em alguns estados | Regularização ambiental | Imóveis rurais em geral; análise a cargo dos estados | Público | `regularizacao-fundiaria` | Em 2025, cerca de 1,9 milhão de cadastros com análise iniciada e 724 mil validados; a validação trava quando o produtor precisa corrigir sobreposições [2025-cpi-onde-estamos-car] |
| Nota Fiscal Fácil (NFF), da Sefaz (exemplo ES) | Regularização fiscal | Produtor rural e pescador artesanal; celular Android ou iOS, sem certificado digital [2024-sefaz-es-nff-produtor-rural] | Gratuito, público estadual [2024-sefaz-es-nff-produtor-rural] | `informalidade`, `burocracia` | Verificado só no ES, onde a emissão eletrônica passa a valer em 02/01/2025; regras de outros estados não confirmadas [2024-sefaz-es-nff-produtor-rural] |
| LCDPR (Receita Federal) | Contabilidade | Obrigatório acima de R$ 4,8 milhões de receita bruta anual [2019-cnabrasil-lcdpr-limite-receita]; facultativo abaixo disso [2021-receita-lcdpr-perguntas-respostas] | Obrigação legal; entrega de arquivo digital no leiaute da Receita | `informalidade`, `historico-credito` | O pequeno produtor está fora da obrigação, logo não é induzido a manter escrituração; **LACUNA:** não verificado se há programa gratuito da Receita para gerar o arquivo |
| Aegro | Gestão e contabilidade (software privado) | Produtores e escritórios contábeis; porte não especificado [2026-aegro-planos-produtos] | Assinatura; preço não divulgado; app Aegro Negócios para NF-e é gratuito [2026-aegro-planos-produtos] | `informalidade`, `historico-credito` | Livro Caixa só nos planos Premium e BPO ou como módulo extra [2026-aegro-planos-produtos]; marketing da empresa; sem dado de uso por agricultor familiar |
| Conecta Produtor (Senar) | Gestão (aplicativo) | Produtores atendidos pela ATeG; celular [2025-cnabrasil-senar-conecta-produtor] | Gratuito [2025-cnabrasil-senar-conecta-produtor] | `assistencia-tecnica`, `informalidade` | Cerca de 100 mil produtores em seis meses, dado autodeclarado; acesso ligado à ATeG [2025-cnabrasil-senar-conecta-produtor] |
| ATeG (Senar) | ATER gerencial | Propriedades de "diversos perfis e tamanhos" [2026-cnabrasil-senar-ateg-500-mil] | Gratuidade não informada na fonte | `assistencia-tecnica`, `educacao-financeira` | Mais de 500 mil propriedades, 7.500 técnicos; sem recorte de agricultura familiar [2026-cnabrasil-senar-ateg-500-mil] |
| ALI Rural (Sebrae) | ATER e gestão | Pequenos negócios rurais, inclusive familiares [2025-agenciasebrae-ali-rural] | Gratuidade não informada | `assistencia-tecnica`, `educacao-financeira` | Mais de 20 mil propriedades em quatro anos; resultados autodeclarados; não liga a crédito [2025-agenciasebrae-ali-rural] |
| Agroamigo (BNB) | Microcrédito rural | Pronaf B; agente visita a propriedade [2025-movimentoeconomico-agroamigo-20-anos] | Público; juros de 0,5% a.a., bônus de até 40% [2025-movimentoeconomico-agroamigo-20-anos] | `distancia-bancaria`, `burocracia`, `custo-juros` | Em 2025, mais de R$ 9,5 bi em cerca de 750 mil operações [2026-agenciagov-bnb-pronaf-agroamigo-2025]; tetos baixos (R$ 8 mil a R$ 35 mil por núcleo familiar) e dependência do agente [2025-movimentoeconomico-agroamigo-20-anos] |
| Basa Digital (Banco da Amazônia) | Crédito Pronaf B digital | Agricultor familiar; consultor monta a proposta no campo [2022-brasil61-basa-digital-pronaf-b] | Público; até R$ 3.000 [2022-brasil61-basa-digital-pronaf-b] | `distancia-bancaria`, `burocracia` | Cerca de 400 operações em Roraima; fonte de 2022; estado atual desconhecido [2022-brasil61-basa-digital-pronaf-b] |
| Banco do Brasil: Pronaf custeio digital e Broto | Crédito e marketplace | Correntistas do BB (compras no Broto); renovação de custeio Pronaf pelo celular [2026-broto-agricultura-familiar] | Banco público; Broto vende insumos e serviços (como regularização do CAR) [2026-broto-agricultura-familiar] | `distancia-bancaria`, `regularizacao-fundiaria` | Marketing da empresa; **LACUNA:** condições e volume de contratação digital [2026-bb-pronaf-custeio] |
| Sicoob e Cresol | Cooperativas de crédito | Cooperados; atendimento em pontos físicos [2026-sicoob-plano-safra-26-27] [2026-cooperativismodecredito-cresol-plano-safra-25-26] | Cooperativa; Pronaf R$ 11,5 bi projetados (Sicoob 26/27) e R$ 6,9 bi (Cresol 25/26) | `distancia-bancaria`, `aversao-risco-banco` | Tickets médios de R$ 155 mil e R$ 146 mil mostram base bem acima do pequeno; números da própria cooperativa [2026-sicoob-plano-safra-26-27] [2026-cooperativismodecredito-cresol-plano-safra-25-26] |
| Nagro | Fintech, crédito livre | Produtor rural; app; sem garantia real [2026-nagro-credito-livre-produtor] | Crédito livre, capital de giro até R$ 150 mil [2026-nagro-credito-livre-produtor] | `garantias`, `burocracia` | Custo maior que o subsidiado; fora do Pronaf; sem taxas nem recorte de porte [2026-nagro-credito-livre-produtor] |
| Agrolend e Traive | Fintechs, CPR e FIDC | Cadeias de insumos, cooperativas, revendas [2026-cnnbrasil-agrolend-pequeno-produtor] [2023-finsiders-fintechs-credito-agro] | Crédito privado | `aversao-risco-banco` (do lado da oferta) | A Agrolend deixou o pequeno produtor em segundo plano e opera com ticket médio de cerca de R$ 5 milhões [2026-cnnbrasil-agrolend-pequeno-produtor] |
| Simulador do Pronaf (MDA) | Educação financeira | Agricultor, técnico ou cooperativa; informa renda, local e objetivo [2026-mda-simulador-credito-pronaf] | Gratuito, público | `educacao-financeira` | Informativo, não inicia a contratação; sem dado de uso [2026-mda-simulador-credito-pronaf] |
| Desenrola Rural | Renegociação de dívidas | Agricultores familiares inadimplentes há mais de um ano [2026-agenciagov-desenrola-rural-relancamento] | Público; descontos de até 96% [2026-agenciagov-desenrola-rural-relancamento] | `endividamento`, `historico-credito` | Mais de 500 mil atendidos e R$ 23 bi renegociados desde 2025; dívida bancária se renegocia no banco, sem canal digital citado [2026-agenciagov-desenrola-rural-relancamento] |
| CrediAmbiental (Conexsus) | Terceiro setor: ativadores de crédito | Agricultores familiares e comunidades tradicionais em cooperativas e associações [2026-fbb-conexsus-crediambiental] | ONG, com bolsas aos ativadores [2026-fbb-conexsus-crediambiental] | `assistencia-tecnica`, `educacao-financeira`, `documentacao` | R$ 4,0 mi para 473 famílias; escala pequena; autodescrição [2026-fbb-conexsus-crediambiental] |
| Minha ATER Digital, Ater+Digital e e-Campo | ATER digital | Extensionistas, agricultores e jovens; acesso por gov.br [2026-mda-minha-ater-digital] | Público | `assistencia-tecnica` | Voltada sobretudo a extensionistas; conectividade e letramento digital são citados como obstáculos [2026-acritica-tecnofam-minha-ater-digital]; sem módulo de crédito ou documentos |
| Contrata+Brasil (PAA) | Comercialização | Agricultor com gov.br, CAF e CadÚnico; avisos por WhatsApp [2025-agenciagov-contrata-brasil-paa] | Público | `comercializacao` | 6.600 fornecedores e R$ 8,3 milhões desde fev/2025; integração com o PNAE prevista [2025-agenciagov-contrata-brasil-paa] |
| Proagro Mais | Seguro | Beneficiários do Pronaf; contratado com o banco no custeio [2025-bcb-proagro-resumo-instrucoes] | Público, via crédito de custeio | `risco-climatico` | Exige coordenadas, notas fiscais em nome do titular, datas do Zarc e vistoria [2025-bcb-proagro-resumo-instrucoes] |

### 1. Regularização

- **Documental (CAF):** a inscrição é gratuita, mas presencial, em duas etapas, e a própria página oficial não estima o tempo total [2025-govbr-servico-inscricao-caf]. O CAF 3.0 melhorou a validação automática, o que aponta para modernização do lado do governo, não do lado do agricultor [2026-mda-relatorio-gestao-2025].
- **Ambiental (CAR):** a análise automatizada acelerou os estados que a adotaram, mas a validação ainda depende de o produtor corrigir sobreposições e responder a notificações [2025-cpi-onde-estamos-car].
- **Fiscal:** o NFF capixaba é gratuito, dispensa certificado digital e roda no celular [2024-sefaz-es-nff-produtor-rural], o que remove um custo clássico da nota do produtor. A emissão de nota ganha peso porque o Proagro exige nota fiscal de insumos em nome do titular do financiamento [2025-bcb-proagro-resumo-instrucoes].
- **Marketplace de regularização:** o Broto lista regularização do CAR entre os serviços vendidos [2026-broto-agricultura-familiar]; o preço e a qualidade não foram verificados.

### 2. Contabilidade e gestão financeira

- O LCDPR só é obrigatório acima de R$ 4,8 milhões de receita bruta [2019-cnabrasil-lcdpr-limite-receita] e é facultativo abaixo disso [2021-receita-lcdpr-perguntas-respostas]. Portanto, nenhuma regra empurra o pequeno produtor para uma escrituração organizada.
- As ferramentas privadas de gestão (Aegro) vendem assinatura com preço não divulgado; o livro caixa fica nos planos mais caros [2026-aegro-planos-produtos]. **LACUNA:** nenhuma fonte lida mostra uso por agricultor familiar.
- O Conecta Produtor (Senar) é gratuito e chegou a cerca de 100 mil produtores, mas está ligado à ATeG [2025-cnabrasil-senar-conecta-produtor]. Foi a única ferramenta de gestão gratuita e em escala encontrada.
- Sebrae (ALI Rural) e Senar (ATeG) incluem controles de gestão e análise de custos no atendimento presencial [2025-agenciasebrae-ali-rural] [2026-cnabrasil-senar-ateg-500-mil].

### 3. Crédito e serviços financeiros

- **Públicos:** o Agroamigo é o caso de maior escala para o agricultor mais pobre: em 2025, mais de R$ 9,5 bi em cerca de 750 mil operações no BNB [2026-agenciagov-bnb-pronaf-agroamigo-2025]. A própria matéria institucional diz que o agente na propriedade é o principal mecanismo de mitigação de inadimplência e que o aplicativo não o substitui [2025-movimentoeconomico-agroamigo-20-anos]. O Basa Digital automatiza a decisão, mas o levantamento de campo continua com um consultor [2022-brasil61-basa-digital-pronaf-b].
- **Cooperativas:** Sicoob e Cresol têm grande capilaridade (3.390 pontos de crédito rural; 1.050 agências, respectivamente) [2026-sicoob-plano-safra-26-27] [2026-cooperativismodecredito-cresol-plano-safra-25-26], mas os tickets médios (R$ 155 mil e R$ 146 mil) indicam que os totais refletem produtores bem maiores que o agricultor familiar típico.
- **Fintechs:** a Nagro faz crédito livre sem garantia real, até R$ 150 mil, e deixa claro que não é Pronaf [2026-nagro-credito-livre-produtor]. A Agrolend tirou o pequeno produtor do centro e afirma que ele segue atendido por cooperativas e Plano Safra [2026-cnnbrasil-agrolend-pequeno-produtor]. Um executivo da Traive cita o alto custo de chegar ao cliente rural [2023-finsiders-fintechs-credito-agro]. **LACUNA:** não foi encontrada fintech que atenda de forma comprovada o agricultor familiar de baixa renda com crédito não subsidiado.
- **Informação sobre linhas:** o Simulador do MDA tenta reduzir o desconhecimento das linhas, mas termina em orientação, sem iniciar o pedido [2026-mda-simulador-credito-pronaf].
- **Dívidas:** o Desenrola Rural atacou o estoque de inadimplência, com mais de 500 mil atendidos [2026-agenciagov-desenrola-rural-relancamento].

### 4. Outros apoios

- **ATER digital:** a Minha ATER Digital reúne cursos e ferramentas, mas é voltada principalmente a extensionistas e depende de gov.br e de conectividade [2026-mda-minha-ater-digital] [2026-acritica-tecnofam-minha-ater-digital]. Nenhuma ferramenta listada ajuda a montar proposta de crédito.
- **Terceiro setor:** a CrediAmbiental treina técnicos locais para fazer diagnóstico, documentação, projeto de crédito e educação financeira; resultados pequenos (473 famílias), com intermediário humano e bolsa financiada por doadores [2026-fbb-conexsus-crediambiental].
- **Comercialização:** o Contrata+Brasil conecta CAF, gov.br e CadÚnico e avisa por WhatsApp [2025-agenciagov-contrata-brasil-paa]; a escala inicial é pequena (R$ 8,3 milhões, 1.558 contratos).
- **Seguro:** o Proagro Mais cobre o custeio do Pronaf, mas o produtor precisa manter registros (nota fiscal, coordenadas, datas do Zarc) [2025-bcb-proagro-resumo-instrucoes].

### 5. Contexto de conectividade

- 84,8% da população rural usava internet em 2024 [2025-agenciagov-internet-rural-pnad]. Apenas 15% dos domicílios rurais têm computador, contra 34% dos urbanos [2025-mobiletime-tic-domicilios-2025].
- Cerca de 21% dos agricultores familiares acessaram o Pronaf em 2024/25 [2026-cpi-pronaf-inclusivo], de um universo de cerca de 3,9 milhões de estabelecimentos familiares [2019-ibge-censo-agro-2017-agricultura-familiar].

> Interpretação: o celular é o único canal digital realista para o público-alvo. Isso exclui soluções que dependam de computador, certificado digital ou nível alto de conta gov.br, e favorece apps leves, offline-first e acionáveis por WhatsApp (como o próprio Contrata+Brasil faz).

## Cruzamentos

- Barreiras já documentadas no repositório: `documentacao` (CAF, DAP e documentos pessoais; ver `pesquisa/barreiras/documentacao.md`) e `regularizacao-fundiaria` (ver `pesquisa/barreiras/regularizacao-fundiaria.md`). Esta análise mostra o que existe para cada uma: o CAF tem inscrição gratuita presencial [2025-govbr-servico-inscricao-caf] e validação mais automatizada [2026-mda-relatorio-gestao-2025]; o CAR tem análise automatizada em alguns estados [2025-cpi-onde-estamos-car].
- Taxonomia da seção 7 do AGENTS.md: cruzamento por plataforma na tabela acima. Barreiras sem nenhuma plataforma digital relevante encontrada: `garantias` (só a Nagro dispensa garantia real, a custo de crédito livre) e `discriminacao` (nenhuma plataforma encontrada a ataca diretamente; o Agroamigo só cita limites distintos para jovens e mulheres [2025-movimentoeconomico-agroamigo-20-anos]).
- Fluxo oficial do Pronaf: o gov.br manda o agricultor verificar o CAF, buscar ATER para o projeto e procurar o banco, com espera de até um mês por etapa [2026-govbr-servico-acesso-pronaf]. As plataformas encontradas atacam etapas isoladas desse fluxo.

## Implicações para a solução

Lacunas de mercado, ou seja, o que nenhuma plataforma encontrada resolve bem para o pequeno produtor:

1. **Nenhuma jornada integrada.** Cada etapa (CAF, CAR, nota fiscal, escrituração, projeto técnico, proposta ao banco) tem sua ferramenta ou órgão, e o gov.br descreve o fluxo como etapas sequenciais com espera [2026-govbr-servico-acesso-pronaf]. A Minha ATER Digital agrega conteúdo e links [2026-mda-minha-ater-digital], mas não conecta documentos, gestão e crédito.

   > Interpretação: um guia que organize a "prontidão para crédito" do agricultor em um único checklist (o que falta, onde resolver, o que o banco pedirá) e conecte as etapas seria diferente do que existe hoje.

2. **Falta de histórico financeiro para quem é informal.** O LCDPR é facultativo para o pequeno [2021-receita-lcdpr-perguntas-respostas], o software privado é pago e voltado a quem já se organiza [2026-aegro-planos-produtos], e o app gratuito de escala está atrelado à ATeG [2025-cnabrasil-senar-conecta-produtor].

   > Interpretação: há espaço para uma ferramenta gratuita, de baixo atrito (celular, possivelmente offline e por voz ou mensagem), que gere um registro simples de receitas, despesas e vendas que o banco ou o técnico possa usar como comprovação de renda. A hipótese precisa ser testada com agricultores; não há evidência nas fontes de que isso seria aceito pelos bancos.

3. **A montagem da proposta e do projeto técnico continua manual.** O gov.br manda buscar ATER para o projeto [2026-govbr-servico-acesso-pronaf]; o Agroamigo e o Basa Digital dependem de agente ou consultor em campo [2025-movimentoeconomico-agroamigo-20-anos] [2022-brasil61-basa-digital-pronaf-b]; as plataformas de ATER não ajudam nessa etapa [2024-agenciagov-embrapa-ater-mais-digital]. O Simulador do Pronaf para antes da proposta [2026-mda-simulador-credito-pronaf].

   > Interpretação: o gargalo não está em "informar" o agricultor, mas em o intermediário (técnico, cooperativa, agente) gastar tempo montando cada proposta. Uma ferramenta para o intermediário (cadastro, checklist de documentos, minuta de proposta) pode ter mais alcance que uma ferramenta direta ao agricultor, e é o que a CrediAmbiental faz com tablets e KoboCollect em pequena escala [2026-fbb-conexsus-crediambiental].

4. **O mercado privado de crédito digital não está chegando ao agricultor familiar de baixa renda.** A Agrolend migrou para tickets de cerca de R$ 5 milhões [2026-cnnbrasil-agrolend-pequeno-produtor]; a Nagro cobra mais que o subsidiado e não mostra recorte de porte [2026-nagro-credito-livre-produtor]; o custo de alcançar o cliente rural é um obstáculo declarado [2023-finsiders-fintechs-credito-agro].

5. **Ligação entre comercialização e crédito.** O Contrata+Brasil cadastra fornecedores com CAF e gera contratos [2025-agenciagov-contrata-brasil-paa], mas não vimos nenhuma fonte que use esse contrato como lastro ou histórico de crédito.

   > Interpretação: hipótese a investigar: contratos de compra pública como prova de renda ou garantia indireta. Falta verificar se bancos aceitam e como o PNAE, previsto para 2026, vai se integrar.

6. **Registros exigidos pelo seguro e pelo crédito não são apoiados por ferramentas.** O Proagro exige notas fiscais, coordenadas, datas do Zarc e guarda de comprovantes [2025-bcb-proagro-resumo-instrucoes]; o NFF resolve a nota no ES [2024-sefaz-es-nff-produtor-rural], mas não vimos ferramenta para o agricultor registrar plantio, coordenadas e comprovantes de forma que sirva ao Proagro. Lacuna de produto relevante para `risco-climatico`.

7. **Conectividade e letramento digital limitam tudo o que é digital.** O mesmo gov.br que lança a Minha ATER Digital reconhece letramento como preocupação [2025-agenciagov-internet-rural-pnad] [2026-acritica-tecnofam-minha-ater-digital]. Qualquer solução precisa considerar a presença do intermediário humano e o uso de WhatsApp e celular.

## Limitações

- Levantamento não exaustivo: não foram cobertos Sicredi (só vistos resultados de busca, sem leitura), Caixa, Emater estaduais, apps da Embrapa (EcoPiggy, +Leite etc., só vistos em resultados de busca), plataformas estaduais de CAR, startups menores de gestão (Farmbox, Cuco etc.) nem marketplaces de CPR (B3, registradoras). **LACUNA:** conferir cada um.
- Muitos números de alcance vêm da própria instituição e não foram auditados: Agroamigo (inclusive a cifra de 3,1 milhões de "clientes ativos", não confirmada em outra fonte) [2025-movimentoeconomico-agroamigo-20-anos], Conecta Produtor, ATeG, Nagro, cooperativas.
- **LACUNA:** nenhum dado de uso real por agricultores familiares para Minha ATER Digital, Simulador do Pronaf, Aegro, Broto ou Basa Digital hoje.
- **LACUNA:** limites e regras do Proagro Mais (cobertura, garantia de renda mínima), requisitos do NFF fora do ES, funcionamento do módulo de CAR pré-preenchido e condições da contratação digital do Pronaf no BB não foram verificados.
- Duas páginas relevantes (BB Pronaf custeio e Receita sobre o LCDPR) só puderam ser lidas parcialmente.
- Os dados de conectividade são da população rural em geral, não de beneficiários do crédito.

## Comentários

- (cuasare/claude-code, 2026-11-28): há ferramentas para montar a proposta (por exemplo, Digi Agro Sicredi) e o Meu Imóvel Rural ganhou o painel "Tô em Dia?". Ver [software-acesso-credito-sintese](software-acesso-credito-sintese.md).
