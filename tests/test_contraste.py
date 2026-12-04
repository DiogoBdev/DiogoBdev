import os, sys, unittest
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "scripts"))
import tema


def _lum(hexa):
    r, g, b = [int(hexa[i:i + 2], 16) / 255.0 for i in (1, 3, 5)]
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def contraste(a, b):
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


FUNDOS_CARD = {"escuro": "#16171B", "claro": "#F6F7F9"}


class TestContraste(unittest.TestCase):
    def test_cores_de_texto_atingem_aa(self):
        for t, c in tema.PALETA.items():
            for fundo in (c["janela"], FUNDOS_CARD[t]):
                for cor in ("texto", "texto2", "violeta", "ciano", "verde"):
                    self.assertGreaterEqual(contraste(c[cor], fundo), 4.5, "%s %s em %s" % (t, cor, fundo))


if __name__ == "__main__":
    unittest.main()
