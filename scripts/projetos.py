"""Desenha o painel "Projetos em destaque": a lista de projetos à esquerda e um iPhone à
direita, passando pelas telas de cada projeto. Cada tela reproduz o front real do projeto
(cores, fontes e componentes tirados do código de cada repositório). Enquanto uma tela
está no iPhone, o projeto correspondente fica em destaque na lista.

Gera assets/projetos-dark.svg e projetos-light.svg (só a lista muda de tema; as telas são
as do próprio app). Rode depois de mudar qualquer texto: python3 scripts/projetos.py
"""
import os
import tema

L, A = 860, 600
PX, PY = 552, 14             # canto do aparelho
PW, PH = 280, 572
TX, TY = PX + 12, PY + 12    # canto da tela
TW, TH = PW - 24, PH - 24    # tela: 256 x 548
SEG = 3.4                    # segundos que cada projeto fica na tela

PROJETOS = [
    {"nome": "Apollo", "desc": "Portaria por voz que atende o interfone sozinha",
     "stack": "Python · CrewAI · Asterisk · speech-to-text", "icone": ("#3987E5", "#38D6E6")},
    {"nome": "Talos", "desc": "Lê reuniões de vendas e acha dores e oportunidades",
     "stack": "Node.js · Crew de agentes · OpenRouter", "icone": ("#2EE6C6", "#0E9C86")},
    {"nome": "Wall-e", "desc": "Atendente com Claude no Telegram, 24 horas",
     "stack": "Node.js · Claude · Telegram Bot API", "icone": ("#2AABEE", "#229ED9")},
    {"nome": "Nids", "desc": "Quatro corretores de IA disputando a carteira",
     "stack": "Node.js · dados públicos de mercado", "icone": ("#7AA2FF", "#4F6FD8")},
    {"nome": "Bufunfai", "desc": "Finanças pessoais registradas por mensagem",
     "stack": "TypeScript · Claude · SQLite · Telegram", "icone": ("#2F7D4F", "#1D5735")},
]

LISTA = {
    "escuro": {"card": "#161B22", "borda": "#30363D", "texto": "#E6EDF3", "texto2": "#9198A1", "trilho": "#30363D"},
    "claro": {"card": "#F6F8FA", "borda": "#D0D7DE", "texto": "#1F2328", "texto2": "#59636E", "trilho": "#D0D7DE"},
}

TEXTOS = []


# ---------------------------------------------------------------- helpers

def t(x, y, s, tam, cor, disponivel, mono=False, peso=None, extra=""):
    """Texto com cor direta; registra a largura para o teste de caber."""
    TEXTOS.append((s, tam, mono, disponivel))
    p = ' font-weight="%s"' % peso if peso else ""
    return '<text x="%s" y="%s" class="%s" font-size="%s" fill="%s"%s%s>%s</text>' % (
        x, y, "m" if mono else "s", tam, cor, p, extra, tema.esc(s))


def r(x, y, w, h, rx, cor, extra=""):
    return '<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s"%s/>' % (x, y, w, h, rx, cor, extra)


def chip(x_dir, y, s, cor_fundo, cor_texto, tam=10, mono=False):
    """Etiqueta alinhada pela direita em x_dir."""
    w = tema.largura_texto(s, tam, mono) + 16
    return r(x_dir - w, y, w, 20, 10, cor_fundo) + t(x_dir - w + 8, y + 14, s, tam, cor_texto, w - 12, mono, 600)


def status(cor):
    """Barra de status do iOS (hora, sinal, bateria), na cor da tela."""
    s = t(30, 32, "9:41", 14, cor, 60, peso=700)
    s += "".join(r(178 + k * 5, 27 - h, 3, h, 1, cor) for k, h in enumerate((4, 6, 8, 10)))
    s += '<rect x="202" y="19" width="23" height="11" rx="3.5" fill="none" stroke="%s" stroke-opacity=".55"/>' % cor
    s += r(204, 21, 16, 7, 2, cor)
    return s


