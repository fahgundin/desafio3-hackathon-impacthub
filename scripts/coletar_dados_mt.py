#!/usr/bin/env python3
"""Coleta dados oficiais (IBGE/SIDRA e BCB/SICOR) sobre agropecuária e crédito rural em MT.

Uso:  python3 scripts/coletar_dados_mt.py [--so ibge|bcb]
Saída: CSVs em formato longo em pesquisa/dados/ibge/ e pesquisa/dados/bcb/.
Apenas biblioteca padrão do Python (sem pandas).
"""
import csv
import json
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DADOS = RAIZ / "pesquisa" / "dados"
SIDRA = "https://servicodados.ibge.gov.br/api/v3/agregados"
SICOR = "https://olinda.bcb.gov.br/olinda/servico/SICOR/versao/v2/odata"

MT_BR = "N3[51]|N1[all]"
TIPOLOGIA_AF = "829[46302,46303,46304]"  # total, não familiar, familiar

# nome do arquivo -> (tabela, período, variáveis, localidades, classificações)
CONSULTAS_IBGE = {
    # Censo Agro 2017 — estrutura fundiária e ramos
    "censo2017_estab_area_por_grupo_area_atividade": (
        6754, "2017", "183|184", MT_BR,
        f"{TIPOLOGIA_AF}|220[all]|12517[all]|221[111195]"),
    "censo2017_estab_area_por_condicao_produtor_sexo": (
        6753, "2017", "183|184", MT_BR,
        f"{TIPOLOGIA_AF}|218[all]|12564[all]|221[111195]"),
    # Censo Agro 2017 — quem obteve financiamento
    "censo2017_financiados_por_grupo_area_programa": (
        6895, "2017", "1990", MT_BR,
        f"{TIPOLOGIA_AF}|220[all]|12544[all]|12542[115947]|218[46502]|12517[113601]"),
    "censo2017_financiados_por_agente": (
        6895, "2017", "1990", MT_BR,
        f"{TIPOLOGIA_AF}|12542[all]|220[110085]|12544[115949]|218[46502]|12517[113601]"),
    "censo2017_financiados_por_condicao_atividade": (
        6895, "2017", "1990", MT_BR,
        f"{TIPOLOGIA_AF}|218[all]|12517[all]|12542[115947]|220[110085]|12544[115949]"),
    "censo2017_financiados_por_finalidade_area": (
        6896, "2017", "1990", MT_BR,
        f"{TIPOLOGIA_AF}|12543[all]|220[all]|218[46502]|12542[115947]|12517[113601]"),
    # Censo Agro 2017 — por município de MT (taxa de acesso)
    "censo2017_municipios_mt_estab": (
        6754, "2017", "183|184", "N6[in N3[51]]",
        f"{TIPOLOGIA_AF}|220[110085]|12517[113601]|221[111195]"),
    "censo2017_municipios_mt_financiados": (
        6895, "2017", "1990", "N6[in N3[51]]",
        f"{TIPOLOGIA_AF}|220[110085]|12544[115949]|12542[115947]|218[46502]|12517[113601]"),
    # Censo Agro 2017 — valor da produção por tipo de produção
    "censo2017_valor_producao_por_tipo": (
        6897, "2017", "40|1999", MT_BR,
        f"{TIPOLOGIA_AF}|12547[all]|218[46502]|12517[113601]"),
    # Censo Agro 2017 — orientação técnica (ATER) por origem
    "censo2017_orientacao_tecnica_por_area": (
        6780, "2017", "183", MT_BR,
        f"{TIPOLOGIA_AF}|12567[all]|220[all]|12517[113601]"),
    "censo2017_municipios_mt_orientacao_tecnica": (
        6780, "2017", "183", "N6[in N3[51]]",
        f"{TIPOLOGIA_AF}|12567[41151,113111,112647,112649]|220[110085]|12517[113601]"),
    # Censo Agro 2006 — único censo com MOTIVO da não obtenção publicado
    "censo2006_motivo_nao_financiamento_area_atividade": (
        828, "2006", "1989", MT_BR,
        "12541[all]|220[all]|12517[all]|218[0]"),
    "censo2006_motivo_nao_financiamento_condicao": (
        828, "2006", "1989", MT_BR,
        "12541[all]|218[all]|220[0]|12517[113601]"),
    "censo2006_motivo_nao_financiamento_af": (
        1119, "2006", "1989", MT_BR, "12541[all]|12896[all]"),
    # Produção anual (PAM e PPM) — série recente
    "pam_lavouras_mt": (
        5457, "2020|2021|2022|2023|2024", "8331|216|214|215", "N3[51]", "782[all]"),
    "ppm_rebanhos_mt": (
        3939, "2020|2021|2022|2023|2024", "105", "N3[51]", "79[all]"),
}


