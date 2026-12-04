import os, sys, unittest
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "scripts"))
os.chdir(RAIZ)

import tema, botoes


class TestTema(unittest.TestCase):
    def test_esc(self):
        self.assertEqual(tema.esc('a & <b> "c"'), 'a &amp; &lt;b&gt; &quot;c&quot;')

    def test_svg_valido(self):
        tema.validar(tema.svg(100, 50, "<rect/>"))

    def test_validar_rejeita_script(self):
        with self.assertRaises(ValueError):
            tema.validar(tema.svg(100, 50, "<script>alert(1)</script>"))

    def test_validar_rejeita_foreign_object(self):
        with self.assertRaises(ValueError):
            tema.validar(tema.svg(100, 50, "<foreignObject/>"))

    def test_validar_rejeita_link_externo(self):
        with self.assertRaises(ValueError):
            tema.validar(tema.svg(100, 50, '<image href="https://x.com/a.png"/>'))

    def test_validar_rejeita_grande(self):
        with self.assertRaises(ValueError):
            tema.validar(tema.svg(100, 50, "<!--" + "x" * 160000 + "-->"))

    def test_largura_texto(self):
        self.assertEqual(tema.largura_texto("abcd", 10, True), 24.0)
        self.assertAlmostEqual(tema.largura_texto("abcd", 10, False), 22.0)

    def test_paleta_tem_chaves(self):
        for nome in ("escuro", "claro"):
            for k in ("fundo", "janela", "barra", "texto", "texto2", "borda", "violeta", "ciano", "verde"):
                self.assertIn(k, tema.PALETA[nome])

    def test_botoes_gerados(self):
        botoes.gerar()
        for n in ("linkedin", "email"):
            caminho = os.path.join("assets", "botoes", n + ".svg")
            self.assertTrue(os.path.exists(caminho))
            with open(caminho, encoding="utf-8") as f:
                tema.validar(f.read())


if __name__ == "__main__":
    unittest.main()
