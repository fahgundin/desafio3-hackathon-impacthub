#!/usr/bin/env python3
"""Baixa tabelas do Censo Agropecuario 2017 (e 2006, so para motivos de nao
obtencao de financiamento) na API SIDRA/IBGE e grava CSVs em pesquisa/dados/.

Uso:
    python scripts/censo-agro-2017-sidra.py

- So le da internet (apisidra.ibge.gov.br) e escreve em pesquisa/dados/.
- Os codigos de tabela, variavel e categoria foram conferidos nos metadados
  oficiais (https://servicodados.ibge.gov.br/api/v3/agregados/NNNN/metadados).
- Usamos um User-Agent que identifica o script (sem imitar navegador).
- Data de extracao dos arquivos versionados: 2026-11-27.
"""
import csv
import json
import re
import sys
import time
import unicodedata
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "pesquisa" / "dados"
BASE = "https://apisidra.ibge.gov.br/values"
UA = {"User-Agent": "hacka-clima-pesquisa/1.0 (script de pesquisa; leitura da API publica SIDRA)"}


def slug(texto):
    texto = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    texto = re.sub(r"[^a-zA-Z0-9]+", "_", texto.lower()).strip("_")
    return texto


def baixar(caminho, tentativas=4):
    url = f"{BASE}/{caminho}"
    for i in range(tentativas):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=120) as r:
                dados = json.loads(r.read().decode("utf-8"))
            time.sleep(0.4)
            return url, dados
        except Exception as e:  # noqa: BLE001
            print(f"  tentativa {i + 1} falhou: {e}", file=sys.stderr)
            time.sleep(3 * (i + 1))
    raise RuntimeError(f"falha ao baixar {url}")


def linhas_da_resposta(dados, tabela, url):
    cab, *corpo = dados
    # Colunas: NC, NN, MC, MN, V, D1C, D1N, D2C, D2N ...
    ds = sorted({int(k[1:-1]) for k in cab if re.fullmatch(r"D\d+[CN]", k)})
    nomes = {d: slug(re.sub(r"\s*\(C.digo\)$", "", cab[f"D{d}C"])) for d in ds}
    nomes[1] = "territorio"  # Brasil ou Grande Regiao, conforme o nivel
    saida = []
    for r in corpo:
        linha = {"tabela": tabela, "nivel": r["NN"], "unidade": r["MN"]}
        for d in ds:
            if d == 3:  # ano
                linha["ano"] = r[f"D{d}C"]
                continue
            n = nomes[d]
            linha[f"{n}_cod"] = r[f"D{d}C"]
            linha[n] = r[f"D{d}N"]
        linha["valor"] = r["V"]
        linha["url_consulta"] = url
        saida.append(linha)
    return saida


def gravar(arquivo, linhas):
    chaves = []
    for l in linhas:
        for k in l:
            if k not in chaves:
                chaves.append(k)
    # remove duplicatas (totais aparecem em mais de uma consulta)
    vistos, unicas = set(), []
    for l in linhas:
        k = tuple(l.get(c, "") for c in chaves if c != "url_consulta")
        if k in vistos:
            continue
        vistos.add(k)
        unicas.append(l)
    SAIDA.mkdir(parents=True, exist_ok=True)
    with open(SAIDA / arquivo, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=chaves)
        w.writeheader()
        w.writerows(unicas)
    print(f"{arquivo}: {len(unicas)} linhas")


# Tipologia 2017: 46302 total, 46303 nao familiar, 46304 familiar
TIP = "c829/46302,46303,46304"

