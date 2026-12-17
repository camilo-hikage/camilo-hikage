#!/usr/bin/env python3
"""Gera os SVGs do README de perfil (PT e EN) a partir de build/dados.py.

Uso:  python3 build/gerar.py            (grava em profile/)
Requer: fonttools (só para converter o nome do header em path).

Decisões:
- Um gerador, dois idiomas: o texto mora em dados.py, o desenho aqui.
  Mudou projeto ou URL, edita dados.py e roda de novo.
- Fontes de sistema em todo texto, porque SVG dentro de <img> no GitHub
  não carrega webfont. Só o nome do header vira path (Inter Display, OFL),
  para ficar igual em qualquer máquina.
- Sem <script>, sem recurso externo: o GitHub serve SVG de README como
  imagem e bloqueia os dois.
"""
from __future__ import annotations

import sys
import textwrap
from html import escape
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import dados  # noqa: E402

SAIDA = RAIZ / "profile"

# Paleta B: grafite, âmbar e verde água
BG, PAINEL, BORDA = "#101418", "#161C22", "#232A31"
TEXTO, MUDO, FRACO = "#E6EAEE", "#7D8894", "#3A444E"
AMBAR, VERDE = "#F2A93B", "#5FB3A8"

SANS = "ui-sans-serif,-apple-system,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"
FONTE_NOME = "/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf"

W = 1200  # largura dos SVGs de linha inteira
CW, CH = 590, 276  # card de projeto (dois por linha)

ESTILO = f"""<style>
.s{{font-family:{SANS};fill:{TEXTO}}}
.m{{font-family:{MONO};fill:{MUDO}}}
.d{{fill:{MUDO}}}.a{{fill:{AMBAR}}}.v{{fill:{VERDE}}}
.fluxo{{stroke-dasharray:6 14;animation:f 2.4s linear infinite}}
.pulso{{animation:p 2.4s ease-in-out infinite}}
@keyframes f{{to{{stroke-dashoffset:-40}}}}
@keyframes p{{50%{{opacity:.35}}}}
@media (prefers-reduced-motion:reduce){{.fluxo,.pulso{{animation:none}}}}
</style>"""


def e(t: str) -> str:
    return escape(t, quote=True)


def svg(w: int, h: int, titulo: str, corpo: str, moldura: bool = True, margem: float = 0) -> str:
    m = margem + 0.5
    fundo = (
        f'<rect x="{m}" y="{m}" width="{w - 2 * m}" height="{h - 2 * m}" rx="16" '
        f'fill="{BG}" stroke="{BORDA}"/>'
        if moldura
        else ""
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
        f'width="{w}" height="{h}" role="img" aria-label="{e(titulo)}">'
        f"<title>{e(titulo)}</title>{ESTILO}{fundo}{corpo}</svg>\n"
    )


def texto_em_path(txt: str, tamanho: float, x: float, y: float) -> tuple[str, float]:
    """Converte txt em um <path>. Devolve (path, largura)."""
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.transformPen import TransformPen
    from fontTools.ttLib import TTFont

    fonte = TTFont(FONTE_NOME)
    glifos, cmap = fonte.getGlyphSet(), fonte.getBestCmap()
    esc = tamanho / fonte["head"].unitsPerEm
    caneta = SVGPathPen(glifos, ntos=lambda v: f"{v:.1f}")
    cx = x
    for ch in txt:
        nome = cmap[ord(ch)]
        glifos[nome].draw(TransformPen(caneta, (esc, 0, 0, -esc, cx, y)))
        cx += glifos[nome].width * esc
    return f'<path fill="{TEXTO}" d="{caneta.getCommands()}"/>', cx - x


def pontilhado(w: int, h: int, x0: int = 0) -> str:
    pid = f"g{w}{h}{x0}"
    return (
        f'<defs><pattern id="{pid}" width="24" height="24" patternUnits="userSpaceOnUse">'
        f'<circle cx="2" cy="2" r="1" fill="{FRACO}" opacity=".55"/></pattern></defs>'
        f'<rect x="{x0}" y="12" width="{w - x0 - 12}" height="{h - 24}" fill="url(#{pid})"/>'
    )


