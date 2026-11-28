#!/usr/bin/env python3
"""Resume os CSVs agregados do SICOR/MDCR (pesquisa/dados/sicor-*.csv) em tabelas Markdown.

Só lê de pesquisa/dados/ e imprime na saída padrão. Uso:
  python scripts/sicor-analisar-mdcr.py > pesquisa/dados/sicor-resumo.md

Grupos de programa: PRONAF (cd_programa 0001), PRONAMP (0050), SEM PROGRAMA (0999) e OUTROS.
Safra = julho a junho. Safras incompletas são marcadas com * na saída.
"""
import csv
import sys
from collections import defaultdict
from pathlib import Path

DADOS = Path(__file__).resolve().parent.parent / "pesquisa" / "dados"
FIN = ["custeio", "investimento", "comercializacao", "industrializacao"]
REGIOES = ["NORTE", "NORDESTE", "SUDESTE", "SUL", "CENTRO-OESTE"]


def grupo(cd):
    return {"0001": "PRONAF", "0050": "PRONAMP", "0999": "SEM PROGRAMA"}.get(cd, "OUTROS")


def carregar():
    linhas = []
    with open(DADOS / "sicor-uf-programa-safra.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            for k in r:
                if k.startswith(("qtd_", "vl_")):
                    r[k] = float(r[k])
            r["grupo"] = grupo(r["cd_programa"])
            r["qtd"] = sum(r["qtd_" + x] for x in FIN)
            r["vl"] = sum(r["vl_" + x] for x in FIN)
            linhas.append(r)
    return linhas


def bi(x):
    return f"{x / 1e9:,.1f}".replace(",", "X").replace(".", ",").replace("X", ".")


def mil(x):
    return f"{x / 1e3:,.0f}".replace(",", ".")


def num(x, d=0):
    return f"{x:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def pct(a, b):
    return f"{100 * a / b:.1f}".replace(".", ",") + "%" if b else "-"


def tabela(cab, linhas):
    print("| " + " | ".join(cab) + " |")
    print("|" + "---|" * len(cab))
    for l in linhas:
        print("| " + " | ".join(str(c) for c in l) + " |")
    print()


def soma(linhas, chave, filtro=lambda r: True):
    d = defaultdict(lambda: [0.0, 0.0])
    for r in linhas:
        if filtro(r):
            k = chave(r)
            d[k][0] += r["qtd"]
            d[k][1] += r["vl"]
    return d


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    L = carregar()
    safras_reais = sorted({r["safra"] for r in L})
    parcial = safras_reais[-1]  # safra em curso: só até o mês final da extração (jul a out/2026)
    for r in L:
        if r["safra"] == parcial:
            r["safra"] = parcial + "*"
    safras = sorted({r["safra"] for r in L})
    ultima = safras[-2]  # última safra completa
    print(f"# Resumo MDCR/SICOR (gerado por sicor-analisar-mdcr.py). Safras: {', '.join(safras)}\n")

    print("## 1. Total, Pronaf, Pronamp, sem programa e outros por safra (contratos e R$ bi)\n")
    t = soma(L, lambda r: (r["safra"], r["grupo"]))
    tot = soma(L, lambda r: r["safra"])
    rows = []
    for s in safras:
        for g in ["PRONAF", "PRONAMP", "SEM PROGRAMA", "OUTROS"]:
            q, v = t[(s, g)]
            rows.append([s, g, mil(q), bi(v), pct(q, tot[s][0]), pct(v, tot[s][1]),
                         f"{v / q / 1e3:,.0f}".replace(",", ".") if q else "-"])
        rows.append([s, "**TOTAL**", mil(tot[s][0]), bi(tot[s][1]), "100%", "100%",
                     f"{tot[s][1] / tot[s][0] / 1e3:,.0f}".replace(",", ".")])
    tabela(["safra", "grupo", "contratos (mil)", "valor (R$ bi)", "% contratos", "% valor", "ticket médio (R$ mil)"], rows)

    print("## 2. Finalidade por safra: Pronaf x demais (R$ bi e contratos em mil)\n")
    rows = []
    for s in safras:
        for nome, flt in [("PRONAF", lambda r: r["grupo"] == "PRONAF"), ("NAO PRONAF", lambda r: r["grupo"] != "PRONAF")]:
            sub = [r for r in L if r["safra"] == s and flt(r)]
            linha = [s, nome]
            for x in FIN:
                linha += [mil(sum(r["qtd_" + x] for r in sub)), bi(sum(r["vl_" + x] for r in sub))]
            rows.append(linha)
    cab = ["safra", "grupo"]
    for x in FIN:
        cab += [f"{x} (mil)", f"{x} (R$ bi)"]
    tabela(cab, rows)

    print("## 3. Atividade (1 = agrícola, 2 = pecuária) por safra: Pronaf x demais\n")
    rows = []
    for s in safras:
        for at in ["1", "2"]:
            for nome, flt in [("PRONAF", lambda r: r["grupo"] == "PRONAF"), ("NAO PRONAF", lambda r: r["grupo"] != "PRONAF")]:
                sub = [r for r in L if r["safra"] == s and r["atividade"] == at and flt(r)]
                q, v = sum(r["qtd"] for r in sub), sum(r["vl"] for r in sub)
                rows.append([s, at, nome, mil(q), bi(v), f"{v / q / 1e3:,.0f}".replace(",", ".") if q else "-"])
    tabela(["safra", "atividade", "grupo", "contratos (mil)", "valor (R$ bi)", "ticket (R$ mil)"], rows)

    print("## 4. Grande Região por safra: total, Pronaf e participação\n")
    rows = []
    for s in safras:
        for rg in REGIOES:
            qt, vt = soma(L, lambda r: 1, lambda r: r["safra"] == s and r["regiao"] == rg)[1]
            qp, vp = soma(L, lambda r: 1, lambda r: r["safra"] == s and r["regiao"] == rg and r["grupo"] == "PRONAF")[1]
            rows.append([s, rg, mil(qt), bi(vt), mil(qp), bi(vp), pct(qp, qt), pct(vp, vt),
                         f"{vp / qp / 1e3:,.0f}".replace(",", ".") if qp else "-",
                         f"{(vt - vp) / (qt - qp) / 1e3:,.0f}".replace(",", ".") if qt - qp else "-"])
    tabela(["safra", "região", "contratos total (mil)", "valor total (R$ bi)", "contratos Pronaf (mil)",
            "valor Pronaf (R$ bi)", "Pronaf % contratos", "Pronaf % valor", "ticket Pronaf (R$ mil)",
            "ticket demais (R$ mil)"], rows)

    print("## 5. Concentração por região (participação no valor), por safra\n")
    rows = []
    for s in safras:
        vt = tot[s][1]
        vp_tot = t[(s, "PRONAF")][1]
        linha = [s]
        for rg in REGIOES:
            v = soma(L, lambda r: 1, lambda r: r["safra"] == s and r["regiao"] == rg)[1][1]
            linha.append(pct(v, vt))
        for rg in REGIOES:
            v = soma(L, lambda r: 1, lambda r: r["safra"] == s and r["regiao"] == rg and r["grupo"] == "PRONAF")[1][1]
            linha.append(pct(v, vp_tot))
        rows.append(linha)
    tabela(["safra"] + [f"{r} (total)" for r in REGIOES] + [f"{r} (Pronaf)" for r in REGIOES], rows)

    print(f"## 6. UF na última safra completa, {ultima} (resumo: valor e contratos, total e Pronaf)\n")
    ufs = sorted({r["uf"] for r in L if r["safra"] == ultima})
    rows = []
    for uf in ufs:
        qt, vt = soma(L, lambda r: 1, lambda r: r["safra"] == ultima and r["uf"] == uf)[1]
        qp, vp = soma(L, lambda r: 1, lambda r: r["safra"] == ultima and r["uf"] == uf and r["grupo"] == "PRONAF")[1]
        rows.append((vt, [uf, mil(qt), bi(vt), mil(qp), bi(vp), pct(vp, vt), pct(qp, qt)]))
    rows.sort(key=lambda x: -x[0])
    tabela(["UF", "contratos total (mil)", "valor total (R$ bi)", "contratos Pronaf (mil)", "valor Pronaf (R$ bi)",
            "Pronaf % valor", "Pronaf % contratos"], [r[1] for r in rows])
    vt_all = tot[ultima][1]
    vp_all = t[(ultima, "PRONAF")][1]
    for nome, base, flt in [("valor total", vt_all, lambda r: True), ("valor Pronaf", vp_all, lambda r: r["grupo"] == "PRONAF")]:
        por_uf = sorted(soma(L, lambda r: r["uf"], lambda r: r["safra"] == ultima and flt(r)).items(), key=lambda x: -x[1][1])
        acum, partes = 0, []
        for i, (uf, (q, v)) in enumerate(por_uf[:10], 1):
            acum += v
            if i in (1, 3, 5, 10):
                partes.append(f"{i} maiores ({', '.join(u for u, _ in por_uf[:i])}) = {pct(acum, base)}")
        print(f"Concentração do {nome} por UF (safra {ultima}): " + "; ".join(partes) + ".\n")
    ss = soma(L, lambda r: 1, lambda r: r["safra"] == ultima and r["regiao"] in ("SUL", "SUDESTE"))[1]
    print(f"Sul + Sudeste na safra {ultima}: {pct(ss[1], vt_all)} do valor total e {pct(ss[0], tot[ultima][0])} dos contratos.\n")

    print(f"## 7. Subprogramas do Pronaf por safra (contratos em mil, R$ bi)\n")
    rows = []
    for s in safras:
        d = soma(L, lambda r: r["subprograma"], lambda r: r["safra"] == s and r["grupo"] == "PRONAF")
        for k, (q, v) in sorted(d.items(), key=lambda x: -x[1][1]):
            rows.append([s, k, mil(q), bi(v), num(v / q / 1e3, 1) if q else "-"])
    tabela(["safra", "subprograma", "contratos (mil)", "valor (R$ bi)", "ticket (R$ mil)"], rows)

    print(f"## 8. Programas (todos) por safra\n")
    rows = []
    for s in safras:
        d = soma(L, lambda r: (r["cd_programa"], r["programa"]), lambda r: r["safra"] == s)
        for k, (q, v) in sorted(d.items(), key=lambda x: -x[1][1])[:8]:
            rows.append([s, k[0], k[1], mil(q), bi(v)])
    tabela(["safra", "cd", "programa", "contratos (mil)", "valor (R$ bi)"], rows)

    print("## 9. Faixa de valor do contrato: Pronaf x demais (participação em contratos e em valor)\n")
    FX = []
    with open(DADOS / "sicor-faixa-programa-safra.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            for k in r:
                if k.startswith(("qtd_", "vl_")):
                    r[k] = float(r[k])
            r["qtd"] = sum(r["qtd_" + x] for x in FIN)
            r["vl"] = sum(r["vl_" + x] for x in FIN)
            r["grupo"] = "PRONAF" if r["cd_programa"] == "0001" else "DEMAIS"
            FX.append(r)
    for s_ in sorted({r["safra"] for r in FX}):
        if s_ not in (ultima, safras[0]):
            continue
        for g in ("PRONAF", "DEMAIS"):
            sub = [r for r in FX if r["safra"] == s_ and r["grupo"] == g]
            tq_, tv_ = sum(r["qtd"] for r in sub), sum(r["vl"] for r in sub)
            d = defaultdict(lambda: [0.0, 0.0])
            for r in sub:
                d[(int(r["idx_faixa"]), r["faixa"])][0] += r["qtd"]
                d[(int(r["idx_faixa"]), r["faixa"])][1] += r["vl"]
            print(f"Safra {s_}, {g}: {mil(tq_)} mil contratos, R$ {bi(tv_)} bi\n")
            acq = acv = 0
            rows = []
            for k, (a, b) in sorted(d.items()):
                acq += a
                acv += b
                rows.append([k[1], mil(a), pct(a, tq_), bi(b), pct(b, tv_), pct(acq, tq_), pct(acv, tv_)])
            tabela(["faixa (R$)", "contratos (mil)", "% contratos", "valor (R$ bi)", "% valor", "% contratos acum.", "% valor acum."], rows)


if __name__ == "__main__":
    main()
