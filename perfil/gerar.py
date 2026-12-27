"""Gera as artes do perfil e atualiza o README.

    python perfil/gerar.py              busca os dados no GitHub e regera tudo
    python perfil/gerar.py --sem-rede   regera só as artes, com a última fase conhecida

Só usa a biblioteca padrão. As cores são as do portfólio (assets/css/tokens.css).
A fonte é a JetBrains Mono (licença SIL OFL 1.1), reduzida aos caracteres do português.
O que muda sozinho: a fase do StockFlow, lida do roadmap do projeto, e os últimos commits.
"""

import base64
import json
import os
import re
import sys
import urllib.parse
import urllib.request
from html import escape
from pathlib import Path

USUARIO = "RuanLopes427"
STOCKFLOW = "stockflow-springboot"
QTD_COMMITS = 5

PASTA = Path(__file__).resolve().parent
IMG = PASTA / "img"
README = PASTA.parent / "README.md"
FASES = PASTA / "fases.json"

TEMAS = {
    "claro": {
        "paper": "#E6E7E2", "paper2": "#F3F4F0", "paper3": "#D5D7CF",
        "ink": "#16181A", "ink2": "#4C5152", "ink3": "#6B706E", "rule": "#C6C9C0",
        "accent": "#0E5A5B", "flag": "#A32B22",
    },
    "escuro": {
        "paper": "#141719", "paper2": "#1B1E20", "paper3": "#2B3033",
        "ink": "#E8E9E4", "ink2": "#A9AEAB", "ink3": "#8A8F8C", "rule": "#2F3336",
        "accent": "#4FB3AE", "flag": "#E0776B",
    },
}


# ─── base dos SVGs ──────────────────────────────────────────────

def fonte(peso):
    dados = (PASTA / "fontes" / f"jetbrains-mono-{peso}.woff").read_bytes()
    return "data:font/woff;base64," + base64.b64encode(dados).decode()


FONTES = (
    f"@font-face{{font-family:jbm;font-weight:500;src:url({fonte('medium')}) format('woff')}}"
    f"@font-face{{font-family:jbm;font-weight:800;src:url({fonte('extrabold')}) format('woff')}}"
)


def svg(largura, altura, titulo, corpo, css=""):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{largura}" height="{altura}" '
        f'viewBox="0 0 {largura} {altura}" role="img" aria-labelledby="t">\n'
        f'<title id="t">{escape(titulo)}</title>\n'
        f"<style>{FONTES}\n"
        "text{font-family:jbm,Consolas,monospace;font-weight:500;white-space:pre}\n"
        ".x{font-weight:800}\n"
        ".s{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif;font-weight:400}\n"
        f"{css}\n"
        "@media (prefers-reduced-motion:reduce){*{animation:none!important}}</style>\n"
        f"{corpo}\n</svg>\n"
    )


def txt(x, y, conteudo, cor, tam, classe="", ancora="", ls=0, extra=""):
    attrs = f'x="{x:g}" y="{y:g}" fill="{cor}" font-size="{tam:g}"'
    if classe:
        attrs += f' class="{classe}"'
    if ancora:
        attrs += f' text-anchor="{ancora}"'
    if ls:
        attrs += f' letter-spacing="{ls:g}"'
    return f"<text {attrs}{' ' + extra if extra else ''}>{escape(conteudo)}</text>"


def mono(conteudo, tam, ls=0):
    """Largura em px: na JetBrains Mono todo caractere mede 0,6 em."""
    return len(conteudo) * (tam * 0.6 + ls)


# Nas animações que escondem algo, o atraso negativo faz o primeiro quadro já sair completo,
# para nada sumir onde a animação não roda.

def salvar(nome, tema, conteudo):
    IMG.mkdir(exist_ok=True)
    (IMG / f"{nome}-{tema}.svg").write_text(conteudo, encoding="utf-8", newline="\n")


# ─── cabeçalho ──────────────────────────────────────────────────

