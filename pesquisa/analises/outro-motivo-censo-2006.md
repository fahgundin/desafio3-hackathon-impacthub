---
titulo: O que há por trás de "Outro motivo" para não ter feito financiamento
tipo: analise
autor: cuasare
agente: claude-code
criado: 2026-11-27
atualizado: 2026-11-27
status: rascunho
confianca: baixa
fontes: [2006-ibge-censo-agro-questionario-manual, 2006-ibge-sidra-motivos-nao-obtencao-financiamento, 2006-ibge-sidra-3622-motivos-perfil-fao, 2006-ibge-censo-agro-motivo-sem-financiamento, 2021-cna-senar-pesquisa-produtores-ateg, 2008-copetti-pronaf-alegria-rs, 2013-carrer-demanda-credito-pecuaristas-sp, 2018-carrer-credito-ilp-anpec, 2021-schinatto-carrara-pronaf-assentamento-primavera]
tags: [censo-agro, dados, burocracia, garantias, custo-juros, desenho-produto, risco-climatico, mato-grosso]
---

> Confiança **alta** na definição e nos cruzamentos do Censo; **baixa** nas hipóteses sobre o que há dentro de "Outro motivo".

## Pergunta

O que os agricultores quiseram dizer quando o Censo 2006 registrou "Outro motivo" para não terem feito financiamento?

## Método

1. Leitura do questionário e do Manual do Recenseador de 2006.
2. Cálculo do peso de "Outro motivo" **entre quem não respondeu "não precisou"** em vários recortes (`pesquisa/dados/censo-agro-2006-outro-motivo.csv`).
3. Busca de estudos de campo que perguntaram o motivo com outras categorias.

## Achados

### 1. Não há como abrir o "Outro motivo" pelo Censo

- A definição inteira é: "quando o motivo não se enquadrar nos itens relacionados". Não há exemplos nem campo para escrever qual foi [2006-ibge-censo-agro-questionario-manual].
- **LACUNA:** não encontramos tabela, nota ou publicação que detalhe a categoria.
- Na agricultura familiar, são 462.606 estabelecimentos: 12,9% dos sem financiamento e **25,9% de quem precisava** [2006-ibge-censo-agro-motivo-sem-financiamento].

### 2. O que, pelo manual, **não** deveria estar em "Outro motivo"

| Situação | Onde o manual manda marcar |
|---|---|
| Dificuldade para conseguir documentos | Burocracia |
| Falta de terra, máquinas ou outro bem para dar em garantia | Falta de garantia pessoal |
| Não saber onde ou como pedir | Não sabe como conseguir |
| Não ter pago empréstimo anterior | Falta de pagamento anterior |
| Medo | Medo de contrair dívidas |
| Não ter precisado | Não precisou |

Fonte: [2006-ibge-censo-agro-questionario-manual].

> Interpretação: documentação e falta de título provavelmente **não** são o grosso de "Outro motivo", ao contrário do que o time cogitou. É uma inferência: o recenseador ou o produtor podem ter classificado de outro modo.

### 3. O peso é quase o mesmo em quase todo perfil

"Outro motivo" entre quem precisava, Brasil [2006-ibge-sidra-motivos-nao-obtencao-financiamento] [2006-ibge-sidra-3622-motivos-perfil-fao] (cálculo do agente):

| Recorte | % |
|---|---|
| Agricultura familiar (total) | 25,9 |
| Proprietário / arrendatário / parceiro / ocupante / sem área (familiar) | 25,4 / 26,2 / 25,0 / 26,1 / 25,8 |
| **Assentado sem titulação definitiva** (familiar) | **31,4** |
| Lavoura temporária / permanente / pecuária (familiar) | 25,8 / 25,5 / 26,3 |
| Área até 100 ha (todos os produtores) | 24,6 a 27,0 |
| **Área de 500 ha ou mais** (todos) | **34,9 a 44,4** |
| Muito integrado / integrado / pouco integrado ao mercado (todos) | 26,6 / 24,2 / 25,6 |

- **Assentados** destoam: mais "outro" (31,4%), bem menos medo de dívida (23,5% contra 43,8% na agricultura familiar) e mais falta de pagamento anterior (15,0% contra 6,5%).
- **Mato Grosso:** 29,5% na agricultura familiar; entre assentados familiares, **35,7%** (35,4% considerando todos os produtores). Os 35% citados em `panorama-credito-rural-mt.md` usam o mesmo universo (quem precisava).
- **Estados** (agricultura familiar): de 14,0% (RJ) a 33,6% (SE); Nordeste e Centro-Oeste ficam em torno de 27%, Sudeste em 19%.
- **Alguns recortes pequenos têm valores altos** (por exemplo, parceiros em MT, com 164 estabelecimentos); não tirar conclusão deles.

