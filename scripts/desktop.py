"""Desenha a cena do topo do perfil: uma área de trabalho do macOS com três janelas
mostrando agentes de IA trabalhando. Gera assets/desktop-dark.svg e desktop-light.svg.

Rode depois de mudar qualquer texto: python3 scripts/desktop.py
"""
import os
import tema

L, A = 860, 520
CICLO = 14  # segundos de um ciclo completo das animações

# (texto, tamanho, mono, largura disponível) de cada texto posicionado; o teste confere que cabe.
TEXTOS = []

TERMINAL = [
    # (classe de cor, rótulo, texto)
    ("pr", "$", "apollo atender --ramal 1204"),
    ("t2", "☎", "interfone 1204 tocando…"),
    ("vi", "[porteiro]", "“Oi, entrega para o 82.”"),
    ("vi", "[porteiro]", "apto 82 válido → ligando para o morador"),
    ("ci", "[morador] ", "“Pode deixar na portaria.”"),
    ("vi", "[retorno] ", "avisando o entregador"),
    ("ok", "✓", "atendida em 0,4 s · sem porteiro humano"),
]

CARDS = [
    ("Dor", "vi", "“Hoje a gente perde lead por demora.”", "12:04"),
    ("Objeção", "ci", "“Já testamos chatbot e não deu certo.”", "18:31"),
    ("Oportunidade", "ok", "“Se responder na hora, fecho o dobro.”", "27:10"),
]

DOCK = ["node", "python", "php", "ts", "claude", "telegram", "telefone", "sqlite"]


def texto(x, y, s, tam, classe, disponivel, mono=False, extra=""):
    TEXTOS.append((s, tam, mono, disponivel))
    return '<text x="%s" y="%s" class="%s %s" font-size="%s"%s>%s</text>' % (
        x, y, "m" if mono else "s", classe, tam, extra, tema.esc(s))


def surgir(nome, inicio, fim=93):
    """Keyframes: invisível até `inicio`% do ciclo, aparece, some no fim do ciclo."""
    return ("@keyframes %s{0%%,%.1f%%{opacity:0;transform:translateY(4px)}"
            "%.1f%%,%.1f%%{opacity:1;transform:translateY(0)}%.1f%%,100%%{opacity:0;transform:translateY(0)}}"
            % (nome, inicio, inicio + 2.5, fim, fim + 4))


def janela(x, y, w, h, titulo, c, conteudo, sombra=True):
    """Janela macOS: barra de título com semáforo e conteúdo já posicionado em coordenadas absolutas."""
    return (
        '<g%s>' % (' filter="url(#sombra)"' if sombra else "")
        + '<rect x="%d" y="%d" width="%d" height="%d" rx="12" fill="%s" stroke="%s"/>' % (x, y, w, h, c["janela"], c["borda"])
        + '<path d="M%d %d a12 12 0 0 1 12 -12 h%d a12 12 0 0 1 12 12 v18 h-%d z" fill="%s"/>'
        % (x, y + 12, w - 24, w, c["barra"])
        + '<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s"/>' % (x, y + 30, x + w, y + 30, c["borda"])
        + '<circle cx="%d" cy="%d" r="6" fill="#FF5F57"/>' % (x + 18, y + 15)
        + '<circle cx="%d" cy="%d" r="6" fill="#FEBC2E"/>' % (x + 38, y + 15)
        + '<circle cx="%d" cy="%d" r="6" fill="#28C840"/>' % (x + 58, y + 15)
        + texto(x + w / 2, y + 19.5, titulo, 12, "t2", w - 140, extra=' text-anchor="middle" font-weight="600"')
        + conteudo
        + "</g>"
    )


