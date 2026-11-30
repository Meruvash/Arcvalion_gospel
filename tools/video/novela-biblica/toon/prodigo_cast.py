"""Ficha do elenco: O filho que voltou (Lucas 15). Tudo desenhado em código com o kit de tinta."""
import math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from kit import Canvas, INK, FINE, hexc, hard_shadow, mask_with, catmull, K

OUT = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(OUT, 'fonts/package/files/nunito-latin-900-normal.woff')
FONT8 = os.path.join(OUT, 'fonts/package/files/nunito-latin-800-normal.woff')
S = 1.0

# paleta travada: azul, pele, creme, ouro, vermelho (+ tons)
BLUE, BLUE_D = hexc('#5b6fd6'), hexc('#3e4fb0')
SKIN, SKIN_D, SKIN_L = hexc('#ef7a5a'), hexc('#c3533f'), hexc('#ffab8c')
PALE, PALE_D = hexc('#f4e5c2'), hexc('#d8c49a')
GOLD, GOLD_D = hexc('#e3a83a'), hexc('#b07d22')
RED, RED_D = hexc('#c63d2f'), hexc('#962a20')
LILAC = hexc('#dccbf2'); MOUTH = hexc('#3a0f0a'); TONGUE = hexc('#d9675a')
SHADE = (0.72, 0.68, 0.97)

PALETA = [('AZUL', BLUE), ('PELE', SKIN), ('CREME', PALE), ('OURO', GOLD), ('VERMELHO', RED)]

