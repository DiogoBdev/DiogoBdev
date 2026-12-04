"""Desenha o iPhone que fica ao lado dos projetos no README: um carrossel com uma tela
para cada projeto. Gera assets/iphone.svg (a mesma imagem nos dois temas: tela escura).

Rode depois de mudar qualquer texto: python3 scripts/iphone.py
"""
import os
import tema

LS, AS = 300, 600            # tamanho do SVG
PX, PY = 10, 12              # canto do aparelho
PW, PH = 280, 572            # aparelho
TX, TY = PX + 12, PY + 12    # canto da tela
TW, TH = PW - 24, PH - 24    # tela
CICLO = 16                   # segundos para passar por todos os projetos

C = dict(tema.PALETA["escuro"])
C.update({"tela": "#0E0F13", "card": "#1A1B21", "card2": "#24252C"})

PROJETOS = [
    {"nome": "Apollo", "sub": "portaria por voz", "linhas": ("Atende o interfone", "sem porteiro humano"),
     "stack": "Python · CrewAI · Asterisk", "cor": ("#34D399", "#059669"), "visual": "chamada"},
    {"nome": "Talos", "sub": "reuniões de vendas", "linhas": ("Lê a reunião e acha", "dores e oportunidades"),
     "stack": "Node.js · Crew de agentes", "cor": ("#A78BFA", "#6D28D9"), "visual": "insights"},
    {"nome": "Wall-e", "sub": "atendente no Telegram", "linhas": ("Atende clientes com", "o Claude, 24 horas"),
     "stack": "Node.js · Claude · Telegram", "cor": ("#38BDF8", "#0369A1"), "visual": "chat"},
    {"nome": "Nids", "sub": "investimentos simulados", "linhas": ("4 corretores de IA", "disputam a carteira"),
     "stack": "Node.js · dados de mercado", "cor": ("#22D3EE", "#0E7490"), "visual": "mercado"},
    {"nome": "Bufunfai", "sub": "finanças por mensagem", "linhas": ("Anote gastos só", "mandando mensagem"),
     "stack": "TypeScript · Claude · SQLite", "cor": ("#FBBF24", "#D97706"), "visual": "financas"},
]

TEXTOS = []


def texto(x, y, s, tam, classe, disponivel, mono=False, extra=""):
    TEXTOS.append((s, tam, mono, disponivel))
    return '<text x="%s" y="%s" class="%s %s" font-size="%s"%s>%s</text>' % (
        x, y, "m" if mono else "s", classe, tam, extra, tema.esc(s))


def balao(x, y, s, direita, cor_fundo, classe, largura_max=176):
    """Balão de chat; cresce com o texto."""
    w = min(largura_max, tema.largura_texto(s, 11.5, False) + 24)
    bx = x - w if direita else x
    return ('<rect x="%.1f" y="%d" width="%.1f" height="28" rx="14" fill="%s"/>' % (bx, y, w, cor_fundo)
            + texto(bx + 12, y + 18, s, 11.5, classe, w - 20))


# ---------- visuais de cada tela (coordenadas locais da tela, 0..TW) ----------

def v_chamada(p):
    s = '<circle cx="128" cy="252" r="36" fill="url(#g_Apollo)"/>'
    s += ('<path d="M115 238 c3 -3 6 -3 8 0 l3 4 c1.5 2 0 4.5 -2 6 c2.5 4.5 5.5 7.5 10 10 c1.5 -2 4 -3.5 6 -2 l4 3 '
          'c3 2 3 5 0 8 c-4.5 4.5 -12 3 -19.5 -4.5 c-7.5 -7.5 -9 -15 -9.5 -24.5 z" fill="#FFFFFF"/>')
    s += texto(128, 312, "Interfone 1204", 15, "tx", 200, extra=' text-anchor="middle" font-weight="700"')
    s += texto(128, 331, "em chamada · 00:07", 11, "t2", 200, extra=' text-anchor="middle"')
    for i in range(22):
        alt = 6 + (i * 7919 % 19)
        s += ('<rect class="onda" x="%.1f" y="%.1f" width="4" height="%d" rx="2" fill="#34D399" '
              'style="animation-delay:-%.2fs"/>' % (52 + i * 7, 368 - alt / 2.0, alt, (i * 0.137) % 1.2))
    s += '<circle cx="128" cy="414" r="18" fill="#FF453A"/>'
    s += '<rect x="119" y="411" width="18" height="6" rx="3" fill="#FFFFFF"/>'
    return s


