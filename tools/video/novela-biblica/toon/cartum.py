"""Estilo "cartum de contorno grosso" (referência do editor de 01/12/2026: vídeo de curiosidades históricas em cartum).

O que foi medido na referência (quadros a 1080 px de largura, só para medir; nada da referência fica no repositório):
- contorno preto (9,1,1) de 5 a 9 px por fora das formas; traço interno (dobras, dedos, tijolos) de 2 a 4 px;
- cor chapada com UMA sombra recortada (cel), quase sem degradê; o degradê fica só no céu e na luz da vela/janela;
- olhos grandes, brancos e redondos, encostados um no outro, com pupila preta pequena; sobrancelha grossa;
- cenário cheio de detalhe com contorno (tijolo, cortina com borla, janela com a cidade, papéis), luz quente âmbar
  dentro e azul-noite fora;
- movimento: plano parado com empurrão lento de câmera, olhos/mão que mexem, partículas (neve, poeira);
- legenda em caixa normal, branca com contorno preto, palavra-chave em ouro.

Este arquivo tem o kit (curvas, forma com contorno, sombra recortada) e a prévia do José governador em 16:9.
Uso: python3 cartum.py  ->  cartum/previa_jose_governador.png
"""
import math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

OUT = os.path.dirname(os.path.abspath(__file__))
W, H = 1920, 1080
S = 2                                   # desenha em 2x e reduz no fim (bordas lisas)
INK = (12, 6, 4)
OUTW = 7                                # contorno externo, em px da saída
INW = 3                                 # traço interno
FONT = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'

# ------------------------------------------------------------------ curvas
def catmull(pts, closed=True, n=14):
    """curva suave que passa pelos pontos (Catmull-Rom)"""
    P = list(pts)
    if closed: P = [P[-1]] + P + [P[0], P[1]]
    else: P = [P[0]] + P + [P[-1]]
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = map(np.array, (P[i - 1], P[i], P[i + 1], P[i + 2]))
        for t in np.linspace(0, 1, n, endpoint=False):
            t2, t3 = t*t, t*t*t
            q = 0.5*((2*p1) + (-p0 + p2)*t + (2*p0 - 5*p1 + 4*p2 - p3)*t2 + (-p0 + 3*p1 - 3*p2 + p3)*t3)
            out.append(tuple(q))
    if not closed: out.append(tuple(P[-2]))
    return out

def sc(pts): return [(x*S, y*S) for x, y in pts]

