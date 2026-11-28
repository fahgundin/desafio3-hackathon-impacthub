#!/usr/bin/env python3
"""Cruza iniciativas já executadas em MT (CAF, PNAE, ATER) com a exclusão do crédito por município.

Uso:
  python3 scripts/cruzar_iniciativas_municipios_mt.py [--brutos DIR] > /tmp/saida.md

- Baixa as planilhas brutas (MDA/CAF e FNDE/PNAE) para --brutos (padrão: ~/.cache/hackathon-iniciativas),
  fora do repositório, e grava CSVs limpos em pesquisa/dados/iniciativas/.
- Junta com o Censo Agro 2017 (pesquisa/dados/ibge/) e, se existir, com
  pesquisa/dados/tratados/municipios_mt_sicor_vs_censo.csv (subagente A).
- Grava pesquisa/dados/tratados/iniciativas_x_exclusao_municipios_mt.csv e imprime tabelas-resumo em Markdown.
Só biblioteca padrão. Casamento de municípios por código IBGE de 7 dígitos.
"""
import csv
import json
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from collections import defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DADOS = RAIZ / "pesquisa" / "dados"
SAIDA_INI = DADOS / "iniciativas"
SAIDA_TRAT = DADOS / "tratados"

MDA = ("https://www.gov.br/mda/pt-br/acesso-a-informacao/acoes-e-programas/programas-projetos-acoes-obras-e-atividades/"
       "cadastro-nacional-da-agricultura-familiar/")
FNDE = ("https://www.gov.br/fnde/pt-br/acesso-a-informacao/acoes-e-programas/programas/pnae/consultas/"
        "dados-agricultura-familiar-planilhas/")
BRUTOS = {
    "caf_2025_02.xlsx": MDA + "20250203RelatrioMensal.xlsx",          # extraído em 03/02/2025 (CAF + DAP)
    "caf_2026_10.xlsx": MDA + "transparencia/2026/setembro2026.xlsx",  # extraído em 01/10/2026 (só CAF)
    "pnae_af_2021.xlsx": FNDE + "Planilha2021_04_3_24.xlsx/@@download/file",
    "pnae_af_2022.xlsx": FNDE + "Planilha2022_04_3_24.xlsx/@@download/file",
}
IBGE_MUN = "https://servicodados.ibge.gov.br/api/v1/localidades/estados/51/municipios"

# Recorte analítico (sobre as Regiões Geográficas Imediatas do IBGE, 2017)
RECORTE = {
    "Cuiabá": "Baixada Cuiabana/Pantanal", "Cáceres": "Baixada Cuiabana/Pantanal",
    "Confresa - Vila Rica": "Araguaia", "Água Boa": "Araguaia", "Barra do Garças": "Araguaia",
}
NORTE_INTERMEDIARIA = "Sinop"

# ---------- leitura mínima de xlsx ----------
NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
RNS = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"


def xlsx_abas(caminho):
    z = zipfile.ZipFile(caminho)
    wb = ET.fromstring(z.read("xl/workbook.xml"))
    rels = {r.get("Id"): r.get("Target") for r in ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))}
    ss = []
    if "xl/sharedStrings.xml" in z.namelist():
        for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall(f"{NS}si"):
            ss.append("".join(t.text or "" for t in si.iter(f"{NS}t")))
    abas = {}
    for s in wb.find(f"{NS}sheets"):
        alvo = rels[s.get(f"{RNS}id")].lstrip("/")
        abas[s.get("name")] = (z, alvo if alvo.startswith("xl/") else "xl/" + alvo, ss)
    return abas


def _col(ref):
    n = 0
    for ch in re.match(r"[A-Z]+", ref).group():
        n = n * 26 + ord(ch) - 64
    return n - 1


def xlsx_linhas(aba):
    z, alvo, ss = aba
    for r in ET.fromstring(z.read(alvo)).iter(f"{NS}row"):
        vals = {}
        for c in r.findall(f"{NS}c"):
            v, t = c.find(f"{NS}v"), c.get("t")
            if t == "inlineStr":
                x = "".join(e.text or "" for e in c.iter(f"{NS}t"))
            elif v is None:
                continue
            else:
                x = ss[int(v.text)] if t == "s" else v.text
            vals[_col(c.get("r"))] = x
        if vals:
            yield [vals.get(k, "") for k in range(max(vals) + 1)]


# ---------- utilidades ----------
def num(x):
    try:
        return float(str(x).replace(",", "."))
    except ValueError:
        return 0.0


