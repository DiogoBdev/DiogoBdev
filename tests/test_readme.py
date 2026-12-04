import os, re, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from proibidos import tem_proibido
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(os.path.join(RAIZ, "README.md"), encoding="utf-8") as f:
    README = f.read()

PRIVADOS = ["CrewAI", "talos", "Wall-e", "Nids", "Solution", "daily-commits"]


class TestReadme(unittest.TestCase):
    def test_sem_nome_proibido(self):
        self.assertFalse(tem_proibido(README))

    def test_sem_links_privados(self):
        for repo in PRIVADOS:
            self.assertNotRegex(README, r"github\.com/DiogoBdev/%s\b" % re.escape(repo))

    def test_assets_existem(self):
        caminhos = re.findall(r'(?:src|srcset)="\./([^"]+)"', README)
        self.assertGreaterEqual(len(caminhos), 5)
        for c in caminhos:
            self.assertTrue(os.path.exists(os.path.join(RAIZ, c)), c)

    def test_link_whis(self):
        self.assertIn("https://github.com/bielvelozo/whis", README)
        self.assertNotIn("github.com/DiogoBdev/whis", README)

    def test_contatos(self):
        self.assertIn("https://www.linkedin.com/in/dbarroos", README)
        self.assertIn("mailto:diogofbarros@icloud.com", README)

    def test_secoes(self):
        for s in ("Projetos em destaque", "Bora conversar?"):
            self.assertIn(s, README)

    def test_texto_enxuto(self):
        texto = re.sub(r"<!--.*?-->", "", README, flags=re.S)
        texto = re.sub(r"<[^>]+>", "", texto)
        self.assertLessEqual(len(texto.split()), 180)

    def test_sem_secao_repetida(self):
        self.assertNotIn("O que eu construo", README)

    def test_painel_de_projetos_sem_lista_solta(self):
        secao = README.split("## Projetos em destaque")[1].split("##")[0]
        self.assertIn('srcset="./assets/projetos-dark.svg"', secao)
        self.assertIn('src="./assets/projetos-light.svg"', secao)
        self.assertNotIn('align="right"', README)
        self.assertNotRegex(secao, r"(?m)^- \*\*")
        for nome in ("Apollo", "Talos", "Wall-e", "Nids", "Bufunfai"):
            self.assertIn(nome, secao)

    def test_sem_sequencia(self):
        self.assertNotIn("sequência", README.lower())


if __name__ == "__main__":
    unittest.main()
