#!/usr/bin/env python3
"""Calcula tabelas derivadas (participacoes, taxas de financiamento, motivos de
nao obtencao) a partir dos CSVs baixados por censo-agro-2017-sidra.py.

Le de pesquisa/dados/ e escreve em pesquisa/dados/. Nao acessa a internet.
Todas as taxas e percentuais sao CALCULO DO AGENTE (formula na coluna 'formula'
ou no README), nao indicadores publicados pelo IBGE.

Uso:
    python scripts/censo-agro-2017-derivados.py
"""
import csv
from collections import defaultdict
from pathlib import Path

DADOS = Path(__file__).resolve().parent.parent / "pesquisa" / "dados"

REGIOES = ["Brasil", "Norte", "Nordeste", "Sudeste", "Sul", "Centro-Oeste"]
TIPOS = {"46302": "Total", "46303": "Não familiar", "46304": "Agricultura familiar"}

# Faixas agregadas de area (codigos SIDRA do classificador 220)
FAIXAS = {
    "Menos de 5 ha": ["111543", "111544", "111545", "111546", "111547", "111548", "111549", "111550"],
    "5 a menos de 20 ha": ["111551", "111552"],
    "20 a menos de 50 ha": ["111553"],
    "50 a menos de 100 ha": ["111554"],
    "100 a menos de 500 ha": ["111555", "111556"],
    "500 a menos de 2.500 ha": ["111557", "111558"],
    "2.500 ha e mais": ["41139", "40645"],
    "Produtor sem área": ["111560"],
}
FAIXAS_2006 = dict(FAIXAS)
FAIXAS_2006["2.500 ha e mais"] = ["111559"]  # 2006 nao separa 2.500-10.000 e 10.000+

ATIV_TOTAL = "113601"
AREA_TOTAL = "110085"


