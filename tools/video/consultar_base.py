#!/usr/bin/env python3
"""Confere se o roteiro consultou docs/video/BASE.md (seção 14).
Uso: python3 tools/video/consultar_base.py roteiro.json"""
import json, re, sys
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / "docs/video/BASE.md"


def regras(texto=None):
    """Lê as regras da própria base, para o documento e a trava nunca divergirem."""
    texto = BASE.read_text(encoding="utf-8") if texto is None else texto
    return dict(re.findall(r"^\| (R\d+) \| ([^|]+?) \|", texto, re.M))


def norm(s):
    return re.sub(r"\s+", " ", s or "").strip().lower()


def conferir(roteiro, lista=None):
    lista = regras() if lista is None else lista
    falas = roteiro.get("falas", [])
    # cada fala e cada imagem em separado: a prova é um trecho de uma delas
    trechos = [norm(f.get(k)) for f in falas for k in ("fala", "imagem")]
    consulta, erros, avisos = roteiro.get("consulta", {}), [], []
    if not falas:
        erros.append("roteiro sem falas")
    for cod, regra in lista.items():
        r = consulta.get(cod) or {}
        prova = norm(r.get("prova"))
        if not prova:
            erros.append(f"{cod} sem prova: {regra}")
        elif not any(prova in t for t in trechos):
            erros.append(f"{cod}: a prova não está no roteiro: {r['prova']!r}")
        if r.get("em_parte"):
            avisos.append(f"{cod} em parte: {r['em_parte']}")
    for cod in set(consulta) - set(lista):
        erros.append(f"{cod} não existe na base")
    for i, f in enumerate(falas, 1):
        if not norm(f.get("origem")):
            erros.append(f"fala {i} sem origem: {f.get('fala')!r}")
    return erros, avisos


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    erros, avisos = conferir(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")))
    for a in avisos:
        print("DIZER AO EDITOR:", a)
    for e in erros:
        print("FALTA:", e)
    if erros:
        sys.exit(1)
    print("OK: as regras da base foram consultadas (isto não diz se o roteiro é bom)")


if __name__ == "__main__":
    main()
