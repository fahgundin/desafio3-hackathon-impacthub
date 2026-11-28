---
titulo: "Proposta de solução: acompanhamento do acesso ao crédito com WhatsApp para o agricultor e painel para o intermediário (nome provisório)"
tipo: analise
autor: fahgundin
agente: claude-code
criado: 2026-11-28
atualizado: 2026-11-28
status: rascunho
confianca: media
fontes: [2006-ibge-sidra-motivos-nao-obtencao-financiamento, 2026-govbr-servico-acesso-pronaf, 2025-govbr-servico-inscricao-caf, 2025-mda-portaria-19-caf, 2026-bcb-mcr-2-9-impedimentos-atualizacao-756, 2026-cmn-embargos-credito-rural, 2026-ibama-termos-de-embargo, 2025-cpi-onde-estamos-car-relatorio-completo, 2026-sentinelarural-observatorio-mt-car, 2025-agenciagov-internet-rural-pnad, 2025-mobiletime-tic-domicilios-2025, 2025-agenciagov-contrata-brasil-paa, 2021-ipea-perfil-dirigentes-agricultura-familiar, 2025-embrapa-raimundo-assistente-whatsapp, 2026-azapai-raimundo-pagina, 2026-meta-precos-whatsapp-business, 2026-meta-termos-whatsapp-business-platform, 2017-ibge-censo-agropecuario, 2025-cmn-voto-82-prodes-escalonamento]
tags: [solucao, burocracia, assistencia-tecnica, documentacao, educacao-financeira, regularizacao-fundiaria, whatsapp, mato-grosso]
---

## Pergunta
Como desenhar uma solução simples que acompanhe a família do primeiro contato até o contrato de crédito, ataque as barreiras encontradas (medo de dívida, burocracia, falta de alguém na ponta) e caiba num hackathon?

## Método
- Síntese das análises do repositório:
  - `sintese-motivos-mt`;
  - `regulamentacao-estadual-27-ufs`;
  - `regularizacao-credito-e-meio-ambiente`;
  - `embargos-brasil-credito`;
  - `plataformas-existentes-pequeno-produtor` (gui-magalhaes).
- Ponto de partida: a proposta de chatbot de cuasare (`solucao-chatbot-whatsapp-publico-idoso.md`), que já levantou o público, as regras do WhatsApp, o custo e o concorrente RAImundo. Esta nota **não repete** esses pontos. Ela acrescenta a ficha da família, o painel do intermediário e o acompanhamento ao longo do tempo.
- **Nome:** ainda não decidido pelo time (ver "Nome" abaixo).
- Tudo o que está em **Achados** é proposta de desenho. É **hipótese** até ser validado em campo.

## Achados

### O problema que a solução ataca
- **Jornada longa, sem dono.** O acesso ao Pronaf passa por várias etapas e órgãos: CAF na Rede CAF; imóvel e CAR na SEMA, no Intermat ou no Incra; projeto com a ATER; análise e contrato no banco [2026-govbr-servico-acesso-pronaf, 2025-govbr-servico-inscricao-caf]. O gov.br estima até 1 mês de espera por etapa, sem prazo total [2026-govbr-servico-acesso-pronaf].
- **As barreiras com mais evidência são de processo:**
  - medo de dívida: 22% dos agricultores familiares sem crédito em 2006;
  - burocracia: 8% no país e 33% em MT [2006-ibge-sidra-motivos-nao-obtencao-financiamento];
  - falta de alguém na ponta: a ATER alcança 12,5% dos familiares em MT [2017-ibge-censo-agropecuario].
- **Prazos que tiram a família do crédito por omissão:**
  - a notificação do CAR é única e, se não for respondida, o cadastro é cancelado [2025-cpi-onde-estamos-car-relatorio-completo];
  - o CAF vence [2025-mda-portaria-19-caf];
  - a exceção para embargos pequenos vale até 30/06/2027 [2026-cmn-embargos-credito-rural];
  - a checagem do Prodes começa em 03/01/2028 para imóveis de até 4 módulos fiscais [2026-bcb-mcr-2-9-impedimentos-atualizacao-756].
- **Avisar funciona.** No CAR, SP (FaleCAR) e o Acre (contato ativo) avançaram avisando o produtor [2025-cpi-onde-estamos-car-relatorio-completo].

### A proposta: uma ficha, duas janelas

```
            ┌──────────── FICHA DA FAMÍLIA ────────────┐
            │ CAF · terra · CAR · embargo · projeto ·   │
            │ banco · próximo passo · responsável ·     │
            │ prazos · histórico                        │
            └───────────────────────────────────────────┘
     WhatsApp (agricultor)    Painel (intermediário)    Checagens automáticas
     status, fotos de docs,   fila por etapa, alertas,  embargo (Ibama), CAR,
     alertas, pedir ajuda     responde pelo mesmo nº    validade do CAF, Prodes
```

| Quem age | O que faz | O que acontece do outro lado |
|---|---|---|
| Agricultor (WhatsApp) | "Quero pedir crédito" (texto ou áudio) | Cria a ficha; a família entra na fila do intermediário da região |
| Agricultor | Envia foto do CAF ou do recibo do CAR | O documento entra na ficha para conferência |
| Checagem automática | Encontra embargo, CAR pendente ou CAF vencendo | Alerta no painel e mensagem ao agricultor com o que fazer e onde ir |
| Intermediário (painel) | Marca uma etapa como concluída | O agricultor recebe o próximo passo e a lista de documentos |
| Agricultor | "Não entendi" ou "tenho medo de não pagar" | Vira tarefa para uma pessoa, que responde pelo mesmo número |

