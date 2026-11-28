---
titulo: A queda do Pronaf em MT é específica? Teste da hipótese DAP→CAF contra as outras UFs
tipo: analise
autor: fahgundin
agente: claude-code
criado: 2026-11-27
atualizado: 2026-11-27
status: revisao
confianca: media
fontes: [2026-bcb-sicor-microdados-pronaf-ufs, 2026-bcb-sicor-mt, 2026-mda-transparencia-caf-planilhas, 2026-mda-relatorio-gestao-2025, 2022-cna-fim-emissao-dap, 2023-cna-pane-caf, 2025-cmn-voto-35-fim-dap, 2025-mf-suspensao-plano-safra-equalizacao, 2017-ibge-censo-agropecuario, 2020-cmn-resolucao-4883-condicoes-basicas-credito-rural, 2026-bcb-mcr-2-9-impedimentos-atualizacao-756]
tags: [pronaf, caf, dap, documentacao, mato-grosso, sicor, ufs]
---

## Pergunta
Os contratos do Pronaf em MT caíram cerca de 35% entre 2021 e 2025 (`panorama-credito-rural-mt.md`). A queda é **específica de MT**? E ela é compatível com a hipótese de que a transição DAP→CAF, somada a uma cobertura documental baixa no estado, tirou agricultores do Pronaf?

## Método
1. **Pronaf por UF**: microdados do SICOR de 2020 a out/2026, programa 0001, contando contratos (`REF_BACEN`) por UF, mês e subprograma [2026-bcb-sicor-microdados-pronaf-ufs]. Comando: `python3 scripts/comparar_ufs_pronaf.py --microdados <pasta>`. Saídas: `pesquisa/dados/bcb/sicor_ufs_pronaf.csv` e `sicor_ufs_pronaf_anual.csv`. A API Olinda estava fora do ar (HTTP 500) em 27/11/2026.
2. **CAF/DAP por UF**: 21 relatórios mensais do MDA, de fev/2025 a out/2026, lidos do bloco "RESUMO - UF" (`--caf`). Saída: `pesquisa/dados/mda/caf_dap_ativos_por_uf.csv` [2026-mda-transparencia-caf-planilhas].
3. **Cobertura documental** = (CAF PF + DAP PF válidas) ÷ estabelecimentos AF do Censo 2017 (`--cobertura`). Saída: `pesquisa/dados/mda/cobertura_caf_por_uf.csv`.
   > Limitação: o CAF conta unidades familiares, e o Censo conta estabelecimentos. Pescadores e extrativistas sem estabelecimento entram no CAF, por isso há UFs acima de 100%. É um indicador **relativo** entre UFs.
4. Correlação de Spearman, entre 26 UFs (sem o DF), da cobertura em fev/2025 com a variação dos contratos.

## Achados

### 1. A queda é específica de MT: o pior resultado do país
| | Contratos 2021 | Contratos 2025 | Var. 21→25 | Custeio 2022 → 2025 |
|---|---|---|---|---|
| **MT** | 19.772 | 13.008 | **−34,2%** (pior UF) | **−48,3%** (2ª pior, depois do AP) |
| Brasil | 1.217.394 | 1.446.924 | +18,9% | −11,9% |
| Centro-Oeste sem MT | 20.296 | 26.671 | +31,4% | −21,8% |
| Norte | 46.734 | 89.864 | +92,3% | −25,5% |
| Sul | 394.237 | 391.538 | −0,7% | −13,4% |

- Só quatro UFs tiveram queda nos contratos totais: **MT (−34%)**, RO (−8%), PR (−6%) e RS (−2%). As outras 23 cresceram [2026-bcb-sicor-microdados-pronaf-ufs].
- O valor nominal do Pronaf em MT caiu 18%. Na maioria das UFs, subiu de 26% a 200%.
- **O Pronaf Custeio caiu em quase todo o país** (Brasil −12%). Isso indica que parte da queda de MT tem **causa nacional**. Mesmo assim, MT caiu quatro vezes mais que a média.

### 2. Timing: MT se descola do Brasil a partir do 2º semestre de 2023
Índice de contratos por semestre (2021-S2 = 100):

| | 2022-S2 | 2023-S1 | 2023-S2 | 2024-S1 | 2024-S2 | 2025-S1 | 2025-S2 | 2026-S1 |
|---|---|---|---|---|---|---|---|---|
| Brasil | 105 | 74 | 108 | 96 | 104 | 88 | 118 | 106 |
| **MT** | 100 | 56 | **83** | 59 | **61** | **44** | 59 | 67 |
| Centro-Oeste sem MT | 98 | 74 | 103 | 83 | 100 | 77 | 148 | 119 |

- Até 2022-S2, MT acompanha o Brasil. **A divergência começa em 2023-S2**, quase um ano depois do fim da emissão de DAP (31/10/2022) e no ano da falha do sistema do CAF [2022-cna-fim-emissao-dap, 2023-cna-pane-caf]. Ela se aprofunda em 2024 e chega ao **mínimo em 2025-S1**, quando vencem as últimas DAPs (jun/2025) [2025-cmn-voto-35-fim-dap].
- Há uma recuperação parcial em 2026, puxada pela linha Reforma Agrária (ver `panorama-credito-rural-mt.md`, seção 8).
  > Interpretação: o desenho temporal é **compatível** com DAPs vencendo sem que o agricultor migre para o CAF. Mas ele não identifica a causa sozinho.