def onda(x, y, n, cor, passo=6):
    s = ""
    for i in range(n):
        alt = 5 + (i * 7919 % 17)
        s += ('<rect class="onda" x="%s" y="%.1f" width="3" height="%d" rx="1.5" fill="%s" style="animation-delay:-%.2fs"/>'
              % (x + i * passo, y - alt / 2.0, alt, cor, (i * 0.137) % 1.2))
    return s


def faisca(x, y, w, h, valores, cor):
    lo, hi = min(valores), max(valores)
    pts = " ".join("%.1f,%.1f" % (x + i * w / float(len(valores) - 1), y + h - (v - lo) / float(hi - lo or 1) * h)
                   for i, v in enumerate(valores))
    return '<polyline points="%s" fill="none" stroke="%s" stroke-width="1.8" stroke-linejoin="round"/>' % (pts, cor)


# ---------------------------------------------------------------- telas (coordenadas da tela, 256 x 548)

def tela_apollo():
    """Painel do Apollo, aba Atendimentos (tema escuro do painel: static/index.html e acesso.css)."""
    c = {"bg": "#080D18", "surf": "#101A2C", "line": "#1C2A44", "tx": "#EEF3FF", "t2": "#A9B6CF", "t3": "#7D8AA3",
         "ac": "#3987E5", "ac2": "#38D6E6", "good": "#4FD18B", "goods": "#0F2A1E", "warn": "#F5C35A", "warns": "#2E2510"}
    s = r(0, 0, TW, TH, 0, c["bg"])
    s += '<circle cx="30" cy="40" r="150" fill="url(#brilho_apollo)"/>'
    s += status(c["tx"])
    s += '<circle cx="32" cy="72" r="11" fill="url(#ic_Apollo)"/>'
    s += t(50, 77, "Apollo", 16, c["tx"], 100, peso=700)
    s += t(236, 77, "Jardins", 11, c["t3"], 80, extra=' text-anchor="end"')
    s += r(20, 92, 96, 26, 13, c["ac"]) + t(32, 109, "Atendimentos", 11, "#FFFFFF", 80, peso=600)
    s += t(128, 109, "Visão geral", 11, c["t2"], 80)
    for i, (rot, val) in enumerate((("Hoje", "38 chamadas"), ("Custo médio", "R$ 0,11"))):
        x = 20 + i * 112
        s += r(x, 130, 104, 54, 12, c["surf"], ' stroke="%s"' % c["line"])
        s += t(x + 12, 150, rot, 10.5, c["t3"], 84)
        s += t(x + 12, 172, val, 14, c["tx"], 88, peso=700)
    s += t(20, 214, "Atendimentos", 13, c["tx"], 120, peso=700)
    s += '<circle class="pisca" cx="196" cy="210" r="3.5" fill="%s"/>' % c["good"]
    s += t(236, 214, "ao vivo", 10.5, c["good"], 50, extra=' text-anchor="end"')
    s += r(20, 226, 216, 96, 14, c["surf"], ' stroke="%s"' % c["ac"])
    s += t(34, 246, "Interfone 1204 · agora", 10.5, c["t3"], 180)
    s += t(34, 266, "Entrega · Apto 82", 14, c["tx"], 180, peso=700)
    s += onda(34, 290, 30, c["ac2"])
    s += t(34, 312, "ligando para o morador…", 10.5, c["ac2"], 180)
    linhas = [("E", "Entrega", "apto 82 · 09:41", "Autorizado", c["good"], c["goods"]),
              ("V", "Visitante", "apto 31 · 09:12", "Liberado", c["good"], c["goods"]),
              ("P", "Prestador", "apto 104 · 08:47", "Sem resposta", c["warn"], c["warns"])]
    y = 334
    for letra, tit, sub, est, cor, fundo in linhas:
        s += r(20, y, 216, 50, 12, c["surf"], ' stroke="%s"' % c["line"])
        s += '<circle cx="40" cy="%d" r="12" fill="%s"/>' % (y + 25, "#13284A")
        s += t(40, y + 29.5, letra, 11, c["ac"], 14, peso=700, extra=' text-anchor="middle"')
        s += t(60, y + 22, tit, 11.5, c["tx"], 84, peso=600)
        s += t(60, y + 38, sub, 9.5, c["t3"], 92, mono=True)
        s += chip(228, y + 15, est, fundo, cor, 9.5)
        y += 58
    return s


