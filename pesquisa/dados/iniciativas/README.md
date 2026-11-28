# Dados — iniciativas já executadas em MT, por município

Gerados por `scripts/cruzar_iniciativas_municipios_mt.py` (somente biblioteca padrão). Extração em 27/11/2026.

```bash
python3 scripts/cruzar_iniciativas_municipios_mt.py [--brutos DIR] > resumo.md
```

As planilhas brutas são baixadas para `--brutos` (padrão `~/.cache/hackathon-iniciativas`), **fora do repositório**. O casamento entre bases é feito sempre pelo **código IBGE de 7 dígitos**, sem casamento por nome.

| Arquivo | Origem | Conteúdo / tratamento |
|---|---|---|
| `caf_municipios_mt.csv` | MDA, relatórios mensais do CAF: `20250203RelatrioMensal.xlsx` (extraído em 03/02/2025) e `transparencia/2026/setembro2026.xlsx` (extraído em 01/10/2026) — ver [2026-mda-transparencia-caf-planilhas] | Por município de MT. **Fev/2025:** DAP PF (aba "QTD DAP PF PJ", coluna DAPs) e CAF PF (aba "QTD CAF PF PJ", coluna Total). **Out/2026:** CAF PF (aba "GERAL", Total); CAF PJ (aba "GERAL", bloco JURÍDICAS); mulheres e homens (aba "GENERO E JOVENS", que conta **pessoas** listadas, não cadastros); caracterização da UFPA (aba "CARACTERIZACAO": PNRA, PNCF, quilombola, indígena, outros povos) |
| `pnae_af_entidades_mt.csv` | FNDE, "Dados da Agricultura Familiar", `Planilha2021_04_3_24.xlsx` e `Planilha2022_04_3_24.xlsx` (dados **preliminares**) — ver [2024-fnde-pnae-dados-agricultura-familiar] | Uma linha por entidade executora de MT (prefeituras e rede estadual): valor transferido, valor de compras da AF e `pct_af_recalc` = AF ÷ transferido. O percentual pode passar de 100%, porque há compras com recurso próprio |
| `regioes_ibge_mt.csv` | API de localidades do IBGE (`/api/v1/localidades/estados/51/municipios`) — ver [2026-ibge-api-localidades-regioes] | Região imediata, região intermediária e o **recorte analítico** usado na pesquisa: Baixada Cuiabana/Pantanal = imediatas Cuiabá e Cáceres; Araguaia = imediatas Confresa–Vila Rica, Água Boa e Barra do Garças; Norte = intermediária Sinop; Demais = o restante |

Arquivo cruzado: `pesquisa/dados/tratados/iniciativas_x_exclusao_municipios_mt.csv`, com uma linha por município com estabelecimentos de AF no Censo 2017 (141; Boa Esperança do Norte, criado depois de 2017, não casa). As coberturas de CAF usam como denominador os estabelecimentos AF de **2017**, por isso são **ESTIMATIVA** e podem passar de 100%. A ATER vem do Censo 2017 (SIDRA 6780). Se `municipios_mt_sicor_vs_censo.csv` existir, suas colunas são anexadas com prefixo `sicor_`.

**Não obtido (LACUNA):** PAA por município (API do MDS/SAGI fora do ar em 27/11/2026), lista do FUNDAAF 2026 por município, termos de cooperação da Empaer e assentamentos do Incra por município (só há PDFs por projeto).
