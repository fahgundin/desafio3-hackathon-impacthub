#!/usr/bin/env python3
"""Baixa a Matriz de Dados do Crédito Rural (MDCR/SICOR, Banco Central) e agrega por safra.

Fonte: API OData Olinda do Banco Central
  https://olinda.bcb.gov.br/olinda/servico/SICOR/versao/v2/odata
Só lê da internet (HTTP GET). Escreve apenas em pesquisa/dados/ (CSV agregados)
e num diretório de cache local (não versionado) com os JSON anuais brutos.

Uso:
  python scripts/sicor-baixar-mdcr.py --cache <dir-cache> [--ini 2022] [--fim 2026] [--so uf|faixa|produto]

Conjuntos baixados (um pedido por ano de emissão, repetido em caso de erro, porque a
API devolve HTTP 500 de forma intermitente e fica mais instável com pedidos simultâneos
ou por mês; um ano inteiro de ProgramaSubprogramaRegiaoUF tem cerca de 8 MB):
  ProgramaSubprogramaRegiaoUF -> sicor-uf-programa-safra.csv e sicor-uf-programa-ano.csv
  FaixaUF                     -> sicor-faixa-programa-safra.csv
  CusteioRegiaoUFProduto / InvestRegiaoUFProduto / ComercRegiaoUFProduto
                              -> sicor-produto-uf-safra.csv

Safra = julho a junho (mês >= 7 pertence à safra AAAA/AAAA+1).
"""
import argparse
import csv
import gzip
import json
import sys
import time
import urllib.parse
import urllib.request
from collections import defaultdict
from pathlib import Path

BASE = "https://olinda.bcb.gov.br/olinda/servico/SICOR/versao/v2/odata"
RAIZ = Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "pesquisa" / "dados"

UF_REGIAO = {
    "AC": "NORTE", "AM": "NORTE", "AP": "NORTE", "PA": "NORTE", "RO": "NORTE", "RR": "NORTE", "TO": "NORTE",
    "AL": "NORDESTE", "BA": "NORDESTE", "CE": "NORDESTE", "MA": "NORDESTE", "PB": "NORDESTE",
    "PE": "NORDESTE", "PI": "NORDESTE", "RN": "NORDESTE", "SE": "NORDESTE",
    "DF": "CENTRO-OESTE", "GO": "CENTRO-OESTE", "MS": "CENTRO-OESTE", "MT": "CENTRO-OESTE",
    "ES": "SUDESTE", "MG": "SUDESTE", "RJ": "SUDESTE", "SP": "SUDESTE",
    "PR": "SUL", "RS": "SUL", "SC": "SUL",
}
JANELA = [(2022, 7)]  # primeiro mês incluído (início da safra 2022/23); ajustado em main()
FINALIDADES = ["Custeio", "Investimento", "Comercializacao", "Industrializacao"]


def safra(ano: int, mes: int) -> str:
    return f"{ano}/{str(ano + 1)[2:]}" if mes >= 7 else f"{ano - 1}/{str(ano)[2:]}"


def buscar(entidade: str, ano: int, cache: Path, tentativas: int = 60):
    arq = cache / f"{entidade}-{ano}.json.gz"
    if arq.exists():
        return json.loads(gzip.decompress(arq.read_bytes()).decode("utf-8"))
    url = (f"{BASE}/{entidade}?$top=1000000&$format=json&$filter="
           + urllib.parse.quote(f"AnoEmissao eq '{ano}'", safe="'"))
    for i in range(tentativas):
        try:
            with urllib.request.urlopen(url, timeout=600) as r:
                bruto = r.read()
            dados = json.loads(bruto.decode("utf-8", errors="replace"))["value"]
            arq.write_bytes(gzip.compress(json.dumps(dados).encode("utf-8")))
            return dados
        except Exception as e:  # a API devolve 500 de forma intermitente
            print(f"  tentativa {i + 1} falhou ({entidade} {ano}): {e}", file=sys.stderr, flush=True)
            time.sleep(min(10 * (i + 1), 60))
    raise RuntimeError(f"falha ao baixar {entidade} {ano}")


def linhas_do_periodo(entidade, anos, cache):
    """Gera (ano, mes, linha) para cada linha do conjunto, ano a ano."""
    for ano in anos:
        dados = buscar(entidade, ano, cache)
        print(f"{entidade} {ano}: {len(dados)} linhas", flush=True)
        for r in dados:
            yield int(r["AnoEmissao"]), int(r["MesEmissao"]), r