def wallpaper(t, c):
    if t == "escuro":
        g = ('<linearGradient id="wp" x1="0" y1="0" x2="1" y2="1">'
             '<stop offset="0" stop-color="#071A2B"/><stop offset=".55" stop-color="#1B1440"/>'
             '<stop offset="1" stop-color="#3A1868"/></linearGradient>')
        bolhas = [("#8B5CF6", .55, 690, 120, 170), ("#22D3EE", .35, 140, 430, 190), ("#6D28D9", .45, 420, 300, 150)]
    else:
        g = ('<linearGradient id="wp" x1="0" y1="0" x2="1" y2="1">'
             '<stop offset="0" stop-color="#DCEBFF"/><stop offset=".6" stop-color="#EDE4FF"/>'
             '<stop offset="1" stop-color="#F9E8FF"/></linearGradient>')
        bolhas = [("#A78BFA", .45, 690, 120, 170), ("#67E8F9", .45, 140, 430, 190), ("#C4B5FD", .45, 420, 300, 150)]
    corpo = '<rect width="%d" height="%d" rx="16" fill="url(#wp)"/>' % (L, A)
    corpo += '<g filter="url(#desfoque)">'
    for i, (cor, op, cx, cy, r) in enumerate(bolhas):
        corpo += '<circle class="bolha b%d" cx="%d" cy="%d" r="%d" fill="%s" opacity="%s"/>' % (i, cx, cy, r, cor, op)
    corpo += "</g>"
    return g, corpo


def menu(c, t):
    fundo = "#000000" if t == "escuro" else "#FFFFFF"
    s = '<path d="M0 16 a16 16 0 0 1 16 -16 h%d a16 16 0 0 1 16 16 v10 h-%d z" fill="%s" opacity=".28"/>' % (L - 32, L, fundo)
    s += '<circle cx="22" cy="13" r="6" fill="none" stroke="%s" stroke-width="2"/>' % c["texto"]
    s += '<circle cx="22" cy="13" r="2" fill="%s"/>' % c["texto"]
    s += texto(40, 17.5, "Diogo Barros", 12.5, "tx", 100, extra=' font-weight="700"')
    x = 140
    for item in ("Arquivo", "Agentes", "Chamadas", "Janela"):
        s += texto(x, 17.5, item, 12.5, "tx", 70)
        x += len(item) * 7.6 + 22
    s += texto(L - 18, 17.5, "qui 4 dez  09:41", 12.5, "tx", 120, extra=' text-anchor="end"')
    # bateria e wi-fi
    s += '<rect x="%d" y="8" width="20" height="10" rx="3" fill="none" stroke="%s"/>' % (L - 162, c["texto"])
    s += '<rect x="%d" y="10" width="14" height="6" rx="1.5" fill="%s"/>' % (L - 160, c["texto"])
    s += ('<path d="M%d 17 l-7 -7 a10 10 0 0 1 14 0 z" fill="%s"/>' % (L - 185, c["texto"]))
    return s


