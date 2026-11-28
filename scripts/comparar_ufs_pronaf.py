#!/usr/bin/env python3
"""Baixa a série do Pronaf por UF (BCB/SICOR) para testar se a queda em MT é específica.

Uso: python3 scripts/comparar_ufs_pronaf.py            # baixa e analisa
     python3 scripts/comparar_ufs_pronaf.py --so-analise
Saída: pesquisa/dados/bcb/sicor_ufs_pronaf.csv (mês × UF × subprograma, só Pronaf, 2020+)
       tabelas Markdown no stdout
Só biblioteca padrão.
"""
import csv
import json
import sys
import time
import urllib.parse
import urllib.request
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "pesquisa" / "dados" / "bcb" / "sicor_ufs_pronaf.csv"
SICOR = "https://olinda.bcb.gov.br/olinda/servico/SICOR/versao/v2/odata/ProgramaSubprogramaRegiaoUF"
CAMPOS = ["nomeUF", "MesEmissao", "AnoEmissao", "cdSubPrograma", "nomeSubPrograma",
          "QtdCusteio", "VlCusteio", "QtdInvestimento", "VlInvestimento",
          "QtdComercializacao", "VlComercializacao", "QtdIndustrializacao", "VlIndustrializacao"]
ANOS = range(2020, 2027)
LOTE = 5000  # páginas maiores dão HTTP 500

REGIAO = {**{u: "Norte" for u in "AC AM AP PA RO RR TO".split()},
          **{u: "Nordeste" for u in "AL BA CE MA PB PE PI RN SE".split()},
          **{u: "Centro-Oeste" for u in "DF GO MS MT".split()},
          **{u: "Sudeste" for u in "ES MG RJ SP".split()},
          **{u: "Sul" for u in "PR RS SC".split()}}


def get_json(url, tentativas=5):
    for i in range(tentativas):
        try:
            with urllib.request.urlopen(url, timeout=600) as r:
                return json.load(r)
        except Exception as e:  # noqa: BLE001
            if i == tentativas - 1:
                raise
            print(f"   falhou ({e}); nova tentativa", file=sys.stderr)
            time.sleep(10 * (i + 1))


def baixar_ano(ano):
    linhas, pulo = [], 0
    while True:
        filtro = urllib.parse.quote(f"cdPrograma eq '0001' and AnoEmissao eq '{ano}'", safe="'")
        url = f"{SICOR}?$filter={filtro}&$select={','.join(CAMPOS)}&$top={LOTE}&$format=json"
        if pulo:  # "$skip=0" provoca HTTP 500
            url += f"&$skip={pulo}"
        parte = get_json(url)["value"]
        print(f"ano {ano} skip={pulo}: {len(parte)}", file=sys.stderr)
        linhas += parte
        if len(parte) < LOTE:
            return linhas
        pulo += LOTE


def baixar():
    with ThreadPoolExecutor(max_workers=1) as ex:  # a API devolve 500 sob carga
        todas = [l for parte in ex.map(baixar_ano, ANOS) for l in parte]
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    with open(SAIDA, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=CAMPOS)
        w.writeheader()
        w.writerows(todas)


def pct(a, b):
    return f"{100 * (a / b - 1):+.1f}%".replace(".", ",") if b else "–"


def fmt(x):
    return f"{x:,.0f}".replace(",", ".")