def escrever(nome, cab, linhas):
    caminho = SAIDA / nome
    with open(caminho, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(cab)
        w.writerows(linhas)
    print(f"escrito {caminho} ({len(linhas)} linhas)")


def n(v):
    return v if v is not None else 0


def agregar_uf_programa(anos, cache, ate):
    acc = defaultdict(lambda: [0.0] * 8)
    acc_ano = defaultdict(lambda: [0.0] * 8)  # ano civil, para comparar com séries por ano (ex.: MT)
    nomes = {}
    for ano, mes, r in linhas_do_periodo("ProgramaSubprogramaRegiaoUF", anos, cache):
        if not (JANELA[0] <= (ano, mes) <= ate):
            continue
        s = safra(ano, mes)
        uf = (r.get("nomeUF") or "").strip()
        nomes.setdefault(("p", r["cdPrograma"]), r["nomePrograma"])
        nomes.setdefault(("s", r["cdPrograma"], r["cdSubPrograma"]), r["nomeSubPrograma"])
        a = acc[(s, uf, r["cdPrograma"], r["cdSubPrograma"], r["Atividade"])]
        b = acc_ano[(ano, uf, r["cdPrograma"], r["cdSubPrograma"])]
        for j, f in enumerate(FINALIDADES):
            a[2 * j] += n(r["Qtd" + f])
            a[2 * j + 1] += n(r["Vl" + f])
            b[2 * j] += n(r["Qtd" + f])
            b[2 * j + 1] += n(r["Vl" + f])

    def fmt(v):
        return [int(v[0]), round(v[1], 2), int(v[2]), round(v[3], 2), int(v[4]), round(v[5], 2),
                int(v[6]), round(v[7], 2)]

    cab_val = ["qtd_custeio", "vl_custeio", "qtd_investimento", "vl_investimento",
               "qtd_comercializacao", "vl_comercializacao", "qtd_industrializacao", "vl_industrializacao"]
    escrever("sicor-uf-programa-safra.csv",
             ["safra", "regiao", "uf", "cd_programa", "programa", "cd_subprograma", "subprograma", "atividade"] + cab_val,
             [[k[0], UF_REGIAO.get(k[1], "ND"), k[1], k[2], nomes[("p", k[2])], k[3], nomes[("s", k[2], k[3])], k[4]]
              + fmt(v) for k, v in sorted(acc.items())])
    escrever("sicor-uf-programa-ano.csv",
             ["ano_emissao", "regiao", "uf", "cd_programa", "programa", "cd_subprograma", "subprograma"] + cab_val,
             [[k[0], UF_REGIAO.get(k[1], "ND"), k[1], k[2], nomes[("p", k[2])], k[3], nomes[("s", k[2], k[3])]]
              + fmt(v) for k, v in sorted(acc_ano.items())])


def agregar_faixa(anos, cache, ate):
    acc = defaultdict(lambda: [0.0] * 8)
    for ano, mes, r in linhas_do_periodo("FaixaUF", anos, cache):
        if not (JANELA[0] <= (ano, mes) <= ate):
            continue
        a = acc[(safra(ano, mes), int(r["idx"]), r["faixa"].strip('"'), r["cdPrograma"])]
        for j, f in enumerate(FINALIDADES):
            a[2 * j] += n(r["Qtd" + f])
            a[2 * j + 1] += n(r["Vl" + f])
    escrever("sicor-faixa-programa-safra.csv",
             ["safra", "idx_faixa", "faixa", "cd_programa",
              "qtd_custeio", "vl_custeio", "qtd_investimento", "vl_investimento",
              "qtd_comercializacao", "vl_comercializacao", "qtd_industrializacao", "vl_industrializacao"],
             [list(k) + [int(v[0]), round(v[1], 2), int(v[2]), round(v[3], 2), int(v[4]), round(v[5], 2),
                         int(v[6]), round(v[7], 2)] for k, v in sorted(acc.items())])


def agregar_produto(anos, cache, ate):
    """Produto x UF x programa x finalidade, por safra."""
    acc = defaultdict(lambda: [0.0, 0.0])
    defs = [("CusteioRegiaoUFProduto", "custeio", "QtdCusteio", "VlCusteio"),
            ("InvestRegiaoUFProduto", "investimento", "QtdInvest", "VlInvest"),
            ("ComercRegiaoUFProduto", "comercializacao", "QtdComerc", "VlComerc")]
    for ent, fin, cq, cv in defs:
        for ano, mes, r in linhas_do_periodo(ent, anos, cache):
            if not (JANELA[0] <= (ano, mes) <= ate):
                continue
            uf = (r.get("nomeUF") or "").strip()
            k = (safra(ano, mes), UF_REGIAO.get(uf, "ND"), uf, r["cdPrograma"], r["Atividade"],
                 (r["nomeProduto"] or "").strip().strip('"'), fin)
            acc[k][0] += n(r.get(cq))
            acc[k][1] += n(r.get(cv))
    escrever("sicor-produto-uf-safra.csv",
             ["safra", "regiao", "uf", "cd_programa", "atividade", "produto", "finalidade", "qtd", "valor"],
             [list(k) + [int(v[0]), round(v[1], 2)] for k, v in sorted(acc.items())])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", required=True, help="diretório para os JSON anuais brutos (fora do repositório)")
    ap.add_argument("--ini", type=int, default=2022, help="primeiro ano de emissão (a safra 2022/23 começa em 2022-07)")
    ap.add_argument("--fim", type=int, default=2026)
    ap.add_argument("--ate", default="2026-10", help="último mês de emissão incluído (AAAA-MM)")
    ap.add_argument("--so", choices=["uf", "produto", "faixa"], help="roda só um conjunto")
    args = ap.parse_args()
    cache = Path(args.cache)
    cache.mkdir(parents=True, exist_ok=True)
    SAIDA.mkdir(parents=True, exist_ok=True)
    anos = list(range(args.ini, args.fim + 1))
    a, m = map(int, args.ate.split("-"))
    ate = (a, m)
    JANELA[0] = (args.ini, 7)  # jan a jun do primeiro ano pertencem à safra anterior e ficam de fora
    if args.so in (None, "uf"):
        agregar_uf_programa(anos, cache, ate)
    if args.so in (None, "faixa"):
        agregar_faixa(anos, cache, ate)
    if args.so in (None, "produto"):
        agregar_produto(anos, cache, ate)


if __name__ == "__main__":
    main()
