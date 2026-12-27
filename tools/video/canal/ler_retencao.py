#!/usr/bin/env python3
"""Mostra em que segundo as pessoas saem de cada vídeo e que frase estava sendo dita.
Uso: python3 ler_retencao.py dados.json [respostas.json] [--video ID]
dados.json vem da pasta "YouTube do canal" no Drive (gravado por canal_youtube.gs). Aceita também a cópia em base64.
respostas.json = {"ID_DO_VIDEO": segundo em que a resposta principal é dada}. Com ele, testa a previsão de
docs/video/pesquisa-retencao/TESTES.md: a queda é maior nos 10 s depois da resposta do que nos 10 s antes."""
import base64
import json
import re
import sys
from math import comb
from statistics import median

FONTES = {"SHORTS": "feed de Shorts", "YT_SEARCH": "busca", "SUBSCRIBER": "inscritos e início", "RELATED_VIDEO": "sugeridos", "EXT_URL": "fora do YouTube",
          "YT_CHANNEL": "página do canal", "NO_LINK_OTHER": "direto", "NOTIFICATION": "notificação", "YT_OTHER_PAGE": "outras páginas", "PLAYLIST": "playlist"}


def abrir(caminho):
    t = open(caminho, encoding="utf-8").read().strip()
    if t.startswith('{"') and '"videos"' not in t[:200000] and '"content"' in t[:2000]:
        t = json.loads(t)["content"]
    return json.loads(t if t.startswith("{") else base64.b64decode(t).decode("utf-8"))


def coluna(tabela, nome):
    t = tabela or {}
    if nome not in t.get("colunas", []):
        return []
    k = t["colunas"].index(nome)
    return [l[k] for l in t["linhas"]]


def falas(srt):
    """[(início, fim, texto)] de uma legenda SRT."""
    s = lambda x: sum(float(p) * m for p, m in zip(x.replace(",", ".").split(":"), (3600, 60, 1)))
    if not isinstance(srt, str):
        return []
    r = re.findall(r"([\d:]+[,.]\d+) --> ([\d:]+[,.]\d+)[^\n]*\n(.*?)(?=\n\s*\n|\Z)", srt.replace("\r", ""), re.S)
    return [(s(a), s(b), " ".join(re.sub(r"<[^>]+>", "", t).split())) for a, b, t in r]


def frase(fs, de, ate):
    return " ".join(t for a, b, t in fs if a < ate and b > de)


def ler(dados):
    for i, v in dados["videos"].items():
        r = {c: (coluna(v["resumo"], c) or [0])[0] for c in ("views", "engagedViews", "averageViewDuration", "averageViewPercentage", "subscribersGained")}
        yield {**v, **r, "id": i, "seg": float(v["segundos"]), "ficou": coluna(v["curva"], "audienceWatchRatio"),
               "relativa": coluna(v["curva"], "relativeRetentionPerformance"), "saiu": coluna(v["curva"], "stoppedWatching"), "falas": falas(v.get("legenda"))}


def em(c, dur, s):
    """Valor da curva no segundo s, ligando os pontos."""
    x = max(0.0, min(len(c) - 1.0, s / dur * len(c) - 1))
    i = int(x)
    return c[i] if i + 1 >= len(c) else c[i] + (c[i + 1] - c[i]) * (x - i)


def queda(c, dur, de, ate):
    return em(c, dur, de) - em(c, dur, ate)


def piores(v, n=3, janela=2, pular=3):
    """Os n trechos (de, até, pontos perdidos) em que mais gente saiu, depois do gancho e sem o finalzinho."""
    d, c = v["seg"], v["ficou"]
    t = sorted(((queda(c, d, s, s + janela), s) for s in range(pular, int(d * .97) - janela + 1)), reverse=True)
    ok = []
    for q, s in t:
        if q > 0 and all(abs(s - o[0]) >= janela for o in ok):
            ok.append((s, s + janela, q))
        if len(ok) == n:
            break
    return ok


def teste(v, resposta, janela=10):
    """(queda antes, queda depois), ou None se a janela não cabe no vídeo."""
    if not v["ficou"] or resposta - janela < 3 or resposta + janela > v["seg"] - 1:
        return None
    return queda(v["ficou"], v["seg"], resposta - janela, resposta), queda(v["ficou"], v["seg"], resposta, resposta + janela)


def relatorio(dados, respostas=None, so=None):
    videos = list(ler(dados))
    com = [v for v in videos if v["ficou"]]
    meio3 = median([em(v["ficou"], v["seg"], 3) for v in com]) if com else 0
    s = [f"{len(com)} de {len(videos)} vídeos com curva. No canal, a mediana aos 3 s é {meio3:.0%}."]
    for v in sorted(videos, key=lambda v: -v["views"]):
        if so and v["id"] != so:
            continue
        s.append(f"\n## {v['titulo']}  ({v['id']}, {v['seg']:.0f} s, {v['publicado']})")
        passou = f" | {v['engagedViews'] / v['views']:.0%} passaram do 1º quadro" if v["views"] else ""
        s.append(f"{v['views']:.0f} visualizações{passou} | média {v['averageViewPercentage']:.0f}% | {v['subscribersGained']:.0f} inscritos novos")
        fontes = sorted(zip(coluna(v.get("trafego"), "insightTrafficSourceType"), coluna(v.get("trafego"), "views")), key=lambda x: -x[1])[:3]
        if fontes:
            s.append("de onde vieram: " + ", ".join(f"{FONTES.get(f, f)} {n:.0f}" for f, n in fontes))
        if not v["ficou"]:
            s.append("sem curva: " + ((v["curva"] or {}).get("erro") or "o YouTube ainda não tem dados suficientes"))
            continue
        c, d = v["ficou"], v["seg"]
        g = em(c, d, 3)
        s.append(f"GANCHO: 1 s {em(c, d, 1):.0%} | 3 s {g:.0%} ({(g - meio3) * 100:+.0f} pontos contra a mediana do canal) | \"{frase(v['falas'], 0, 3)}\"")
        s.append(f"metade {em(c, d, d / 2):.0%} | fim {em(c, d, d * .97):.0%}" + (f" | contra vídeos do mesmo tamanho: {sum(v['relativa']) / len(v['relativa']):.2f} (0,50 é o meio)" if v["relativa"] else ""))
        for a, b, q in piores(v):
            s.append(f"SAÍRAM de {a} a {b} s: {q * 100:.1f} pontos | \"{frase(v['falas'], a, b)}\"")
    if respostas:
        t = {v["id"]: x for v in videos if v["id"] in respostas and (x := teste(v, respostas[v["id"]]))}
        sim, n = sum(b > a for a, b in t.values()), len(t)
        acaso = sum(comb(n, k) for k in range(sim, n + 1)) / 2 ** n if n else 1
        s.append(f"\nPrevisão: a queda acelera depois da resposta em {sim} de {n} vídeos (só o acaso daria isso em {acaso:.0%} das vezes)")
    return "\n".join(s)


def main(args):
    so = args.pop(args.index("--video") + 1) if "--video" in args else None
    args = [a for a in args if a != "--video"]
    if not args:
        sys.exit(__doc__)
    print(relatorio(abrir(args[0]), json.load(open(args[1], encoding="utf-8")) if len(args) > 1 else None, so))


if __name__ == "__main__":
    main(sys.argv[1:])
