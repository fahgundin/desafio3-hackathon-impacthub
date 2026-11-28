#!/usr/bin/env python3
"""Cruza a matriz de regulamentacao estadual (27 UFs) com os dados ja existentes.

Uso: python3 scripts/cruzar_regulamentacao_ufs.py

Entradas (todas versionadas):
  pesquisa/dados/regulamentacao/regulamentacao_estados.csv  (levantamento qualitativo)
  pesquisa/dados/ibge/censo2017_ufs_af_credito_ater.csv      (scripts/coletar_censo_ufs.py)
  pesquisa/dados/ibge/censo2006_ufs_af_motivos.csv           (scripts/coletar_censo_ufs.py)
  pesquisa/dados/bcb/sicor_ufs_pronaf_anual.csv              (scripts/comparar_ufs_pronaf.py)
  pesquisa/dados/mda/cobertura_caf_por_uf.csv                (scripts/comparar_ufs_pronaf.py)
Saidas:
  pesquisa/dados/tratados/regulamentacao_x_indicadores_ufs.csv
  tabelas Markdown no stdout (coladas na analise)

Metodo: descritivo. Para cada instrumento, compara a mediana dos indicadores
entre UFs que tem o instrumento (sim/parcial) e as demais (nao/nao_encontrado/
sim_inativo). n = 27, sem controle de regiao; nao e inferencia causal.
So biblioteca padrao.
"""
import csv
from pathlib import Path
from statistics import median

RAIZ = Path(__file__).resolve().parent.parent
D = RAIZ / "pesquisa" / "dados"
INSTRUMENTOS = ["titulacao_recente", "lei_pra", "car_automatizado", "lei_ater", "politica_af_lei",
                "fundo_garantia", "subvencao_juros", "credito_estadual", "sie_sisbi",
                "lei_agroindustria_familiar", "nota_fiscal_gratuita", "compras_publicas_af",
                "licenciamento_simplificado"]
# instrumentos que mexem diretamente no acesso ao credito
NUCLEO_CREDITO = ["titulacao_recente", "fundo_garantia", "subvencao_juros", "credito_estadual"]
TEM = {"sim", "parcial"}
INDICADORES = ["pct_financiados_af", "pct_ater_af", "cobertura_caf_2026", "contratos_2025_por_mil_af",
               "var_contratos_2021_2025", "pct_burocracia_2006", "pct_garantia_2006", "pct_medo_divida_2006"]


def ler(p):
    with open(p, newline="") as f:
        return list(csv.DictReader(f))


def main():
    reg = {r["uf"]: r for r in ler(D / "regulamentacao" / "regulamentacao_estados.csv")}
    censo = {r["uf"]: r for r in ler(D / "ibge" / "censo2017_ufs_af_credito_ater.csv")}
    caf = {r["uf"]: r for r in ler(D / "mda" / "cobertura_caf_por_uf.csv")}
    sicor = {}
    for r in ler(D / "bcb" / "sicor_ufs_pronaf_anual.csv"):
        sicor.setdefault(r["uf"], {})[r["ano"]] = int(r["contratos"])
    mot = {}
    for r in ler(D / "ibge" / "censo2006_ufs_af_motivos.csv"):
        mot.setdefault(r["uf"], {})[r["motivo"]] = int(r["estab_af_nao_obtiveram"])

    linhas = []
    for uf in sorted(reg):
        r, c = reg[uf], censo[uf]
        estab = int(c["estab_af"])
        m = mot[uf]
        precisou = m["Total"] - m["Não precisou"]  # nao obtiveram e precisavam
        out = {"uf": uf, "regiao": caf[uf]["regiao"]}
        out.update({k: r[k] for k in INSTRUMENTOS})
        out["n_instrumentos"] = sum(r[k] in TEM for k in INSTRUMENTOS)
        out["n_nucleo_credito"] = sum(r[k] in TEM for k in NUCLEO_CREDITO)
        out["pct_financiados_af"] = float(c["pct_financiados_af"])
        out["pct_ater_af"] = float(c["pct_ater_af"])
        out["cobertura_caf_2026"] = round(100 * int(caf[uf]["caf_2026-10-01"]) / estab, 1)
        out["contratos_2025_por_mil_af"] = round(1000 * sicor[uf]["2025"] / estab, 1)
        out["var_contratos_2021_2025"] = round(100 * (sicor[uf]["2025"] / sicor[uf]["2021"] - 1), 1)
        out["pct_burocracia_2006"] = round(100 * m["Burocracia"] / precisou, 1)
        out["pct_garantia_2006"] = round(100 * m["Falta de garantia pessoal"] / precisou, 1)
        out["pct_medo_divida_2006"] = round(100 * m["Medo de contrair dívidas"] / precisou, 1)
        linhas.append(out)

    saida = D / "tratados" / "regulamentacao_x_indicadores_ufs.csv"
    with open(saida, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0]))
        w.writeheader()
        w.writerows(linhas)

    print("## Tabela por UF\n")
    cab = ["uf", "regiao", "n_instrumentos", "n_nucleo_credito"] + INDICADORES
    print("| " + " | ".join(cab) + " |")
    print("|" + "---|" * len(cab))
    for o in sorted(linhas, key=lambda x: -x["pct_financiados_af"]):
        print("| " + " | ".join(str(o[k]) for k in cab) + " |")

    print("\n## Medianas: UFs com x sem o instrumento\n")
    ind = ["pct_financiados_af", "cobertura_caf_2026", "contratos_2025_por_mil_af", "var_contratos_2021_2025"]
    print("| instrumento | n com | n sem | " + " | ".join(f"{i} com / sem" for i in ind) + " |")
    print("|" + "---|" * (3 + len(ind)))
    for k in INSTRUMENTOS:
        com = [o for o in linhas if o[k] in TEM]
        sem = [o for o in linhas if o[k] not in TEM]
        if not com or not sem:
            print(f"| {k} | {len(com)} | {len(sem)} | " + " | ".join("—" for _ in ind) + " |")
            continue
        cel = [f"{median(o[i] for o in com):.1f} / {median(o[i] for o in sem):.1f}" for i in ind]
        print(f"| {k} | {len(com)} | {len(sem)} | " + " | ".join(cel) + " |")

    print("\n## Status por instrumento (contagem de UFs)\n")
    print("| instrumento | sim | parcial | sim_inativo | nao | nao_encontrado |")
    print("|---|---|---|---|---|---|")
    for k in INSTRUMENTOS:
        v = [reg[u][k] for u in reg]
        print(f"| {k} | " + " | ".join(str(v.count(s)) for s in
                                       ["sim", "parcial", "sim_inativo", "nao", "nao_encontrado"]) + " |")


if __name__ == "__main__":
    main()
