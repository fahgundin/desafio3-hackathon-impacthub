---
titulo: "Dados de regularização como porta de entrada: origem e tratamento"
tipo: dado
autor: gui-magalhaes
agente: claude-code
criado: 2026-11-27
atualizado: 2026-11-27
status: rascunho
confianca: media
fontes: [2025-cpi-onde-estamos-car-relatorio-completo, 2023-semas-pa-programa-regulariza-para, 2025-cna-retificar-cop30, 2026-incra-relatorio-gestao-2025, 2025-iterpa-sicarf-1-milhao-hectares, 2025-interpi-pi-titulacao-terras, 2026-tjmt-titulos-definitivos-mt, 2026-agenciagov-floresta-amazonia-pagamentos, 2025-incra-portaria-12-precos-georreferenciamento, 2026-ufpr-regularizacao-ambiental-sudeste-para, 2024-cpi-car-a-car-instituicoes-financeiras, 2023-cmn-resolucao-5102-juros-car]
tags: [eixo-ambiental, regularizacao-ambiental, regularizacao-fundiaria, car, pra]
---

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| `regularizacao-car-pra-estados-2025.csv` | Situação do CAR e do PRA por UF em nov/2025: análises iniciadas, validados e termos de compromisso |
| `regularizacao-indicadores-iniciativas.csv` | Indicadores de programas de regularização (CAR, PRA, titulação, georreferenciamento) com fonte e observação |

## Origem

- **Estados:** `2025-cpi-onde-estamos-car-relatorio-completo` (CPI/PUC-Rio, relatório completo de 2025, com dados dos órgãos estaduais até novembro de 2025). Link: <https://www.climatepolicyinitiative.org/wp-content/uploads/2025/10/REL-Onde-Estamos-Edicao-2025.pdf>.
- **Indicadores:** cada linha traz o id da ficha em `pesquisa/fontes/`, com o link e a data de acesso.
- **Data de extração:** 2026-11-27 (PDFs e páginas lidos manualmente, sem API).

## Tratamento

- Os números foram transcritos à mão do texto corrido do relatório; não houve cálculo, exceto onde a observação diz "ESTIMATIVA" ou traz a conta (base nacional estimada de cerca de 8,04 milhões de CAR = 724.000 / 0,09; conversão do RetifiCAR = 454 / 5.658 = 8%).
- Valores com "cerca de" no relatório foram arredondados a milhares (por exemplo, ES com 95 mil análises e 80 mil validados).
- Para as UFs de menor porte (AP, AM, MA, PI, TO, RR, RN, PB, SE, PE), análises iniciadas e percentuais foram lidos da Figura 3 do relatório, cuja extração do PDF saiu desordenada; **conferir no PDF** antes de usar em publicação. Células vazias indicam dado não encontrado no trecho lido.
- O PR aparece com 284 mil análises iniciadas (quadro geral); o relatório traz também 210 mil em outro trecho, provavelmente só do módulo dinamizado.
- Os termos de compromisso de GO e MG são de PRA autodeclaratório e não são comparáveis aos demais; os de MS são só os autodeclaratórios já aprovados.
- Os percentuais de análise iniciada de MA, PI, TO, RR, RN, PB, SE e PE são da Figura 3, não do texto.

## Limitações

Não há recorte por tamanho de imóvel nem por agricultura familiar. Os números vêm de órgãos estaduais e de comunicação institucional (RetifiCAR, Iterpa, Interpi, Semas-PA); nenhum foi auditado. O preço por hectare do Incra é de contratação própria do órgão, não do mercado.
