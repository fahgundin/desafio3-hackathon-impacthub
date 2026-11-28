# PROJETO.md — Linha central do projeto

> Definida em 2026-11-28 por gui-magalhaes e registrada em `DECISOES.md`. **Toda pesquisa, análise e conclusão do repositório se orienta por este arquivo** (ver `AGENTS.md`, seções 1 e 6). Mudanças nesta linha central se registram em `DECISOES.md`, no mesmo commit.

## Em uma frase

Um software que ajuda pequenos produtores rurais a se adequarem à legislação ambiental e a obterem a documentação necessária, em duas frentes: o **produtor**, atendido principalmente pelo WhatsApp, e o **consultor** (do governo, do banco, da ONG), que opera uma interface própria ligada a uma base centralizada.

## O problema que ele ataca

A pesquisa mostra que o pequeno produtor esbarra numa cadeia de documentos e cadastros (CAF, terra, CAR, projeto técnico, banco), que cada etapa tem seu canal e seu órgão, e que nenhuma ferramenta existente amarra a jornada inteira. Os modelos que chegam ao produtor mais pobre têm um intermediário humano na ponta. Ver:

- `pesquisa/analises/plataformas-existentes-pequeno-produtor.md` (furos de mercado)
- `pesquisa/analises/sintese-motivos-mt.md` (cadeia de motivos de não acesso ao crédito)
- `pesquisa/eixo-ambiental/analises/mapa-impeditivos-regularizacao.md` e os catálogos de documentos ambientais e fundiários
- `apresentacoes/` (sínteses visuais)

## As duas frentes

### Frente 1: o produtor rural (WhatsApp)

Interface **primariamente via WhatsApp**, simples e concisa, com **áudio e texto**. Pelo WhatsApp o produtor pode:

- **acompanhar** os processos de documentação em andamento;
- **receber avisos** sobre notificações do CAR, multas e outras pendências;
- **informar por áudio** dados sobre a sua situação, a propriedade, a produção e outros;
- **receber orientações**;
- ser **conectado a intermediários**: consultores de instituições financeiras públicas e privadas, órgãos governamentais e outros;
- **iniciar processos** de emissão de documentos e acompanhá-los.

### Frente 2: o consultor (governo, banco, ONG)

Interface **simples e rápida** para o consultor, que é **treinado** para usá-la:

- ligada à **ficha do produtor** obtida pelo WhatsApp, mas que **também pode ser criada sem ela**;
- com telas e campos para preencher **dados e documentos** que o consultor obtém diretamente com o produtor, indo à propriedade e observando, ou perguntando;
- os dados ficam numa **base centralizada**, que permite o **preenchimento automático** de vários documentos de que o produtor precisa;
- permite **consultas a cadastros oficiais**.

## Princípios de desenho (decididos)

1. **O produtor não preenche formulário longo.** Ele provavelmente é mais velho, tem pouca escolaridade e pouca interação com tecnologia. O que é complexo fica com o consultor treinado.
2. **WhatsApp com áudio** é o canal do produtor, porque é o que ele já usa.
3. **Uma ficha única por produtor**, alimentada pelos dois lados e reaproveitada em vários documentos.
4. **O consultor é o operador** da parte técnica: coleta, preenchimento, consulta a cadastros, encaminhamento.
5. **Vários tipos de intermediário** usam a mesma base: governo, bancos públicos e privados, ONGs.

## O que ainda está em aberto

A análise crítica da ideia está em `pesquisa/analises/analise-ideia-central-projeto.md`, com os pontos de fricção, o que ficou de fora da descrição e as perguntas sem resposta. Os principais, em resumo:

- de onde vêm os dados para os **avisos** (notificação do CAR, multas) e quais cadastros oficiais podem ser consultados de verdade;
- o que o software **emite**, o que só **prepara e acompanha**, e com que procuração ou assinatura;
- **privacidade e consentimento**: o que cada tipo de intermediário (banco, órgão ambiental, ONG) pode ver;
- o **componente geoespacial** (perímetro do imóvel), necessário para CAR, PRA e Prodes;
- **quem paga** e como o consultor é levado a adotar a ferramenta;
- o **primeiro recorte** (estado, documentos e parceiros do piloto).

## Como este arquivo orienta o trabalho

- Toda análise nova termina a seção `## Implicações para a solução` dizendo o que o achado significa **para este projeto**: o que ele sustenta, o que ele contradiz e o que fica por testar.
- Pesquisas novas devem preferir as perguntas em aberto acima.
- Este arquivo descreve a ideia; **não é fonte de dado**. Números e afirmações factuais continuam nas notas de `pesquisa/`, com ficha de fonte.