JOBS = {
    # 2017, estabelecimentos e area por atividade e por grupo de area total
    "censo-agro-2017-t6754-estab-atividade-area.csv": ("6754", [
        f"t/6754/{{n}}/all/v/183,184/p/2017/{TIP}/c221/111195/c12517/all/c220/110085",
        f"t/6754/{{n}}/all/v/183,184/p/2017/{TIP}/c221/111195/c12517/113601/c220/all",
    ], ["n1", "n2"]),
    # atividade x area, so Brasil
    "censo-agro-2017-t6754-estab-atividade-x-area-brasil.csv": ("6754", [
        f"t/6754/n1/all/v/183/p/2017/{TIP}/c221/111195/c12517/all/c220/all",
    ], [None]),
    # 2017, financiamento: total, Pronaf (46576) e fora de programas (111928)
    "censo-agro-2017-t6895-financiados-atividade-area.csv": ("6895", [
        f"t/6895/{{n}}/all/v/1990/p/2017/{TIP}/c12542/115947/c218/46502/c12517/all/c12544/115949,46576,111928/c220/110085",
        f"t/6895/{{n}}/all/v/1990/p/2017/{TIP}/c12542/115947/c218/46502/c12517/113601/c12544/115949,46576,111928/c220/all",
    ], ["n1", "n2"]),
    "censo-agro-2017-t6895-financiados-atividade-x-area-brasil.csv": ("6895", [
        f"t/6895/n1/all/v/1990/p/2017/{TIP}/c12542/115947/c218/46502/c12517/all/c12544/115949/c220/all",
    ], [None]),
    # 2017, leite de vaca (produtores)
    "censo-agro-2017-t6912-leite-de-vaca.csv": ("6912", [
        f"t/6912/{{n}}/all/v/2072,2377/p/2017/{TIP}/c218/46502/c3244/47078",
    ], ["n1", "n2"]),
    # 2006, motivo da nao obtencao (todos os produtores): atividade e area
    "censo-agro-2017-comp2006-t828-motivo-atividade-area.csv": ("828", [
        "t/828/{n}/all/v/1989/p/2006/c12541/all/c218/0/c12517/all/c220/0",
        "t/828/{n}/all/v/1989/p/2006/c12541/all/c218/0/c12517/113601/c220/all",
    ], ["n1", "n2"]),
    # 2006, motivo x agricultura familiar (Lei 11.326)
    "censo-agro-2017-comp2006-t1119-motivo-agricultura-familiar.csv": ("1119", [
        "t/1119/{n}/all/v/1989/p/2006/c12541/all/c12896/all",
    ], ["n1", "n2"]),
    # 2006, motivo x agricultura familiar x atividade
    "censo-agro-2017-comp2006-t1887-motivo-af-atividade.csv": ("1887", [
        "t/1887/{n}/all/v/1989/p/2006/c12541/all/c218/0/c12517/all/c12896/all",
    ], ["n1", "n2"]),
    # 2006, denominadores: total de estabelecimentos e financiados
    "censo-agro-2017-comp2006-t1109-estab-agricultura-familiar.csv": ("1109", [
        "t/1109/{n}/all/v/183/p/2006/c218/0/c12896/all",
    ], ["n1", "n2"]),
    "censo-agro-2017-comp2006-t1120-financiados-agricultura-familiar.csv": ("1120", [
        "t/1120/{n}/all/v/1990/p/2006/c12543/115948/c12896/all",
    ], ["n1", "n2"]),
    "censo-agro-2017-comp2006-t829-financiados-atividade-area.csv": ("829", [
        "t/829/{n}/all/v/1990/p/2006/c12542/115947/c218/0/c12544/0/c12517/all/c220/0",
        "t/829/{n}/all/v/1990/p/2006/c12542/115947/c218/0/c12544/0/c12517/113601/c220/all",
    ], ["n1", "n2"]),
}


def main():
    for arquivo, (tabela, caminhos, niveis) in JOBS.items():
        print(f"== {arquivo}")
        linhas = []
        for caminho in caminhos:
            for n in niveis:
                c = caminho.replace("{n}", n) if n else caminho
                url, dados = baixar(c)
                if len(dados) < 2:
                    print(f"  sem dados: {url}", file=sys.stderr)
                    continue
                linhas += linhas_da_resposta(dados, tabela, url)
        gravar(arquivo, linhas)


if __name__ == "__main__":
    main()