# ================================================================ cabeças
def head(who, expr):
    c = Canvas(600, 720, seed=7)
    shock, joy, grief, blink = expr == 'shock', expr == 'joy', expr == 'grief', expr == 'blink'
    if who == 'filho':
        cx, cy, rx, ry, jowl, lump = 300, 360, 160, 245, 6, 0.07     # cabeça comprida e estreita, queixo fino
    elif who == 'pai':
        cx, cy, rx, ry, jowl, lump = 300, 350, 215, 225, 30, 0.05    # cabeça larga, papada
    else:  # empregado
        cx, cy, rx, ry, jowl, lump = 300, 370, 200, 190, 18, 0.06    # redonda e baixa
    drop = 58 if shock else 0

    def hp():
        c.reseed(2)
        pts = []
        for i in range(22):
            a = 2*math.pi*i/22 - math.pi/2
            r = 1 + c.rng.uniform(-lump, lump)
            x = cx + rx*r*math.cos(a); y = cy + ry*r*math.sin(a)
            s = math.sin(a)
            if s > 0.25:
                x += math.copysign(jowl*s, math.cos(a)); y += drop*max(0, s)**3
                if who == 'filho':   # queixo pontudo
                    x -= math.cos(a)*40*s**4
            pts.append((x, y))
        return pts

    # orelhas (filho: orelhas de abano, a marca dele junto com o cabelo)
    big = 1.6 if who == 'filho' else 1.0
    for sgn in (-1, 1):
        ex = cx + sgn*(rx - 4)
        c.reseed(3 + sgn)
        ear = [(ex, 330), (ex + sgn*38*big, 318), (ex + sgn*48*big, 360), (ex + sgn*30*big, 410), (ex, 412)]
        c.poly(ear, SKIN); c.ink(ear, 3.2)
        c.ink([(ex + sgn*14*big, 340), (ex + sgn*28*big, 365), (ex + sgn*14*big, 392)], 1.8, FINE)

    pts = hp()
    c.reseed(4); c.poly(pts, SKIN)
    mask = Canvas(600, 720); mask.reseed(4); mask.poly(pts, SKIN)
    sh = Canvas(600, 720); sh.reseed(5)
    sh.poly([(cx + 20, 360), (cx + 70, 440), (cx + 68, 500), (cx + 28, 510)], SKIN_D)    # sombra do nariz
    sh.poly([(60, 200), (540, 200), (540, 300), (60, 300)], SKIN_D, smooth=False)       # sombra do cabelo/pano
    c.im.alpha_composite(mask_with(sh.im, mask.im))
    hl = Canvas(600, 720); hl.reseed(6)
    hl.poly([(cx - 120, 430), (cx - 88, 422), (cx - 82, 440), (cx - 112, 448)], SKIN_L)
    c.im.alpha_composite(mask_with(hl.im, mask.im))
    c.reseed(8)
    c.dots(cx - 150, 420, cx - 60, 500, 22, 1.3, FINE, 140)
    c.dots(cx + 60, 420, cx + 150, 500, 22, 1.3, FINE, 140)
    c.reseed(9); c.ink(pts, 4.4, closed=True)

    # rugas da idade (pai: muitas; filho: nenhuma; empregado: poucas)
    c.reseed(10)
    if who == 'pai':
        for yy in (288, 300, 312):
            c.ink([(cx - 70, yy), (cx, yy - 5), (cx + 70, yy)], 1.7, FINE)
        for sgn in (-1, 1):
            for k in range(3):   # pés de galinha
                c.ink([(cx + sgn*118, 380 + k*10), (cx + sgn*142, 372 + k*14)], 1.4, FINE)
    elif who == 'empregado':
        c.ink([(cx - 40, 300), (cx + 40, 300)], 1.5, FINE)

    # ---- olhos
    ey = 392 if who != 'empregado' else 400
    sep = 66 if who == 'filho' else 78
    for sgn in (-1, 1):
        ex = cx + sgn*sep
        c.reseed(40 + sgn)
        c.ink([(ex - 22, ey + 24), (ex, ey + 30), (ex + 22, ey + 24)], 1.5, FINE)          # bolsa 1
        if who == 'pai':
            c.ink([(ex - 20, ey + 35), (ex, ey + 41), (ex + 20, ey + 35)], 1.3, FINE)      # bolsa 2 (idade)
        if shock:
            d = c.ellipse_pts(ex, ey, 32, 34, 14); c.poly(d, LILAC); c.ink(d, 3.2, closed=True)
            c.d.ellipse([(ex - 3)*K, (ey - 1)*K, (ex + 3)*K, (ey + 5)*K], fill=INK + (255,))
        elif blink:
            c.poly([(ex - 24, ey - 6), (ex + 24, ey - 6), (ex + 22, ey + 6), (ex - 22, ey + 6)], SKIN_D)
            c.ink([(ex - 25, ey + 1), (ex, ey + 8), (ex + 25, ey + 1)], 5, INK)
        elif joy:
            c.ink([(ex - 24, ey + 6), (ex, ey - 12), (ex + 24, ey + 6)], 5.5, INK)         # olho espremido de riso
            c.ink([(ex + sgn*28, ey - 4), (ex + sgn*40, ey - 10)], 1.4, FINE)
            c.ink([(ex + sgn*28, ey + 4), (ex + sgn*40, ey + 8)], 1.4, FINE)
        else:
            e = c.ellipse_pts(ex, ey, 24, 17, 12); c.poly(e, LILAC); c.ink(e, 1.6, FINE, closed=True)
            pdy = 8 if grief else 3
            c.d.ellipse([(ex - 8)*K, (ey + pdy - 8)*K, (ex + 8)*K, (ey + pdy + 8)*K], fill=INK + (255,))
            c.d.ellipse([(ex - 5)*K, (ey + pdy - 6)*K, (ex - 2)*K, (ey + pdy - 3)*K], fill=PALE + (255,))
            low = 0.45 if grief else 0.0
            lid = [(ex - 28, ey - 24), (ex + 28, ey - 24), (ex + 26, ey - 16 + 30*low), (ex, ey - 14 + 34*low), (ex - 26, ey - 16 + 30*low)]
            c.poly(lid, SKIN_D)
            c.ink([(ex - 27, ey - 15 + 30*low), (ex, ey - 13 + 34*low), (ex + 27, ey - 15 + 30*low)], 5.5, INK)
            if grief:   # lágrima
                tr = [(ex + sgn*10, ey + 22), (ex + sgn*16, ey + 40), (ex + sgn*10, ey + 50), (ex + sgn*4, ey + 40)]
                c.poly(tr, hexc('#bcd3ef')); c.ink(tr, 1.4, FINE, closed=True)
        # sobrancelha
        if who == 'pai':
            col, wb = PALE, 13
        else:
            col, wb = INK, 10
        if shock:
            br = [(ex - 34, ey - 50), (ex, ey - 72), (ex + 34, ey - 54)]
        elif grief:
            br = [(ex - sgn*34, ey - 40), (ex, ey - 46), (ex + sgn*34, ey - 66)]   # pontas de dentro sobem
        elif joy:
            br = [(ex - 32, ey - 46), (ex, ey - 58), (ex + 32, ey - 46)]
        else:
            br = [(ex - 32, ey - 40), (ex, ey - 47), (ex + 32, ey - 40)]
        c.ink(br, wb, col if who != 'pai' else INK, taper=0.3)
        if who == 'pai':    # sobrancelha branca e farta por cima do traço
            c.ink(br, wb - 5, PALE, taper=0.3)
            c.ticks(br[0][0], br[1][1] - 6, br[2][0], br[1][1] + 6, 6, 8, 1.2, FINE)

    # ---- nariz
    c.reseed(60)
    if who == 'filho':     # nariz comprido e fino, ponta pra baixo
        nose = [(cx - 12, 380), (cx - 16, 450), (cx - 26, 500), (cx - 8, 520), (cx + 18, 512), (cx + 22, 470), (cx + 12, 380)]
    elif who == 'pai':     # nariz grande e adunco
        nose = [(cx - 16, 375), (cx - 26, 430), (cx - 52, 478), (cx - 40, 512), (cx, 522), (cx + 40, 510), (cx + 46, 476), (cx + 24, 430), (cx + 16, 375)]
    else:                  # nariz de batata
        nose = [(cx - 14, 400), (cx - 40, 452), (cx - 46, 492), (cx, 512), (cx + 46, 492), (cx + 40, 452), (cx + 14, 400)]
    c.poly(nose, SKIN); c.poly([(cx - 30, 470), (cx - 16, 460), (cx - 10, 482), (cx - 26, 492)], SKIN_L)
    c.ink(nose, 3.6)
    for nx in (cx - 16, cx + 16):
        nb = c.ellipse_pts(nx, 506, 8, 5, 8); c.poly(nb, INK)

    # ---- barba do pai (branca, farta, borda farpada), por baixo da boca
    mouth_y = 568 + (0 if who != 'empregado' else -6)
    if who == 'pai':
        c.reseed(70)
        bd = [(cx - 150, 470), (cx - 120, 540), (cx - 110, 620 + drop), (cx - 70, 700 + drop), (cx, 715 + drop),
              (cx + 70, 700 + drop), (cx + 110, 620 + drop), (cx + 120, 540), (cx + 150, 470), (cx + 100, 560), (cx, 590), (cx - 100, 560)]
        c.poly(bd, PALE)
        edge = catmull(bd[:9], 6)
        for i in range(0, len(edge) - 1, 3):      # farpas
            x, y = edge[i]
            c.ink([(x, y), (x + c.rng.uniform(-8, 8), y + 14)], 2.0, INK, taper=0.4)
        c.ink(bd[:9], 3.2)
        c.dash_row([(cx - 100, 600), (cx, 640), (cx + 100, 600)], gap=12, length=10, w=1.4, color=PALE_D, angle_off=1.3)
        c.dash_row([(cx - 80, 650), (cx, 685), (cx + 80, 650)], gap=12, length=10, w=1.4, color=PALE_D, angle_off=1.3)
        # bigode branco
        mu = [(cx - 110, 548), (cx - 50, 520), (cx, 532), (cx + 50, 520), (cx + 110, 548), (cx + 60, 556), (cx, 548), (cx - 60, 556)]
        c.poly(mu, PALE); c.ink(mu, 2.6, closed=True)
        mouth_y = 588
    if who == 'filho' and expr in ('grief',):
        c.ticks(cx - 90, 540, cx + 90, 600, 26, 5, 1.1, INK, angle=1.5)        # barba por fazer

    # ---- boca
    c.reseed(80)
    my = mouth_y
    if shock:
        my += 22
        lip = c.ellipse_pts(cx, my, 54, 58, 16); c.poly(lip, SKIN_D)
        inner = c.ellipse_pts(cx, my + 4, 44, 48, 16); c.poly(inner, MOUTH)
        for i in range(5):
            tx = cx - 36 + i*14.5
            t = [(tx, my - 36), (tx + 13, my - 36), (tx + 12, my - 22), (tx + 6, my - 19), (tx + 1, my - 22)]
            c.poly(t, PALE, smooth=False, jitter=0.2); c.ink(t, 1.3, closed=True)
        for i in range(4):
            tx = cx - 28 + i*14
            t = [(tx, my + 42), (tx + 12, my + 42), (tx + 12, my + 30), (tx + 6, my + 27), (tx, my + 30)]
            c.poly(t, PALE, smooth=False, jitter=0.2); c.ink(t, 1.3, closed=True)
        tg = c.ellipse_pts(cx, my + 24, 28, 13, 12); c.poly(tg, TONGUE)
        c.ink(lip, 3.2, closed=True)
    elif joy:
        grin = [(cx - 78, my - 10), (cx - 40, my + 4), (cx, my + 8), (cx + 40, my + 4), (cx + 78, my - 10),
                (cx + 52, my + 40), (cx, my + 58), (cx - 52, my + 40)]
        c.poly(grin, MOUTH)
        gum = [(cx - 70, my - 6), (cx + 70, my - 6), (cx + 62, my + 6), (cx - 62, my + 6)]
        c.poly(gum, SKIN_D, smooth=False)
        for i in range(8):
            tx = cx - 60 + i*15
            t = [(tx, my + 2), (tx + 14, my + 2), (tx + 13, my + 18), (tx + 7, my + 21), (tx + 1, my + 18)]
            c.poly(t, PALE, smooth=False, jitter=0.2); c.ink(t, 1.2, closed=True)
        tg = c.ellipse_pts(cx, my + 40, 30, 11, 10); c.poly(tg, TONGUE)
        c.ink(grin, 3.4, closed=True)
        for sgn in (-1, 1):   # bochechas sobem
            c.ink([(cx + sgn*90, my - 30), (cx + sgn*104, my - 4)], 2.2, FINE)
    elif grief:
        c.ink([(cx - 46, my + 14), (cx - 20, my), (cx + 20, my), (cx + 46, my + 14)], 3.6)
        c.ink([(cx - 14, my + 14), (cx + 14, my + 14)], 1.6, FINE)
    elif expr == 'talk':          # boca entreaberta, falando (olhos neutros)
        mo = c.ellipse_pts(cx, my + 10, 30, 20, 12); c.poly(mo, MOUTH)
        c.poly([(cx - 22, my - 2), (cx + 22, my - 2), (cx + 20, my + 6), (cx - 20, my + 6)], PALE, smooth=False)
        tg = c.ellipse_pts(cx, my + 22, 16, 7, 10); c.poly(tg, TONGUE)
        c.ink(mo, 3.0, closed=True)
    else:
        c.ink([(cx - 40, my), (cx, my + 6), (cx + 40, my - 2)], 3.4)
    # ---- cabelo / pano
    c.reseed(90)
    if who == 'filho':     # cabelo preto crespo em tufo (marca)
        tuft = []
        for i in range(26):
            a = math.pi + math.pi*i/25
            r = 1 + (0.16 if i % 2 else -0.02)
            tuft.append((cx + (rx + 30)*r*math.cos(a), 250 + 150*r*math.sin(a)))
        tuft += [(cx + rx + 20, 300), (cx + rx - 10, 330), (cx + 60, 270), (cx, 290), (cx - 60, 270), (cx - rx + 10, 330), (cx - rx - 20, 300)]
        c.poly(tuft, INK, smooth=False, jitter=1.5)
        for k in range(14):
            x = c.rng.uniform(cx - 140, cx + 140); y = c.rng.uniform(140, 250)
            c.ink([(x, y), (x + 8, y - 8), (x + 16, y)], 1.6, hexc('#4a2a22'))
    elif who == 'pai':     # pano de cabeça creme com listras azuis, caindo dos lados
        cl = [(cx - rx - 30, 470), (cx - rx - 10, 300), (cx - 120, 170), (cx, 140), (cx + 120, 170), (cx + rx + 10, 300),
              (cx + rx + 30, 470), (cx + rx - 6, 470), (cx + rx - 20, 320), (cx + 120, 262), (cx, 250), (cx - 120, 262), (cx - rx + 20, 320), (cx - rx + 6, 470)]
        c.poly(cl, PALE); c.ink(cl, 3.4, closed=True)
        for off in (-12, 12):
            c.ink([(cx - rx - 22 + off*0.3, 460), (cx - rx - 4 + off*0.3, 310), (cx - 120 + off, 186 + abs(off)), (cx + off, 158 + abs(off)),
                   (cx + 120 + off, 186 + abs(off)), (cx + rx + 4, 310), (cx + rx + 22, 460)], 5, BLUE, taper=0.15)
        cord = [(cx - rx + 20, 262), (cx, 240), (cx + rx - 20, 262), (cx + rx - 20, 286), (cx, 266), (cx - rx + 20, 286)]
        c.poly(cord, INK)
    else:                  # careca com faixa azul na testa
        c.reseed(91)
        band = [(cx - rx + 6, 300), (cx, 286), (cx + rx - 6, 300), (cx + rx - 4, 330), (cx, 318), (cx - rx + 4, 330)]
        c.poly(band, BLUE); c.ink(band, 2.6, closed=True)
        c.ticks(cx - 120, 200, cx + 120, 270, 10, 6, 1.2, FINE, angle=1.5)
        c.d.ellipse([(cx + 40)*K, (220)*K, (cx + 70)*K, (236)*K], fill=SKIN_L + (255,))   # brilho da careca
    im = hard_shadow(c.im, ((cx + 70)*K, 60*K), ((cx + 170)*K, 720*K), SHADE, side=-1)
    return im

