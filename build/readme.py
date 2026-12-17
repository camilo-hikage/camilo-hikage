"""Monta o README.md a partir de dados.py. Chamado por gerar.py."""
from __future__ import annotations

from html import escape
from pathlib import Path

import dados

RAIZ = Path(__file__).resolve().parent.parent
GRUPO_SECAO = {"novos": "03", "no_ar": "04", "codigo": "05"}


def img(nome: str, alt: str, largura: str = "100%") -> str:
    return f'<img src="./profile/{nome}" alt="{escape(alt, quote=True)}" width="{largura}">'


def bloco(idioma: str) -> str:
    t = dados.TEXTOS[idioma]
    s = t["secoes"]
    sec = lambda n: img(f"sec-{n}-{idioma}.svg", f"{n} / {s[n]}")  # noqa: E731
    linhas = [
        img(f"header-{idioma}.svg", t["alt_header"]),
        "",
        sec("01"),
        img(f"sobre-{idioma}.svg", t["alt_sobre"]),
        "",
        sec("02"),
        f'<a href="https://guiadetransportadora.com.br">{img(f"case-guia-{idioma}.svg", t["case"]["alt"])}</a>',
        "",
    ]
    for grupo in dados.GRUPOS:
        linhas.append(sec(GRUPO_SECAO[grupo]))
        linhas.append("<p>")
        for p in dados.PROJETOS[grupo]:
            alt = f'{p["nome"]}: {p["desc"][idioma]}'
            figura = img(f"card-{p['id']}-{idioma}.svg", alt, "49%")
            linhas.append(f'<a href="{p["url"]}">{figura}</a>' if p.get("url") else figura)
        linhas += ["</p>", ""]
    contatos = " · ".join(f'<a href="{u}">{n}</a>' for n, u in dados.CONTATO)
    linhas += [
        sec("06"),
        img(f"stack-{idioma}.svg", t["alt_stack"]),
        "",
        sec("07"),
        f'<p align="center">{contatos}</p>',
        img(f"footer-{idioma}.svg", t["rodape"]),
    ]
    return "\n".join(linhas)


def montar() -> str:
    return (
        '<p align="right"><a href="#english">English version</a></p>\n\n'
        + bloco("pt")
        + '\n\n<a id="english"></a>\n\n<details>\n<summary><b>English version</b></summary>\n<br>\n\n'
        + bloco("en")
        + "\n\n</details>\n"
    )


def gravar() -> None:
    (RAIZ / "README.md").write_text(montar(), encoding="utf-8")
