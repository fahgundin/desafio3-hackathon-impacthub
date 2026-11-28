#!/usr/bin/env python3
"""Gera tabelas-resumo (Markdown) a partir dos CSVs de scripts/coletar_dados_mt.py.

Uso: python3 scripts/analisar_dados_mt.py > pesquisa/dados/tratados/resumo_mt.md
"""
import csv
from collections import defaultdict
from pathlib import Path

D = Path(__file__).resolve().parent.parent / "pesquisa" / "dados"
IB = D / "ibge"

FAIXAS = [  # agrega os 20 grupos de área do IBGE em 6 faixas
    ("Sem área", ["Produtor sem área"]),
    ("Até 10 ha", ["Mais de 0 a menos de 0,1 ha", "De 0,1 a menos de 0,2 ha", "De 0,2 a menos de 0,5 ha",
                   "De 0,5 a menos de 1 ha", "De 1 a menos de 2 ha", "De 2 a menos de 3 ha",
                   "De 3 a menos de 4 ha", "De 4 a menos de 5 ha", "De 5 a menos de 10 ha"]),
    ("10 a 50 ha", ["De 10 a menos de 20 ha", "De 20 a menos de 50 ha"]),
    ("50 a 200 ha", ["De 50 a menos de 100 ha", "De 100 a menos de 200 ha"]),
    ("200 a 1.000 ha", ["De 200 a menos de 500 ha", "De 500 a menos de 1.000 ha"]),
    ("1.000 ha e mais", ["De 1.000 a menos de 2.500 ha", "De 2.500 a menos de 10.000 ha",
                         "De 2.500 ha e mais", "De 10.000 ha e mais"]),
]
FAIXA_DE = {g: f for f, gs in FAIXAS for g in gs}


