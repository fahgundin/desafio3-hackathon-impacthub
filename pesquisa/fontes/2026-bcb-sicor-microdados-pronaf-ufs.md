---
titulo: BCB — microdados do SICOR (operações básicas por estado), Pronaf por UF 2020–out/2026
tipo: fonte
autor: fahgundin
agente: claude-code
criado: 2026-11-27
atualizado: 2026-11-27
status: revisao
confianca: alta
fontes: []
tags: [bcb, sicor, pronaf, ufs, microdados]
---

## Referência
Banco Central do Brasil. *Dados brutos do SICOR*, arquivos `SICOR_OPERACAO_BASICA_ESTADO_<ano>.gz` de 2020 a 2026, em https://www.bcb.gov.br/htms/sicor/DadosBrutos/. Arquivos com data de 25/11/2026, acessados em 27/11/2026. Foram usados porque a API Olinda devolvia HTTP 500 nessa data.

## Resumo
Há uma linha por operação de crédito rural, com contrato (`REF_BACEN`), data de emissão, UF, programa, subprograma e valor da parcela (`VL_PARC_CREDITO`). O script `scripts/comparar_ufs_pronaf.py --microdados <pasta>` filtra o Pronaf (`CD_PROGRAMA` 0001) e agrega por UF, mês e subprograma em `pesquisa/dados/bcb/sicor_ufs_pronaf.csv` e `sicor_ufs_pronaf_anual.csv`. Os arquivos .gz, com cerca de 420 MB, não são versionados.

## Dados-chave
- Contratos Pronaf no Brasil: 1,22 mi (2021) → 1,45 mi (2025), **+18,9%**.
- Em MT: 19,8 mil → 13,0 mil, **−34,2%**, a maior queda entre as 27 UFs.

## Barreiras relacionadas
`documentacao`, `desenho-produto`, `aversao-risco-banco`

## Limitações
- A contagem por `REF_BACEN` distinto difere um pouco do agregado da API Olinda: para MT em 2021 são 19.772 nos microdados e 21.218 na API [2026-bcb-sicor-mt]. A direção e a ordem de grandeza coincidem.
- O ano de 2026 vai só até outubro.