### 3. MT tinha uma das menores coberturas documentais quando a DAP acabou
- Em **fev/2025**, a cobertura de MT era de **34%**: 28.020 documentos válidos (21.067 CAF + 6.953 DAP) para 81.635 estabelecimentos familiares. É a **5ª menor do país**. Abaixo ficam só SP (22%), RJ (24%), GO (27%) e MS (31%). A média do Brasil era 77%.
- **MT mês a mês:** o CAF dobrou de abr para mai/2025, de 22.438 para 45.409. O mesmo salto aconteceu em todo o Norte e Centro-Oeste: MS +103%, PA +85%, AC +65%, TO +55%, GO +52%. No Nordeste e no Sul, a alta foi de 5% a 14%.
  > Interpretação: é provável que tenha havido uma **migração em lote** de cadastros, talvez de assentados ou DAPs, logo depois do CAF 3.0 de mar/2025 [2026-mda-relatorio-gestao-2025]. **A confirmar com o MDA.**
- Depois disso, o CAF de MT ficou parado entre 45 mil e 49 mil até out/2026, com cobertura de 58%. **ESTIMATIVA:** cerca de 34 mil estabelecimentos familiares de MT seguem sem CAF.

### 4. Entre as UFs, a cobertura explica pouco
- A correlação de Spearman entre a cobertura em fev/2025 e a variação dos contratos é **fraca e positiva** (menos cobertura, mais queda):
  - **0,20** para os contratos de 2021 a 2025;
  - 0,23 para o custeio de 2022 a 2025;
  - 0,34 sem a linha Reforma Agrária;
  - **0,45** sem as 6 UFs do Norte com crescimento extremo (n = 20).
- **Contraexemplos:** SP, RJ e GO tinham cobertura **menor** que MT e não caíram. A variação foi de +9%, +0% e +10%. MS, com 31% de cobertura, cresceu 94%.

## Cruzamentos
- **Hipótese DAP→CAF × dados:**
  - O timing e a baixa cobertura de MT apontam a favor.
  - A comparação entre UFs aponta contra a ideia de que a documentação **sozinha** explica. Outras UFs com cobertura baixa não perderam contratos.
- **Hipótese nacional (Selic e orçamento):** a suspensão das linhas equalizadas em 21/02/2025 **poupou o Pronaf Custeio** [2025-mf-suspensao-plano-safra-equalizacao]. O Brasil também cresceu de 2021 a 2025, então essa hipótese não explica a especificidade de MT. Ela pode explicar parte da queda geral do custeio em 2025–2026.
- **Hipótese "fronteira amazônica"** (não testada): as duas UFs com queda de contratos fora do Sul são **MT e RO**, ambas com bioma Amazônia e pecuária. As regras do MCR para o bioma Amazônia (documentação e CAR, Res. CMN 4.883/2020) e os impedimentos socioambientais (MCR 2-9) [2020-cmn-resolucao-4883-condicoes-basicas-credito-rural, 2026-bcb-mcr-2-9-impedimentos-atualizacao-756] podem pesar mais aí. **É uma hipótese concorrente que merece teste**, por exemplo comparando os municípios de MT no bioma Amazônia com os do Cerrado, com os dados municipais da outra frente.
- **Seca de 2023–2024:** não há fonte no repositório. **LACUNA.**

## Veredito
**Inconclusivo, com indícios a favor de um papel parcial.**
- A queda do Pronaf em MT é **real e específica do estado**: é a pior UF do país, enquanto o Brasil cresceu 19%.
- Ela começa no período pós-DAP e se aprofunda até o vencimento final da DAP.
- MT tinha uma das menores coberturas documentais.
- Porém, outras UFs com cobertura igualmente baixa não caíram, e a correlação entre UFs é fraca. A transição DAP→CAF é **uma causa plausível, mas não suficiente**. Um fator específico de MT (ou da fronteira amazônica) também deve estar atuando.

## Implicações para a solução
1. Em MT, **cerca de 34 mil estabelecimentos familiares ainda estão sem CAF** (ESTIMATIVA). Um mutirão de CAF, com Empaer, sindicatos e a ferramenta da solução, tem público grande e mensurável.
2. Antes de desenhar a solução só em torno do CAF, vale testar a **hipótese amazônica**: se o bloqueio for o CAR ou o MCR 2-9, o produto precisa tratar da regularização ambiental, e não só do cadastro.

## Limitações
- Não há série de DAP e CAF por UF **antes de fev/2025** nos dados abertos encontrados. Por isso não dá para medir a cobertura em 2021–2023, quando a queda começou.
- Contratos não são produtores.
- Os microdados diferem cerca de 7% dos agregados da API.
- A análise entre UFs tem só 26 observações, com heterogeneidade grande, como o crescimento muito forte do Norte via outras linhas.
