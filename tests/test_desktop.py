import os, sys, unittest
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "scripts"))
os.chdir(RAIZ)

import tema, desktop
sys.path.insert(0, os.path.join(RAIZ, "tests"))
from proibidos import tem_proibido


class TestDesktop(unittest.TestCase):
    def test_cena_valida_e_animada(self):
        for t in ("escuro", "claro"):
            s = desktop.cena(t)
            tema.validar(s)
            self.assertIn("@keyframes", s)
            for trecho in ("apollo", "Sobre o Diogo", "citação original", "Diogo Barros"):
                self.assertIn(trecho, s)

    def test_sem_nome_proibido(self):
        for t in ("escuro", "claro"):
            self.assertFalse(tem_proibido(desktop.cena(t)))

    def test_textos_cabem(self):
        desktop.cena("escuro")
        self.assertGreater(len(desktop.TEXTOS), 10)
        for texto, tam, mono, disponivel in desktop.TEXTOS:
            self.assertLessEqual(tema.largura_texto(texto, tam, mono), disponivel, texto)

    def test_tema_claro_usa_paleta_clara(self):
        s = desktop.cena("claro")
        self.assertIn("#FFFFFF", s)
        self.assertNotIn('fill="#22D3EE"', s)

    def test_gerar(self):
        desktop.gerar()
        for n in ("desktop-dark.svg", "desktop-light.svg"):
            with open(os.path.join("assets", n), encoding="utf-8") as f:
                tema.validar(f.read())

    def test_notificacao_do_macos(self):
        for t in ("escuro", "claro"):
            s = desktop.cena(t)
            self.assertIn('class="notificacao"', s)
            self.assertIn("Morador do 82 autorizou a entrega", s)
            self.assertIn("@keyframes notifica", s)

    def test_icone_do_dock_quica(self):
        s = desktop.cena("escuro")
        self.assertIn('class="icone quica"', s)
        self.assertIn("@keyframes quica", s)

    def test_janela_abre_com_zoom_do_dock(self):
        s = desktop.cena("escuro")
        self.assertIn('class="zoom"', s)
        self.assertIn("@keyframes zoom", s)
        self.assertIn("transform-box:view-box", s)

    def test_janelas_translucidas(self):
        for t in ("escuro", "claro"):
            s = desktop.cena(t)
            self.assertIn('id="vidro"', s)
            self.assertGreaterEqual(s.count('filter="url(#vidro)"'), 4)
            self.assertIn('fill-opacity=', s)

    def test_wallpaper_em_ondas_sem_bolhas(self):
        for t in ("escuro", "claro"):
            s = desktop.cena(t)
            self.assertGreaterEqual(s.count('class="onda-wp'), 3)
            self.assertNotIn("bolha", s)


if __name__ == "__main__":
    unittest.main()
