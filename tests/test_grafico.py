import json, os, sys, tempfile, unittest
from unittest import mock
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "scripts"))
os.chdir(RAIZ)

import tema, grafico, contribuicoes

with open(os.path.join(RAIZ, "tests", "fixtures", "contribuicoes.json"), encoding="utf-8") as f:
    FIXTURE = json.load(f)["dias"]


class TestResumo(unittest.TestCase):
    def test_resumo(self):
        # segunda: 3+6=9, terça: 5+1=6 → total 25, dia mais ativo segunda
        self.assertEqual(grafico.resumo(FIXTURE), {"total": 25, "dia_mais_ativo": "segunda"})

    def test_resumo_vazio(self):
        self.assertEqual(grafico.resumo([]), {"total": 0, "dia_mais_ativo": None})
        zeros = [dict(d, total=0) for d in FIXTURE]
        self.assertEqual(grafico.resumo(zeros), {"total": 0, "dia_mais_ativo": None})

    def test_resumo_empate(self):
        dias = [{"data": "2026-11-22", "total": 2}, {"data": "2026-11-28", "total": 2}]  # domingo e sábado
        self.assertEqual(grafico.resumo(dias)["dia_mais_ativo"], "domingo")


class TestDesenhar(unittest.TestCase):
    def test_desenhar_valido(self):
        for t in ("escuro", "claro"):
            s = grafico.desenhar(FIXTURE, t)
            tema.validar(s)
            self.assertIn("contribuições", s)
            self.assertIn("segunda", s)
            self.assertNotIn("sequência", s)

    def test_desenhar_vazio(self):
        tema.validar(grafico.desenhar([], "escuro"))


class TestContribuicoes(unittest.TestCase):
    def test_nao_grava_se_falhar(self):
        with tempfile.TemporaryDirectory() as d:
            caminho = os.path.join(d, "c.json")
            with open(caminho, "w") as f:
                f.write("ANTIGO")
            with mock.patch.object(contribuicoes, "buscar", side_effect=RuntimeError("api fora")), \
                 mock.patch.object(contribuicoes, "ARQUIVO", caminho), \
                 mock.patch.dict(os.environ, {"GITHUB_TOKEN": "x"}):
                self.assertEqual(contribuicoes.main(), 1)
            with open(caminho) as f:
                self.assertEqual(f.read(), "ANTIGO")

    def test_nao_grava_se_vazio(self):
        with tempfile.TemporaryDirectory() as d:
            caminho = os.path.join(d, "c.json")
            with mock.patch.object(contribuicoes, "buscar", return_value=[]), \
                 mock.patch.object(contribuicoes, "ARQUIVO", caminho), \
                 mock.patch.dict(os.environ, {"GITHUB_TOKEN": "x"}):
                self.assertEqual(contribuicoes.main(), 1)
            self.assertFalse(os.path.exists(caminho))


if __name__ == "__main__":
    unittest.main()