# ================================================================ mãos e corpos
def hand(c, x, y, ang, lit=True, ring=False, sc=1.0, seed=0):
    c.reseed(500 + seed)
    tone = SKIN if lit else SKIN_D
    ca, sa = math.cos(ang), math.sin(ang)
    R = lambda px, py: (x + (px*ca - py*sa)*sc, y + (px*sa + py*ca)*sc)
    palm = [R(-24, -4), R(-22, 26), R(0, 34), R(22, 26), R(26, -4), R(0, -12)]
    c.poly(palm, tone); c.ink(palm, 2.6, closed=True)
    for i, off in enumerate([-17, -6, 5, 15]):
        L = [24, 30, 28, 20][i]
        f = [R(off - 5.5, 26), R(off - 5.5, 26 + L), R(off, 30 + L), R(off + 5.5, 26 + L), R(off + 5.5, 26)]
        c.poly(f, tone, jitter=0.2); c.ink(f, 2.0, closed=True)
        c.ink([R(off - 3, 22 + L), R(off, 25 + L), R(off + 3, 22 + L)], 2.0, FINE, taper=0.4)   # unha curta
        c.ink([R(off - 3.5, 26 + L*0.45), R(off + 3.5, 26 + L*0.45)], 1.1, FINE)               # vinco
        if ring and i == 3:
            rp = [R(off - 6.5, 26 + L*0.25), R(off + 6.5, 26 + L*0.25), R(off + 6.5, 26 + L*0.42), R(off - 6.5, 26 + L*0.42)]
            c.poly(rp, GOLD, smooth=False); c.ink(rp, 1.6, closed=True)
            c.d.ellipse([R(off, 26 + L*0.33)[0]*K - 4, R(off, 26 + L*0.33)[1]*K - 4, R(off, 26 + L*0.33)[0]*K + 4, R(off, 26 + L*0.33)[1]*K + 4], fill=(255, 250, 230, 255))
    th = [R(-22, 4), R(-36, 14), R(-40, 28), R(-32, 30), R(-24, 20)]
    c.poly(th, tone); c.ink(th, 2.0, closed=True)