def agregar_microdados(pasta):
    """Alternativa à API: lê SICOR_OPERACAO_BASICA_ESTADO_<ano>.gz (dados brutos do BCB,
    https://www.bcb.gov.br/htms/sicor/DadosBrutos/) e agrega o Pronaf (CD_PROGRAMA 0001)
    por UF × mês × subprograma. Contrato = REF_BACEN distinto; valor = VL_PARC_CREDITO."""
    import gzip
    agg = defaultdict(lambda: [set(), 0.0])
    for ano_ in ANOS:
        arq = Path(pasta) / f"SICOR_OPERACAO_BASICA_ESTADO_{ano_}.gz"
        if not arq.exists():
            print(f"faltando {arq}", file=sys.stderr)
            continue
        with gzip.open(arq, "rt", encoding="latin-1", newline="") as f:
            leitor = csv.reader(f, delimiter=";")
            cab = [c.lstrip("#") for c in next(leitor)]
            i = {c: cab.index(c) for c in ("REF_BACEN", "DT_EMISSAO", "CD_PROGRAMA", "CD_SUBPROGRAMA",
                                             "CD_ESTADO", "VL_PARC_CREDITO")}
            for r in leitor:
                if len(r) < len(cab) or r[i["CD_PROGRAMA"]] != "0001":
                    continue
                d, m, a = r[i["DT_EMISSAO"]].split("/")
                k = (r[i["CD_ESTADO"]], a, m, r[i["CD_SUBPROGRAMA"]])
                agg[k][0].add(r[i["REF_BACEN"]])
                agg[k][1] += float(r[i["VL_PARC_CREDITO"]] or 0)
        print(f"microdados {ano_} ok", file=sys.stderr)
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    with open(SAIDA, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["nomeUF", "AnoEmissao", "MesEmissao", "cdSubPrograma", "QtdTotal", "VlTotal"])
        for (uf, a, m, sp), (refs, val) in sorted(agg.items()):
            w.writerow([uf, a, m, sp, len(refs), round(val, 2)])


