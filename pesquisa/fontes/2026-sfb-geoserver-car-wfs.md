---
titulo: "SICAR - Serviço geográfico (WFS) público do CAR"
tipo: fonte
autor: cuasare
agente: claude-code
criado: 2026-11-28
atualizado: 2026-11-28
status: rascunho
confianca: alta
fontes: []
tags: [api, car, dados-abertos]
---

## Referência

- GetCapabilities: <https://geoserver.car.gov.br/geoserver/sicar/ows?service=WFS&version=1.0.0&request=GetCapabilities>
- Consulta pública: <https://consultapublica.car.gov.br/publico/imoveis/index>
- Acesso em 2026-11-28.

## Resumo

Teste feito pelo agente: o serviço respondeu sem autenticação.

## Dados-chave

- HTTP 200; 27 camadas, uma por UF (sicar:sicar_imoveis_uf).
- Campos da camada de MT: cod_imovel, status_imovel, dat_criacao, data_atualizacao, area, condicao, uf, municipio, cod_municipio_ibge, m_fiscal, tipo_imovel, geo_area_imovel.
- A descrição do tipo não traz nome nem CPF do detentor.

## Barreiras relacionadas

regularizacao-fundiaria

## Limitações

- Testados só GetCapabilities e DescribeFeatureType, não a extração de feições.
- **LACUNA:** licença, termos de uso, limites de requisição e garantia de disponibilidade.
- O download por arquivo na consulta pública pede captcha (resultado de busca, não testado).
