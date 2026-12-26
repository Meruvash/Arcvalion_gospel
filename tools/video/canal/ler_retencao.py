#!/usr/bin/env python3
"""Lê a planilha "Retencao YouTube" (CSV) e mostra onde as pessoas saem.
Uso: python3 ler_retencao.py planilha.csv [respostas.json]
respostas.json = {"ID_DO_VIDEO": segundo em que a resposta principal é dada}. Com ele, testa a previsão de
docs/video/pesquisa-retencao/TESTES.md: a queda é maior nos 10 s depois da resposta do que nos 10 s antes."""
import csv
import json
import sys
from math import comb


def curva(celula):
    return [float(x) for x in celula[2:].split(";")] if (celula or "").startswith("c:") else []


def ler(caminho):
    with open(caminho, encoding="utf-8-sig", newline="") as f:
        for l in csv.DictReader(f):
            yield {**l, "seg": float(l["segundos"] or 0), "ficou": curva(l["audienceWatchRatio"]),
                   "relativa": curva(l["relativeRetentionPerformance"]), "saiu": curva(l["stoppedWatching"])}


def em(c, dur, s):
    """Valor da curva no segundo s, ligando os pontos."""
    x = max(0.0, min(len(c) - 1.0, s / dur * len(c) - 1))
    i = int(x)
    return c[i] if i + 1 >= len(c) else c[i] + (c[i + 1] - c[i]) * (x - i)


def queda(c, dur, de, ate):
    return em(c, dur, de) - em(c, dur, ate)


def teste(v, resposta, janela=10):
    """(queda antes, queda depois), ou None se a janela não cabe no vídeo."""
    if not v["ficou"] or resposta - janela < 3 or resposta + janela > v["seg"] - 1:
        return None
    return queda(v["ficou"], v["seg"], resposta - janela, resposta), queda(v["ficou"], v["seg"], resposta, resposta + janela)


def main(args):
    if not args:
        sys.exit(__doc__)
    videos = list(ler(args[0]))
    for v in sorted(videos, key=lambda v: -float(v["views"] or 0)):
        if not v["ficou"]:
            print(f"{v['video']}  sem curva ({v['erro'] or 'poucas visualizações'})  {v['titulo'][:50]}")
            continue
        d, c = v["seg"], v["ficou"]
        pior = max(range(int(d) - 5), key=lambda s: queda(c, d, s, s + 5)) if d > 8 else 0
        print(f"{v['video']}  {v['views']:>7} vis.  3 s: {em(c, d, 3):.0%}  metade: {em(c, d, d / 2):.0%}  fim: {c[-2]:.0%}  "
              f"maior queda aos {pior} s  {v['titulo'][:50]}")
    if len(args) > 1:
        r = json.load(open(args[1], encoding="utf-8"))
        t = {v["video"]: x for v in videos if v["video"] in r and (x := teste(v, r[v["video"]]))}
        sim, n = sum(b > a for a, b in t.values()), len(t)
        acaso = sum(comb(n, k) for k in range(sim, n + 1)) / 2 ** n if n else 1
        print(f"\nPrevisão: a queda acelera depois da resposta em {sim} de {n} vídeos (só o acaso daria isso em {acaso:.0%} das vezes)")


if __name__ == "__main__":
    main(sys.argv[1:])
