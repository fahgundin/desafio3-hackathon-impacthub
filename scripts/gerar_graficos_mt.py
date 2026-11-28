#!/usr/bin/env python3
"""Gera os gráficos (SVG estático) das análises de MT.

Uso: python3 scripts/gerar_graficos_mt.py
Lê:  pesquisa/dados/ibge/*.csv, pesquisa/dados/bcb/sicor_ufs_pronaf_anual.csv,
     pesquisa/dados/mda/cobertura_caf_por_uf.csv
Grava: pesquisa/analises/graficos/*.svg
Cada SVG traz título, subtítulo e rodapé com a fonte. Passar o mouse sobre
uma marca mostra o valor (tooltip nativo via <title>).
Paleta: referência validada da skill dataviz (azul/laranja; textos em tinta neutra).
"""
import csv
import html
from collections import defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
D = RAIZ / "pesquisa" / "dados"
OUT = RAIZ / "pesquisa" / "analises" / "graficos"

SURF, TXT, TXT2, GRID = "#ffffff", "#191919", "#666666", "#e6e6e6"
S1, S2, S3, MUTED = "#257de0", "#f47230", "#00b894", "#b6d5f8"  # série 1, série 2, contexto
FONT = "font-family:system-ui,-apple-system,'Segoe UI',Roboto,sans-serif"


def ler(p):
    with open(p, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def num(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return 0.0


def br(x, dec=1):
    return f"{x:,.{dec}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def esc(s):
    return html.escape(str(s))


class SVG:
    def __init__(self, w, h, titulo, subtitulo, fonte):
        self.w, self.h, self.el = w, h, []
        self.titulo, self.fonte = titulo, fonte
        self.add(f'<rect width="{w}" height="{h}" fill="{SURF}"/>')
        self.text(24, 34, titulo, size=18, weight=600)
        self.text(24, 56, subtitulo, size=13, color=TXT2)
        self.text(24, h - 16, "Fonte: " + fonte, size=11, color=TXT2)

    def add(self, s):
        self.el.append(s)

    def text(self, x, y, s, size=12, color=TXT, anchor="start", weight=400):
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{color}" '
                 f'text-anchor="{anchor}" font-weight="{weight}">{esc(s)}</text>')

    def rect(self, x, y, w, h, fill, tip):
        w, h = max(w, 0.5), max(h, 0.5)
        self.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="2" '
                 f'fill="{fill}"><title>{esc(tip)}</title></rect>')

    def line(self, x1, y1, x2, y2, color=GRID, width=1, dash=""):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
                 f'stroke="{color}" stroke-width="{width}"{d}/>')

    def legenda(self, x, y, itens):
        for nome, cor in itens:
            self.add(f'<rect x="{x}" y="{y - 10}" width="12" height="12" rx="2" fill="{cor}"/>')
            self.text(x + 18, y, nome, size=12)
            x += 30 + 7.5 * len(nome)

    def salvar(self, nome):
        OUT.mkdir(parents=True, exist_ok=True)
        body = "\n".join(self.el)
        (OUT / nome).write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" '
            f'width="{self.w}" height="{self.h}" role="img" style="{FONT}">\n'
            f'<title>{esc(self.titulo)}</title>\n<desc>Fonte: {esc(self.fonte)}</desc>\n'
            f'{body}\n</svg>\n', encoding="utf-8")
        print("gerado", nome)


def barras_h(nome, titulo, subtitulo, fonte, cats, series, fmt=lambda v: br(v) + "%", vmax=None):
    """Barras horizontais; series = [(nome, cor, [valores])]."""
    n_s = len(series)
    bh, gap = 14, 2
    grupo = n_s * bh + (n_s - 1) * gap + 14
    esq = 24 + max(len(c) for c in cats) * 6.6 + 12
    larg = 820
    top = 96 if n_s > 1 else 80
    h = top + grupo * len(cats) + 50
    s = SVG(larg, h, titulo, subtitulo, fonte)
    if n_s > 1:
        s.legenda(24, 80, [(n, c) for n, c, _ in series])
    vmax = vmax or max(v for _, _, vs in series for v in vs) * 1.15
    area = larg - esq - 70
    for i, c in enumerate(cats):
        y0 = top + i * grupo
        s.text(esq - 10, y0 + (n_s * bh + (n_s - 1) * gap) / 2 + 4, c, anchor="end")
        for j, (sn, cor, vs) in enumerate(series):
            y = y0 + j * (bh + gap)
            w = area * vs[i] / vmax
            s.rect(esq, y, w, bh, cor, f"{c} — {sn}: {fmt(vs[i])}")
            s.text(esq + w + 6, y + bh - 3, fmt(vs[i]), size=11, color=TXT2 if n_s > 1 else TXT)
    s.line(esq, top - 6, esq, top + grupo * len(cats) - 10, color="#bdbdbd")
    s.salvar(nome)