def analisar():
    rows = list(csv.DictReader(open(SAIDA, encoding="utf-8")))
    fin = ["Custeio", "Investimento", "Comercializacao", "Industrializacao"]
    # aceita o formato da API (Qtd/Vl por finalidade) e o dos microdados (QtdTotal/VlTotal)
    q = lambda r: int(r["QtdTotal"]) if "QtdTotal" in r else sum(int(r[f"Qtd{k}"]) for k in fin)  # noqa: E731
    v = lambda r: float(r["VlTotal"]) if "VlTotal" in r else sum(float(r[f"Vl{k}"]) for k in fin)  # noqa: E731
    sub = lambda r: int(r["cdSubPrograma"] or -1)  # noqa: E731  "0001" (microdados) == "1" (API)
    custeio = lambda r: sub(r) == 1  # noqa: E731  CUSTEIO (MCR 10-4)
    ref_agr = lambda r: sub(r) == 54  # noqa: E731  REFORMA AGRÁRIA (MCR 10-3)
    ano = defaultdict(lambda: defaultdict(float))  # (uf, ano) -> métricas
    mes = defaultdict(lambda: defaultdict(float))  # (uf, aaaamm) -> contratos
    for r in rows:
        k = (r["nomeUF"], r["AnoEmissao"])
        ano[k]["qtd"] += q(r)
        ano[k]["val"] += v(r)
        ano[k]["qtd_sem_ra"] += 0 if ref_agr(r) else q(r)
        if custeio(r):
            ano[k]["custeio"] += q(r)
        mes[(r["nomeUF"], r["AnoEmissao"] + r["MesEmissao"])]["qtd"] += q(r)
        if custeio(r):
            mes[(r["nomeUF"], r["AnoEmissao"] + r["MesEmissao"])]["custeio"] += q(r)
    ufs = sorted({u for u, _ in ano})
    ult_mes = max(r["AnoEmissao"] + r["MesEmissao"] for r in rows)
    out = [f"Dados até {ult_mes[:4]}-{ult_mes[4:]}.\n"]

    # 1. variação 2021->2025 por UF
    out.append("## Variação do Pronaf por UF, 2021→2025 (contratos)\n")
    out.append("| # | UF | Região | Contratos 2021 | Contratos 2025 | Var. contratos | Custeio 2022 | Custeio 2025 | Var. custeio 22→25 | Var. valor nominal |")
    out.append("|---|---|---|---|---|---|---|---|---|---|")
    lst = []
    for u in ufs:
        a, b = ano[(u, "2021")], ano[(u, "2025")]
        lst.append((b["qtd"] / a["qtd"] - 1 if a["qtd"] else 0, u, a, b, ano[(u, "2022")]))
    lst.sort()
    for i, (var, u, a, b, c22) in enumerate(lst, 1):
        mark = "**" if u == "MT" else ""
        out.append(f"| {i} | {mark}{u}{mark} | {REGIAO.get(u, '?')} | {fmt(a['qtd'])} | {fmt(b['qtd'])} | "
                   f"{pct(b['qtd'], a['qtd'])} | {fmt(c22['custeio'])} | {fmt(b['custeio'])} | "
                   f"{pct(b['custeio'], c22['custeio'])} | {pct(b['val'], a['val'])} |")

    # 2. por região e Brasil, série anual
    out.append("\n## Contratos Pronaf por região (anual)\n")
    anos = [str(a) for a in ANOS]
    out.append("| Região | " + " | ".join(anos) + " | Var. 21→25 |")
    out.append("|---|" + "---|" * (len(anos) + 1))
    grupos = {"Brasil": ufs, "MT": ["MT"]}
    for rg in ["Norte", "Nordeste", "Centro-Oeste", "Sudeste", "Sul"]:
        grupos[rg] = [u for u in ufs if REGIAO.get(u) == rg]
    grupos["Centro-Oeste sem MT"] = [u for u in grupos["Centro-Oeste"] if u != "MT"]
    for g, us in grupos.items():
        s = {a: sum(ano[(u, a)]["qtd"] for u in us) for a in anos}
        out.append(f"| {g} | " + " | ".join(fmt(s[a]) for a in anos) + f" | {pct(s['2025'], s['2021'])} |")
    out.append("\n### Mesma tabela, só Pronaf Custeio (MCR 10-4)\n")
    out.append("| Região | " + " | ".join(anos) + " | Var. 22→25 |")
    out.append("|---|" + "---|" * (len(anos) + 1))
    for g, us in grupos.items():
        s = {a: sum(ano[(u, a)]["custeio"] for u in us) for a in anos}
        out.append(f"| {g} | " + " | ".join(fmt(s[a]) for a in anos) + f" | {pct(s['2025'], s['2022'])} |")

    # 3. timing: semestres (jan-jun / jul-dez) MT vs Brasil vs CO sem MT, índice 2022S1=100
    out.append("\n## Timing: contratos Pronaf por semestre-calendário (índice 2021-S2 = 100)\n")
    sems = []
    for a in anos:
        sems += [(a, "S1", [f"{m:02d}" for m in range(1, 7)]), (a, "S2", [f"{m:02d}" for m in range(7, 13)])]
    sems = [s for s in sems if s[0] + s[2][0] <= ult_mes]
    out.append("| Grupo | " + " | ".join(f"{a}-{s}" for a, s, _ in sems) + " |")
    out.append("|---|" + "---|" * len(sems))
    for g in ["Brasil", "MT", "Centro-Oeste sem MT", "Norte", "Sul"]:
        us = grupos[g]
        vals = [sum(mes[(u, a + m)]["qtd"] for u in us for m in ms) for a, _, ms in sems]
        base = vals[[f"{a}-{s}" for a, s, _ in sems].index("2021-S2")]
        out.append(f"| {g} | " + " | ".join(f"{100 * x / base:.0f}" for x in vals) + " |")

    # resumo numérico para correlação externa
    with open(SAIDA.with_name("sicor_ufs_pronaf_anual.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["uf", "regiao", "ano", "contratos", "valor", "contratos_custeio", "contratos_sem_reforma_agraria"])
        for (u, a), d in sorted(ano.items()):
            w.writerow([u, REGIAO.get(u, ""), a, int(d["qtd"]), round(d["val"], 2), int(d["custeio"]), int(d["qtd_sem_ra"])])
    print("\n".join(out))


# ---------------------------------------------------------------- CAF (MDA)
CAF_PAGINA = ("https://www.gov.br/mda/pt-br/acesso-a-informacao/acoes-e-programas/programas-projetos-acoes-obras-"
              "e-atividades/cadastro-nacional-da-agricultura-familiar/transparencia")
CAF_SAIDA = RAIZ / "pesquisa" / "dados" / "mda" / "caf_dap_ativos_por_uf.csv"
UFS = set(REGIAO)


def _xlsx_abas(caminho):
    """Leitor mínimo de .xlsx (zip + XML) só com a biblioteca padrão."""
    import re
    import xml.etree.ElementTree as ET
    import zipfile
    ns = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
          "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}
    z = zipfile.ZipFile(caminho)
    wb = ET.fromstring(z.read("xl/workbook.xml"))
    rels = {r.get("Id"): r.get("Target") for r in ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))}
    ss = []
    if "xl/sharedStrings.xml" in z.namelist():
        for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall("m:si", ns):
            ss.append("".join(t.text or "" for t in si.iter(f"{{{ns['m']}}}t")))

    def col(ref):
        n = 0
        for ch in re.match(r"[A-Z]+", ref).group():
            n = n * 26 + ord(ch) - 64
        return n - 1

    def linhas(alvo):
        with z.open(alvo) as f:
            for _, el in ET.iterparse(f):
                if el.tag == f"{{{ns['m']}}}row":
                    r = {}
                    for c in el.findall("m:c", ns):
                        v, t = c.find("m:v", ns), c.get("t")
                        if t == "inlineStr":
                            r[col(c.get("r"))] = "".join(x.text or "" for x in c.iter(f"{{{ns['m']}}}t"))
                        elif v is not None:
                            r[col(c.get("r"))] = ss[int(v.text)] if t == "s" else v.text
                    if r:
                        yield [r.get(k, "") for k in range(max(r) + 1)]
                    el.clear()
    abas = {}
    for s in wb.find("m:sheets", ns):
        alvo = rels[s.get(f"{{{ns['r']}}}id")].lstrip("/")
        abas[s.get("name")] = (lambda a=(alvo if alvo.startswith("xl/") else "xl/" + alvo): linhas(a))
    return abas


