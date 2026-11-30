"""Ficha do elenco: "Ela foi buscar água e voltou sem o pote" (João 4), no ESTILO REFERÊNCIA (PADRAO_GRAFICO §0.1).
Tinta preta fina, pele rosa, olho com íris, bochecha chapada e sardas, corpo de quadrinho (cabeça ~1/6,5 da altura),
cenário pintado com luz e foco raso. Jesus bonito e másculo (decisões do editor de 30/11/2026)."""
import math, os
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from kit import Canvas, hexc, mask_with, K

OUT = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(OUT, 'fonts/package/files/nunito-latin-900-normal.woff')
FONT8 = FONT.replace('900', '800')

# ---------------------------------------------------------------- paleta (estilo referência + figurino do episódio)
BLK = hexc('#0b0b0e')
SKIN, SKIN_W, SKIN_SH = hexc('#d690a7'), hexc('#cc6a7f'), hexc('#b47390')
BLUSH, FRECK = hexc('#e8737f'), hexc('#d9733f')
HAIR, HAIR_L = hexc('#2e1c18'), hexc('#4a2f27')
WHITE = hexc('#f3eef0')
IRIS_C = hexc('#6b4a2e')            # íris castanha (decisão a confirmar com o editor; a referência usa azul #5b9ad6)
IRIS_B = hexc('#5b9ad6')
MOUTH, TONGUE, LIPS = hexc('#3a1016'), hexc('#c75a6b'), hexc('#b4556a')
CREAM, CREAM_D = hexc('#e6dccb'), hexc('#c9bba6')
RED, RED_D = hexc('#a8423a'), hexc('#7d2c27')
SASH = hexc('#457ab6')
VEIL, VEIL_L, VEIL_D = hexc('#2c447b'), hexc('#457ab6'), hexc('#1a223c')
OCHRE, OCHRE_D = hexc('#c49b3e'), hexc('#9a7428')
CLAY, CLAY_L, CLAY_D = hexc('#b8643d'), hexc('#d98a5a'), hexc('#7e3f24')
LEATHER = hexc('#6e4336')
GREY, GREY_D = hexc('#bfbab9'), hexc('#8f8a8c')
STONE, STONE_D = hexc('#c8b49a'), hexc('#8f7a64')
BREAD = hexc('#d9a55a')
CAP = (240, 192, 44)
PALETA = [('PELE', SKIN), ('TINTA', BLK), ('VÉU', VEIL), ('OCRE', OCHRE), ('BARRO', CLAY), ('MANTO', RED), ('CREME', CREAM)]

def line(c, pts, w=2.0, closed=False, col=None, n=10):
    """traço da referência: preto, fino e quase uniforme (n=1: cantos retos)"""
    c.ink(pts, w, col or BLK, taper=0.12, wobble=0.25, closed=closed, swell=0.12, n=n)

def rot(pts, ang, ox, oy, sc=1.0):
    ca, sa = math.cos(ang), math.sin(ang)
    return [(ox + sc*(x*ca - y*sa), oy + sc*(x*sa + y*ca)) for x, y in pts]

# ================================================================ cabeças
FACE = {   # cx, cy, rx, ry, queixo (largura extra do maxilar)
    'jesus': (350, 420, 192, 248, 30),
    'mulher': (350, 430, 178, 228, 8),
    'disc1': (350, 450, 150, 170, 40),     # figurante: cabeça pequena e careca num corpo enorme
    'disc2': (350, 430, 160, 250, 4),      # figurante: magro, rosto comprido
}