def scroll_row(c, x0, x1, y, step=34, col=FINE):
    for i, hx in enumerate(np.arange(x0, x1, step)):
        c.reseed(800 + i)
        sp = [(hx + 9*math.cos(a)*a/6, y + 6*math.sin(a)*a/6) for a in np.linspace(0, 10, 12)]
        c.ink(sp, 1.3, col, taper=0.4)

def body(kind, reach=False):
    """corpo de frente. pescoço em (350, 90). devolve (imagem, altura útil)"""
    c = Canvas(700, 1120, seed=20)
    cx = 350
    if kind in ('filho_rico', 'filho_trapo', 'filho_festa'):
        sw, hw, hem = 120, 135, 880     # magro
    elif kind == 'pai':
        sw, hw, hem = 230, 270, 1000    # enorme
    else:
        sw, hw, hem = 170, 190, 700     # baixo e atarracado
    foot_y = hem + (110 if kind != 'empregado' else 90)
    # pernas e pés
    for sgn in (-1, 1):
        lx = cx + sgn*(hw*0.32)
        c.reseed(10 + sgn)
        leg = [(lx - 20, hem - 10), (lx + 20, hem - 10), (lx + 18, foot_y - 20), (lx - 18, foot_y - 20)]
        c.poly(leg, SKIN_D); c.ink(leg, 2.6, closed=True)
        foot = [(lx - 26, foot_y - 26), (lx + 26, foot_y - 26), (lx + 40 * sgn if sgn > 0 else lx + 30, foot_y), (lx - 30 if sgn > 0 else lx - 40, foot_y)]
        c.poly(foot, SKIN); c.ink(foot, 2.6, closed=True)
        if kind == 'filho_trapo':     # descalço, sujo
            c.dots(lx - 26, foot_y - 26, lx + 26, foot_y, 8, 1.6, hexc('#6a4a32'), 220)
            for k in range(3):
                c.ink([(lx - 18 + k*14, foot_y - 4), (lx - 14 + k*14, foot_y)], 1.2, FINE)
        else:                          # sandálias
            sole = [(lx - 36, foot_y - 4), (lx + 36, foot_y - 4), (lx + 38, foot_y + 10), (lx - 38, foot_y + 10)]
            c.poly(sole, GOLD_D if kind == 'filho_festa' else PALE_D, smooth=False); c.ink(sole, 2.0, closed=True)
            c.ink([(lx - 18, foot_y - 24), (lx + 18, foot_y - 4)], 3, RED_D if kind == 'filho_festa' else GOLD_D)
            c.ink([(lx + 18, foot_y - 24), (lx - 18, foot_y - 4)], 3, RED_D if kind == 'filho_festa' else GOLD_D)
    # túnica
    tunic_col = {'filho_rico': RED, 'filho_trapo': PALE_D, 'filho_festa': GOLD, 'pai': BLUE, 'empregado': PALE}[kind]
    c.reseed(30)
    if kind == 'filho_trapo':   # barra rasgada em zigue-zague
        tun = [(cx - sw, 140), (cx - hw*0.9, 400), (cx - hw, hem - 120)]
        zig = []
        for i in range(11):
            x = cx - hw + 2*hw*i/10
            zig.append((x, hem - 120 + (40 if i % 2 else -10) + c.rng.uniform(-10, 10)))
        tun = tun + zig + [(cx + hw*0.9, 400), (cx + sw, 140)]
        c.poly(tun, tunic_col, smooth=False, jitter=1.2)
    else:
        belly = 1.25 if kind == 'pai' else (1.1 if kind == 'empregado' else 1.0)
        tun = [(cx - sw, 140), (cx - hw*belly, 420), (cx - hw*1.02, hem - 40), (cx - hw*0.9, hem), (cx, hem + 12),
               (cx + hw*0.9, hem), (cx + hw*1.02, hem - 40), (cx + hw*belly, 420), (cx + sw, 140), (cx, 110)]
        c.poly(tun, tunic_col)
    # textura do tecido
    c.reseed(31)
    if kind == 'filho_rico':     # xadrez fino dourado
        for yy in range(170, hem - 20, 40):
            c.dash_row([(cx - hw + 10, yy), (cx, yy + 6), (cx + hw - 10, yy)], gap=18, length=8, w=1.6, color=GOLD, angle_off=1.57)
    elif kind == 'filho_festa':  # brocado com medalhões
        for yy in range(200, hem - 60, 110):
            for xx in np.arange(cx - hw + 50, cx + hw - 30, 90):
                m = c.ellipse_pts(xx, yy, 18, 16, 10); c.poly(m, RED); c.ink(m, 1.6, closed=True)
                c.d.ellipse([(xx - 4)*K, (yy - 4)*K, (xx + 4)*K, (yy + 4)*K], fill=GOLD + (255,))
    elif kind == 'filho_trapo':  # remendos costurados e sujeira
        for (px, py, w, h) in ((cx - 60, 420, 70, 60), (cx + 40, 620, 60, 50)):
            p = [(px, py), (px + w, py + 4), (px + w - 4, py + h), (px + 2, py + h - 4)]
            c.poly(p, PALE, smooth=False, jitter=1.0); c.ink(p, 1.6, closed=True)
            c.dash_row(p + [p[0]], gap=10, length=7, w=1.2, color=INK, angle_off=1.57)
        c.dots(cx - hw, 300, cx + hw, hem - 120, 40, 2.0, hexc('#8a6a48'), 200)
    elif kind == 'pai':          # listras de lã em fileiras de tracinhos
        for yy in range(180, hem - 40, 34):
            c.dash_row([(cx - hw, yy), (cx, yy + 8), (cx + hw, yy)], gap=13, length=7, w=1.3, color=BLUE_D, angle_off=1.4)
    c.reseed(32); c.ink(tun, 4.2, closed=kind != 'filho_trapo')
    # barra / borda
    if kind in ('filho_rico', 'filho_festa'):
        hb = [(cx - hw*0.98, hem - 54), (cx, hem - 40), (cx + hw*0.98, hem - 54), (cx + hw*0.92, hem - 4), (cx, hem + 10), (cx - hw*0.92, hem - 4)]
        c.poly(hb, GOLD if kind == 'filho_rico' else RED); c.ink(hb, 2.4, closed=True)
        scroll_row(c, cx - hw + 30, cx + hw - 20, hem - 26)
    # manto
    c.reseed(40)
    if kind == 'pai':            # manto creme por cima, com faixas azuis e franjas nas pontas
        mt = [(cx - sw - 10, 140), (cx - hw*1.3, 460), (cx - hw*1.2, hem - 140), (cx - hw*0.5, hem - 80), (cx - 40, 300), (cx, 150)]
        mt2 = [(cx + sw + 10, 140), (cx + hw*1.3, 460), (cx + hw*1.2, hem - 140), (cx + hw*0.5, hem - 80), (cx + 40, 300), (cx, 150)]
        for m in (mt, mt2):
            c.poly(m, PALE); c.ink(m, 3.4, closed=True)
            x2, y2 = m[3]; x1, y1 = m[2]
            for t in (0.25, 0.6):
                c.ink([(x1 + (x2 - x1)*t - 20, y1 + (y2 - y1)*t - 50), (x1 + (x2 - x1)*t + 20, y1 + (y2 - y1)*t - 40)], 6, BLUE, taper=0.1)
            for t in np.linspace(0, 1, 7):        # franjas (tzitzit)
                fx, fy = x1 + (x2 - x1)*t, y1 + (y2 - y1)*t
                c.ink([(fx, fy), (fx + 2, fy + 34)], 1.6, INK, taper=0.3)
    elif kind == 'filho_rico':   # manto azul num ombro
        mt = [(cx - sw - 6, 140), (cx - hw*1.15, 420), (cx - hw*1.05, 760), (cx - hw*0.6, 700), (cx + 30, 320), (cx + sw, 150), (cx, 130)]
        c.poly(mt, BLUE); c.ink(mt, 3.2, closed=True)
        c.dash_row([(cx - hw, 300), (cx - hw*0.9, 600)], gap=16, length=8, w=1.3, color=BLUE_D, angle_off=1.57)
    elif kind == 'empregado':    # avental azul
        ap = [(cx - hw*0.7, 360), (cx + hw*0.7, 360), (cx + hw*0.8, hem - 30), (cx - hw*0.8, hem - 30)]
        c.poly(ap, BLUE, smooth=False); c.ink(ap, 2.8, closed=True)
        c.dash_row([(cx - hw*0.6, 380), (cx + hw*0.6, 380)], gap=12, length=6, w=1.2, color=BLUE_D, angle_off=1.57)
    # cinto
    c.reseed(50)
    by = 400 if kind != 'empregado' else 350
    bcol = {'filho_rico': GOLD, 'filho_trapo': hexc('#8a6a48'), 'filho_festa': RED, 'pai': RED, 'empregado': GOLD_D}[kind]
    bw = hw*(1.2 if kind == 'pai' else 1.06)
    belt = [(cx - bw, by), (cx, by + 16), (cx + bw, by), (cx + bw, by + 34), (cx, by + 50), (cx - bw, by + 34)]
    c.poly(belt, bcol); c.ink(belt, 2.4, closed=True)
    if kind == 'filho_rico':      # a bolsa da herança
        pu = [(cx + 40, by + 40), (cx + 90, by + 46), (cx + 110, by + 120), (cx + 90, by + 150), (cx + 40, by + 150), (cx + 24, by + 100)]
        c.poly(pu, GOLD); c.ink(pu, 2.8, closed=True)
        c.ink([(cx + 40, by + 52), (cx + 92, by + 56)], 3, INK)
        c.dots(cx + 44, by + 80, cx + 100, by + 140, 8, 1.6, GOLD_D, 255)
        c.d.polygon([((cx + 100)*K, (by + 70)*K), ((cx + 106)*K, (by + 86)*K), ((cx + 122)*K, (by + 90)*K), ((cx + 106)*K, (by + 94)*K),
                     ((cx + 100)*K, (by + 110)*K), ((cx + 94)*K, (by + 94)*K), ((cx + 78)*K, (by + 90)*K), ((cx + 94)*K, (by + 86)*K)], fill=(255, 252, 235, 255))
    # gola
    c.reseed(60)
    col = [(cx - 70, 110), (cx, 150), (cx + 70, 110), (cx + 60, 140), (cx, 182), (cx - 60, 140)]
    c.poly(col, {'filho_festa': RED, 'filho_rico': GOLD, 'pai': PALE, 'filho_trapo': PALE, 'empregado': BLUE}[kind])
    c.ink(col, 2.4, closed=True)
    # pescoço
    nk = [(cx - 34, 40), (cx + 34, 40), (cx + 40, 130), (cx - 40, 130)]
    c.poly(nk, SKIN_D, smooth=False)
    c.ink([(cx - 34, 40), (cx - 40, 128)], 2.6); c.ink([(cx + 34, 40), (cx + 40, 128)], 2.6)
    # braços
    for sgn in (-1, 1):
        c.reseed(70 + sgn)
        sx = cx + sgn*sw
        if reach and sgn == -1:          # braço estendido pedindo, mão aberta pra cima
            arm = [(sx + 10, 140), (sx - 50, 190), (sx - 150, 290), (sx - 160, 332), (sx - 112, 336), (sx - 30, 250)]
            c.poly(arm, tunic_col); c.ink(arm, 3.2, closed=True)
            cuff = [(sx - 136, 288), (sx - 162, 336), (sx - 146, 346), (sx - 120, 300)]
            c.poly(cuff, GOLD, smooth=False); c.ink(cuff, 2.0, closed=True)
            hand(c, sx - 166, 330, 1.75, lit=True, seed=9)
            continue
        if kind == 'empregado' and True:   # braços dobrados segurando a roupa dobrada
            arm = [(sx, 150), (sx + sgn*50, 200), (sx + sgn*40, 380), (cx + sgn*60, 430), (cx + sgn*40, 400), (sx - sgn*20, 230)]
        else:
            ex = sx + sgn*(40 if kind != 'pai' else 60)
            arm = [(sx - sgn*10, 140), (ex, 200), (ex + sgn*14, 560 if kind != 'pai' else 620), (ex - sgn*40, 570 if kind != 'pai' else 630), (sx - sgn*30, 260)]
        acol = tunic_col if kind not in ('pai',) else PALE
        c.poly(arm, acol); c.ink(arm, 3.2, closed=True)
        if kind == 'empregado':
            pass
        else:
            hx = arm[2][0] - sgn*16; hy = arm[2][1] + 4
            hand(c, hx, hy, 0.0, lit=sgn < 0, ring=(kind == 'filho_festa' and sgn < 0), seed=sgn + 3)
    if kind == 'empregado':      # a melhor roupa dobrada, nas mãos
        c.reseed(90)
        rb = [(cx - 110, 380), (cx + 110, 380), (cx + 116, 450), (cx - 116, 450)]
        c.poly(rb, RED, smooth=False); c.ink(rb, 2.8, closed=True)
        c.ink([(cx - 104, 400), (cx + 104, 400)], 3, GOLD)
        scroll_row(c, cx - 96, cx + 100, 425, 30, GOLD_D)
        hand(c, cx - 112, 420, 1.57, lit=True, seed=11, sc=1.0)
        hand(c, cx + 112, 420, -1.57, lit=False, seed=12, sc=1.0)
    im = hard_shadow(c.im, ((cx + 60)*K, 0), ((cx + 200)*K, 1120*K), SHADE, side=-1)
    return im, foot_y + 12

