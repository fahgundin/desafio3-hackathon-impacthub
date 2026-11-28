---
titulo: Regulamentação estadual que condiciona o acesso ao crédito rural da agricultura familiar em Goiás
tipo: analise
autor: fahgundin
agente: claude-code (subagente)
criado: 2026-11-28
atualizado: 2026-11-28
status: rascunho
confianca: media
fontes: [2026-go-legislacao-agricultura-familiar, 2026-go-seapa-emater-credito-titulacao, 2026-bcb-sicor-microdados-pronaf-ufs, 2026-mda-transparencia-caf-planilhas, 2017-ibge-censo-agropecuario, 2025-cpi-onde-estamos-car-relatorio-estados]
tags: [goias, regulacao, garantias, regularizacao-fundiaria, assistencia-tecnica, custo-juros, documentacao]
---

## Pergunta
Quais normas e instrumentos **estaduais** de Goiás abrem ou travam o acesso do agricultor familiar ao crédito rural?

## Método
Buscas na web em 28/11/2026 (cerca de 8), com prioridade para o portal da Casa Civil e os sites da Seapa, Emater, Semad e Agrodefesa. Uma página foi lida na íntegra (linha de crédito da Emater/GoiásFomento). O resto vem de resumos de busca. Cruzamento com os dados de Pronaf (SICOR) e CAF (MDA) já no repo.

## Achados

| Etapa / exigência | Órgão | Norma | Onde trava ou ajuda |
|---|---|---|---|
| Título da terra | Seapa (Regulariza Campo) | Lei 24.229/2026; Lei 18.826/2015 e Decreto 8.576/2016 (base citada) | Ajuda: titulação gratuita de terras estaduais. Escala pequena (500º título; 70 títulos previstos em nov/2025) [2026-go-seapa-emater-credito-titulacao] |
| CAR e PRA | Semad (Sigcar, sistema próprio desde 2025) | Lei 21.231/2022; Decreto 10.470/2024; IN 12/2025 e 23/2025 | Trava possível: migração do Sicar para o Sigcar em 2025. % validado desconhecido [2026-go-legislacao-agricultura-familiar] |
| CAF e projeto técnico | Emater-GO (autarquia da Seapa) | Decreto 10.403/2024 | Ajuda: emite CAF e faz projeto; atua como correspondente bancário |
| Política de AF | Seapa | Lei 19.998/2018 (alt. Lei 21.656/2022) | Ajuda: prevê fundo de aval, compras e desoneração de ICMS |
| Garantia | Estado (Fundo de Aval) | Lei 17.893/2012 | **sim_inativo** para a AF: existe em lei, sem operação comprovada para a AF |
| Crédito estadual subsidiado | GoiásFomento + Emater | Chamada Produtor Empreendedor (sem norma identificada) | Ajuda no custo (0% a 0,5%, até R$ 50 mil), mas **exige comprovante de propriedade** e pode exigir garantia real ou avalista |
| Agroindústria | Agrodefesa (SIE com equivalência SISBI) | Lei 22.933/2024 (SUSAF/GO); Lei 20.361/2018 (artesanais) | Ajuda: caminho de venda formal e comprovação de renda |
| Nota fiscal | Secretaria da Economia | NFA-e; app Nota Fiscal Fácil | Ajuda: emissão gratuita pelo celular; a NFA-web exige certificado digital |
| Compras públicas | Seapa | Lei 19.767/2017 | Ajuda: mercado garantido, possível lastro de renda |
| Licenciamento | Semad | Lei 20.694/2019; Decreto 9.710/2020 | **LACUNA:** não se achou dispensa específica para a AF |

## Cruzamentos
- Pronaf 2025: **16.511 contratos** e R$ 1,29 bi (+8,3% em contratos sobre 2024) [2026-bcb-sicor-microdados-pronaf-ufs].
- CAF ativos em out/2026: 42.997, ou **44,9%** dos 95.684 estabelecimentos familiares do Censo 2017 [2026-mda-transparencia-caf-planilhas, 2017-ibge-censo-agropecuario].
- **ESTIMATIVA:** 16.511 contratos ÷ 95.684 estabelecimentos = 17,3% (contrato não é produtor, e os anos diferem).
- O relatório da CPI no repo não traz Goiás [2025-cpi-onde-estamos-car-relatorio-estados].
> Interpretação: menos da metade dos estabelecimentos familiares tem CAF. Esse é o primeiro filtro, antes de qualquer norma estadual. Goiás tem o desenho mais completo do Centro-Oeste (fundo de aval, linha subsidiada, SUSAF, compras), mas os instrumentos voltados a quem não tem título continuam fracos.

## Implicações para a solução
1. **Busca ativa de CAF** com a Emater: o maior gargalo mensurável (55% sem CAF).
2. **Ativar o Fundo de Aval (Lei 17.893/2012) para a AF**, ligado à linha GoiásFomento, para substituir o avalista e a garantia real.
3. Rever a exigência de **comprovante de propriedade** na linha estadual: aceitar posse em regularização no Regulariza Campo ou CCU.
4. Acompanhar a transição para o Sigcar, para que a migração não bloqueie o CAR exigido pelo banco.

## Limitações
- Textos legais não lidos; confiança média.
- **LACUNA:** volume da linha GoiásFomento, operação do Fundo de Aval, % de CAR validado, lei de ATER e licenciamento simplificado para a AF.
