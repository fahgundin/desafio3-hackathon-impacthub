#!/usr/bin/env python3
"""Baixa, por UF, os indicadores do Censo Agro usados no cruzamento com a
regulamentacao estadual (pesquisa/analises/regulamentacao-estadual-27-ufs.md).

Uso: python3 scripts/coletar_censo_ufs.py

Saidas (pesquisa/dados/ibge/):
  censo2017_ufs_af_credito_ater.csv  — agricultura familiar (tipologia 46304):
      estabelecimentos (6754), que obtiveram financiamento (6895),
      que recebem orientacao tecnica e que a recebem do governo (6780)
  censo2006_ufs_af_motivos.csv       — motivo da nao obtencao de financiamento,
      so agricultura familiar (1119, categoria 12896=agricultura familiar)

So biblioteca padrao. Le da API publica apisidra.ibge.gov.br.
Data de extracao dos arquivos versionados: 2026-11-28.
"""
import csv
import json
import time
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "pesquisa" / "dados" / "ibge"
BASE = "https://apisidra.ibge.gov.br/values/"
UA = {"User-Agent": "pesquisa-hackathon/1.0 (script de pesquisa; API publica SIDRA)"}
SIGLA = {"11": "RO", "12": "AC", "13": "AM", "14": "RR", "15": "PA", "16": "AP", "17": "TO",
         "21": "MA", "22": "PI", "23": "CE", "24": "RN", "25": "PB", "26": "PE", "27": "AL",
         "28": "SE", "29": "BA", "31": "MG", "32": "ES", "33": "RJ", "35": "SP", "41": "PR",
         "42": "SC", "43": "RS", "50": "MS", "51": "MT", "52": "GO", "53": "DF"}

CONSULTAS = {
    "estab_af": "t/6754/n3/all/v/183/p/2017/c829/46304/c220/110085/c12517/113601/c221/111195",
    "financiados_af": ("t/6895/n3/all/v/1990/p/2017/c829/46304/c12542/115947/c218/46502"
                       "/c12517/113601/c12544/115949/c220/110085"),
    "ater_recebe_af": "t/6780/n3/all/v/183/p/2017/c829/46304/c12567/113111/c220/110085/c12517/113601",
    "ater_governo_af": "t/6780/n3/all/v/183/p/2017/c829/46304/c12567/112647/c220/110085/c12517/113601",
}
MOTIVOS = "t/1119/n3/all/v/1989/p/2006/c12541/all/c12896/all"


def baixar(caminho):
    for i in range(4):
        try:
            req = urllib.request.Request(BASE + caminho, headers=UA)
            with urllib.request.urlopen(req, timeout=180) as r:
                dados = json.load(r)
            time.sleep(0.5)
            return dados[1:]
        except Exception as e:  # noqa: BLE001
            print(f"tentativa {i + 1} falhou: {e}")
            time.sleep(3 * (i + 1))
    raise RuntimeError(caminho)


def num(v):
    return int(v) if v.strip().lstrip("-").isdigit() else None


def main():
    linhas = {}
    for campo, caminho in CONSULTAS.items():
        for r in baixar(caminho):
            uf = SIGLA[r["D1C"]]
            linhas.setdefault(uf, {"uf": uf})[campo] = num(r["V"])
    with open(SAIDA / "censo2017_ufs_af_credito_ater.csv", "w", newline="") as f:
        cols = ["uf", "estab_af", "financiados_af", "pct_financiados_af",
                "ater_recebe_af", "pct_ater_af", "ater_governo_af", "pct_ater_governo_af"]
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for uf in sorted(linhas):
            d = linhas[uf]
            e = d["estab_af"]
            d["pct_financiados_af"] = round(100 * d["financiados_af"] / e, 1)
            d["pct_ater_af"] = round(100 * d["ater_recebe_af"] / e, 1)
            d["pct_ater_governo_af"] = round(100 * d["ater_governo_af"] / e, 1)
            w.writerow(d)

    with open(SAIDA / "censo2006_ufs_af_motivos.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["uf", "motivo_cod", "motivo", "estab_af_nao_obtiveram"])
        for r in baixar(MOTIVOS):
            if r["D5N"] != "Agricultura familiar":
                continue
            w.writerow([SIGLA[r["D1C"]], r["D4C"], r["D4N"], num(r["V"])])
    print("ok")


if __name__ == "__main__":
    main()
