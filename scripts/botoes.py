"""Desenha os botões de contato (assets/botoes/*.svg)."""
import os
import tema

ICONES = {
    # "in" do LinkedIn em quadrado arredondado
    "linkedin": '<rect x="14" y="9" width="18" height="18" rx="4" fill="#FFFFFF"/>'
                '<text x="23" y="23" text-anchor="middle" font-family=\'%s\' font-size="12" '
                'font-weight="800" fill="{cor}">in</text>' % tema.SANS,
    # envelope
    "email": '<rect x="13" y="11" width="20" height="14" rx="2.5" fill="none" stroke="#FFFFFF" stroke-width="2"/>'
             '<path d="M14 12.5 L23 19.5 L32 12.5" fill="none" stroke="#FFFFFF" stroke-width="2" '
             'stroke-linejoin="round"/>',
}
ROTULOS = {"linkedin": "LinkedIn", "email": "E-mail"}


def botao(nome):
    cor = tema.PALETA["escuro"]["violeta"]
    corpo = (
        '<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">'
        '<stop offset="0" stop-color="#8B5CF6"/><stop offset="1" stop-color="#6D28D9"/>'
        "</linearGradient></defs>"
        '<rect x="1" y="1" width="148" height="34" rx="17" fill="url(#g)"/>'
        + ICONES[nome].replace("{cor}", cor)
        + '<text x="44" y="23" font-family=\'%s\' font-size="14" font-weight="600" fill="#FFFFFF">%s</text>'
        % (tema.SANS, tema.esc(ROTULOS[nome]))
    )
    return tema.svg(150, 36, corpo, titulo=ROTULOS[nome])


def gerar():
    for nome in ICONES:
        conteudo = botao(nome)
        tema.validar(conteudo)
        tema.salvar(os.path.join("assets", "botoes", nome + ".svg"), conteudo)


if __name__ == "__main__":
    gerar()
