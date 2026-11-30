"""Teste de 10 s: Zaqueu na arvore (Lucas 19.1-5). Desenho todo em codigo."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops
from kit import Canvas, INK, FINE, hexc, hard_shadow, mask_with, catmull, K

OUT = os.path.dirname(os.path.abspath(__file__))
S = 1.4            # resolucao guardada dos sprites (px por unidade de mundo)
W, H = 1240, 2200  # mundo
FW, FH, FPS, DUR = 1080, 1920, 30, 10.0

# paleta travada (5 cores + tons)
BLUE, BLUE_D = hexc('#3b57c7'), hexc('#2b3f97')
SKIN, SKIN_D, SKIN_L = hexc('#f07f68'), hexc('#c95a4c'), hexc('#ffae94')
PALE = hexc('#f6e7c8')
GOLD, GOLD_D = hexc('#e6ad35'), hexc('#b9832a')
GREEN, GREEN_D = hexc('#5f8f3a'), hexc('#41672a')
LILAC = hexc('#dccbf2')
SKY = hexc('#b9d2f0')
SHADE = (0.72, 0.66, 0.96)   # sombra azul-violeta (multiplica)
MOUTH = hexc('#3a0f0a')

# ------------------------------------------------------------------ mãos
def hand(c, x, y, ang, lit=True, ring=False, curl=0.0, scale=1.0, seed=0):
    c.reseed(500 + seed)
    tone = SKIN if lit else SKIN_D
    ca, sa = math.cos(ang), math.sin(ang)
    def R(px, py):
        px *= scale; py *= scale
        return (x + px*ca - py*sa, y + px*sa + py*ca)
    # palma
    palm = [R(-26, -6), R(-24, 24), R(0, 34), R(24, 26), R(28, -4), R(10, -14), R(-12, -14)]
    c.poly(palm, tone); c.ink(palm, 2.8, closed=True)
    # dedos (almofadados), para "frente" = +x local
    for i, off in enumerate([-18, -6, 6, 17]):
        L = [30, 36, 34, 26][i]*(1-0.35*curl)
        base = R(off, 28)
        segs = []
        for j in range(4):
            tt = j/3
            segs.append(R(off + math.sin(tt*curl*1.4)*6, 28 + tt*L))
        # dedo como capsula
        wdt = 6.5
        left = [R(off-wdt, 26 + k*L/3) for k in range(4)]
        right = [R(off+wdt, 26 + k*L/3) for k in range(4)][::-1]
        tip = R(off, 26 + L + 6)
        fing = left + [tip] + right
        c.poly(fing, tone, jitter=0.3); c.ink(fing, 2.2, closed=True)
        # unha curta escura que para na ponta
        n1, n2 = R(off-3.5, 22 + L), R(off+3.5, 22 + L)
        c.ink([n1, R(off, 25 + L), n2], 2.4, FINE, taper=0.4)
        # vincos das juntas
        for k in (1, 2):
            a1, a2 = R(off-4, 26 + k*L/3), R(off+4, 26 + k*L/3)
            c.ink([a1, a2], 1.2, FINE, taper=0.5, wobble=0.05)
        if ring and i == 3:
            rp = [R(off-7.5, 26 + L*0.35), R(off+7.5, 26 + L*0.35), R(off+7.5, 26 + L*0.5), R(off-7.5, 26 + L*0.5)]
            c.poly(rp, GOLD, smooth=False); c.ink(rp, 1.6, closed=True)
    # polegar
    th = [R(-24, 4), R(-40, 14), R(-46, 30), R(-38, 34), R(-26, 22)]
    c.poly(th, tone); c.ink(th, 2.2, closed=True)
    c.ink([R(-42, 27), R(-38, 31)], 2.0, FINE)
    # bolinhas dos nós
    for off in (-18, -6, 6, 17):
        c.ink([R(off-3, 22), R(off+3, 22)], 1.1, FINE, taper=0.5)

# ------------------------------------------------------------------ cabeça
def head(expr):
    c = Canvas(600, 700, seed=7)
    shock = expr == 'shock'
    drop = 62 if shock else 0
    cx, cy, rx, ry = 300, 340, 205, 232

    def head_pts():
        c.reseed(2)
        pts = []
        for i in range(20):
            a = 2*math.pi*i/20 - math.pi/2
            r = 1 + c.rng.uniform(-0.06, 0.06)
            x = cx + rx*r*math.cos(a); y = cy + ry*r*math.sin(a)
            s = math.sin(a)
            if s > 0.25:           # papada e bochechas caidas
                x += math.copysign(22*s, math.cos(a))
                y += drop*max(0, s)**3
            pts.append((x, y))
        return pts

    # orelhas
    for ex, sgn in ((96, -1), (504, 1)):
        c.reseed(3 + sgn)
        ear = [(ex, 300), (ex + sgn*34, 312), (ex + sgn*40, 352), (ex + sgn*26, 392), (ex, 398)]
        c.poly(ear, SKIN); c.ink(ear, 3.2, closed=False)
        c.ink([(ex + sgn*12, 322), (ex + sgn*24, 352), (ex + sgn*12, 380)], 1.8, FINE)

    hp = head_pts()
    c.reseed(4); c.poly(hp, SKIN)
    mask = Canvas(600, 700, seed=7); mask.reseed(4); mask.poly(hp, SKIN)

    # sombra do gorro na testa (tom escuro de pele)
    sh = Canvas(600, 700); sh.reseed(5)
    sh.poly([(80, 230), (520, 230), (520, 300), (420, 292), (300, 302), (180, 292), (80, 300)], SKIN_D, smooth=False)
    # sombra do nariz na bochecha direita
    sh.poly([(318, 350), (362, 420), (368, 478), (330, 496), (322, 420)], SKIN_D)
    c.im.alpha_composite(mask_with(sh.im, mask.im))
    # luz no osso da bochecha esquerda
    hl = Canvas(600, 700); hl.reseed(6)
    hl.poly([(168, 414), (200, 406), (208, 424), (180, 432)], SKIN_L)
    c.im.alpha_composite(mask_with(hl.im, mask.im))

    # poros e ticks
    c.reseed(8)
    c.dots(130, 380, 230, 470, 26, 1.3, FINE, 150)
    c.dots(370, 380, 470, 470, 26, 1.3, FINE, 150)
    c.ticks(140, 470, 200, 520, 6, 7, 1.2, FINE, angle=1.2)
    c.ticks(400, 470, 460, 520, 6, 7, 1.2, FINE, angle=1.9)
    c.reseed(9); c.ink(hp, 4.4, closed=True)

    # gorro dourado com medalhões
    c.reseed(10)
    cap = [(86, 292), (96, 200), (160, 130), (300, 96), (440, 130), (504, 200), (514, 292),
           (420, 270), (300, 262), (180, 270)]
    c.poly(cap, GOLD); c.ink(cap, 3.6, closed=True)
    band = [(88, 292), (180, 270), (300, 262), (420, 270), (512, 292), (510, 248), (420, 228), (300, 220), (180, 228), (90, 248)]
    c.poly(band, BLUE); c.ink(band, 2.6, closed=True)
    for bx in (150, 225, 300, 375, 450):
        by = 252 + abs(bx - 300)*0.09
        c.reseed(11 + bx)
        m = c.ellipse_pts(bx, by, 15, 13, 10)
        c.poly(m, GOLD); c.ink(m, 1.8, closed=True)
        c.dots(bx-2, by-2, bx+2, by+2, 1, 2.6, INK, 255)
    # volutas (brocado) no topo
    for i, (sx, sy) in enumerate([(200, 170), (300, 140), (400, 170), (250, 205), (350, 205)]):
        c.reseed(20 + i)
        sp = [(sx + 14*math.cos(a)*a/6, sy + 10*math.sin(a)*a/6) for a in np.linspace(0, 11, 14)]
        c.ink(sp, 1.6, FINE, taper=0.4)
    # borla creme
    c.reseed(30); tas = c.ellipse_pts(300, 92, 18, 14, 9, 0.08)
    c.poly(tas, PALE); c.ink(tas, 2.0, closed=True)
    c.ticks(288, 82, 312, 100, 5, 6, 1.1, FINE, angle=1.57)

    # rugas da testa
    c.reseed(31)
    for yy, x0, x1 in ((306, 225, 285), (314, 318, 378), (322, 262, 338)):
        c.ink([(x0, yy), ((x0+x1)/2, yy-4), (x1, yy)], 1.6, FINE)

    # sobrancelhas
    c.reseed(32)
    if shock:
        c.ink([(178, 322), (220, 292), (268, 306)], 10, INK)
        c.ink([(332, 306), (380, 292), (422, 322)], 10, INK)
    elif expr == 'smug':
        c.ink([(180, 348), (222, 330), (266, 336)], 10, INK)
        c.ink([(334, 340), (378, 340), (420, 352)], 10, INK)
    else:
        c.ink([(180, 346), (222, 336), (266, 342)], 10, INK)
        c.ink([(334, 342), (378, 336), (420, 346)], 10, INK)

    # olhos
    for ex in (226, 374):
        ey = 372
        c.reseed(40 + ex)
        # bolsas empilhadas
        c.ink([(ex-24, ey+24), (ex, ey+31), (ex+24, ey+24)], 1.6, FINE)
        c.ink([(ex-20, ey+35), (ex, ey+41), (ex+20, ey+35)], 1.3, FINE)
        if shock:
            d = c.ellipse_pts(ex, ey, 34, 36, 14)
            c.poly(d, LILAC); c.ink(d, 3.2, closed=True)
            c.d.ellipse([(ex-3)*K, (ey+2-3)*K, (ex+3)*K, (ey+2+3)*K], fill=INK + (255,))
        elif expr == 'blink':
            lid = [(ex-24, ey-4), (ex, ey-10), (ex+24, ey-4), (ex+22, ey+4), (ex, ey+8), (ex-22, ey+4)]
            c.poly(lid, SKIN_D); c.ink([(ex-25, ey+1), (ex, ey+8), (ex+25, ey+1)], 5, INK)
        else:
            e = c.ellipse_pts(ex, ey, 25, 18, 12)
            c.poly(e, LILAC); c.ink(e, 1.6, FINE, closed=True)
            pdx = -6 if expr == 'neutral' else 8
            pdy = 4 if expr == 'neutral' else 0
            c.d.ellipse([(ex+pdx-8)*K, (ey+pdy-8)*K, (ex+pdx+8)*K, (ey+pdy+8)*K], fill=INK + (255,))
            c.d.ellipse([(ex+pdx-4)*K, (ey+pdy-5)*K, (ex+pdx-1)*K, (ey+pdy-2)*K], fill=PALE + (255,))
            low = 0.5 if expr == 'smug' else -0.05
            lid = [(ex-29, ey-24), (ex+29, ey-24), (ex+27, ey-17 + 30*low), (ex, ey-15 + 34*low), (ex-27, ey-17 + 30*low)]
            c.poly(lid, SKIN_D)
            c.ink([(ex-28, ey-16 + 30*low), (ex, ey-14 + 34*low), (ex+28, ey-16 + 30*low)], 5.5, INK)
            c.ink([(ex-26, ey-30), (ex, ey-35), (ex+26, ey-30)], 1.6, FINE)   # dobra da pálpebra

    # nariz enorme (marca do personagem)
    c.reseed(60)
    nose = [(284, 352), (276, 405), (244, 446), (232, 482), (258, 512), (300, 520),
            (342, 512), (368, 482), (356, 446), (324, 405), (316, 352)]
    c.poly(nose, SKIN)
    c.poly([(254, 458), (270, 446), (282, 470), (262, 486)], SKIN_L)
    c.ink(nose, 3.8, closed=False)
    for nx in (284, 316):
        c.reseed(61 + nx)
        nb = c.ellipse_pts(nx, 502, 9, 5, 8)
        c.poly(nb, INK)
    # sulcos nariz-papada
    c.reseed(62)
    c.ink([(250, 470), (230, 520), (236, 560)], 2.6)
    c.ink([(350, 470), (370, 520), (364, 560)], 2.6)

    # bigode preto com bordas farpadas
    c.reseed(63)
    lift = -10 if shock else 0
    top = [(212, 524 + lift), (250, 512 + lift), (300, 520 + lift), (350, 512 + lift), (388, 524 + lift)]
    barbs = [(398, 532), (382, 524), (374, 540), (360, 528), (350, 544), (336, 531), (322, 546), (310, 532),
             (300, 548), (290, 532), (278, 546), (264, 531), (250, 544), (240, 528), (226, 540), (218, 524), (202, 532)]
    barbs = [(x, y + 12 + lift) for x, y in barbs]
    tp = catmull(top, 8)
    c.d.polygon([(x*K, y*K) for x, y in list(map(tuple, tp)) + barbs], fill=INK + (255,))

    # boca
    c.reseed(64)
    if shock:
        my = 596
        lip = c.ellipse_pts(300, my, 66, 60 + 6, 16)
        c.poly(lip, SKIN_D); c.ink(lip, 3.2, closed=True)
        inner = c.ellipse_pts(300, my + 4, 54, 50, 16)
        c.poly(inner, MOUTH)
        # gengiva + dentes de cima, um a um
        gum = [(252, my-40), (348, my-40), (344, my-26), (256, my-26)]
        c.poly(gum, SKIN_D, smooth=False)
        for i in range(6):
            tx = 258 + i*14.5
            tooth = [(tx, my-36), (tx+13, my-36), (tx+12, my-20), (tx+6.5, my-17), (tx+1, my-20)]
            c.poly(tooth, PALE, smooth=False, jitter=0.2); c.ink(tooth, 1.4, closed=True)
        for i in range(5):
            tx = 266 + i*14
            tooth = [(tx, my+42), (tx+12, my+42), (tx+12, my+30), (tx+6, my+27), (tx, my+30)]
            c.poly(tooth, PALE, smooth=False, jitter=0.2); c.ink(tooth, 1.4, closed=True)
        tongue = c.ellipse_pts(300, my + 24, 34, 15, 12)
        c.poly(tongue, hexc('#d9675a')); c.ink([(280, my+22), (300, my+28), (320, my+22)], 1.4, FINE)
        c.ink(lip, 3.4, closed=True)
    elif expr == 'smug':
        c.ink([(262, 566), (302, 570), (346, 550)], 3.6)
        c.ink([(348, 544), (352, 558)], 2.0, FINE)
    else:
        c.ink([(262, 564), (300, 572), (340, 562)], 3.4)
    # queixo: barba por fazer + segundo queixo
    c.reseed(65)
    chy = 582 + drop*0.9
    c.ticks(230, chy - 22, 370, chy + 2, 34, 5, 1.2, INK, angle=1.5)
    c.ink([(232, chy + 18), (300, chy + 30), (368, chy + 18)], 2.6)

    im = hard_shadow(c.im, (360*K, 80*K), (480*K, 700*K), SHADE, side=-1)
    return im.resize((int(600*S), int(700*S)), Image.LANCZOS)

# ------------------------------------------------------------------ corpo
def body():
    c = Canvas(760, 820, seed=21)
    # pernas curtas penduradas
    for lx, a in ((318, 0.1), (440, -0.05)):
        c.reseed(int(lx))
        leg = [(lx-24, 560), (lx+24, 560), (lx+22, 660), (lx-20, 664)]
        c.poly(leg, SKIN_D); c.ink(leg, 3.0, closed=True)
        foot = [(lx-30, 652), (lx+30, 654), (lx+44, 680), (lx+30, 696), (lx-28, 694), (lx-36, 676)]
        c.poly(foot, SKIN); c.ink(foot, 3.0, closed=True)
        sole = [(lx-34, 690), (lx+40, 690), (lx+42, 704), (lx-36, 704)]
        c.poly(sole, PALE, smooth=False); c.ink(sole, 2.2, closed=True)
        c.ink([(lx-20, 662), (lx+18, 686)], 3.0, GOLD_D)
        c.ink([(lx+20, 662), (lx-16, 686)], 3.0, GOLD_D)
    # túnica azul em forma de pera
    c.reseed(70)
    robe = [(300, 110), (240, 190), (196, 330), (176, 470), (196, 580), (380, 604), (566, 580),
            (586, 470), (566, 330), (520, 190), (460, 110)]
    c.poly(robe, BLUE)
    # padrão xadrez no tecido (ticks)
    c.reseed(71)
    for yy in range(150, 580, 34):
        c.dash_row([(200, yy), (380, yy + 8), (560, yy)], gap=14, length=7, w=1.4, color=BLUE_D, angle_off=1.57)
    c.reseed(72); c.ink(robe, 4.2, closed=True)
    # barra de brocado dourado
    hem = [(190, 548), (380, 574), (572, 548), (566, 590), (380, 610), (196, 590)]
    c.poly(hem, GOLD); c.ink(hem, 2.6, closed=True)
    for i, hx in enumerate(range(220, 560, 40)):
        c.reseed(80 + i)
        sp = [(hx + 10*math.cos(a)*a/6, 580 + 7*math.sin(a)*a/6) for a in np.linspace(0, 10, 12)]
        c.ink(sp, 1.4, FINE, taper=0.4)
    # faixa xadrez creme/ouro na cintura
    c.reseed(90)
    sash = [(200, 352), (380, 372), (564, 352), (566, 400), (380, 420), (198, 400)]
    c.poly(sash, PALE); c.ink(sash, 2.6, closed=True)
    for sx in range(214, 560, 22):
        c.ink([(sx, 358 + abs(sx-380)*-0.1 + 14), (sx + 4, 402 + abs(sx-380)*-0.1 + 10)], 2.2, GOLD_D, taper=0.3)
    for sy in (372, 388):
        c.ink([(206, sy), (380, sy + 18), (560, sy)], 1.6, GOLD_D)
    # bolsa de moedas
    c.reseed(91)
    purse = [(470, 400), (500, 404), (530, 450), (520, 490), (476, 498), (452, 464)]
    c.poly(purse, GOLD); c.ink(purse, 3.0, closed=True)
    c.ink([(468, 410), (500, 412)], 3.4, INK)
    c.dots(470, 440, 516, 486, 9, 1.6, GOLD_D, 255)
    for i, (mx, my) in enumerate([(540, 500), (560, 512)]):
        c.reseed(92 + i); co = c.ellipse_pts(mx, my, 11, 8, 10)
        c.poly(co, GOLD); c.ink(co, 1.8, closed=True)
    # pescoço (tom de sombra, preso entre a gola e o queixo)
    c.reseed(92)
    nk = [(330, 30), (430, 30), (438, 150), (322, 150)]
    c.poly(nk, SKIN_D, smooth=False); c.ink([(330, 30), (322, 150)], 3.0); c.ink([(430, 30), (438, 150)], 3.0)
    # gola de brocado
    c.reseed(93)
    col = [(286, 104), (380, 132), (474, 104), (480, 140), (380, 170), (280, 140)]
    c.poly(col, GOLD); c.ink(col, 2.6, closed=True)
    for i, gx in enumerate((310, 345, 380, 415, 450)):
        c.reseed(94 + i); m = c.ellipse_pts(gx, 138 + (abs(gx-380)*-0.15) + 6, 8, 7, 8)
        c.poly(m, BLUE); c.ink(m, 1.4, closed=True)
    # dobras
    c.reseed(95)
    for f in ([(260, 220), (246, 300), (250, 380)], [(500, 230), (518, 320), (512, 380)], [(330, 440), (322, 520)], [(440, 440), (448, 520)]):
        c.ink(f, 2.2, FINE)
    im = hard_shadow(c.im, (430*K, 60*K), (560*K, 820*K), SHADE, side=-1)
    return im.resize((int(760*S), int(820*S)), Image.LANCZOS)

def arm(kind):
    """braço: 'up' (segura galho acima) ou 'low' (abraça o galho). pivô no ombro (60,60)"""
    c = Canvas(360, 460, seed=33)
    c.reseed(100 if kind == 'up' else 120)
    if kind == 'up':
        sl = [(30, 40), (90, 40), (120, 160), (130, 290), (84, 300), (60, 170)]
        c.poly(sl, BLUE); c.ink(sl, 3.6, closed=True)
        cuff = [(80, 280), (136, 278), (138, 310), (82, 314)]
        c.poly(cuff, GOLD); c.ink(cuff, 2.4, closed=True)
        # galhinho com folhas seguro na mão
        c.reseed(101)
        c.ink([(110, 330), (150, 400), (200, 450)], 6, INK)
        for i, (lx, ly, a) in enumerate([(140, 380, 0.3), (180, 420, 1.0), (205, 446, -0.4), (160, 440, 2.2)]):
            c.reseed(102 + i)
            lf = [(lx, ly), (lx + 40*math.cos(a) - 14*math.sin(a), ly + 40*math.sin(a) + 14*math.cos(a)),
                  (lx + 70*math.cos(a), ly + 70*math.sin(a)),
                  (lx + 40*math.cos(a) + 14*math.sin(a), ly + 40*math.sin(a) - 14*math.cos(a))]
            c.poly(lf, GREEN); c.ink(lf, 2.0, closed=True)
            c.ink([(lx, ly), (lx + 60*math.cos(a), ly + 60*math.sin(a))], 1.2, FINE)
        hand(c, 110, 318, -0.2, lit=True, ring=True, curl=0.7, seed=1)
    else:
        sl = [(30, 40), (90, 40), (96, 170), (80, 280), (36, 284), (36, 160)]
        c.poly(sl, BLUE); c.ink(sl, 3.6, closed=True)
        cuff = [(32, 268), (86, 266), (88, 298), (30, 300)]
        c.poly(cuff, GOLD); c.ink(cuff, 2.4, closed=True)
        hand(c, 60, 306, 0.25, lit=False, curl=0.9, seed=2)
    im = hard_shadow(c.im, (80*K, 0), (200*K, 460*K), SHADE, side=-1) if kind == 'low' else c.im
    return im.resize((int(360*S), int(460*S)), Image.LANCZOS)

# ------------------------------------------------------------------ cenário
def sky_layer():
    c = Canvas(W, H, seed=200)
    c.d.rectangle([0, 0, W*K, H*K], fill=SKY + (255,))
    for i, (x, y, s) in enumerate([(200, 300, 1.0), (900, 180, 0.8), (700, 520, 0.6)]):
        c.reseed(201 + i)
        cl = []
        for k in range(16):
            a = 2*math.pi*k/16
            r = (1 + 0.25*math.sin(a*3 + i))
            cl.append((x + 170*s*r*math.cos(a), y + 60*s*r*math.sin(a)*(0.6 if math.sin(a) > 0 else 1)))
        c.poly(cl, PALE); c.ink(cl, 1.6, FINE, closed=True, alpha=170)
    # colinas distantes
    c.reseed(210)
    hills = [(0, 1260), (200, 1180), (420, 1230), (640, 1150), (880, 1220), (1100, 1160), (1240, 1200), (1240, 1500), (0, 1500)]
    c.poly(hills, hexc('#a8a6dc')); c.ink(hills[:7], 1.8, FINE, alpha=180)
    return c.finish(S).filter(ImageFilter.GaussianBlur(4))

def back_layer():
    c = Canvas(W, H, seed=300)
    xs = [-20, 190, 360, 560, 760, 950, 1120]
    for i, x0 in enumerate(xs):
        c.reseed(301 + i)
        w = c.rng.uniform(170, 220); top = c.rng.uniform(1260, 1380); bot = 1760
        front = [(x0, top), (x0 + w, top), (x0 + w, bot), (x0, bot)]
        c.poly(front, PALE, smooth=False, jitter=1.2)
        side = [(x0 + w, top), (x0 + w + 46, top - 26), (x0 + w + 46, bot - 20), (x0 + w, bot)]
        c.poly(side, hexc('#8f86c9'), smooth=False, jitter=1.2)
        roof = [(x0 - 6, top), (x0 + w + 4, top), (x0 + w + 50, top - 26), (x0 + 40, top - 26)]
        c.poly(roof, hexc('#d9c49b'), smooth=False)
        c.ink([front[0], front[1], side[1]], 2.6, closed=False)
        c.ink([front[1], front[2]], 2.2)
        # porta e janela
        dx = x0 + w*c.rng.uniform(0.25, 0.55)
        door = [(dx, bot), (dx, bot - 120), (dx + 26, bot - 140), (dx + 52, bot - 120), (dx + 52, bot)]
        c.poly(door, hexc('#3c2a52'), smooth=False); c.ink(door, 2.0)
        wx = x0 + w*0.7; wy = top + 70
        win = [(wx, wy), (wx + 34, wy), (wx + 34, wy + 40), (wx, wy + 40)]
        c.poly(win, hexc('#3c2a52'), smooth=False); c.ink(win, 1.8, closed=True)
        # pedras: fiadas quebradas e rachaduras ramificadas
        for yy in np.arange(top + 40, bot, 46):
            seg0 = x0 + 8
            while seg0 < x0 + w - 20:
                seg1 = seg0 + c.rng.uniform(30, 70)
                c.ink([(seg0, yy), (min(seg1, x0 + w - 8), yy + c.rng.uniform(-2, 2))], 1.3, FINE, alpha=170)
                seg0 = seg1 + c.rng.uniform(10, 24)
        cxk = x0 + c.rng.uniform(20, w - 20)
        c.ink([(cxk, top + 20), (cxk + 10, top + 60), (cxk + 4, top + 90)], 1.4, FINE)
        c.ink([(cxk + 10, top + 60), (cxk + 26, top + 74)], 1.2, FINE)
    # palmeira
    c.reseed(320)
    tr = [(150, 1760), (158, 1500), (176, 1260), (196, 1100)]
    c.ink(tr, 18, hexc('#7a5a3c'), taper=0.1)
    c.ink(tr, 3, INK, taper=0.05)
    for k in range(9):
        a = -math.pi/2 + (k - 4)*0.42
        tip = (196 + 190*math.cos(a), 1100 + 120*math.sin(a) + 70)
        mid = (196 + 100*math.cos(a), 1100 + 70*math.sin(a) - 10)
        fr = [(196, 1100), mid, tip, (mid[0] + 10, mid[1] + 20)]
        c.poly(fr, GREEN); c.ink([(196, 1100), mid, tip], 2.2)
    im = c.finish(S)
    im = hard_shadow(im, (300*S, 1760*S), (W*S, 1330*S), SHADE, side=1)  # sombra diagonal das casas
    return im.filter(ImageFilter.GaussianBlur(3.2))  # fora de foco atrás do personagem

def person(seed):
    """figurante: mesmo traço, menos marcas"""
    c = Canvas(220, 260, seed=seed)
    r = c.rng
    hood = [BLUE, PALE, GOLD, BLUE_D][seed % 4]
    sh = [(10, 260), (20, 170), (110, 140), (200, 170), (210, 260)]
    c.poly(sh, hood); c.ink(sh, 2.6)
    hx, hy = 110, 110
    hd = c.ellipse_pts(hx, hy, 58 + r.uniform(-6, 10), 62, 12, 0.05)
    c.poly(hd, SKIN); c.ink(hd, 2.8, closed=True)
    cover = [(46, 110), (60, 50), (110, 36), (160, 50), (174, 110), (150, 70), (110, 60), (70, 70)]
    c.poly(cover, hood); c.ink(cover, 2.4, closed=True)
    c.ink([(90, 108), (96, 104)], 3, INK); c.ink([(124, 104), (130, 108)], 3, INK)
    c.ink([(108, 110), (104, 132), (114, 136)], 2.2)
    if seed % 3 == 0:
        bd = [(80, 140), (140, 140), (132, 170), (110, 182), (88, 170)]
        c.poly(bd, INK)
    else:
        c.ink([(98, 150), (110, 154), (122, 150)], 2.2)
    return hard_shadow(c.im, (140*K, 0), (200*K, 260*K), SHADE, -1).resize((int(220*S), int(260*S)), Image.LANCZOS)

def tree_layer():
    c = Canvas(W, H, seed=400)
    # copa ao fundo (folhas verdes chapadas)
    for i in range(70):
        c.reseed(401 + i)
        x = c.rng.uniform(-40, W + 40); y = c.rng.uniform(80, 980)
        if 380 < x < 760 and y > 420:   # deixa o miolo livre para a cabeça
            continue
        a = c.rng.uniform(0, 6.28); L = c.rng.uniform(60, 110)
        lf = [(x, y), (x + L*0.55*math.cos(a) - 22*math.sin(a), y + L*0.55*math.sin(a) + 22*math.cos(a)),
              (x + L*math.cos(a), y + L*math.sin(a)),
              (x + L*0.55*math.cos(a) + 22*math.sin(a), y + L*0.55*math.sin(a) - 22*math.cos(a))]
        col = GREEN if c.rng.random() < 0.6 else GREEN_D
        c.poly(lf, col); c.ink(lf, 2.0, closed=True)
        c.ink([(x, y), (x + L*0.85*math.cos(a), y + L*0.85*math.sin(a))], 1.2, FINE, alpha=200)
    # tronco à direita
    c.reseed(450)
    trunk = [(880, 2200), (900, 1700), (930, 1300), (950, 900), (1000, 500), (1060, 0),
             (1240, 0), (1240, 2200)]
    c.poly(trunk, hexc('#9b6a44'))
    # galho onde Zaqueu senta
    br = [(250, 1170), (500, 1150), (760, 1140), (940, 1100), (980, 1160), (960, 1240), (760, 1228), (500, 1232), (260, 1220), (230, 1196)]
    c.poly(br, hexc('#9b6a44'))
    c.ink(br, 4.4, closed=True)
    c.ink([(880, 2200), (900, 1700), (930, 1300), (950, 1240)], 4.6)
    c.ink([(950, 1100), (1000, 500), (1060, 0)], 4.6)
    # veios da madeira (ticks) e nós
    c.reseed(460)
    for yy in range(1160, 1230, 16):
        c.dash_row([(270, yy), (600, yy + 2), (940, yy - 10)], gap=26, length=16, w=1.5, color=FINE, angle_off=0.05, alpha=210)
    for yy in range(40, 2200, 60):
        c.ticks(1000 + (yy/2200)*-80, yy, 1220, yy + 40, 3, 22, 1.6, FINE, angle=1.5, alpha=210)
    for kx, ky in ((420, 1196), (690, 1190), (1080, 760)):
        k = c.ellipse_pts(kx, ky, 16, 9, 10)
        c.poly(k, hexc('#6f4a30')); c.ink(k, 2.0, closed=True)
    im = c.finish(S)
    return hard_shadow(im, (980*S, 0), (900*S, H*S), SHADE, side=1)

def fg_leaves():
    c = Canvas(W, H, seed=500)
    for i, (x, y) in enumerate([(-30, 150), (60, 60), (140, 190), (-10, 330), (1120, 1900), (1200, 2050), (1050, 2080), (1180, 1780)]):
        c.reseed(501 + i)
        a = c.rng.uniform(0, 6.28); L = 230
        lf = [(x, y), (x + L*0.55*math.cos(a) - 70*math.sin(a), y + L*0.55*math.sin(a) + 70*math.cos(a)),
              (x + L*math.cos(a), y + L*math.sin(a)),
              (x + L*0.55*math.cos(a) + 70*math.sin(a), y + L*0.55*math.sin(a) - 70*math.cos(a))]
        c.poly(lf, GREEN_D); c.ink(lf, 3.4, closed=True)
    return c.finish(S).filter(ImageFilter.GaussianBlur(7))

def bird(frame):
    c = Canvas(60, 30, seed=600)
    up = (frame // 4) % 2 == 0
    pts = [(4, 10 if up else 22), (30, 18), (56, 10 if up else 22)]
    c.ink(pts, 3.0, INK, taper=0.4)
    return c.finish(S)
