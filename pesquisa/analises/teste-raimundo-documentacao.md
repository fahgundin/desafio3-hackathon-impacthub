---
titulo: "Teste do RAImundo na documentação da terra: o que acertou e o que faltou"
tipo: analise
autor: cuasare
agente: claude-code
criado: 2026-11-28
atualizado: 2026-11-28
status: rascunho
confianca: baixa
fontes: [2026-time-teste-raimundo-whatsapp, 2025-mda-portaria-19-caf, 2026-cmn-resolucao-5323-pronaf, 2020-cmn-resolucao-4883-condicoes-basicas-credito-rural, 2026-bcb-mcr-2-9-impedimentos-atualizacao-756, 2026-azapai-raimundo-pagina]
tags: [chatbot, whatsapp, plataforma-existente, documentacao, regularizacao-fundiaria, burocracia]
---

## Pergunta

O RAImundo já faz o papel de intermediário na documentação do crédito para um agricultor idoso sem escritura?

## Método

Teste em 2026-11-28 com um caso inventado (68 anos, aposentadoria rural, terra de herança sem inventário, Cáceres-MT) [2026-time-teste-raimundo-whatsapp]. Transcrição em [teste-raimundo-2026-11-28](../dados/teste-raimundo-2026-11-28.md). Respostas comparadas com as normas já fichadas.

## Achados

| Ponto | Resultado | Referência |
|---|---|---|
| Perguntou antes de responder | Sim, mas seis perguntas de uma vez, com termos difíceis | [2026-time-teste-raimundo-whatsapp] |
| Aposentadoria rural | Acertou: não conta contra o cadastro | [2025-mda-portaria-19-caf, art. 5º, § 3º] |
| Renda sem IRPF nem bloco | Citou a autodeclaração | [2025-mda-portaria-19-caf, art. 8º] |
| Sem escritura | Citou autodeclaração de ocupação e declaração de consentimento e alertou que não substituem inventário (na resposta 1 não as citou) | [2025-mda-portaria-19-caf] |
| Idade | Não inventou limite | [2026-time-teste-raimundo-whatsapp] |
| Privacidade | Pediu para não mandar documentos | [2026-time-teste-raimundo-whatsapp] |
| **CAR** | **Não apareceu no passo a passo** (a resposta 1 só diz que não confirma a regularidade do CAR) | CAR é condição de crédito, com exceções que não se aplicam a este caso [2020-cmn-resolucao-4883-condicoes-basicas-credito-rural] [2026-bcb-mcr-2-9-impedimentos-atualizacao-756] |
| Pronaf B | Não citado | O CAF ativo basta para comprovar o vínculo no Grupo B [2026-cmn-resolucao-5323-pronaf] |
| Sindicato como emissor | Não avisou da possível restrição a filiados | [2025-mda-portaria-19-caf, art. 21] |
| Palavras simples | Texto longo, com links e jargão, apesar do pedido | [2026-time-teste-raimundo-whatsapp] |
| Citação da norma de renda | Citou "Portaria nº 20 consolidada, art. 5º"; a regra fichada pelo time está na Portaria 19/2025 | **LACUNA:** o arquivo citado não foi lido |
| Link da resposta 1 | Difere do endereço achado em busca (falta "obras-") | **LACUNA:** nenhum dos dois foi aberto |

**LACUNA:** não foi verificado se o Sindicato dos Trabalhadores Rurais de Cáceres está na lista de emissores.

## Cruzamentos

A página do produto não menciona Pronaf, CAF nem lista de documentos [2026-azapai-raimundo-pagina], mas no teste ele tratou dos três: faz mais do que a página indica.

## Implicações para a solução

> Interpretação:
> - Outro assistente que apenas explique documentos tende a duplicar o RAImundo.
> - O espaço parece estar em um passo por vez e simples, na conferência do caminho inteiro (para não faltar o CAR) e no acompanhamento.
> - A omissão do CAR é um bom exemplo para o pitch, apresentado como resultado de **um** teste.

## Limitações

- Um caso e uma rodada; respostas de IA variam.
- Texto exato enviado, modo (texto ou áudio) e versão do assistente não registrados.
- **LACUNA:** ainda não testados: pedido de simplificação em áudio, se ele traz o CAR quando perguntado sobre o que falta, e lembretes.