def pig():
    c = Canvas(520, 380, seed=95)
    bd = c.ellipse_pts(250, 210, 190, 120, 18, 0.03)
    c.poly(bd, SKIN_L)
    c.reseed(96); c.dash_row([(90, 170), (250, 120), (420, 170)], gap=14, length=9, w=1.3, color=SKIN_D, angle_off=1.2)
    c.dash_row([(80, 230), (250, 260), (420, 230)], gap=14, length=9, w=1.3, color=SKIN_D, angle_off=1.2)
    c.ink(bd, 3.6, closed=True)
    for lx in (130, 190, 310, 370):     # patas
        lg = [(lx - 18, 300), (lx + 18, 300), (lx + 16, 360), (lx - 16, 360)]
        c.poly(lg, SKIN); c.ink(lg, 2.4, closed=True)
        c.ink([(lx, 345), (lx, 360)], 2.0)
    hd = c.ellipse_pts(420, 180, 80, 70, 12, 0.03); c.poly(hd, SKIN_L); c.ink(hd, 3.2, closed=True)
    sn = c.ellipse_pts(484, 196, 30, 24, 10); c.poly(sn, SKIN); c.ink(sn, 2.8, closed=True)
    for nx in (476, 494):
        c.d.ellipse([(nx - 4)*K, (192)*K, (nx + 4)*K, (202)*K], fill=INK + (255,))
    c.ink([(400, 150), (416, 156)], 4.5)             # olho
    ear = [(380, 120), (410, 80), (430, 130)]; c.poly(ear, SKIN); c.ink(ear, 2.4, closed=True)
    c.ink([(62, 200), (40, 180), (52, 166), (36, 150)], 2.6)   # rabinho enrolado
    c.dots(120, 240, 380, 320, 18, 2.4, hexc('#6a4a32'), 220)  # lama
    return hard_shadow(c.im, (300*K, 0), (360*K, 380*K), SHADE, side=-1)