@lru_cache(maxsize=None)
def head(who, expr='neutral'):
    c = Canvas(700, 880, seed=5)
    cx, cy, rx, ry, jaw = FACE[who]
    shock, talk, grief, blink, joy, smirk, firm = (expr == e for e in ('shock', 'talk', 'grief', 'blink', 'joy', 'smirk', 'firm'))
    drop = 22 if shock else 0
    # cabelo/véu de trás
    c.reseed(19)
    if who == 'jesus':
        back = [(cx - rx - 30, 330), (cx - rx - 64, 520), (cx - rx - 46, 700), (cx - rx - 70, 860), (cx - rx + 40, 870),
                (cx - rx + 44, 640), (cx + rx - 44, 640), (cx + rx - 40, 870), (cx + rx + 70, 860), (cx + rx + 46, 700),
                (cx + rx + 64, 520), (cx + rx + 30, 330), (cx, 150)]
        c.poly(back, HAIR, jitter=0.5); line(c, back, 2.2, closed=True)
        for sgn in (-1, 1):
            for k in range(6):
                x0 = cx + sgn*(rx - 6 + k*12)
                c.ink([(x0, 360 + k*12), (x0 + sgn*20, 520), (x0 + sgn*4, 660), (x0 + sgn*24, 820 - k*10)], 1.5, HAIR_L, taper=0.5, swell=0.1)
    elif who == 'mulher':
        veil = [(cx - rx - 30, 790), (cx - rx - 64, 520), (cx - rx - 30, 300), (cx - 120, 180), (cx, 150), (cx + 120, 180),
                (cx + rx + 30, 300), (cx + rx + 64, 520), (cx + rx + 30, 790), (cx + 150, 846), (cx, 872), (cx - 150, 846)]   # barra arredondada
        c.poly(veil, VEIL, jitter=0.4); line(c, veil, 2.4, closed=True)
        for sgn in (-1, 1):
            c.poly([(cx + sgn*(rx + 20), 560), (cx + sgn*(rx + 58), 600), (cx + sgn*(rx + 40), 780), (cx + sgn*(rx + 6), 820)], VEIL_D, jitter=0.3)
            for k in range(3):
                line(c, [(cx + sgn*(rx + 10 + k*14), 420 + k*40), (cx + sgn*(rx + 18 + k*10), 790 - k*20)], 1.1)
    # orelhas (não na mulher nem em Jesus: cobertas)
    if who in ('disc1', 'disc2'):
        for sgn in (-1, 1):
            ex = cx + sgn*(rx - 6)
            ear = [(ex, cy - 40), (ex + sgn*30, cy - 52), (ex + sgn*40, cy - 10), (ex + sgn*28, cy + 40), (ex, cy + 46)]
            c.poly(ear, SKIN, jitter=0.2); line(c, ear, 2.0)
            line(c, [(ex + sgn*12, cy - 28), (ex + sgn*24, cy), (ex + sgn*14, cy + 26)], 1.3)
    # rosto
    c.reseed(1)
    face = []
    for i in range(30):
        a = 2*math.pi*i/30 - math.pi/2
        x, y = cx + rx*math.cos(a), cy + ry*math.sin(a)
        s = math.sin(a)
        if s > 0.25:
            x += math.cos(a)*jaw*s**2; y += drop*s**3
        if who == 'mulher' and s > 0.5:
            x -= math.cos(a)*18*(s - 0.5)          # queixo mais fino
        face.append((x, y))
    skin = SKIN_W if who == 'disc1' else SKIN
    c.poly(face, skin, jitter=0.15)
    mask = Canvas(700, 880); mask.poly(face, skin, jitter=0.15)
    sh = Canvas(700, 880, seed=2)                    # sombra fria do lado direito, borda dura e inclinada
    sh.poly([(cx + 60, 140), (cx + 320, 140), (cx + 320, 860), (cx + 100, 860), (cx + 84, 560), (cx + 120, 400)], SKIN_SH, smooth=False, jitter=0)
    c.im.alpha_composite(mask_with(sh.im, mask.im))
    # bochechas chapadas e sardas
    c.reseed(3)
    by = cy + 95
    blush_r = 34 if who != 'jesus' else 26
    for sgn, col in ((-1, BLUSH), (1, hexc('#c86f86'))):
        b = c.ellipse_pts(cx + sgn*112, by, blush_r, blush_r*0.8, 14); c.poly(b, col, jitter=0)
    nfr = {'jesus': 10, 'mulher': 30, 'disc1': 40, 'disc2': 24}[who]
    for k in range(nfr):
        x = cx + c.rng.uniform(-140, 140); y = c.rng.uniform(by - 40, by + 30)
        if abs(x - cx) < 34: continue
        r = c.rng.uniform(1.6, 3.0)
        c.d.ellipse([(x - r)*K, (y - r)*K, (x + r)*K, (y + r)*K], fill=FRECK + (190,))
    line(c, face, 2.6, closed=True)
    # olhos
    ey = cy + 2
    sep = {'jesus': 80, 'mulher': 76, 'disc1': 62, 'disc2': 66}[who]
    iris = IRIS_C
    for sgn in (-1, 1):
        ex = cx + sgn*sep
        c.reseed(10 + sgn)
        if shock:
            e = c.ellipse_pts(ex, ey, 32, 34, 16); c.poly(e, WHITE, jitter=0); line(c, e, 2.2, closed=True)
            c.d.ellipse([(ex - 5)*K, (ey - 3)*K, (ex + 5)*K, (ey + 7)*K], fill=BLK + (255,))
            br = [(ex - 38, ey - 60), (ex, ey - 78), (ex + 38, ey - 62)]
        elif blink:
            line(c, [(ex - 32, ey + 2), (ex, ey + 10), (ex + 32, ey + 2)], 3.2)
            br = [(ex - 38, ey - 46), (ex, ey - 52), (ex + 38, ey - 46)] if who != 'jesus' else [(ex - sgn*36, ey - 38), (ex, ey - 44), (ex + sgn*38, ey - 42)]
        elif joy:
            line(c, [(ex - 32, ey + 8), (ex, ey - 10), (ex + 32, ey + 8)], 3.4)
            line(c, [(ex - 22, ey + 20), (ex, ey + 26), (ex + 22, ey + 20)], 1.1)
            br = [(ex - 38, ey - 52), (ex, ey - 64), (ex + 38, ey - 54)]
        else:
            down = grief
            e = c.ellipse_pts(ex, ey + 4, 32, 17, 16); c.poly(e, WHITE, jitter=0)
            px = ex + (-sgn*3 if firm else 0); py = ey + (12 if down else 6)
            ir = c.ellipse_pts(px, py, 14, 14, 14); c.poly(ir, iris, jitter=0)
            c.d.ellipse([(px - 6)*K, (py - 6)*K, (px + 6)*K, (py + 6)*K], fill=BLK + (255,))
            c.d.ellipse([(px - 8)*K, (py - 9)*K, (px - 3)*K, (py - 4)*K], fill=WHITE + (255,))
            low = 0.55 if down else (0.28 if who == 'jesus' else (0.2 if smirk and sgn == 1 else 0.12))
            lid = [(ex - 36, ey - 20), (ex + 36, ey - 20), (ex + 34, ey - 10 + 26*low), (ex, ey - 8 + 30*low), (ex - 34, ey - 10 + 26*low)]
            c.poly(lid, SKIN_W if who != 'mulher' else hexc('#c97f98'), jitter=0)
            line(c, [(ex - 36, ey - 8 + 26*low), (ex, ey - 12 + 30*low), (ex + 36, ey - 6 + 26*low)], 3.4)
            if who == 'mulher':                       # cílios
                for k in (-1, 0, 1):
                    line(c, [(ex + sgn*20 + k*8, ey - 10 + 26*low), (ex + sgn*28 + k*9, ey - 22 + 26*low)], 1.6)
            line(c, [(ex - 28, ey + 22), (ex, ey + 26), (ex + 28, ey + 20)], 1.1)
            if who == 'jesus':
                br = [(ex - sgn*36, ey - 36 + (6 if firm else 0)), (ex, ey - 42 + (6 if firm else 0)), (ex + sgn*38, ey - 42)]
            elif down:
                br = [(ex - sgn*38, ey - 44), (ex, ey - 50), (ex + sgn*38, ey - 66)]
            elif smirk and sgn == -1:                 # uma sobrancelha erguida: ironia
                br = [(ex - 38, ey - 62), (ex, ey - 74), (ex + 38, ey - 60)]
            elif expr == 'neutral' and who == 'mulher':   # desconfiada: pontas de dentro descem um pouco
                br = [(ex + sgn*36, ey - 52), (ex, ey - 50), (ex - sgn*32, ey - 40)]
            else:
                br = [(ex - 38, ey - 48), (ex, ey - 58), (ex + 38, ey - 50)]
        wbr = 9 if who in ('jesus', 'disc1') else 5
        c.ink(br, wbr, HAIR, taper=0.35, swell=0.2, wobble=0.2)
        c.ticks(min(br[0][0], br[2][0]), br[1][1] - 4, max(br[0][0], br[2][0]), br[1][1] + 6, 7, 6, 1.0, BLK)
    # vincos finos
    c.reseed(15)
    if who in ('jesus', 'disc1'):
        for k in (-1, 1):
            line(c, [(cx + k*60, cy + 52), (cx + k*86, cy + 60), (cx + k*112, cy + 52)], 1.0)
            line(c, [(cx + k*142, cy + 90), (cx + k*134, cy + 130), (cx + k*112, cy + 156)], 1.1)
    if who == 'mulher':
        for k in (-1, 1):
            line(c, [(cx + k*70, cy + 150), (cx + k*82, cy + 176)], 1.1)      # linhas do sorriso
    # nariz: o traço do lado da sombra e a narina
    c.reseed(20)
    ny = cy + 118 if who != 'disc1' else cy + 80
    big = {'jesus': 1.0, 'mulher': 0.8, 'disc1': 1.3, 'disc2': 1.15}[who]
    line(c, [(cx + 10, cy - 20), (cx + 16, ny - 60*big), (cx + 34*big, ny - 6), (cx + 26*big, ny + 12), (cx + 8, ny + 16)], 2.2)
    line(c, [(cx - 32*big, ny - 6), (cx - 38*big, ny + 8), (cx - 24*big, ny + 16), (cx - 6, ny + 14)], 1.8)
    line(c, [(cx - 12, cy - 10), (cx - 16, ny - 50*big)], 1.0)
    for nx in (cx - 18*big, cx + 16*big):
        c.d.ellipse([(nx - 6)*K, (ny + 6)*K, (nx + 6)*K, (ny + 12)*K], fill=BLK + (255,))
    # barba
    my = cy + 186 if who != 'disc1' else cy + 128
    c.reseed(30)
    if who == 'jesus':
        bd = [(cx - rx - 6, cy + 40), (cx - rx + 8, cy + 170), (cx - 150, cy + 272 + drop), (cx - 66, cy + 316 + drop), (cx, cy + 326 + drop),
              (cx + 66, cy + 316 + drop), (cx + 150, cy + 272 + drop), (cx + rx - 8, cy + 170), (cx + rx + 6, cy + 40),
              (cx + 150, cy + 130), (cx + 86, cy + 168), (cx + 40, my + 20), (cx, my + 24), (cx - 40, my + 20), (cx - 86, cy + 168), (cx - 150, cy + 130)]
        c.poly(bd, HAIR, jitter=0.4)
        for k in range(30):
            x = c.rng.uniform(cx - 160, cx + 160); y = c.rng.uniform(my + 30, cy + 300)
            c.ink([(x, y), (x + c.rng.uniform(-6, 6), y + c.rng.uniform(16, 28))], 1.4, HAIR_L, taper=0.4, swell=0.1)
        line(c, bd[:9], 2.4)
        mu = [(cx - 100, my - 6), (cx - 46, my - 30), (cx, my - 22), (cx + 46, my - 30), (cx + 100, my - 6), (cx + 56, my - 10), (cx, my - 14), (cx - 56, my - 10)]
        c.poly(mu, HAIR, jitter=0.2); line(c, mu, 1.8, closed=True)
    elif who == 'disc1':                              # barba preta cheia, cabeça careca
        bd = [(cx - rx - 4, cy + 10), (cx - rx + 4, cy + 120), (cx - 110, cy + 230), (cx, cy + 260), (cx + 110, cy + 230),
              (cx + rx - 4, cy + 120), (cx + rx + 4, cy + 10), (cx + 90, cy + 100), (cx, my + 22), (cx - 90, cy + 100)]
        c.poly(bd, BLK, jitter=0.4); line(c, bd[:7], 2.2)
        mu = [(cx - 80, my - 4), (cx - 36, my - 24), (cx + 36, my - 24), (cx + 80, my - 4), (cx, my - 10)]
        c.poly(mu, BLK, jitter=0.2)
    elif who == 'disc2':                              # barba rala de rapaz
        c.ticks(cx - 120, cy + 150, cx + 120, cy + 240, 40, 7, 1.1, BLK, angle=1.5)
    # boca
    if shock:
        m = c.ellipse_pts(cx, my + 16 + drop*0.5, 24, 30, 14); c.poly(m, MOUTH, jitter=0); line(c, m, 2.0, closed=True)
        t_ = c.ellipse_pts(cx, my + 32 + drop*0.5, 14, 7, 12); c.poly(t_, TONGUE, jitter=0)
    elif talk:
        m = c.ellipse_pts(cx, my + 8, 24, 13, 12); c.poly(m, MOUTH, jitter=0)
        c.poly([(cx - 16, my - 2), (cx + 16, my - 2), (cx + 14, my + 4), (cx - 14, my + 4)], WHITE, smooth=False, jitter=0)
        line(c, m, 2.0, closed=True)
    elif joy and who in ('mulher', 'disc2'):
        g = [(cx - 50, my - 4), (cx, my + 6), (cx + 50, my - 4), (cx + 30, my + 26), (cx, my + 34), (cx - 30, my + 26)]
        c.poly(g, MOUTH, jitter=0); c.poly([(cx - 40, my), (cx + 40, my), (cx + 36, my + 8), (cx - 36, my + 8)], WHITE, smooth=False, jitter=0)
        line(c, g, 2.0, closed=True)
    elif joy or (who == 'jesus' and expr in ('neutral', 'blink')):
        curve = 10 if joy else 4
        line(c, [(cx - 36, my - curve*0.4), (cx - 14, my + curve*0.6), (cx + 14, my + curve*0.6), (cx + 36, my - curve*0.4)], 2.4)
    elif smirk:
        line(c, [(cx - 30, my + 6), (cx + 6, my + 4), (cx + 36, my - 8)], 2.4)
    elif grief:
        line(c, [(cx - 32, my + 10), (cx, my + 2), (cx + 32, my + 10)], 2.4)
    else:
        line(c, [(cx - 32, my + 4), (cx, my + 2), (cx + 32, my + 6)], 2.4)
    if who == 'mulher' and not (shock or talk or joy):   # lábio de baixo
        lp = [(cx - 22, my + 8), (cx, my + 10), (cx + 22, my + 8), (cx + 12, my + 20), (cx - 12, my + 20)]
        c.poly(lp, LIPS, jitter=0); line(c, lp[2:] + [lp[0]], 1.2)
    # cabelo da frente / véu da frente
    c.reseed(40)
    if who == 'jesus':
        top = [(cx - rx - 26, 400), (cx - rx - 14, 250), (cx - 110, 160), (cx, 138), (cx + 110, 160), (cx + rx + 14, 250),
               (cx + rx + 26, 400), (cx + rx - 14, 360), (cx + rx - 30, 280), (cx + 80, 230), (cx + 14, 214), (cx, 226),
               (cx - 14, 214), (cx - 80, 230), (cx - rx + 30, 280), (cx - rx + 14, 360)]
        c.poly(top, HAIR, jitter=0.5); line(c, top, 2.2, closed=True)
        for sgn in (-1, 1):
            for k in range(7):
                a0 = 0.15 + k*0.11
                c.ink([(cx + sgn*(10 + k*6), 150 + k*6), (cx + sgn*(70 + k*14), 186 + k*12), (cx + sgn*(rx - 20 + k*6), 268 + k*18)],
                      1.5, HAIR_L, taper=0.5, swell=0.1)
        for k in range(3):                             # mechas que quebram o contorno
            x = cx - 60 + k*60
            line(c, [(x, 146 - abs(k - 1)*6), (x + 12, 122), (x + 26, 132)], 1.5)
    elif who == 'mulher':
        fr = [(cx - rx - 34, 420), (cx - rx - 20, 280), (cx - 110, 186), (cx, 164), (cx + 110, 186), (cx + rx + 20, 280),
              (cx + rx + 34, 420), (cx + rx + 6, 410), (cx + rx - 10, 300), (cx + 90, 252), (cx, 240), (cx - 90, 252), (cx - rx + 10, 300), (cx - rx - 6, 410)]
        c.poly(fr, VEIL, jitter=0.4); line(c, fr, 2.2, closed=True)
        c.poly([(cx - 96, 254), (cx, 242), (cx + 96, 254), (cx + 70, 270), (cx, 262), (cx - 70, 270)], HAIR, jitter=0.2)   # franja
        for k in range(5):
            line(c, [(cx - 120 + k*50, 200 + abs(k - 2)*6), (cx - 90 + k*50, 300 - abs(k - 2)*10)], 1.1, col=VEIL_L)
        c.ink([(cx - rx - 22, 330), (cx - 100, 250), (cx, 236), (cx + 100, 250), (cx + rx + 22, 330)], 7, OCHRE, taper=0.1, swell=0.05)  # faixa
        for sgn in (-1, 1):                           # brinco
            c.d.ellipse([(cx + sgn*(rx + 2) - 9)*K, (cy + 60)*K, (cx + sgn*(rx + 2) + 9)*K, (cy + 80)*K], outline=OCHRE + (255,), width=6)
    elif who == 'disc1':
        line(c, [(cx - 70, cy - 150), (cx - 20, cy - 162), (cx + 30, cy - 156)], 1.2)    # brilho da careca
    else:
        cap = [(cx - rx - 14, 360), (cx - rx - 6, 230), (cx - 90, 160), (cx, 146), (cx + 90, 160), (cx + rx + 6, 230), (cx + rx + 14, 360),
               (cx + rx - 10, 300), (cx + 60, 240), (cx - 60, 240), (cx - rx + 10, 300)]
        c.poly(cap, HAIR, jitter=0.6); line(c, cap, 2.0, closed=True)
        for k in range(14):
            x = cx - 140 + k*21
            c.ink([(x, 190 + (k % 3)*10), (x + 8, 214), (x - 4, 236)], 1.4, HAIR_L, taper=0.4)
    return c.im

