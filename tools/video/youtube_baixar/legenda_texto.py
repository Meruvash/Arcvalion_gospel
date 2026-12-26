#!/usr/bin/env python3
"""Transforma a legenda baixada por legendas.mjs em texto, com o tempo a cada N segundos.
Uso: python3 legenda_texto.py ARQUIVO.xml [--passo 30]"""
import argparse
import html
import re


def texto(xml, passo=30):
    saida, ultimo = [], None
    for m in re.finditer(r"<(p|text)\b([^>]*)>(.*?)</\1>", xml, re.S):
        t = re.search(r'\b(t|start)="([\d.]+)"', m[2])
        fala = " ".join(html.unescape(html.unescape(re.sub(r"<[^>]+>", "", m[3]))).split())
        if not fala or not t:
            continue
        s = float(t[2]) / (1000 if t[1] == "t" else 1)
        if passo and (ultimo is None or s - ultimo >= passo):
            saida.append(f"[{int(s // 60)}:{int(s % 60):02d}]")
            ultimo = s
        saida.append(fala)
    return " ".join(saida)


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument("arquivo")
    a.add_argument("--passo", type=float, default=30)
    a = a.parse_args()
    print(texto(open(a.arquivo, encoding="utf-8").read(), a.passo))
