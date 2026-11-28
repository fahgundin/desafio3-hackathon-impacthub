#!/usr/bin/env python3
"""Gera pesquisa/analises/motivos-sem-financiamento.html a partir dos CSVs do repositorio.

Uso: python -I scripts/gerar-html-motivos.py
"""
import csv
from html import escape
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DADOS = RAIZ / "pesquisa/dados"
SAIDA = RAIZ / "pesquisa/analises/motivos-sem-financiamento.html"


def ler(nome):
    with open(DADOS / nome, encoding="utf-8") as f:
        return list(csv.DictReader(f))


base = ler("censo-agro-2006-outro-motivo.csv")


def linha(tabela, territorio, recorte, categoria, universo=None):
    for r in base:
        if (r["tabela"] == str(tabela) and r["territorio"] == territorio and r["recorte"] == recorte
                and r["categoria"] == categoria and (universo is None or r["universo"] == universo)):
            return r
    raise KeyError((tabela, territorio, recorte, categoria))


def af(territorio):
    return linha(1119, territorio, "total", "Agricultura familiar")


def n(v):
    return f"{v:.1f}".replace(".", ",")


def mil(v):
    return f"{int(v):,}".replace(",", ".")


def pct(r, campo, sobre="precisava"):
    return 100 * int(r[campo]) / int(r[sobre])


MOTIVOS = [("medo_de_dividas", "Medo de contrair dívidas"), ("outro_motivo", "Outro motivo"),
           ("burocracia", "Burocracia"), ("falta_pagamento_anterior", "Não pagou empréstimo anterior"),
           ("falta_garantia_pessoal", "Falta de garantia"), ("nao_sabe_como", "Não sabe como conseguir")]


def barras(itens, maximo=None):
    """itens: (rotulo, valor, classe, dica)."""
    maximo = maximo or max(v for _, v, *_ in itens)
    out = ['<div class="barras">']
    for rotulo, valor, classe, dica in itens:
        out.append(
            f'<div class="linha" tabindex="0" data-dica="{escape(dica)}"><span class="rot">{escape(rotulo)}</span>'
            f'<span class="trilho"><i class="{classe}" style="width:{valor / maximo * 82:.2f}%"></i>'
            f'<b>{n(valor)}%</b></span></div>')
    return "".join(out) + "</div>"


def duplas(itens, nomes):
    maximo = max(max(a, b) for _, a, b in itens)
    out = [f'<p class="legenda"><span><i class="s1"></i>{nomes[0]}</span><span><i class="s2"></i>{nomes[1]}</span></p>',
           '<div class="barras">']
    for rotulo, a, b in itens:
        out.append(f'<div class="linha" tabindex="0" data-dica="{escape(rotulo)}: {nomes[0]} {n(a)}% · {nomes[1]} {n(b)}%">'
                   f'<span class="rot">{escape(rotulo)}</span><span>')
        for v, c in ((a, "s1"), (b, "s2")):
            out.append(f'<span class="trilho"><i class="{c}" style="width:{v / maximo * 82:.2f}%"></i><b>{n(v)}%</b></span>')
        out.append("</span></div>")
    return "".join(out) + "</div>"


def tabela(cabecalho, linhas):
    th = "".join(f"<th>{escape(c)}</th>" for c in cabecalho)
    corpo = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in l) + "</tr>" for l in linhas)
    return f'<div class="rolagem"><table><thead><tr>{th}</tr></thead><tbody>{corpo}</tbody></table></div>'


def ver_dados(cabecalho, linhas):
    return f"<details><summary>Ver em tabela</summary>{tabela(cabecalho, linhas)}</details>"


br, mt = af("Brasil"), af("Mato Grosso")

# 1. todos os sem financiamento
todos = [("nao_precisou", "Não precisou")] + MOTIVOS
g1 = [(rot, pct(br, c, "sem_financiamento"),
       "s1" if c == "outro_motivo" else "cinza",
       f"{rot}: {mil(br[c])} estabelecimentos") for c, rot in todos]
g1.sort(key=lambda x: -x[1])

# 2. quem precisava, BR x MT
g2 = [(rot, pct(br, c), pct(mt, c)) for c, rot in MOTIVOS]

