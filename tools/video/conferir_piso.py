"""Mede o piso do Zelva, da Jenny e do IFNation (docs/video/PADRAO_PISO.md): o que os três têm sempre e nós não tínhamos.
Uso:
  python3 tools/video/conferir_piso.py roteiro.json              (texto)
  python3 tools/video/conferir_piso.py roteiro.json video.mp4    (texto e imagem; pede ffmpeg, numpy e opencv)
roteiro.json: {"fim": 64, "falas": [{"t": 0, "fala": "...", "tipo": "acontece", "cor": "laranja"}]}
tipo (dado por quem lê): acontece, situacao, explica, pergunta (a quem assiste) ou convite.
Passar aqui não prevê visualizações: só tira do caminho o que nenhum dos três faz."""
import json, re, subprocess, sys

TIPOS = {"acontece", "situacao", "explica", "pergunta", "convite"}
LEI = r"(?i)\b(lei|contrato|cl[áa]usula|jur[íi]dic\w*|usucapi[ãa]o|matr[íi]cula|artigo|c[óo]digo|prescri\w*|penhora\w*|procura[çc][ãa]o|recupera[çc][ãa]o judicial)\b"
pal = lambda s: len(re.findall(r"[\wÀ-ÿ]+", s))

def texto(r):
    F = r["falas"]; P = []; o = []
    for f in F:
        if f.get("tipo") not in TIPOS: raise ValueError(f"fala sem tipo válido: {f.get('fala')}")
        P += [(x, f["tipo"], f["t"]) for x in re.split(r"(?<=[.?!])\s+", f["fala"].strip()) if x]
    n = len(P); pc = lambda t: 100 * sum(x[1] == t for x in P) / n; item = lambda a, ok, d: o.append((a, bool(ok), d))
    item("a 1ª frase é um acontecimento, não pergunta nem explicação", P[0][1] == "acontece", P[0][1])
    item("frases que explicam: até 5%", pc("explica") <= 5, f"{pc('explica'):.0f}%")
    item("frases em que algo acontece: 60% ou mais", pc("acontece") >= 60, f"{pc('acontece'):.0f}%")
    item("pergunta a quem assiste e convite: até 5%", pc("pergunta") + pc("convite") <= 5, f"{pc('pergunta') + pc('convite'):.0f}%")
    item("nenhum termo de lei nos primeiros 15 s", not any(re.search(LEI, x) for x, _, t in P if t < 15), "ok" if not any(re.search(LEI, x) for x, _, t in P if t < 15) else "tem")
    m = sum(pal(x) for x, _, _ in P) / n; item("média de até 9 palavras por frase", m <= 9, f"{m:.1f}")
    v = sum(pal(x) for x, _, _ in P) / r["fim"] * 60; item("narração de 140 a 175 palavras por minuto", 140 <= v <= 175, f"{v:.0f}")
    c = [f["cor"] for f in F if f.get("cor")]; q = [a for i, a in enumerate(c) if i == 0 or a != c[i - 1]]
    item("roteiro de cor: 4 paletas ou mais", len(set(c)) >= 4, f"{len(set(c))} paletas, {len(q) - 1} trocas")
    return o

def imagem(v):
    import cv2, numpy as np
    b = subprocess.run(["ffmpeg", "-v", "quiet", "-t", "60", "-i", v, "-an", "-vf", "fps=1/2,scale=108:192:flags=area", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
    A = np.frombuffer(b, np.uint8).reshape(-1, 192, 108, 3); H = []; L = []; E = []
    for a in A:
        l = cv2.cvtColor(a, cv2.COLOR_BGR2LAB).reshape(-1, 3); q = l.astype(int) // 32; H.append(np.bincount(q[:, 0] * 64 + q[:, 1] * 8 + q[:, 2], minlength=512) / len(q)); L.append(l[:, 0].mean())
        E.append((cv2.Canny(cv2.cvtColor(a, cv2.COLOR_BGR2GRAY), 80, 160)[:67] > 0).mean() * 100)
    m = 100 * np.mean([np.abs(H[i] - H[j]).sum() / 2 for i in range(len(H)) for j in range(i + 2, len(H))]); z = float(np.std(L)); e = float(np.median(E))
    return [("a cor muda de cena para cena: 57 ou mais", m >= 57, f"{m:.0f}"), ("a luz varia: 17 ou mais", z >= 17, f"{z:.0f}"), ("fundo simples no terço de cima: até 13", e <= 13, f"{e:.0f}")]

if __name__ == "__main__":
    if len(sys.argv) < 2: raise SystemExit(__doc__)
    o = texto(json.load(open(sys.argv[1], encoding="utf-8"))) + (imagem(sys.argv[2]) if len(sys.argv) > 2 else [])
    for n, ok, d in o: print(("ok      " if ok else "REPROVA ") + f"{n}: {d}")
    b = sum(k for _, k, _ in o); print(f"{b} de {len(o)}"); raise SystemExit(b < len(o))
