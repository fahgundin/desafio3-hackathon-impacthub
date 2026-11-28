#!/usr/bin/env python3
"""Embargos ativos do Ibama x acesso da agricultura familiar (AF) ao credito,
por UF e por municipio, no Brasil todo.

Uso:
  python3 scripts/embargos_x_credito_brasil.py <termo_de_embargo.csv> [--cache DIR]

  - termo_de_embargo.csv: dados abertos do Ibama (ver scripts/agregar_embargos_ibama_mt.py);
    NAO versionado (tem nome e CPF).
  - --cache DIR: pasta onde ficam/ficarao as respostas da API SIDRA
    (sidra_6754.json e sidra_6895_<regiao>.json). Sem cache, baixa de novo.

Entradas do Censo 2017 (tipologia 46304 = agricultura familiar):
  6754 v183  estabelecimentos AF por municipio
  6895 v1990 estabelecimentos AF que obtiveram financiamento por municipio
Saidas:
  pesquisa/dados/ibama/embargos_ufs.csv
  pesquisa/dados/ibama/embargos_municipios_brasil.csv
  tabelas Markdown no stdout
Embargo ativo: nao cancelado, nao excluido/substituido e sem desembargo.
So biblioteca padrao.
"""
import csv
import json
import sys
import time
import urllib.request
from collections import defaultdict
from pathlib import Path
from statistics import median

RAIZ = Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "pesquisa" / "dados" / "ibama"
UFS_CENSO = RAIZ / "pesquisa" / "dados" / "ibge" / "censo2017_ufs_af_credito_ater.csv"
BASE = "https://apisidra.ibge.gov.br/values/"
UA = {"User-Agent": "pesquisa-hackathon/1.0 (script de pesquisa; API publica SIDRA)"}
Q_ESTAB = "t/6754/n6/all/v/183/p/2017/c829/46304/c220/110085/c12517/113601/c221/111195"
Q_FIN = ("t/6895/n6/in%20n2%20{r}/v/1990/p/2017/c829/46304/c12542/115947/c218/46502"
         "/c12517/113601/c12544/115949/c220/110085")
INVALIDO = {"Cancelado", "Excluído", "Substituído por outro"}
AMZ_LEGAL = {"AC", "AM", "AP", "PA", "RO", "RR", "TO", "MT", "MA"}  # MA: so parte (oeste do 44 W)
REGIAO = {"1": "Norte", "2": "Nordeste", "3": "Sudeste", "4": "Sul", "5": "Centro-Oeste"}


def sidra(caminho, cache):
    if cache and cache.exists():
        return json.load(open(cache))
    for i in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(BASE + caminho, headers=UA), timeout=600) as r:
                d = json.load(r)
            if cache:
                cache.write_text(json.dumps(d))
            return d
        except Exception as e:  # noqa: BLE001
            print(f"tentativa {i + 1}: {e}", file=sys.stderr)
            time.sleep(5 * (i + 1))
    raise RuntimeError(caminho)


def num(s):
    s = s.strip()
    return int(s) if s.isdigit() else 0


def spearman(a, b):
    def rk(v):
        o = sorted(range(len(v)), key=lambda i: v[i])
        r = [0.0] * len(v)
        i = 0
        while i < len(o):
            j = i
            while j + 1 < len(o) and v[o[j + 1]] == v[o[i]]:
                j += 1
            for k in range(i, j + 1):
                r[o[k]] = (i + j) / 2
            i = j + 1
        return r
    x, y = rk(a), rk(b)
    mx, my = sum(x) / len(x), sum(y) / len(y)
    c = sum((i - mx) * (j - my) for i, j in zip(x, y))
    d = (sum((i - mx) ** 2 for i in x) * sum((j - my) ** 2 for j in y)) ** 0.5
    return c / d if d else float("nan")


