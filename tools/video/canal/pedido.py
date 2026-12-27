#!/usr/bin/env python3
"""Transforma a ficha de publicação no pedido que o programa do canal lê (docs/video/canal/ESTEIRA.md).
Uso: python3 tools/video/canal/pedido.py publicacao.json saida.json [--teste]
"video" e "capa" da ficha são caminhos no ramo entregas-videos, já enviados. Sem "quando", sai assim que processar.
--teste: sobe como privado e fica privado; dispensa a aprovação."""
import json
import subprocess
import sys
import urllib.request
from pathlib import Path

from checar_publicacao import checar

BASE = "https://raw.githubusercontent.com/meruvash/arcvalion_gospel/"


def tamanho(url):
    with urllib.request.urlopen(urllib.request.Request(url, method="HEAD"), timeout=60) as r:
        return int(r.headers["Content-Length"])


def montar(f, commit, tamanho=tamanho, teste=False):
    if not teste and (e := checar(f)):
        raise SystemExit("\n".join(e))
    v = BASE + commit + "/" + f["video"]
    p = {"tipo": "publicar", "titulo": f["titulo"], "descricao": f["descricao"], "etiquetas": f.get("etiquetas", []), "video_url": v, "bytes": tamanho(v),
         "para_criancas": f["para_criancas"], "conteudo_ia": f["conteudo_ia"]}
    if f.get("capa"):
        p["capa_url"] = BASE + commit + "/" + f["capa"]
        if tamanho(p["capa_url"]) > 50_000_000:
            raise SystemExit("capa acima de 50 MB")
    p.update({k: f[k] for k in ("legenda", "playlist", "comentario", "quando") if f.get(k)})
    p.update({"privacidade": "private"} if teste else {"aprovado_por_editor": True, "aprovacao": f["aprovacao"]})
    return p


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if x != "--teste"]
    if len(a) != 2:
        sys.exit(__doc__)
    commit = subprocess.run(["git", "ls-remote", "origin", "refs/heads/entregas-videos"], capture_output=True, text=True, check=True).stdout.split()[0]
    p = montar(json.loads(Path(a[0]).read_text(encoding="utf-8")), commit, teste="--teste" in sys.argv)
    Path(a[1]).write_text(json.dumps(p, ensure_ascii=False), encoding="utf-8")
    print(f"pronto: {a[1]} ({p['bytes'] / 1e6:.0f} MB). Falta pôr na pasta do Drive com nome pedido-....json")