# Amostra fictícia: movimentos do StockFlow e CT-e da auditoria.
FITA = [
    ("IN   INVENTORY_ADJUSTMENT", "+120", "saldo 120", None),
    ("OUT  SALE", "−8", "saldo 112", None),
    ("CT-e 3526••••07919104", "CIF", "", "cobrado indevidamente"),
    ("OUT  SALE", "−30", "saldo 82", None),
    ("IN   REVERSAL", "+30", "saldo 112", None),
    ("CT-e 2624••••15838208", "FOB", "ok", None),
]


def fita(c, y, altura, tam):
    base = y + altura / 2 + tam * 0.35
    partes, x = [], 0
    for rotulo, valor, saldo, alerta in FITA:
        x += 24
        partes.append(txt(x, base, rotulo, c["ink2"], tam))
        x += mono(rotulo, tam) + 18
        partes.append(txt(x, base, valor, c["ink"], tam, "x"))
        x += mono(valor, tam) + 18
        if saldo:
            partes.append(txt(x, base, saldo, c["ink3"], tam))
            x += mono(saldo, tam)
        if alerta:
            w = mono(alerta, tam) + 18
            partes.append(
                f'<rect x="{x:g}" y="{y + altura / 2 - tam * .9:g}" width="{w:g}" height="{tam * 1.8:g}" '
                f'fill="{c["flag"]}" fill-opacity=".12" stroke="{c["flag"]}" stroke-opacity=".45"/>'
            )
            partes.append(txt(x + 9, base, alerta, c["flag"], tam))
            x += w
        x += 24
        partes.append(f'<path d="M{x:g} {y}v{altura}" stroke="{c["rule"]}"/>')
    return "".join(partes), x


def cabecalho(c):
    """Um arquivo só, com dois desenhos. O GitHub ignora max-width no <picture> quando há
    regra de tema, então quem escolhe o desenho é a largura da imagem, dentro do SVG."""
    larg, alt, alt_fita = 880, 290, 54
    y_fita = alt - alt_fita
    m = 44

    # Linhas de registro com uma divergência, como no ícone do portfólio.
    linhas = [(150, "accent"), (104, "rule"), (128, "rule"), (76, "flag"), (140, "rule"), (92, "accent")]
    marca = "".join(
        f'<rect x="686" y="{56 + i * 24}" width="{w}" height="10" rx="2" fill="{c[cor]}"/>'
        for i, (w, cor) in enumerate(linhas)
    )

    def frase(y, tam):
        return (
            f'<text x="{m}" y="{y}" font-size="{tam}" letter-spacing="-.4" fill="{c["ink"]}">Eu conheço a regra '
            f'<tspan fill="{c["accent"]}" class="x">antes</tspan> dela virar código.</text>'
        )

    def rolo(classe, tam):
        conteudo, passo = fita(c, y_fita, alt_fita, tam)
        return f'<g class="{classe}">{conteudo}<g transform="translate({passo:g})">{conteudo}</g></g>', passo

    fita_g, passo_g = rolo("fg", 14)
    fita_p, passo_p = rolo("fp", 26)
    grande = (
        f'<circle class="p" cx="{m + 5}" cy="57" r="5" fill="{c["accent"]}"/>'
        + txt(m + 20, 62, "Backend com Java e Spring Boot · Recife-PE", c["ink2"], 16)
        + txt(m - 4, 146, "Ruan Lopes", c["ink"], 80, "x", ls=-4)
        + frase(196, 23) + marca
    )
    pequeno = (
        f'<circle class="p" cx="{m + 9}" cy="43" r="9" fill="{c["accent"]}"/>'
        + txt(m + 36, 54, "Backend com Java e Spring Boot", c["ink2"], 33)
        + txt(m - 5, 151, "Ruan Lopes", c["ink"], 108, "x", ls=-5.4)
        + frase(207, 32)
    )
    corpo = (
        f'<defs><clipPath id="q"><rect width="{larg}" height="{alt}" rx="8"/></clipPath>'
        f'<linearGradient id="g"><stop offset="0" stop-color="{c["paper2"]}"/>'
        f'<stop offset=".07" stop-color="{c["paper2"]}" stop-opacity="0"/>'
        f'<stop offset=".93" stop-color="{c["paper2"]}" stop-opacity="0"/>'
        f'<stop offset="1" stop-color="{c["paper2"]}"/></linearGradient></defs>'
        f'<g clip-path="url(#q)"><rect width="{larg}" height="{alt}" fill="{c["paper"]}"/>'
        f'<rect y="{y_fita}" width="{larg}" height="{alt_fita}" fill="{c["paper2"]}"/>'
        f'<g class="grande">{grande}{fita_g}</g><g class="pequeno">{pequeno}{fita_p}</g>'
        f'<rect y="{y_fita}" width="{larg}" height="{alt_fita}" fill="url(#g)"/>'
        f'<path d="M0 {y_fita}h{larg}" stroke="{c["rule"]}"/></g>'
        f'<rect x=".5" y=".5" width="{larg - 1}" height="{alt - 1}" rx="7.5" fill="none" stroke="{c["rule"]}"/>'
    )
    css = (
        ".pequeno{display:none}@media (max-width:560px){.grande{display:none}.pequeno{display:inline}}"
        f".fg{{animation:fg 46s linear infinite}}@keyframes fg{{to{{transform:translateX(-{passo_g:g}px)}}}}"
        f".fp{{animation:fp 60s linear infinite}}@keyframes fp{{to{{transform:translateX(-{passo_p:g}px)}}}}"
        ".p{animation:p 2.4s ease-in-out infinite}@keyframes p{50%{opacity:.35}}"
    )
    titulo = (
        "Ruan Lopes. Backend com Java e Spring Boot, Recife-PE. "
        "Eu conheço a regra antes dela virar código."
    )
    return svg(larg, alt, titulo, corpo, css)