> Interpretação: um peso estável entre proprietários e ocupantes, e entre pouco e muito integrados, combina com uma mistura de motivos espalhada por todos os perfis, e não com uma causa única ligada a um grupo. Não prova isso: a composição pode mudar mesmo com o total igual. Entre assentados há algo específico a investigar.

### 4. Hipóteses para o conteúdo

Nenhum estudo encontrado decompõe o "outro" do Censo. A tabela reúne motivos que aparecem em pesquisas de campo e que não têm categoria própria clara no Censo.

| Hipótese | Evidência | Força |
|---|---|---|
| **Custo do processo e do crédito** (juros, tarifas de conta, cartório, viagens) | tarifas e viagens entre quem parou [2008-copetti-pronaf-alegria-rs]; juros citados dentro de "outro" [2021-cna-senar-pesquisa-produtores-ateg] | fraca a média (parte pode ter sido marcada como burocracia) |
| **Aposentadoria ou outra renda, idade** | aposentados que não quiseram mais pegar [2008-copetti-pronaf-alegria-rs] | fraca (parte pode ser "não precisou") |
| **Recusa do aval solidário ou de avalista** | motivo de destaque em Alegria-RS [2008-copetti-pronaf-alegria-rs] | fraca (pode ter sido marcado como garantia) |
| **Medo de perder a garantia ou de não pagar por clima e preço** | [2018-carrer-credito-ilp-anpec], [2013-carrer-demanda-credito-pecuaristas-sp], [2008-copetti-pronaf-alegria-rs] | fraca (pode ter sido marcado como medo de dívida) |
| **Não se enquadrar nas regras ou no limite** | 16,7% dos que nunca usaram, num assentamento [2021-schinatto-carrara-pronaf-assentamento-primavera]; limite e renda de enquadramento [2021-cna-senar-pesquisa-produtores-ateg] | fraca |
| **Nome com restrição (SPC/Serasa)** | [2008-copetti-pronaf-alegria-rs] | fraca |
| **Banco sem recurso ou sem a linha** | [2021-cna-senar-pesquisa-produtores-ateg], [2008-copetti-pronaf-alegria-rs], [2013-carrer-demanda-credito-pecuaristas-sp] | fraca |
| **Uso de recursos próprios** | [2013-carrer-demanda-credito-pecuaristas-sp], [2021-schinatto-carrara-pronaf-assentamento-primavera] | fraca (provavelmente "não precisou") |
| **Empréstimo de anos anteriores ainda em curso** | só o recorte do manual, que pergunta sobre 2006 [2006-ibge-censo-agro-questionario-manual] | especulativa |

**LACUNA:** não achamos percentuais sobre idade, distância, autoconsumo, risco climático, falta de projeto ou de assistência técnica, pedido recusado ou em análise, nem integração com agroindústria como motivo de não tomar crédito.

### 5. Referência mais recente (outro universo)

Entre produtores atendidos pelo Senar que já tinham tomado crédito e em 2020 não conseguiram ou não tentaram: dívidas anteriores 26,1%, documentação da propriedade 21,6%, outro 19,4%, limite individual 12,6%, documentação pessoal 9,9% [2021-cna-senar-pesquisa-produtores-ateg]. Não comparável ao Censo.

## Cruzamentos

- Barreiras: `burocracia`, `garantias`, `documentacao`, `regularizacao-fundiaria`, `endividamento`, `custo-juros`, `desenho-produto`, `risco-climatico`.
- Dados: Censo 2006 (tabelas 828, 1119, 1887 e 3622) x estudos de campo de RS, SP, MT e pesquisa nacional do Senar.

## Implicações para a solução

> Interpretação:
> - Não vender uma solução como resposta ao "outro motivo": ele é desconhecido.
> - A forma de descobrir é perguntar em aberto. Roteiro para as entrevistas já propostas em `solucoes-por-motivo-mt.md`:
>   1. Você já pensou em pegar crédito? Por que não pegou? (resposta livre, antes de mostrar opções)
>   2. Teve mais de um motivo? Qual pesou mais?
>   3. Chegou a ir ao banco ou cooperativa? Houve recusa? Que explicação deram?
>   4. Quanto custaria ir atrás (viagens, taxas, cartório, tempo)?
>   5. Tem aposentadoria ou outra renda? Já tem empréstimo em andamento?
>   6. Aceitaria aval em grupo? Daria a terra ou máquina como garantia?
>   7. Já perdeu safra? Isso muda a decisão?
> - Incluir assentados na amostra, porque são o grupo que destoa.

## Limitações

- Dado de 2006, anterior ao CAR como exigência de crédito e ao CAF.
- Um motivo por estabelecimento; motivos secundários somem.
- Os estudos de campo são pequenos e locais (exceto o da CNA, restrito a atendidos pelo Senar) e vários são de outra época.
- "Quem precisava" é rótulo nosso para quem não respondeu "não precisou".
