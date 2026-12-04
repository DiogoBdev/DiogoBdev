"""Paleta, fontes e helpers compartilhados pelos scripts que desenham os SVGs do perfil."""
import os
import re
import xml.etree.ElementTree as ET

SANS = '-apple-system, "SF Pro Text", "Segoe UI", Helvetica, Arial, sans-serif'
MONO = 'ui-monospace, "SF Mono", Menlo, Consolas, monospace'

PALETA = {
    "escuro": {
        "fundo": "#0D1117", "janela": "#1E1F24", "barra": "#2A2B31", "texto": "#E6E6EA",
        "texto2": "#9A9AA6", "borda": "#3A3B42", "violeta": "#A78BFA", "ciano": "#22D3EE",
        "verde": "#34D399",
    },
    "claro": {
        "fundo": "#FFFFFF", "janela": "#FFFFFF", "barra": "#ECECEF", "texto": "#1F2328",
        "texto2": "#5B5F66", "borda": "#D0D3D9", "violeta": "#7C3AED", "ciano": "#0E7490",
        "verde": "#047857",
    },
}

LIMITE_BYTES = 150000


def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            .replace('"', "&quot;"))


def svg(largura, altura, corpo, estilo="", titulo=""):
    partes = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" role="img">'
        % (largura, altura, largura, altura)
    ]
    if titulo:
        partes.append("<title>%s</title>" % esc(titulo))
    if estilo:
        partes.append("<style>%s</style>" % estilo)
    partes.append(corpo)
    partes.append("</svg>")
    return "".join(partes)


def largura_texto(s, tamanho, mono):
    return (0.6 if mono else 0.55) * tamanho * len(s)


def salvar(caminho, conteudo):
    pasta = os.path.dirname(caminho)
    if pasta:
        os.makedirs(pasta, exist_ok=True)
    with open(caminho, "w", encoding="utf-8") as f:
        f.write(conteudo)


def validar(conteudo):
    if len(conteudo.encode("utf-8")) >= LIMITE_BYTES:
        raise ValueError("SVG grande demais")
    if "<script" in conteudo or "foreignObject" in conteudo:
        raise ValueError("SVG com script ou foreignObject")
    sem_ns = conteudo.replace('xmlns="http://www.w3.org/2000/svg"', "")
    if re.search(r"https?://", sem_ns):
        raise ValueError("SVG com referência externa")
    try:
        ET.fromstring(conteudo)
    except ET.ParseError as e:
        raise ValueError("SVG inválido: %s" % e)
