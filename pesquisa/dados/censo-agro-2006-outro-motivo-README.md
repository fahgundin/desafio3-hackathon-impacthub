---
titulo: "Censo Agro 2006: peso de Outro motivo por recorte"
tipo: dado
autor: cuasare
agente: claude-code
criado: 2026-11-27
atualizado: 2026-11-27
status: rascunho
confianca: alta
fontes: [2006-ibge-sidra-motivos-nao-obtencao-financiamento, 2006-ibge-sidra-3622-motivos-perfil-fao]
tags: [censo-agro, dados]
---

# `censo-agro-2006-outro-motivo.csv`

- **Origem:** IBGE/SIDRA, tabelas 828, 1119, 1887 e 3622 do Censo Agro 2006, pela API de agregados. A coluna `url_consulta` traz a consulta de cada linha.
- **Extração:** 2026-11-27, com `python -I scripts/censo-agro-2006-outro-motivo.py`.
- **Tratamento:** `precisava = sem_financiamento - nao_precisou`; percentuais de "outro motivo" sobre `precisava` e sobre `sem_financiamento`. Valores `-`, `X` ou `...` da API viram zero (afeta só recortes pequenos).
- **Cuidado:** "precisava" é rótulo nosso para quem não respondeu "não precisou". Há linhas repetidas entre tabelas (mesmo recorte em fontes diferentes); filtre por `tabela`.