# 3. regioes
LOCAIS = ["Brasil", "Norte", "Nordeste", "Sudeste", "Sul", "Centro-Oeste", "Mato Grosso"]
regioes = tabela(["Motivo (% de quem precisava)"] + LOCAIS,
                 [[rot] + [n(pct(af(l), c)) for l in LOCAIS] for c, rot in MOTIVOS])

# 4. condicao da terra
CONDS = [("Assentado sem titulação definitiva", "Assentado sem título"), ("Arrendatário", "Arrendatário"),
         ("Ocupante", "Ocupante"), ("Produtor sem área", "Sem área"), ("Proprietário", "Proprietário"),
         ("Parceiro", "Parceiro")]
g4, t4 = [], []
for chave, rot in CONDS:
    r = linha(1887, "Brasil", "condicao", chave)
    m = linha(1887, "Mato Grosso", "condicao", chave)
    v = float(r["pct_outro_entre_quem_precisava"])
    g4.append((rot, v, "s1" if "Assentado" in chave else "cinza", f"{rot}: {mil(r['outro_motivo'])} de {mil(r['precisava'])}"))
    t4.append([rot, n(v), mil(r["precisava"]), n(float(m["pct_outro_entre_quem_precisava"])), mil(m["precisava"])])

# 5. area
AREAS = [r for r in base if r["recorte"] == "area" and r["categoria"] != "Total"]
g5 = [(r["categoria"].replace("De ", "").replace("Mais de 0 a ", "até "), float(r["pct_outro_entre_quem_precisava"]),
       "s1" if r["categoria"] in ("De 500 a menos de 1.000 ha", "De 1.000 a menos de 2.500 ha", "De 2.500 ha e mais") else "cinza",
       f"{r['categoria']}: {mil(r['outro_motivo'])} de {mil(r['precisava'])}") for r in AREAS]

# CNA 2021, Tabela 4 (fonte 2021-cna-senar-pesquisa-produtores-ateg)
CNA = [("Dívidas anteriores", 26.1), ("Documentação da propriedade", 21.6), ("Outro", 19.4),
       ("Limite individual de crédito", 12.6), ("Documentação pessoal", 9.9),
       ("Renda para enquadrar no Pronaf", 5.7), ("Custos de cartório", 3.6), ("Burocracia", 0.6),
       ("Insegurança financeira", 0.5)]
g6 = [(r, v, "s1", f"{r}: {n(v)}% de 617 produtores") for r, v in CNA]

# 2017: acesso por area, agricultura familiar
FAIXAS = ["Produtor sem área", "Menos de 5 ha", "5 a menos de 20 ha", "20 a menos de 50 ha",
          "50 a menos de 100 ha", "100 a menos de 500 ha"]
a17 = {r["faixa_area"]: r for r in ler("censo-agro-2017-taxa-financiamento-faixa-area.csv")
       if r["territorio"] == "Brasil" and r["tipologia"] == "Agricultura familiar"}
g7 = [(f, float(a17[f]["taxa_financiamento_pct"]), "s1",
       f"{f}: {mil(a17[f]['com_financiamento'])} de {mil(a17[f]['estabelecimentos'])}") for f in FAIXAS]

DEFINICOES = [
    ["Falta de garantia pessoal", "Não tinha garantia, “como máquinas, terras e outros”"],
    ["Não sabe como conseguir", "Não sabe onde e/ou como conseguir"],
    ["Burocracia", "Dificuldade em conseguir a documentação necessária"],
    ["Falta de pagamento anterior", "Não havia pago o empréstimo anterior"],
    ["Medo de contrair dívidas", "Alega que tem medo"],
    ["<strong>Outro motivo</strong>", "<strong>“Quando o motivo não se enquadrar nos itens relacionados”</strong>"],
    ["Não precisou", "Não precisou de financiamento"],
]