# ─── cards de projeto ───────────────────────────────────────────

CARD_L, CARD_A, M = 410, 452, 24
RESPIRO = 10  # sobra transparente embaixo: separa os cards quando empilham no celular


def etiquetas(c, itens, y):
    partes, x = [], M
    for item in itens:
        w = mono(item, 11.5) + 16
        if x + w > CARD_L - M:
            x, y = M, y + 30
        partes.append(
            f'<rect x="{x + .5:g}" y="{y + .5:g}" width="{w:g}" height="23" rx="3" fill="{c["paper"]}" stroke="{c["rule"]}"/>'
            + txt(x + 8.5, y + 16, item, c["ink2"], 11.5)
        )
        x += w + 7
    return "".join(partes)


def card(c, titulo, categoria, estado, nome, linhas, painel, itens, css=""):
    w_estado = mono(estado, 11.5)
    corpo = (
        f'<rect x=".5" y=".5" width="{CARD_L - 1}" height="{CARD_A - 1}" rx="7.5" fill="{c["paper2"]}" stroke="{c["rule"]}"/>'
        + txt(M, 38, categoria, c["ink3"], 11.5)
        + f'<circle class="p" cx="{CARD_L - M - w_estado - 11:g}" cy="34" r="3.5" fill="{c["accent"]}"/>'
        + txt(CARD_L - M, 38, estado, c["accent"], 11.5, ancora="end")
        + txt(M - 1, 78, nome, c["ink"], 25, "x", ls=-0.9)
        + "".join(txt(M, 109 + i * 21, l, c["ink2"], 14.5, "s") for i, l in enumerate(linhas))
        + painel
        + etiquetas(c, itens, 382)
    )
    css = ".p{animation:p 2.4s ease-in-out infinite}@keyframes p{50%{opacity:.3}}" + css
    return svg(CARD_L, CARD_A + RESPIRO, titulo, corpo, css)


def moldura(c, y, altura):
    return (
        f'<rect x="{M + .5}" y="{y + .5}" width="{CARD_L - 2 * M - 1}" height="{altura}" fill="{c["paper"]}" stroke="{c["rule"]}"/>'
    )