def barras_v(nome, titulo, subtitulo, fonte, cats, series, fmt=lambda v: br(v) + "%"):
    n_s = len(series)
    larg, h = 820, 420
    esq, dir_, top, base = 60, 24, 100, h - 80
    s = SVG(larg, h, titulo, subtitulo, fonte)
    s.legenda(24, 82, [(n, c) for n, c, _ in series])
    vmax = max(v for _, _, vs in series for v in vs) * 1.15
    for t in range(0, int(vmax) + 1, 10):
        y = base - (base - top) * t / vmax
        s.line(esq, y, larg - dir_, y)
        s.text(esq - 8, y + 4, f"{t}%", size=11, color=TXT2, anchor="end")
    gw = (larg - esq - dir_) / len(cats)
    bw = min(34, (gw - 24) / n_s)
    for i, c in enumerate(cats):
        x0 = esq + i * gw + (gw - n_s * bw - (n_s - 1) * 2) / 2
        for j, (sn, cor, vs) in enumerate(series):
            x = x0 + j * (bw + 2)
            hh = (base - top) * vs[i] / vmax
            s.rect(x, base - hh, bw, hh, cor, f"{c} — {sn}: {fmt(vs[i])}")
            s.text(x + bw / 2, base - hh - 5, fmt(vs[i]), size=10, color=TXT2, anchor="middle")
        s.text(esq + i * gw + gw / 2, base + 18, c, size=11, anchor="middle")
    s.line(esq, base, larg - dir_, base, color="#bdbdbd")
    s.salvar(nome)


FAIXAS = [("Até 10 ha", ["Mais de 0 a menos de 0,1 ha", "De 0,1 a menos de 0,2 ha", "De 0,2 a menos de 0,5 ha",
                         "De 0,5 a menos de 1 ha", "De 1 a menos de 2 ha", "De 2 a menos de 3 ha",
                         "De 3 a menos de 4 ha", "De 4 a menos de 5 ha", "De 5 a menos de 10 ha"]),
          ("10 a 50 ha", ["De 10 a menos de 20 ha", "De 20 a menos de 50 ha"]),
          ("50 a 200 ha", ["De 50 a menos de 100 ha", "De 100 a menos de 200 ha"]),
          ("200 a 1.000 ha", ["De 200 a menos de 500 ha", "De 500 a menos de 1.000 ha"]),
          ("1.000 ha ou mais", ["De 1.000 a menos de 2.500 ha", "De 2.500 a menos de 10.000 ha",
                                "De 2.500 ha e mais", "De 10.000 ha e mais"])]
A, T, ATV = "Grupos de área total", "Tipologia", "Grupos de atividade econômica"
EST = "Número de estabelecimentos agropecuários"


def g1_area():
    est = ler(D / "ibge" / "censo2017_estab_area_por_grupo_area_atividade.csv")
    fin = ler(D / "ibge" / "censo2017_financiados_por_grupo_area_programa.csv")
    PROG = "Recursos provenientes de programas governamentais de crédito"
    series = []
    for loc, cor in [("Mato Grosso", S1), ("Brasil", S2)]:
        vals = []
        for _, gs in FAIXAS:
            n = sum(num(r["valor"]) for r in est if r["local"] == loc and r["variavel"] == EST
                    and r[T] == "Total" and r[ATV] == "Total" and r[A] in gs)
            f = sum(num(r["valor"]) for r in fin if r["local"] == loc and r[T] == "Total"
                    and r[PROG] == "Total" and r[A] in gs)
            vals.append(100 * f / n)
        series.append((loc, cor, vals))
    barras_v("01-acesso-por-tamanho.svg", "Quanto maior a propriedade, maior o acesso ao crédito",
             "% de estabelecimentos que obtiveram financiamento em 2017, por área total",
             "IBGE, Censo Agropecuário 2017 (SIDRA 6754 e 6895) [2017-ibge-censo-agropecuario]",
             [f for f, _ in FAIXAS], series)


