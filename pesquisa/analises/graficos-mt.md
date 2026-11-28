---
titulo: Gráficos — acesso ao crédito da agricultura familiar em Mato Grosso
tipo: analise
autor: fahgundin
agente: claude-code
criado: 2026-11-27
atualizado: 2026-11-27
status: revisao
confianca: alta
fontes: [2017-ibge-censo-agropecuario, 2006-ibge-censo-agropecuario, 2026-bcb-sicor-microdados-pronaf-ufs, 2026-mda-transparencia-caf-planilhas]
tags: [graficos, mato-grosso, pitch]
---

> Gráficos prontos para o pitch, gerados por `scripts/gerar_graficos_mt.py` a partir dos CSVs em `pesquisa/dados/`. Os SVGs ficam em `pesquisa/analises/graficos/`. Cada imagem traz a **fonte no rodapé**. Abertos no navegador, mostram o valor de cada marca ao passar o mouse. Para atualizar: `python3 scripts/gerar_graficos_mt.py`.

## Pergunta
Quais visualizações resumem os principais achados sobre o acesso ao crédito em MT?

## Método
- Dados oficiais já coletados no repositório (IBGE/SIDRA, BCB/SICOR, MDA/CAF). Nenhum número foi digitado à mão: tudo é calculado pelo script.
- Paleta de duas cores (azul para MT, laranja para Brasil), validada para daltonismo. Todos os gráficos têm rótulos de valor visíveis.

## Achados

### 1. Quanto maior a propriedade, maior o acesso
![Acesso por tamanho](graficos/01-acesso-por-tamanho.svg)

**Fonte:** IBGE, Censo Agropecuário 2017, SIDRA 6754 e 6895 [2017-ibge-censo-agropecuario].
- **Leitura:** em MT, o acesso vai de 6,1% (até 10 ha) a 34,1% (1.000 ha ou mais). A inclinação é maior que a do Brasil: o pequeno de MT acessa menos que o pequeno médio do país, e o grande de MT acessa mais.
- **Cuidado:** "obteve financiamento" em 2017 não distingue quem não pediu de quem pediu e foi recusado.

### 2. Burocracia é o principal motivo em MT
![Motivos](graficos/02-motivos-nao-obtencao.svg)

**Fonte:** IBGE, Censo Agropecuário 2006, SIDRA 1119 [2006-ibge-censo-agropecuario].
- **Leitura:** a burocracia pesa em MT o dobro do que pesa no Brasil (33,8% contra 17,4%). No Brasil, o primeiro motivo é o medo de dívida.
- **Cuidado:** os dados são de 2006, último censo que publicou o motivo, e são anteriores ao CAR e ao CAF.

### 3. Sem título da terra, menos crédito
![Posse da terra](graficos/03-acesso-por-posse-da-terra.svg)

**Fonte:** IBGE, Censo Agropecuário 2017, SIDRA 6753 e 6895 [2017-ibge-censo-agropecuario].
- **Leitura:** ocupantes (6,0%) e comodatários (7,7%) acessam menos da metade do que acessam os proprietários (17,4%). Arrendatários aparecem no topo porque, em MT, muitos são arrendatários de grãos de grande escala.
  > Interpretação: o topo dos arrendatários não deve ser lido como "arrendar ajuda o pequeno".

### 4. Grãos acessam crédito; horta e extrativismo, quase não
![Atividade](graficos/04-acesso-por-atividade.svg)

**Fonte:** IBGE, Censo Agropecuário 2017, SIDRA 6754 e 6895 [2017-ibge-censo-agropecuario].
- **Leitura:** lavouras temporárias têm 27,4% de acesso. Horticultura tem 7,3% e floresta nativa ou extrativismo, 4,1%.
- **Cuidado:** pesca e sementes ficaram de fora por terem menos de 100 estabelecimentos em MT.

### 5. O Pronaf encolheu em MT enquanto crescia no Brasil
![Pronaf MT vs Brasil](graficos/05-pronaf-mt-vs-brasil.svg)

