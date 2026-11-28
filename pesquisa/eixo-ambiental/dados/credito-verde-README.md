# Dados do crédito verde rural (eixo ambiental, frente A)

## Origem

Banco Central do Brasil, Matriz de Dados do Crédito Rural (MDCR/SICOR), API OData Olinda, endpoint `ProgramaSubprogramaRegiaoUF`, nacional (todas as UFs), anos de emissão de 2022 a 2026. Ficha da fonte: [2026-bcb-sicor-mdcr-brasil-uf](../../fontes/2026-bcb-sicor-mdcr-brasil-uf.md) (mesmo método, outra agregação).

- URL base: `https://olinda.bcb.gov.br/olinda/servico/SICOR/versao/v2/odata/`
- **Data de extração: 2026-11-27.**
- Script: `scripts/credito-verde-sicor.py` (somente leitura da API, User-Agent genérico de pesquisa; a API devolve HTTP 500 de forma intermitente e o script repete o pedido).

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| `credito-verde-sicor-programa-safra.csv` | Contratos e valor (R$ nominais) por safra, programa e subprograma, somando custeio, investimento, comercialização e industrialização. |
| `credito-verde-sicor-resumo-safra.csv` | Por safra: total do crédito rural, Pronaf, linhas do Pronaf com foco ambiental, RenovAgro (e ABC+ em 2022/23) e Pronamp, com participação no total e no Pronaf. |

## Tratamento aplicado

- **Safra** = julho a junho (mês >= 7 pertence à safra AAAA/AAAA+1).
- Contratos = soma das colunas `Qtd*`; valor = soma das colunas `Vl*` (todas as finalidades).
- **Grupos do resumo** (regra por código, no script):
  - `pronaf_total`: programa 0001. `pronaf_custeio`: subprograma 1. `pronaf_mais_alimentos`: 2. `pronaf_microcredito_grupo_b`: 56.
  - `pronaf_bioeconomia`: subprogramas 52 e 110550 (Pronaf ABC+ Bioeconomia Silvicultura, encerrado). `pronaf_semiarido`: 5. `pronaf_floresta` (sistemas agroflorestais): 4. `pronaf_agroecologia`: 8. `pronaf_mulher`: 57. `pronaf_jovem`: 6.
  - `pronaf_linhas_verdes_soma` = Bioeconomia + Semiárido + Floresta + Agroecologia. **É um recorte do agente**: a linha Bioeconomia financia também correção de solo e irrigação [2025-agroicone-breve-analise-plano-safra-2025-26], e a linha Semiárido financia infraestrutura produtiva, logo nem tudo é prática ambiental no sentido estrito.
  - `renovagro_e_abc_mais`: programas 0222 (RenovAgro, de 2023/24 em diante) e 0156 (ABC+, só 2022/23 na base).
  - `pronamp`: programa 0050. `credito_rural_total`: todos os programas, inclusive "sem programa" (0999).
- Os nomes de programa vêm truncados pela API; usa-se o código.

## Limitações

- Contagem de **contratos**, não de pessoas: um produtor pode ter vários. Não permite saber quantos agricultores usam cada linha.
- **Safras parciais:** 2021/22 tem só 6 meses (jan-jun/2022, pela janela de download) e 2026/27 só 4 meses (jul-out/2026); a coluna `meses_com_dados` indica. Não comparar com as safras completas 2022/23 a 2025/26.
- Valores nominais, sem correção pela inflação. Meses recentes podem ser revisados pelo BCB.
- Conferência: Pronaf 2024/25 = R$ 65,53 bi, igual aos R$ 65,5 bi do CPI [2026-cpi-quem-mais-precisa-menos-acessa]; Bioeconomia R$ 2.327 mi, Semiárido R$ 182 mi, Floresta R$ 91 mi, Agroecologia R$ 8,6 mi, também coincidentes. RenovAgro 2024/25 dá R$ 6,47 bi aqui contra R$ 6,1 bi (Agroicone) e R$ 5,99 bi (AgFeed), provavelmente porque a base inclui operações sem equalização; diferença não esclarecida.
- O SICOR não traz marcador do desconto de juros por CAR analisado nem por práticas sustentáveis. **LACUNA:** a quantidade de contratos com o desconto de CAR (MCR 3-2-6-A) não foi encontrada.
- O total do crédito rural em 2025/26 (R$ 353,7 bi) é menor que o de 2024/25 (R$ 383,5 bi) na extração; a causa não foi investigada (pode ser retração real ou registro tardio).