**Regras de desenho:**
1. **Um número só para o agricultor.** Por trás, responde o bot ou uma pessoa.
2. **O bot resolve o simples e passa o resto adiante.** Status, checklist e lembretes ficam com o bot; dúvida, medo e caso complexo vão para uma pessoa.
   > Interpretação: o medo de dívida pede conversa, não automação.
3. **O painel organiza a fila do intermediário,** priorizando quem está perto de um prazo. O intermediário pode ser técnico da Empaer, sindicato, cooperativa ou agente comunitário.

### O que diferencia de quem já existe
- O RAImundo (Embrapa) **explica** requisitos e documentos no WhatsApp, inclusive por áudio [2025-embrapa-raimundo-assistente-whatsapp, 2026-azapai-raimundo-pagina]. Como nota cuasare, WhatsApp com áudio, sozinho, não diferencia.
- **O diferencial está em três coisas:**
  - acompanhar a situação **desta família** ao longo do tempo;
  - checar bases públicas, como os embargos do Ibama, que já estão no pipeline do repositório [2026-ibama-termos-de-embargo];
  - ligar a família a **uma pessoa** que a leva ao banco.
- Nenhuma das plataformas mapeadas acompanha a jornada inteira (`plataformas-existentes-pequeno-produtor`).

### Por que WhatsApp e não aplicativo
- 84,8% da população rural usava internet em 2024 [2025-agenciagov-internet-rural-pnad], mas só 15% dos domicílios rurais têm computador [2025-mobiletime-tic-domicilios-2025].
- O Contrata+Brasil já avisa agricultores por WhatsApp [2025-agenciagov-contrata-brasil-paa].
- 26% dos dirigentes familiares não sabiam ler nem escrever em 2017 [2021-ipea-perfil-dirigentes-agricultura-familiar]. Por isso, áudio é requisito.

### MVP para o hackathon
- **WhatsApp:** conversa simulada com checklist e áudio.
- **Checagem real:** embargo, usando os dados abertos do Ibama.
- **Painel:** lista de famílias por etapa e 2 ou 3 alertas de prazo, com uma base fictícia de famílias de MT (Baixada Cuiabana e Araguaia).
- **Gancho climático:** prazos de 2027 e 2028. Regularizar antes destrava o crédito e recupera vegetação (`regularizacao-credito-e-meio-ambiente`).

### Nome
Ainda não decidido pelo time. Sugestões do agente, a conferir em registro de marca:

| Nome | Ideia |
|---|---|
| **Porteira** | Abrir a porteira do crédito. Imagem rural conhecida e ligada à "porta de entrada" da regularização |
| **Caderneta** | O caderninho onde o agricultor anota tudo; a ficha da família |
| **Trilha do Crédito** | A jornada em etapas, com alguém guiando |
| **Roça Pronta** | Pronta para pedir crédito |
| **Ponte** | Liga o agricultor a quem o leva ao banco |

## Cruzamentos
- **Barreiras:** `burocracia` e `documentacao` (checklist e prazos), `assistencia-tecnica` (painel do intermediário), `educacao-financeira` e medo de dívida (escalar para uma pessoa), `regularizacao-fundiaria` (CAR, embargo, Prodes).
- **Dados:** motivos do Censo 2006; ATER e crédito por município de MT (`iniciativas-vs-exclusao-mt`); embargos do Ibama (`pesquisa/dados/ibama/`); prazos do MCR 2-9.
- **Outras propostas:** complementa o chatbot de cuasare (o público idoso e as regras do WhatsApp continuam valendo) e o "navegador de documentos" de `regulamentacao-estadual-mt`.

## Implicações para a solução
1. Apresentar como **"WhatsApp para o agricultor + painel para quem o leva ao banco"**, não como um bot.
2. **Piloto em MT** com um parceiro intermediário: Empaer, sindicato ou cooperativa.
3. **Métricas:**
   - famílias com CAF renovado;
   - CAR sem pendência;
   - embargos com saída encaminhada;
   - contratos assinados;
   - tempo entre o primeiro contato e o contrato.

## Limitações
- **Hipóteses a validar em entrevistas:**
  - o agricultor usa o bot ou prefere falar com alguém;
  - o intermediário adota o painel; sem esse lado, a solução vira só um checklist.
- **LACUNA:**
  - se o CAF e a situação do CAR podem ser consultados automaticamente ou só com documento enviado pelo agricultor;
  - quem paga as mensagens. Organizações governamentais e sem fins lucrativos elegíveis não pagam até 31/12/2027 [2026-meta-precos-whatsapp-business]. Depois disso, as opções seriam o estado, o banco ou a cooperativa;
  - as regras de uso de IA na plataforma do WhatsApp [2026-meta-termos-whatsapp-business-platform].
- **LGPD:** CPF, situação do CAR e dívidas são dados pessoais. A solução precisa de consentimento explícito, e cada intermediário só vê as famílias da sua área.