def tela_talos():
    """Talos, Visão geral (public/style.css, tema escuro; rótulos em JetBrains Mono)."""
    c = {"bg": "#060A0F", "surf": "#0C131A", "surf2": "#111A23", "line": "#16202A", "ink": "#E6EEF2", "ink2": "#9DB0BC",
         "ink3": "#687C8B", "ac": "#2EE6C6", "trilho": "#121C24", "hot": "#E66767", "warm": "#8A8E94", "cold": "#3987E5",
         "mark": "#12463F"}
    s = r(0, 0, TW, TH, 0, c["bg"])
    s += '<circle cx="220" cy="60" r="160" fill="url(#brilho_talos)"/>'
    s += status(c["ink"])
    s += t(20, 77, "TALOS", 15, c["ac"], 80, mono=True, peso=800, extra=' letter-spacing="2"')
    s += t(236, 77, "visão geral", 10.5, c["ink2"], 100, mono=True, extra=' text-anchor="end"')
    s += t(20, 112, "Problemas do cliente", 14, c["ink"], 216, peso=700)
    s += t(20, 129, "em 42 reuniões", 10, c["ink3"], 216, mono=True)
    y = 150
    for rot, pct in (("Demora no atendimento", 68), ("Leads perdidos", 54), ("Processo manual", 41), ("Falta de dados", 27)):
        s += t(20, y, rot, 11, c["ink2"], 170)
        s += t(236, y, "%d%%" % pct, 10.5, c["ink"], 40, mono=True, extra=' text-anchor="end"')
        s += r(20, y + 7, 216, 6, 3, c["trilho"]) + r(20, y + 7, 216 * pct / 100.0, 6, 3, c["ac"])
        y += 34
    s += t(20, 300, "Temperatura dos clientes", 12.5, c["ink"], 216, peso=700)
    for i, (rot, n, cor) in enumerate((("quente", 12, c["hot"]), ("morno", 19, c["warm"]), ("frio", 11, c["cold"]))):
        x = 20 + i * 74
        s += r(x, 312, 68, 56, 12, c["surf"], ' stroke="%s"' % c["line"])
        s += t(x + 12, 340, str(n), 19, cor, 50, mono=True, peso=700)
        s += t(x + 12, 358, rot, 10, c["ink3"], 50, mono=True)
    s += t(20, 398, "Citação original", 12.5, c["ink"], 216, peso=700)
    s += r(20, 410, 216, 78, 12, c["surf2"], ' stroke="%s"' % c["line"]) + r(20, 410, 3, 78, 1.5, c["ac"])
    s += r(32, 422, 150, 18, 4, c["mark"])
    s += t(34, 436, "“Hoje a gente perde lead", 11.5, c["ink"], 190, extra=' font-style="italic"')
    s += t(34, 455, "por demora no retorno.”", 11.5, c["ink"], 190, extra=' font-style="italic"')
    s += t(34, 476, "reunião 03 · 12:04 · dor", 9.5, c["ink3"], 190, mono=True)
    return s


def balao(lado, y, linhas, hora, c):
    """Balão do Telegram (tema escuro). lado: 'in' (bot) ou 'out' (cliente)."""
    w = max(max(tema.largura_texto(l, 12, False) for l in linhas) + 24, 92)
    w = min(w, 216)
    h = 14 + 17 * len(linhas) + 14
    x = 236 - w if lado == "out" else 20
    s = r(x, y, w, h, 14, c["out"] if lado == "out" else c["in"])
    for i, l in enumerate(linhas):
        s += t(x + 11, y + 19 + i * 17, l, 12, c["tx"], w - 22)
    cor_h = c["hora_out"] if lado == "out" else c["hora_in"]
    marca = " ✓✓" if lado == "out" else ""
    s += t(x + w - 10, y + h - 6, hora + marca, 9, cor_h, 48, extra=' text-anchor="end"')
    return s, h