**Fonte:** BCB, microdados do SICOR, 2020–2025 [2026-bcb-sicor-microdados-pronaf-ufs].
- **Leitura:** tomando 2021 como 100, MT caiu para 66 e o Brasil subiu para 119. MT teve a pior variação entre as UFs.
- **Cuidado:**
  - conta contratos, não produtores;
  - os microdados divergem cerca de 7% da API do BCB, mas a tendência é a mesma;
  - 2026 foi omitido por ser parcial;
  - a causa ainda não foi isolada (ver `queda-pronaf-mt-vs-ufs.md`).

### 6. Só 34% dos agricultores familiares de MT tinham CAF/DAP válido
![Cobertura CAF](graficos/06-cobertura-caf-por-uf.svg)

**Fonte:** MDA, planilhas de transparência do CAF (fev/2025) [2026-mda-transparencia-caf-planilhas]; IBGE, Censo Agro 2017 [2017-ibge-censo-agropecuario].
- **Leitura:** MT tem a 5ª menor cobertura do país. A média nacional é de 77%.
- **Cuidado (ESTIMATIVA):** o numerador conta cadastros de unidades familiares em 2025 e o denominador, estabelecimentos em 2017. Valores acima de 100% (Nordeste) mostram essa diferença de base. Use o gráfico para **comparar UFs**, não como taxa exata.

### 7. Onde há mais assistência técnica, há mais crédito
![ATER vs crédito](graficos/07-ater-vs-credito-municipios.svg)

**Fonte:** IBGE, Censo Agropecuário 2017, SIDRA 6780, 6754 e 6895 [2017-ibge-censo-agropecuario].
- **Leitura:** cada ponto é um município de MT. Em geral, quem tem mais orientação técnica tem mais financiamento (r = 0,34).
- **Cuidado:** a correlação é moderada e não prova causa. Cooperativas, renda e cadeias organizadas podem explicar as duas coisas. Há exceções claras, como Brasnorte, com crédito alto e ATER baixa.

### 8. Cada território trava num ponto diferente
![Regiões](graficos/08-regioes-credito-caf-ater.svg)

**Fonte:** IBGE, Censo Agropecuário 2017 [2017-ibge-censo-agropecuario]; MDA, planilhas do CAF, out/2026 [2026-mda-transparencia-caf-planilhas]. Dados de `pesquisa/dados/tratados/iniciativas_x_exclusao_municipios_mt.csv`.
- **Leitura:**
  - **Baixada Cuiabana/Pantanal:** pior acesso ao crédito (9,9%) e menor cobertura de CAF (51%). O gargalo é documental.
  - **Araguaia:** maior cobertura de CAF (69%, puxada por assentados), mas a menor ATER pública (2,2%).
  - **Norte:** maior acesso ao crédito.
  - Ver `iniciativas-vs-exclusao-mt.md`.
- **Cuidado:** o crédito e a ATER são de 2017 e o CAF, de 2026. O CAF por estabelecimento é uma **ESTIMATIVA** (bases diferentes). Não compare as barras de cores diferentes entre si como se fossem a mesma medida: compare **a mesma cor entre regiões**.

## Cruzamentos
Os gráficos 1, 3, 4 e 7 vêm da mesma base (Censo 2017) e podem ser comparados entre si. Os gráficos 2 (2006), 5 (2020–2025), 6 (2025) e 8 (mistura 2017 e 2026) são de outras épocas; ver `sintese-motivos-mt.md`.

## Implicações para a solução
Sequência sugerida para o pitch:
1. gráfico 5 (o problema hoje);
2. gráfico 1 (quem fica de fora);
3. gráficos 2 e 6 (por quê: processo e documentos);
4. gráfico 7 (o que ajuda).

## Limitações
- São SVGs estáticos. O valor aparece ao passar o mouse só quando o arquivo é aberto direto no navegador; dentro do Markdown, o valor fica no rótulo.
- **LACUNA:** faltam um mapa por município (exige malha geográfica) e o gráfico do crédito atual por município, que depende do subagente A.