def ler(nome):
    with open(IB / f"{nome}.csv", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def num(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return 0.0  # "-", "X" (sigilo), "..." viram 0


def fmt(x, dec=0):
    return f"{x:,.{dec}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def pct(a, b):
    return f"{100 * a / b:.1f}%".replace(".", ",") if b else "–"


def tabela(cab, linhas):
    out = ["| " + " | ".join(cab) + " |", "|" + "---|" * len(cab)]
    out += ["| " + " | ".join(str(c) for c in l) + " |" for l in linhas]
    return "\n".join(out) + "\n"


def filtra(rows, **kw):
    return [r for r in rows if all(r.get(k) == v for k, v in kw.items())]


def main():
    out = []
    p = out.append
    est = ler("censo2017_estab_area_por_grupo_area_atividade")
    fin = ler("censo2017_financiados_por_grupo_area_programa")
    A, T, ATV = "Grupos de área total", "Tipologia", "Grupos de atividade econômica"
    EST, AREA = "Número de estabelecimentos agropecuários", "Área dos estabelecimentos agropecuários"
    PROG = "Recursos provenientes de programas governamentais de crédito"

    # 1. Visão geral: AF x não AF, MT x BR
    p("## 1. Estabelecimentos, área e acesso a financiamento (Censo Agro 2017)\n")
    lin = []
    for loc in ["Mato Grosso", "Brasil"]:
        for tip in ["Total", "Agricultura familiar - sim", "Agricultura familiar - não"]:
            b = {A: "Total", ATV: "Total", T: tip, "local": loc}
            n = num(filtra(est, variavel=EST, **b)[0]["valor"])
            ar = num(filtra(est, variavel=AREA, **b)[0]["valor"])
            f = num(filtra(fin, **{A: "Total", T: tip, PROG: "Total", "local": loc})[0]["valor"])
            pr = num(filtra(fin, **{A: "Total", T: tip, "local": loc,
                                    PROG: "São provenientes de programas de crédito - Programa Nacional de Fortalecimento da Agricultura Familiar (PRONAF)"})[0]["valor"])
            lin.append([loc, tip.replace("Agricultura familiar - ", "AF: "), fmt(n), fmt(ar), fmt(ar / n, 1),
                        fmt(f), pct(f, n), fmt(n - f), fmt(pr)])
    p(tabela(["Local", "Tipologia", "Estabelecimentos", "Área (ha)", "Área média (ha)",
              "Obtiveram financ.", "% com financ.", "Sem financ.", "Via Pronaf"], lin))

    # 2. Por faixa de área em MT
    for loc in ["Mato Grosso", "Brasil"]:
        p(f"\n## 2{'a' if loc == 'Mato Grosso' else 'b'}. Acesso a financiamento por tamanho — {loc} (2017)\n")
        agg = defaultdict(lambda: [0.0, 0.0, 0.0, 0.0])
        for r in filtra(est, local=loc, **{ATV: "Total", T: "Total"}):
            fx = FAIXA_DE.get(r[A])
            if fx:
                agg[fx][0 if r["variavel"] == EST else 1] += num(r["valor"])
        for r in filtra(fin, local=loc, **{T: "Total"}):
            fx = FAIXA_DE.get(r[A])
            if fx and r[PROG] == "Total":
                agg[fx][2] += num(r["valor"])
            if fx and "PRONAF" in r[PROG]:
                agg[fx][3] += num(r["valor"])
        tn = sum(v[0] for v in agg.values())
        ta = sum(v[1] for v in agg.values())
        p(tabela(["Faixa", "Estabelecimentos", "% estab.", "% da área", "Com financ.", "% com financ.", "Via Pronaf"],
                 [[fx, fmt(v[0]), pct(v[0], tn), pct(v[1], ta), fmt(v[2]), pct(v[2], v[0]), fmt(v[3])]
                  for fx, _ in FAIXAS for v in [agg[fx]]]))

    # 3. Por ramo de atividade em MT
    p("\n## 3. Ramos de atividade em MT — estabelecimentos e acesso (2017)\n")
    fca = ler("censo2017_financiados_por_condicao_atividade")
    COND = "Condição do produtor em relação às terras"
    lin = []
    for r in filtra(est, local="Mato Grosso", variavel=EST, **{A: "Total", T: "Total"}):
        if r[ATV] == "Total":
            continue
        n = num(r["valor"])
        ar = num(filtra(est, local="Mato Grosso", variavel=AREA, **{A: "Total", T: "Total", ATV: r[ATV]})[0]["valor"])
        f = num(filtra(fca, local="Mato Grosso", **{T: "Total", COND: "Total", ATV: r[ATV]})[0]["valor"])
        naf = num(filtra(est, local="Mato Grosso", variavel=EST, **{A: "Total", T: "Agricultura familiar - sim", ATV: r[ATV]})[0]["valor"])
        lin.append([r[ATV], fmt(n), pct(naf, n), fmt(ar), fmt(f), pct(f, n)])
    lin.sort(key=lambda l: -num(l[1].replace(".", "")))
    p(tabela(["Atividade principal", "Estabelecimentos", "% familiar", "Área (ha)", "Com financ.", "% com financ."], lin))

    # 4. Condição do produtor (posse da terra)
    p("\n## 4. Condição do produtor em relação à terra — MT (2017)\n")
    cs = ler("censo2017_estab_area_por_condicao_produtor_sexo")
    lin = []
    for r in filtra(cs, local="Mato Grosso", variavel=EST, **{T: "Total", "Sexo do produtor": "Total"}):
        if r[COND] == "Total":
            continue
        n = num(r["valor"])
        f = num(filtra(fca, local="Mato Grosso", **{T: "Total", COND: r[COND], ATV: "Total"})[0]["valor"])
        lin.append([r[COND], fmt(n), fmt(f), pct(f, n)])
    p(tabela(["Condição", "Estabelecimentos", "Com financ.", "% com financ."], lin))

    p("\n### Sexo do produtor — MT (2017)\n")
    lin = []
    for r in filtra(cs, local="Mato Grosso", variavel=EST, **{COND: "Total"}):
        if r["Sexo do produtor"] in ("Homens", "Mulheres"):
            lin.append([r[T], r["Sexo do produtor"], fmt(num(r["valor"]))])
    p(tabela(["Tipologia", "Sexo", "Estabelecimentos"], lin))

    # 5. Agentes e finalidade
    p("\n## 5. Quem financia e para quê — MT (2017)\n")
    ag = ler("censo2017_financiados_por_agente")
    AG = "Agente financeiro responsável pelo financiamento"
    lin = []
    for r in filtra(ag, local="Mato Grosso", **{T: "Total"}):
        fam = filtra(ag, local="Mato Grosso", **{T: "Agricultura familiar - sim", AG: r[AG]})[0]["valor"]
        lin.append([r[AG], fmt(num(r["valor"])), fmt(num(fam))])
    p(tabela(["Agente", "Estab. (total)", "Estab. (AF)"], lin))
    fi = ler("censo2017_financiados_por_finalidade_area")
    FI = "Finalidade do financiamento"
    lin = []
    for r in filtra(fi, local="Mato Grosso", **{T: "Total", A: "Total"}):
        fam = filtra(fi, local="Mato Grosso", **{T: "Agricultura familiar - sim", A: "Total", FI: r[FI]})[0]["valor"]
        lin.append([r[FI], fmt(num(r["valor"])), fmt(num(fam))])
    p(tabela(["Finalidade", "Estab. (total)", "Estab. (AF)"], lin))

    # 6. Motivos (Censo 2006)
    p("\n## 6. Motivos para não obter financiamento (Censo Agro 2006 — último publicado)\n")
    mo = ler("censo2006_motivo_nao_financiamento_af")
    MO, AFc = "Motivo da não obtenção do financiamento", "Agricultura familiar"
    for loc in ["Mato Grosso", "Brasil"]:
        lin = []
        tot = {af: num(filtra(mo, local=loc, **{MO: "Total", AFc: af})[0]["valor"]) for af in ["Total", "Agricultura familiar", "Não familiar"]}
        precisou = {af: tot[af] - num(filtra(mo, local=loc, **{MO: "Não precisou", AFc: af})[0]["valor"]) for af in tot}
        for r in filtra(mo, local=loc, **{AFc: "Total"}):
            row = [r[MO]]
            for af in ["Total", "Agricultura familiar", "Não familiar"]:
                v = num(filtra(mo, local=loc, **{MO: r[MO], AFc: af})[0]["valor"])
                row += [fmt(v), pct(v, tot[af]),
                        pct(v, precisou[af]) if r[MO] not in ("Total", "Não precisou") else "–"]
            lin.append(row)
        p(f"\n**{loc}** (\"% demanda\" = % entre os que *não* responderam \"não precisou\")\n")
        p(tabela(["Motivo", "Total", "%", "% demanda", "AF", "% AF", "% demanda AF",
                  "Não fam.", "% NF", "% demanda NF"], lin))

    p("\n### Motivos por faixa de área — MT (2006, % entre quem precisou)\n")
    ma = ler("censo2006_motivo_nao_financiamento_area_atividade")
    agg = defaultdict(lambda: defaultdict(float))
    for r in filtra(ma, local="Mato Grosso", **{ATV: "Total"}):
        fx = FAIXA_DE.get(r[A])
        if fx:
            agg[fx][r[MO]] += num(r["valor"])
    mot = ["Falta de garantia pessoal", "Não sabe como conseguir", "Burocracia",
           "Falta de pagamento do empréstimo anterior", "Medo de contrair dívidas", "Outro motivo"]
    lin = []
    for fx, _ in FAIXAS:
        d = agg[fx]
        dem = d["Total"] - d["Não precisou"]
        lin.append([fx, fmt(d["Total"]), pct(d["Não precisou"], d["Total"])] + [pct(d[m], dem) for m in mot])
    p(tabela(["Faixa", "Sem financ.", "Não precisou"] + mot, lin))

    p("\n### Motivos por condição do produtor — MT (2006, % entre quem precisou)\n")
    mc = ler("censo2006_motivo_nao_financiamento_condicao")
    lin = []
    for c in dict.fromkeys(r[COND] for r in mc):
        d = {r[MO]: num(r["valor"]) for r in filtra(mc, local="Mato Grosso", **{COND: c})}
        dem = d["Total"] - d["Não precisou"]
        lin.append([c, fmt(d["Total"]), pct(d["Não precisou"], d["Total"])] + [pct(d[m], dem) for m in mot])
    p(tabela(["Condição", "Sem financ.", "Não precisou"] + mot, lin))

    # 7. Municípios de MT
    p("\n## 7. Municípios de MT — menor taxa de acesso entre agricultores familiares (2017, mín. 300 estab. AF)\n")
    me = ler("censo2017_municipios_mt_estab")
    mf = ler("censo2017_municipios_mt_financiados")
    rows = []
    for r in filtra(me, variavel=EST, **{T: "Agricultura familiar - sim"}):
        n = num(r["valor"])
        f = num(filtra(mf, local_id=r["local_id"], **{T: "Agricultura familiar - sim"})[0]["valor"])
        nt = num(filtra(me, variavel=EST, local_id=r["local_id"], **{T: "Total"})[0]["valor"])
        if n >= 300:
            rows.append((f / n, r["local"], n, f, nt))
    rows.sort()
    cab = ["Município", "Estab. AF", "AF com financ.", "% AF com financ.", "Estab. total"]
    p(tabela(cab, [[m, fmt(n), fmt(f), pct(f, n), fmt(nt)] for t, m, n, f, nt in rows[:15]]))
    p("\n**Maior taxa de acesso (AF, mín. 300 estab.)**\n")
    p(tabela(cab, [[m, fmt(n), fmt(f), pct(f, n), fmt(nt)] for t, m, n, f, nt in rows[-10:][::-1]]))
    with open(D / "tratados" / "municipios_mt_acesso_credito_af.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["municipio", "estab_af", "estab_af_financiados", "taxa_af", "estab_total"])
        for r in filtra(me, variavel=EST, **{T: "Agricultura familiar - sim"}):
            n = num(r["valor"])
            f = num(filtra(mf, local_id=r["local_id"], **{T: "Agricultura familiar - sim"})[0]["valor"])
            nt = num(filtra(me, variavel=EST, local_id=r["local_id"], **{T: "Total"})[0]["valor"])
            w.writerow([r["local"], int(n), int(f), round(f / n, 4) if n else "", int(nt)])

    # 7b. Orientação técnica (ATER) x acesso
    ORI = "Origem da orientação técnica recebida"
    ot = ler("censo2017_orientacao_tecnica_por_area")
    p("\n## 7b. Orientação técnica recebida — AF (2017)\n")
    lin = []
    for loc in ["Mato Grosso", "Brasil"]:
        b = {T: "Agricultura familiar - sim", A: "Total", "local": loc}
        tot = num(filtra(ot, **b, **{ORI: "Total"})[0]["valor"])
        row = [loc, fmt(tot)]
        for o in ["Recebe", "Governo (federal, estadual ou municipal)", "Cooperativas", "Empresas integradoras", "Própria ou do próprio produtor"]:
            row.append(pct(num(filtra(ot, **b, **{ORI: o})[0]["valor"]), tot))
        lin.append(row)
    p(tabela(["Local", "Estab. AF", "Recebe (qualquer)", "Do governo", "De cooperativa", "De integradora", "Própria"], lin))

    p("\n### Municípios de MT: ATER x acesso ao crédito (AF)\n")
    mo_ = ler("censo2017_municipios_mt_orientacao_tecnica")
    pts = []
    for r in filtra(me, variavel=EST, **{T: "Agricultura familiar - sim"}):
        n = num(r["valor"])
        if n < 100:
            continue
        f = num(filtra(mf, local_id=r["local_id"], **{T: "Agricultura familiar - sim"})[0]["valor"])
        g = {o: num(filtra(mo_, local_id=r["local_id"], **{T: "Agricultura familiar - sim", ORI: o})[0]["valor"]) / n
             for o in ["Recebe", "Governo (federal, estadual ou municipal)", "Cooperativas"]}
        pts.append((r["local"], f / n, g))

    def corr(xs, ys):
        mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
        sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
        sx = sum((x - mx) ** 2 for x in xs) ** .5
        sy = sum((y - my) ** 2 for y in ys) ** .5
        return sxy / (sx * sy)
    ys = [y for _, y, _ in pts]
    lin = [[o, f"{corr([g[o] for _, _, g in pts], ys):.2f}".replace(".", ",")]
           for o in ["Recebe", "Governo (federal, estadual ou municipal)", "Cooperativas"]]
    p(f"Correlação de Pearson entre % de AF com orientação técnica e % de AF com financiamento, {len(pts)} municípios com 100 ou mais estab. AF:\n")
    p(tabela(["Origem da orientação", "r"], lin))
    qs = sorted(pts, key=lambda t: t[2]["Recebe"])
    k = len(qs) // 4
    for nome_q, grupo in [("25% com menos ATER", qs[:k]), ("25% com mais ATER", qs[-k:])]:
        p(f"- {nome_q}: ATER média {pct(sum(g['Recebe'] for _, _, g in grupo), len(grupo))}, "
          f"acesso ao crédito médio {pct(sum(y for _, y, _ in grupo), len(grupo))}\n")

    # 8. Produção: PAM e PPM
    p("\n## 8. Produção em MT — principais lavouras (PAM) e rebanhos (PPM)\n")
    pam = ler("pam_lavouras_mt")
    ano = max(r["periodo"] for r in pam if num(r["valor"]) > 0)
    PR = "Produto das lavouras temporárias e permanentes"
    vals = filtra(pam, periodo=ano, variavel="Valor da produção")
    tot = num(filtra(vals, **{PR: "Total"})[0]["valor"])
    top = sorted((r for r in vals if r[PR] != "Total"), key=lambda r: -num(r["valor"]))[:12]
    lin = []
    for r in top:
        q = filtra(pam, periodo=ano, variavel="Quantidade produzida", **{PR: r[PR]})[0]
        a = filtra(pam, periodo=ano, variavel="Área colhida", **{PR: r[PR]})[0]
        lin.append([r[PR], fmt(num(q["valor"])) + " " + q["unidade"], fmt(num(a["valor"])),
                    fmt(num(r["valor"]) / 1000), pct(num(r["valor"]), tot)])
    p(f"PAM {ano} (valor em R$ milhões):\n")
    p(tabela(["Produto", "Quantidade", "Área colhida (ha)", "Valor (R$ mi)", "% do valor"], lin))
    ppm = ler("ppm_rebanhos_mt")
    anop = max(r["periodo"] for r in ppm if num(r["valor"]) > 0)
    p(f"\nPPM {anop}:\n")
    p(tabela(["Rebanho", "Cabeças"], [[r["Tipo de rebanho"], fmt(num(r["valor"]))] for r in filtra(ppm, periodo=anop)]))

    # 9. Crédito rural contratado em MT (BCB/SICOR)
    with open(D / "bcb" / "sicor_mt_programa_subprograma.csv", encoding="utf-8") as fh:
        sic = list(csv.DictReader(fh))
    FIN = ["Custeio", "Investimento", "Comercializacao", "Industrializacao"]
    qtd = lambda r: sum(int(r[f"Qtd{k}"]) for k in FIN)  # noqa: E731
    val = lambda r: sum(float(r[f"Vl{k}"]) for k in FIN)  # noqa: E731

    def prog(r):
        n = r["nomePrograma"].upper()
        return "Pronaf" if n.startswith("PRONAF") else "Pronamp" if n.startswith("PRONAMP") else \
            "Sem programa" if n.startswith("SEM PROGRAMA") else "Outros programas"
    G = ["Pronaf", "Pronamp", "Sem programa", "Outros programas"]
    ag = defaultdict(lambda: [0, 0.0])
    for r in sic:
        ag[(r["AnoEmissao"], prog(r))][0] += qtd(r)
        ag[(r["AnoEmissao"], prog(r))][1] += val(r)
    anos = sorted({a for a, _ in ag})
    ult = max(r["AnoEmissao"] for r in sic)
    meses = max(r["MesEmissao"] for r in sic if r["AnoEmissao"] == ult)
    p(f"\n## 9. Crédito rural contratado em MT por programa — BCB/SICOR ({anos[0]}–{ult}; {ult} até o mês {meses})\n")
    lin = []
    for a in anos:
        tq = sum(ag[(a, g)][0] for g in G)
        tv = sum(ag[(a, g)][1] for g in G)
        lin.append([a, fmt(tq), fmt(tv / 1e9, 1)] + [
            f"{fmt(ag[(a, g)][0])} ({pct(ag[(a, g)][0], tq)}) · R$ {fmt(ag[(a, g)][1] / 1e9, 2)} bi ({pct(ag[(a, g)][1], tv)})"
            for g in G] + [fmt(ag[(a, 'Pronaf')][1] / max(ag[(a, 'Pronaf')][0], 1) / 1e3)])
    p(tabela(["Ano", "Contratos", "R$ bi"] + G + ["Pronaf: R$ mil/contrato"], lin))
    sp = defaultdict(lambda: defaultdict(lambda: [0, 0.0]))
    for r in sic:
        if prog(r) == "Pronaf":
            sp[r["nomeSubPrograma"].strip()][r["AnoEmissao"]][0] += qtd(r)
            sp[r["nomeSubPrograma"].strip()][r["AnoEmissao"]][1] += val(r)
    p("\n### Pronaf em MT por linha (número de contratos)\n")
    top = sorted(sp, key=lambda k: -sum(v[0] for v in sp[k].values()))[:10]
    p(tabela(["Linha"] + anos, [[k] + [fmt(sp[k][a][0]) for a in anos] for k in top]))

    print("\n".join(out))


if __name__ == "__main__":
    main()