def tela_walle():
    """Conversa com o Wall-e no Telegram (tema escuro do app)."""
    c = {"topo": "#17212B", "chat": "#0E1621", "in": "#182533", "out": "#2B5278", "tx": "#F5F5F5",
         "hora_in": "#6D7F8F", "hora_out": "#7DA8D3", "azul": "#6AB2F2", "sub": "#708499"}
    s = r(0, 0, TW, TH, 0, c["chat"])
    s += r(0, 0, TW, 98, 0, c["topo"])
    s += status("#FFFFFF")
    s += '<path d="M24 68 l-8 8 l8 8" fill="none" stroke="%s" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>' % c["azul"]
    s += '<circle cx="54" cy="76" r="17" fill="url(#ic_Walle)"/>'
    s += t(54, 81.5, "W", 15, "#FFFFFF", 20, peso=800, extra=' text-anchor="middle"')
    s += t(80, 72, "Wall-e", 14, "#FFFFFF", 120, peso=700)
    s += t(80, 89, "bot", 11, c["sub"], 80)
    s += r(96, 110, 64, 20, 10, "#1E2C3A") + t(128, 124, "Hoje", 10.5, "#FFFFFF", 50, extra=' text-anchor="middle"')
    y = 142
    for lado, linhas, hora in (
            ("out", ["Vocês abrem no sábado?"], "10:02"),
            ("in", ["Abrimos sim, das 9h às 13h.", "Quer agendar um horário?"], "10:02"),
            ("out", ["Quero, às 10h"], "10:03"),
            ("in", ["Pronto! Sábado às 10h ✓", "Te lembro na sexta."], "10:03")):
        b, h = balao(lado, y, linhas, hora, c)
        s += b
        y += h + 10
    s += r(20, y, 70, 30, 15, c["in"])
    s += "".join('<circle class="digita" cx="%d" cy="%d" r="3.5" fill="%s" style="animation-delay:%.2fs"/>'
                 % (40 + k * 15, y + 15, c["hora_in"], k * 0.2) for k in range(3))
    s += r(0, 492, TW, 56, 0, c["topo"])
    s += r(14, 500, 188, 34, 17, "#242F3D") + t(30, 522, "Mensagem", 12.5, c["hora_in"], 140)
    s += '<circle cx="226" cy="517" r="15" fill="%s"/>' % "#2AABEE"
    s += '<path d="M220 517 l12 -6 l-3 13 l-3 -3 l-2 2 v-4 l5 -5 l-7 4 z" fill="#FFFFFF"/>'
    return s


