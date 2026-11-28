---
titulo: Regulamentação estadual que condiciona o acesso ao crédito rural da agricultura familiar em São Paulo
tipo: analise
autor: fahgundin
agente: claude-code (subagente)
criado: 2026-11-28
atualizado: 2026-11-28
status: rascunho
confianca: media
fontes: [2026-sp-legislacao-agricultura-familiar, 2026-imprensa-sp-feap-credito-subvencoes, 2025-cpi-onde-estamos-sumario-executivo, 2026-bcb-sicor-microdados-pronaf-ufs, 2026-mda-transparencia-caf-planilhas, 2017-ibge-censo-agropecuario, 2026-cmn-resolucao-5503-impedimentos-socioambientais]
tags: [sao-paulo, regulacao, feap, itesp, cati, car, garantias, regularizacao-fundiaria]
---

## Pergunta
Quais normas e instrumentos **estaduais** de SP abrem ou travam o acesso do agricultor familiar ao crédito rural, e qual órgão controla cada um?

## Método
Buscas na web em 28/11/2026 (Alesp, SAA-SP, Sefaz-SP, imprensa). Só as matérias do FEAP e o relatório da CPI foram lidos na página; as normas vêm de resumos de busca (ver limitações). Cruzamento com SICOR, CAF e Censo 2017 já presentes no repositório. Modelo: `regulamentacao-estadual-mt.md`.

## Achados

| Etapa / exigência | Órgão | Norma | Onde trava ou ajuda |
|---|---|---|---|
| Título da terra (assentados e terras devolutas) | Fundação Itesp | Lei 17.517/2022 + Dec. 66.986/2022; Lei 17.557/2022 + Dec. 70.207/2025 [2026-sp-legislacao-agricultura-familiar] | **Ajuda:** permite título de domínio a assentados com concessão de 10 anos. A escala ainda é pequena: 684 títulos no Pontal em 2023 e meta de cerca de 7,5 mil famílias |
| CAR validado | SAA-SP (SICAR-SP) | Lei 15.684/2015; Dec. 64.842/2020; análise dinamizada | **Ajuda:** retificação automática e aceite posterior para imóveis de até 4 módulos fiscais. 42% da base validada, 185 mil cadastros [2025-cpi-onde-estamos-sumario-executivo] |
| PRA | SAA-SP | Lei 15.684/2015 | 730 termos de compromisso, ainda pouco perto da base [2025-cpi-onde-estamos-sumario-executivo] |
| Elegibilidade ao crédito estadual | SAA/FEAP; Itesp e Casas da Agricultura (CATI) | Declaração de Aptidão ao FEAP (DAF) | Um documento estadual a mais além do CAF. O Itesp foi autorizado a emitir para quilombolas e assentados |
| Crédito estadual subsidiado | FEAP ("Banco do Agronegócio Familiar") | Lei 7.964/1992; Dec. 69.596/2025 | **Ajuda:** R$ 119 mi em 1.127 operações em 2025. O FEAP Mulher dá até R$ 30 mil por beneficiária [2026-imprensa-sp-feap-credito-subvencoes] |
| Garantia/aval | FEAP | Lei 7.964/1992, §4º (aval) | **Trava:** a lei permite aval, mas não foi achado programa ativo. Um projeto de 2025 diz que a falta de fundo de aval é "a principal dificuldade" do pequeno |
| Seguro | SAA-SP | Subvenção ao prêmio | Até R$ 100 mi em 2026 |
| Agroindústria | CDA/SAA (SISP) | Lei 17.453/2021 (SISP Artesanal); Lei 18.154/2025 (SISP/POV) | **Ajuda:** registro simplificado. O SISBI só cobre parte das categorias (carnes e pescado; lácteos e mel pendentes em 2022) |
| Nota fiscal | Sefaz-SP | Ajuste Sinief 10/2022; Portaria SRE 81/2025 | **Trava:** fim do talão modelo 4. O app NFF exige inscrição estadual ativa e **CNPJ Rural** |
| Compras públicas | Itesp/SAA (PPAIS) | Lei 14.591/2011 | **Ajuda:** até R$ 104 mil/ano por produtor. Compras de R$ 53,8 mi em 2025. Contrato de venda é potencial lastro de crédito |

## Cruzamentos
- Pronaf em SP: 13.235 contratos em 2020 e 13.927 em 2025 (+5%), contra +89% no ES [2026-bcb-sicor-microdados-pronaf-ufs].
- Cobertura de CAF: 37.294 CAF ativos (out/2026) para 122.555 estabelecimentos da agricultura familiar no Censo 2017, ou seja, **30%**, a menor do Sudeste ao lado do RJ [2026-mda-transparencia-caf-planilhas, 2017-ibge-censo-agropecuario].
- Em 2025 houve 0,11 contrato Pronaf por estabelecimento da agricultura familiar, contra 0,37 no ES e 0,30 em MG.
- O CAR validado de SP (42%) está à frente da maioria das UFs. Para a Res. CMN 5.503/2026, o CAR é o requisito menos crítico em SP [2026-cmn-resolucao-5503-impedimentos-socioambientais].
  > Interpretação: em SP o gargalo não é ambiental. É o **enquadramento** (CAF baixo, CNPJ Rural para a nota) e a **garantia**. O estado prefere crédito próprio (FEAP) ao Pronaf, e o FEAP atende poucos: cerca de 1,1 mil operações por ano.

## Implicações para a solução
1. **Ativar o aval do FEAP** já previsto na Lei 7.964/1992, sem precisar de lei nova, com regra de acionamento simples (ver o caso PR em `boas-praticas-estaduais-credito-af.md`).
2. **Mutirão de CAF e DAF** nas Casas da Agricultura e no Itesp, porque a cobertura de 30% é o maior gargalo mensurável.
3. **Contrato do PPAIS como garantia** (cessão de recebíveis) para custeio Pronaf.
4. Assistente para obter inscrição estadual e CNPJ Rural antes da venda formal.

## Limitações
- As normas não foram lidas na íntegra. Os números de decretos (PPAIS 2022, SISP/POV 2026) precisam de conferência.
- **LACUNA:** não foram encontrados lei estadual de ATER (CATI), lei-quadro estadual de agricultura familiar e licenciamento ambiental simplificado para a agricultura familiar.
- **LACUNA:** não se confirmou se a exigência de "CAR em andamento" para o FEAP vale de fato (só resumo de busca).
