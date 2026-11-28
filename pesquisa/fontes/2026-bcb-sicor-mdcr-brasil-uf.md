---
titulo: "BCB - Matriz de Dados do Crédito Rural (MDCR/SICOR), recorte Brasil, Grande Região e UF, safras 2022/23 a 2026/27"
tipo: fonte
autor: gui-magalhaes
agente: claude-code
criado: 2026-11-27
atualizado: 2026-11-27
status: rascunho
confianca: alta
fontes: [2026-bcb-sicor-mt]
tags: [bcb, sicor, mdcr, pronaf, pronamp, credito-rural]
---

## Referência

Banco Central do Brasil, Departamento de Regulação, Supervisão e Controle das Operações do Crédito Rural e do Proagro (Derop). **Matriz de Dados do Crédito Rural (MDCR)**, dados agregados de operações do SICOR, licença ODbL, atualização mensal, cobertura desde 2013.

- Página do dataset: <https://dadosabertos.bcb.gov.br/dataset/matrizdadoscreditorural>
- API OData (Olinda): <https://olinda.bcb.gov.br/olinda/servico/SICOR/versao/v2/odata/> (documentação em `/documentacao`, Swagger em `/swagger-ui3`)
- Página institucional: <https://www.bcb.gov.br/estabilidadefinanceira/micrrural> (a página só carrega com JavaScript; **não foi lida** pelo agente, que usou a API e a página de dados abertos)
- Data de acesso e extração: 2026-11-27

**Diferença em relação a [2026-bcb-sicor-mt]:** o método e o endpoint (`ProgramaSubprogramaRegiaoUF`) são os mesmos descritos pelo colega fahgundin. Esta ficha cobre o **Brasil inteiro, por Grande Região e UF, agregado por safra (julho a junho)** e não por ano civil, e usa filtro por mês de emissão em vez de filtro por UF. Os dados de MT desta ficha servem só de conferência da série dele.

## Resumo

Contratos de crédito rural registrados no SICOR, agregados por UF, programa (Pronaf, Pronamp etc.), subprograma, fonte de recursos, atividade (código 1 ou 2), mês e ano de emissão, com quantidade e valor por finalidade (custeio, investimento, comercialização, industrialização). Esta é a base para contar contratos e valores por programa. Não identifica o tomador, então **não permite contar beneficiários únicos**.

## Dados-chave

Ver `pesquisa/dados/sicor-README.md` (tratamento) e `pesquisa/analises/panorama-nacional-credito-rural.md` (números). Resumo do que a base permite:

- Contratos e valor por finalidade, UF, programa e subprograma.
- Atividade: o código vem como "1" ou "2". A documentação aberta (`/documentacao`) não traz o dicionário; a leitura 1 = agrícola e 2 = pecuária é a convenção do MCR e foi **checada pelos nomes de produto** (ver README de dados).
- Outras visões na mesma API que **não** foram usadas aqui: por município, por produto, por faixa de valor, por instituição financeira, por gênero e por tipo de pessoa.

## Barreiras relacionadas

aversao-risco-banco, desenho-produto, custo-juros

## Limitações

- Conta **contratos**, não pessoas. Um produtor pode ter vários contratos na mesma safra.
- A API é instável: devolve erro HTTP 500 de forma intermitente e exige repetir o pedido (ver script `scripts/sicor-baixar-mdcr.py`). Valores de meses recentes podem ser revisados.
- Os nomes de programa vêm truncados em 20 caracteres; usamos o código `cdPrograma`.
- Operações sem programa (código 0999) incluem a maior parte do crédito empresarial e, a partir de safras recentes, as CPR registradas no SICOR [2026-mapa-boletim-credito-rural-empresarial-2025-26].
- Valores nominais, sem correção pela inflação.