def terminal(c):
    x, y, w, h = 26, 44, 486, 394
    s = ""
    linha_y = y + 58
    passo = 26
    for i, (cls, rot, txt) in enumerate(TERMINAL):
        s += '<g class="ln" style="animation-name:t%d">' % i
        s += texto(x + 20, linha_y, rot, 12.5, cls, 90, mono=True)
        largura_rot = 100 if rot.startswith("[") else 20
        s += texto(x + 20 + largura_rot, linha_y, txt, 12.5, "tx" if cls != "ok" else "ok", w - 40 - largura_rot, mono=True)
        s += "</g>"
        linha_y += passo
    # cursor
    s += '<g class="ln" style="animation-name:t%d">' % len(TERMINAL)
    s += texto(x + 20, linha_y, "$", 12.5, "pr", 20, mono=True)
    s += '<rect class="cursor" x="%d" y="%d" width="8" height="15" fill="%s"/>' % (x + 40, linha_y - 12, c["texto"])
    s += "</g>"

    # faixa da chamada ao vivo com onda de áudio
    fy = y + h - 104
    s += '<rect x="%d" y="%d" width="%d" height="86" rx="10" fill="%s" stroke="%s"/>' % (x + 16, fy, w - 32, c["fundo2"], c["borda"])
    s += '<circle class="pulso" cx="%d" cy="%d" r="5" fill="#FF5F57"/>' % (x + 34, fy + 20)
    s += texto(x + 46, fy + 24.5, "ao vivo · interfone 1204", 12, "tx", 200, extra=' font-weight="600"')
    s += texto(x + w - 32, fy + 24.5, "5 agentes · CrewAI · Asterisk", 11, "t2", 200, extra=' text-anchor="end"')
    n = 46
    base = fy + 58
    for i in range(n):
        bx = x + 34 + i * ((w - 68) / float(n))
        alt = 6 + (i * 7919 % 23)
        s += ('<rect class="onda" x="%.1f" y="%.1f" width="4" height="%d" rx="2" fill="url(#ondagrad)" '
              'style="animation-delay:-%.2fs"/>' % (bx, base - alt / 2.0, alt, (i * 0.137) % 1.2))
    return janela(x, y, w, h, "apollo — chamada — zsh", c, s)


def sobre(c):
    x, y, w, h = 530, 44, 304, 182
    s = '<circle cx="%d" cy="%d" r="28" fill="url(#avatar)"/>' % (x + 46, y + 74)
    s += texto(x + 46, y + 80, "DB", 17, "branco", 40, extra=' text-anchor="middle" font-weight="800"')
    s += '<circle class="pulso" cx="%d" cy="%d" r="4" fill="%s"/>' % (x + 90, y + 64, c["verde"])
    s += texto(x + 100, y + 68, "disponível para projetos", 11, "ok", 190, extra=' font-weight="600"')
    s += texto(x + 86, y + 88, "Diogo Barros", 18, "tx", 200, extra=' font-weight="700"')
    s += texto(x + 20, y + 128, "Backend & Agentes de IA", 13, "vi", 260, extra=' font-weight="700"')
    s += texto(x + 20, y + 148, "Coloco agentes de IA para trabalhar", 12, "tx", 266)
    s += texto(x + 20, y + 165, "em processos reais.", 12, "tx", 266)
    return janela(x, y, w, h, "Sobre o Diogo", c, s)


def crew(c):
    x, y, w, h = 530, 240, 304, 198
    s = texto(x + 16, y + 50, "reunião_comercial_03.txt", 11, "t2", 170, mono=True)
    s += '<rect x="%d" y="%d" width="80" height="5" rx="2.5" fill="%s"/>' % (x + w - 96, y + 44, c["borda"])
    s += '<rect class="progresso" x="%d" y="%d" width="80" height="5" rx="2.5" fill="%s"/>' % (x + w - 96, y + 44, c["verde"])
    cy = y + 60
    for i, (rot, cls, cit, hora) in enumerate(CARDS):
        s += '<g class="card" style="animation-name:c%d">' % i
        s += '<rect x="%d" y="%d" width="%d" height="40" rx="8" fill="%s" stroke="%s"/>' % (x + 12, cy, w - 24, c["fundo2"], c["borda"])
        s += '<rect x="%d" y="%d" width="3" height="28" rx="1.5" class="f%s"/>' % (x + 18, cy + 6, cls)
        s += texto(x + 28, cy + 16, rot, 11, cls, 90, extra=' font-weight="700"')
        s += texto(x + w - 22, cy + 16, "citação original · " + hora, 9.5, "t2", 140, extra=' text-anchor="end"')
        s += texto(x + 28, cy + 32, cit, 11.5, "tx", w - 52, extra=' font-style="italic"')
        s += "</g>"
        cy += 44
    return janela(x, y, w, h, "crew — reunião comercial", c, s)