def baixar(brutos):
    brutos.mkdir(parents=True, exist_ok=True)
    for nome, url in BRUTOS.items():
        dest = brutos / nome
        if not dest.exists():
            print(f"baixando {nome} ...", file=sys.stderr)
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=300) as r:
                dest.write_bytes(r.read())
    dest = brutos / "ibge_municipios_mt.json"
    if not dest.exists():
        with urllib.request.urlopen(IBGE_MUN, timeout=120) as r:
            dest.write_bytes(r.read())


def bloco_mt(linhas, col_ibge, cols):
    """Linhas de MT de um bloco (UF na coluna col_ibge-1, IBGE em col_ibge)."""
    out = {}
    for r in linhas:
        if len(r) > col_ibge and r[col_ibge - 1] == "MT" and re.fullmatch(r"51\d{5}", r[col_ibge] or ""):
            out[r[col_ibge]] = {k: (r[i] if i < len(r) else "") for k, i in cols.items()}
    return out


def salvar(caminho, linhas):
    caminho.parent.mkdir(parents=True, exist_ok=True)
    campos = list(dict.fromkeys(k for l in linhas for k in l))
    with open(caminho, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=campos)
        w.writeheader()
        w.writerows(linhas)


# ---------- extração ----------
def extrair_caf(brutos):
    a25 = xlsx_abas(brutos / "caf_2025_02.xlsx")
    dap25 = bloco_mt(xlsx_linhas(a25["QTD DAP PF PJ"]), 1, {"municipio": 2, "dap_pf": 3})
    caf25 = bloco_mt(xlsx_linhas(a25["QTD CAF PF PJ"]), 1, {"municipio": 2, "caf_pf": 6})  # col 6 = Total
    a26 = xlsx_abas(brutos / "caf_2026_10.xlsx")
    ger = list(xlsx_linhas(a26["GERAL"]))
    caf26 = bloco_mt(ger, 1, {"municipio": 2, "caf_pf": 6})
    pj26 = bloco_mt(ger, 9, {"caf_pj": 11})
    gen = bloco_mt(xlsx_linhas(a26["GENERO E JOVENS"]), 1, {"mulheres": 3, "homens": 4})
    car = bloco_mt(xlsx_linhas(a26["CARACTERIZACAO"]), 1,
                   {"pnra": 3, "pncf": 4, "quilombola": 5, "indigena": 6, "outros_povos": 7})
    cods = sorted(set(dap25) | set(caf25) | set(caf26))
    linhas = []
    for c in cods:
        nome = (caf26.get(c) or caf25.get(c) or dap25.get(c))["municipio"]
        linhas.append({
            "cod_ibge": c, "municipio": nome,
            "dap_pf_2025_02": int(num(dap25.get(c, {}).get("dap_pf", 0))),
            "caf_pf_2025_02": int(num(caf25.get(c, {}).get("caf_pf", 0))),
            "caf_pf_2026_10": int(num(caf26.get(c, {}).get("caf_pf", 0))),
            "caf_pj_2026_10": int(num(pj26.get(c, {}).get("caf_pj", 0))),
            **{k: int(num(gen.get(c, {}).get(k, 0))) for k in ("mulheres", "homens")},
            **{k: int(num(car.get(c, {}).get(k, 0))) for k in ("pnra", "pncf", "quilombola", "indigena", "outros_povos")},
        })
    return linhas


def extrair_pnae(brutos):
    linhas = []
    for ano in (2021, 2022):
        for r in xlsx_linhas(xlsx_abas(brutos / f"pnae_af_{ano}.xlsx")[str(ano)]):
            if len(r) >= 9 and r[2] == "MT" and r[0] == str(ano):
                vt, vaf = num(r[3]), num(r[4])
                linhas.append({"ano": ano, "esfera": r[7], "cod_ibge": r[6], "entidade": r[1],
                               "valor_transferido": round(vt, 2), "valor_af": round(vaf, 2),
                               "pct_af_recalc": round(vaf / vt, 4) if vt else ""})
    return linhas


def regioes(brutos):
    d = json.loads((brutos / "ibge_municipios_mt.json").read_text(encoding="utf-8"))
    out = {}
    for m in d:
        im = m["regiao-imediata"]
        inter = im["regiao-intermediaria"]["nome"]
        rec = RECORTE.get(im["nome"]) or ("Norte" if inter == NORTE_INTERMEDIARIA else "Demais")
        out[str(m["id"])] = {"municipio_ibge": m["nome"], "regiao_imediata": im["nome"],
                             "regiao_intermediaria": inter, "recorte": rec}
    return out


