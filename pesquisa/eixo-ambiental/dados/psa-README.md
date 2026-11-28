# Dados de PSA e subsídios ambientais (frente B)

Arquivos desta pasta com prefixo `psa-`, feitos para `analises/psa-e-subsidios-ambientais.md`.

## Origem e data de extração

- Data de extração e de acesso às fontes: 2026-11-27 (revisão em 2026-11-28).
- Origem: fichas de fonte em `pesquisa/fontes/` (a coluna `fontes` de cada linha traz os ids). Não há coleta automática nem API; os números foram transcritos das fontes lidas.
- Muitos valores vêm de comunicação de quem opera o programa; ver a confiança de cada ficha.

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| `psa-programas-comparativo.csv` | Uma linha por programa ou instrumento (14): esfera, quem recebe, valor, exigência de regularização, beneficiários, fonte do recurso, dificuldades, data do dado e fontes. Valores entre aspas, separador vírgula, UTF-8 |
| `psa-valores-e-estimativas.csv` | Cálculos do agente (colunas `tipo`, `formula_ou_origem`, `fonte`). Tudo o que é `estimativa` tem a conta explícita |

## Tratamento

- Nenhum dado foi alterado; campos que não foram encontrados estão como "Não achado" ou "Não informado" (equivalem a **LACUNA** na análise).
- As estimativas são divisões simples de totais acumulados por número de beneficiários. Elas escondem diferenças de tempo de entrada e de tipo de gasto (insumos, ATER). Para "mais de X" (por exemplo, "mais de 90 mil ha"), o resultado é piso ou teto, como indicado na unidade.
- Divergências entre fontes foram mantidas e comentadas na análise e nas fichas (por exemplo, balanços do Floresta+ e estimativas de efeito do Bolsa Verde).