def g2_motivos():
    mo = ler(D / "ibge" / "censo2006_motivo_nao_financiamento_af.csv")
    MO, AF = "Motivo da não obtenção do financiamento", "Agricultura familiar"
    mot = ["Burocracia", "Outro motivo", "Medo de contrair dívidas", "Falta de pagamento do empréstimo anterior",
           "Falta de garantia pessoal", "Não sabe como conseguir"]
    rot = ["Burocracia", "Outro motivo", "Medo de dívida", "Inadimplência anterior", "Falta de garantia",
           "Não sabe como conseguir"]
    series = []
    for loc, cor in [("Mato Grosso", S1), ("Brasil", S2)]:
        d = {r[MO]: num(r["valor"]) for r in mo if r["local"] == loc and r[AF] == "Total"}
        dem = d["Total"] - d["Não precisou"]
        series.append((loc, cor, [100 * d[m] / dem for m in mot]))
    barras_h("02-motivos-nao-obtencao.svg", "Em MT, a burocracia é o principal motivo",
             "Motivo de não ter obtido financiamento, % entre quem precisava (exclui \"não precisou\"), 2006",
             "IBGE, Censo Agropecuário 2006 (SIDRA 1119) [2006-ibge-censo-agropecuario] — último censo com esta pergunta",
             rot, series)


def g3_condicao():
    cs = ler(D / "ibge" / "censo2017_estab_area_por_condicao_produtor_sexo.csv")
    fc = ler(D / "ibge" / "censo2017_financiados_por_condicao_atividade.csv")
    C = "Condição do produtor em relação às terras"
    nomes = {"Arrendatário(a)": "Arrendatário", "Proprietário(a)": "Proprietário",
             "Concessionário(a) ou assentado(a) aguardando titulação definitiva": "Assentado sem título",
             "Parceiro(a)": "Parceiro", "Comodatário(a)": "Comodatário", "Ocupante": "Ocupante"}
    vals = []
    for k, rotulo in nomes.items():
        n = sum(num(r["valor"]) for r in cs if r["local"] == "Mato Grosso" and r["variavel"] == EST
                and r[T] == "Total" and r["Sexo do produtor"] == "Total" and r[C] == k)
        f = sum(num(r["valor"]) for r in fc if r["local"] == "Mato Grosso" and r[T] == "Total"
                and r[ATV] == "Total" and r[C] == k)
        vals.append((rotulo, 100 * f / n))
    vals.sort(key=lambda t: -t[1])
    barras_h("03-acesso-por-posse-da-terra.svg", "Sem título da terra, menos crédito",
             "% de estabelecimentos de MT que obtiveram financiamento em 2017, por condição do produtor",
             "IBGE, Censo Agropecuário 2017 (SIDRA 6753 e 6895) [2017-ibge-censo-agropecuario]",
             [v[0] for v in vals], [("Mato Grosso", S1, [v[1] for v in vals])])


def g4_atividade():
    est = ler(D / "ibge" / "censo2017_estab_area_por_grupo_area_atividade.csv")
    fc = ler(D / "ibge" / "censo2017_financiados_por_condicao_atividade.csv")
    C = "Condição do produtor em relação às terras"
    curto = {"Produção de lavouras temporárias": "Lavouras temporárias (grãos)",
             "Pecuária e criação de outros animais": "Pecuária", "Aquicultura": "Aquicultura",
             "Produção de lavouras permanentes": "Lavouras permanentes",
             "Produção florestal - florestas plantadas": "Florestas plantadas",
             "Horticultura e floricultura": "Horticultura", "Produção florestal - florestas nativas":
             "Floresta nativa / extrativismo"}
    vals = []
    for k, rotulo in curto.items():
        n = sum(num(r["valor"]) for r in est if r["local"] == "Mato Grosso" and r["variavel"] == EST
                and r[T] == "Total" and r[A] == "Total" and r[ATV] == k)
        f = sum(num(r["valor"]) for r in fc if r["local"] == "Mato Grosso" and r[T] == "Total"
                and r[C] == "Total" and r[ATV] == k)
        vals.append((rotulo, 100 * f / n, n))
    vals.sort(key=lambda t: -t[1])
    barras_h("04-acesso-por-atividade.svg", "Grãos acessam crédito; horta e extrativismo, quase não",
             "% de estabelecimentos de MT que obtiveram financiamento em 2017, por atividade principal",
             "IBGE, Censo Agropecuário 2017 (SIDRA 6754 e 6895) [2017-ibge-censo-agropecuario]",
             [v[0] for v in vals], [("Mato Grosso", S1, [v[1] for v in vals])])


