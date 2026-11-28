---
titulo: Regulamentação estadual que condiciona o crédito da agricultura familiar na Bahia
tipo: analise
autor: fahgundin
agente: claude-code (subagente)
criado: 2026-11-28
atualizado: 2026-11-28
status: rascunho
confianca: baixa
fontes: [2026-ba-legislacao-agricultura-familiar, 2026-bcb-sicor-microdados-pronaf-ufs, 2026-mda-transparencia-caf-planilhas, 2025-cpi-onde-estamos-car-relatorio-estados, 2026-cmn-resolucao-5503-impedimentos-socioambientais, 2024-pr-lei-22136-fundo-de-aval-rural, 2025-interpi-pi-titulacao-terras]
tags: [bahia, regulacao, regularizacao-fundiaria, car, ater, endividamento, custo-juros]
---

## Pergunta
Quais normas e instrumentos **estaduais** da Bahia abrem ou travam o acesso do agricultor familiar ao crédito rural?

## Método
Busca na web em 28/11/2026 (cerca de 7 buscas), com prioridade para os sites ba.gov.br (SDR, INEMA, ADAB) e para os portais de legislação. **Nenhuma norma foi lida na íntegra.** Os dados vêm dos resumos de busca compilados em [2026-ba-legislacao-agricultura-familiar]. O cruzamento usa os CSVs do SICOR e do CAF já presentes no repositório. O modelo seguido é `regulamentacao-estadual-mt.md`.

## Achados

| Etapa / exigência | Órgão | Norma | Onde trava ou ajuda |
|---|---|---|---|
| Título da terra (terras devolutas estaduais) | CDA / SDR | Lei 12.910/2013 (comunidades tradicionais); decreto de 2019 sobre terras devolutas em 67 municípios (número a confirmar) | Ajuda, mas em entregas pontuais de 69 a 354 títulos por evento. A própria notícia diz que o número é pequeno frente à demanda |
| CAR + CEFIR | INEMA (SEIA) | Decreto 15.180/2014; Lei 11.478/2009 e Decreto 12.071/2010 (PARA) | Trava: o imóvel precisa estar no CAR e no CEFIR, e o processo só se conclui após a aprovação do CEFIR. O % validado é **LACUNA** |
| Projeto técnico e ATER | Bahiater (SDR), por chamadas públicas a entidades | Lei 12.372/2011 (PEATER e PROATER) | Ajuda no papel: a Bahia foi o 1º estado com lei de ATER. A cobertura depende de contratos com entidades. Não se sabe se há meta de projetos Pronaf (**LACUNA**) |
| Política de AF | SDR | Lei 14.564/2023 (Peapo, agroecologia) | Não foi encontrada lei geral de AF (**LACUNA**) |
| Garantia | — | — | **LACUNA:** não foi encontrado fundo de aval estadual para a AF |
| Juros e dívidas | FUNDESE / Desenbahia | Lei 11.611/2009 (Tesouro assume até 1% do saldo do Pronaf A e B); Lei 7.599/2000 (bônus para contratos de 2011 a 2015); Lei 14.639/2023 (compra de créditos e remissão de dívidas do Pronaf e do Credirural) | O desenho é antigo. Em 2023 o estado usou o fundo para **limpar dívidas**, o que pode tirar mutuários da inadimplência |
| Agroindústria | ADAB | Decreto 22.935/2024 (SUSAF-BA); Portaria ADAB 076/2024 (Selo Arte); equivalência SISBI desde 2010 | Ajuda a formalizar a venda e a renda comprovada |
| Nota fiscal | Sefaz-BA | NFA-e e app gratuito Nota Fiscal Fácil | Ajuda a comprovar renda |
| Compras públicas | SDR/CDS, Bahia Sem Fome | Lei 14.635/2023; PAA executado pelo estado | Mercado garantido, que pode lastrear o crédito |
| Licenciamento | INEMA | Decreto 15.682/2014 (dispensa agrossilvipastoril); Decreto 16.963/2016 | A dispensa foi contestada por MPF e Ibama, e a situação atual é **LACUNA** |

## Cruzamentos
- Em 2025, a Bahia teve 200.410 contratos Pronaf, somando R$ 3,83 bi. O valor cresceu 216% sobre 2020 (R$ 1,21 bi) [2026-bcb-sicor-microdados-pronaf-ufs].
- Foram 33,8 contratos por 100 estabelecimentos da AF de 2017 (593.411). É a menor razão entre os 4 estados deste lote: PE 41,1, AL 42,8, SE 41,6 [2026-bcb-sicor-microdados-pronaf-ufs, 2026-mda-transparencia-caf-planilhas].
- A Bahia tem 750.052 CAF ativos (out/2026), contra 593.411 estabelecimentos da AF em 2017 [2026-mda-transparencia-caf-planilhas]. O CAF conta unidades familiares, não estabelecimentos, então a razão não mede cobertura direta.
- O relatório da CPI não traz dado de CAR validado para a Bahia [2025-cpi-onde-estamos-car-relatorio-estados].
> Interpretação: com muitos CAF e poucos contratos por estabelecimento, o gargalo baiano parece estar menos no cadastro da AF e mais nas etapas seguintes: terra, CEFIR e projeto. A Res. CMN 5.503 [2026-cmn-resolucao-5503-impedimentos-socioambientais] tende a pesar onde o CEFIR não foi aprovado.

## Implicações para a solução
1. **Navegador CAF → CAR/CEFIR → título → projeto**, com a regra específica da Bahia (dupla inscrição CAR + CEFIR).
2. **Mutirão de CEFIR para imóveis de até 4 módulos fiscais**, aproveitando a janela até 2028 da Res. 5.503.
3. **Fundo de aval baiano:** a Bahia não tem. O modelo do FUNDESE (já usado para subvenção e remissão) poderia virar aval, com a lição do PR [2024-pr-lei-22136-fundo-de-aval-rural].
4. **Titulação em escala** no modelo do Interpi [2025-interpi-pi-titulacao-terras], em vez de entregas pontuais.

## Limitações
- Nenhuma norma foi lida na íntegra, por isso a confiança é baixa.
- **LACUNA:** total de títulos por ano, % de CEFIR aprovado e vigência das Leis 11.611 e 7.599.
- **LACUNA:** se a Bahiater tem meta de projetos de crédito.
