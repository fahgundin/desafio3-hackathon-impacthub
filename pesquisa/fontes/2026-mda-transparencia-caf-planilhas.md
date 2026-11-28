---
titulo: "MDA - Portal de transparencia do CAF (planilhas mensais agregadas)"
tipo: fonte
autor: cuasare
agente: claude-code
criado: 2026-11-27
atualizado: 2026-11-27
status: rascunho
confianca: alta
fontes: []
tags: [caf, dap, dados]
---

## Referência

MDA, Departamento de Cadastro Nacional da Agricultura Familiar. Planilhas mensais "Relatório Mensal" do CAF. Usadas: extrações de 09/04/2025, 01/08/2025, 06/01/2026 e 01/10/2026.

- Link: <https://www.gov.br/mda/pt-br/acesso-a-informacao/acoes-e-programas/programas-projetos-acoes-obras-e-atividades/cadastro-nacional-da-agricultura-familiar/transparencia>
- Data de acesso: 2026-11-27

## Resumo

Dados agregados por município e UF sobre cadastros no CAF. Arquivos usados: `20250409RelatrioMensal.xlsx`, `20250801RelatrioMensal.xlsx`, `copy3_of_20260106RelatrioMensal.xlsx` e `transparencia/2026/setembro2026.xlsx` (mesmo diretório-base da página).

## Dados-chave

- CAF de pessoa física, total Brasil: 2.438.832 (09/04/2025, aba "QTD CAF PF PJ"); 3.175.118 (01/08/2025); 3.805.849 (06/01/2026); 4.023.550 (01/10/2026), nas três últimas pela aba "GERAL", resumo "BRASIL".
- DAP de pessoa física em 09/04/2025: 576.025 (aba "QTD DAP PF PJ").
- 01/10/2026, aba "GERAL": 3.926.816 em área rural, 38.795 periurbana, 57.939 urbana (soma dos municípios).
- 01/10/2026, aba "CARACTERIZACAO" (soma dos municípios, feita por nós): 440.919 assentados do PNRA; 94.155 quilombolas; 48.660 indígenas; 85.414 outros povos tradicionais; total 4.023.605.
- 01/10/2026, aba "GENERO E JOVENS" (soma dos municípios): 3.605.705 mulheres e 3.591.485 homens listados.
- Aba "ENTIDADE EMISSORA" (soma por entidade): CAF inativos 117.422 (06/01/2026) e 471.430 (01/10/2026); ativos 4.023.700 em 01/10/2026.

## Barreiras relacionadas

documentacao

## Limitações

Somas por município e por entidade foram calculadas pelo agente; há pequenas diferenças entre abas (4.023.550, 4.023.605, 4.023.700). A aba "GERAL" não traz a palavra "ativo" no cabeçalho; inferimos que são ativos pela proximidade com a coluna ATIVO da aba de entidades. As planilhas não explicam o motivo das inativações. A unidade é o cadastro da unidade familiar (UFPA), não o estabelecimento do Censo. Os arquivos não foram versionados no repositório.
