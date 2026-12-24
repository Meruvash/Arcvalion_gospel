"""Fórmula de roteiro (docs/video/FORMULA_ROTEIRO.md), medida em 5 vídeos do canal IFNation que deram certo e conferida em 1 que foi mal.

  python3 formula_roteiro.py plano 60            esqueleto em segundos e palavras para um vídeo de 60 s
  python3 formula_roteiro.py medir roteiro.txt 60   mede a linguagem de um roteiro (um texto corrido) contra a referência
  python3 formula_roteiro.py conferir falas.json [curta]   compara posição e linguagem com a faixa (mínimo a máximo) dos 5 vídeos
"""
import json, math, re, statistics as st, sys

# (posição média nos 5 vídeos, posição no curto ou None se a batida não entra, batida, o que tem de acontecer)
# As posições do curto são escolha nossa: as batidas do fim precisam de tempo para uma frase.
B = [(0.000, .00, "CENA ZERO", "ação já acontecendo, com o poder ou a injustiça à vista"),
     (0.028, .05, "PREMISSA", "a situação impossível dita em uma frase"),
     (0.032, .10, "ESCADA 1", "vitórias pequenas, na casa e na escola"),
     (0.201, .24, "FICA MAIOR", "vitórias públicas: cidade, país, mundo"),
     (0.371, .37, "VIRADA", "o mesmo dom começa a cobrar"),
     (0.487, .47, "FERIDA", "alguém que ele ama se machuca ou se afasta"),
     (0.599, .57, "ERRO", "ele tenta resolver do jeito errado e se afasta mais"),
     (0.705, None, "FUNDO", "a relação quebra em uma frase curta"),
     (0.733, None, "CONVOCAÇÃO", "data e lugar marcados para o grande dia"),
     (0.768, .69, "PALCO", "o maior público da história assistindo"),
     (0.857, .79, "ESCOLHA", "ele larga a vitória pública por uma pessoa"),
     (0.910, .85, "GESTO PEQUENO", "um gesto de casa responde ao maior momento"),
     (0.937, .89, "COLHEITA", "uma linha por personagem; a cena zero volta mudada"),
     (0.996, .95, "PERGUNTA", "a premissa devolvida a quem assiste")]

def degraus(T): return max(3, round(3 + 3.6 * math.log(max(T, 60) / 60)))
def pares(T): return max(1, round(1 + 2 * math.log(max(T, 60) / 60)))
def pps(T): return 3.1 if T <= 120 else 2.6

def plano(T):
    b = [(x[0] if T > 120 else x[1], x[2], x[3]) for x in B if T > 120 or x[1] is not None]
    print(f"T = {T:g} s | palavras = {round(pps(T)*T)} | degraus da escada = {degraus(T)} | pares plantar/colher = {pares(T)}\n")
    for x, z in zip(b, [y[0] for y in b[1:]] + [1]): print(f"{x[0]*T:7.1f} a {z*T:7.1f} s  {round((z-x[0])*T*pps(T)):4d} palavras  {x[1]:14s} {x[2]}")

def medir(t, T=None):
    t = re.sub(r"\s+", " ", t.replace("Dr.", "Dr")); W = t.split(); F = [f for f in re.split(r"(?<=[.?!])[\"”]?\s+", t) if f.strip()]; n = [len(f.split()) for f in F]
    I = [("palavras por frase, média", st.mean(n), 6, 10), ("frases com até 10 palavras", sum(k <= 10 for k in n) / len(n), .65, 1), ("frases com mais de 20 palavras", sum(k > 20 for k in n) / len(n), 0, .05),
         ("frases que falam com você", sum(bool(re.search(r"\b(você|seu|sua|seus|suas|te|you|your)\b", f, re.I)) for f in F) / len(F), .25, 1),
         ("adjetivo forte e advérbio em -mente, por 100 palavras", 100 * len(re.findall(r"\b\w+mente\b|\b(?:incrível|chocante|terrível|impressionante|amazing|incredible|shocking)\b", t, re.I)) / len(W), 0, 1)]
    if T: I.append(("palavras por segundo", len(W) / T, 2.4, 3.4))
    print(f"{len(W)} palavras, {len(F)} frases"); ok = 0
    for a, v, lo, hi in I: r = lo <= v <= hi; ok += r; print(f"{'ok  ' if r else 'FORA'} {a}: {v:.2f} (faixa {lo:g} a {hi:g})")
    print(f"linguagem: {ok}/{len(I)}"); return ok