def g5_pronaf():
    rows = ler(D / "bcb" / "sicor_ufs_pronaf_anual.csv")
    anos = [str(a) for a in range(2020, 2026)]
    tot = defaultdict(float)
    mt = {}
    for r in rows:
        if r["ano"] in anos:
            tot[r["ano"]] += num(r["contratos"])
            if r["uf"] == "MT":
                mt[r["ano"]] = num(r["contratos"])
    larg, h = 820, 420
    esq, dir_, top, base = 60, 120, 100, h - 80
    s = SVG(larg, h, "O Pronaf encolheu em MT enquanto crescia no Brasil",
            "Contratos do Pronaf por ano, índice 2021 = 100 (2026 omitido por ser parcial)",
            "BCB, microdados do SICOR, 2020–2025 [2026-bcb-sicor-microdados-pronaf-ufs]")
    s.legenda(24, 82, [("Mato Grosso", S1), ("Brasil", S2)])
    ser = {"Mato Grosso": [100 * mt[a] / mt["2021"] for a in anos],
           "Brasil": [100 * tot[a] / tot["2021"] for a in anos]}
    lo, hi = 50, 130
    Y = lambda v: base - (base - top) * (v - lo) / (hi - lo)  # noqa: E731
    X = lambda i: esq + (larg - esq - dir_) * i / (len(anos) - 1)  # noqa: E731
    for t in range(lo, hi + 1, 20):
        s.line(esq, Y(t), larg - dir_, Y(t), dash="" if t != 100 else "4 3",
               color=GRID if t != 100 else "#9e9e9e")
        s.text(esq - 8, Y(t) + 4, str(t), size=11, color=TXT2, anchor="end")
    for i, a in enumerate(anos):
        s.text(X(i), base + 18, a, size=11, anchor="middle")
    brutos = {"Mato Grosso": [mt[a] for a in anos], "Brasil": [tot[a] for a in anos]}
    for nomeS, cor in [("Brasil", S2), ("Mato Grosso", S1)]:
        vs = ser[nomeS]
        pts = " ".join(f"{X(i):.1f},{Y(v):.1f}" for i, v in enumerate(vs))
        s.add(f'<polyline points="{pts}" fill="none" stroke="{cor}" stroke-width="2"/>')
        for i, v in enumerate(vs):
            s.add(f'<circle cx="{X(i):.1f}" cy="{Y(v):.1f}" r="4" fill="{cor}" stroke="{SURF}" stroke-width="2">'
                  f'<title>{nomeS} {anos[i]}: índice {br(v, 0)} ({br(brutos[nomeS][i], 0)} contratos)</title></circle>')
        s.text(X(len(anos) - 1) + 10, Y(vs[-1]) + 4, f"{nomeS} {br(vs[-1], 0)}", size=12, weight=600)
    s.salvar("05-pronaf-mt-vs-brasil.svg")


def g6_caf():
    rows = ler(D / "mda" / "cobertura_caf_por_uf.csv")
    col = "caf_mais_dap_2025-02-03"
    vals = sorted(((r["uf"], 100 * num(r[col]) / num(r["estab_af_2017"])) for r in rows), key=lambda t: t[1])
    larg, h = 820, 120 + 27 * 30
    esq, top = 70, 90
    vmax = max(v for _, v in vals) * 1.1
    area = larg - esq - 80
    s = SVG(larg, h, "Só 34% dos agricultores familiares de MT tinham CAF/DAP válido",
            "CAF+DAP válidos (fev/2025) ÷ estab. familiares (Censo 2017). ESTIMATIVA: bases diferentes, pode passar de 100%",
            "MDA, planilhas de transparência do CAF; IBGE, Censo Agro 2017 [2026-mda-transparencia-caf-planilhas, 2017-ibge-censo-agropecuario]")
    media = 100 * sum(num(r[col]) for r in rows) / sum(num(r["estab_af_2017"]) for r in rows)
    for i, (uf, v) in enumerate(vals):
        y = top + i * 30
        cor = S1 if uf == "MT" else MUTED
        s.text(esq - 10, y + 15, uf, anchor="end", weight=600 if uf == "MT" else 400)
        w = area * min(v, vmax) / vmax
        s.rect(esq, y + 3, w, 18, cor, f"{uf}: {br(v)}%")
        s.text(esq + w + 6, y + 17, br(v, 0) + "%", size=11, color=TXT if uf == "MT" else TXT2,
               weight=600 if uf == "MT" else 400)
    xm = esq + area * media / vmax
    s.line(xm, top - 4, xm, top + 27 * 30, color="#9e9e9e", dash="4 3")
    s.text(xm + 4, top - 8, f"Brasil {br(media, 0)}%", size=11, color=TXT2)
    s.salvar("06-cobertura-caf-por-uf.svg")