def card_stockflow(c, fases):
    y, linha = 166, 27
    colunas = (M + 34, M + 72, CARD_L - M - 76, CARD_L - M - 14)
    p = moldura(c, y, linha * 5)
    for x, rotulo, anc in zip(colunas, ("TIPO", "MOTIVO", "QTD", "SALDO"), ("", "", "end", "end")):
        p += txt(x, y + 18, rotulo, c["ink3"], 10.5, ancora=anc)
    movimentos = [
        ("IN", "INVENTORY_ADJUSTMENT", "+50", "50"),
        ("OUT", "SALE", "−8", "42"),
        ("OUT", "SALE", "−30", "12"),
        ("IN", "REVERSAL", "+30", "42"),
    ]
    for i, (tipo, motivo, qtd, saldo) in enumerate(movimentos):
        topo = y + linha * (i + 1)
        base = topo + 18
        estorno = motivo == "REVERSAL"
        g = f'<path d="M{M} {topo + .5}h{CARD_L - 2 * M}" stroke="{c["rule"]}"/>'
        r = ""
        if estorno:
            r += f'<rect x="{M + 1}" y="{topo + 1}" width="{CARD_L - 2 * M - 2}" height="{linha - 1}" fill="{c["accent"]}" fill-opacity=".13"/>'
            # liga o estorno ao movimento original, como a coluna reversed_movement_id
            r += (
                f'<path d="M{M + 28} {base - 4}h-14v-{linha}h10" fill="none" stroke="{c["accent"]}" stroke-width="1.5"/>'
                f'<path d="M{M + 21} {base - linha - 8}l5 4-5 4" fill="none" stroke="{c["accent"]}" stroke-width="1.5"/>'
            )
        cor = c["accent"] if estorno else c["ink2"]
        r += txt(colunas[0], base, tipo, cor, 12)
        r += txt(colunas[1], base, motivo, cor, 12)
        r += txt(colunas[2], base, qtd, cor, 12, ancora="end")
        r += txt(colunas[3], base, saldo, c["accent"] if estorno else c["ink"], 12, "x", "end")
        p += g + (f'<g class="e">{r}</g>' if estorno else r)

    feitas, total, atual = fases["feitas"], fases["total"], fases["atual"]
    vao = 5
    w = (CARD_L - 2 * M - vao * (total - 1)) / total
    for i in range(total):
        x = M + i * (w + vao)
        if i < feitas:
            p += f'<rect x="{x:g}" y="324" width="{w:g}" height="8" fill="{c["accent"]}"/>'
        else:
            p += f'<rect x="{x:g}" y="324" width="{w:g}" height="8" fill="{c["paper3"]}"/>'
            if i == feitas:
                p += f'<rect class="p" x="{x:g}" y="324" width="{w / 2:g}" height="8" fill="{c["accent"]}"/>'
    p += txt(M, 354, f"{feitas} de {total} fases prontas", c["ink"], 12)
    if atual:
        p += txt(CARD_L - M, 354, atual, c["ink3"], 12, ancora="end")

    return card(
        c,
        "StockFlow, API REST de controle de estoque em Java e Spring Boot. O saldo só muda por movimentação, "
        f"e erro se corrige com estorno. {feitas} de {total} fases prontas.",
        "API REST · ESTOQUE", "em desenvolvimento" if feitas < total else "concluído", "StockFlow",
        ["O estoque é um livro-razão: o saldo só muda por", "movimentação, e erro se corrige com estorno."],
        p, ["Java 25", "Spring Boot 4", "PostgreSQL", "Flyway", "JUnit 5", "Mockito", "Docker"],
        ".e{animation:e 9s ease-in-out -2s infinite}@keyframes e{0%,8%{opacity:0}16%,94%{opacity:1}100%{opacity:0}}",
    )