# mínimo e máximo medidos nos 5 vídeos (24/12/2026), sem folga
FAIXA = {"FICA MAIOR": (.180, .242), "VIRADA": (.311, .415), "FERIDA": (.427, .527), "ERRO": (.532, .735), "FUNDO": (.669, .747),
         "CONVOCAÇÃO": (.711, .765), "PALCO": (.743, .794), "ESCOLHA": (.814, .891), "GESTO": (.885, .923), "COLHEITA": (.926, .957)}
FALA = {"palavras por frase": (8.13, 8.87), "frases com até 10 palavras": (.682, .732), "frases com mais de 20": (.023, .044), "frases com você": (.338, .468)}

def conferir(F, curta=False):
    """F = lista de falas com 'texto', 'batida' e, se for o caso, 'so_instagram'. No curto uma frase vale 4% do texto: a folga é meia frase."""
    F = [f for f in F if f["batida"] != "ASSINATURA" and not (curta and f.get("so_instagram"))]; w = [len(f["texto"].split()) for f in F]; N = sum(w); fo = 4.25 / N; ini = {}; a = 0
    for f, k in zip(F, w): ini.setdefault(f["batida"], a / N); a += k
    print(f"{N} palavras, cerca de {N/3.9+.33*len(F):.0f} s sem a assinatura; folga de meia frase = {fo:.3f}"); ok = q = 0
    for b, (lo, hi) in FAIXA.items():
        v = ini.get(b); d = 9 if v is None else max(lo - v, v - hi, 0); r = "ok   " if d == 0 else "quase" if d <= fo else "FORA "; ok += d == 0; q += 0 < d <= fo
        print(f"{r} {b:11s} {'falta' if v is None else f'{v:.3f}'}  faixa {lo:.3f} a {hi:.3f}")
    t = " ".join(f["texto"] for f in F).replace("Dr.", "Dr"); S = [x for x in re.split(r"(?<=[.?!])\s+", t) if x.strip()]; n = [len(x.split()) for x in S]
    V = [st.mean(n), sum(k <= 10 for k in n) / len(n), sum(k > 20 for k in n) / len(n), sum(bool(re.search(r"\b(você|seu|sua|seus|suas|te)\b", x, re.I)) for x in S) / len(S)]; l = 0
    for (b, (lo, hi)), v, m in zip(FALA.items(), V, (.5, .5 / len(S) + .01, .5 / len(S) + .01, .5 / len(S) + .01)):
        r = lo - m <= v <= hi + m; l += r; print(f"{'ok   ' if r else 'FORA '} {b}: {v:.2f}  faixa {lo:g} a {hi:g}")
    fim = S[-1].endswith("?"); print(f"{'ok   ' if fim else 'FORA '} a última frase é a pergunta"); print(f"posições: {ok}/10 dentro, {q} a menos de meia frase | linguagem: {l}/4"); return ok, q, l

if __name__ == "__main__":
    if len(sys.argv) < 3: raise SystemExit(__doc__)
    if sys.argv[1] == "plano": plano(float(sys.argv[2]))
    elif sys.argv[1] == "conferir": conferir(json.load(open(sys.argv[2], encoding="utf-8")), "curta" in sys.argv)
    else: medir(open(sys.argv[2], encoding="utf-8").read(), float(sys.argv[3]) if len(sys.argv) > 3 else None)
