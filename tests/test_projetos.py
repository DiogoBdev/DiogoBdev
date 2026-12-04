import os, re, sys, unittest
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "scripts"))
sys.path.insert(0, os.path.join(RAIZ, "tests"))
os.chdir(RAIZ)

import tema, projetos
from proibidos import tem_proibido

# cor marcante do front real de cada projeto (tirada do CSS de cada repositório)
CORES_REAIS = {"Apollo": "#3987E5", "Talos": "#2EE6C6", "Wall-e": "#2B5278", "Nids": "#7AA2FF", "Bufunfai": "#F3ECDF"}


class TestProjetos(unittest.TestCase):
    def test_valido_nos_dois_temas(self):
        for t in ("escuro", "claro"):
            tema.validar(projetos.painel(t))

    def test_uma_tela_por_projeto_mais_copia_da_primeira(self):
        s = projetos.painel("escuro")
        self.assertEqual(s.count('class="slide"'), len(projetos.PROJETOS) + 1)

    def test_lista_ao_lado_com_destaque_sincronizado(self):
        s = projetos.painel("escuro")
        self.assertEqual(s.count('class="item"'), len(projetos.PROJETOS))
        self.assertIn("@keyframes carrossel", s)
        for i in range(len(projetos.PROJETOS)):
            self.assertIn("@keyframes ativo%d" % i, s)

    def test_telas_usam_o_front_real(self):
        s = projetos.painel("escuro").upper()
        for nome, cor in CORES_REAIS.items():
            self.assertIn(cor, s, nome)

    def test_nomes(self):
        self.assertEqual([p["nome"] for p in projetos.PROJETOS], list(CORES_REAIS))

    def test_textos_cabem(self):
        projetos.painel("escuro")
        self.assertGreater(len(projetos.TEXTOS), 40)
        for texto, tam, mono, disponivel in projetos.TEXTOS:
            self.assertLessEqual(tema.largura_texto(texto, tam, mono), disponivel, texto)

    def test_sem_nome_proibido(self):
        for t in ("escuro", "claro"):
            self.assertFalse(tem_proibido(projetos.painel(t)))

    def test_reduz_movimento(self):
        self.assertIn("prefers-reduced-motion", projetos.painel("claro"))

    def test_gerar(self):
        projetos.gerar()
        for n in ("projetos-dark.svg", "projetos-light.svg"):
            with open(os.path.join("assets", n), encoding="utf-8") as f:
                tema.validar(f.read())


if __name__ == "__main__":
    unittest.main()
