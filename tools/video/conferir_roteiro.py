"""Confere roteiro curto com história (.claude/skills/roteiro/SKILL.md).
Uso: python3 tools/video/conferir_roteiro.py roteiro.json
roteiro.json = {"pergunta": "Assina aqui?", "fim": 33, "resposta": 31, "falas": [{"t": 0, "quem": "golpista", "fala": "...", "problema": true, "lei": false}]}
t em segundos. problema = algo piora ou muda ali. resposta = segundo em que a última pergunta se resolve."""
import json, re, sys

pal = lambda s: len(re.findall(r"[\wÀ-ÿ]+", s))
nz = lambda s: re.sub(r"[^\wÀ-ÿ ]", "", s.lower()).strip()

def conferir(r):
    F = [f for f in r["falas"] if f.get("fala")]; o = []; item = lambda n, ok, d: o.append((n, bool(ok), d))
    item("duração de 25 a 40 s", 25 <= r["fim"] <= 40, f"{r['fim']} s")
    n = pal(re.split(r"(?<=[.?!])\s", F[0]["fala"])[0]); item("1ª frase com até 8 palavras", n <= 8, n)
    s = next((f["t"] for f in F if f["quem"] != F[0]["quem"]), 99); item("2ª pessoa fala até 3 s", s <= 3, f"{s} s")
    t = sum(pal(f["fala"]) for f in F); k = sum(pal(f["fala"]) for f in F if f["quem"] == "narrador"); item("narrador com até um terço", k <= t / 3, f"{k} de {t} palavras")
    q = [f for f in F if nz(r["pergunta"]) in nz(f["fala"])]; item("pergunta repetida 3 vezes ou mais", len(q) >= 3, len(q)); item("na última vez, outra pessoa pergunta", len(q) >= 3 and q[-1]["quem"] != q[0]["quem"], q[-1]["quem"] if q else "-")
    P = [0] + [f["t"] for f in r["falas"] if f.get("problema")] + [r["resposta"]]; v = max(b - a for a, b in zip(P, P[1:])); item("nenhum trecho de mais de 6 s sem problema novo", v <= 6, f"maior: {v:g} s")
    L = [pal(f["fala"]) for f in F if f.get("lei")]; item("fala da lei com até 12 palavras", L and max(L) <= 12, L)
    item("acaba até 3 s depois da resposta", 0 <= r["fim"] - r["resposta"] <= 3, f"{r['fim'] - r['resposta']:g} s")
    item("a última fala não é do narrador nem do advogado", F[-1]["quem"] not in ("narrador", "editor"), F[-1]["quem"])
    v = max((pal(f["fala"]) / (b["t"] - f["t"]) if b["t"] > f["t"] else 99) for f, b in zip(F, F[1:] + [{"t": r["fim"]}])); item("dá para falar no tempo (até 4 palavras por segundo)", v <= 4, f"{v:.1f}")
    return o

if __name__ == "__main__":
    if len(sys.argv) < 2: raise SystemExit(__doc__)
    o = conferir(json.load(open(sys.argv[1], encoding="utf-8")))
    for n, ok, d in o: print(("ok      " if ok else "REPROVA ") + f"{n}: {d}")
    b = sum(k for _, k, _ in o); print(f"{b} de {len(o)}"); raise SystemExit(b < len(o))