# ================================================================ montagem da ficha
def figure(kind, head_who, head_expr, head_scale, reach=False):
    b, fy = body(kind, reach)
    h = head(head_who, head_expr)
    hb = h.getbbox()                      # caixa real da cabeça (px a K x)
    hs = head_scale
    hsm = h.resize((int(h.width*hs), int(h.height*hs)), Image.LANCZOS)
    chin = hb[3]*hs                       # fundo do queixo (ou da barba) na cabeça reduzida
    # onde o queixo encosta no corpo: na gola (y=125); a barba do pai desce sobre o peito (y=330)
    anchor = (330 if head_who == 'pai' else 125)*K
    top = int(chin - anchor) + 20
    canvas = Image.new('RGBA', (b.width, b.height + top), (0, 0, 0, 0))
    canvas.alpha_composite(b, (0, top))
    px = int(350*K - 300*K*hs)
    canvas.alpha_composite(hsm, (px, 0 + 20))
    return canvas.crop(canvas.getbbox())

def label(d, xy, txt, size=40, fill=INK, anchor='mm', font=FONT):
    f = ImageFont.truetype(font, size)
    d.text(xy, txt, font=f, fill=fill, anchor=anchor)

def main():
    SW, SH = 2400, 3400
    sheet = Image.new('RGB', (SW, SH), (239, 230, 210))
    d = ImageDraw.Draw(sheet)
    label(d, (60, 70), 'FICHA DO ELENCO · O FILHO QUE VOLTOU', 60, INK, 'lm')
    label(d, (60, 190), 'Lucas 15:11-32 · para o vídeo da lição "O que significa arrepender-se?"', 30, INK, 'lm', FONT8)
    label(d, (60, 130), 'Desenho feito em código · paleta travada · nenhuma imagem de IA', 34, FINE, 'lm', FONT8)
    for i, (nome, col) in enumerate(PALETA):
        x = 1560 + i*164
        d.rounded_rectangle([x, 40, x + 136, 120], 14, fill=col, outline=INK, width=4)
        label(d, (x + 68, 150), nome, 24, INK)

    figs = [('filho_rico', 'filho', 'neutral', 'FILHO · RICO', 'túnica vermelha, manto azul,\nbolsa da herança'),
            ('filho_trapo', 'filho', 'grief', 'FILHO · NO CHIQUEIRO', 'túnica rasgada e remendada,\ndescalço, barba por fazer'),
            ('filho_festa', 'filho', 'joy', 'FILHO · NA FESTA', '"a melhor roupa", anel\nno dedo, sandálias'),
            ('pai', 'pai', 'neutral', 'O PAI', 'enorme, barba branca, pano de\ncabeça listrado, franjas no manto'),
            ('empregado', 'empregado', 'neutral', 'EMPREGADO', 'baixo e atarracado, avental,\ntraz a roupa dobrada')]
    rendered = []
    for kind, who, ex, nome, nota in figs:
        hs = 0.95 if who == 'filho' else (1.05 if who == 'pai' else 0.95)
        rendered.append((figure(kind, who, ex, hs), nome, nota))
    # todos na mesma escala: o pai mais alto, o empregado mais baixo
    scale = 1360/max(im.height for im, _, _ in rendered)
    x = 40
    slots = [430, 430, 430, 560, 470]
    base_y = 1650
    sil = []
    for (im, nome, nota), sw in zip(rendered, slots):
        im2 = im.resize((int(im.width*scale), int(im.height*scale)), Image.LANCZOS)
        if im2.width > sw:
            f = sw/im2.width; im2 = im2.resize((sw, int(im2.height*f)), Image.LANCZOS)
        sheet.paste(im2, (x + (sw - im2.width)//2, base_y - im2.height), im2)
        label(d, (x + sw//2, base_y + 40), nome, 34, INK)
        for k, line in enumerate(nota.split('\n')):
            label(d, (x + sw//2, base_y + 84 + k*34), line, 24, FINE, 'mm', FONT8)
        sil.append(im2)
        x += sw
    # porco (figurante animal) no canto
    pg = pig()
    pg = pg.resize((int(pg.width*0.34), int(pg.height*0.34)), Image.LANCZOS)
    sheet.paste(pg, (SW - pg.width - 60, 3060), pg)
    label(d, (SW - pg.width//2 - 60, 3060 + pg.height + 26), 'PORCO (figurante)', 28, INK)

    # cabeças de expressão
    exprs = [('neutral', 'NEUTRO'), ('blink', 'PISCA'), ('joy', 'ALEGRIA'), ('shock', 'SUSTO'), ('grief', 'TRISTEZA')]
    for row, (who, nome) in enumerate((('filho', 'FILHO'), ('pai', 'PAI'))):
        y0 = 1880 + row*600
        label(d, (60, y0 + 20), f'CABEÇAS DO {nome}', 38, INK, 'lm')
        for i, (e, en) in enumerate(exprs):
            h = head(who, e)
            bb = h.getbbox(); h = h.crop(bb)
            f = 480/h.height; h = h.resize((int(h.width*f), 480), Image.LANCZOS)
            cx = 260 + i*470
            sheet.paste(h, (cx - h.width//2, y0 + 50), h)
            label(d, (cx, y0 + 555), en, 30, INK)

    # teste de silhueta a 64 px
    y0 = 3060
    label(d, (60, y0), 'TESTE DE SILHUETA (64 px de altura)', 34, INK, 'lm')
    x = 60
    for im in sil:
        a = im.getchannel('A')
        s = Image.new('RGBA', im.size, INK + (255,)); s.putalpha(a)
        f = 64/im.height; s = s.resize((max(1, int(im.width*f)), 64), Image.LANCZOS)
        big = s.resize((s.width*3, s.height*3), Image.NEAREST)  # ampliado 3x pra você ver os pixels
        sheet.paste(big, (x, y0 + 40), big)
        x += big.width + 60
    label(d, (x + 20, y0 + 130), '64 px reais, ampliados 3x: cada um se reconhece\npelo contorno (tufo, ombros, tamanho)', 26, FINE, 'lm', FONT8)
    out = os.path.join(OUT, 'ficha_elenco_filho_prodigo.png')
    sheet.save(out)
    sheet.resize((SW//2, SH//2), Image.LANCZOS).save(os.path.join(OUT, 'ficha_preview.png'))
    print(out)

if __name__ == '__main__':
    main()