# ================================================================ mãos grandes
def hand(c, x, y, ang, sc=1.0, kind='open', skin=None):
    """mão grande da referência: palma, 4 dedos com vinco, polegar. ang = direção dos dedos (rad)"""
    skin = skin or SKIN
    x += math.cos(ang)*84*sc; y += math.sin(ang)*84*sc      # a base da palma fica no punho
    ang = ang + math.pi       # (direção dos dedos: ver rot abaixo)
    palm = rot([(-34, 0), (34, 0), (38, 58), (26, 84), (-26, 84), (-38, 58)], ang - math.pi/2, x, y, sc)
    pts_f = []
    if kind == 'point':
        fingers = [(-20, 1.15, True)] + [(off, 0.45, False) for off in (-4, 12, 26)]
    elif kind == 'fist':
        fingers = [(off, 0.35, False) for off in (-24, -8, 8, 24)]
    else:
        fingers = [(off, L, True) for off, L in ((-27, 0.86), (-9, 1.0), (9, 0.96), (27, 0.78))]
    for off, L, ext in fingers:
        ln = 74*L
        f = rot([(off - 9, 4), (off - 9, -ln + 8), (off - 4, -ln), (off + 4, -ln), (off + 9, -ln + 8), (off + 9, 4)], ang - math.pi/2, x, y, sc)
        c.poly(f, skin, jitter=0.1); line(c, f[1:5], 1.6)
        line(c, [f[0], f[1]], 1.2); line(c, [f[4], f[5]], 1.2)
        if ext:
            m = rot([(off - 6, -ln*0.48), (off + 6, -ln*0.48)], ang - math.pi/2, x, y, sc); line(c, m, 0.9)
            n = rot([(off - 4, -ln + 10), (off, -ln + 4), (off + 4, -ln + 10)], ang - math.pi/2, x, y, sc); line(c, n, 0.8)
    c.poly(palm, skin, jitter=0.1); line(c, palm[1:], 1.8)
    th = rot([(-34, 30), (-70, 6), (-82, -22), (-66, -30), (-40, -6)], ang - math.pi/2, x, y, sc)
    c.poly(th, skin, jitter=0.1); line(c, th, 1.6, closed=True)
    line(c, rot([(-14, 40), (6, 52), (24, 38)], ang - math.pi/2, x, y, sc), 0.9)