def _resumo_uf(linhas_aba):
    """Lê o bloco 'RESUMO - UF' (colunas Região, UF, FÍSICA...) e a data de extração."""
    import re
    ext, col_uf, res = None, None, {}
    for r in linhas_aba():
        txt = " ".join(map(str, r))
        if ext is None and "Extra" in txt:
            m = re.search(r"(\d\d)/(\d\d)/(\d{4})", txt)
            ext = f"{m.group(3)}-{m.group(2)}-{m.group(1)}" if m else None
        if col_uf is None:
            for i in range(len(r) - 2):
                if r[i] == "Região" and r[i + 1] == "UF":
                    col_uf = i + 1
        elif len(r) > col_uf + 1 and r[col_uf] in UFS:
            res[r[col_uf]] = int(float(r[col_uf + 1] or 0))
    return ext, res


def baixar_caf(pasta_tmp):
    """Baixa todas as planilhas mensais do CAF listadas na página de transparência e extrai CAF/DAP PF por UF."""
    import re
    pasta_tmp = Path(pasta_tmp)
    pasta_tmp.mkdir(parents=True, exist_ok=True)
    html = urllib.request.urlopen(CAF_PAGINA, timeout=120).read().decode("utf-8", "replace")
    urls = sorted(set(re.findall(r'href="([^"]+\.xlsx)"', html)))
    saida = []
    for u in urls:
        arq = pasta_tmp / Path(urllib.parse.urlparse(u).path).name
        if not arq.exists():
            urllib.request.urlretrieve(u, arq)
        abas = _xlsx_abas(arq)
        aba_caf = next(a for a in ("QTD CAF PF PJ", "GERAL") if a in abas)
        ext, caf = _resumo_uf(abas[aba_caf])
        dap = _resumo_uf(abas["QTD DAP PF PJ"])[1] if "QTD DAP PF PJ" in abas else {}
        print(f"CAF {arq.name}: extração {ext}, CAF PF Brasil {sum(caf.values())}", file=sys.stderr)
        for uf in sorted(UFS):
            saida.append({"extracao": ext, "arquivo": arq.name, "uf": uf, "regiao": REGIAO[uf],
                          "caf_pf": caf.get(uf, ""), "dap_pf": dap.get(uf, "") if dap else ""})
    saida.sort(key=lambda d: (d["extracao"], d["uf"]))
    CAF_SAIDA.parent.mkdir(parents=True, exist_ok=True)
    with open(CAF_SAIDA, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(saida[0]))
        w.writeheader()
        w.writerows(saida)


SIGLA = {"Rondônia": "RO", "Acre": "AC", "Amazonas": "AM", "Roraima": "RR", "Pará": "PA", "Amapá": "AP",
         "Tocantins": "TO", "Maranhão": "MA", "Piauí": "PI", "Ceará": "CE", "Rio Grande do Norte": "RN",
         "Paraíba": "PB", "Pernambuco": "PE", "Alagoas": "AL", "Sergipe": "SE", "Bahia": "BA",
         "Minas Gerais": "MG", "Espírito Santo": "ES", "Rio de Janeiro": "RJ", "São Paulo": "SP",
         "Paraná": "PR", "Santa Catarina": "SC", "Rio Grande do Sul": "RS", "Mato Grosso do Sul": "MS",
         "Mato Grosso": "MT", "Goiás": "GO", "Distrito Federal": "DF"}


