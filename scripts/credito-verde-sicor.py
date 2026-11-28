#!/usr/bin/env python3
"""Agrega a Matriz de Dados do Crédito Rural (SICOR/BCB) por safra para o eixo ambiental, frente A.

Fonte: API OData Olinda do Banco Central (endpoint ProgramaSubprogramaRegiaoUF, nacional, todas as UFs)
  https://olinda.bcb.gov.br/olinda/servico/SICOR/versao/v2/odata
Só lê da internet (HTTP GET, User-Agent genérico de pesquisa). Escreve apenas CSVs agregados em
pesquisa/eixo-ambiental/dados/ e um cache local (não versionado) com os JSON anuais.

Uso:
  python scripts/credito-verde-sicor.py --cache <dir-cache> [--ini 2022] [--fim 2026]

Saídas (safra = julho a junho; mês >= 7 pertence à safra AAAA/AAAA+1):
  credito-verde-sicor-programa-safra.csv   -> contratos e valor por safra x programa x subprograma
                                              (custeio + investimento + comercialização + industrialização)
  credito-verde-sicor-resumo-safra.csv     -> total do crédito rural, total do Pronaf, e linhas verdes
                                              (classificação por regra de nome, documentada no README)

A API devolve HTTP 500 de forma intermitente; o script repete a consulta. Um ano tem cerca de 8 MB.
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
SAIDA = RAIZ / "pesquisa" / "eixo-ambiental" / "dados"
UA = "pesquisa-hacka-clima/1.0 (pesquisa academica; leitura da API publica do BCB)"


def safra(ano: int, mes: int) -> str:
    return f"{ano}/{str(ano + 1)[2:]}" if mes >= 7 else f"{ano - 1}/{str(ano)[2:]}"


def buscar(ano: int, cache: Path, tentativas: int = 60):
    arq = cache / f"ProgramaSubprogramaRegiaoUF-{ano}.json.gz"
    if arq.exists():
        return json.loads(gzip.decompress(arq.read_bytes()).decode("utf-8"))
    url = (f"{BASE}/ProgramaSubprogramaRegiaoUF?$top=1000000&$format=json&$filter="
           + urllib.parse.quote(f"AnoEmissao eq '{ano}'", safe="'"))
    for i in range(tentativas):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Encoding": "gzip"})
            with urllib.request.urlopen(req, timeout=240) as r:
                raw = r.read()
                if r.headers.get("Content-Encoding") == "gzip":
                    raw = gzip.decompress(raw)
            dados = json.loads(raw.decode("utf-8"))["value"]
            arq.write_bytes(gzip.compress(json.dumps(dados).encode("utf-8")))
            return dados
        except Exception as e:  # noqa: BLE001
            print(f"  ano {ano}: tentativa {i + 1} falhou ({type(e).__name__}: {e})", file=sys.stderr)
            time.sleep(min(5 + i, 20))
    raise SystemExit(f"falha ao baixar {ano}")


def num(x):
    try:
        return float(x or 0)
    except (TypeError, ValueError):
        return 0.0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", required=True)
    ap.add_argument("--ini", type=int, default=2022)
    ap.add_argument("--fim", type=int, default=2026)
    a = ap.parse_args()
    cache = Path(a.cache)
    cache.mkdir(parents=True, exist_ok=True)
    SAIDA.mkdir(parents=True, exist_ok=True)

    # (safra, cdPrograma, nomePrograma, cdSubPrograma, nomeSubPrograma) -> [qtd, valor]
    agg = defaultdict(lambda: [0.0, 0.0])
    meses = defaultdict(set)  # safra -> meses (AAAA-MM) com dados
    for ano in range(a.ini, a.fim + 1):
        print(f"baixando {ano}...", file=sys.stderr)
        for r in buscar(ano, cache):
            s = safra(int(r["AnoEmissao"]), int(r["MesEmissao"]))
            k = (s, r["cdPrograma"], r["nomePrograma"], str(r["cdSubPrograma"]), r["nomeSubPrograma"])
            qtd = sum(num(r.get(f"Qtd{f}")) for f in ("Custeio", "Investimento", "Comercializacao", "Industrializacao"))
            val = sum(num(r.get(f"Vl{f}")) for f in ("Custeio", "Investimento", "Comercializacao", "Industrializacao"))
            agg[k][0] += qtd
            agg[k][1] += val
            meses[s].add(f"{int(r['AnoEmissao'])}-{int(r['MesEmissao']):02d}")

    with open(SAIDA / "credito-verde-sicor-programa-safra.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["safra", "cdPrograma", "nomePrograma", "cdSubPrograma", "nomeSubPrograma", "contratos", "valor_reais"])
        for k in sorted(agg):
            w.writerow([*k, int(agg[k][0]), round(agg[k][1], 2)])
    print("ok: programa-safra", file=sys.stderr)

    # ---- resumo por safra ----
    # grupo -> função que decide se (cdPrograma, cdSubPrograma) pertence ao grupo
    grupos = [
        ("credito_rural_total", lambda p, sp: True),
        ("pronaf_total", lambda p, sp: p == "0001"),
        ("pronaf_custeio", lambda p, sp: p == "0001" and sp == "1"),
        ("pronaf_mais_alimentos", lambda p, sp: p == "0001" and sp == "2"),
        ("pronaf_microcredito_grupo_b", lambda p, sp: p == "0001" and sp == "56"),
        ("pronaf_bioeconomia", lambda p, sp: p == "0001" and sp in ("52", "110550")),
        ("pronaf_semiarido", lambda p, sp: p == "0001" and sp == "5"),
        ("pronaf_floresta", lambda p, sp: p == "0001" and sp == "4"),
        ("pronaf_agroecologia", lambda p, sp: p == "0001" and sp == "8"),
        ("pronaf_mulher", lambda p, sp: p == "0001" and sp == "57"),
        ("pronaf_jovem", lambda p, sp: p == "0001" and sp == "6"),
        ("renovagro_e_abc_mais", lambda p, sp: p in ("0222", "0156")),
        ("pronamp", lambda p, sp: p == "0050"),
    ]
    # linhas verdes do Pronaf = bioeconomia + semiarido + floresta + agroecologia
    verdes_pronaf = ("pronaf_bioeconomia", "pronaf_semiarido", "pronaf_floresta", "pronaf_agroecologia")
    saf = sorted({k[0] for k in agg})
    tabela = defaultdict(lambda: defaultdict(lambda: [0.0, 0.0]))
    for k, (q, v) in agg.items():
        for nome, f in grupos:
            if f(k[1], k[3]):
                tabela[k[0]][nome][0] += q
                tabela[k[0]][nome][1] += v
    with open(SAIDA / "credito-verde-sicor-resumo-safra.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["safra", "meses_com_dados", "grupo", "contratos", "valor_reais",
                    "pct_valor_do_credito_rural_total", "pct_valor_do_pronaf"])
        for s_ in saf:
            t = tabela[s_]
            tot_v = t["credito_rural_total"][1] or 1
            pr_v = t["pronaf_total"][1] or 1
            linhas = [(n, t[n][0], t[n][1]) for n, _ in grupos]
            q_verde = sum(t[n][0] for n in verdes_pronaf)
            v_verde = sum(t[n][1] for n in verdes_pronaf)
            linhas.append(("pronaf_linhas_verdes_soma", q_verde, v_verde))
            for n, q, v in linhas:
                pct_pr = round(100 * v / pr_v, 3) if n.startswith("pronaf") else ""
                w.writerow([s_, len(meses[s_]), n, int(q), round(v, 2), round(100 * v / tot_v, 3), pct_pr])
    print("ok: resumo-safra", file=sys.stderr)


if __name__ == "__main__":
    main()