# ================================================================ corpos (quadrinho: cabeça ~1/6,5 da altura)
NECK = (650, 220)          # onde o queixo encosta (cabeça presa)
HEAD_SC = 0.56             # escala da cabeça sobre o corpo

def limb(c, pts, w0, w1, col):
    """membro grosso por um caminho (ombro, cotovelo, punho): polígono com largura de w0 a w1"""
    n = len(pts); L, R = [], []
    for k, (x, y) in enumerate(pts):
        a = pts[min(k + 1, n - 1)]; b = pts[max(k - 1, 0)]
        dx, dy = a[0] - b[0], a[1] - b[1]; ln = math.hypot(dx, dy) or 1
        nx, ny = -dy/ln, dx/ln
        w = (w0 + (w1 - w0)*k/(n - 1))/2
        L.append((x + nx*w, y + ny*w)); R.append((x - nx*w, y - ny*w))
    poly = L + R[::-1]
    c.poly(poly, col, jitter=0.2); line(c, poly, 2.0, closed=True)
    return L, R

# poses: para cada lado (-1 = direita da figura, que fica à esquerda do quadro; 1 = esquerda) -> (cotovelo, punho, tipo de mão)
def pose_pts(pose, sgn, sx, sy, sw):
    if pose == 'offer' and sgn == -1:
        return (sx - 60, sy + 300), (sx - 250, sy + 360), 'open_up'
    if pose == 'pote_ombro' and sgn == 1:
        return (sx + 90, sy + 150), (sx + 40, sy - 70), 'hold'
    if pose == 'pote_peito':
        return (sx + sgn*30, sy + 330), (sx - sgn*sw*0.55, sy + 400), 'hold'
    if pose == 'bracos_abertos':
        return (sx + sgn*160, sy + 40), (sx + sgn*280, sy - 200), 'open'
    if pose == 'apontar' and sgn == 1:
        return (sx + 180, sy + 60), (sx + 380, sy + 40), 'point'
    if pose == 'pao' and sgn == -1:
        return (sx - 30, sy + 300), (sx + 120, sy + 470), 'hold'
    if pose == 'pao' and sgn == 1:
        return (sx + 20, sy + 300), (sx - 90, sy + 470), 'hold'
    if pose == 'corre':
        return (sx + sgn*40, sy + 300), (sx + sgn*10 + (120 if sgn == 1 else -60), sy + (430 if sgn == 1 else 520)), 'fist'
    if pose == 'sit_offer' and sgn == -1:
        return (sx - 60, sy + 300), (sx - 250, sy + 360), 'open_up'
    if pose.startswith('sit'):
        return (sx + sgn*50, sy + 330), (sx - sgn*40, sy + 640), 'open'
    return (sx + sgn*36, sy + 320), (sx + sgn*44, sy + 620), 'open'

SIZES = {   # ombro (meia largura), cintura, barra, comprimento da barra
    'jesus': (170, 128, 196, 1620), 'mulher': (124, 98, 176, 1640), 'disc1': (240, 230, 270, 1560), 'disc2': (132, 104, 160, 1610)}

