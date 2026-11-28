---
titulo: BCB — SICOR / Matriz de Dados do Crédito Rural (MT, 2020–out/2026)
tipo: fonte
autor: fahgundin
agente: claude-code
criado: 2026-11-27
atualizado: 2026-11-27
status: revisao
confianca: alta
fontes: []
tags: [bcb, sicor, pronaf, pronamp, credito-rural, mato-grosso]
---

## Referência
Banco Central do Brasil. *Matriz de Dados do Crédito Rural (SICOR)*, API Olinda, endpoint `ProgramaSubprogramaRegiaoUF`, filtro `nomeUF eq 'MT'`, anos de emissão de 2020 a 2026 (2026 até outubro). URL base: `https://olinda.bcb.gov.br/olinda/servico/SICOR/versao/v2/odata/`. Acesso em 27/11/2026 via `scripts/coletar_dados_mt.py`.

## Resumo
São os contratos de crédito rural registrados no SICOR. Trazem quantidade e valor por finalidade (custeio, investimento, comercialização, industrialização), programa e subprograma, mês e ano. Esta é a base **mais atual** de acesso efetivo ao crédito.

## Dados-chave (MT)
- O total de contratos caiu de **54,1 mil (2021) para 36,2 mil (2025)**, uma queda de 33%. O valor subiu de R$ 34,1 bi para R$ 38,3 bi, ou seja, **menos contratos e maiores**.
- O Pronaf responde por cerca de **38% a 41% dos contratos, mas só 4% a 5% do valor**. Operações sem programa ficam com cerca de 82% do valor.
- **Os contratos de Pronaf caíram 36%**, de 21,2 mil (2021) para 13,6 mil (2025). O Pronaf Custeio caiu de 14,1 mil (2022) para 7,3 mil (2025), quase metade.
- Em 2026, até outubro, houve uma retomada com 16,4 mil contratos Pronaf. Ela é puxada pela linha **Reforma Agrária (MCR 10-3)**: 7.092 contratos, contra 361 em 2025.
- Linhas de inclusão quase sem uso:
  - **Pronaf Mulher: 40 contratos em 2025**;
  - Microcrédito Grupo B: 739, começando a aparecer só em 2025;
  - Agroindústria: menos de 10 por ano;
  - Agroecologia: menos de 5 por ano.

## Barreiras relacionadas
`documentacao`, `desenho-produto`, `discriminacao`, `aversao-risco-banco`

## Limitações
- Mede **contratos**, não produtores: uma pessoa pode ter vários.
- O ano de 2026 é parcial (jan–out) e o calendário do Plano Safra vai de julho a junho.
- Os nomes de programa vêm truncados pela API; a categoria "Outros programas" junta Inovagro, Moderfrota, ABC+, PCA etc.
- **LACUNA:** falta baixar o endpoint por município e produto (`CusteioMunicipioProduto` e `InvestMunicipioProduto`) para cruzar com o Censo por município.