def af_censo2017_por_uf():
    """Estabelecimentos da agricultura familiar por UF (Censo Agro 2017, SIDRA 6754)."""
    url = ("https://servicodados.ibge.gov.br/api/v3/agregados/6754/periodos/2017/variaveis/183?"
           "localidades=N3%5Ball%5D&classificacao=829%5B46304%5D%7C220%5B110085%5D%7C12517%5B113601%5D%7C221%5B111195%5D")
    return {SIGLA[s["localidade"]["nome"]]: int(s["serie"]["2017"])
            for s in get_json(url)[0]["resultados"][0]["series"]}


def cobertura_caf():
    """Cobertura documental (CAF+DAP) ÷ estabelecimentos AF 2017, por UF; série mensal de MT."""
    af = af_censo2017_por_uf()
    rows = list(csv.DictReader(open(CAF_SAIDA, encoding="utf-8")))
    datas = sorted({r["extracao"] for r in rows})
    d0, d1 = datas[0], datas[-1]
    d_dap = max(r["extracao"] for r in rows if r["dap_pf"])
    g = {(r["extracao"], r["uf"]): r for r in rows}
    n = lambda d, u, c: int(g[(d, u)][c] or 0)  # noqa: E731
    lst = []
    for u in af:
        c0 = n(d0, u, "caf_pf") + n(d0, u, "dap_pf")
        cd = n(d_dap, u, "caf_pf") + n(d_dap, u, "dap_pf")
        c1 = n(d1, u, "caf_pf")
        lst.append((c0 / af[u], u, c0, cd, c1))
    out = ["## Cobertura documental: (CAF + DAP válidas) ÷ estabelecimentos AF do Censo 2017\n",
           f"| # | UF | Região | Estab. AF 2017 | CAF+DAP {d0} | Cobertura {d0} | CAF+DAP {d_dap} | CAF {d1} | Cobertura {d1} |",
           "|---|---|---|---|---|---|---|---|---|"]
    for i, (cob, u, c0, cd, c1) in enumerate(sorted(lst), 1):
        m = "**" if u == "MT" else ""
        out.append(f"| {i} | {m}{u}{m} | {REGIAO[u]} | {fmt(af[u])} | {fmt(c0)} | {100 * cob:.0f}% | "
                   f"{fmt(cd)} | {fmt(c1)} | {100 * c1 / af[u]:.0f}% |")
    ta, t0, t1 = sum(af.values()), sum(x[2] for x in lst), sum(x[4] for x in lst)
    out.append(f"| | Brasil | – | {fmt(ta)} | {fmt(t0)} | {100 * t0 / ta:.0f}% | – | {fmt(t1)} | {100 * t1 / ta:.0f}% |")
    out.append("\n### MT mês a mês\n\n| Extração | CAF PF | DAP PF | Soma |\n|---|---|---|---|")
    for d in datas:
        c, dp = n(d, "MT", "caf_pf"), n(d, "MT", "dap_pf")
        out.append(f"| {d} | {fmt(c)} | {fmt(dp) if dp else '–'} | {fmt(c + dp)} |")
    with open(CAF_SAIDA.with_name("cobertura_caf_por_uf.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["uf", "regiao", "estab_af_2017", f"caf_mais_dap_{d0}", f"caf_mais_dap_{d_dap}", f"caf_{d1}"])
        for _, u, c0, cd, c1 in sorted(lst, key=lambda x: x[1]):
            w.writerow([u, REGIAO[u], af[u], c0, cd, c1])
    print("\n".join(out))


if __name__ == "__main__":
    if "--cobertura" in sys.argv:
        cobertura_caf()
        sys.exit()
    if "--caf" in sys.argv:  # python3 scripts/comparar_ufs_pronaf.py --caf <pasta_temporaria>
        baixar_caf(sys.argv[sys.argv.index("--caf") + 1])
        sys.exit()
    if "--microdados" in sys.argv:  # python3 scripts/comparar_ufs_pronaf.py --microdados <pasta_com_gz>
        agregar_microdados(sys.argv[sys.argv.index("--microdados") + 1])
    elif "--so-analise" not in sys.argv:
        baixar()
    analisar()
