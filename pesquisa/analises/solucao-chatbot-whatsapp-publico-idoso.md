---
titulo: "Chatbot no WhatsApp para a papelada do crédito, com foco no agricultor idoso"
tipo: analise
autor: cuasare
agente: claude-code
criado: 2026-11-28
atualizado: 2026-11-28
status: rascunho
confianca: media
fontes: [2006-ibge-sidra-motivos-nao-obtencao-financiamento, 2006-ibge-censo-agro-motivo-sem-financiamento, 2021-ipea-perfil-dirigentes-agricultura-familiar, 2019-agenciabrasil-campo-mais-velho, 2021-cmn-resolucao-4889-pronaf-mcr-10, 2025-mda-portaria-19-caf, 2026-cmn-resolucao-5323-pronaf, 2020-cmn-resolucao-4883-condicoes-basicas-credito-rural, 2026-bcb-mcr-2-9-impedimentos-atualizacao-756, 2025-embrapa-raimundo-assistente-whatsapp, 2026-azapai-raimundo-pagina, 2026-meta-precos-whatsapp-business, 2026-meta-termos-whatsapp-business-platform, 2026-anthropic-visao-geral-modelos-claude]
tags: [documentacao, burocracia, regularizacao-fundiaria, educacao-financeira, chatbot, whatsapp, idade]
---

## Pergunta

Faz sentido um intermediário em conversa (WhatsApp, áudio, poucas mensagens) que ajude o agricultor, em especial o idoso, a resolver os documentos até o crédito? O que as fontes dizem sobre o público, as regras e as restrições?

> Interpretação: é uma direção **em discussão** pelo time em 2026-11-28. Ainda não está registrada em `DECISOES.md`.

## Método

Cruzamento de notas já existentes com buscas e leituras em 2026-11-28. Nenhuma entrevista de campo. O concorrente mais próximo foi testado em [teste-raimundo-documentacao](teste-raimundo-documentacao.md).

## Achados

### Peso da burocracia

- No Censo 2006, entre os familiares sem financiamento, 50,1% disseram não precisar, 21,9% ter medo de dívida e 8,4% citaram burocracia [2006-ibge-sidra-motivos-nao-obtencao-financiamento].
- Tirando quem não precisou, burocracia foi 16,8% [2006-ibge-censo-agro-motivo-sem-financiamento].
- **LACUNA:** não vimos medição de quem desiste por achar que não vai conseguir os documentos. É hipótese do time.

### O público

- Na agricultura familiar, os dirigentes com mais de 55 anos passaram de 39% (2006) para 49% (2017); em 2017, 25% tinham mais de 65 [2021-ipea-perfil-dirigentes-agricultura-familiar].
- 26% dos dirigentes familiares não sabiam ler nem escrever (42% no Nordeste) [2021-ipea-perfil-dirigentes-agricultura-familiar].
- Entre todos os produtores, o número dos que recebem aposentadoria subiu 92% de 2006 a 2017 [2019-agenciabrasil-campo-mais-velho].

### Regras que respondem às dúvidas mais prováveis

| Dúvida | Regra | Ressalva |
|---|---|---|
| "Não tenho escritura" | Posseiros, arrendatários, parceiros e assentados estão entre os beneficiários do Pronaf [2021-cmn-resolucao-4889-pronaf-mcr-10] | CAR exigido [2020-cmn-resolucao-4883-condicoes-basicas-credito-rural] [2026-bcb-mcr-2-9-impedimentos-atualizacao-756]; o CAF ativo basta no Pronaf B, nas demais linhas o banco decide [2026-cmn-resolucao-5323-pronaf] |
| "Sou aposentado" | Proventos previdenciários rurais não entram na renda bruta familiar do CAF [2025-mda-portaria-19-caf, art. 5º, § 3º] | Os demais requisitos continuam |
| "Não tenho como provar renda" | Autodeclaração aceita com renda familiar abaixo de R$ 82.000 [2025-mda-portaria-19-caf, art. 8º] | Regra do CAF; o banco pode pedir mais |
| "Vai custar caro" | Inscrição no CAF é gratuita [2025-mda-portaria-19-caf, art. 20] | Outros documentos podem ter custo |
| "Estou velho demais" | **LACUNA:** não vimos limite de idade nas fontes lidas | Regras de banco e de seguro não foram verificadas |

O detalhamento por documento está no [catálogo de documentos fundiários e cadastrais](../eixo-ambiental/analises/catalogo-documentos-fundiarios.md).

### Concorrência

O RAImundo, assistente no WhatsApp ligado à Embrapa e ministérios, entende áudio [2026-azapai-raimundo-pagina] e foi lançado dizendo explicar requisitos e documentos do Pronaf [2025-embrapa-raimundo-assistente-whatsapp]. WhatsApp com áudio, sozinho, não é diferencial.

### Restrições técnicas

- **Termos:** provedores de IA são barrados quando a IA é a funcionalidade principal oferecida [2026-meta-termos-whatsapp-business-platform].
- **Custo:** desde 1/10/2026, 1.000 mensagens de serviço grátis por número ao mês; organizações governamentais e sem fins lucrativos elegíveis seguem sem cobrança até 31/12/2027 [2026-meta-precos-whatsapp-business].
- **ESTIMATIVA:** com 25 mensagens do bot por família, 1.000 / 25 = 40 famílias por mês na franquia; enviar texto e áudio em cada resposta reduz para cerca de 20. As 25 mensagens são suposição do agente.
- **Lembretes:** fora da janela de 24 horas é preciso mensagem-modelo aprovada (conhecimento geral do agente; **LACUNA:** conferir regra e preço).
- **Áudio:** os modelos Claude atuais listam texto e imagem como entradas; áudio não é listado [2026-anthropic-visao-geral-modelos-claude]. A transcrição precisaria de outro serviço.

## Cruzamentos

Barreiras `documentacao`, `regularizacao-fundiaria`, `burocracia` e `educacao-financeira` cruzadas com idade e escolaridade do público e com as ferramentas existentes (ver [software-acesso-credito-sintese](software-acesso-credito-sintese.md)).

## Implicações para a solução

> Interpretação (hipóteses do agente, não validadas):
> 1. Desenhar para a pessoa **junto com um ajudante** (família, sindicato, Emater), não para uso sozinho.
> 2. Uma pergunta por vez, em linguagem simples, com áudio e confirmação do que foi entendido.
> 3. Regras fixas e com fonte decidem o que falta; a IA só entende e explica.
> 4. Conferir o caminho inteiro (CAF, CAR, linha, banco) e acompanhar até concluir.
> 5. Na primeira versão, não pedir foto de documento nem senha do gov.br, e tratar "não quero crédito" como resposta válida.
> 6. Protótipo pequeno: um perfil (aposentado rural sem escritura), um estado (MT) e cerca de seis perguntas. Se a conta oficial do WhatsApp demorar, simular a conversa numa tela.

## Limitações

- Dados de motivo são de 2006, anteriores ao CAF e ao CAR obrigatório.
- Nenhuma conversa com agricultor idoso, emissor de CAF ou gerente de banco.
- **LACUNA:** o que perguntar em campo: onde as pessoas param, quem as ajuda, se há exigência por idade, se usam WhatsApp e áudio.