def icone(nome, x, y, c):
    """Ícones geométricos simples (38x38) no Dock."""
    q = '<rect x="%d" y="%d" width="38" height="38" rx="9" fill="%s"/>'
    if nome == "node":
        return (q % (x, y, "#1F3B1F") + '<path d="M%d %d l11 6.5 v13 l-11 6.5 l-11 -6.5 v-13 z" fill="#5FA04E"/>'
                % (x + 19, y + 6) + '<text x="%d" y="%d" class="s branco" font-size="9" font-weight="800" text-anchor="middle">JS</text>' % (x + 19, y + 23))
    if nome == "python":
        return (q % (x, y, "#FFFFFF") + '<rect x="%d" y="%d" width="15" height="15" rx="4" fill="#3776AB"/>' % (x + 7, y + 7)
                + '<rect x="%d" y="%d" width="15" height="15" rx="4" fill="#FFD43B"/>' % (x + 16, y + 16))
    if nome == "php":
        return (q % (x, y, "#777BB4") + '<ellipse cx="%d" cy="%d" rx="15" ry="9" fill="#FFFFFF" opacity=".18"/>' % (x + 19, y + 19)
                + '<text x="%d" y="%d" class="s branco" font-size="11" font-weight="800" text-anchor="middle">php</text>' % (x + 19, y + 23))
    if nome == "ts":
        return (q % (x, y, "#3178C6") + '<text x="%d" y="%d" class="s branco" font-size="14" font-weight="800" text-anchor="end">TS</text>' % (x + 33, y + 33))
    if nome == "claude":
        raios = "".join('<rect x="%d" y="%d" width="3" height="11" rx="1.5" fill="#FFFFFF" transform="rotate(%d %d %d)"/>'
                        % (x + 17.5, y + 8, ang, x + 19, y + 19) for ang in range(0, 360, 45))
        return q % (x, y, "#D97757") + raios
    if nome == "telegram":
        return (q % (x, y, "#26A5E4") + '<path d="M%d %d l20 -8 l-4 18 l-5 -4 l-3 3 v-5 l7 -7 l-9 5 z" fill="#FFFFFF"/>' % (x + 8, y + 19))
    if nome == "telefone":
        return (q % (x, y, "#28C840") + '<path d="M%d %d c2 -2 4 -2 5 0 l2 3 c1 1.5 0 3 -1.5 4 c1.5 3 3.5 5 6.5 6.5 '
                'c1 -1.5 2.5 -2.5 4 -1.5 l3 2 c2 1 2 3 0 5 c-3 3 -8 2 -13 -3 c-5 -5 -6 -10 -6 -16 z" fill="#FFFFFF"/>' % (x + 10, y + 10))
    if nome == "sqlite":
        return (q % (x, y, "#003B57") + '<ellipse cx="%d" cy="%d" rx="10" ry="3.5" fill="#8BD3F7"/>' % (x + 19, y + 11)
                + '<path d="M%d %d v15 a10 3.5 0 0 0 20 0 v-15 a10 3.5 0 0 1 -20 0 z" fill="#4AA8D8"/>' % (x + 9, y + 11))
    return ""


def dock(c, t):
    n = len(DOCK)
    w = n * 46 + 16
    x0 = (L - w) / 2.0
    y = 450
    fundo = "#FFFFFF" if t == "claro" else "#1E1F24"
    s = '<rect x="%.1f" y="%d" width="%d" height="56" rx="16" fill="%s" opacity=".55" stroke="%s" stroke-opacity=".6"/>' % (x0, y, w, fundo, c["borda"])
    for i, nome in enumerate(DOCK):
        ix = x0 + 12 + i * 46
        s += '<g class="icone">' + icone(nome, int(ix), y + 7, c) + "</g>"
        if nome in ("claude", "telefone"):
            s += '<circle cx="%.1f" cy="%d" r="2" fill="%s"/>' % (ix + 19, y + 51, c["texto"])
    return s