HIPOTESES = [
    ["Custo do processo e do crédito: juros, tarifas, cartório, viagens", "Estudo em Alegria-RS (2007); CNA 2021", "Fraca a média"],
    ["Aposentadoria, idade ou outra renda", "Alegria-RS", "Fraca"],
    ["Recusa de aval solidário ou de avalista", "Alegria-RS", "Fraca"],
    ["Medo de perder a garantia ou a safra (clima, preço)", "Pesquisas em SP; Alegria-RS", "Fraca"],
    ["Não se enquadra nas regras ou no limite", "Assentamento em Rondonópolis-MT; CNA 2021", "Fraca"],
    ["Nome restrito no SPC/Serasa", "Alegria-RS", "Fraca"],
    ["Banco sem recurso ou sem a linha", "CNA 2021; Alegria-RS; SP", "Fraca"],
    ["Usa recursos próprios", "SP; Rondonópolis-MT", "Fraca"],
    ["Empréstimo de anos anteriores ainda em curso (a pergunta era sobre 2006)", "Só o texto do manual", "Especulativa"],
]

FONTES = [
    ("IBGE, Censo Agro 2006, SIDRA 1119", "https://sidra.ibge.gov.br/tabela/1119"),
    ("IBGE, SIDRA 1887", "https://sidra.ibge.gov.br/tabela/1887"),
    ("IBGE, SIDRA 828", "https://sidra.ibge.gov.br/tabela/828"),
    ("IBGE, Manual do Recenseador 2006, p. 155-157", "https://biblioteca.ibge.gov.br/visualizacao/instrumentos_de_coleta/doc1131.pdf"),
    ("IBGE, questionário 2006", "https://biblioteca.ibge.gov.br/visualizacao/instrumentos_de_coleta/doc2636.pdf"),
    ("CNA/Senar, pesquisa de 2021", "https://cnabrasil.org.br/assets/arquivos/RESULTADO_PESQUISA_PRODUTORES_ATEG-PAP2021_2022.pdf"),
    ("Copetti (2008), Alegria-RS", "https://lume.ufrgs.br/bitstream/10183/15638/1/000685231.pdf"),
    ("Schinatto e Carrara (2021), Rondonópolis-MT", "https://raizes.revistas.ufcg.edu.br/index.php/raizes/article/download/702/641/1630"),
    ("Carrer e outros (2013), pecuaristas de SP", "https://ageconsearch.umn.edu/nanna/record/341485/files/Marcelo%20Jose%CC%81%20Carrer.pdf?withWatermark=0&withMetadata=0&registerDownload=1&version=1"),
    ("Carrer e outros (2018), ANPEC", "https://www.anpec.org.br/encontro/2018/submissao/files_I/i11-2fea215ee8e3b4fb45f5443ae3374cd0.pdf"),
]

CSS = """
:root{--fundo:#f6f6f4;--cartao:#fff;--texto:#191919;--sec:#5f5f5f;--borda:#e2e2de;--s1:#257de0;--s2:#f47230;--cinza:#a9a9a4}
@media (prefers-color-scheme:dark){:root{--fundo:#101010;--cartao:#191919;--texto:#efefef;--sec:#a4a4a4;--borda:#303030;--s1:#338ced;--s2:#e76624;--cinza:#6b6b67}}
*{box-sizing:border-box}
body{margin:0;background:var(--fundo);color:var(--texto);font:16px/1.55 system-ui,sans-serif}
main{max-width:860px;margin:0 auto;padding:24px 16px 64px}
h1{font-size:1.7rem;line-height:1.2;margin:.2em 0}
h2{font-size:1.15rem;margin:0 0 .3em}
section{background:var(--cartao);border:1px solid var(--borda);border-radius:10px;padding:18px;margin:16px 0}
.nota,.legenda,summary{color:var(--sec);font-size:.88rem}
.grandes{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px}
.grandes div{background:var(--cartao);border:1px solid var(--borda);border-radius:10px;padding:14px}
.grandes strong{display:block;font-size:2rem;line-height:1.1}
.linha{display:grid;grid-template-columns:minmax(110px,230px) 1fr;gap:10px;align-items:center;padding:3px 0;border-radius:4px}
.linha:hover,.linha:focus{background:color-mix(in srgb,var(--s1) 9%,transparent)}
.rot{font-size:.88rem;line-height:1.25}
.trilho{display:flex;align-items:center;gap:6px;margin:2px 0;border-left:1px solid var(--borda)}
.trilho i{height:14px;border-radius:0 4px 4px 0;min-width:2px}
.trilho b{font-size:.82rem;font-weight:500;white-space:nowrap}
.s1{background:var(--s1)}.s2{background:var(--s2)}.cinza{background:var(--cinza)}
.legenda span{margin-right:16px}.legenda i{display:inline-block;width:10px;height:10px;border-radius:2px;margin-right:5px}
.rolagem{overflow-x:auto}
table{border-collapse:collapse;width:100%;font-size:.86rem;font-variant-numeric:tabular-nums}
th,td{text-align:left;padding:6px 8px;border-bottom:1px solid var(--borda);vertical-align:top}
details{margin-top:10px}
a{color:var(--s1)}
@media (max-width:560px){.linha{grid-template-columns:1fr;gap:0;padding:6px 0}}
#dica{position:fixed;display:none;pointer-events:none;background:var(--texto);color:var(--cartao);padding:5px 9px;border-radius:6px;font-size:.8rem;max-width:260px;z-index:2}
"""

