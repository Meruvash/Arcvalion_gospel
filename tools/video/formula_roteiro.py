"""Fórmula de roteiro (docs/video/FORMULA_ROTEIRO.md), medida em "What If You Were a God Pretending to Be a Normal Student?" (IFNation).

  python3 formula_roteiro.py plano 60            esqueleto em segundos e palavras para um vídeo de 60 s
  python3 formula_roteiro.py medir roteiro.txt 60   mede a linguagem de um roteiro (um texto corrido) contra a referência
"""
import math, re, statistics as st, sys

# (posição no tempo, batida, o que tem de acontecer, entra no curto)
B = [(0.000, "CENA ZERO", "ação já acontecendo, com a injustiça à vista", 1),
     (0.037, "PREMISSA", "a situação impossível dita em uma frase", 1),
     (0.045, "ESCADA", "degraus que crescem; cada um com ganho e preço", 1),
     (0.194, "SOBE DE NÍVEL", "a escala muda de tamanho", 0),
     (0.357, "ADVERSÁRIO", "alguém começa a juntar as pistas", 1),
     (0.454, "RUPTURA", "o protagonista perde o controle", 1),
     (0.504, "CUSTO ÍNTIMO", "quem ele ama vê e se afasta", 0),
     (0.532, "SOLUÇÃO ERRADA", "ele conserta do jeito fácil e piora", 1),
     (0.691, "O INOCENTE PAGA", "a conta cai em outra pessoa", 1),
     (0.799, "ESCOLHA", "a saída segura existe, e ele recusa", 0),
     (0.877, "REVELAÇÃO", "a verdade dita na frente de todos", 1),
     (0.920, "GESTO PEQUENO", "o maior momento respondido por um gesto simples", 1),
     (0.940, "COLHEITA", "o que foi plantado volta com sentido trocado", 1),
     (0.996, "PERGUNTA", "o dilema devolvido a quem assiste", 1)]

def degraus(T): return max(3, round(3 + 2.3 * math.log(max(T, 60) / 60)))
def pares(T): return max(1, round(1 + 1.33 * math.log(max(T, 60) / 60)))
def pps(T): return 3.1 if T <= 120 else 2.6

def plano(T):
    b = [x for x in B if T > 120 or x[3]]
    # no curto, as batidas do fim precisam de tempo para uma frase: a pergunta ganha 6% e a colheita recua
    pos = [x[0] if T > 120 else {"PREMISSA": .05, "ESCADA": .10, "GESTO PEQUENO": .84, "REVELAÇÃO": .77, "COLHEITA": .88, "PERGUNTA": .94,
                                "O INOCENTE PAGA": .66}.get(x[1], x[0]) for x in b] + [1]
    print(f"T = {T:g} s | palavras = {round(pps(T)*T)} | degraus da escada = {degraus(T)} | pares plantar/colher = {pares(T)}\n")
    for x, a, z in zip(b, pos, pos[1:]): print(f"{a*T:7.1f} a {z*T:7.1f} s  {round((z-a)*T*pps(T)):4d} palavras  {x[1]:16s} {x[2]}")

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