def body(kind, pose='down'):
    """corpo de quadrinho (cabeça ~1/6,5 da altura). Desenha num quadro 900x1880, pescoço em NECK; devolve a imagem."""
    c = Canvas(1300, 1880, seed=21)
    cx = 650
    sw, ww, hw, hem = SIZES[kind]
    sit = pose.startswith('sit')
    if sit:                                           # sentado: joelhos para a frente, saia curta e larga
        hem, hw = 1260, hw*1.35
    sy = 290                                          # altura dos ombros
    wy = 900 if kind != 'disc1' else 860              # cintura
    tun = {'jesus': CREAM, 'mulher': OCHRE, 'disc1': GREY, 'disc2': hexc('#8a6a4e')}[kind]
    tun_d = {'jesus': CREAM_D, 'mulher': OCHRE_D, 'disc1': GREY_D, 'disc2': hexc('#6a4e38')}[kind]
    run = pose == 'corre'
    # pés e sandálias
    for sgn in (-1, 1):
        fx = cx + sgn*52 + (sgn*36 if run else 0); fy = hem + 40 - (50 if run and sgn == 1 else 0)
        c.poly([(fx - 22, fy - 70), (fx + 22, fy - 70), (fx + 24, fy + 40), (fx - 24, fy + 40)], SKIN, smooth=False, jitter=0.2)
        foot = [(fx - 30, fy + 20), (fx + 46*(-sgn if False else 1), fy + 30), (fx + 50, fy + 62), (fx - 32, fy + 62)]
        c.poly(foot, SKIN, jitter=0.2); line(c, foot, 1.6, closed=True)
        sole = [(fx - 36, fy + 60), (fx + 56, fy + 60), (fx + 58, fy + 76), (fx - 38, fy + 76)]
        c.poly(sole, LEATHER, smooth=False, jitter=0.2); line(c, sole, 1.5, closed=True, n=1)
        line(c, [(fx - 24, fy + 34), (fx + 30, fy + 54)], 3.2, col=LEATHER); line(c, [(fx - 20, fy), (fx + 20, fy)], 3.0, col=LEATHER)
        for k in range(4):
            c.d.ellipse([(fx + 10 + k*10 - 5)*K, (fy + 54)*K, (fx + 10 + k*10 + 5)*K, (fy + 62)*K], outline=BLK + (255,), width=2)
    # túnica: ombros, peito, cintura com cinto, saia que abre um pouco até a barra
    sk = 40 if run else 0
    t = [(cx - 60, sy - 70), (cx - sw*0.75, sy - 30), (cx - sw, sy + 20), (cx - sw*0.96, sy + 260), (cx - ww, wy),
         (cx - ww*1.02, wy + 80), (cx - hw + sk*0.3, hem), (cx + hw + sk, hem - sk*0.8), (cx + ww*1.02, wy + 80), (cx + ww, wy),
         (cx + sw*0.96, sy + 260), (cx + sw, sy + 20), (cx + sw*0.75, sy - 30), (cx + 60, sy - 70)]
    if kind == 'disc1':                               # barrigão de figurante
        t[4] = (cx - ww - 40, wy - 60); t[9] = (cx + ww + 40, wy - 60)
    c.poly(t, tun, jitter=0.3)
    c.poly([(cx + sw*0.35, sy - 40), (cx + sw, sy + 20), (cx + sw*0.96, sy + 260), (cx + ww, wy), (cx + ww*1.02, wy + 80),
            (cx + hw + sk, hem - sk*0.8), (cx + hw*0.4, hem), (cx + ww*0.3, wy)], tun_d, jitter=0.2)
    line(c, t, 2.4, closed=True)
    c.reseed(22)
    for k in range(6):                                # dobras da saia
        x0 = cx - ww*0.8 + k*ww*0.32
        line(c, [(x0, wy + 120 + (k % 3)*40), (x0 + (k - 2.5)*22, hem - 20 - (k % 2)*40)], 1.1)
    for k in range(3):                                # dobras do peito
        line(c, [(cx - sw*0.5 + k*sw*0.45, sy + 120), (cx - sw*0.42 + k*sw*0.4, sy + 300)], 1.0)
    if kind == 'mulher':
        c.dash_row([(cx - hw + 12, hem - 34), (cx + hw - 12, hem - 34)], gap=22, length=12, w=1.6, color=VEIL, angle_off=0.9)
        c.ink([(cx - hw + 6, hem - 60), (cx + hw - 6, hem - 60)], 5, VEIL, taper=0.05)
        p = [(cx - 110, 1260), (cx - 40, 1270), (cx - 46, 1350), (cx - 116, 1342)]
        c.poly(p, OCHRE_D, smooth=False, jitter=0.6); line(c, p, 1.3, closed=True)
        c.dash_row(p + [p[0]], gap=11, length=6, w=1.0, color=BLK, angle_off=1.57)
    if kind == 'disc2':
        p = [(cx + 30, 1100), (cx + 100, 1110), (cx + 94, 1190), (cx + 26, 1182)]
        c.poly(p, hexc('#a07a58'), smooth=False, jitter=0.6); line(c, p, 1.3, closed=True)
        c.dash_row(p + [p[0]], gap=11, length=6, w=1.0, color=BLK, angle_off=1.57)
    if kind == 'jesus':                               # manto vermelho atravessado: ombro esquerdo -> quadril direito, cai pela direita
        m = [(cx - sw, sy + 10), (cx - sw*0.55, sy - 40), (cx - 10, sy + 40), (cx + ww*0.8, wy - 40), (cx + ww + 20, wy + 60),
             (cx + hw + 16, hem - 40), (cx + hw - 50, hem - 10), (cx + ww*0.2, wy + 120), (cx - ww*0.3, wy - 80), (cx - sw*0.98, sy + 260)]
        c.poly(m, RED, jitter=0.3)
        c.poly([(cx + ww*0.3, wy - 20), (cx + ww + 20, wy + 60), (cx + hw + 16, hem - 40), (cx + hw - 50, hem - 10), (cx + ww*0.4, wy + 140)], RED_D, jitter=0.2)
        line(c, m, 2.3, closed=True)
        for k in range(4):
            line(c, [(cx - sw*0.7 + k*60, sy + 60 + k*70), (cx - ww*0.1 + k*64, wy + 40 + k*60)], 1.1)
    # cinto
    belt = {'jesus': SASH, 'mulher': VEIL, 'disc1': LEATHER, 'disc2': LEATHER}[kind]
    bw = ww + (40 if kind == 'disc1' else 6)
    b = [(cx - bw, wy - 24), (cx + bw, wy - 30), (cx + bw + 2, wy + 14), (cx - bw - 2, wy + 20)]
    c.poly(b, belt, smooth=False, jitter=0.3); line(c, b, 1.8, closed=True, n=1)
    line(c, [(cx + 30, wy + 10), (cx + 22, wy + 130)], 5, col=belt); line(c, [(cx + 52, wy + 10), (cx + 62, wy + 120)], 5, col=belt)
    # pescoço e gola (o queixo encosta aqui)
    nk = [(cx - 52, NECK[1] - 40), (cx + 52, NECK[1] - 40), (cx + 56, sy - 40), (cx - 56, sy - 40)]  # pescoço
    c.poly(nk, SKIN_SH, smooth=False, jitter=0); line(c, [nk[0], nk[3]], 1.8); line(c, [nk[1], nk[2]], 1.8)
    line(c, [(cx - 66, sy - 52), (cx, sy + 10), (cx + 66, sy - 52)], 2.2)
    # pote no ombro: atrás da mão, ao lado da cabeça (nunca na frente do rosto)
    if pose == 'pote_ombro':
        pj = pote(0.78)
        c.im.alpha_composite(pj, (int((cx + sw + 30)*K - pj.width/2), int((sy - 250)*K)))
    if pose == 'pote_peito':
        pj = pote(0.78)
        c.im.alpha_composite(pj, (int(cx*K - pj.width/2), int((sy + 190)*K)))
    # braços: manga larga até o antebraço, antebraço de pele, mão grande na ponta
    for sgn in (-1, 1):
        sx = cx + sgn*(sw - 16)
        (ex, ey), (wx, wy_), hk = pose_pts(pose, sgn, sx, sy + 10, sw)
        sleeve_end = (ex + (wx - ex)*0.55, ey + (wy_ - ey)*0.55)
        limb(c, [(sx, sy + 10), (ex, ey), sleeve_end], 88, 92, tun if not (kind == 'jesus' and sgn == -1) else RED)
        limb(c, [sleeve_end, (wx, wy_)], 48, 42, SKIN)
        ang = math.atan2(wy_ - ey, wx - ex)
        if hk == 'open_up':
            hand(c, wx, wy_, ang - 0.4, 1.15, 'open')
        elif hk == 'hold':
            hand(c, wx, wy_, ang, 1.1, 'fist')
        else:
            hand(c, wx, wy_, ang, 1.15, hk)
    if pose == 'pao':                                 # cesto com pães na frente da barriga
        bk = [(cx - 170, sy + 430), (cx + 170, sy + 430), (cx + 140, sy + 590), (cx - 140, sy + 590)]
        c.poly(bk, hexc('#a98a5a'), smooth=False, jitter=0.3); line(c, bk, 2.0, closed=True, n=1)
        for k in range(8):
            line(c, [(cx - 160 + k*44, sy + 440), (cx - 136 + k*38, sy + 580)], 1.0)
        for bx in (cx - 90, cx, cx + 90):
            br = c.ellipse_pts(bx, sy + 420, 50, 26, 12); c.poly(br, BREAD, jitter=0); line(c, br, 1.6, closed=True)
            line(c, [(bx - 18, sy + 414), (bx + 10, sy + 424)], 1.0)
    return c.im