JS = """
const d=document.getElementById('dica');
for(const l of document.querySelectorAll('[data-dica]')){
  const mostra=(x,y)=>{d.textContent=l.dataset.dica;d.style.display='block';
    d.style.left=Math.max(8,Math.min(x+12,innerWidth-d.offsetWidth-8))+'px';d.style.top=(y+14)+'px'};
  l.addEventListener('mousemove',e=>mostra(e.clientX,e.clientY));
  l.addEventListener('focus',()=>{const r=l.getBoundingClientRect();mostra(r.left,r.bottom-8)});
  for(const ev of ['mouseleave','blur'])l.addEventListener(ev,()=>d.style.display='none');
}
"""


def secao(titulo, *partes):
    return f"<section><h2>{titulo}</h2>{''.join(partes)}</section>"


def p(texto, classe=""):
    return f'<p class="{classe}">{texto}</p>' if classe else f"<p>{texto}</p>"


html = f"""<!doctype html>
<html lang="pt-BR">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Por que não financiaram</title><style>{CSS}</style></head>
<body><main>
<h1>Por que o agricultor familiar não fez financiamento</h1>
<p class="nota">Censo Agropecuário <strong>2006</strong>, o último que publicou o motivo. É um retrato antigo, não o de hoje. Material de trabalho, 27/11/2026.</p>
<div class="grandes">
<div><strong>{n(pct(br, 'nao_precisou', 'sem_financiamento'))}%</strong>dos familiares sem financiamento disseram que <b>não precisaram</b></div>
<div><strong>{n(pct(br, 'outro_motivo'))}%</strong>de quem precisava marcou <b>“Outro motivo”</b></div>
<div><strong>{n(pct(mt, 'outro_motivo'))}%</strong>é essa parcela em <b>Mato Grosso</b></div>
</div>
{secao("1. Todos os que ficaram sem financiamento",
       p(f"Agricultura familiar, Brasil: {mil(br['sem_financiamento'])} estabelecimentos. Um motivo por estabelecimento.", "nota"),
       barras(g1), ver_dados(["Motivo", "%"], [[r, n(v)] for r, v, *_ in g1]))}
{secao("2. Só entre quem precisava",
       p("Tira quem respondeu “não precisou”. O rótulo “precisava” é nosso.", "nota"),
       duplas(g2, ("Brasil", "Mato Grosso")),
       p("Em Mato Grosso a burocracia vem primeiro; no Brasil, o medo de dívida."),
       "<details><summary>Todas as regiões</summary>", regioes, "</details>")}
{secao("3. O que o IBGE mandava marcar em cada opção",
       tabela(["Opção", "Instrução ao recenseador"], DEFINICOES),
       p("“Outro motivo” não tem exemplos nem campo para escrever qual foi. Pelo manual, falta de documento deveria ir em “Burocracia” e falta de terra ou máquina em “Garantia” (como cada entrevista foi marcada, não sabemos)."))}
{secao("4. “Outro motivo” por condição em relação à terra",
       p("Agricultura familiar, Brasil, % de quem precisava.", "nota"), barras(g4),
       p("Quase igual entre proprietários e ocupantes. Quem destoa são os <b>assentados sem título definitivo</b>."),
       ver_dados(["Condição", "Brasil %", "Brasil: base", "MT %", "MT: base"], t4),
       p("Em MT, bases pequenas (como a de parceiros) não permitem conclusão.", "nota"))}
{secao("5. “Outro motivo” por tamanho da área",
       p("Todos os produtores, Brasil, % de quem precisava.", "nota"), barras(g5),
       p("Estável até 100 ha. Só cresce nas áreas grandes (azul), que não são o público da pesquisa."),
       ver_dados(["Área", "%"], [[r, n(v)] for r, v, *_ in g5]))}
{secao("6. O que pode estar dentro do “Outro motivo” (hipóteses)",
       tabela(["Hipótese", "Onde apareceu", "Força"], HIPOTESES),
       p("Nenhum estudo encontrado abre a categoria. Os estudos são pequenos ou de outro público; algumas hipóteses podem ter sido marcadas em outra opção.", "nota"))}
<h1>Pontos que ainda não tinham sido abordados</h1>
{secao("Uma pesquisa mais recente dá outro quadro (CNA/Senar, 2021)",
       p("617 produtores atendidos pelo Senar que já tinham tomado crédito e em 2020 não conseguiram ou não tentaram.", "nota"),
       barras(g6), ver_dados(["Motivo", "%"], [[r, n(v)] for r, v in CNA]),
       p("Não comparar com o Censo: outro público, outras opções e quem nunca tomou crédito ficou de fora."))}
{secao("Quanto menor a área, menor o acesso (Censo 2017)",
       p("% dos estabelecimentos familiares que obtiveram financiamento, Brasil. Faixas com poucos estabelecimentos (500 ha ou mais) omitidas.", "nota"),
       barras(g7), ver_dados(["Área", "%"], [[r, n(v)] for r, v, *_ in g7]))}
{secao("Mato Grosso hoje (levantado pelo time, não reconferido aqui)",
       "<ul><li>Contratos do Pronaf, 2021 a 2025: Brasil +18,9%, MT −34,2% (BCB/SICOR).</li>"
       "<li>Em fev/2025, 34% dos estabelecimentos familiares de MT tinham CAF ou DAP válido; média do Brasil, 77%.</li>"
       "<li>A verificação de desmatamento para imóveis de até 4 módulos fiscais começa em 03/01/2028.</li></ul>",
       p("Detalhes e fontes: sintese-motivos-mt.md e queda-pronaf-mt-vs-ufs.md.", "nota"))}
{secao("O que o Censo não mede",
       "<ul><li>Juros e custo total do crédito</li><li>Distância do banco e internet</li><li>Risco climático e seguro</li>"
       "<li>Título da terra e CAR (só indiretamente)</li><li>Assistência técnica e projeto</li><li>Mercado para vender a produção</li>"
       "<li>Discriminação (gênero, raça, povos tradicionais, idade)</li><li>Pedido recusado: quantos tentaram e ouviram “não”</li></ul>",
       p("E só permite um motivo por estabelecimento: os motivos secundários somem.", "nota"))}
{secao("Como descobrir o “outro motivo”: perguntas para entrevista",
       "<ol><li>Por que não pegou crédito? (resposta livre, antes de mostrar opções)</li><li>Teve mais de um motivo? Qual pesou mais?</li>"
       "<li>Chegou a ir ao banco? Houve recusa? O que disseram?</li><li>Quanto custaria ir atrás (viagem, taxas, cartório, tempo)?</li>"
       "<li>Tem aposentadoria, outra renda ou empréstimo em andamento?</li><li>Aceitaria aval em grupo? Daria terra ou máquina em garantia?</li>"
       "<li>Já perdeu safra? Isso muda a decisão?</li></ol>",
       p("Incluir assentados na amostra. Registrar sem nomes nem dados pessoais."))}
{secao("Fontes", "<ul>" + "".join(f'<li><a href="{escape(u)}">{escape(t)}</a></li>' for t, u in FONTES) + "</ul>",
       p("Acesso em 27/11/2026. Percentuais “de quem precisava” são cálculo nosso. Análise completa: outro-motivo-censo-2006.md.", "nota"))}
</main><div id="dica" role="tooltip"></div><script>{JS}</script></body></html>
"""

SAIDA.write_text(html, encoding="utf-8")
print(SAIDA)
