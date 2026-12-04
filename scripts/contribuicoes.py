"""Busca as contribuições dos últimos 12 meses pela API GraphQL do GitHub e grava
data/contribuicoes.json. Se a API falhar ou vier vazia, não grava nada (o gráfico
antigo continua valendo) e sai com código 1."""
import datetime
import json
import os
import sys
import urllib.request

USUARIO = "DiogoBdev"
ARQUIVO = os.path.join("data", "contribuicoes.json")
CONSULTA = """query($login: String!) { user(login: $login) { contributionsCollection {
  contributionCalendar { weeks { contributionDays { date contributionCount } } } } } }"""


def buscar(usuario, token):
    corpo = json.dumps({"query": CONSULTA, "variables": {"login": usuario}}).encode("utf-8")
    req = urllib.request.Request(
        "https://api.github.com/graphql", data=corpo,
        headers={"Authorization": "bearer " + token, "Content-Type": "application/json",
                 "User-Agent": "perfil-grafico"})
    with urllib.request.urlopen(req, timeout=30) as r:
        resposta = json.loads(r.read().decode("utf-8"))
    if resposta.get("errors"):
        raise RuntimeError(resposta["errors"])
    semanas = resposta["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    dias = [{"data": d["date"], "total": d["contributionCount"]} for s in semanas for d in s["contributionDays"]]
    return sorted(dias, key=lambda d: d["data"])


def main():
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if not token:
        print("sem GITHUB_TOKEN", file=sys.stderr)
        return 1
    try:
        dias = buscar(USUARIO, token)
    except Exception as e:  # rede, API ou formato: mantém o arquivo antigo
        print("falha ao buscar contribuições: %s" % e, file=sys.stderr)
        return 1
    if not dias:
        print("API devolveu zero dias; nada gravado", file=sys.stderr)
        return 1
    pasta = os.path.dirname(ARQUIVO)
    if pasta:
        os.makedirs(pasta, exist_ok=True)
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump({"usuario": USUARIO, "atualizado": datetime.date.today().isoformat(), "dias": dias},
                  f, ensure_ascii=False, indent=1)
    print("%d contribuições gravadas" % sum(d["total"] for d in dias))
    return 0


if __name__ == "__main__":
    sys.exit(main())
