#!/usr/bin/env python3
"""Lê a retenção do canal e publica pelo Windsor.ai. A chave fica no ambiente (o proxy a coloca); não há segredo aqui.
Uso:
  python3 windsor.py puxar PASTA [--dias 29]     números e curvas de cada vídeo com 60 ou mais visualizações -> PASTA/dados.json
  python3 windsor.py relatorio PASTA             onde as pessoas saem e o que estava sendo dito
  python3 windsor.py publicar pedido.json        pedido montado por pedido.py; confere, sobe como privado, põe a capa e só então abre ou agenda
A fala vem de tools/video/youtube_baixar/legendas.mjs PASTA ID... (PASTA/legendas/ID.xml).
PASTA fica no rascunho, nunca no repositório, que é público."""
import html
import json
import re
import sys
import time
import urllib.request
from datetime import date, timedelta
from pathlib import Path

URL = "https://mcp.windsor.ai/"
CANAL = "UCJU6rSCTq3I5yg-5apgyhDQ"
_s = {}


def rpc(metodo, params, ident=1):
    h = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream", "User-Agent": "mcp-client/1.0", "MCP-Protocol-Version": "2025-06-18"}
    if _s.get("id"):
        h["Mcp-Session-Id"] = _s["id"]
    corpo = {"jsonrpc": "2.0", "method": metodo, "params": params, **({"id": ident} if ident else {})}
    with urllib.request.urlopen(urllib.request.Request(URL, json.dumps(corpo).encode(), h), timeout=560) as r:
        t = r.read().decode()
        _s["id"] = r.headers.get("Mcp-Session-Id") or _s.get("id")
    linhas = [x[5:] for x in t.splitlines() if x.startswith("data:")]
    t = linhas[-1] if linhas else t
    return json.loads(t) if t.strip() else None


def tool(nome, args):
    if "pronto" not in _s:
        rpc("initialize", {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "client", "version": "1"}})
        rpc("notifications/initialized", {}, None)
        _s["pronto"] = True
    r = rpc("tools/call", {"name": nome, "arguments": args}, 2)
    if "result" not in r:
        raise RuntimeError(str(r)[:400])
    t = "\n".join(c.get("text", "") for c in r["result"]["content"])
    if r["result"].get("isError") or t.startswith("Error"):
        raise RuntimeError(re.sub(r"https?://\S+", "", t)[:400])
    return t


def conta():
    c = [x for x in json.loads(tool("get_connectors", {})) if x["id"] == "youtube"]
    if not c:
        raise RuntimeError("o YouTube não está ligado no Windsor")
    return c[0]["accounts"][0]["id"]


def dados(campos, de, ate, filtros=None, espera=60):
    a = dict(connector="youtube", accounts=[conta()], fields=campos, date_from=de, date_to=ate, **({"filters": filtros} if filtros else {}))
    fim = time.time() + espera
    while time.time() < fim:
        d = json.loads(tool("get_data", a))
        if d.get("status") != "pending":
            return d.get("data") or []
        time.sleep(3)
    return []


def puxar(pasta, dias=29):
    ate, de = date.today().isoformat(), (date.today() - timedelta(days=dias)).isoformat()
    vs = dados(["video", "video_title", "published_at", "video_length", "views", "engaged_views", "average_view_percentage", "average_view_duration", "subscribers_gained"], de, ate)
    for v in vs:
        if (v["views"] or 0) >= 60:  # pedir só estes campos: "stopped_watching" faz a resposta voltar vazia em vídeo pequeno
            c = dados(["video", "elapsed_video_time_ratio", "audience_watch_ratio", "relative_retention_performance"], de, ate, [["video", "eq", v["video"]]])
            v["curva"] = [[x["audience_watch_ratio"], x["relative_retention_performance"]] for x in sorted(c, key=lambda x: x["elapsed_video_time_ratio"])]
    p = Path(pasta)
    p.mkdir(parents=True, exist_ok=True)
    (p / "dados.json").write_text(json.dumps({"lido_em": ate, "videos": vs}, ensure_ascii=False), encoding="utf-8")
    return vs


def palavras(xml):
    o = []
    for m in re.finditer(r"<p\b([^>]*)>(.*?)</p>", xml, re.S):
        a = re.search(r'\bt="(\d+)"', m[1])
        if a:
            for q, w in re.findall(r"<s\b([^>]*)>(.*?)</s>", m[2], re.S) or [("", re.sub("<[^>]+>", "", m[2]))]:
                k = re.search(r'\bt="(\d+)"', q)
                if w.strip():
                    o.append(((int(a[1]) + int(k[1] if k else 0)) / 1000, html.unescape(html.unescape(w)).strip()))
    return o