def main():
    args = sys.argv[1:]
    cache = None
    if "--cache" in args:
        cache = Path(args[args.index("--cache") + 1])
        args = [a for a in args if a not in ("--cache", str(cache))]
    caminho = args[0]

    # Censo por municipio
    mun = {}
    for r in sidra(Q_ESTAB, cache / "sidra_6754.json" if cache else None)[1:]:
        mun[r["D1C"]] = {"municipio": r["D1N"], "estab_af": num(r["V"]), "fin_af": 0}
    for reg in "12345":
        for r in sidra(Q_FIN.format(r=reg), cache / f"sidra_6895_{reg}.json" if cache else None)[1:]:
            if r["D1C"] in mun:
                mun[r["D1C"]]["fin_af"] = num(r["V"])

    # Embargos do Ibama
    csv.field_size_limit(10 ** 9)
    emb_mun = defaultdict(lambda: [0, 0.0])
    emb_uf = defaultdict(lambda: [0, 0.0, set()])
    with open(caminho, encoding="utf-8-sig", errors="replace") as f:
        for r in csv.DictReader(f, delimiter=";"):
            if r["SIT_CANCELADO"] == "S" or r["DES_STATUS_FORMULARIO"] in INVALIDO or r["SIT_DESEMBARGO"] == "S":
                continue
            a = r["QTD_AREA_EMBARGADA"].strip().replace(".", "").replace(",", ".")
            try:
                a = max(float(a), 0.0)
            except ValueError:
                a = 0.0
            cod, uf = r["COD_MUNICIPIO"].strip(), r["UF"].strip()
            emb_mun[cod][0] += 1
            emb_mun[cod][1] += a
            e = emb_uf[uf]
            e[0] += 1
            e[1] += a
            doc = "".join(c for c in r["CPF_CNPJ_EMBARGADO"] if c.isdigit())
            if len(doc) == 11:
                e[2].add(doc)

    SAIDA.mkdir(parents=True, exist_ok=True)
    # UF
    censo = {r["uf"]: r for r in csv.DictReader(open(UFS_CENSO))}
    ufs = []
    for uf, c in sorted(censo.items()):
        n, area, pf = emb_uf.get(uf, [0, 0.0, set()])
        est = int(c["estab_af"])
        ufs.append({"uf": uf, "embargos_ativos": n, "area_embargada_ha": round(area),
                    "pessoas_fisicas_embargadas": len(pf),
                    "embargos_por_100_estab_af": round(100 * n / est, 2),
                    "pf_embargadas_por_100_estab_af": round(100 * len(pf) / est, 2),
                    "pct_financiados_af": float(c["pct_financiados_af"]),
                    "amazonia_legal": uf in AMZ_LEGAL})
    with open(SAIDA / "embargos_ufs.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(ufs[0]))
        w.writeheader()
        w.writerows(ufs)

    # Municipios
    linhas = []
    for cod, m in mun.items():
        if m["estab_af"] < 20:  # taxa instavel em municipio com poucos estabelecimentos
            continue
        n, area = emb_mun.get(cod, [0, 0.0])
        linhas.append({"cod_ibge": cod, "municipio": m["municipio"], "regiao": REGIAO[cod[0]],
                       "uf_cod": cod[:2], "estab_af": m["estab_af"], "financiados_af": m["fin_af"],
                       "taxa_credito_af": round(m["fin_af"] / m["estab_af"], 4),
                       "embargos_ativos": n, "area_embargada_ha": round(area),
                       "embargos_por_100_estab_af": round(100 * n / m["estab_af"], 2)})
    with open(SAIDA / "embargos_municipios_brasil.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0]))
        w.writeheader()
        w.writerows(linhas)

    # Saida
    print("## UFs (ordenadas por embargos por 100 estab. AF)\n")
    print("| UF | embargos ativos | área (mil ha) | PF embargadas | por 100 estab. AF | % AF financiada 2017 |")
    print("|---|---|---|---|---|---|")
    for u in sorted(ufs, key=lambda x: -x["embargos_por_100_estab_af"]):
        print(f"| {u['uf']} | {u['embargos_ativos']} | {u['area_embargada_ha'] / 1000:.0f} | "
              f"{u['pessoas_fisicas_embargadas']} | {u['embargos_por_100_estab_af']} | {u['pct_financiados_af']} |")
    x = [u["embargos_por_100_estab_af"] for u in ufs]
    y = [u["pct_financiados_af"] for u in ufs]
    print(f"\nSpearman UF (n=27): {spearman(x, y):.2f}")

    print("\n## Municípios (com 20+ estab. AF)\n")
    def grupo(nome, ls):
        if len(ls) < 10:
            return
        r = spearman([l["embargos_por_100_estab_af"] for l in ls], [l["taxa_credito_af"] for l in ls])
        com = [l["taxa_credito_af"] for l in ls if l["embargos_ativos"] > 0]
        sem = [l["taxa_credito_af"] for l in ls if l["embargos_ativos"] == 0]
        print(f"| {nome} | {len(ls)} | {len(com)} | {r:.2f} | "
              f"{100 * median(com):.1f}% | {100 * median(sem):.1f}% |" if com and sem else
              f"| {nome} | {len(ls)} | {len(com)} | {r:.2f} | — | — |")
    print("| recorte | municípios | com embargo ativo | Spearman embargos/100 × crédito | crédito mediano com embargo | sem embargo |")
    print("|---|---|---|---|---|---|")
    grupo("Brasil", linhas)
    for reg in ["Norte", "Nordeste", "Centro-Oeste", "Sudeste", "Sul"]:
        grupo(reg, [l for l in linhas if l["regiao"] == reg])

    # quintis de taxa de credito: quanto do embargo esta nos municipios de menor credito
    ls = sorted(linhas, key=lambda l: l["taxa_credito_af"])
    k = len(ls) // 5
    tot_n = sum(l["embargos_ativos"] for l in ls)
    tot_a = sum(l["area_embargada_ha"] for l in ls)
    tot_e = sum(l["estab_af"] for l in ls)
    print("\n| quintil de crédito AF (municípios) | faixa da taxa | % dos estab. AF | % dos embargos | % da área embargada |")
    print("|---|---|---|---|---|")
    for q in range(5):
        g = ls[q * k:(q + 1) * k] if q < 4 else ls[4 * k:]
        print(f"| Q{q + 1} | {100 * g[0]['taxa_credito_af']:.1f}%–{100 * g[-1]['taxa_credito_af']:.1f}% | "
              f"{100 * sum(l['estab_af'] for l in g) / tot_e:.1f}% | "
              f"{100 * sum(l['embargos_ativos'] for l in g) / tot_n:.1f}% | "
              f"{100 * sum(l['area_embargada_ha'] for l in g) / tot_a:.1f}% |")


if __name__ == "__main__":
    main()