def ler(nome):
    with open(DADOS / nome, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def num(v):
    try:
        return int(v)
    except ValueError:
        try:
            return float(v)
        except ValueError:
            return None  # "-", "X", "..." etc.


def escrever(nome, linhas, campos):
    with open(DADOS / nome, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=campos)
        w.writeheader()
        w.writerows(linhas)
    print(f"{nome}: {len(linhas)} linhas")


def pct(a, b):
    return round(100 * a / b, 2) if a is not None and b else ""


# ---------------------------------------------------------------- 2017
def carrega_2017():
    estab = defaultdict(dict)  # (terr, tipo, ativ, area) -> {var: valor}
    for r in ler("censo-agro-2017-t6754-estab-atividade-area.csv") + ler(
        "censo-agro-2017-t6754-estab-atividade-x-area-brasil.csv"
    ):
        estab[(r["territorio"], r["tipologia_cod"], r["grupos_de_atividade_economica_cod"], r["grupos_de_area_total_cod"])][
            r["variavel_cod"]
        ] = num(r["valor"])
    fin = {}  # (terr, tipo, ativ, area, prog) -> valor
    nomes = {}
    for r in ler("censo-agro-2017-t6895-financiados-atividade-area.csv") + ler(
        "censo-agro-2017-t6895-financiados-atividade-x-area-brasil.csv"
    ):
        k = (r["territorio"], r["tipologia_cod"], r["grupos_de_atividade_economica_cod"],
             r["grupos_de_area_total_cod"], r["recursos_provenientes_de_programas_governamentais_de_credito_cod"])
        fin[k] = num(r["valor"])
    for r in ler("censo-agro-2017-t6754-estab-atividade-area.csv"):
        nomes[r["grupos_de_atividade_economica_cod"]] = r["grupos_de_atividade_economica"]
        nomes[r["grupos_de_area_total_cod"]] = r["grupos_de_area_total"]
    return estab, fin, nomes


def faixa_soma(f, terr, tipo, ativ, codigos, getter):
    vals = [getter(terr, tipo, ativ, c) for c in codigos]
    if any(v is None for v in vals):
        return None
    return sum(vals)


def main():
    estab, fin, nomes = carrega_2017()
    E = lambda t, ti, a, ar: estab.get((t, ti, a, ar), {}).get("183")  # noqa: E731
    H = lambda t, ti, a, ar: estab.get((t, ti, a, ar), {}).get("184")  # noqa: E731
    F = lambda t, ti, a, ar, p="115949": fin.get((t, ti, a, ar, p))  # noqa: E731

    # --- perfil por atividade (2017)
    ativ_codigos = [c for c in nomes if c not in (AREA_TOTAL,) and c.startswith("1115") or c in ("114349", "111526", ATIV_TOTAL)]
    ativ_codigos = ["111519", "111520", "111521", "111522", "111523", "111524", "111525", "114349", "111526"]
    linhas = []
    for t in REGIOES:
        for ti in TIPOS:
            tot = E(t, ti, ATIV_TOTAL, AREA_TOTAL)
            area_tot = H(t, ti, ATIV_TOTAL, AREA_TOTAL)
            for a in [ATIV_TOTAL] + ativ_codigos:
                n, ha = E(t, ti, a, AREA_TOTAL), H(t, ti, a, AREA_TOTAL)
                linhas.append({
                    "ano": 2017, "territorio": t, "tipologia": TIPOS[ti], "atividade": nomes[a],
                    "estabelecimentos": n, "pct_dos_estab_da_tipologia": pct(n, tot),
                    "area_ha": ha, "pct_da_area_da_tipologia": pct(ha, area_tot),
                    "formula": "pct = estabelecimentos da atividade / estabelecimentos totais do mesmo territorio e tipologia x 100 (calculo do agente)",
                })
    escrever("censo-agro-2017-perfil-atividade.csv", linhas,
             ["ano", "territorio", "tipologia", "atividade", "estabelecimentos", "pct_dos_estab_da_tipologia", "area_ha",
              "pct_da_area_da_tipologia", "formula"])

    # --- participacao da agricultura familiar por atividade (2017)
    linhas = []
    for t in REGIOES:
        for a in [ATIV_TOTAL] + ativ_codigos:
            total, fam = E(t, "46302", a, AREA_TOTAL), E(t, "46304", a, AREA_TOTAL)
            linhas.append({"ano": 2017, "territorio": t, "atividade": nomes[a], "estab_total": total,
                           "estab_agricultura_familiar": fam, "pct_agricultura_familiar": pct(fam, total),
                           "formula": "estab. agricultura familiar / estab. total da atividade x 100 (calculo do agente)"})
    escrever("censo-agro-2017-participacao-af-atividade.csv", linhas,
             ["ano", "territorio", "atividade", "estab_total", "estab_agricultura_familiar", "pct_agricultura_familiar", "formula"])

    # --- perfil por faixa de area (2017)
    linhas = []
    for t in REGIOES:
        for ti in TIPOS:
            tot = E(t, ti, ATIV_TOTAL, AREA_TOTAL)
            area_tot = H(t, ti, ATIV_TOTAL, AREA_TOTAL)
            for fx, cods in FAIXAS.items():
                n = faixa_soma(None, t, ti, ATIV_TOTAL, cods, lambda t_, ti_, a_, c: E(t_, ti_, a_, c))
                ha = faixa_soma(None, t, ti, ATIV_TOTAL, cods, lambda t_, ti_, a_, c: H(t_, ti_, a_, c))
                linhas.append({"ano": 2017, "territorio": t, "tipologia": TIPOS[ti], "faixa_area": fx,
                               "estabelecimentos": n, "pct_dos_estab_da_tipologia": pct(n, tot),
                               "area_ha": ha, "pct_da_area_da_tipologia": pct(ha, area_tot),
                               "formula": "faixas agregadas somando grupos de area do SIDRA; pct = faixa / total da tipologia x 100 (calculo do agente)"})
    escrever("censo-agro-2017-perfil-faixa-area.csv", linhas,
             ["ano", "territorio", "tipologia", "faixa_area", "estabelecimentos", "pct_dos_estab_da_tipologia", "area_ha",
              "pct_da_area_da_tipologia", "formula"])

    # --- taxa de financiamento por atividade (2017)
    linhas = []
    for t in REGIOES:
        for ti in TIPOS:
            for a in [ATIV_TOTAL] + ativ_codigos:
                n = E(t, ti, a, AREA_TOTAL)
                f = F(t, ti, a, AREA_TOTAL)
                p = F(t, ti, a, AREA_TOTAL, "46576")
                linhas.append({"ano": 2017, "territorio": t, "tipologia": TIPOS[ti], "atividade": nomes[a],
                               "estabelecimentos": n, "com_financiamento": f, "taxa_financiamento_pct": pct(f, n),
                               "com_pronaf": p, "taxa_pronaf_pct": pct(p, n),
                               "formula": "taxa = estab. com financiamento (T6895) / estab. total (T6754) x 100 (calculo do agente)"})
    escrever("censo-agro-2017-taxa-financiamento-atividade.csv", linhas,
             ["ano", "territorio", "tipologia", "atividade", "estabelecimentos", "com_financiamento", "taxa_financiamento_pct",
              "com_pronaf", "taxa_pronaf_pct", "formula"])

    # --- taxa de financiamento por faixa de area (2017)
    linhas = []
    for t in REGIOES:
        for ti in TIPOS:
            for fx, cods in FAIXAS.items():
                n = faixa_soma(None, t, ti, ATIV_TOTAL, cods, lambda t_, ti_, a_, c: E(t_, ti_, a_, c))
                f = faixa_soma(None, t, ti, ATIV_TOTAL, cods, lambda t_, ti_, a_, c: F(t_, ti_, a_, c))
                p = faixa_soma(None, t, ti, ATIV_TOTAL, cods, lambda t_, ti_, a_, c: F(t_, ti_, a_, c, "46576"))
                linhas.append({"ano": 2017, "territorio": t, "tipologia": TIPOS[ti], "faixa_area": fx,
                               "estabelecimentos": n, "com_financiamento": f, "taxa_financiamento_pct": pct(f, n),
                               "com_pronaf": p, "taxa_pronaf_pct": pct(p, n),
                               "formula": "taxa = estab. com financiamento (T6895) / estab. total (T6754) x 100, faixas agregadas (calculo do agente)"})
    escrever("censo-agro-2017-taxa-financiamento-faixa-area.csv", linhas,
             ["ano", "territorio", "tipologia", "faixa_area", "estabelecimentos", "com_financiamento", "taxa_financiamento_pct",
              "com_pronaf", "taxa_pronaf_pct", "formula"])

    # --- atividade x faixa de area, Brasil, agricultura familiar e nao familiar
    linhas = []
    for ti in ("46303", "46304"):
        for a in ativ_codigos:
            for fx, cods in FAIXAS.items():
                n = faixa_soma(None, "Brasil", ti, a, cods, lambda t_, ti_, a_, c: E(t_, ti_, a_, c))
                f = faixa_soma(None, "Brasil", ti, a, cods, lambda t_, ti_, a_, c: F(t_, ti_, a_, c))
                linhas.append({"ano": 2017, "territorio": "Brasil", "tipologia": TIPOS[ti], "atividade": nomes[a],
                               "faixa_area": fx, "estabelecimentos": n, "com_financiamento": f,
                               "taxa_financiamento_pct": pct(f, n),
                               "formula": "taxa = T6895 / T6754 x 100 (calculo do agente)"})
    escrever("censo-agro-2017-taxa-financiamento-atividade-x-area-brasil.csv", linhas,
             ["ano", "territorio", "tipologia", "atividade", "faixa_area", "estabelecimentos", "com_financiamento",
              "taxa_financiamento_pct", "formula"])

    # --- leite de vaca
    linhas = []
    leite = {}
    for r in ler("censo-agro-2017-t6912-leite-de-vaca.csv"):
        leite[(r["territorio"], r["tipologia_cod"], r["variavel_cod"])] = num(r["valor"])
    for t in REGIOES:
        for ti in TIPOS:
            prod = leite.get((t, ti, "2072"))
            vend = leite.get((t, ti, "2377"))
            tot = E(t, ti, ATIV_TOTAL, AREA_TOTAL)
            linhas.append({"ano": 2017, "territorio": t, "tipologia": TIPOS[ti], "estab_total": tot,
                           "estab_que_produziram_leite_de_vaca": prod, "pct_do_total": pct(prod, tot),
                           "estab_que_venderam_leite_cru": vend,
                           "formula": "pct = produtores de leite (T6912) / estab. total (T6754) x 100 (calculo do agente)"})
    escrever("censo-agro-2017-leite-de-vaca-resumo.csv", linhas,
             ["ano", "territorio", "tipologia", "estab_total", "estab_que_produziram_leite_de_vaca", "pct_do_total",
              "estab_que_venderam_leite_cru", "formula"])

    # ------------------------------------------------------------ 2006
    motivos_nome = {}
    # motivo x AF (T1119)
    m_af = {}
    for r in ler("censo-agro-2017-comp2006-t1119-motivo-agricultura-familiar.csv"):
        m_af[(r["territorio"], r["agricultura_familiar_cod"], r["motivo_da_nao_obtencao_do_financiamento_cod"])] = num(r["valor"])
        motivos_nome[r["motivo_da_nao_obtencao_do_financiamento_cod"]] = r["motivo_da_nao_obtencao_do_financiamento"]
    af_nome = {"0": "Total", "119106": "Não familiar", "119107": "Agricultura familiar"}
    # estab totais 2006 por AF (T1109, condicao total) e financiados (T1120)
    est06, fin06 = {}, {}
    for r in ler("censo-agro-2017-comp2006-t1109-estab-agricultura-familiar.csv"):
        if r["condicao_do_produtor_em_relacao_as_terras_cod"] == "0":
            est06[(r["territorio"], r["agricultura_familiar_cod"])] = num(r["valor"])
    for r in ler("censo-agro-2017-comp2006-t1120-financiados-agricultura-familiar.csv"):
        fin06[(r["territorio"], r["agricultura_familiar_cod"])] = num(r["valor"])

    ordem = ["111909", "111908", "111910", "111911", "111912", "111913", "111914"]
    linhas = []
    for t in REGIOES:
        for af in ("119107", "119106", "0"):
            nao = m_af.get((t, af, "0"))
            tot = est06.get((t, af))
            fin_ = fin06.get((t, af))
            nao_precisou = m_af.get((t, af, "111914"))
            outros = [m_af.get((t, af, m)) for m in ordem if m != "111914"]
            precisou_sem = sum(outros) if all(o is not None for o in outros) else None
            decl = [m_af.get((t, af, m)) for m in ("111909", "111908", "111910", "111911")]
            barreira_decl = sum(decl) if all(o is not None for o in decl) else None
            medo = m_af.get((t, af, "111912"))
            barreira_medo = barreira_decl + medo if barreira_decl is not None and medo is not None else None
            linhas.append({
                "ano": 2006, "territorio": t, "grupo": af_nome[af], "estab_total": tot, "com_financiamento": fin_,
                "sem_financiamento": nao, "pct_sem_financiamento": pct(nao, tot),
                "sem_financiamento_nao_precisou": nao_precisou,
                "pct_nao_precisou_entre_sem_financiamento": pct(nao_precisou, nao),
                "sem_financiamento_apontou_barreira_ou_outro": precisou_sem,
                "pct_apontou_barreira_ou_outro_entre_sem_financiamento": pct(precisou_sem, nao),
                "pct_apontou_barreira_ou_outro_do_total_de_estab": pct(precisou_sem, tot),
                "sem_financiamento_barreira_declarada": barreira_decl,
                "pct_barreira_declarada_entre_sem_financiamento": pct(barreira_decl, nao),
                "pct_barreira_declarada_do_total_de_estab": pct(barreira_decl, tot),
                "pct_barreira_declarada_mais_medo_divida_entre_sem_financiamento": pct(barreira_medo, nao),
                "pct_barreira_declarada_mais_medo_divida_do_total_de_estab": pct(barreira_medo, tot),
                "formula": "pct_sem = sem financiamento (T1119) / estab. total (T1109) x 100; barreira_ou_outro = soma de todos os motivos exceto 'Não precisou'; barreira_declarada = garantia + não sabe como + burocracia + inadimplência anterior (calculo do agente)",
            })
    escrever("censo-agro-2017-comp2006-nao-precisou-vs-barreira.csv", linhas,
             ["ano", "territorio", "grupo", "estab_total", "com_financiamento", "sem_financiamento", "pct_sem_financiamento",
              "sem_financiamento_nao_precisou", "pct_nao_precisou_entre_sem_financiamento",
              "sem_financiamento_apontou_barreira_ou_outro", "pct_apontou_barreira_ou_outro_entre_sem_financiamento",
              "pct_apontou_barreira_ou_outro_do_total_de_estab", "sem_financiamento_barreira_declarada",
              "pct_barreira_declarada_entre_sem_financiamento", "pct_barreira_declarada_do_total_de_estab",
              "pct_barreira_declarada_mais_medo_divida_entre_sem_financiamento",
              "pct_barreira_declarada_mais_medo_divida_do_total_de_estab", "formula"])

    linhas = []
    for t in REGIOES:
        for af in ("119107", "119106", "0"):
            nao = m_af.get((t, af, "0"))
            tot = est06.get((t, af))
            for m in ordem:
                n = m_af.get((t, af, m))
                linhas.append({"ano": 2006, "territorio": t, "grupo": af_nome[af], "motivo": motivos_nome[m],
                               "estabelecimentos": n, "pct_dos_sem_financiamento": pct(n, nao),
                               "pct_do_total_de_estab": pct(n, tot),
                               "formula": "pct = motivo (T1119) / total sem financiamento (T1119) x 100; pct do total usa T1109 (calculo do agente)"})
    escrever("censo-agro-2017-comp2006-motivos-af-regiao.csv", linhas,
             ["ano", "territorio", "grupo", "motivo", "estabelecimentos", "pct_dos_sem_financiamento", "pct_do_total_de_estab", "formula"])

    # motivos por atividade (T828 todos os produtores) e por area
    m828 = {}
    for r in ler("censo-agro-2017-comp2006-t828-motivo-atividade-area.csv"):
        m828[(r["territorio"], r["grupos_de_atividade_economica_cod"], r["grupos_de_area_total_cod"],
              r["motivo_da_nao_obtencao_do_financiamento_cod"])] = num(r["valor"])
        nomes[r["grupos_de_atividade_economica_cod"]] = r["grupos_de_atividade_economica"]
    fin829 = {}
    for r in ler("censo-agro-2017-comp2006-t829-financiados-atividade-area.csv"):
        fin829[(r["territorio"], r["grupos_de_atividade_economica_cod"], r["grupos_de_area_total_cod"])] = num(r["valor"])

    linhas = []
    for t in REGIOES:
        for a in [ATIV_TOTAL] + ativ_codigos:
            nao = m828.get((t, a, "0", "0"))
            fin_ = fin829.get((t, a, "0"))
            tot = nao + fin_ if nao is not None and fin_ is not None else None
            nprec = m828.get((t, a, "0", "111914"))
            barr = (nao - nprec) if nao is not None and nprec is not None else None
            linha = {"ano": 2006, "territorio": t, "atividade": nomes[a], "com_financiamento": fin_,
                     "sem_financiamento": nao, "total_estimado": tot, "pct_sem_financiamento": pct(nao, tot),
                     "pct_nao_precisou_entre_sem_financiamento": pct(nprec, nao),
                     "pct_barreira_ou_outro_entre_sem_financiamento": pct(barr, nao)}
            for m in ordem:
                linha["pct_" + {"111909": "falta_garantia", "111908": "nao_sabe_como", "111910": "burocracia",
                                "111911": "inadimplencia", "111912": "medo_divida", "111913": "outro",
                                "111914": "nao_precisou"}[m]] = pct(m828.get((t, a, "0", m)), nao)
            linha["formula"] = "total = com (T829) + sem financiamento (T828); pct = categoria / sem financiamento x 100 (calculo do agente)"
            linhas.append(linha)
    campos = list(linhas[0].keys())
    escrever("censo-agro-2017-comp2006-motivos-atividade.csv", linhas, campos)

    linhas = []
    for t in REGIOES:
        for fx, cods in FAIXAS_2006.items():
            def g(m):
                v = [m828.get((t, ATIV_TOTAL, c, m)) for c in cods]
                return None if any(x is None for x in v) else sum(v)
            fin_v = [fin829.get((t, ATIV_TOTAL, c)) for c in cods]
            fin_ = None if any(x is None for x in fin_v) else sum(fin_v)
            nao = g("0")
            tot = nao + fin_ if nao is not None and fin_ is not None else None
            nprec = g("111914")
            barr = nao - nprec if nao is not None and nprec is not None else None
            linha = {"ano": 2006, "territorio": t, "faixa_area": fx, "com_financiamento": fin_, "sem_financiamento": nao,
                     "total_estimado": tot, "pct_sem_financiamento": pct(nao, tot),
                     "pct_nao_precisou_entre_sem_financiamento": pct(nprec, nao),
                     "pct_barreira_ou_outro_entre_sem_financiamento": pct(barr, nao)}
            for m, nm in (("111909", "falta_garantia"), ("111908", "nao_sabe_como"), ("111910", "burocracia"),
                          ("111911", "inadimplencia"), ("111912", "medo_divida"), ("111913", "outro"), ("111914", "nao_precisou")):
                linha["pct_" + nm] = pct(g(m), nao)
            linha["formula"] = "total = com (T829) + sem financiamento (T828); pct = categoria / sem financiamento x 100; faixas agregadas (calculo do agente)"
            linhas.append(linha)
    escrever("censo-agro-2017-comp2006-motivos-faixa-area.csv", linhas, list(linhas[0].keys()))

    # motivos x AF x atividade (T1887)
    m1887 = {}
    for r in ler("censo-agro-2017-comp2006-t1887-motivo-af-atividade.csv"):
        m1887[(r["territorio"], r["agricultura_familiar_cod"], r["grupos_de_atividade_economica_cod"],
               r["motivo_da_nao_obtencao_do_financiamento_cod"])] = num(r["valor"])
    linhas = []
    for af, nm in (("8865", "Agricultura familiar"), ("8864", "Não familiar")):
        for a in [ATIV_TOTAL] + ativ_codigos:
            nao = m1887.get(("Brasil", af, a, "0"))
            linha = {"ano": 2006, "territorio": "Brasil", "grupo": nm, "atividade": nomes[a], "sem_financiamento": nao}
            for m, k in (("111909", "falta_garantia"), ("111908", "nao_sabe_como"), ("111910", "burocracia"),
                         ("111911", "inadimplencia"), ("111912", "medo_divida"), ("111913", "outro"), ("111914", "nao_precisou")):
                linha["pct_" + k] = pct(m1887.get(("Brasil", af, a, m)), nao)
            linha["formula"] = "pct = motivo / sem financiamento x 100, T1887 (calculo do agente)"
            linhas.append(linha)
    escrever("censo-agro-2017-comp2006-motivos-af-atividade.csv", linhas, list(linhas[0].keys()))

    # ESTIMATIVA ilustrativa: aplica os percentuais de 2006 (motivos entre os que
    # nao obtiveram financiamento) ao total de sem financiamento de 2017.
    # Nao e dado do Censo 2017 (que nao tem a pergunta); a classificacao de
    # agricultura familiar de 2006 (T1119) difere da de 2017 (ver README).
    r06 = {(r["territorio"], r["grupo"]): r for r in ler("censo-agro-2017-comp2006-nao-precisou-vs-barreira.csv")}
    linhas = []
    for r in ler("censo-agro-2017-taxa-financiamento-atividade.csv"):
        if r["atividade"] != "Total":
            continue
        x = r06[(r["territorio"], r["tipologia"])]
        n, f = int(r["estabelecimentos"]), int(r["com_financiamento"])
        sem = n - f
        cen = {
            "A_motivo_diferente_de_nao_precisou": float(x["pct_apontou_barreira_ou_outro_entre_sem_financiamento"]),
            "B_barreira_declarada_mais_medo_de_divida": float(x["pct_barreira_declarada_mais_medo_divida_entre_sem_financiamento"]),
            "C_barreira_declarada": float(x["pct_barreira_declarada_entre_sem_financiamento"]),
        }
        for nome, p_ in cen.items():
            linhas.append({"territorio": r["territorio"], "tipologia": r["tipologia"], "estab_2017": n,
                           "sem_financiamento_2017": sem, "cenario": nome, "pct_2006_aplicado": p_,
                           "ESTIMATIVA_estab_2017": round(sem * p_ / 100),
                           "formula": "ESTIMATIVA = (estab. 2017 - com financiamento 2017) x pct de 2006 entre os sem financiamento (calculo do agente; ilustrativo)"})
    escrever("censo-agro-2017-estimativa-demanda-reprimida.csv", linhas, list(linhas[0].keys()))


if __name__ == "__main__":
    main()