def motivo_contrato_unico(ox: int, oy: int) -> str:
    """Vários canais entram, um contrato no meio, vários gateways saem."""
    p = []
    for i, dy in enumerate((-96, -48, 0, 48, 96)):
        p.append(
            f'<path class="fluxo" d="M{ox} {oy + dy} C{ox + 90} {oy + dy},{ox + 90} {oy},{ox + 170} {oy}" '
            f'fill="none" stroke="{VERDE}" stroke-width="1.5" opacity=".75" '
            f'style="animation-delay:-{i * .4}s"/>'
            f'<circle cx="{ox}" cy="{oy + dy}" r="4" fill="{BG}" stroke="{VERDE}" stroke-width="1.5"/>'
        )
    for i, dy in enumerate((-64, 0, 64)):
        p.append(
            f'<path class="fluxo" d="M{ox + 210} {oy} C{ox + 290} {oy},{ox + 290} {oy + dy},{ox + 370} {oy + dy}" '
            f'fill="none" stroke="{AMBAR}" stroke-width="1.5" opacity=".8" '
            f'style="animation-delay:-{i * .5}s"/>'
            f'<rect x="{ox + 370}" y="{oy + dy - 9}" width="18" height="18" rx="4" fill="{BG}" '
            f'stroke="{AMBAR}" stroke-width="1.5"/>'
        )
    p.append(
        f'<rect x="{ox + 168}" y="{oy - 22}" width="44" height="44" rx="10" fill="{PAINEL}" '
        f'stroke="{TEXTO}" stroke-width="1.5"/>'
        f'<circle class="pulso" cx="{ox + 190}" cy="{oy}" r="6" fill="{AMBAR}"/>'
    )
    return "".join(p)


def header(t: dict) -> str:
    nome, _ = texto_em_path("Camilo Hikage", 92, 56, 178)
    corpo = (
        pontilhado(W, 340, 700)
        + f'<text class="m" x="58" y="74" font-size="18" letter-spacing="3">'
        f'<tspan class="a">●</tspan> {e(t["local"])}</text>'
        + nome
        + f'<text class="s" x="58" y="232" font-size="28" font-weight="500">{e(t["papel"])}</text>'
        f'<text class="s d" x="58" y="274" font-size="22">{e(t["linha"])}</text>'
        + motivo_contrato_unico(742, 170)
    )
    return svg(W, 340, t["alt_header"], corpo)


def secao(num: str, rotulo: str) -> str:
    corpo = (
        f'<text class="m a" x="4" y="62" font-size="22" letter-spacing="2">{num}</text>'
        f'<text class="m" x="52" y="62" font-size="22" letter-spacing="2" fill="{MUDO}">/ {e(rotulo.upper())}</text>'
        f'<line x1="{72 + len(rotulo) * 16}" y1="55" x2="{W - 4}" y2="55" stroke="{BORDA}"/>'
    )
    return svg(W, 84, f"{num} / {rotulo}", corpo, moldura=False)