@lru_cache(maxsize=None)
def pote(sc=1.0, tilt=0.0):
    """cântaro de barro de duas alças (o objeto que muda de sentido)"""
    c = Canvas(340, 460, seed=61)
    cx = 170
    jar = [(cx - 36, 40), (cx + 36, 40), (cx + 44, 80), (cx + 120, 170), (cx + 132, 270), (cx + 100, 380), (cx + 40, 430),
           (cx - 40, 430), (cx - 100, 380), (cx - 132, 270), (cx - 120, 170), (cx - 44, 80)]
    c.poly(jar, CLAY, jitter=0.3)
    c.poly([(cx + 40, 90), (cx + 120, 170), (cx + 132, 270), (cx + 100, 380), (cx + 40, 430), (cx + 60, 260)], CLAY_D, jitter=0.2)
    c.poly([(cx - 90, 180), (cx - 60, 170), (cx - 74, 300), (cx - 100, 300)], CLAY_L, jitter=0.2)
    line(c, jar, 2.4, closed=True)
    c.ink([(cx - 124, 230), (cx + 126, 230)], 6, CLAY_L, taper=0.05)
    c.dash_row([(cx - 118, 250), (cx + 120, 250)], gap=18, length=8, w=1.4, color=BLK, angle_off=0.9)
    for sgn in (-1, 1):                               # alças
        h = [(cx + sgn*44, 90), (cx + sgn*100, 80), (cx + sgn*112, 140), (cx + sgn*96, 150), (cx + sgn*88, 104), (cx + sgn*50, 110)]
        c.poly(h, CLAY, jitter=0.2); line(c, h, 1.8, closed=True)
    c.poly([(cx - 38, 30), (cx + 38, 30), (cx + 40, 46), (cx - 40, 46)], CLAY_D, smooth=False, jitter=0)
    line(c, [(cx - 40, 30), (cx + 40, 30)], 2.0)
    im = c.im
    if tilt: im = im.rotate(tilt, expand=True, resample=Image.BICUBIC)
    if sc != 1.0: im = im.resize((int(im.width*sc), int(im.height*sc)), Image.LANCZOS)
    return im

def figure(kind, expr='neutral', pose='down', light='dia'):
    """figura inteira: corpo + cabeça presa (o queixo encosta na gola), com a luz da cena por cima"""
    b = body(kind, pose)
    h = head(kind, expr)
    hs = HEAD_SC*(0.78 if kind == 'disc1' else 1.0)
    h2 = h.resize((int(h.width*hs), int(h.height*hs)), Image.LANCZOS)
    cx, cy, rx, ry, jaw = FACE[kind]
    chin = (cy + ry)*K*hs                            # queixo do rosto (sem barba)
    canvas = Image.new('RGBA', (b.width, b.height + 900), (0, 0, 0, 0))
    top = 700
    canvas.alpha_composite(b, (0, top))
    hx = int(NECK[0]*K - 350*K*hs)
    hy = int(top + NECK[1]*K - chin + 40*K*hs)
    canvas.alpha_composite(h2, (hx, hy))
    im = canvas.crop(canvas.getbbox())
    k = {'mulher': 0.92, 'disc2': 1.02, 'disc1': 0.97}.get(kind, 1.0)       # a samaritana é mais baixa que Jesus
    if k != 1.0: im = im.resize((int(im.width*k), int(im.height*k)), Image.LANCZOS)
    return luz(im, light)

def luz(fig, light):
    """luz da cena por cima da figura: quente do lado da fonte, fria do outro (warm_light do estilo)"""
    a = np.asarray(fig).astype(np.float32)
    h, w = a.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    if light == 'dia':          # sol alto, da esquerda
        g = np.clip(1.1 - (xx/w)*0.8 - (yy/h)*0.25, 0, 1)[..., None]
        warm = np.array([1.06, 0.98, 0.90], np.float32); cool = np.array([0.84, 0.86, 1.0], np.float32)
    else:                       # fim de tarde
        g = np.clip(1.15 - (xx/w)*0.9, 0, 1)[..., None]
        warm = np.array([1.10, 0.92, 0.80], np.float32); cool = np.array([0.80, 0.80, 0.96], np.float32)
    a[..., :3] = np.clip(a[..., :3]*(cool*(1 - g) + warm*g), 0, 255)
    return Image.fromarray(a.astype(np.uint8))