def em(c, dur, s):
    x = max(0, min(len(c) - 1, s / dur * len(c) - 1))
    i = int(x)
    return c[i] if i + 1 >= len(c) else c[i] + (c[i + 1] - c[i]) * (x - i)


def segundos(t):
    n = 0
    for x in str(t).split(":"):
        n = n * 60 + float(x)
    return n


def quedas(c, dur, n=4, janela=3):
    """Maiores quedas, em pontos de cada 100 que começaram: [(de, até, pontos)]."""
    r = []
    for q, s in sorted((((em(c, dur, s) - em(c, dur, s + janela)) / c[0] * 100, s) for s in range(int(dur * .97) - janela)), reverse=True):
        if all(abs(s - x[0]) >= janela for x in r):
            r.append((s, s + janela, q))
        if len(r) == n:
            break
    return r


def relatorio(pasta):
    p, s = Path(pasta), []
    for v in sorted(json.loads((p / "dados.json").read_text(encoding="utf-8"))["videos"], key=lambda v: -(v["views"] or 0)):
        if not v.get("curva"):
            continue
        c, d, x = [a for a, _ in v["curva"]], segundos(v["video_length"]), p / "legendas" / f"{v['video']}.xml"
        f = palavras(x.read_text(encoding="utf-8")) if x.exists() else []
        s.append(f"\n## {v['video_title']} ({v['video']}, {d:.0f} s) {v['views']:.0f} vis., {v['engaged_views'] / v['views']:.0%} passaram do 1º quadro, média {v['average_view_percentage']:.0f}%, "
                 f"contra vídeos do mesmo tamanho {sum(b for _, b in v['curva']) / len(c):.2f} (0,50 é o meio)")
        s.append("restam: " + ", ".join(f"{t} s {em(c, d, t) / c[0]:.0%}" for t in (3, 5, 10, 20, 30, 40, 50) if t < d))
        s += [f"  -{q:.0f} de {a} a {b} s: {' '.join(w for t, w in f if a - 1 <= t < b)}" for a, b, q in quedas(c, d)]
    return "\n".join(s)


def agir(acao, params):
    return tool("execute_action", {"connector": "youtube", "action": acao, "account": conta(), "params": params})


def publicar(p, agir=agir, canal=None):
    """O pedido vem de pedido.py, que já conferiu a ficha e a aprovação."""
    teste = p.get("privacidade") == "private"
    if not teste and (p.get("aprovado_por_editor") is not True or not p.get("aprovacao") or not p.get("capa_url")):
        raise SystemExit("falta a aprovação do editor ou a capa")
    if p["bytes"] > 100_000_000:
        raise SystemExit("o Windsor aceita vídeo de até 100 MB")
    if canal is None:
        canal = dados(["channel_id"], (date.today() - timedelta(days=7)).isoformat(), date.today().isoformat())[0]["channel_id"]
    if canal != CANAL:
        raise SystemExit("o canal ligado no Windsor não é o do Dr. Pelicioni")
    r = agir("upload_video", {"video_url": p["video_url"], "title": p["titulo"], "description": p["descricao"], "tags": p.get("etiquetas") or [],
                              "made_for_kids": p["para_criancas"], "privacy_status": "private"})
    v = re.search(r'"video_id":\s*"([\w-]{11})"', r)
    if not v:
        raise SystemExit("envio sem número do vídeo; conferir no canal antes de repetir: " + r[:300])
    v = v[1]
    print("subiu como privado:", v, flush=True)
    if p.get("capa_url"):
        agir("update_video_thumbnail", {"video_id": v, "image_url": p["capa_url"]})  # se falhar, para aqui: o vídeo continua privado
    if not teste:
        agir("update_video_details", {"video_id": v, "privacy_status": "private", "publish_at": p["quando"]} if p.get("quando") else {"video_id": v, "privacy_status": "public"})
    if p.get("conteudo_ia"):
        print("AVISAR O EDITOR: marcar 'conteúdo alterado' no app do Studio; o Windsor não tem esse campo")
    return v


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) < 2 or a[0] not in ("puxar", "relatorio", "publicar"):
        sys.exit(__doc__)
    if a[0] == "puxar":
        print(len(puxar(a[1], int(a[a.index("--dias") + 1]) if "--dias" in a else 29)), "vídeos")
    elif a[0] == "relatorio":
        print(relatorio(a[1]))
    else:
        print(publicar(json.loads(Path(a[1]).read_text(encoding="utf-8"))))