def card_auditoria(c):
    y, linha = 166, 27
    colunas = (M + 14, M + 104, M + 158, CARD_L - M - 14)
    p = moldura(c, y, linha * 5)
    for x, rotulo, anc in zip(colunas, ("CT-E", "FRETE", "COBRADO DE", "RESULTADO"), ("", "", "", "end")):
        p += txt(x, y + 18, rotulo, c["ink3"], 10.5, ancora=anc)
    documentos = [
        ("…07919", "FOB", "distribuidora", "ok"),
        ("…15838", "CIF", "fornecedor", "ok"),
        ("…23757", "CIF", "distribuidora", "indevido"),
        ("…31676", "FOB", "distribuidora", "ok"),
    ]
    for i, (doc, frete, tomador, resultado) in enumerate(documentos):
        topo = y + linha * (i + 1)
        base = topo + 18
        erro = resultado != "ok"
        p += f'<path d="M{M} {topo + .5}h{CARD_L - 2 * M}" stroke="{c["rule"]}"/>'
        if erro:
            p += f'<rect class="a" x="{M + 1}" y="{topo + 1}" width="{CARD_L - 2 * M - 2}" height="{linha - 1}" fill="{c["flag"]}" fill-opacity=".14"/>'
        cor = c["flag"] if erro else c["ink2"]
        p += txt(colunas[0], base, doc, cor, 12) + txt(colunas[1], base, frete, cor, 12)
        p += txt(colunas[2], base, tomador, cor, 12)
        p += txt(colunas[3], base, resultado, cor if erro else c["ink3"], 12, "x" if erro else "", "end")
    p += f'<path class="v" d="M{M + 1} {y + linha + 1}h{CARD_L - 2 * M - 2}" stroke="{c["accent"]}" stroke-width="2"/>'

    # O caminho do documento, da API ao aviso.
    etapas = ["API REST", "Python", "PostgreSQL", "aviso"]
    xs = [M + 5, M + 118, M + 226, CARD_L - M - 5]
    p += f'<path d="M{xs[0]} 328H{xs[-1]}" stroke="{c["paper3"]}" stroke-width="3"/>'
    p += f'<path class="d" d="M{xs[0]} 328H{xs[-1]}" stroke="{c["accent"]}" stroke-width="3" stroke-dasharray="14 76.4"/>'
    for x, etapa, anc in zip(xs, etapas, ("", "middle", "middle", "end")):
        p += f'<circle cx="{x}" cy="328" r="5" fill="{c["accent"]}"/>'
        p += txt({"": M, "end": CARD_L - M}.get(anc, x), 354, etapa, c["ink"], 12, ancora=anc)

    return card(
        c,
        "Auditoria de Frete CT-e, pipeline em Python e PostgreSQL. Encontra frete CIF cobrado da empresa por engano, "
        "todos os dias.",
        "PIPELINE · FRETE", "em produção", "Auditoria de Frete",
        ["Cruza CT-e, NF-e e cadastro de fornecedores para", "achar frete CIF cobrado de quem não devia pagar."],
        p, ["Python", "PostgreSQL", "SQL", "API REST", "GitHub Actions"],
        f".v{{animation:v 7s cubic-bezier(.5,0,.5,1) -4s infinite}}@keyframes v{{0%,6%{{transform:none;opacity:0}}12%{{opacity:1}}"
        f"60%{{transform:translateY({linha * 4 - 2}px);opacity:1}}68%,100%{{transform:translateY({linha * 4 - 2}px);opacity:0}}}}"
        ".a{animation:a 7s linear -4s infinite}@keyframes a{0%,38%{opacity:0}46%,94%{opacity:1}100%{opacity:0}}"
        ".d{animation:d 3.4s linear infinite}@keyframes d{from{stroke-dashoffset:90.4}to{stroke-dashoffset:0}}",
    )


# ─── botões ─────────────────────────────────────────────────────

def botao(c, rotulo, principal):
    tam, alt = 14, 38
    larg = round(mono(rotulo, tam) + 62)
    fundo, cor, borda = (c["accent"], c["paper"], c["accent"]) if principal else (c["paper2"], c["ink"], c["rule"])
    corpo = (
        f'<rect x=".5" y=".5" width="{larg - 1}" height="{alt - 1}" rx="5.5" fill="{fundo}" stroke="{borda}"/>'
        + txt(20, 24, rotulo, cor, tam)
        + f'<path d="M{larg - 27} 24l8-8m-6.5 0h6.5v6.5" fill="none" stroke="{cor}" stroke-width="1.6"/>'
    )
    return svg(larg, alt, rotulo, corpo)