def cena(t):
    del TEXTOS[:]
    c = dict(tema.PALETA[t])
    c["fundo2"] = "#16171B" if t == "escuro" else "#F6F7F9"

    estilo = (
        ".s{font-family:%s}.m{font-family:%s}" % (tema.SANS, tema.MONO)
        + ".tx{fill:%s}.t2{fill:%s}.vi{fill:%s}.ci{fill:%s}.ok{fill:%s}.pr{fill:%s}.branco{fill:#FFFFFF}"
        % (c["texto"], c["texto2"], c["violeta"], c["ciano"], c["verde"], c["verde"])
        + ".fvi{fill:%s}.fci{fill:%s}.fok{fill:%s}" % (c["violeta"], c["ciano"], c["verde"])
        + ".ln,.card{animation-duration:%ds;animation-iteration-count:infinite;animation-timing-function:ease-out}" % CICLO
        + ".cursor{animation:pisca 1s steps(1) infinite}@keyframes pisca{50%{opacity:0}}"
        + ".onda{transform-box:fill-box;transform-origin:center;animation:onda 1.2s ease-in-out infinite}"
        + "@keyframes onda{0%,100%{transform:scaleY(.35)}50%{transform:scaleY(1.6)}}"
        + ".pulso{animation:pulso 1.4s ease-in-out infinite}@keyframes pulso{50%{opacity:.25}}"
        + ".progresso{transform-box:fill-box;transform-origin:left;animation:prog %ds linear infinite}" % CICLO
        + "@keyframes prog{0%%,%.0f%%{transform:scaleX(0)}%.0f%%,100%%{transform:scaleX(1)}}" % (40, 88)
        + ".bolha{animation:flutua 18s ease-in-out infinite alternate}.b1{animation-delay:-6s}.b2{animation-delay:-12s}"
        + "@keyframes flutua{to{transform:translate(30px,-20px)}}"
        + "".join(surgir("t%d" % i, 2 + i * 6.5) for i in range(len(TERMINAL) + 1))
        + "".join(surgir("c%d" % i, 45 + i * 13) for i in range(len(CARDS)))
        + "@media (prefers-reduced-motion:reduce){.ln,.card{animation:none;opacity:1}.onda,.bolha,.progresso,.pulso,.cursor{animation:none}}"
    )

    defs_wp, corpo_wp = wallpaper(t, c)
    defs = (
        "<defs>" + defs_wp
        + '<filter id="desfoque" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="60"/></filter>'
        + '<filter id="sombra" x="-10%%" y="-10%%" width="120%%" height="130%%"><feDropShadow dx="0" dy="10" stdDeviation="12" '
          'flood-color="#000000" flood-opacity="%s"/></filter>' % (".45" if t == "escuro" else ".18")
        + '<linearGradient id="ondagrad" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="%s"/>'
          '<stop offset="1" stop-color="%s"/></linearGradient>' % (c["ciano"], c["violeta"])
        + '<linearGradient id="avatar" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8B5CF6"/>'
          '<stop offset="1" stop-color="#22D3EE"/></linearGradient>'
        + '<clipPath id="tela"><rect width="%d" height="%d" rx="16"/></clipPath>' % (L, A)
        + "</defs>"
    )
    corpo = (defs + '<g clip-path="url(#tela)">' + corpo_wp + menu(c, t)
             + terminal(c) + sobre(c) + crew(c) + dock(c, t) + "</g>")
    titulo = ("Área de trabalho do macOS: terminal com o Apollo atendendo um interfone, "
              "janela Sobre o Diogo e uma Crew de agentes analisando uma reunião")
    return tema.svg(L, A, corpo, estilo, titulo)


def gerar():
    for t, arquivo in (("escuro", "desktop-dark.svg"), ("claro", "desktop-light.svg")):
        conteudo = cena(t)
        tema.validar(conteudo)
        tema.salvar(os.path.join("assets", arquivo), conteudo)


if __name__ == "__main__":
    gerar()
