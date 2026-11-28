#!/usr/bin/env python3
"""Agrega os termos de embargo do Ibama em Mato Grosso e cruza por municipio
com o acesso da agricultura familiar ao credito (Censo 2017) e o CAF.

Uso:
  1. Baixe o CSV do Ibama (cerca de 215 MB, NAO versionado; contem nome e CPF):
     https://stibamadadosabertosprd.blob.core.windows.net/dados-abertos/dados/TERMOS_DE_EMBARGO/TERMO_EMBARGO/termo_de_embargo.csv
     (pagina: https://dadosabertos.ibama.gov.br/dataset/fiscalizacao-termo-de-embargo)
  2. python3 scripts/agregar_embargos_ibama_mt.py <caminho/termo_de_embargo.csv>

Saidas (so agregados, sem dado pessoal):
  pesquisa/dados/ibama/embargos_mt_resumo.csv       — indicadores do estado
  pesquisa/dados/ibama/embargos_mt_municipios.csv   — por municipio, com credito e CAF
  tabelas Markdown no stdout

Definicao de embargo ativo: termo nao cancelado (SIT_CANCELADO != S), status
nao "Cancelado/Excluido/Substituido" e sem desembargo (SIT_DESEMBARGO vazio).
Pessoas distintas: contadas por CPF/CNPJ dentro do script, sem gravar o documento.
So biblioteca padrao.
"""
import csv
import sys
from collections import Counter, defaultdict
from pathlib import Path
from statistics import median

RAIZ = Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "pesquisa" / "dados" / "ibama"
MUN = RAIZ / "pesquisa" / "dados" / "tratados" / "iniciativas_x_exclusao_municipios_mt.csv"
FAIXAS = [(0, 10, "ate 10 ha"), (10, 50, "10 a 50 ha"), (50, 100, "50 a 100 ha"),
          (100, 400, "100 a 400 ha"), (400, 2000, "400 a 2.000 ha"), (2000, 1e12, "mais de 2.000 ha")]
INVALIDO = {"Cancelado", "Excluído", "Substituído por outro"}


def num(s):
    s = s.strip().replace(".", "").replace(",", ".")
    try:
        return float(s)
    except ValueError:
        return None


def faixa(a):
    for lo, hi, n in FAIXAS:
        if lo <= a < hi:
            return n
    return FAIXAS[-1][2]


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
    return c / (sum((i - mx) ** 2 for i in x) * sum((j - my) ** 2 for j in y)) ** 0.5


