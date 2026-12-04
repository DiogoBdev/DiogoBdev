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
        for s in ("O que eu construo para você", "Projetos em destaque", "Bora conversar?"):
            self.assertIn(s, README)

    def test_sem_sequencia(self):
        self.assertNotIn("sequência", README.lower())


if __name__ == "__main__":
    unittest.main()
