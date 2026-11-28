---
titulo: Sentinela Rural — Observatório de Mato Grosso (CAR no SICAR e no SIMCAR, cobertura territorial e validação)
tipo: fonte
autor: fahgundin
agente: claude-code
criado: 2026-11-28
atualizado: 2026-11-28
status: rascunho
confianca: media
fontes: []
tags: [mato-grosso, car, regularizacao-fundiaria, sema, simcar, sicar]
---

## Referência
- **Publicação:** Sentinela Rural (Mariotti Regen), *Observatório Sentinela — Mato Grosso: dados ambientais do estado*.
- **Link:** https://sentinelarural.mariottiregen.com.br/observatorio/mt
- **Acesso:** 28/11/2026, página lida na íntegra (HTML baixado e convertido em texto).
- **Data dos agregados:** "calculados em 28/11/2026". Cada fonte tem data própria.
- **Bases que o painel declara usar:** SICAR federal (download do SFB) e espelho semanal da base pública do SIMCAR/SEMA-MT, cruzados com FUNAI, CNUC/MMA e a malha do IBGE.
- **Natureza:** é uma empresa privada que vende relatórios por imóvel. **Não é fonte oficial**, mas agrega bases oficiais e declara o método.

## Resumo
Painel ambiental de MT que separa as duas bases do CAR: o SICAR federal e o SIMCAR estadual da SEMA-MT. Calcula a área do estado sem CAR (por união geométrica, sem contar duas vezes) e a validação na base estadual.

## Dados-chave

| Indicador | Valor | Base |
|---|---|---|
| Cadastros no SICAR federal | 205.058 | SICAR/SFB, todas as situações |
| … ativos | 166.925 | SICAR |
| … suspensos | 27.261 | SICAR |
| … pendentes | 10.260 | SICAR |
| … cancelados | 586 | SICAR |
| Cadastros distintos no SIMCAR estadual | 179.384 | SIMCAR/SEMA-MT |
| Requerimentos no SIMCAR | 196.016 | SIMCAR ("re-cadastro gera mais de um processo por imóvel") |
| CARs do SIMCAR com recibo federal | 164.131 | SIMCAR × SICAR |
| CARs federais sem par na base estadual | 40.927 | SIMCAR × SICAR |
| **Validados no SIMCAR** | **14.777 (7,2%)** | SIMCAR |
| Painel oficial do SFB (extração de 07/07/2026) | 201.591 cadastros em MT | citado pelo painel |
| Área do estado com CAR (área única) | 70,1 M ha (**78%**) | SICAR |
| Terra Indígena fora de CAR | 13,5 M ha (15%) | SICAR × FUNAI |
| UC fora de CAR e de TI | 947 mil ha (1%) | SICAR × CNUC |
| **Sem CAR, fora de TI e UC** | **5,7 M ha (6% do estado)** | SICAR |
| Soma das áreas declaradas | 90,1 M ha; 20,0 M ha contados em dobro | SICAR |
| Cadastros com sobreposição relevante | **129.834 (64,2%)** | SICAR; critério: ≥ 1 ha ou ≥ 5% da área do imóvel |
| Embargos ativos | 16.377 (2,2 M ha) | — |

## Barreiras relacionadas
`regularizacao-fundiaria`, `burocracia`, `documentacao`

## Limitações
- **Não informa quantas pessoas ou estabelecimentos estão sem CAR.** A medida de quem está fora do CAR é por **área**.
- Não há recorte por tamanho de imóvel nem por agricultura familiar.
- **Os números de validação não batem entre as fontes:**
  - Este painel: 7,2% (14.777 cadastros).
  - Boletim da SEMA de abril/2026, visto só no resumo de busca: "42.335 cadastros validados". URL: https://cenariomt.com.br/mato-grosso/mato-grosso-ultrapassa-42-mil-cadastros-ambientais-validados-com-avanco-do-car-digital-2-0/
  - CPI 2025 [2025-cpi-onde-estamos-car-relatorio-estados]: 21%.
  - A diferença pode vir do denominador (cadastros ou requerimentos), do conceito de "validado" (com ou sem pendência) e da data. **LACUNA:** conferir no painel oficial do SFB ou da SEMA.
- Fonte privada com interesse comercial. Os números não foram conferidos de forma independente.
