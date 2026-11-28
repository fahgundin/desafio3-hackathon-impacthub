---
titulo: "Conecta gov.br - APIs do SICAR"
tipo: fonte
autor: cuasare
agente: claude-code
criado: 2026-11-28
atualizado: 2026-11-28
status: rascunho
confianca: alta
fontes: []
tags: [api, car, autenticacao]
---

## Referência

- Catálogo, SICAR consulta CPF/CNPJ: <https://www.gov.br/conecta/catalogo/apis/consulta-sicar-cpf-cnpj>
- Catálogo, SICAR Imóvel: <https://www.gov.br/conecta/catalogo/apis/sicar-imovel>
- MGI, 21/05/2026: <https://www.gov.br/gestao/pt-br/assuntos/noticias/2026/maio/governo-do-brasil-integra-dados-do-cadastro-ambiental-rural-ao-conecta-gov.br>
- Acesso em 2026-11-28.

## Resumo

APIs do CAR para órgãos públicos autorizados.

## Dados-chave

- Público-alvo: órgãos e entidades da administração pública federal e os demais Poderes da União.
- OAuth2 com token JWT; chaves geradas no Gerenciador Conecta; IPs do órgão cadastrados no firewall do Serpro.
- Permitem consulta por CPF/CNPJ ou código do imóvel.

## Barreiras relacionadas

regularizacao-fundiaria

## Limitações

- APIs não testadas.
- Não servem a um protótipo privado.