class Tela:
    def __init__(self, w=W, h=H, fundo=(0, 0, 0, 0)):
        self.img = Image.new('RGBA', (w*S, h*S), fundo)
        self.d = ImageDraw.Draw(self.img)

    def forma(self, pts, cor, contorno=OUTW, suave=True, fechada=True, sombra=None):
        """polígono chapado com contorno preto; sombra = (pts_sombra, cor) recortada dentro da forma"""
        P = catmull(pts) if suave else list(pts)
        Q = sc(P)
        self.d.polygon(Q, fill=cor)
        if sombra:
            m = Image.new('L', self.img.size, 0); ImageDraw.Draw(m).polygon(Q, fill=255)
            sh = Image.new('L', self.img.size, 0)
            SP = catmull(sombra[0]) if suave else sombra[0]
            ImageDraw.Draw(sh).polygon(sc(SP), fill=255)
            sh = ImageChops.multiply(sh, m)
            self.img.paste(Image.new('RGBA', self.img.size, sombra[1]), (0, 0), sh)
        if contorno:
            self.d.line(Q + [Q[0], Q[1]], fill=INK, width=int(contorno*S), joint='curve')
        return P

    def linha(self, pts, w=INW, cor=INK, suave=True):
        P = catmull(pts, closed=False) if suave and len(pts) > 2 else list(pts)
        self.d.line(sc(P), fill=cor, width=max(1, int(w*S)), joint='curve')
        r = w*S/2
        for x, y in (P[0], P[-1]):
            self.d.ellipse([x*S - r, y*S - r, x*S + r, y*S + r], fill=cor)

    def ret(self, x0, y0, x1, y1, cor, contorno=OUTW):
        self.d.rectangle([x0*S, y0*S, x1*S, y1*S], fill=cor, outline=INK if contorno else None, width=int(contorno*S))

    def elipse(self, cx, cy, rx, ry, cor, contorno=OUTW):
        self.d.ellipse([(cx - rx)*S, (cy - ry)*S, (cx + rx)*S, (cy + ry)*S], fill=cor,
                       outline=INK if contorno else None, width=int(contorno*S))

    def final(self):
        return self.img.resize((self.img.width//S, self.img.height//S), Image.LANCZOS)

# ------------------------------------------------------------------ peças do rosto (o "jeito" da referência)
def olhos(t, cx, cy, r=30, olhar=(-0.35, 0.45), palpebra=0.0):
    """dois olhos brancos redondos encostados; pupila pequena; pálpebra opcional (cansaço, desconfiança)"""
    for k in (-1, 1):
        x = cx + k*r*0.98
        t.elipse(x, cy, r, r*1.12, (255, 255, 255), contorno=5)
        px, py = x + olhar[0]*r*0.55, cy + olhar[1]*r*0.6
        t.elipse(px, py, r*0.2, r*0.22, INK, contorno=0)
        if palpebra:
            yb = cy - r*1.12 + 2*r*1.12*palpebra
            t.forma([(x - r - 2, cy - r*1.2), (x + r + 2, cy - r*1.2), (x + r + 2, yb), (x - r - 2, yb)],
                    (214, 150, 104), contorno=0, suave=False)
            t.linha([(x - r, yb), (x + r, yb)], w=5)

def sobrancelha(t, x0, y0, x1, y1, grossura=9):
    t.forma([(x0, y0), (x1, y1), (x1 + 2, y1 + grossura*0.8), (x0, y0 + grossura)], INK, contorno=0, suave=False)

# ------------------------------------------------------------------ cenário: salão do governador no Egito, fim de tarde
AREIA, AREIA_S, AREIA_L = (206, 146, 86), (168, 108, 60), (226, 172, 110)
MADEIRA, MADEIRA_S = (92, 46, 22), (62, 28, 12)

def ceu_janela(x0, y0, x1, y1):
    """vista da janela (é a única área com degradê, como na referência)"""
    w, h = x1 - x0, y1 - y0
    yy = np.linspace(0, 1, h*S)[:, None, None]
    top, bot = np.array([238, 170, 118]), np.array([252, 216, 160])
    a = np.repeat(top*(1 - yy) + bot*yy, w*S, axis=1)
    return Image.fromarray(a.astype(np.uint8)).convert('RGBA')

def cenario(t):
    # parede de blocos de pedra
    t.ret(0, 0, W, H, AREIA, contorno=0)
    rng = np.random.default_rng(3)
    for row, y in enumerate(range(-20, 860, 62)):
        off = 0 if row % 2 else 70
        for x in range(-140 + off, W, 140):
            v = rng.uniform(-14, 14); base = AREIA_L if rng.random() < 0.3 else AREIA
            c = tuple(int(min(255, max(0, q + v))) for q in base)
            t.d.rounded_rectangle([(x + 3)*S, (y + 3)*S, (x + 137)*S, (y + 59)*S], radius=6*S, fill=c)
            t.d.line([(x + 6)*S, (y + 55)*S, (x + 134)*S, (y + 55)*S], fill=tuple(int(q*0.82) for q in c), width=int(6*S))
            t.d.rounded_rectangle([x*S, y*S, (x + 140)*S, (y + 62)*S], radius=6*S, outline=(120, 72, 38), width=int(3*S))
            if rng.random() < 0.12:
                cx_, cy_ = x + rng.uniform(30, 100), y + rng.uniform(15, 40)
                t.linha([(cx_, cy_), (cx_ + 14, cy_ + 8), (cx_ + 10, cy_ + 20)], w=2, cor=(120, 72, 38), suave=False)
    # sombra suave no canto esquerdo (luz vem da janela, à direita)
    sh = Image.new('L', t.img.size, 0); a = np.linspace(110, 0, W*S//2).astype(np.uint8)
    sh.paste(Image.fromarray(np.repeat(a[None, :], H*S, axis=0)), (0, 0))
    t.img.paste(Image.new('RGBA', t.img.size, (90, 40, 20, 255)), (0, 0), sh.point(lambda v: int(v*0.55)))

    # janela grande à direita, com a vista do Nilo
    x0, y0, x1, y1 = 1170, 90, 1800, 700
    t.img.paste(ceu_janela(x0, y0, x1, y1), (x0*S, y0*S))
    t.elipse(1560, 330, 70, 70, (255, 238, 196), contorno=0)                        # sol baixo
    t.forma([(1240, 520), (1420, 300), (1600, 520)], (226, 170, 104), suave=False, contorno=5,
            sombra=([(1420, 300), (1600, 520), (1440, 520)], (186, 122, 70)))        # pirâmide grande
    t.forma([(1560, 530), (1680, 380), (1800, 530)], (218, 160, 98), suave=False, contorno=5,
            sombra=([(1680, 380), (1800, 530), (1700, 530)], (178, 116, 66)))
    t.ret(x0, 520, x1, 560, (110, 150, 120), contorno=0)                             # faixa verde da margem
    t.ret(x0, 556, x1, 600, (92, 132, 168), contorno=4)                              # o Nilo
    for k in range(5):
        t.linha([(1200 + k*120, 574), (1250 + k*120, 574)], w=3, cor=(200, 220, 236))
    for k, px in enumerate((1220, 1330, 1720)):                                      # palmeiras
        t.linha([(px, 560), (px + 8, 470), (px + 4, 420)], w=9, cor=(96, 60, 32))
        for ang in (-150, -110, -60, -20, 200):
            a = math.radians(ang)
            t.forma([(px + 4, 420), (px + 4 + 60*math.cos(a), 420 + 40*math.sin(a) + 18),
                     (px + 4 + 70*math.cos(a), 420 + 46*math.sin(a) + 30)], (70, 120, 64), suave=False, contorno=4)
    t.ret(x0, 600, x1, y1, (204, 150, 96), contorno=0)                               # chão lá fora
    # casas de teto plano
    for k, (bx, bw, bh) in enumerate(((1190, 110, 70), (1300, 90, 55), (1640, 120, 80))):
        t.ret(bx, 640 - bh, bx + bw, 640, (232, 196, 146), contorno=4)
        t.ret(bx + bw*0.35, 640 - bh*0.55, bx + bw*0.55, 640, (120, 70, 40), contorno=3)
    # moldura da janela (madeira grossa) e travessas
    for (a, b, c, d) in ((x0 - 26, y0 - 26, x1 + 26, y0), (x0 - 26, y1, x1 + 26, y1 + 34), (x0 - 26, y0, x0, y1), (x1, y0, x1 + 26, y1)):
        t.ret(a, b, c, d, MADEIRA, contorno=5)
    t.ret((x0 + x1)/2 - 9, y0, (x0 + x1)/2 + 9, y1, MADEIRA, contorno=4)
    t.ret(x0, (y0 + y1)/2 - 70, x1, (y0 + y1)/2 - 54, MADEIRA, contorno=4)

    # cortina de linho cor de vinho, presa com cordão dourado
    cort = [(1090, -10), (1240, -10), (1222, 200), (1196, 360), (1160, 470), (1150, 640), (1176, 820), (1090, 830)]
    t.forma(cort, (150, 52, 34), sombra=([(1090, -10), (1150, -10), (1120, 400), (1110, 830), (1090, 830)], (110, 34, 22)))
    for fx in (1130, 1170, 1205):
        t.linha([(fx, 0), (fx - 8, 180), (fx - 30, 380), (fx - 20, 520)], w=3)
    t.forma([(1150, 470), (1200, 455), (1206, 490), (1152, 505)], (230, 172, 52), contorno=4)        # amarração
    t.forma([(1182, 490), (1196, 490), (1214, 590), (1166, 590)], (222, 160, 40), suave=False, contorno=4)  # borla
    for k in range(5):
        t.linha([(1172 + k*9, 520), (1170 + k*10, 588)], w=2)

    # coluna egípcia à esquerda: fuste, capitel de papiro aberto e ábaco
    t.forma([(46, 900), (54, 250), (206, 250), (214, 900)], (222, 186, 132), suave=False,
            sombra=([(46, 900), (54, 250), (110, 250), (104, 900)], (184, 142, 92)))
    for fx in (100, 140, 178):
        t.linha([(fx, 300), (fx + 2, 890)], w=3, cor=(150, 104, 60))
    for k, cor in enumerate(((52, 104, 150), (196, 60, 40), (52, 104, 150))):
        t.forma([(52, 262 + k*24), (208, 262 + k*24), (208, 280 + k*24), (52, 280 + k*24)], cor, suave=False, contorno=3)
    t.forma([(54, 252), (-10, 120), (20, 84), (240, 84), (270, 120), (206, 252)], (226, 190, 134),
            sombra=([(54, 252), (-10, 120), (20, 84), (90, 84), (100, 252)], (186, 142, 92)))
    for k in range(6):
        x = 0 + k*48
        t.linha([(130 + (x - 130)*0.25, 248), (x, 96)], w=3, cor=(150, 104, 60), suave=False)
    t.forma([(10, 84), (250, 84), (250, 40), (10, 40)], (210, 172, 118), suave=False)
    t.forma([(-10, 40), (270, 40), (270, -20), (-10, -20)], (196, 156, 104), suave=False)

    # lamparina de barro com chama (luz quente)
    glow = Image.new('L', t.img.size, 0); ImageDraw.Draw(glow).ellipse([(330 - 170)*S, (640 - 170)*S, (330 + 170)*S, (640 + 170)*S], fill=150)
    glow = glow.filter(ImageFilter.GaussianBlur(70*S))
    t.img.paste(Image.new('RGBA', t.img.size, (255, 196, 110, 255)), (0, 0), glow.point(lambda v: int(v*0.5)))
    t.forma([(300, 760), (360, 760), (380, 730), (330, 715), (280, 730)], (168, 98, 52), contorno=5)
    t.forma([(330, 712), (318, 690), (330, 640), (344, 690)], (255, 214, 90), contorno=4)
    t.forma([(330, 704), (324, 690), (330, 664), (337, 690)], (255, 250, 214), contorno=0)

# ------------------------------------------------------------------ José, governador (plano médio, atrás da mesa)
PELE, PELE_S, PELE_L = (204, 138, 92), (164, 98, 62), (224, 164, 116)
LINHO, LINHO_S = (244, 236, 216), (204, 190, 160)
OURO, OURO_S = (232, 176, 48), (178, 118, 24)
CABELO, CABELO_L = (34, 22, 16), (92, 72, 60)

def dedo(t, a, b, larg=22, cor=None):
    cor = cor or PELE
    for w, c in ((larg + 2*5, INK), (larg, cor)):
        t.d.line([a[0]*S, a[1]*S, b[0]*S, b[1]*S], fill=c, width=int(w*S))
        for x, y in (a, b):
            t.d.ellipse([(x - w/2)*S, (y - w/2)*S, (x + w/2)*S, (y + w/2)*S], fill=c)

def mao(t, hx, hy, k=1, anel=False):
    """mão pousada na mesa, dorso para cima: 4 dedos separados e polegar, como as mãos da referência"""
    for n, (dx, comp) in enumerate(((-30, 58), (-6, 66), (18, 64), (40, 52))):
        dedo(t, (hx + dx*k, hy + 4), (hx + (dx + 6)*k, hy + 4 + comp), larg=24)
        t.linha([(hx + (dx - 6)*k, hy + 40 + comp*0.4), (hx + (dx + 8)*k, hy + 40 + comp*0.4)], w=2)
    dedo(t, (hx - 52*k, hy + 10), (hx - 78*k, hy + 46), larg=26)                              # polegar
    pts = [(hx - 62*k, hy + 22), (hx - 60*k, hy - 30), (hx - 20*k, hy - 50), (hx + 40*k, hy - 46), (hx + 62*k, hy - 10),
           (hx + 58*k, hy + 24), (hx, hy + 34)]
    t.forma(pts, PELE, sombra=([(hx - 62*k, hy + 22), (hx - 60*k, hy - 10), (hx + 62*k, hy + 4), (hx + 58*k, hy + 24), (hx, hy + 34)], PELE_S))
    for f in (-18, 6, 30):
        t.linha([(hx + f*k, hy - 30), (hx + (f + 2)*k, hy + 6)], w=2, cor=PELE_S)
    if anel:
        t.forma([(hx + 8*k, hy + 40), (hx + 32*k, hy + 40), (hx + 32*k, hy + 56), (hx + 8*k, hy + 56)], OURO, contorno=4, suave=False)

def jose(t, cx=800, olhar=(-0.25, 0.42), cabeca=True):
    # ombros e braços: túnica de linho com manga larga
    corpo = [(cx - 60, 548), (cx - 190, 590), (cx - 300, 650), (cx - 350, 760), (cx - 360, 900), (cx - 250, 900),
             (cx - 230, 860), (cx + 230, 860), (cx + 250, 900), (cx + 360, 900), (cx + 350, 760), (cx + 300, 650),
             (cx + 190, 590), (cx + 60, 548)]
    t.forma(corpo, LINHO, sombra=([(cx - 60, 548), (cx - 190, 590), (cx - 300, 650), (cx - 350, 760), (cx - 360, 900),
                                    (cx - 250, 900), (cx - 240, 760), (cx - 150, 640)], LINHO_S))
    for p in (((cx - 250, 700), (cx - 270, 800), (cx - 262, 880)), ((cx + 250, 700), (cx + 272, 800), (cx + 262, 880)),
              ((cx - 70, 720), (cx - 80, 860)), ((cx + 80, 720), (cx + 92, 860))):
        t.linha(list(p), w=3)
    # pescoço
    t.forma([(cx - 56, 470), (cx + 56, 470), (cx + 62, 590), (cx - 62, 590)], PELE, suave=False,
            sombra=([(cx - 62, 470), (cx + 62, 470), (cx + 62, 512), (cx - 62, 540)], PELE_S))
    # colar largo (usekh) deitado no peito, e a corrente de ouro do rei por cima
    colar = [(cx - 180, 590), (cx - 100, 560), (cx, 552), (cx + 100, 560), (cx + 180, 590), (cx + 150, 650), (cx, 682), (cx - 150, 650)]
    t.forma(colar, OURO, sombra=([(cx - 180, 590), (cx - 150, 650), (cx, 682), (cx - 10, 660), (cx - 130, 628)], OURO_S))
    for k, cor in enumerate(((44, 96, 160), (198, 58, 40), (44, 96, 160))):
        f = 0.28 + k*0.24
        arc = [(cx - 170 + 30*f, 592 + 50*f), (cx - 90, 580 + 75*f), (cx, 578 + 86*f), (cx + 90, 580 + 75*f), (cx + 170 - 30*f, 592 + 50*f)]
        t.linha(arc, w=9, cor=INK); t.linha(arc, w=5, cor=cor)
    t.linha([(cx - 100, 560), (cx, 552), (cx + 100, 560)], w=5)
    t.linha([(cx - 40, 676), (cx, 692), (cx + 40, 676)], w=4)
    t.forma([(cx, 690), (cx + 26, 716), (cx, 750), (cx - 26, 716)], OURO, suave=False, contorno=4,
            sombra=([(cx, 690), (cx + 26, 716), (cx, 750)], OURO_S))
    if not cabeca:                                   # a cabeça vem de outro estilo (mescla.py)
        return
    # orelhas
    for k in (-1, 1):
        ex = cx + k*132
        t.forma([(ex, 290), (ex + k*30, 284), (ex + k*40, 330), (ex + k*22, 378), (ex, 380)], PELE,
                sombra=([(ex + k*8, 306), (ex + k*22, 310), (ex + k*14, 360), (ex + k*6, 362)], PELE_S))
        t.linha([(ex + k*12, 312), (ex + k*24, 330), (ex + k*14, 352)], w=3)
    # rosto longo, maçãs marcadas e queixo quadrado
    rosto = [(cx - 132, 210), (cx - 136, 320), (cx - 120, 400), (cx - 80, 462), (cx - 36, 494), (cx + 36, 494),
             (cx + 82, 460), (cx + 122, 398), (cx + 138, 320), (cx + 134, 210), (cx, 150)]
    t.forma(rosto, PELE, sombra=([(cx - 132, 210), (cx - 136, 320), (cx - 120, 400), (cx - 80, 462), (cx - 36, 494),
                                   (cx - 52, 456), (cx - 98, 392), (cx - 108, 300)], PELE_S))
    t.linha([(cx - 92, 404), (cx - 74, 440)], w=3)
    t.linha([(cx - 22, 508 - 22), (cx + 22, 508 - 22)], w=3, cor=PELE_S)
    # cabelo escuro, curto, penteado para trás e de lado, com mechas claras (como os fios grisalhos da referência)
    cab = [(cx - 142, 330), (cx - 156, 220), (cx - 128, 130), (cx - 50, 86), (cx + 50, 82), (cx + 132, 116),
           (cx + 160, 200), (cx + 146, 330), (cx + 130, 236), (cx + 90, 196), (cx + 10, 190), (cx - 70, 196), (cx - 122, 232)]
    t.forma(cab, CABELO)
    for p in (((cx - 120, 160), (cx - 60, 116), (cx + 20, 104), (cx + 90, 118)), ((cx - 136, 214), (cx - 90, 160), (cx - 10, 140)),
              ((cx + 40, 136), (cx + 110, 160), (cx + 140, 220)), ((cx - 60, 176), (cx + 10, 156), (cx + 80, 168))):
        t.linha(list(p), w=4, cor=CABELO_L)
    # olhos grandes encostados, sobrancelhas grossas, nariz em gancho curto, boca reta
    olhos(t, cx - 2, 318, r=44, olhar=olhar)
    sobrancelha(t, cx - 104, 252, cx - 22, 268, 15)
    sobrancelha(t, cx + 20, 268, cx + 104, 250, 15)
    t.forma([(cx + 6, 372), (cx + 30, 410), (cx + 6, 418)], PELE_S, suave=False, contorno=0)
    t.linha([(cx + 8, 366), (cx + 30, 408), (cx + 4, 418)], w=4, suave=False)
    t.linha([(cx - 30, 448), (cx + 4, 446), (cx + 30, 450)], w=4)

def mesa_e_objetos(t, cx=780, maos=True):
    t.forma([(-20, 850), (W + 20, 836), (W + 20, H + 20), (-20, H + 20)], MADEIRA, suave=False,
            sombra=([(-20, 1016), (W + 20, 1006), (W + 20, H + 20), (-20, H + 20)], MADEIRA_S))
    t.linha([(-20, 1016), (W + 20, 1006)], w=OUTW)
    for y in (900, 960):
        t.linha([(0, y + 8), (700, y + 4), (1400, y), (W, y - 4)], w=2, cor=(52, 22, 8))
    # o copo de prata, à direita, com brilho
    px = 1430
    t.forma([(px - 70, 700), (px + 70, 700), (px + 56, 790), (px + 20, 820), (px - 20, 820), (px - 56, 790)], (188, 196, 206),
            sombra=([(px + 20, 700), (px + 70, 700), (px + 56, 790), (px + 20, 820)], (130, 140, 156)))
    t.forma([(px - 16, 818), (px + 16, 818), (px + 14, 880), (px - 14, 880)], (170, 178, 190), suave=False)
    t.forma([(px - 70, 898), (px - 50, 872), (px + 50, 872), (px + 70, 898)], (188, 196, 206), suave=False)
    t.elipse(px, 700, 70, 16, (120, 128, 142), contorno=5)
    t.linha([(px - 44, 724), (px - 38, 780)], w=7, cor=(250, 252, 255))
    # rolo de papiro e sacos de trigo
    t.forma([(170, 900), (500, 890), (508, 942), (176, 954)], (236, 214, 160), sombra=([(170, 934), (508, 926), (508, 942), (176, 954)], (196, 168, 114)))
    t.elipse(172, 927, 18, 28, (214, 188, 132), contorno=5); t.elipse(506, 916, 18, 28, (214, 188, 132), contorno=5)
    for k in range(4):
        t.linha([(220 + k*70, 912), (260 + k*70, 910)], w=3, cor=(120, 90, 60))
    # mãos de José sobre a mesa (a direita com o anel de sinete do rei)
    if maos:
        mao(t, cx - 210, 850, k=1)
        mao(t, cx + 210, 850, k=-1, anel=True)


def acabamento(img):
    """como a referência: quase nada; luz quente de leve e vinheta suave, sem grão pesado"""
    a = np.asarray(img.convert('RGB'), dtype=np.float32)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    vig = np.clip(1 - 0.22*(((xx - W*0.52)/(W*0.75))**2 + ((yy - H*0.45)/(H*0.8))**2), 0.7, 1)[..., None]
    a = a*vig
    luz = np.exp(-(((xx - 1500)/700)**2 + ((yy - 380)/500)**2))[..., None]
    a = a + np.array([40, 22, 0], np.float32)*luz
    a *= np.clip(1.08 - 0.35*np.clip((yy - 900)/180, 0, 1), 0, 1.1)[..., None]       # mesa escurece embaixo
    a[..., 0] *= 1.02; a[..., 2] *= 0.94                                                # tom âmbar geral
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

def legenda(img, palavras, destaque):
    d = ImageDraw.Draw(img)
    f = ImageFont.truetype(FONT, 66)
    txt = ' '.join(palavras)
    tw = d.textlength(txt, font=f); x = W/2 - tw/2; y = 1018
    for p in palavras:
        cor = (240, 192, 44) if p.strip('.,') in destaque else (255, 255, 255)
        d.text((x, y), p, font=f, fill=cor, anchor='lm', stroke_width=7, stroke_fill=INK)
        x += d.textlength(p + ' ', font=f)

def main():
    t = Tela()
    cenario(t)
    jose(t)
    mesa_e_objetos(t)
    img = acabamento(t.final())
    legenda(img, ['Eles', 'não', 'o', 'reconheceram.'], {'reconheceram'})
    os.makedirs(os.path.join(OUT, 'cartum'), exist_ok=True)
    p = os.path.join(OUT, 'cartum', 'previa_jose_governador.png'); img.save(p); print(p)

if __name__ == '__main__':
    main()