# ================================================================ cenário pintado: o poço de Jacó ao meio-dia
def noise(h, w, scale, seed):
    rng = np.random.default_rng(seed)
    sm = rng.normal(0, 1, (max(2, h//scale), max(2, w//scale))).astype(np.float32)
    return np.asarray(Image.fromarray(sm).resize((w, h), Image.BICUBIC))

def poco(sc=1.0):
    c = Canvas(900, 660, seed=71)
    cx = 450
    ring = c.ellipse_pts(cx, 200, 380, 110, 28)
    c.poly(ring, STONE, jitter=0.3)
    inner = c.ellipse_pts(cx, 200, 300, 78, 26); c.poly(inner, hexc('#1a1414'), jitter=0.2)
    c.poly(c.ellipse_pts(cx, 214, 120, 22, 18), hexc('#3b4f7a'), jitter=0)          # brilho da água lá no fundo
    line(c, ring, 2.4, closed=True); line(c, inner, 2.0, closed=True)
    front = [(cx + 380*math.cos(a), 200 + 110*math.sin(a)) for a in np.linspace(0, math.pi, 20)]
    wall = front + [(cx - 380, 200 + 300 + 110*math.sin(math.pi)), ] + [(cx + 380*math.cos(a), 500 + 110*math.sin(a)) for a in np.linspace(math.pi, 0, 20)]
    c.poly(wall, STONE, smooth=False, jitter=0.2)
    shade = [(cx + 380*math.cos(a), 200 + 110*math.sin(a)) for a in np.linspace(0, 0.9, 8)] + \
            [(cx + 380*math.cos(a), 500 + 110*math.sin(a)) for a in np.linspace(0.9, 0, 8)]
    c.poly(shade, STONE_D, smooth=False, jitter=0.2)
    c.reseed(72)
    for row in range(1, 4):                           # fiadas de pedra curvas
        yo = 200 + row*75
        pts = [(cx + 376*math.cos(a), yo + 110*math.sin(a)) for a in np.linspace(0.05, math.pi - 0.05, 22)]
        line(c, pts, 1.2)
        for k in range(1, 9):
            a = math.pi*k/9 + (row % 2)*0.17
            x = cx + 376*math.cos(a); y = yo + 110*math.sin(a)
            line(c, [(x, y), (x, y + 72)], 1.0)
    line(c, [(cx - 380, 200), (cx - 380, 500)], 2.4); line(c, [(cx + 380, 200), (cx + 380, 500)], 2.4)
    line(c, [(cx + 380*math.cos(a), 500 + 110*math.sin(a)) for a in np.linspace(0, math.pi, 24)], 2.4)
    line(c, ring, 2.4, closed=True); line(c, inner, 2.0, closed=True)
    im = c.im
    if sc != 1.0: im = im.resize((int(im.width*sc), int(im.height*sc)), Image.LANCZOS)
    return im

def cenario_poco(W=1080, H=1920):
    """meio-dia: céu claro e quente perto do sol, monte ao fundo, chão de terra batida, poeira e calor"""
    y = np.linspace(0, 1, H)[:, None, None]
    top_c = np.array([120, 162, 214], np.float32); hz = np.array([250, 222, 176], np.float32)
    sky = top_c*(1 - y**0.8) + hz*y**0.8
    a = np.broadcast_to(sky, (H, W, 3)).copy()
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    g = np.exp(-(((xx - W*0.72)/(W*0.35))**2 + ((yy - H*0.12)/(H*0.16))**2))[..., None]   # o sol a pino
    a = a*(1 - 0.8*g) + np.array([255, 246, 220], np.float32)*0.8*g
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA')
    d = ImageDraw.Draw(im, 'RGBA')
    # monte (Gerizim pela tradição), azulado pela distância
    ridge = [(0, 990), (90, 940), (170, 900), (240, 860), (300, 830), (360, 780), (430, 750), (480, 735), (540, 720),
             (600, 728), (650, 742), (720, 770), (800, 800), (880, 840), (960, 870), (1080, 905)]
    d.polygon(ridge + [(1080, 1100), (0, 1100)], fill=(156, 164, 200, 255))
    d.polygon([(540, 720), (600, 728), (650, 742), (720, 770), (800, 800), (880, 840), (960, 870), (1080, 905), (1080, 1100),
               (700, 1100), (640, 900)], fill=(130, 138, 182, 255))
    for k in range(9):                                 # ravinas
        x0 = 120 + k*110; y0 = 900 - 120*math.exp(-((x0 - 540)/300)**2)
        d.line([(x0, y0 + 20), (x0 + 30, y0 + 120), (x0 + 10, y0 + 200)], fill=(110, 118, 160, 200), width=3)
    d.line(ridge, fill=BLK + (170,), width=3)
    # campos e oliveiras ao longe
    d.polygon([(0, 1060), (1080, 1020), (1080, 1180), (0, 1200)], fill=(196, 170, 110, 255))
    rng = np.random.default_rng(5)
    for k in range(14):
        x = rng.uniform(0, W); yb = rng.uniform(1040, 1150); r = rng.uniform(22, 40)
        d.ellipse([x - r, yb - r*0.8, x + r, yb + r*0.5], fill=(112, 128, 82, 255), outline=BLK + (150,), width=2)
    # chão de terra batida, com sombra curta de meio-dia
    d.polygon([(0, 1180), (1080, 1150), (1080, H), (0, H)], fill=(222, 186, 140, 255))
    gr = Image.new('L', (W, H), 0); gd = ImageDraw.Draw(gr)
    for k in range(400):
        x = rng.uniform(0, W); yb = rng.uniform(1180, H); gd.ellipse([x - 3, yb - 1.5, x + 3, yb + 1.5], fill=int(rng.uniform(40, 120)))
    im.alpha_composite(Image.new('RGBA', (W, H), (150, 108, 72, 255)), (0, 0)) if False else None
    dots = Image.new('RGBA', (W, H), (150, 108, 72, 255)); dots.putalpha(gr); im.alpha_composite(dots)
    # névoa de calor e poeira na luz
    a = np.asarray(im.convert('RGB')).astype(np.float32)
    a += noise(H, W, 120, 1)[..., None]*3 + noise(H, W, 20, 2)[..., None]*1.5
    haze = np.exp(-((yy - 1080)/160)**2)[..., None]
    a = a*(1 - 0.18*haze) + np.array([250, 228, 196], np.float32)*0.25*haze
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA')

def acabamento(img, seed=0):
    """bloom suave e grão fino (sem o desalinhamento de cor do desenho antigo)"""
    a = np.asarray(img.convert('RGB')).astype(np.float32)
    bl = np.asarray(Image.fromarray(np.clip((a - 175)*2, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(20))).astype(np.float32)
    a = 255 - (255 - a)*(1 - 0.30*bl/255)
    a += np.random.default_rng(seed).normal(0, 4.0, a.shape[:2])[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

def cena_preview():
    """quadro de prova do cenário: o poço ao meio-dia, Jesus sentado na beira, a mulher chegando com o pote"""
    bg = cenario_poco()
    pw = poco(0.42)
    bg.alpha_composite(pw, (int(560 - pw.width/2), 1300))
    j = figure('jesus', 'neutral', 'offer')
    m = figure('mulher', 'neutral', 'pote_ombro')
    def put(img, fig, x, feet, h):
        s = h/fig.height; f = fig.resize((int(fig.width*s), int(fig.height*s)), Image.LANCZOS)
        img.alpha_composite(f, (int(x - f.width/2), int(feet - f.height)))
    sh = ImageDraw.Draw(bg, 'RGBA')
    for x, y, r in ((250, 1640, 140), (860, 1800, 130)):          # sombra curta de meio-dia
        sh.ellipse([x - r, y - 22, x + r, y + 22], fill=(120, 84, 70, 110))
    put(bg, j, 250, 1640, 980)
    put(bg, m, 860, 1800, 920)
    return acabamento(bg, 1)

# ================================================================ ficha
def label(d, xy, txt, size, col=BLK, anchor='mm', font=FONT):
    d.text(xy, txt, font=ImageFont.truetype(font, size), fill=col, anchor=anchor)

def main():
    SW, SH = 2400, 3640
    sheet = Image.new('RGB', (SW, SH), (240, 234, 226))
    d = ImageDraw.Draw(sheet)
    label(d, (60, 70), 'FICHA · A SAMARITANA (JOÃO 4)', 58, BLK, 'lm')
    label(d, (60, 130), 'Estilo referência · desenho feito em código · nenhuma imagem de IA', 34, hexc('#7d2c27'), 'lm', FONT8)
    label(d, (60, 182), 'Para o vídeo da lição "O que é adoração?" · corpo de quadrinho, tinta preta fina, pele rosa', 28, BLK, 'lm', FONT8)
    for i, (nome, col) in enumerate(PALETA):
        x = 1300 + i*150
        d.rounded_rectangle([x, 40, x + 124, 116], 14, fill=col, outline=BLK, width=3)
        label(d, (x + 62, 144), nome, 22, BLK)
    figs = [('jesus', 'neutral', 'offer', 'JESUS · NO POÇO', 'mão aberta: "me dê um\npouco de água"'),
            ('jesus', 'firm', 'down', 'JESUS · "SOU EU"', 'de pé, sereno;\nbonito e másculo'),
            ('mulher', 'neutral', 'pote_ombro', 'A SAMARITANA', 'véu azul, vestido ocre\nremendado, pote no ombro'),
            ('mulher', 'shock', 'pote_peito', 'A SAMARITANA · SUSTO', 'abraça o pote:\n"vá chamar o seu marido"'),
            ('mulher', 'joy', 'bracos_abertos', 'A SAMARITANA · SEM O POTE', '"Venham ver o homem\nque disse tudo"'),
            ('disc1', 'shock', 'pao', 'DISCÍPULO 1 (figurante)', 'enorme e careca,\nboca aberta, cesto de pão'),
            ('disc2', 'shock', 'down', 'DISCÍPULO 2 (figurante)', 'magro, rapaz,\nremendo na túnica')]
    rendered = [(figure(k, e, p), n, nt) for k, e, p, n, nt in figs]
    slots = [360, 300, 330, 330, 400, 380, 260]
    Hmax = 1250
    base_y = 1290
    x = 20
    sil = []
    fixed = min([1250/max(r[0].height for r in rendered)] + [sw/r[0].width for r, sw in zip(rendered, slots)])
    for (im, nome, nota), sw in zip(rendered, slots):
        f = fixed
        im2 = im.resize((int(im.width*f), int(im.height*f)), Image.LANCZOS)
        sheet.paste(im2, (x + (sw - im2.width)//2, base_y - im2.height), im2)
        label(d, (x + sw//2, base_y + 40), nome, 24, BLK)
        for k, ln in enumerate(nota.split('\n')):
            label(d, (x + sw//2, base_y + 78 + k*28), ln, 20, hexc('#7d2c27'), 'mm', FONT8)
        sil.append(im2); x += sw
    rows = [('jesus', 'JESUS', [('neutral', 'NEUTRO'), ('talk', 'FALANDO'), ('firm', '"SOU EU"'), ('blink', 'PISCA'), ('joy', 'SORRISO')]),
            ('mulher', 'A SAMARITANA', [('neutral', 'DESCONFIADA'), ('talk', 'FALANDO'), ('smirk', 'IRONIA'), ('shock', 'SUSTO'),
                                        ('grief', 'VERGONHA'), ('joy', 'ALEGRIA')])]
    for r, (who, nome, exs) in enumerate(rows):
        y0 = 1470 + r*560
        label(d, (60, y0 + 10), f'CABEÇAS · {nome}', 36, BLK, 'lm')
        for i, (e, en) in enumerate(exs):
            h = luz(head(who, e), 'dia'); h = h.crop(h.getbbox())
            f = 430/h.height; h = h.resize((int(h.width*f), 430), Image.LANCZOS)
            cxh = 220 + i*392
            sheet.paste(h, (cxh - h.width//2, y0 + 40), h)
            label(d, (cxh, y0 + 500), en, 26, BLK)
    # objetos, cenário e silhueta
    y0 = 2600
    label(d, (60, y0), 'OBJETOS', 36, BLK, 'lm')
    objs = [(pote(1.0), 'O POTE (fica no poço)'), (poco(1.0), 'O POÇO DE JACÓ'), (pote(1.0, 82), 'O POTE LARGADO')]
    xx = 60
    for im, nome in objs:
        f = 300/im.height; im = im.resize((int(im.width*f), 300), Image.LANCZOS)
        sheet.paste(im, (xx, y0 + 50), im); label(d, (xx + im.width//2, y0 + 380), nome, 22, BLK)
        xx += im.width + 60
    cp = cena_preview(); cw = 440; cp2 = cp.resize((cw, int(cp.height*cw/cp.width)), Image.LANCZOS)
    sheet.paste(cp2, (SW - cw - 60, y0 - 20))
    label(d, (SW - cw//2 - 60, y0 - 50), 'CENÁRIO 1 · O POÇO AO MEIO-DIA', 22, BLK)
    xs = 1300
    label(d, (xs, y0), 'SILHUETA (64 px, ampliada 3x)', 24, BLK, 'lm')
    for i, im in enumerate(sil):
        a = im.getchannel('A')
        s = Image.new('RGBA', im.size, BLK + (255,)); s.putalpha(a)
        f = 64/im.height; s = s.resize((max(1, int(im.width*f)), 64), Image.LANCZOS)
        big = s.resize((s.width*3, s.height*3), Image.NEAREST)
        sheet.paste(big, (xs + (i % 4)*140, y0 + 40 + (i//4)*210), big)
    label(d, (60, SH - 60), 'Íris castanha em Jesus e na samaritana (personagens do Oriente Médio); a referência usa íris azul. Decisão do editor.',
          24, hexc('#7d2c27'), 'lm', FONT8)
    out = os.path.join(OUT, 'ficha_elenco_samaritana.png')
    sheet.save(out)
    sheet.resize((SW//2, SH//2), Image.LANCZOS).save(os.path.join(OUT, 'ficha_samaritana_preview.png'))
    cp.save(os.path.join(OUT, 'cena_poco_preview.png'))
    print(out)

if __name__ == '__main__':
    main()