def ler_censo():
    def ler(nome):
        with open(DADOS / "ibge" / f"{nome}.csv", encoding="utf-8") as f:
            return list(csv.DictReader(f))
    est, fin, ot = (ler("censo2017_municipios_mt_estab"), ler("censo2017_municipios_mt_financiados"),
                    ler("censo2017_municipios_mt_orientacao_tecnica"))
    T, ORI = "Tipologia", "Origem da orientação técnica recebida"
    c = defaultdict(dict)
    for r in est:
        if r["variavel"] == "Número de estabelecimentos agropecuários":
            c[r["local_id"]]["estab_af" if r[T] == "Agricultura familiar - sim" else
                             "estab_total" if r[T] == "Total" else "estab_naf"] = num(r["valor"])
            c[r["local_id"]]["municipio_censo"] = r["local"]
    for r in fin:
        if r[T] == "Agricultura familiar - sim":
            c[r["local_id"]]["fin_af"] = num(r["valor"])
    for r in ot:
        if r[T] == "Agricultura familiar - sim" and r[ORI] in ("Recebe", "Governo (federal, estadual ou municipal)"):
            c[r["local_id"]]["ater_af" if r[ORI] == "Recebe" else "ater_gov_af"] = num(r["valor"])
    return c


# ---------- estatística ----------
def pearson(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    sx = sum((x - mx) ** 2 for x in xs) ** .5
    sy = sum((y - my) ** 2 for y in ys) ** .5
    return sxy / (sx * sy) if sx and sy else float("nan")


def ranks(v):
    o = sorted(range(len(v)), key=lambda i: v[i])
    r = [0.0] * len(v)
    i = 0
    while i < len(o):
        j = i
        while j + 1 < len(o) and v[o[j + 1]] == v[o[i]]:
            j += 1
        for k in range(i, j + 1):
            r[o[k]] = (i + j) / 2 + 1
        i = j + 1
    return r


def spearman(xs, ys):
    return pearson(ranks(xs), ranks(ys))


def f(x, d=1, pct=False):
    if x == "" or x is None:
        return "–"
    s = f"{x * 100 if pct else x:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return s + ("%" if pct else "")


def tabela(cab, linhas):
    out = ["| " + " | ".join(cab) + " |", "|" + "---|" * len(cab)]
    return "\n".join(out + ["| " + " | ".join(map(str, l)) + " |" for l in linhas]) + "\n"


def main():
    brutos = Path(sys.argv[sys.argv.index("--brutos") + 1]) if "--brutos" in sys.argv \
        else Path.home() / ".cache" / "hackathon-iniciativas"
    baixar(brutos)
    caf = extrair_caf(brutos)
    pnae = extrair_pnae(brutos)
    reg = regioes(brutos)
    salvar(SAIDA_INI / "caf_municipios_mt.csv", caf)
    salvar(SAIDA_INI / "pnae_af_entidades_mt.csv", pnae)
    salvar(SAIDA_INI / "regioes_ibge_mt.csv", [{"cod_ibge": k, **v} for k, v in sorted(reg.items())])

    censo = ler_censo()
    cafd = {r["cod_ibge"]: r for r in caf}
    pn = defaultdict(dict)
    for r in pnae:
        if r["esfera"] == "MUNICIPAL":
            pn[r["cod_ibge"]][r["ano"]] = r
    sicor = {}
    sp = SAIDA_TRAT / "municipios_mt_sicor_vs_censo.csv"
    if sp.exists():
        with open(sp, encoding="utf-8") as fh:
            for r in csv.DictReader(fh):
                cod = r.get("cod_ibge") or r.get("codigo_ibge") or r.get("local_id") or ""
                if cod:
                    sicor[cod] = r

    linhas, sem_censo = [], []
    for cod, rg in sorted(reg.items()):
        c = censo.get(cod)
        if not c or not c.get("estab_af"):
            sem_censo.append(rg["municipio_ibge"])
            continue
        af = c["estab_af"]
        k = cafd.get(cod, {})
        caf25 = k.get("caf_pf_2025_02", 0) + k.get("dap_pf_2025_02", 0)
        caf26 = k.get("caf_pf_2026_10", 0)
        p22, p21 = pn[cod].get(2022, {}), pn[cod].get(2021, {})
        row = {
            "cod_ibge": cod, "municipio": rg["municipio_ibge"], "recorte": rg["recorte"],
            "regiao_imediata": rg["regiao_imediata"], "regiao_intermediaria": rg["regiao_intermediaria"],
            "estab_af_2017": int(af), "estab_total_2017": int(c.get("estab_total", 0)),
            "taxa_credito_af_2017": round(c.get("fin_af", 0) / af, 4),
            "ater_af_2017": round(c.get("ater_af", 0) / af, 4),
            "ater_gov_af_2017": round(c.get("ater_gov_af", 0) / af, 4),
            "cob_caf_dap_2025_02": round(caf25 / af, 4),          # ESTIMATIVA: denominador de 2017
            "cob_caf_2026_10": round(caf26 / af, 4),              # ESTIMATIVA: denominador de 2017
            "caf_pf_2026_10": caf26,
            "pct_mulheres_caf_2026": round(k["mulheres"] / (k["mulheres"] + k["homens"]), 4)
            if k.get("mulheres", 0) + k.get("homens", 0) else "",
            "pct_pnra_caf_2026": round(k["pnra"] / caf26, 4) if caf26 else "",
            "pct_povos_trad_caf_2026": round((k["quilombola"] + k["indigena"] + k["outros_povos"]) / caf26, 4) if caf26 else "",
            "caf_pj_por_mil_af": round(1000 * k.get("caf_pj_2026_10", 0) / af, 2),
            "pnae_pct_af_2022": p22.get("pct_af_recalc", ""),
            "pnae_pct_af_2021": p21.get("pct_af_recalc", ""),
            "pnae_rs_af_2022_por_estab_af": round(p22["valor_af"] / af, 2) if p22 else "",
        }
        for kk, vv in sicor.get(cod, {}).items():
            if kk not in row and kk not in ("municipio",):
                row[f"sicor_{kk}"] = vv
        linhas.append(row)
    salvar(SAIDA_TRAT / "iniciativas_x_exclusao_municipios_mt.csv", linhas)

    # ---------- resumo ----------
    out = []
    p = out.append
    p(f"Municípios com Censo 2017 e estab. AF > 0: {len(linhas)}. Sem casamento com o Censo: {', '.join(sem_censo) or 'nenhum'}.\n")
    mets = [("ater_af_2017", "ATER (qualquer) 2017", True), ("ater_gov_af_2017", "ATER pública 2017", True),
            ("cob_caf_dap_2025_02", "Cobertura CAF+DAP fev/25", True), ("cob_caf_2026_10", "Cobertura CAF out/26", True),
            ("caf_pj_por_mil_af", "CAF-PJ por mil estab. AF", False), ("pnae_pct_af_2022", "PNAE % AF 2022", True),
            ("pct_mulheres_caf_2026", "% mulheres no CAF", True), ("pct_pnra_caf_2026", "% assentados no CAF", True)]
    base = [l for l in linhas if l["estab_af_2017"] >= 100]
    base.sort(key=lambda l: l["taxa_credito_af_2017"])
    q = len(base) // 4
    quarts = [("Q1 (menor acesso)", base[:q]), ("Q2", base[q:2 * q]), ("Q3", base[2 * q:3 * q]), ("Q4 (maior acesso)", base[3 * q:])]

    def media(g, k):
        v = [x[k] for x in g if x[k] != ""]
        return sum(v) / len(v) if v else ""

    def mediana(g, k):
        v = sorted(x[k] for x in g if x[k] != "")
        return v[len(v) // 2] if v else ""
    p(f"\n### Iniciativas por quartil de acesso ao crédito AF 2017 ({len(base)} municípios com ≥100 estab. AF; mediana)\n")
    p(tabela(["Quartil", "n", "Acesso crédito AF"] + [m[1] for m in mets],
             [[n, len(g), f(mediana(g, "taxa_credito_af_2017"), 1, True)] +
              [f(mediana(g, k), 1, pc) for k, _, pc in mets] for n, g in quarts]))
    p("\n### Correlação com a taxa de acesso ao crédito AF 2017 (mesmos municípios)\n")
    lin = []
    for k, nome, _ in mets:
        par = [(x["taxa_credito_af_2017"], x[k]) for x in base if x[k] != ""]
        xs, ys = [a for a, _ in par], [b for _, b in par]
        lin.append([nome, len(par), f(pearson(xs, ys), 2), f(spearman(xs, ys), 2)])
    p(tabela(["Iniciativa", "n", "Pearson r", "Spearman ρ"], lin))
    p("\n### Por recorte regional (todos os municípios; soma AF e médias ponderadas por estab. AF)\n")
    lin = []
    for rec in ["Baixada Cuiabana/Pantanal", "Araguaia", "Norte", "Demais"]:
        g = [x for x in linhas if x["recorte"] == rec]
        af = sum(x["estab_af_2017"] for x in g)
        w = lambda k: sum(x[k] * x["estab_af_2017"] for x in g if x[k] != "") / sum(  # noqa: E731
            x["estab_af_2017"] for x in g if x[k] != "")
        cafpf = sum(x["caf_pf_2026_10"] for x in g)
        pn22 = [x["pnae_pct_af_2022"] for x in g if x["pnae_pct_af_2022"] != ""]
        lin.append([rec, len(g), f(af, 0), f(w("taxa_credito_af_2017"), 1, True), f(w("ater_af_2017"), 1, True),
                    f(w("ater_gov_af_2017"), 1, True), f(w("cob_caf_dap_2025_02"), 1, True), f(cafpf / af, 1, True),
                    f(sum(x["caf_pj_por_mil_af"] * x["estab_af_2017"] for x in g) / af, 1),
                    f(sorted(pn22)[len(pn22) // 2], 1, True) if pn22 else "–",
                    f(sum(1 for v in pn22 if v >= .3) / len(pn22), 0, True) if pn22 else "–"])
    p(tabela(["Recorte", "Munic.", "Estab. AF", "Acesso crédito AF", "ATER", "ATER pública", "CAF+DAP fev/25",
              "CAF out/26", "CAF-PJ/mil AF", "PNAE %AF 2022 (mediana)", "% munic. PNAE ≥30%"], lin))

    # municípios esquecidos: Q1 de acesso e abaixo da mediana estadual em ≥3 de 4 iniciativas
    chaves = ["ater_gov_af_2017", "cob_caf_2026_10", "caf_pj_por_mil_af", "pnae_pct_af_2022"]
    med = {k: mediana(base, k) for k in chaves}
    esq = []
    for x in quarts[0][1]:
        baixos = [k for k in chaves if x[k] != "" and x[k] < med[k]]
        if len(baixos) >= 3:
            esq.append((x, baixos))
    p(f"\n### Municípios \"esquecidos\": quartil de menor acesso e abaixo da mediana em ≥3 de 4 iniciativas "
      f"(medianas: ATER pública {f(med['ater_gov_af_2017'], 1, True)}, CAF {f(med['cob_caf_2026_10'], 1, True)}, "
      f"CAF-PJ/mil {f(med['caf_pj_por_mil_af'], 1)}, PNAE {f(med['pnae_pct_af_2022'], 1, True)})\n")
    p(tabela(["Município", "Recorte", "Estab. AF", "Acesso crédito AF", "ATER pública", "CAF out/26", "CAF-PJ/mil",
              "PNAE %AF 2022"],
             [[x["municipio"], x["recorte"], x["estab_af_2017"], f(x["taxa_credito_af_2017"], 1, True),
               f(x["ater_gov_af_2017"], 1, True), f(x["cob_caf_2026_10"], 1, True), f(x["caf_pj_por_mil_af"], 1),
               f(x["pnae_pct_af_2022"], 1, True)] for x, _ in sorted(esq, key=lambda t: -t[0]["estab_af_2017"])]))
    tot = lambda k: sum(r[k] for r in caf)  # noqa: E731
    p(f"\nTotais MT (CAF): DAP PF fev/25 {tot('dap_pf_2025_02')}, CAF PF fev/25 {tot('caf_pf_2025_02')}, "
      f"CAF PF out/26 {tot('caf_pf_2026_10')}, CAF PJ out/26 {tot('caf_pj_2026_10')}, mulheres {tot('mulheres')}, "
      f"homens {tot('homens')}, PNRA {tot('pnra')}.\n")
    est = [r for r in pnae if r["esfera"] == "ESTADUAL"]
    for r in est:
        p(f"PNAE rede estadual MT {r['ano']}: transferido R$ {f(r['valor_transferido'], 0)}, AF R$ {f(r['valor_af'], 0)} "
          f"({f(r['pct_af_recalc'], 1, True) if r['pct_af_recalc'] != '' else '–'}).\n")
    if sicor:
        p(f"\nSICOR municipal (subagente A) encontrado e anexado: {len(sicor)} municípios.\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