def main(caminho):
    csv.field_size_limit(10 ** 9)
    tot = Counter()
    pessoas_ativas, pessoas_pf = set(), set()
    area_faixa, n_faixa, ano_ativo = Counter(), Counter(), Counter()
    por_mun = defaultdict(lambda: {"ativos": 0, "area_ha": 0.0, "ativos_ate_50ha": 0, "lavrados_total": 0})
    areas = []
    with open(caminho, encoding="utf-8-sig", errors="replace") as f:
        for r in csv.DictReader(f, delimiter=";"):
            if r["UF"] != "MT":
                continue
            valido = r["SIT_CANCELADO"] != "S" and r["DES_STATUS_FORMULARIO"] not in INVALIDO
            if not valido:
                tot["cancelados_ou_excluidos"] += 1
                continue
            cod = r["COD_MUNICIPIO"].strip()
            por_mun[cod]["lavrados_total"] += 1
            tot["termos_validos"] += 1
            if r["SIT_DESEMBARGO"] == "S":
                tot["desembargados"] += 1
                continue
            tot["ativos"] += 1
            doc = "".join(c for c in r["CPF_CNPJ_EMBARGADO"] if c.isdigit())
            if doc:
                pessoas_ativas.add(doc)
                if len(doc) == 11:
                    pessoas_pf.add(doc)
            else:
                tot["ativos_sem_documento"] += 1
            ano_ativo[r["DAT_EMBARGO"][:4]] += 1
            m = por_mun[cod]
            m["ativos"] += 1
            a = num(r["QTD_AREA_EMBARGADA"])
            if a is None or a <= 0:
                tot["ativos_sem_area"] += 1
                continue
            areas.append(a)
            m["area_ha"] += a
            if a < 50:
                m["ativos_ate_50ha"] += 1
            area_faixa[faixa(a)] += a
            n_faixa[faixa(a)] += 1

    SAIDA.mkdir(parents=True, exist_ok=True)
    resumo = {
        "termos_mt_validos": tot["termos_validos"],
        "desembargados": tot["desembargados"],
        "embargos_ativos": tot["ativos"],
        "pessoas_distintas_com_embargo_ativo": len(pessoas_ativas),
        "pessoas_fisicas_distintas": len(pessoas_pf),
        "ativos_sem_documento": tot["ativos_sem_documento"],
        "ativos_com_area": len(areas),
        "area_ativa_total_ha": round(sum(areas)),
        "area_mediana_ha": round(median(areas), 1),
        "ativos_ate_50ha": sum(1 for a in areas if a < 50),
        "ativos_ate_100ha": sum(1 for a in areas if a < 100),
        "ativos_desde_2019": sum(v for k, v in ano_ativo.items() if k >= "2019"),
    }
    with open(SAIDA / "embargos_mt_resumo.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["indicador", "valor"])
        w.writerows(resumo.items())
        for _, _, n in FAIXAS:
            w.writerow([f"ativos_area_{n}", n_faixa[n]])
            w.writerow([f"area_ha_{n}", round(area_faixa[n])])

    muni = {r["cod_ibge"]: r for r in csv.DictReader(open(MUN))}
    linhas = []
    for cod, r in muni.items():
        m = por_mun.get(cod, {"ativos": 0, "area_ha": 0.0, "ativos_ate_50ha": 0, "lavrados_total": 0})
        e = int(r["estab_total_2017"])
        linhas.append({
            "cod_ibge": cod, "municipio": r["municipio"], "recorte": r["recorte"],
            "estab_total_2017": e, "estab_af_2017": r["estab_af_2017"],
            "taxa_credito_af_2017": r["taxa_credito_af_2017"], "cob_caf_2026_10": r["cob_caf_2026_10"],
            "embargos_ativos": m["ativos"], "embargos_ativos_ate_50ha": m["ativos_ate_50ha"],
            "area_embargada_ha": round(m["area_ha"]),
            "embargos_por_100_estab": round(100 * m["ativos"] / e, 2) if e else "",
            "termos_lavrados_total": m["lavrados_total"],
        })
    linhas.sort(key=lambda x: -x["embargos_ativos"])
    with open(SAIDA / "embargos_mt_municipios.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0]))
        w.writeheader()
        w.writerows(linhas)

    print("## Resumo MT\n")
    for k, v in resumo.items():
        print(f"- {k}: {v}")
    print("\n| faixa da área embargada | termos ativos | área (ha) |\n|---|---|---|")
    for _, _, n in FAIXAS:
        print(f"| {n} | {n_faixa[n]} | {round(area_faixa[n])} |")
    print("\n| ano | ativos |\n|---|---|")
    for k in sorted(ano_ativo):
        print(f"| {k} | {ano_ativo[k]} |")

    ok = [l for l in linhas if l["taxa_credito_af_2017"] and l["embargos_por_100_estab"] != ""]
    x = [l["embargos_por_100_estab"] for l in ok]
    y = [float(l["taxa_credito_af_2017"]) for l in ok]
    z = [float(l["cob_caf_2026_10"]) for l in ok if l["cob_caf_2026_10"]]
    xz = [l["embargos_por_100_estab"] for l in ok if l["cob_caf_2026_10"]]
    print(f"\nSpearman embargos/100 estab × taxa de crédito AF 2017 (n={len(ok)}): {spearman(x, y):.2f}")
    print(f"Spearman embargos/100 estab × cobertura CAF 2026 (n={len(z)}): {spearman(xz, z):.2f}")
    por_rec = defaultdict(lambda: [0, 0, 0.0])
    for l in linhas:
        p = por_rec[l["recorte"]]
        p[0] += l["embargos_ativos"]
        p[1] += l["estab_total_2017"]
        p[2] += l["area_embargada_ha"]
    print("\n| recorte | embargos ativos | por 100 estab. | área (mil ha) |\n|---|---|---|---|")
    for k, (a, e, h) in sorted(por_rec.items(), key=lambda kv: -kv[1][0] / max(kv[1][1], 1)):
        print(f"| {k} | {a} | {100 * a / e:.1f} | {h / 1000:.0f} |")
    print("\n| município | ativos | por 100 estab. | área (mil ha) | crédito AF 2017 |\n|---|---|---|---|---|")
    for l in linhas[:12]:
        print(f"| {l['municipio']} | {l['embargos_ativos']} | {l['embargos_por_100_estab']} | "
              f"{l['area_embargada_ha'] / 1000:.0f} | {float(l['taxa_credito_af_2017']) * 100:.1f}% |")


if __name__ == "__main__":
    main(sys.argv[1])