def sobre(t: dict) -> str:
    linhas = "".join(
        f'<text class="s{"" if i == 0 else " d"}" x="48" y="{82 + i * 40}" '
        f'font-size="{28 if i == 0 else 23}" font-weight="{600 if i == 0 else 400}">{e(l)}</text>'
        for i, l in enumerate(t["sobre"])
    )
    metricas = ""
    for i, (valor, rotulo) in enumerate(t["metricas"]):
        x, y = 760 + (i % 2) * 215, 96 + (i // 2) * 100
        metricas += (
            f'<text class="s" x="{x}" y="{y}" font-size="40" font-weight="700">{e(valor)}</text>'
            f'<text class="m" x="{x}" y="{y + 28}" font-size="16">{e(rotulo)}</text>'
        )
    divisor = f'<line x1="716" y1="36" x2="716" y2="244" stroke="{BORDA}"/>'
    return svg(W, 280, t["alt_sobre"], linhas + divisor + metricas)


def status(x: int, y: int, cor: str, rotulo: str, tamanho: int = 16) -> str:
    return (
        f'<circle class="pulso" cx="{x + 5}" cy="{y - 5}" r="5" fill="{cor}"/>'
        f'<text class="m" x="{x + 20}" y="{y}" font-size="{tamanho}" fill="{cor}">{e(rotulo)}</text>'
    )


def case(t: dict) -> str:
    c = t["case"]
    desc = "".join(
        f'<text class="s d" x="48" y="{150 + i * 34}" font-size="23">{e(l)}</text>'
        for i, l in enumerate(c["desc"])
    )
    nums = ""
    for i, (valor, rotulo) in enumerate(c["numeros"]):
        y = 92 + i * 76
        nums += (
            f'<text class="s" x="900" y="{y}" font-size="38" font-weight="700">{e(valor)}</text>'
            f'<text class="m" x="900" y="{y + 26}" font-size="16">{e(rotulo)}</text>'
        )
    corpo = (
        f'<text class="m a" x="48" y="60" font-size="16" letter-spacing="3">{e(c["rotulo"])}</text>'
        f'<text class="s" x="48" y="108" font-size="42" font-weight="700">{e(c["nome"])}</text>'
        + desc
        + f'<text class="m" x="48" y="252" font-size="17" fill="{VERDE}">{e(c["stack"])}</text>'
        + status(48, 292, VERDE, c["status"], 17)
        + f'<text class="s" x="1152" y="292" font-size="22" text-anchor="end">↗</text>'
        f'<line x1="860" y1="36" x2="860" y2="250" stroke="{BORDA}"/>'
        + nums
    )
    return svg(W, 320, c["alt"], corpo)


LIMITE_DESC = 50  # caracteres por linha de descrição no card


def card(p: dict, idioma: str, n: int) -> str:
    linhas = textwrap.wrap(p["desc"][idioma], LIMITE_DESC)
    if len(linhas) > 3:
        raise ValueError(f"descrição longa demais ({idioma}): {p['id']}")
    desc = "".join(
        f'<text class="s d" x="32" y="{120 + i * 27}" font-size="19">{e(l)}</text>'
        for i, l in enumerate(linhas)
    )
    cor = VERDE if p["estado"] == "ar" else AMBAR
    corpo = (
        f'<text class="m" x="{CW - 32}" y="52" font-size="16" text-anchor="end" fill="{FRACO}">{n:02d}</text>'
        f'<rect x="32" y="34" width="28" height="3" fill="{cor}"/>'
        f'<text class="s" x="32" y="82" font-size="30" font-weight="700">{e(p["nome"])}</text>'
        + desc
        + f'<text class="m" x="32" y="{CH - 66}" font-size="15">{e(p["stack"])}</text>'
        f'<line x1="32" y1="{CH - 50}" x2="{CW - 32}" y2="{CH - 50}" stroke="{BORDA}"/>'
        + status(32, CH - 24, cor, p["rodape"][idioma], 15)
        + (
            f'<text class="s" x="{CW - 32}" y="{CH - 22}" font-size="20" text-anchor="end">↗</text>'
            if p.get("url")
            else ""
        )
    )
    return svg(CW, CH, f'{p["nome"]}: {p["desc"][idioma]}', corpo, margem=6)


def stack(t: dict) -> str:
    corpo = ""
    for i, (area, itens) in enumerate(t["stack"]):
        y = 62 + i * 46
        corpo += (
            f'<text class="m a" x="48" y="{y}" font-size="17" letter-spacing="1">{e(area)}</text>'
            f'<text class="s" x="330" y="{y}" font-size="22">{e("  ·  ".join(itens))}</text>'
        )
        if i:
            corpo += f'<line x1="48" y1="{y - 30}" x2="{W - 48}" y2="{y - 30}" stroke="{BORDA}"/>'
    return svg(W, 62 + len(t["stack"]) * 46 - 16, t["alt_stack"], corpo)


def footer(t: dict) -> str:
    corpo = (
        pontilhado(W, 120)
        + f'<rect x="40" y="30" width="700" height="60" fill="{BG}"/>'
        f'<text class="s" x="48" y="70" font-size="30" font-weight="700">{e(t["rodape"])}</text>'
        f'<rect x="760" y="40" width="400" height="40" fill="{BG}"/>'
        f'<text class="m" x="1152" y="68" font-size="17" text-anchor="end">camilo.hikage@outlook.com</text>'
    )
    return svg(W, 120, t["rodape"], corpo)


def gerar() -> list[Path]:
    SAIDA.mkdir(exist_ok=True)
    feitos: list[Path] = []

    def grava(nome: str, conteudo: str) -> None:
        caminho = SAIDA / nome
        caminho.write_text(conteudo, encoding="utf-8")
        feitos.append(caminho)

    for idioma, t in dados.TEXTOS.items():
        grava(f"header-{idioma}.svg", header(t))
        grava(f"sobre-{idioma}.svg", sobre(t))
        grava(f"case-guia-{idioma}.svg", case(t))
        grava(f"stack-{idioma}.svg", stack(t))
        grava(f"footer-{idioma}.svg", footer(t))
        for num, rotulo in t["secoes"].items():
            grava(f"sec-{num}-{idioma}.svg", secao(num, rotulo))
        n = 0
        for grupo in dados.GRUPOS:
            for p in dados.PROJETOS[grupo]:
                n += 1
                grava(f"card-{p['id']}-{idioma}.svg", card(p, idioma, n))
    return feitos


if __name__ == "__main__":
    import readme

    arquivos = gerar()
    readme.gravar()
    print(f"{len(arquivos)} SVGs em {SAIDA.relative_to(RAIZ)}/ e README.md atualizado")