def v_insights(p):
    s = ""
    itens = [("Dor", "vi", "#A78BFA", "“Perdemos lead por demora.”"),
             ("Objeção", "ci", "#22D3EE", "“Chatbot não deu certo.”"),
             ("Oportunidade", "ok", "#34D399", "“Na hora, fecho o dobro.”")]
    y = 206
    for rot, cls, cor, cit in itens:
        s += '<rect x="20" y="%d" width="216" height="62" rx="14" fill="%s"/>' % (y, C["card2"])
        s += '<rect x="30" y="%d" width="3" height="42" rx="1.5" fill="%s"/>' % (y + 10, cor)
        s += texto(42, y + 24, rot, 11.5, cls, 120, extra=' font-weight="700"')
        s += texto(42, y + 44, cit, 11, "tx", 186, extra=' font-style="italic"')
        y += 72
    return s


def v_chat(p):
    s = balao(236, 210, "Vocês abrem no sábado?", True, "#0A84FF", "branco")
    s += balao(20, 248, "Abrimos, das 9h às 13h.", False, C["card2"], "tx")
    s += balao(20, 280, "Quer agendar um horário?", False, C["card2"], "tx")
    s += balao(236, 318, "Quero, às 10h.", True, "#0A84FF", "branco")
    s += balao(20, 356, "Agendado: sábado, 10h ✓", False, C["card2"], "tx")
    s += texto(20, 410, "Wall-e está digitando…", 10.5, "t2", 200, extra=' font-style="italic"')
    return s


def v_mercado(p):
    pontos = [(20, 280), (50, 262), (80, 270), (110, 240), (140, 248), (170, 222), (200, 230), (236, 206)]
    linha = " ".join("%d,%d" % xy for xy in pontos)
    s = '<polygon points="20,296 %s 236,296" fill="url(#g_area)"/>' % linha
    s += '<polyline points="%s" fill="none" stroke="#22D3EE" stroke-width="2.5" stroke-linejoin="round"/>' % linha
    s += '<circle cx="236" cy="206" r="4" fill="#22D3EE"/>'
    linhas = [("Conservador", "+0,8%", "ok"), ("Moderado", "+2,1%", "ok"),
              ("Arrojado", "−1,4%", "ruim"), ("Cripto", "+5,3%", "ok")]
    y = 312
    for nome, val, cls in linhas:
        s += '<rect x="20" y="%d" width="216" height="26" rx="8" fill="%s"/>' % (y, C["card2"])
        s += texto(32, y + 17, nome, 11.5, "tx", 120)
        s += texto(226, y + 17, val, 11.5, cls, 60, extra=' text-anchor="end" font-weight="700"')
        y += 30
    return s


def v_financas(p):
    s = balao(236, 210, "gastei 42 no mercado", True, "#0A84FF", "branco")
    s += balao(20, 248, "Anotado: R$ 42 em Mercado.", False, C["card2"], "tx", 200)
    s += '<rect x="20" y="300" width="216" height="108" rx="16" fill="%s"/>' % C["card2"]
    s += texto(34, 326, "Limite do mês · Mercado", 11, "t2", 180)
    s += texto(34, 354, "R$ 358 restantes", 18, "tx", 180, extra=' font-weight="700"')
    s += '<rect x="34" y="372" width="188" height="8" rx="4" fill="#3A3B42"/>'
    s += '<rect x="34" y="372" width="122" height="8" rx="4" fill="#FBBF24"/>'
    s += texto(34, 398, "65% usado", 10.5, "t2", 120)
    return s


