"""Desenha o gráfico de contribuições (calendário dos últimos 12 meses) a partir de
data/contribuicoes.json. Gera assets/contrib-dark.svg e contrib-light.svg.
Mostra o total e o dia da semana mais ativo; sem sequências, de propósito."""
import datetime
import json
import os
import tema

DIAS_SEMANA = ["domingo", "segunda", "terça", "quarta", "quinta", "sexta", "sábado"]
MESES = ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"]
ARQUIVO = os.path.join("data", "contribuicoes.json")
L = 860
CEL, PASSO = 11, 14.5
X0, Y0 = 56, 92


def _data(s):
    return datetime.date(*map(int, s.split("-")))


def _linha(d):
    """Linha no calendário: 0 = domingo."""
    return (d.weekday() + 1) % 7


def resumo(dias):
    total = sum(d["total"] for d in dias)
    if total == 0:
        return {"total": 0, "dia_mais_ativo": None}
    por_dia = [0] * 7
    for d in dias:
        por_dia[_linha(_data(d["data"]))] += d["total"]
    return {"total": total, "dia_mais_ativo": DIAS_SEMANA[por_dia.index(max(por_dia))]}


def _cores(t, c):
    vazio = "#2C2D35" if t == "escuro" else "#EBEDF0"
    return [vazio] + [c["violeta"]] * 4


def desenhar(dias, tema_nome):
    c = tema.PALETA[tema_nome]
    r = resumo(dias)
    maximo = max([d["total"] for d in dias] or [0])
    cores = _cores(tema_nome, c)
    opac = [1, .3, .5, .75, 1]

    def nivel(n):
        if n == 0 or maximo == 0:
            return 0
        return min(4, 1 + int(4 * (n - 1) / float(maximo)))

    corpo = ""
    meses = ""
    if dias:
        inicio = _data(dias[0]["data"])
        desloc = _linha(inicio)
        ultima_col = -9
        for i, d in enumerate(dias):
            data = _data(d["data"])
            col = (i + desloc) // 7
            lin = (i + desloc) % 7
            x, y = X0 + col * PASSO, Y0 + lin * PASSO
            nv = nivel(d["total"])
            corpo += ('<rect class="cel" x="%.1f" y="%.1f" width="%d" height="%d" rx="2.5" fill="%s" opacity="%s" '
                      'style="animation-delay:%.2fs"><title>%s: %d</title></rect>'
                      % (x, y, CEL, CEL, cores[nv], opac[nv], col * 0.018, d["data"], d["total"]))
            if (data.day == 1 or (i == 0 and data.day <= 21)) and col - ultima_col >= 3:
                meses += '<text x="%.1f" y="%d" class="s t2" font-size="10.5">%s</text>' % (
                    X0 + col * PASSO, Y0 - 9, MESES[data.month - 1])
                ultima_col = col
    for lin, nome in ((1, "seg"), (3, "qua"), (5, "sex")):
        corpo += '<text x="%d" y="%.1f" class="s t2" font-size="10" text-anchor="end">%s</text>' % (X0 - 8, Y0 + lin * PASSO + 9, nome)

    altura = Y0 + 7 * PASSO + 46
    total_txt = "%d contribuições nos últimos 12 meses" % r["total"]
    dia_txt = ("dia mais ativo: " + r["dia_mais_ativo"]) if r["dia_mais_ativo"] else "sem atividade ainda"

    topo = (
        '<rect x="1" y="1" width="%d" height="%d" rx="14" fill="%s" stroke="%s"/>' % (L - 2, altura - 2, c["janela"], c["borda"])
        + '<text x="24" y="38" class="s tx" font-size="16" font-weight="700">Atividade no GitHub</text>'
        + '<text x="24" y="58" class="s t2" font-size="12">%s</text>' % tema.esc(total_txt + " · " + dia_txt)
        + '<text x="%d" y="38" class="s vi" font-size="22" font-weight="800" text-anchor="end">%d</text>' % (L - 24, r["total"])
        + '<text x="%d" y="58" class="s t2" font-size="11" text-anchor="end">contribuições</text>' % (L - 24)
    )
    ly = Y0 + 7 * PASSO + 20
    legenda = '<text x="%d" y="%d" class="s t2" font-size="10.5" text-anchor="end">menos</text>' % (L - 120, ly + 9)
    for k in range(5):
        legenda += '<rect x="%d" y="%d" width="%d" height="%d" rx="2.5" fill="%s" opacity="%s"/>' % (L - 112 + k * 14.5, ly, CEL, CEL, cores[k], opac[k])
    legenda += '<text x="%d" y="%d" class="s t2" font-size="10.5">mais</text>' % (L - 36 - 0, ly + 9)
    atualizado = ""
    if dias:
        u = _data(dias[-1]["data"])
        atualizado = '<text x="24" y="%d" class="s t2" font-size="10.5">atualizado todo dia · %02d/%02d/%d</text>' % (ly + 9, u.day, u.month, u.year)

    estilo = (".s{font-family:%s}.tx{fill:%s}.t2{fill:%s}.vi{fill:%s}" % (tema.SANS, c["texto"], c["texto2"], c["violeta"])
              + ".cel{animation:entra .5s ease-out backwards}@keyframes entra{from{opacity:0}}"
              + "@media (prefers-reduced-motion:reduce){.cel{animation:none}}")
    return tema.svg(L, int(altura), topo + meses + corpo + legenda + atualizado, estilo,
                    "Gráfico de contribuições no GitHub nos últimos 12 meses: " + total_txt + ", " + dia_txt)


def main():
    with open(ARQUIVO, encoding="utf-8") as f:
        dias = json.load(f)["dias"]
    for t, nome in (("escuro", "contrib-dark.svg"), ("claro", "contrib-light.svg")):
        conteudo = desenhar(dias, t)
        tema.validar(conteudo)
        tema.salvar(os.path.join("assets", nome), conteudo)


if __name__ == "__main__":
    main()