def tela_nids():
    """Nids, Visão geral (public/css/style.css, tema escuro; números em Geist Mono)."""
    c = {"bg": "#0B0E13", "panel": "#141920", "fg": "#E8EBF0", "muted": "#98A0AD", "faint": "#6B7380", "line": "#252B34",
         "ac": "#7AA2FF", "up": "#3FCA7E", "down": "#FF6B61"}
    s = r(0, 0, TW, TH, 0, c["bg"])
    s += status(c["fg"])
    s += t(20, 77, "Nids", 17, c["fg"], 80, peso=800)
    s += '<circle class="pisca" cx="190" cy="73" r="3.5" fill="%s"/>' % c["up"]
    s += t(236, 77, "ao vivo", 10.5, c["muted"], 50, extra=' text-anchor="end"')
    x = 20
    for i, aba in enumerate(("Visão geral", "Mercado", "Corretores")):
        cor = c["fg"] if i == 0 else c["muted"]
        s += t(x, 106, aba, 11, cor, 80, peso=600 if i == 0 else None)
        if i == 0:
            s += r(x, 113, 62, 2, 1, c["ac"])
        x += tema.largura_texto(aba, 11, False) + 18
    s += '<line x1="20" y1="116" x2="236" y2="116" stroke="%s"/>' % c["line"]
    s += t(20, 142, "Seus corretores", 13, c["fg"], 130, peso=700)
    s += t(236, 142, "comparar →", 10.5, c["ac"], 80, extra=' text-anchor="end"')
    corretores = [("Conservador", "#199E70", "+0,8%", True, [3, 4, 4, 5, 5, 6, 6, 7]),
                  ("Equilibrado", "#3987E5", "+2,1%", True, [2, 4, 3, 5, 6, 5, 7, 8]),
                  ("Louco", "#D95926", "−3,6%", False, [8, 5, 9, 4, 7, 3, 5, 2]),
                  ("Dividendos", "#9085E9", "+1,2%", True, [3, 3, 4, 4, 5, 5, 5, 6])]
    for i, (nome, cor, val, sobe, serie) in enumerate(corretores):
        x, y = 20 + (i % 2) * 112, 154 + (i // 2) * 100
        s += r(x, y, 104, 92, 12, c["panel"], ' stroke="%s"' % c["line"])
        s += '<circle cx="%d" cy="%d" r="4" fill="%s"/>' % (x + 14, y + 18, cor)
        s += t(x + 24, y + 22, nome, 11, c["fg"], 74, peso=600)
        s += t(x + 12, y + 46, val, 15, c["up"] if sobe else c["down"], 80, mono=True, peso=700)
        s += faisca(x + 12, y + 56, 80, 24, serie, cor)
    s += t(20, 384, "Suas moedas", 13, c["fg"], 130, peso=700)
    y = 396
    for cod, nome, preco, var, sobe in (("USD", "Dólar", "R$ 5,43", "▲ 0,3%", True),
                                        ("EUR", "Euro", "R$ 6,31", "▼ 0,1%", False),
                                        ("BTC", "Bitcoin", "R$ 512 mil", "▲ 2,4%", True)):
        s += '<line x1="20" y1="%d" x2="236" y2="%d" stroke="%s"/>' % (y, y, c["line"])
        s += t(20, y + 23, cod, 11.5, c["fg"], 40, mono=True, peso=700)
        s += t(56, y + 23, nome, 11, c["muted"], 60)
        s += t(178, y + 23, preco, 11, c["fg"], 80, mono=True, extra=' text-anchor="end"')
        s += t(236, y + 23, var, 10.5, c["up"] if sobe else c["down"], 52, mono=True, extra=' text-anchor="end"')
        y += 34
    return s


def tela_bufunfai():
    """Bufunfai, painel do mês (web/src/index.css e landing/Mockups.tsx; tema papel, fonte Inter)."""
    c = {"paper": "#F3ECDF", "card": "#FFFAF1", "line": "#E2D6C1", "ink": "#2A261F", "muted": "#7A7062",
         "brand": "#2F7D4F", "brand7": "#1D5735", "brand1": "#D6EADB", "brand2": "#ADD3B7", "expense": "#C8443B",
         "warn": "#8A5A00", "warns": "#FDF1D6"}
    s = r(0, 0, TW, TH, 0, c["paper"])
    s += status(c["ink"])
    s += t(20, 77, "Bufunfai", 17, c["brand7"], 110, peso=800)
    s += '<circle cx="224" cy="72" r="12" fill="%s"/>' % c["brand1"]
    s += t(224, 76.5, "D", 11, c["brand7"], 14, peso=700, extra=' text-anchor="middle"')
    s += r(20, 92, 216, 100, 18, c["brand7"])
    s += t(36, 116, "Saldo de dezembro", 11, c["brand1"], 180)
    s += t(36, 148, "R$ 3.482,10", 25, "#FFFFFF", 180, peso=800)
    s += t(36, 174, "+12% que novembro", 11, c["brand2"], 180)
    for i, (rot, val, cor) in enumerate((("Receitas", "R$ 6.200", c["brand"]), ("Despesas", "R$ 2.717", c["expense"]))):
        x = 20 + i * 112
        s += r(x, 202, 104, 56, 14, c["card"], ' stroke="%s"' % c["line"])
        s += t(x + 12, 222, rot, 10.5, c["muted"], 84)
        s += t(x + 12, 245, val, 14.5, cor, 84, peso=700)
    s += t(20, 286, "Próximas contas", 13, c["ink"], 150, peso=700)
    y = 298
    for nome, sub, est, fundo, cor in (("Aluguel", "Venceu 05/12 · todo mês", "Paga", c["brand1"], c["brand7"]),
                                       ("Internet", "Vence 10/12 · todo mês", "em 3 dias", c["warns"], c["warn"]),
                                       ("Luz", "Vence 12/12", "R$ 182", "#EFE6D6", c["ink"])):
        s += r(20, y, 216, 46, 12, c["card"], ' stroke="%s"' % c["line"])
        s += t(32, y + 20, nome, 12, c["ink"], 110, peso=600)
        s += t(32, y + 36, sub, 9.5, c["muted"], 130)
        s += chip(226, y + 13, est, fundo, cor, 9.5)
        y += 54
    s += t(20, 476, "Reserva de emergência", 11.5, c["ink"], 170, peso=600)
    s += t(236, 476, "64%", 11.5, c["brand"], 40, peso=700, extra=' text-anchor="end"')
    s += r(20, 486, 216, 8, 4, "#E9DFCC") + r(20, 486, 138, 8, 4, c["brand"])
    return s


TELAS = [tela_apollo, tela_talos, tela_walle, tela_nids, tela_bufunfai]


# ---------------------------------------------------------------- lista, aparelho e animação

def icone(p, x, y, tam=52):
    ident = "ic_" + p["nome"].replace("-", "")
    meio = tam / 2.0
    s = r(x, y, tam, tam, tam * 0.25, "url(#%s)" % ident)
    letra = {"Bufunfai": "R$"}.get(p["nome"], p["nome"][0])
    cor = "#03231D" if p["nome"] == "Talos" else "#FFFFFF"
    s += t(x + meio, y + meio + 8, letra, 22 if len(letra) == 1 else 17, cor, tam - 8, peso=800, extra=' text-anchor="middle"')
    return s


def item(p, i, lc):
    y = 26 + i * 112
    s = '<g class="item">'
    s += r(0, y, 520, 100, 18, lc["card"], ' fill-opacity=".0" stroke="%s"' % lc["borda"])
    s += '<g class="destaque" style="animation-name:ativo%d">' % i
    s += r(0, y, 520, 100, 18, lc["card"], ' stroke="%s"' % p["icone"][0])
    s += r(84, y + 88, 412, 3, 1.5, lc["trilho"])
    s += r(84, y + 88, 412, 3, 1.5, p["icone"][0], ' class="progresso" style="animation-name:prog%d"' % i)
    s += "</g>"
    s += icone(p, 18, y + 22)
    s += t(84, y + 38, p["nome"], 19, lc["texto"], 200, peso=700)
    s += t(84, y + 60, p["desc"], 13.5, lc["texto2"], 412)
    s += t(84, y + 79, p["stack"], 11, lc["texto2"], 412, mono=True)
    s += "</g>"
    return s


def css(n):
    passo = 100.0 / n
    hold = passo * 0.82
    quadros = "".join("%.2f%%,%.2f%%{transform:translateX(-%dpx)}" % (i * passo, i * passo + hold, i * TW) for i in range(n))
    quadros += "100%%{transform:translateX(-%dpx)}" % (n * TW)
    s = "@keyframes carrossel{%s}" % quadros
    s += ".trilho{animation:carrossel %.1fs cubic-bezier(.65,0,.35,1) infinite}" % (SEG * n)
    s += ".destaque{opacity:0;animation-duration:%.1fs;animation-iteration-count:infinite}" % (SEG * n)
    s += (".progresso{transform-box:fill-box;transform-origin:left;transform:scaleX(0);"
          "animation-duration:%.1fs;animation-iteration-count:infinite;animation-timing-function:linear}" % (SEG * n))
    for i in range(n):
        ini, fim = i * passo, i * passo + passo
        if i == 0:
            s += "@keyframes ativo0{0%%,%.2f%%{opacity:1}%.2f%%,%.2f%%{opacity:0}100%%{opacity:1}}" % (fim - 2, fim, 100 - 2)
        else:
            s += "@keyframes ativo%d{0%%,%.2f%%{opacity:0}%.2f%%,%.2f%%{opacity:1}%.2f%%,100%%{opacity:0}}" % (
                i, ini - 2, ini, fim - 2, fim)
        s += "@keyframes prog%d{0%%,%.2f%%{transform:scaleX(0)}%.2f%%{transform:scaleX(1)}%.2f%%,100%%{transform:scaleX(0)}}" % (
            i, ini, ini + hold, min(ini + hold + .01, 100))
    s += ".onda{transform-box:fill-box;transform-origin:center;animation:onda 1.2s ease-in-out infinite}"
    s += "@keyframes onda{0%,100%{transform:scaleY(.4)}50%{transform:scaleY(1.5)}}"
    s += ".pisca{animation:pisca 1.4s ease-in-out infinite}@keyframes pisca{50%{opacity:.25}}"
    s += ".digita{animation:digita 1s ease-in-out infinite}@keyframes digita{50%{opacity:.25}}"
    s += ("@media (prefers-reduced-motion:reduce){.trilho,.progresso,.onda,.pisca,.digita{animation:none}"
          ".destaque{animation:none;opacity:0}}")
    return s


def defs():
    s = "<defs>"
    for p in PROJETOS:
        s += ('<linearGradient id="ic_%s" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="%s"/>'
              '<stop offset="1" stop-color="%s"/></linearGradient>' % ((p["nome"].replace("-", ""),) + p["icone"]))
    s += ('<radialGradient id="brilho_apollo"><stop offset="0" stop-color="#3987E5" stop-opacity=".28"/>'
          '<stop offset="1" stop-color="#3987E5" stop-opacity="0"/></radialGradient>'
          '<radialGradient id="brilho_talos"><stop offset="0" stop-color="#2EE6C6" stop-opacity=".10"/>'
          '<stop offset="1" stop-color="#2EE6C6" stop-opacity="0"/></radialGradient>'
          '<linearGradient id="titanio" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5A5B61"/>'
          '<stop offset=".5" stop-color="#2B2C31"/><stop offset="1" stop-color="#4A4B51"/></linearGradient>'
          '<filter id="sombra" x="-20%%" y="-10%%" width="140%%" height="125%%"><feDropShadow dx="0" dy="14" '
          'stdDeviation="12" flood-color="#000000" flood-opacity=".3"/></filter>'
          '<clipPath id="tela"><rect x="%d" y="%d" width="%d" height="%d" rx="40"/></clipPath></defs>' % (TX, TY, TW, TH))
    return s


def aparelho():
    s = (r(PX - 3, PY + 110, 4, 28, 2, "#3A3B40") + r(PX - 3, PY + 156, 4, 48, 2, "#3A3B40")
         + r(PX - 3, PY + 214, 4, 48, 2, "#3A3B40") + r(PX + PW - 1, PY + 170, 4, 76, 2, "#3A3B40")
         + '<g filter="url(#sombra)">' + r(PX, PY, PW, PH, 52, "url(#titanio)") + "</g>"
         + r(PX + 4, PY + 4, PW - 8, PH - 8, 48, "#000000"))
    trilho = '<g class="trilho">'
    for i, f in enumerate(TELAS + [TELAS[0]]):
        trilho += '<g class="slide" transform="translate(%d 0)">' % (i * TW) + f() + "</g>"
    trilho += "</g>"
    s += '<g clip-path="url(#tela)"><g transform="translate(%d %d)">' % (TX, TY) + trilho
    s += r(TW / 2 - 46, 12, 92, 28, 14, "#000000")                      # Dynamic Island
    s += r(TW / 2 - 50, TH - 12, 100, 5, 2.5, "#000000", ' fill-opacity=".35"')  # barra de início
    s += "</g></g>"
    return s


def painel(tema_nome):
    del TEXTOS[:]
    lc = LISTA[tema_nome]
    corpo = defs()
    corpo += "".join(item(p, i, lc) for i, p in enumerate(PROJETOS))
    corpo += aparelho()
    estilo = ".s{font-family:%s}.m{font-family:%s}" % (tema.SANS, tema.MONO) + css(len(PROJETOS))
    titulo = ("Projetos em destaque, com um iPhone mostrando o app de cada um: "
              + "; ".join("%s: %s" % (p["nome"], p["desc"]) for p in PROJETOS))
    return tema.svg(L, A, corpo, estilo, titulo)


def gerar():
    for t_nome, arquivo in (("escuro", "projetos-dark.svg"), ("claro", "projetos-light.svg")):
        conteudo = painel(t_nome)
        tema.validar(conteudo)
        tema.salvar(os.path.join("assets", arquivo), conteudo)


if __name__ == "__main__":
    gerar()
