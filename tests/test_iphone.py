import os, re, sys, unittest
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "scripts"))
sys.path.insert(0, os.path.join(RAIZ, "tests"))
os.chdir(RAIZ)

import tema, iphone
from proibidos import tem_proibido


class TestIphone(unittest.TestCase):
    def setUp(self):
        self.s = iphone.cena()

    def test_valido(self):
        tema.validar(self.s)

    def test_uma_tela_por_projeto_mais_copia_da_primeira(self):
        self.assertEqual(self.s.count('class="slide"'), len(iphone.PROJETOS) + 1)

    def test_carrossel_animado(self):
        self.assertIn("@keyframes carrossel", self.s)
        self.assertIn("prefers-reduced-motion", self.s)

    def test_projetos_do_readme_estao_no_iphone(self):
        with open("README.md", encoding="utf-8") as f:
            readme = f.read()
        nomes = re.findall(r"^- \*\*([^*]+)\*\*", readme, flags=re.M)
        self.assertEqual(nomes, [p["nome"] for p in iphone.PROJETOS])

    def test_textos_cabem(self):
        self.assertGreater(len(iphone.TEXTOS), 20)
        for texto, tam, mono, disponivel in iphone.TEXTOS:
            self.assertLessEqual(tema.largura_texto(texto, tam, mono), disponivel, texto)

    def test_sem_nome_proibido(self):
        self.assertFalse(tem_proibido(self.s))

    def test_gerar(self):
        iphone.gerar()
        with open(os.path.join("assets", "iphone.svg"), encoding="utf-8") as f:
            tema.validar(f.read())


if __name__ == "__main__":
    unittest.main()