VISUAIS = {"chamada": v_chamada, "insights": v_insights, "chat": v_chat, "mercado": v_mercado, "financas": v_financas}


def icone_app(p, x, y):
    ident = "g_" + p["nome"].replace("-", "")
    return '<rect x="%d" y="%d" width="52" height="52" rx="13" fill="url(#%s)"/>' % (x, y, ident) + texto(
        x + 26, y + 34, p["nome"][0], 24, "branco", 40, extra=' text-anchor="middle" font-weight="800"')


def slide(p, i):
    s = '<g class="slide" transform="translate(%d 0)">' % (i * TW)
    s += icone_app(p, 20, 64)
    s += texto(84, 86, p["nome"], 20, "tx", 150, extra=' font-weight="800"')
    s += texto(84, 106, p["sub"], 11.5, "t2", 150)
    s += texto(20, 152, p["linhas"][0], 16, "tx", 216, extra=' font-weight="700"')
    s += texto(20, 173, p["linhas"][1], 16, "tx", 216, extra=' font-weight="700"')
    s += '<rect x="10" y="192" width="236" height="246" rx="20" fill="%s"/>' % C["card"]
    s += VISUAIS[p["visual"]](p)
    s += texto(20, 466, p["stack"], 10.5, "t2", 216)
    s += "</g>"
    return s


def carrossel_css():
    n = len(PROJETOS)
    passo = 100.0 / n
    quadros = []
    pontos = []
    for i in range(n):
        ini, fim = i * passo, i * passo + passo * 0.8
        quadros.append("%.1f%%,%.1f%%{transform:translateX(-%dpx)}" % (ini, fim, i * TW))
        pontos.append("%.1f%%,%.1f%%{transform:translateX(%dpx)}" % (ini, fim, i * 14))
    quadros.append("100%%{transform:translateX(-%dpx)}" % (n * TW))
    pontos.append("100%{transform:translateX(0)}")
    return ("@keyframes carrossel{%s}@keyframes pontos{%s}" % ("".join(quadros), "".join(pontos))
            + ".trilho{animation:carrossel %ds cubic-bezier(.65,0,.35,1) infinite}" % CICLO
            + ".ponto-ativo{animation:pontos %ds cubic-bezier(.65,0,.35,1) infinite}" % CICLO)