def get_json(url, tentativas=4):
    for i in range(tentativas):
        try:
            with urllib.request.urlopen(url, timeout=300) as r:
                return json.load(r)
        except Exception as e:  # noqa: BLE001
            if i == tentativas - 1:
                raise
            print(f"   falhou ({e}); tentando de novo...", file=sys.stderr)
            time.sleep(5 * (i + 1))


def sidra(tabela, periodo, variaveis, localidades, classificacao):
    q = urllib.parse.urlencode({"localidades": localidades, "classificacao": classificacao})
    url = f"{SIDRA}/{tabela}/periodos/{periodo}/variaveis/{variaveis}?{q}"
    linhas = []
    for var in get_json(url):
        for res in var["resultados"]:
            cats = {c["nome"]: next(iter(c["categoria"].values())) for c in res["classificacoes"]}
            for serie in res["series"]:
                for per, valor in serie["serie"].items():
                    linhas.append({
                        "tabela": tabela, "periodo": per,
                        "local_id": serie["localidade"]["id"], "local": serie["localidade"]["nome"],
                        "variavel": var["variavel"], "unidade": var["unidade"],
                        **cats, "valor": valor,
                    })
    return linhas, url


def salvar(caminho, linhas):
    caminho.parent.mkdir(parents=True, exist_ok=True)
    campos = list(dict.fromkeys(k for l in linhas for k in l))
    with open(caminho, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=campos)
        w.writeheader()
        w.writerows(linhas)


def coletar_ibge(log):
    for nome, args in CONSULTAS_IBGE.items():
        print(f"IBGE {nome} ...", file=sys.stderr)
        linhas, url = sidra(*args)
        salvar(DADOS / "ibge" / f"{nome}.csv", linhas)
        log.append((f"ibge/{nome}.csv", len(linhas), url))


def coletar_bcb(log):
    """SICOR: contratos de crédito rural em MT por programa/subprograma (2020+)."""
    nome = "sicor_mt_programa_subprograma"
    linhas, lote = [], 5000  # páginas de 10000 dão HTTP 500
    for ano in range(2020, 2027):  # o Olinda rejeita "ge" em texto e "+" como espaço: um ano por vez, %20
        pulo = 0
        while True:
            filtro = urllib.parse.quote(f"nomeUF eq 'MT' and AnoEmissao eq '{ano}'", safe="'")
            url = f"{SICOR}/ProgramaSubprogramaRegiaoUF?$filter={filtro}&$top={lote}&$format=json"
            if pulo:  # "$skip=0" provoca HTTP 500 no Olinda
                url += f"&$skip={pulo}"
            print(f"BCB {nome} {ano} skip={pulo} ...", file=sys.stderr)
            parte = get_json(url)["value"]
            linhas += parte
            if len(parte) < lote:
                break
            pulo += lote
    salvar(DADOS / "bcb" / f"{nome}.csv", linhas)
    log.append((f"bcb/{nome}.csv", len(linhas), url.split("&$top")[0].replace(f"{ano}'", "<ano>'")))


if __name__ == "__main__":
    so = sys.argv[2] if len(sys.argv) > 2 and sys.argv[1] == "--so" else None
    log = []
    if so in (None, "ibge"):
        coletar_ibge(log)
    if so in (None, "bcb"):
        coletar_bcb(log)
    for arq, n, url in log:
        print(f"{arq}\t{n} linhas\t{url}")
