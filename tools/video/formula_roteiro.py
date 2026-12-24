"""Fórmula de roteiro (docs/video/FORMULA_ROTEIRO.md), medida em 5 vídeos do canal IFNation que deram certo e conferida em 1 que foi mal.

  python3 formula_roteiro.py plano 60            esqueleto em segundos e palavras para um vídeo de 60 s
  python3 formula_roteiro.py medir roteiro.txt 60   mede a linguagem de um roteiro (um texto corrido) contra a referência
"""
import math, re, statistics as st, sys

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

if __name__ == "__main__":
    if len(sys.argv) < 3: raise SystemExit(__doc__)
    if sys.argv[1] == "plano": plano(float(sys.argv[2]))
    else: medir(open(sys.argv[2], encoding="utf-8").read(), float(sys.argv[3]) if len(sys.argv) > 3 else None)
