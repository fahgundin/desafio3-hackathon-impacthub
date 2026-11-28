#!/usr/bin/env python3
"""Peso de "Outro motivo" (Censo Agro 2006) em varios recortes.

Baixa as tabelas 828, 1119, 1887 e 3622 pela API de agregados do IBGE e grava
pesquisa/dados/censo-agro-2006-outro-motivo.csv.
Uso: python -I scripts/censo-agro-2006-outro-motivo.py
"""
import csv, gzip, json, urllib.request
from pathlib import Path

BASE = "https://servicodados.ibge.gov.br/api/v3/agregados"
SAIDA = Path(__file__).resolve().parent.parent / "pesquisa/dados/censo-agro-2006-outro-motivo.csv"
MOTIVOS = {"0": "sem_financiamento", "111914": "nao_precisou", "111913": "outro_motivo",
           "111912": "medo_de_dividas", "111910": "burocracia", "111911": "falta_pagamento_anterior",
           "111909": "falta_garantia_pessoal", "111908": "nao_sabe_como"}
M = "12541[all]"
# (recorte, tabela, universo, localidades, classificacoes, id da classificacao que varia)
CONSULTAS = [
    ("total", 1119, "familiar e nao familiar", "N1[all]|N2[all]|N3[all]", f"{M}|12896[all]", "12896"),
    ("condicao", 1887, "agricultura familiar", "N1[all]|N2[all]|N3[51]", f"{M}|12896[8865]|218[all]|12517[113601]", "218"),
    ("atividade", 1887, "agricultura familiar", "N1[all]|N3[51]", f"{M}|12896[8865]|218[0]|12517[all]", "12517"),
    ("condicao", 828, "todos os produtores", "N1[all]|N3[51]", f"{M}|220[0]|218[all]|12517[113601]", "218"),
    ("area", 828, "todos os produtores", "N1[all]", f"{M}|220[all]|218[0]|12517[113601]", "220"),
    ("tipo de agricultor", 3622, "todos os produtores", "N1[all]", f"{M}|10[all]", "10"),
    ("especializacao", 3622, "todos os produtores", "N1[all]", f"{M}|11[all]", "11"),
    ("integracao ao mercado", 3622, "todos os produtores", "N1[all]", f"{M}|12[all]", "12"),
    ("mao de obra", 3622, "todos os produtores", "N1[all]", f"{M}|27[all]", "27"),
]


def baixar(url):
    req = urllib.request.Request(url.replace("|", "%7C"), headers={"Accept-Encoding": "gzip"})
    corpo = urllib.request.urlopen(req, timeout=120).read()
    if corpo[:2] == b"\x1f\x8b":
        corpo = gzip.decompress(corpo)
    return json.loads(corpo)


def numero(valor):
    try:
        return int(valor)
    except ValueError:  # "-", "X", "..."
        return 0


def main():
    linhas = []
    for recorte, tabela, universo, locais, classes, varia in CONSULTAS:
        url = f"{BASE}/{tabela}/periodos/2006/variaveis/1989?localidades={locais}&classificacao={classes}"
        dados = {}
        for res in baixar(url)[0]["resultados"]:
            cats = {c["id"]: next(iter(c["categoria"].values())) for c in res["classificacoes"]}
            motivo = next(iter(next(c for c in res["classificacoes"] if c["id"] == "12541")["categoria"]))
            for serie in res["series"]:
                chave = (serie["localidade"]["nome"], cats[varia])
                dados.setdefault(chave, {})[MOTIVOS[motivo]] = numero(serie["serie"]["2006"])
        for (territorio, categoria), v in dados.items():
            total = v.get("sem_financiamento", 0)
            precisava = total - v.get("nao_precisou", 0)
            if not precisava:
                continue
            uni = universo
            if tabela == 1119:
                uni = {"Total": "todos os produtores", "Agricultura familiar": "agricultura familiar",
                       "Não familiar": "nao familiar"}.get(categoria, universo)
            linhas.append({
                "tabela": tabela, "territorio": territorio, "universo": uni, "recorte": recorte,
                "categoria": categoria, **{n: v.get(n, 0) for n in MOTIVOS.values()},
                "precisava": precisava,
                "pct_outro_entre_quem_precisava": round(100 * v.get("outro_motivo", 0) / precisava, 1),
                "pct_outro_entre_sem_financiamento": round(100 * v.get("outro_motivo", 0) / total, 1),
                "formula": "precisava = sem_financiamento - nao_precisou; pct = outro_motivo / base x 100",
                "url_consulta": url,
            })
    with SAIDA.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0]))
        w.writeheader()
        w.writerows(linhas)
    print(len(linhas), "linhas em", SAIDA)


if __name__ == "__main__":
    main()
