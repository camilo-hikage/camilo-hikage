"""Testes do README de perfil. Rode: python3 -m unittest discover tests"""
import re
import sys
import textwrap
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "build"))
import dados  # noqa: E402
import gerar  # noqa: E402
import readme  # noqa: E402


class PerfilTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.arquivos = gerar.gerar()
        readme.gravar()
        cls.readme = (RAIZ / "README.md").read_text(encoding="utf-8")

    def test_todo_svg_e_xml_valido(self):
        for a in self.arquivos:
            with self.subTest(a.name):
                ET.parse(a)

    def test_svg_sem_script_nem_recurso_externo(self):
        # O GitHub serve SVG de README como imagem: script e href externo não funcionam.
        for a in self.arquivos:
            s = a.read_text(encoding="utf-8")
            with self.subTest(a.name):
                self.assertNotIn("<script", s)
                self.assertNotRegex(s, r'(href|src)="https?://')
                self.assertNotIn("@import", s)

    def test_readme_so_aponta_para_arquivo_que_existe(self):
        refs = re.findall(r'src="\./(profile/[^"]+)"', self.readme)
        self.assertGreater(len(refs), 20)
        for r in refs:
            with self.subTest(r):
                self.assertTrue((RAIZ / r).is_file())

    def test_nenhum_svg_gerado_fica_sem_uso(self):
        usados = set(re.findall(r'src="\./profile/([^"]+)"', self.readme))
        self.assertEqual({a.name for a in self.arquivos}, usados)

    def test_sem_travessao(self):
        for a in [*self.arquivos, RAIZ / "README.md"]:
            with self.subTest(a.name):
                self.assertNotRegex(a.read_text(encoding="utf-8"), "[\u2014\u2013]")

    def test_projetos_tem_os_dois_idiomas_e_cabem_no_card(self):
        ids = []
        for grupo in dados.GRUPOS:
            for p in dados.PROJETOS[grupo]:
                ids.append(p["id"])
                for idioma in dados.TEXTOS:
                    with self.subTest(p["id"], idioma=idioma):
                        self.assertLessEqual(len(textwrap.wrap(p["desc"][idioma], gerar.LIMITE_DESC)), 3)
                        self.assertTrue(p["rodape"][idioma])
        self.assertEqual(len(ids), len(set(ids)), "id de projeto repetido")

    def test_card_no_ar_tem_url_https_e_card_em_obra_nao_tem_seta(self):
        for grupo in dados.GRUPOS:
            for p in dados.PROJETOS[grupo]:
                svg = (RAIZ / "profile" / f"card-{p['id']}-pt.svg").read_text(encoding="utf-8")
                with self.subTest(p["id"]):
                    if p["estado"] == "ar":
                        self.assertRegex(p["url"] or "", r"^https://")
                    if not p.get("url"):
                        self.assertNotIn("↗", svg)

    def test_card_sem_url_nao_vira_link_no_readme(self):
        for grupo in dados.GRUPOS:
            for p in dados.PROJETOS[grupo]:
                if not p.get("url"):
                    with self.subTest(p["id"]):
                        self.assertNotRegex(self.readme, rf'<a href="[^"]*"><img src="\./profile/card-{p["id"]}-')

    def test_dados_de_cliente_nao_vazam(self):
        tudo = self.readme + "".join(a.read_text(encoding="utf-8") for a in self.arquivos)
        for termo in ("transpnac", "Transportadora Nacional", "nhid.com.br"):
            with self.subTest(termo):
                self.assertNotIn(termo.lower(), tudo.lower())

    def test_idiomas_tem_as_mesmas_secoes(self):
        self.assertEqual(set(dados.TEXTOS["pt"]["secoes"]), set(dados.TEXTOS["en"]["secoes"]))


if __name__ == "__main__":
    unittest.main()