def cena():
    del TEXTOS[:]
    defs = "<defs>"
    for p in PROJETOS:
        defs += ('<linearGradient id="g_%s" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="%s"/>'
                 '<stop offset="1" stop-color="%s"/></linearGradient>' % ((p["nome"].replace("-", ""),) + p["cor"]))
    defs += ('<linearGradient id="g_area" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#22D3EE" stop-opacity=".35"/>'
             '<stop offset="1" stop-color="#22D3EE" stop-opacity="0"/></linearGradient>'
             '<linearGradient id="titanio" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5A5B61"/>'
             '<stop offset=".5" stop-color="#2B2C31"/><stop offset="1" stop-color="#4A4B51"/></linearGradient>'
             '<filter id="sombra" x="-20%%" y="-10%%" width="140%%" height="125%%"><feDropShadow dx="0" dy="14" '
             'stdDeviation="12" flood-color="#000000" flood-opacity=".35"/></filter>'
             '<clipPath id="tela"><rect x="%d" y="%d" width="%d" height="%d" rx="40"/></clipPath></defs>'
             % (TX, TY, TW, TH))

    aparelho = (
        # botões laterais
        '<rect x="%d" y="%d" width="4" height="28" rx="2" fill="#3A3B40"/>' % (PX - 3, PY + 110)
        + '<rect x="%d" y="%d" width="4" height="48" rx="2" fill="#3A3B40"/>' % (PX - 3, PY + 156)
        + '<rect x="%d" y="%d" width="4" height="48" rx="2" fill="#3A3B40"/>' % (PX - 3, PY + 214)
        + '<rect x="%d" y="%d" width="4" height="76" rx="2" fill="#3A3B40"/>' % (PX + PW - 1, PY + 170)
        + '<g filter="url(#sombra)"><rect x="%d" y="%d" width="%d" height="%d" rx="52" fill="url(#titanio)"/></g>' % (PX, PY, PW, PH)
        + '<rect x="%d" y="%d" width="%d" height="%d" rx="48" fill="#000000"/>' % (PX + 4, PY + 4, PW - 8, PH - 8)
        + '<rect x="%d" y="%d" width="%d" height="%d" rx="40" fill="%s"/>' % (TX, TY, TW, TH, C["tela"])
    )

    trilho = '<g class="trilho">'
    for i, p in enumerate(PROJETOS + [PROJETOS[0]]):
        trilho += slide(p, i)
    trilho += "</g>"

    tela = '<g clip-path="url(#tela)"><g transform="translate(%d %d)">' % (TX, TY) + trilho
    # barra de status e Dynamic Island ficam fixas por cima do carrossel
    tela += texto(34, 30, "9:41", 14, "tx", 60, extra=' font-weight="700"')
    tela += '<rect x="%d" y="12" width="92" height="28" rx="14" fill="#000000"/>' % (TW / 2 - 46)
    tela += ''.join('<rect x="%d" y="%d" width="3" height="%d" rx="1" fill="%s"/>' % (186 + k * 5, 27 - h, h, C["texto"])
                    for k, h in enumerate((4, 6, 8, 10)))
    tela += '<rect x="210" y="18" width="24" height="12" rx="3.5" fill="none" stroke="%s" stroke-opacity=".6"/>' % C["texto"]
    tela += '<rect x="212" y="20" width="17" height="8" rx="2" fill="%s"/>' % C["texto"]
    # pontinhos do carrossel
    x0 = TW / 2.0 - (len(PROJETOS) - 1) * 7
    for k in range(len(PROJETOS)):
        tela += '<circle cx="%.1f" cy="500" r="3.5" fill="%s" fill-opacity=".3"/>' % (x0 + k * 14, C["texto"])
    tela += '<circle class="ponto-ativo" cx="%.1f" cy="500" r="3.5" fill="%s"/>' % (x0, C["texto"])
    tela += '<rect x="%d" y="%d" width="100" height="5" rx="2.5" fill="%s"/>' % (TW / 2 - 50, TH - 14, C["texto"])
    tela += "</g></g>"

    estilo = (
        ".s{font-family:%s}.m{font-family:%s}" % (tema.SANS, tema.MONO)
        + ".tx{fill:%s}.t2{fill:%s}.vi{fill:#A78BFA}.ci{fill:#22D3EE}.ok{fill:#34D399}.ruim{fill:#FF6B6B}.branco{fill:#FFFFFF}"
        % (C["texto"], C["texto2"])
        + carrossel_css()
        + ".onda{transform-box:fill-box;transform-origin:center;animation:onda 1.2s ease-in-out infinite}"
        + "@keyframes onda{0%,100%{transform:scaleY(.4)}50%{transform:scaleY(1.5)}}"
        + "@media (prefers-reduced-motion:reduce){.trilho,.ponto-ativo,.onda{animation:none}}"
    )
    titulo = "iPhone passando pelas telas dos projetos: " + ", ".join(p["nome"] for p in PROJETOS)
    return tema.svg(LS, AS, defs + aparelho + tela, estilo, titulo)


def gerar():
    conteudo = cena()
    tema.validar(conteudo)
    tema.salvar(os.path.join("assets", "iphone.svg"), conteudo)


if __name__ == "__main__":
    gerar()
