---
titulo: "Dados do SICOR/MDCR (Banco Central): Brasil, Grande Região e UF, safras 2022/23 a 2026/27"
tipo: dado
autor: gui-magalhaes
agente: claude-code
criado: 2026-11-27
atualizado: 2026-11-28
status: rascunho
confianca: alta
fontes: [2026-bcb-sicor-mdcr-brasil-uf]
tags: [sicor, pronaf, dados, credito-rural]
---

# Dados do SICOR / MDCR (Banco Central) — Brasil, Grande Região e UF

Autor: gui-magalhaes (claude-code). Extração em **2026-11-27** (e 2026-11-28 para o conjunto de produtos). Ficha da fonte: `pesquisa/fontes/2026-bcb-sicor-mdcr-brasil-uf.md`. Análise que usa estes dados: `pesquisa/analises/panorama-nacional-credito-rural.md`.

## Origem

- **Dataset:** Matriz de Dados do Crédito Rural (MDCR), dados agregados do SICOR, Banco Central do Brasil (Derop). Página: <https://dadosabertos.bcb.gov.br/dataset/matrizdadoscreditorural> (licença ODbL, atualização mensal).
- **API usada:** OData Olinda, <https://olinda.bcb.gov.br/olinda/servico/SICOR/versao/v2/odata/>, com os recursos abaixo (um pedido por ano de emissão, filtro `AnoEmissao eq '<ano>'`):

| Recurso (endpoint) | Conteúdo original | Arquivo gerado |
|---|---|---|
| `ProgramaSubprogramaRegiaoUF` | contratos e valor por finalidade, por UF, programa, subprograma, fonte de recursos, atividade, mês | `sicor-uf-programa-safra.csv`, `sicor-uf-programa-ano.csv` |
| `FaixaUF` | contratos e valor por faixa de valor do contrato, UF, programa, atividade | `sicor-faixa-programa-safra.csv` |
| `CusteioRegiaoUFProduto`, `InvestRegiaoUFProduto`, `ComercRegiaoUFProduto` | contratos e valor por produto, UF, programa | `sicor-produto-uf-safra.csv` |

- **Período:** emissões de julho/2022 a outubro/2026. Safras 2022/23, 2023/24, 2024/25 e 2025/26 completas; **2026/27 é parcial** (julho a outubro de 2026).
- **Scripts (versionados):** `scripts/sicor-baixar-mdcr.py` (baixa e agrega), `scripts/sicor-analisar-mdcr.py` (gera `sicor-resumo.md`). Reprodução: `python scripts/sicor-baixar-mdcr.py --cache <pasta-fora-do-repo>` e depois `python scripts/sicor-analisar-mdcr.py > pesquisa/dados/sicor-resumo.md`.
- **Arquivos brutos:** os JSON anuais (cerca de 0,4 a 0,6 MB comprimidos por ano para o recurso principal; mais para produtos) ficam num cache local fora do repositório. Nenhum arquivo versionado passa de 20 MB (AGENTS.md 8.9).

## Tratamento aplicado

1. **Safra** = julho a junho. O mês de emissão `MesEmissao` >= 07 pertence à safra `AAAA/AA+1`. Meses anteriores a julho/2022 ficam fora.
2. **Soma** das linhas mensais por chave (safra, UF, programa, subprograma, atividade). Contratos = soma das colunas `Qtd*`; valor = soma das colunas `Vl*` (R$ nominais, sem correção pela inflação).
3. **Região** atribuída pela UF (tabela fixa IBGE no script). Nomes de programa e subprograma como vêm da API (programa truncado em 20 caracteres); a chave estável é `cd_programa` (0001 = Pronaf, 0050 = Pronamp, 0999 = sem programa).
4. **Atividade:** a API devolve `1` ou `2`. O dicionário não está na documentação aberta; adotamos 1 = agrícola e 2 = pecuária (convenção do SICOR), coerente com os produtos de cada código no conjunto de produtos.
5. **Faixa:** os rótulos vêm com aspas na origem; as aspas foram retiradas.
6. **Produto:** soma de custeio, investimento e comercialização por safra, UF, programa, atividade e produto.
7. Sem imputação, sem remoção de linhas, sem arredondamento além de 2 casas decimais.

## Colunas

`sicor-uf-programa-safra.csv`: `safra, regiao, uf, cd_programa, programa, cd_subprograma, subprograma, atividade, qtd_custeio, vl_custeio, qtd_investimento, vl_investimento, qtd_comercializacao, vl_comercializacao, qtd_industrializacao, vl_industrializacao`.

`sicor-uf-programa-ano.csv`: igual, mas por **ano civil** (`ano_emissao`) e sem atividade, para comparar com séries por ano (por exemplo a de MT em `2026-bcb-sicor-mt`). O ano de 2022 só tem julho a dezembro.

`sicor-faixa-programa-safra.csv`: `safra, idx_faixa, faixa, cd_programa` e as oito colunas de contratos e valor por finalidade.

`sicor-produto-uf-safra.csv`: `safra, regiao, uf, cd_programa, atividade, produto, finalidade, qtd, valor`.

`sicor-resumo.md`: tabelas geradas pelo script de análise (total, programa, finalidade, atividade, região, UF, subprograma, faixa).

## Conferências feitas

- **MT, contratos do Pronaf por ano civil** (`sicor-uf-programa-ano.csv`): 18.011 (2023), 15.835 (2024), 13.634 (2025) e 16.358 (2026 até outubro). São **idênticos** aos de [2026-bcb-sicor-mt] (fahgundin), o que valida o método e a agregação.
- **MAPA, safra 2025/26, sem Pronaf e sem CPR:** 372.860 contratos e R$ 272,0 bi no boletim do MAPA [2026-mapa-boletim-credito-rural-empresarial-2025-26], contra 387.611 contratos e R$ 283,6 bi (tudo que não é Pronaf) na nossa extração, 4% a mais. A diferença é compatível com extração mais recente (registros tardios) e critérios do boletim; **não** foi reconciliada linha a linha. As CPR (R$ 205 bi no boletim) **não** aparecem no recurso usado aqui.
- **MDA, Pronaf:** 1,3 milhão de operações e R$ 49,9 bi em 2022/23 contra 1,45 milhão e R$ 53,4 bi aqui; mais de 2 milhões e R$ 64,5 bi em 2025/26 (até maio) contra 2,17 milhões e R$ 70,5 bi na safra inteira aqui [2026-agenciagov-plano-safra-af-resultados-4-anos].
- **Microdados do BCB:** a contagem por contrato distinto (`REF_BACEN`) de fahgundin [2026-bcb-sicor-microdados-pronaf-ufs] dá 1,45 milhão de contratos do Pronaf em 2025, contra 2,04 milhões na soma das quantidades da API em 2025 (ano civil). Os números da API batem com os do MDA; a diferença para os microdados **não foi investigada** (**LACUNA**).

## Limitações

- Conta **contratos**, não pessoas; não há identificador do tomador.
- API instável (HTTP 500 intermitente); o script repete o pedido. Valores dos meses mais recentes podem ser revistos pelo BCB.
- O recurso usado não traz CPR, que o MAPA contabiliza à parte; o total daqui, portanto, **não é** o total do boletim do MAPA.
- Valores nominais.