def g7_ater():
    me = ler(D / "ibge" / "censo2017_municipios_mt_estab.csv")
    mf = ler(D / "ibge" / "censo2017_municipios_mt_financiados.csv")
    mo = ler(D / "ibge" / "censo2017_municipios_mt_orientacao_tecnica.csv")
    ORI, AF = "Origem da orientação técnica recebida", "Agricultura familiar - sim"
    est = {r["local_id"]: (r["local"], num(r["valor"])) for r in me if r["variavel"] == EST and r[T] == AF}
    fin = {r["local_id"]: num(r["valor"]) for r in mf if r[T] == AF}
    ori = {r["local_id"]: num(r["valor"]) for r in mo if r[T] == AF and r[ORI] == "Recebe"}
    pts = [(100 * ori[k] / n, 100 * fin[k] / n, nome.replace(" - MT", ""), n)
           for k, (nome, n) in est.items() if n >= 100 and k in fin and k in ori]
    larg, h = 820, 520
    esq, dir_, top, base = 70, 30, 90, h - 80
    s = SVG(larg, h, "Onde há mais assistência técnica, há mais crédito",
            f"Municípios de MT (n = {len(pts)}, com 100+ estab. familiares), 2017. Correlação r = 0,34 — não prova causa",
            "IBGE, Censo Agropecuário 2017 (SIDRA 6780, 6754 e 6895) [2017-ibge-censo-agropecuario]")
    xmax, ymax = 80, 45
    X = lambda v: esq + (larg - esq - dir_) * v / xmax  # noqa: E731
    Y = lambda v: base - (base - top) * v / ymax  # noqa: E731
    for t in range(0, xmax + 1, 10):
        s.line(X(t), top, X(t), base)
        s.text(X(t), base + 16, f"{t}%", size=11, color=TXT2, anchor="middle")
    for t in range(0, ymax + 1, 10):
        s.line(esq, Y(t), larg - dir_, Y(t))
        s.text(esq - 8, Y(t) + 4, f"{t}%", size=11, color=TXT2, anchor="end")
    s.text((esq + larg - dir_) / 2, base + 36, "% de estab. familiares com orientação técnica", size=12,
           anchor="middle")
    s.add(f'<text transform="translate(18,{(top + base) / 2}) rotate(-90)" font-size="12" fill="{TXT}" '
          f'text-anchor="middle">% de estab. familiares com financiamento</text>')
    for x, y, nome, n in pts:
        s.add(f'<circle cx="{X(min(x, xmax)):.1f}" cy="{Y(min(y, ymax)):.1f}" r="4.5" fill="{S1}" '
              f'fill-opacity="0.75" stroke="{SURF}" stroke-width="1.5"><title>{esc(nome)}: ATER {br(x)}%, '
              f'crédito {br(y)}% ({br(n, 0)} estab. AF)</title></circle>')
    for x, y, nome, n in sorted(pts, key=lambda t: t[1])[:2] + sorted(pts, key=lambda t: -t[1])[:2]:
        s.text(X(min(x, xmax)) + 7, Y(min(y, ymax)) - 6, nome, size=10, color=TXT2)
    s.salvar("07-ater-vs-credito-municipios.svg")


def g8_regioes():
    p = D / "tratados" / "iniciativas_x_exclusao_municipios_mt.csv"
    if not p.exists():
        return
    rows = ler(p)
    ordem = ["Baixada Cuiabana/Pantanal", "Araguaia", "Demais", "Norte"]
    cols = [("Acesso ao crédito AF (2017)", S1, "taxa_credito_af_2017"),
            ("Cobertura do CAF (out/2026)", S2, "cob_caf_2026_10"),
            ("ATER pública (2017)", S3, "ater_gov_af_2017")]
    series = []
    for nome, cor, c in cols:
        vals = []
        for rec in ordem:
            rr = [r for r in rows if r["recorte"] == rec and r[c] not in ("", None)]
            w = sum(num(r["estab_af_2017"]) for r in rr)
            vals.append(100 * sum(num(r[c]) * num(r["estab_af_2017"]) for r in rr) / w)
        series.append((nome, cor, vals))
    barras_v("08-regioes-credito-caf-ater.svg", "Cada território trava num ponto diferente",
             "Médias ponderadas por estab. familiares, por recorte territorial de MT (CAF: ESTIMATIVA, bases diferentes)",
             "IBGE Censo Agro 2017; MDA planilhas do CAF [2017-ibge-censo-agropecuario, 2026-mda-transparencia-caf-planilhas]",
             ordem, series)


if __name__ == "__main__":
    g1_area()
    g2_motivos()
    g3_condicao()
    g4_atividade()
    g5_pronaf()
    g6_caf()
    g7_ater()
    g8_regioes()
