# Dados da frente C: OSCs e financiamento do terceiro setor

## Origem

Compilação manual a partir de fontes registradas em `pesquisa/fontes/` (ids na coluna `fontes`). Nenhuma API foi consultada. Textos de PDFs (Relatório do Fundo Amazônia 2025, Censo GIFE 2024-2025, relatório do Fundo Casa 2025, relatório final do ICV, boletins do Ipea) foram extraídos com `pdftotext` e lidos; os demais vêm de páginas web lidas por ferramenta de busca e leitura.

- Data de extração: 2026-11-27
- Autor: gui-magalhaes (agente claude-code)

## Arquivos

- `oscs-mapa-organizacoes.csv`: uma linha por organização, rede ou mecanismo (papel, região, público, financiamento, ligação com crédito ou regularização, dificuldades, ficha de iniciativa e fontes). Espelha a tabela da análise `analises/oscs-e-financiamento-terceiro-setor.md`.
- `oscs-numeros-chave.csv`: indicadores citados na análise, com valor, unidade, ano e fonte.

## Tratamento

- Valores copiados como aparecem nas fontes; sem inflação, sem conversão de moeda. Unidades na coluna `unidade`.
- Quando uma fonte tinha tabela mal extraída do PDF, o número só entrou se aparecia em mais de um trecho ou com rótulo claro.
- `LACUNA` indica dado não encontrado. Percentuais derivados e médias (ex.: R$ 74,6 mil por projeto do Fundo Casa) estão apenas na análise e nas fichas, marcados como **ESTIMATIVA** com o cálculo.

## Limitações

- Fontes de OSCs e de financiadores falando de si têm confiança baixa (ver front matter de cada ficha de fonte).
- Não são totais do setor: o Censo GIFE cobre só associadas do GIFE, o estudo iCS/GIFE só doações não reembolsáveis até 2023, e o Mapa das OSCs classifica por CNAE.
- Valores de anos diferentes não são comparáveis sem correção monetária, que não foi aplicada.