# ─── dados do GitHub ────────────────────────────────────────────

def baixar(url):
    pedido = urllib.request.Request(url, headers={"User-Agent": "perfil-readme"})
    token = os.environ.get("GITHUB_TOKEN")
    if token and url.startswith("https://api.github.com/"):
        pedido.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(pedido, timeout=30) as resposta:
        return resposta.read().decode("utf-8")


def ler_fases(markdown):
    """Lê o roadmap do StockFlow: `- [x] **Fase 0 — Setup:** ...`"""
    fases = re.findall(r"^- \[([ xX])\] \*\*Fase \d+\s*[—–-]\s*(.+?):?\*\*", markdown, re.M)
    if not fases:
        raise ValueError("roadmap do StockFlow não encontrado")
    pendentes = [nome for feito, nome in fases if feito == " "]
    return {
        "feitas": len(fases) - len(pendentes),
        "total": len(fases),
        "atual": f"agora: {pendentes[0].lower()}" if pendentes else "",
    }


def limpar(mensagem):
    linha = mensagem.split("\n")[0].strip()
    if len(linha) > 90:
        linha = linha[:89].rstrip() + "…"
    return re.sub(r"([\\`*_\[\]<>|])", r"\\\1", linha)


def tabela_commits(resposta):
    total, linhas = resposta["total_count"], []
    for i, item in enumerate(resposta["items"]):
        mensagem = item["commit"]["message"]
        if mensagem.startswith("Merge "):
            continue
        _, mes, dia = item["commit"]["author"]["date"][:10].split("-")
        repo = item["repository"]
        linhas.append(
            f"| {total - i} | {dia}/{mes} | [{repo['name']}]({repo['html_url']}) "
            f"| [{limpar(mensagem)}]({item['html_url']}) |"
        )
        if len(linhas) == QTD_COMMITS:
            break
    if not linhas:
        raise ValueError("nenhum commit retornado")
    return "\n".join(["| Nº | Data | Repositório | Commit |", "|---:|---|---|---|", *linhas])


def buscar_commits():
    consulta = urllib.parse.urlencode({
        "q": f"author:{USUARIO} -repo:{USUARIO}/{USUARIO} is:public",
        "sort": "author-date", "order": "desc", "per_page": 30,
    })
    return json.loads(baixar(f"https://api.github.com/search/commits?{consulta}"))


def trocar_bloco(texto, nome, conteudo):
    padrao = re.compile(rf"(<!-- {nome}:inicio -->\n).*?(\n<!-- {nome}:fim -->)", re.S)
    novo, n = padrao.subn(lambda m: m[1] + conteudo + m[2], texto)
    if n != 1:
        raise ValueError(f"marcadores de '{nome}' não encontrados no README")
    return novo


# ─── execução ───────────────────────────────────────────────────

def main():
    falhas = []
    if "--sem-rede" not in sys.argv:
        # Se o GitHub falhar, o perfil continua com os últimos dados bons.
        try:
            roadmap = baixar(f"https://raw.githubusercontent.com/{USUARIO}/{STOCKFLOW}/HEAD/README.md")
            FASES.write_text(json.dumps(ler_fases(roadmap), ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
        except Exception as erro:
            falhas.append(f"fases do StockFlow: {erro}")
        try:
            tabela = tabela_commits(buscar_commits())
            texto = README.read_text(encoding="utf-8")
            README.write_text(trocar_bloco(texto, "commits", tabela), encoding="utf-8", newline="\n")
        except Exception as erro:
            falhas.append(f"últimos commits: {erro}")

    fases = json.loads(FASES.read_text(encoding="utf-8"))
    for tema, c in TEMAS.items():
        salvar("topo", tema, cabecalho(c))
        salvar("stockflow", tema, card_stockflow(c, fases))
        salvar("auditoria", tema, card_auditoria(c))
        salvar("botao-portfolio", tema, botao(c, "Portfólio", True))
        salvar("botao-linkedin", tema, botao(c, "LinkedIn", False))

    for falha in falhas:
        print(f"::warning::Não atualizei {falha}")
    print("Artes geradas em perfil/img")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
