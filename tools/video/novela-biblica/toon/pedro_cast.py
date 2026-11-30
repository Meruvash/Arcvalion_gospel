"""Ficha do elenco: Duas fogueiras (Lucas 22 e João 21). Desenho em código, mesmo kit do filho pródigo."""
import math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from kit import Canvas, INK, FINE, hexc, hard_shadow, mask_with, catmull, K
from prodigo_cast import (hand, scroll_row, label, BLUE, BLUE_D, SKIN, SKIN_D, SKIN_L, PALE, PALE_D, GOLD, GOLD_D,
                          RED, RED_D, LILAC, MOUTH, TONGUE, SHADE, PALETA, FONT, FONT8)

OUT = os.path.dirname(os.path.abspath(__file__))
HAIR = hexc('#3b2219'); HAIR_L = hexc('#5c3a2a'); EMBER = hexc('#ff7a2a'); NIGHT = hexc('#22264a')
ROPE = hexc('#b8925a')

FACES = {   # cx, cy, rx, ry, jowl, lump
    'pedro': (300, 360, 220, 205, 40, 0.05),      # cabeça larga e quadrada
    'jesus': (300, 360, 170, 215, 10, 0.03),      # rosto oval sereno
    'empregada': (300, 380, 175, 180, 8, 0.03),   # rosto redondo e jovem
    'homem': (300, 370, 185, 220, 22, 0.06),      # rosto comprido, capacete
    'outro': (300, 380, 205, 175, 26, 0.07),      # rosto largo e baixo, turbante
}

def curls(c, pts, r, col, w=1.8, seed=0):
    """fileira de cachos (meios-círculos) ao longo de uma linha"""
    c.reseed(300 + seed)
    for (x, y) in pts:
        arc = [(x + r*math.cos(a), y + r*math.sin(a)) for a in np.linspace(math.pi*0.9, math.pi*2.1, 7)]
        c.ink(arc, w, col, taper=0.3)

IRIS = hexc('#6b4128')

def head_jesus(expr):
    """Jesus mais bonito (pedido do editor, 30/11/2026): rosto oval harmonioso, olhos amendoados e calorosos,
    nariz fino, barba cheia e bem desenhada, cabelo ondulado com brilho, lábios. Mesmo traço e mesma paleta."""
    c = Canvas(600, 760, seed=11)
    cx, cy, rx, ry, _, _ = FACES['jesus']
    rx += 14                     # másculo (pedido do editor): rosto mais largo, mandíbula forte
    joy, blink, talk, stern = (expr == e for e in ('joy', 'blink', 'talk', 'stern'))

    # cabelo de trás: ondas que caem até os ombros
    c.reseed(20)
    back = [(cx - rx - 30, 280), (cx - rx - 62, 420), (cx - rx - 48, 560), (cx - rx - 70, 700), (cx - rx - 20, 750),
            (cx - rx + 40, 720), (cx - rx + 36, 560), (cx + rx - 36, 560), (cx + rx - 40, 720), (cx + rx + 20, 750),
            (cx + rx + 70, 700), (cx + rx + 48, 560), (cx + rx + 62, 420), (cx + rx + 30, 280), (cx, 110)]
    c.poly(back, HAIR); c.ink(back, 3.0, closed=True)
    for sgn in (-1, 1):
        for k in range(4):
            x0 = cx + sgn*(rx + 2 + k*14)
            c.ink([(x0, 330 + k*14), (x0 + sgn*22, 440 + k*10), (x0 + sgn*4, 560), (x0 + sgn*26, 680 - k*8)],
                  1.7 if k % 2 else 2.2, HAIR_L, taper=0.4)

    # rosto oval, queixo afinando
    c.reseed(2)
    pts = []
    for i in range(24):
        a = 2*math.pi*i/24 - math.pi/2
        r = 1 + c.rng.uniform(-0.012, 0.012)
        s = math.sin(a)
        narrow = 1 - 0.05*max(0, s)**2
        x = cx + rx*r*math.cos(a)*narrow
        if s > 0.3:              # ângulo da mandíbula
            x += math.copysign(18*(s - 0.3), math.cos(a))
        pts.append((x, cy + ry*r*s))
    c.reseed(4); c.poly(pts, SKIN)
    mask = Canvas(600, 760); mask.reseed(4); mask.poly(pts, SKIN)
    sh = Canvas(600, 760); sh.reseed(5)
    sh.poly([(40, 120), (560, 120), (560, 222), (40, 222)], SKIN_D, smooth=False)      # sombra do cabelo na testa
    for sgn in (-1, 1):   # sombra sob o osso da face
        sh.poly([(cx + sgn*104, 470), (cx + sgn*156, 452), (cx + sgn*152, 464), (cx + sgn*108, 480)], SKIN_D)
    c.im.alpha_composite(mask_with(sh.im, mask.im))
    hl = Canvas(600, 760); hl.reseed(6)
    hl.poly([(cx - 6, 404), (cx + 2, 404), (cx + 2, 468), (cx - 6, 468)], SKIN_L)       # brilho do nariz
    c.im.alpha_composite(mask_with(hl.im, mask.im))
    c.reseed(9); c.ink(pts, 4.0, closed=True)
    c.reseed(8); c.poly(c.ellipse_pts(cx, 562, 112, 52, 16), SKIN)   # pele em volta da boca, sob a barba

    # olhos amendoados, íris castanha com brilho
    ey, sep = 398, 68
    for sgn in (-1, 1):
        ex = cx + sgn*sep
        c.reseed(40 + sgn)
        if blink:
            c.ink([(ex - 26, ey - 2), (ex, ey + 8), (ex + 26, ey - 2)], 4.6, INK)
            c.ink([(ex + sgn*26, ey - 2), (ex + sgn*34, ey - 8)], 2.2, INK, taper=0.5)
        elif joy:
            c.ink([(ex - 26, ey + 6), (ex, ey - 10), (ex + 26, ey + 6)], 4.6, INK)
            c.ink([(ex - 18, ey + 16), (ex, ey + 20), (ex + 18, ey + 16)], 1.4, FINE)        # bochecha que sobe
            c.ink([(ex + sgn*30, ey + 2), (ex + sgn*42, ey - 4)], 1.3, FINE)
        else:
            eye = [(ex - 26, ey + 2), (ex - 12, ey - 10), (ex + 10, ey - 11), (ex + 26, ey - 1), (ex + 12, ey + 9), (ex - 10, ey + 9)]
            c.poly(eye, LILAC)
            pdx = -sgn*4 if stern else 0
            c.d.ellipse([(ex + pdx - 10)*K, (ey - 9)*K, (ex + pdx + 10)*K, (ey + 9)*K], fill=IRIS + (255,))
            c.d.ellipse([(ex + pdx - 6)*K, (ey - 5)*K, (ex + pdx + 6)*K, (ey + 7)*K], fill=INK + (255,))
            c.d.ellipse([(ex + pdx - 7)*K, (ey - 8)*K, (ex + pdx - 2)*K, (ey - 3)*K], fill=PALE + (255,))
            low = 0.3 if stern else 0.2
            c.poly([(ex - 30, ey - 22), (ex + 30, ey - 22), (ex + 28, ey - 6 + 14*low), (ex - 28, ey - 4 + 14*low)], SKIN, smooth=False) if low else None
            c.ink([(ex - 28, ey + 1), (ex - 12, ey - 10 + 12*low), (ex + 10, ey - 11 + 12*low), (ex + 28, ey - 1)], 5.2, INK)
            c.ink([(ex - 22, ey - 18), (ex, ey - 22), (ex + 22, ey - 18)], 1.3, FINE)         # vinco da pálpebra
            c.ink([(ex - 16, ey + 11), (ex + 12, ey + 11)], 1.2, FINE)
        # sobrancelhas: arco suave; no olhar firme, retas e um pouco mais baixas (firmeza sem raiva)
        if stern:
            br = [(ex - sgn*32, ey - 28), (ex, ey - 32), (ex + sgn*36, ey - 34)]
        elif joy:
            br = [(ex - sgn*32, ey - 36), (ex, ey - 44), (ex + sgn*36, ey - 40)]
        else:
            br = [(ex - sgn*32, ey - 32), (ex - sgn*4, ey - 38), (ex + sgn*36, ey - 36)]
        c.ink(br, 15, HAIR, taper=0.3)

    # nariz fino e reto: só a linha do lado da sombra e a ponta
    c.reseed(60)
    c.ink([(cx + 12, 396), (cx + 16, 450), (cx + 24, 484)], 3.2, INK, taper=0.4)
    c.ink([(cx - 12, 404), (cx - 14, 446)], 1.4, FINE, taper=0.5)
    tip = [(cx - 26, 494), (cx - 10, 478), (cx + 10, 478), (cx + 26, 494), (cx + 10, 508), (cx - 10, 508)]
    c.poly(tip, SKIN)
    c.ink([(cx - 28, 490), (cx - 14, 506), (cx, 509), (cx + 14, 506), (cx + 28, 490)], 3.4)
    for nx in (cx - 13, cx + 13):
        nb = c.ellipse_pts(nx, 503, 6, 3.5, 8); c.poly(nb, INK)

    # barba cheia e bem desenhada, com ondas e ponta suave no queixo
    c.reseed(71)
    bd = [(cx - rx + 4, 420), (cx - rx + 8, 540), (cx - 140, 640), (cx - 80, 692), (cx, 704), (cx + 80, 692),
          (cx + 140, 640), (cx + rx - 8, 540), (cx + rx - 4, 420), (cx + 132, 500), (cx + 92, 566), (cx + 46, 580),
          (cx, 584), (cx - 46, 580), (cx - 92, 566), (cx - 132, 500)]
    c.poly(bd, HAIR); c.ink(bd[:9], 2.6)
    c.ink(bd[8:] + [bd[0]], 1.4, HAIR_L)
    for k, xx in enumerate((-80, -40, 0, 40, 80)):
        c.ink([(cx + xx, 590 + abs(xx)*0.1), (cx + xx*1.08 + 8, 630), (cx + xx*0.9, 668 - abs(xx)*0.3)], 1.5, HAIR_L, taper=0.4)
    for sgn in (-1, 1):
        c.ink([(cx + sgn*140, 500), (cx + sgn*128, 560), (cx + sgn*100, 620)], 1.5, HAIR_L, taper=0.4)
    # bigode que desce para a barba, deixando os lábios
    mu = [(cx - 84, 572), (cx - 50, 530), (cx - 8, 520), (cx, 526), (cx + 8, 520), (cx + 50, 530), (cx + 84, 572),
          (cx + 64, 566), (cx + 30, 548), (cx, 546), (cx - 30, 548), (cx - 64, 566)]
    c.poly(mu, HAIR); c.ink(mu[:7], 2.0)

    # boca e lábios
    c.reseed(80)
    my = 560
    lower = [(cx - 26, my + 4), (cx, my + 2), (cx + 26, my + 4), (cx + 16, my + 16), (cx, my + 19), (cx - 16, my + 16)]
    if talk:
        mo = [(cx - 28, my), (cx, my - 4), (cx + 28, my), (cx + 18, my + 20), (cx, my + 24), (cx - 18, my + 20)]
        c.poly(mo, MOUTH)
        c.poly([(cx - 20, my - 1), (cx + 20, my - 1), (cx + 17, my + 6), (cx - 17, my + 6)], PALE, smooth=False)
        c.poly([(cx - 12, my + 16), (cx + 12, my + 16), (cx + 8, my + 22), (cx - 8, my + 22)], TONGUE)
        c.ink(mo, 2.6, closed=True)
    elif joy:
        c.poly([(cx - 24, my + 8), (cx + 24, my + 8), (cx + 14, my + 20), (cx - 14, my + 20)], SKIN_D)
        c.ink([(cx - 40, my - 2), (cx - 20, my + 8), (cx, my + 10), (cx + 20, my + 8), (cx + 40, my - 2)], 3.2)
        for sgn in (-1, 1):
            c.ink([(cx + sgn*44, my - 6), (cx + sgn*48, my + 4)], 1.6, FINE)
    else:
        c.ink(lower[3:], 1.3, FINE)
        curve = 3 if not stern else 0
        c.ink([(cx - 30, my + 3 - curve), (cx - 12, my + 6), (cx + 12, my + 6), (cx + 30, my + 3 - curve)], 3.0)

    # cabelo da frente: repartido no meio, ondas varrendo para os lados
    c.reseed(90)
    top = [(cx - rx - 24, 340), (cx - rx - 8, 230), (cx - 90, 150), (cx, 132), (cx + 90, 150), (cx + rx + 8, 230),
           (cx + rx + 24, 340), (cx + rx - 14, 318), (cx + rx - 30, 262), (cx + 70, 214), (cx + 14, 196), (cx, 206),
           (cx - 14, 196), (cx - 70, 214), (cx - rx + 30, 262), (cx - rx + 14, 318)]
    c.poly(top, HAIR); c.ink(top, 2.8, closed=True)
    for sgn in (-1, 1):
        for k in range(3):
            c.ink([(cx + sgn*(8 + k*6), 146 + k*8), (cx + sgn*(70 + k*14), 178 + k*16), (cx + sgn*(rx - 10 + k*8), 250 + k*24)],
                  2.0 if k == 1 else 1.5, HAIR_L, taper=0.4)
    return hard_shadow(c.im, ((cx + 70)*K, 60*K), ((cx + 170)*K, 760*K), SHADE, side=-1)

def head(who, expr):
    if who == 'jesus':
        return head_jesus(expr)
    c = Canvas(600, 760, seed=11)
    cx, cy, rx, ry, jowl, lump = FACES[who]
    shock, joy, grief, blink, talk, stern = (expr == e for e in ('shock', 'joy', 'grief', 'blink', 'talk', 'stern'))
    drop = 50 if shock else 0

    def hp():
        c.reseed(2)
        pts = []
        for i in range(22):
            a = 2*math.pi*i/22 - math.pi/2
            r = 1 + c.rng.uniform(-lump, lump)
            x = cx + rx*r*math.cos(a); y = cy + ry*r*math.sin(a)
            s = math.sin(a)
            if s > 0.2:
                x += math.copysign(jowl*s, math.cos(a)); y += drop*max(0, s)**3
                if who == 'pedro':     # queixo quadrado
                    x += math.cos(a)*30*s**3
            pts.append((x, y))
        return pts

    # cabelo de trás (jesus: comprido até os ombros; empregada: véu)
    c.reseed(20)
    if who == 'jesus':
        back = [(cx - rx - 40, 300), (cx - rx - 60, 520), (cx - rx - 40, 720), (cx - rx + 40, 740), (cx - rx + 30, 520),
                (cx + rx - 30, 520), (cx + rx - 40, 740), (cx + rx + 40, 720), (cx + rx + 60, 520), (cx + rx + 40, 300),
                (cx, 120)]
        c.poly(back, HAIR); c.ink(back, 3.0, closed=True)
        for sgn in (-1, 1):
            for k in range(4):
                xx = cx + sgn*(rx + 10 + k*10)
                c.ink([(xx, 380 + k*20), (xx + sgn*8, 520 + k*30), (xx - sgn*4, 680)], 1.6, HAIR_L, taper=0.3)
    elif who == 'empregada':
        veil = [(cx - rx - 60, 760), (cx - rx - 50, 420), (cx - rx - 10, 220), (cx, 160), (cx + rx + 10, 220),
                (cx + rx + 50, 420), (cx + rx + 60, 760)]
        c.poly(veil, RED); c.ink(veil, 3.4)
        c.dash_row([(cx - rx - 40, 500), (cx - rx - 30, 740)], gap=16, length=8, w=1.3, color=RED_D, angle_off=1.57)
        c.dash_row([(cx + rx + 40, 500), (cx + rx + 30, 740)], gap=16, length=8, w=1.3, color=RED_D, angle_off=1.57)

    # orelhas (não na empregada nem no jesus, cobertas)
    if who in ('pedro', 'homem', 'outro'):
        big = 1.25 if who == 'pedro' else 1.0
        for sgn in (-1, 1):
            ex = cx + sgn*(rx - 4)
            c.reseed(3 + sgn)
            ear = [(ex, 330), (ex + sgn*36*big, 318), (ex + sgn*46*big, 360), (ex + sgn*28*big, 410), (ex, 412)]
            c.poly(ear, SKIN); c.ink(ear, 3.2)
            c.ink([(ex + sgn*14*big, 340), (ex + sgn*26*big, 365), (ex + sgn*14*big, 392)], 1.8, FINE)

    pts = hp()
    c.reseed(4); c.poly(pts, SKIN)
    mask = Canvas(600, 760); mask.reseed(4); mask.poly(pts, SKIN)
    sh = Canvas(600, 760); sh.reseed(5)
    sh.poly([(cx + 20, 360), (cx + 70, 440), (cx + 68, 500), (cx + 28, 510)], SKIN_D)
    sh.poly([(40, 150), (560, 150), (560, 290), (40, 290)], SKIN_D, smooth=False)
    if who == 'pedro' and expr in ('shock', 'grief', 'neutral', 'talk'):   # rosto vermelho do fogo, de um lado
        sh.poly([(cx - rx - 20, 300), (cx - 60, 320), (cx - 70, 600), (cx - rx - 20, 600)], hexc('#e8613f'))
    c.im.alpha_composite(mask_with(sh.im, mask.im))
    hl = Canvas(600, 760); hl.reseed(6)
    hl.poly([(cx - 110, 430), (cx - 78, 422), (cx - 72, 440), (cx - 102, 448)], SKIN_L)
    c.im.alpha_composite(mask_with(hl.im, mask.im))
    c.reseed(9); c.ink(pts, 4.4, closed=True)

    if who == 'pedro':          # rugas de sol do pescador
        c.reseed(10)
        for yy in (282, 296):
            c.ink([(cx - 60, yy), (cx, yy - 6), (cx + 60, yy)], 1.6, FINE)
        for sgn in (-1, 1):
            for k in range(2):
                c.ink([(cx + sgn*126, 384 + k*12), (cx + sgn*150, 376 + k*16)], 1.4, FINE)
    if shock and who == 'pedro':  # gotas de suor
        for (sx, sy) in ((cx - 150, 300), (cx + 160, 320)):
            dr = [(sx, sy), (sx + 8, sy + 22), (sx, sy + 30), (sx - 8, sy + 22)]
            c.poly(dr, hexc('#bcd3ef')); c.ink(dr, 1.4, FINE, closed=True)

    # ---- olhos
    ey = 395 if who != 'outro' else 405
    sep = {'pedro': 82, 'jesus': 64, 'empregada': 66, 'homem': 70, 'outro': 80}[who]
    for sgn in (-1, 1):
        ex = cx + sgn*sep
        c.reseed(40 + sgn)
        if who != 'empregada':
            c.ink([(ex - 22, ey + 24), (ex, ey + 30), (ex + 22, ey + 24)], 1.5, FINE)
        if shock:
            d = c.ellipse_pts(ex, ey, 32, 34, 14); c.poly(d, LILAC); c.ink(d, 3.2, closed=True)
            c.d.ellipse([(ex - 3)*K, (ey - 1)*K, (ex + 3)*K, (ey + 5)*K], fill=INK + (255,))
        elif blink:
            c.poly([(ex - 24, ey - 6), (ex + 24, ey - 6), (ex + 22, ey + 6), (ex - 22, ey + 6)], SKIN_D)
            c.ink([(ex - 25, ey + 1), (ex, ey + 8), (ex + 25, ey + 1)], 5, INK)
        elif joy:
            c.ink([(ex - 24, ey + 6), (ex, ey - 12), (ex + 24, ey + 6)], 5.5, INK)
            c.ink([(ex + sgn*28, ey - 4), (ex + sgn*40, ey - 10)], 1.4, FINE)
        else:
            e = c.ellipse_pts(ex, ey, 24, 17, 12); c.poly(e, LILAC); c.ink(e, 1.6, FINE, closed=True)
            pdy = 8 if grief else 3
            pdx = -sgn*5 if stern else 0          # olhar firme, convergindo
            c.d.ellipse([(ex + pdx - 8)*K, (ey + pdy - 8)*K, (ex + pdx + 8)*K, (ey + pdy + 8)*K], fill=INK + (255,))
            c.d.ellipse([(ex + pdx - 5)*K, (ey + pdy - 6)*K, (ex + pdx - 2)*K, (ey + pdy - 3)*K], fill=PALE + (255,))
            low = 0.45 if grief else (0.2 if who == 'jesus' else 0.0)
            lid = [(ex - 28, ey - 24), (ex + 28, ey - 24), (ex + 26, ey - 16 + 30*low), (ex, ey - 14 + 34*low), (ex - 26, ey - 16 + 30*low)]
            c.poly(lid, SKIN_D)
            c.ink([(ex - 27, ey - 15 + 30*low), (ex, ey - 13 + 34*low), (ex + 27, ey - 15 + 30*low)], 5.5, INK)
            if who == 'empregada':   # cílios
                for k in (-1, 0, 1):
                    c.ink([(ex + k*14, ey - 15), (ex + k*16 + sgn*4, ey - 26)], 2.0, INK, taper=0.4)
            if grief:
                tr = [(ex + sgn*10, ey + 22), (ex + sgn*16, ey + 40), (ex + sgn*10, ey + 50), (ex + sgn*4, ey + 40)]
                c.poly(tr, hexc('#bcd3ef')); c.ink(tr, 1.4, FINE, closed=True)
        # sobrancelhas
        wb = {'pedro': 16, 'jesus': 8, 'empregada': 7, 'homem': 11, 'outro': 13}[who]
        if shock:
            br = [(ex - 34, ey - 50), (ex, ey - 72), (ex + 34, ey - 54)]
        elif grief:
            br = [(ex - sgn*34, ey - 40), (ex, ey - 46), (ex + sgn*34, ey - 66)]
        elif joy:
            br = [(ex - 32, ey - 46), (ex, ey - 58), (ex + 32, ey - 46)]
        elif stern or (who in ('empregada', 'homem', 'outro') and talk):   # acusação: pontas de dentro descem
            br = [(ex + sgn*34, ey - 56), (ex, ey - 46), (ex - sgn*30, ey - 32)]
        else:
            br = [(ex - 32, ey - 40), (ex, ey - 47), (ex + 32, ey - 40)]
        c.ink(br, wb, HAIR if who in ('pedro', 'jesus') else INK, taper=0.3)

    # ---- nariz
    c.reseed(60)
    if who == 'pedro':        # nariz grosso e largo de pescador
        nose = [(cx - 18, 390), (cx - 30, 440), (cx - 58, 480), (cx - 46, 512), (cx, 524), (cx + 46, 512), (cx + 58, 480), (cx + 30, 440), (cx + 18, 390)]
    elif who == 'jesus':      # nariz reto e longo
        nose = [(cx - 10, 390), (cx - 18, 460), (cx - 30, 500), (cx - 10, 514), (cx + 16, 510), (cx + 22, 470), (cx + 12, 390)]
    elif who == 'empregada':  # arrebitado e pequeno
        nose = [(cx - 8, 420), (cx - 22, 470), (cx - 26, 488), (cx, 496), (cx + 18, 486), (cx + 10, 420)]
    elif who == 'homem':      # adunco
        nose = [(cx - 12, 380), (cx - 30, 430), (cx - 56, 478), (cx - 40, 510), (cx, 518), (cx + 30, 506), (cx + 34, 470), (cx + 14, 380)]
    else:                     # batata
        nose = [(cx - 14, 410), (cx - 40, 460), (cx - 46, 498), (cx, 516), (cx + 46, 498), (cx + 40, 460), (cx + 14, 410)]
    c.poly(nose, SKIN); c.poly([(cx - 26, 470), (cx - 14, 462), (cx - 8, 482), (cx - 22, 490)], SKIN_L)
    c.ink(nose, 3.4)
    ny = 502 if who != 'empregada' else 486
    for nx in (cx - 14, cx + 14):
        nb = c.ellipse_pts(nx, ny, 7, 4, 8); c.poly(nb, INK)

    # ---- barbas
    my = 566
    if who == 'pedro':        # barba crespa, quadrada e escura (marca do Pedro)
        c.reseed(70)
        bd = [(cx - rx - 6, 470), (cx - rx + 14, 570), (cx - 150, 650 + drop), (cx - 60, 684 + drop), (cx + 60, 684 + drop),
              (cx + 150, 650 + drop), (cx + rx - 14, 570), (cx + rx + 6, 470), (cx + 150, 520), (cx + 80, 548), (cx, 556), (cx - 80, 548), (cx - 150, 520)]
        c.poly(bd, HAIR, smooth=False, jitter=0.6)
        curls(c, [(x, y) for y in (618, 656) for x in np.arange(cx - 130 + (y % 20), cx + 140, 46)], 12, HAIR_L, 2.0, 1)
        c.ink(bd[:8], 3.4)
        c.ink(bd[7:] + [bd[0]], 1.6, HAIR_L)
        mu = [(cx - 100, 540), (cx - 40, 516), (cx, 528), (cx + 40, 516), (cx + 100, 540), (cx + 54, 552), (cx, 544), (cx - 54, 552)]
        c.poly(mu, HAIR); c.ink(mu, 2.4, closed=True)
        my = 572
    elif who == 'jesus':      # barba curta e bem cuidada
        c.reseed(71)
        bd = [(cx - rx - 4, 440), (cx - rx + 10, 560), (cx - 90, 650), (cx, 672), (cx + 90, 650), (cx + rx - 10, 560),
              (cx + rx + 4, 440), (cx + 100, 530), (cx, 550), (cx - 100, 530)]
        c.poly(bd, HAIR); c.ink(bd[:7], 2.8)
        c.dash_row([(cx - 90, 600), (cx, 630), (cx + 90, 600)], gap=14, length=9, w=1.4, color=HAIR_L, angle_off=1.4)
        mu = [(cx - 70, 536), (cx - 30, 520), (cx, 528), (cx + 30, 520), (cx + 70, 536), (cx + 40, 546), (cx, 540), (cx - 40, 546)]
        c.poly(mu, HAIR); c.ink(mu, 2.0, closed=True)
        my = 576
    elif who == 'homem':      # bigode fino
        c.ink([(cx - 50, 540), (cx, 532), (cx + 50, 540)], 7, INK, taper=0.4)
    elif who == 'outro':      # barba por fazer
        c.ticks(cx - 110, 530, cx + 110, 620, 34, 5, 1.1, INK, angle=1.5)

    # ---- boca
    c.reseed(80)
    if who == 'empregada':
        my = 548
    if shock:
        my += 20
        lip = c.ellipse_pts(cx, my, 48, 52, 16); c.poly(lip, SKIN_D)
        inner = c.ellipse_pts(cx, my + 4, 38, 42, 16); c.poly(inner, MOUTH)
        tg = c.ellipse_pts(cx, my + 22, 24, 11, 12); c.poly(tg, TONGUE)
        c.ink(lip, 3.0, closed=True)
    elif joy:
        if who == 'jesus':    # sorriso fechado, sereno
            c.ink([(cx - 44, my - 4), (cx, my + 14), (cx + 44, my - 4)], 3.6)
        else:
            grin = [(cx - 64, my - 8), (cx, my + 6), (cx + 64, my - 8), (cx + 40, my + 34), (cx, my + 48), (cx - 40, my + 34)]
            c.poly(grin, MOUTH)
            c.poly([(cx - 56, my - 4), (cx + 56, my - 4), (cx + 50, my + 10), (cx - 50, my + 10)], PALE, smooth=False)
            c.ink(grin, 3.2, closed=True)
    elif grief:
        c.ink([(cx - 42, my + 14), (cx - 18, my), (cx + 18, my), (cx + 42, my + 14)], 3.6)
    elif talk:
        wide = 1.3 if who in ('empregada', 'homem', 'outro') else 1.0   # acusadores: boca mais aberta
        mo = c.ellipse_pts(cx, my + 10, 28*wide, 20*wide, 12); c.poly(mo, MOUTH)
        c.poly([(cx - 20*wide, my - 2), (cx + 20*wide, my - 2), (cx + 18*wide, my + 6), (cx - 18*wide, my + 6)], PALE, smooth=False)
        tg = c.ellipse_pts(cx, my + 10 + 12*wide, 14*wide, 6, 10); c.poly(tg, TONGUE)
        c.ink(mo, 3.0, closed=True)
    elif who == 'empregada':   # lábios
        lp = [(cx - 34, my), (cx - 12, my - 8), (cx, my - 4), (cx + 12, my - 8), (cx + 34, my), (cx, my + 14)]
        c.poly(lp, RED_D); c.ink(lp, 2.0, closed=True)
    else:
        c.ink([(cx - 36, my), (cx, my + 4 if who != 'jesus' else my + 8), (cx + 36, my - 2 if who != 'jesus' else my)], 3.2)

    # ---- cabelo / cobertura
    c.reseed(90)
    if who == 'pedro':         # testa alta, cachos curtos na coroa e dos lados
        cap = []
        for i in range(24):
            a = math.pi + math.pi*i/23
            r = 1 + (0.06 if i % 2 else -0.02)
            cap.append((cx + (rx + 12)*r*math.cos(a), 290 + 150*r*math.sin(a)))
        cap += [(cx + rx + 4, 330), (cx + rx - 26, 330), (cx + 120, 230), (cx + 40, 212), (cx - 40, 212), (cx - 120, 230), (cx - rx + 26, 330), (cx - rx - 4, 330)]
        c.poly(cap, HAIR, smooth=False, jitter=1.2)
        curls(c, [(cx + (rx - 10)*math.cos(a), 290 + 130*math.sin(a)) for a in np.linspace(math.pi*1.05, math.pi*1.95, 12)], 14, HAIR_L, 2.0, 2)
    elif who == 'jesus':       # repartido no meio
        top = [(cx - rx - 20, 330), (cx - rx + 10, 220), (cx - 80, 160), (cx, 148), (cx + 80, 160), (cx + rx - 10, 220),
               (cx + rx + 20, 330), (cx + rx - 20, 300), (cx + 60, 236), (cx, 222), (cx - 60, 236), (cx - rx + 20, 300)]
        c.poly(top, HAIR); c.ink(top, 3.0, closed=True)
        c.ink([(cx, 150), (cx, 222)], 1.6, HAIR_L)
        for sgn in (-1, 1):
            c.ink([(cx + sgn*10, 170), (cx + sgn*90, 200), (cx + sgn*(rx + 6), 300)], 1.5, HAIR_L, taper=0.3)
    elif who == 'empregada':   # véu por cima da testa, com faixa dourada
        fr = [(cx - rx - 20, 330), (cx - rx, 220), (cx - 80, 170), (cx, 156), (cx + 80, 170), (cx + rx, 220), (cx + rx + 20, 330),
              (cx + rx - 10, 330), (cx + 100, 262), (cx, 250), (cx - 100, 262), (cx - rx + 10, 330)]
        c.poly(fr, RED); c.ink(fr, 3.2, closed=True)
        c.ink([(cx - rx + 4, 300), (cx - 100, 250), (cx, 238), (cx + 100, 250), (cx + rx - 4, 300)], 7, GOLD, taper=0.1)
        c.ink([(cx - 60, 262), (cx - 30, 250)], 4, HAIR)
    elif who == 'homem':       # capacete de guarda, bronze
        hm = [(cx - rx - 26, 340), (cx - rx - 10, 220), (cx - 90, 140), (cx, 118), (cx + 90, 140), (cx + rx + 10, 220), (cx + rx + 26, 340),
              (cx + rx - 4, 330), (cx + rx - 14, 300), (cx, 292), (cx - rx + 14, 300), (cx - rx + 4, 330)]
        c.poly(hm, GOLD); c.ink(hm, 3.4, closed=True)
        c.ink([(cx - rx - 14, 300), (cx, 284), (cx + rx + 14, 300)], 6, GOLD_D)
        c.dots(cx - 120, 160, cx + 120, 270, 14, 2.4, GOLD_D, 255)
        crest = [(cx - 16, 120), (cx - 20, 40), (cx + 60, 30), (cx + 100, 80), (cx + 16, 124)]
        c.poly(crest, RED); c.ink(crest, 2.6, closed=True)
        c.ticks(cx - 10, 40, cx + 90, 110, 12, 10, 1.4, RED_D, angle=0.6)
    else:                      # turbante azul enrolado
        tb = [(cx - rx - 24, 330), (cx - rx - 20, 210), (cx - 100, 140), (cx, 120), (cx + 100, 140), (cx + rx + 20, 210), (cx + rx + 24, 330),
              (cx + rx - 10, 316), (cx, 288), (cx - rx + 10, 316)]
        c.poly(tb, BLUE); c.ink(tb, 3.4, closed=True)
        for k in range(4):
            yy = 170 + k*34
            c.ink([(cx - rx + 10 - k*6, yy + 40), (cx, yy), (cx + rx - 10 + k*6, yy + 40)], 2.4, BLUE_D, taper=0.2)
    im = hard_shadow(c.im, ((cx + 70)*K, 60*K), ((cx + 170)*K, 760*K), SHADE, side=-1)
    return im

# ================================================================ mãos especiais
def point_hand(c, x, y, ang, sc=1.0, seed=0):
    """mão fechada com o indicador esticado (o dedo da acusação)"""
    c.reseed(600 + seed)
    ca, sa = math.cos(ang), math.sin(ang)
    R = lambda px, py: (x + (px*ca - py*sa)*sc, y + (px*sa + py*ca)*sc)
    fist = [R(-22, -14), R(-24, 16), R(-4, 26), R(20, 22), R(26, -6), R(4, -18)]
    c.poly(fist, SKIN); c.ink(fist, 2.6, closed=True)
    for k in range(3):
        c.ink([R(-18 + k*12, 20), R(-14 + k*12, 26)], 1.4, FINE)
    idx = [R(20, -10), R(72, -14), R(78, -6), R(72, 2), R(22, 4)]
    c.poly(idx, SKIN, jitter=0.2); c.ink(idx, 2.2, closed=True)
    c.ink([R(66, -10), R(70, -3)], 1.6, FINE, taper=0.4)
    th = [R(-10, -14), R(14, -30), R(26, -24), R(12, -8)]
    c.poly(th, SKIN); c.ink(th, 2.0, closed=True)

def tied_hands(c, x, y, seed=0):
    """duas mãos juntas à frente, amarradas com corda"""
    hand(c, x - 22, y, 0.35, lit=True, seed=seed)
    hand(c, x + 22, y, -0.35, lit=False, seed=seed + 1)
    c.reseed(700 + seed)
    for k in range(3):
        loop = c.ellipse_pts(x, y + 4 + k*9, 54, 9, 12)
        c.poly(loop, ROPE); c.ink(loop, 1.8, closed=True)
    c.ink([(x + 40, y + 24), (x + 70, y + 90), (x + 60, y + 150)], 4, ROPE, taper=0.2)
    c.ink([(x + 40, y + 24), (x + 70, y + 90), (x + 60, y + 150)], 1.2, INK, taper=0.2)

# ================================================================ corpos
def body(kind, pose=None):
    """corpo de frente. pescoço em (350, 90). devolve (imagem, pé)"""
    c = Canvas(760, 1180, seed=21)
    cx = 350
    dims = {'pedro_patio': (175, 200, 860), 'pedro_praia': (175, 200, 860), 'jesus_preso': (140, 160, 960),
            'jesus_praia': (140, 160, 960), 'empregada': (115, 150, 840), 'homem': (150, 165, 900), 'outro': (165, 200, 780)}
    sw, hw, hem = dims[kind]
    wet = kind == 'pedro_praia'
    foot_y = hem + 110
    tunic = {'pedro_patio': BLUE_D, 'pedro_praia': BLUE_D, 'jesus_preso': PALE, 'jesus_praia': PALE,
             'empregada': PALE_D, 'homem': GOLD_D, 'outro': BLUE}[kind]
    # pernas e pés
    for sgn in (-1, 1):
        lx = cx + sgn*(hw*0.32)
        c.reseed(10 + sgn)
        leg = [(lx - 22, hem - 10), (lx + 22, hem - 10), (lx + 20, foot_y - 20), (lx - 20, foot_y - 20)]
        c.poly(leg, SKIN_D); c.ink(leg, 2.6, closed=True)
        foot = [(lx - 26, foot_y - 26), (lx + 26, foot_y - 26), (lx + 40*sgn if sgn > 0 else lx + 30, foot_y), (lx - 30 if sgn > 0 else lx - 40, foot_y)]
        c.poly(foot, SKIN); c.ink(foot, 2.6, closed=True)
        if kind == 'pedro_praia':      # descalço, areia
            c.dots(lx - 30, foot_y - 20, lx + 30, foot_y, 10, 1.6, GOLD_D, 230)
        else:
            sole = [(lx - 36, foot_y - 4), (lx + 36, foot_y - 4), (lx + 38, foot_y + 10), (lx - 38, foot_y + 10)]
            c.poly(sole, PALE_D, smooth=False); c.ink(sole, 2.0, closed=True)
            strap = GOLD if kind == 'homem' else GOLD_D
            c.ink([(lx - 18, foot_y - 24), (lx + 18, foot_y - 4)], 3, strap)
            c.ink([(lx + 18, foot_y - 24), (lx - 18, foot_y - 4)], 3, strap)
            if kind == 'homem':         # correias até a canela
                for k in range(3):
                    c.ink([(lx - 20, foot_y - 50 - k*26), (lx + 20, foot_y - 40 - k*26)], 2.4, GOLD)
    # túnica
    c.reseed(30)
    belly = 1.12 if kind.startswith('pedro') or kind == 'outro' else 1.0
    tun = [(cx - sw, 140), (cx - hw*belly, 420), (cx - hw*1.02, hem - 40), (cx - hw*0.9, hem), (cx, hem + 12),
           (cx + hw*0.9, hem), (cx + hw*1.02, hem - 40), (cx + hw*belly, 420), (cx + sw, 140), (cx, 110)]
    c.poly(tun, tunic)
    c.reseed(31)
    if kind.startswith('pedro'):     # tecido grosso de pescador: tracinhos em diagonal
        for yy in range(180, hem - 30, 38):
            c.dash_row([(cx - hw, yy), (cx, yy + 6), (cx + hw, yy)], gap=15, length=8, w=1.3, color=NIGHT, angle_off=0.8)
    elif kind.startswith('jesus'):   # túnica sem costura, só pregas
        for xx in (cx - 70, cx, cx + 70):
            c.ink([(xx, 460), (xx + 6, hem - 20)], 1.5, PALE_D, taper=0.3)
    elif kind == 'homem':            # couraça de escamas
        for yy in range(170, 420, 30):
            for xx in np.arange(cx - hw*0.9, cx + hw*0.9, 30):
                c.ink([(xx, yy), (xx + 15, yy + 14), (xx + 30, yy)], 1.4, INK, taper=0.2)
    elif kind == 'outro':
        for yy in range(180, hem - 40, 34):
            c.dash_row([(cx - hw, yy), (cx, yy + 8), (cx + hw, yy)], gap=13, length=7, w=1.3, color=BLUE_D, angle_off=1.4)
    c.reseed(32); c.ink(tun, 4.2, closed=True)
    if wet:   # pingando
        c.reseed(33)
        for k in range(14):
            x = c.rng.uniform(cx - hw, cx + hw); y = c.rng.uniform(300, hem + 60)
            dr = [(x, y), (x + 6, y + 16), (x, y + 22), (x - 6, y + 16)]
            c.poly(dr, hexc('#bcd3ef')); c.ink(dr, 1.2, FINE, closed=True)
        c.ink([(cx - hw*0.9, hem + 4), (cx - hw*0.4, hem + 20), (cx + hw*0.3, hem + 10), (cx + hw*0.9, hem + 24)], 2.6, NIGHT)
    # manto / capa / avental
    c.reseed(40)
    if kind.startswith('jesus'):     # manto vermelho atravessado no ombro
        mt = [(cx - sw - 8, 140), (cx - hw*1.2, 440), (cx - hw*1.1, hem - 60), (cx - hw*0.5, hem - 30), (cx + 40, 420), (cx + sw, 150), (cx, 130)]
        c.poly(mt, RED); c.ink(mt, 3.2, closed=True)
        c.dash_row([(cx - hw*1.05, 500), (cx - hw*0.95, hem - 80)], gap=16, length=8, w=1.3, color=RED_D, angle_off=1.57)
    elif kind == 'pedro_patio':      # capa marrom grossa, puxada para o frio
        for sgn in (-1, 1):
            mt = [(cx + sgn*(sw + 14), 130), (cx + sgn*hw*1.28, 460), (cx + sgn*hw*1.18, hem - 120), (cx + sgn*hw*0.6, hem - 90), (cx + sgn*50, 300), (cx, 140)]
            c.poly(mt, hexc('#7a4a30')); c.ink(mt, 3.4, closed=True)
            c.dash_row([(cx + sgn*hw*1.1, 300), (cx + sgn*hw*1.0, hem - 160)], gap=18, length=9, w=1.3, color=hexc('#4f2e1c'), angle_off=1.57)
    elif kind == 'pedro_praia':      # capa encharcada colada no corpo
        mt = [(cx - sw - 6, 140), (cx - hw*1.1, 460), (cx - hw*1.05, hem - 40), (cx - hw*0.7, hem + 30), (cx - 40, 400), (cx, 150)]
        c.poly(mt, hexc('#5c3624')); c.ink(mt, 3.2, closed=True)
        for k in range(4):
            c.ink([(cx - hw*0.95 + k*14, 520 + k*60), (cx - hw*0.9 + k*14, 600 + k*60)], 1.4, NIGHT)
    elif kind == 'empregada':        # avental vermelho e cântaro
        ap = [(cx - hw*0.7, 400), (cx + hw*0.7, 400), (cx + hw*0.8, hem - 30), (cx - hw*0.8, hem - 30)]
        c.poly(ap, RED, smooth=False); c.ink(ap, 2.8, closed=True)
        scroll_row(c, cx - hw*0.7, cx + hw*0.7, hem - 50, 30, GOLD)
    # cinto
    c.reseed(50)
    by = 400
    bcol = {'pedro_patio': ROPE, 'pedro_praia': ROPE, 'jesus_preso': BLUE, 'jesus_praia': BLUE, 'empregada': GOLD,
            'homem': RED_D, 'outro': RED}[kind]
    bw = hw*(1.12 if kind.startswith('pedro') else 1.04)
    belt = [(cx - bw, by), (cx, by + 14), (cx + bw, by), (cx + bw, by + 30), (cx, by + 44), (cx - bw, by + 30)]
    c.poly(belt, bcol); c.ink(belt, 2.4, closed=True)
    if kind.startswith('pedro'):     # nó de corda pendurado
        c.ink([(cx + 50, by + 34), (cx + 60, by + 120)], 5, ROPE); c.ink([(cx + 50, by + 34), (cx + 60, by + 120)], 1.2, INK)
    if kind == 'homem':              # espada curta na cintura
        sw_ = [(cx + 120, by + 30), (cx + 140, by + 30), (cx + 150, by + 260), (cx + 130, by + 280), (cx + 116, by + 260)]
        c.poly(sw_, GOLD_D); c.ink(sw_, 2.4, closed=True)
    # gola e pescoço
    c.reseed(60)
    col = [(cx - 70, 110), (cx, 150), (cx + 70, 110), (cx + 60, 140), (cx, 182), (cx - 60, 140)]
    c.poly(col, {'pedro_patio': NIGHT, 'pedro_praia': NIGHT, 'jesus_preso': PALE_D, 'jesus_praia': PALE_D,
                 'empregada': RED, 'homem': GOLD, 'outro': PALE}[kind])
    c.ink(col, 2.4, closed=True)
    nk = [(cx - 38, 40), (cx + 38, 40), (cx + 44, 130), (cx - 44, 130)]
    c.poly(nk, SKIN_D, smooth=False)
    c.ink([(cx - 38, 40), (cx - 44, 128)], 2.6); c.ink([(cx + 38, 40), (cx + 44, 128)], 2.6)
    # braços
    acol = hexc('#7a4a30') if kind == 'pedro_patio' else (tunic if not kind.startswith('jesus') else PALE)
    for sgn in (-1, 1):
        c.reseed(70 + sgn)
        sx = cx + sgn*sw
        if kind == 'empregada' and sgn == -1 and pose != 'calmo':   # braço esticado, apontando
            arm = [(sx + 10, 140), (sx - 60, 170), (sx - 190, 230), (sx - 196, 270), (sx - 150, 272), (sx - 30, 240)]
            c.poly(arm, PALE_D); c.ink(arm, 3.2, closed=True)
            point_hand(c, sx - 214, 252, math.pi, sc=1.1, seed=1)
            continue
        if kind == 'homem' and sgn == 1:                 # segura a lança
            arm = [(sx - 10, 140), (sx + 50, 200), (sx + 70, 470), (sx + 30, 480), (sx - 30, 260)]
            c.poly(arm, tunic); c.ink(arm, 3.2, closed=True)
            c.ink([(sx + 56, -10), (sx + 64, foot_y)], 7, hexc('#7a4a30'), taper=0.05)
            tip = [(sx + 44, -10), (sx + 56, -70), (sx + 70, -10)]
            c.poly(tip, PALE_D, smooth=False); c.ink(tip, 2.2, closed=True)
            hand(c, sx + 48, 476, -0.2, lit=False, seed=5)
            continue
        if kind == 'jesus_praia' and sgn == -1:          # mão estendida, oferecendo
            arm = [(sx + 10, 140), (sx - 50, 190), (sx - 150, 300), (sx - 160, 342), (sx - 112, 346), (sx - 30, 250)]
            c.poly(arm, PALE); c.ink(arm, 3.2, closed=True)
            hand(c, sx - 166, 340, 1.75, lit=True, seed=9)
            continue
        if kind == 'jesus_preso':                        # braços para a frente, mãos amarradas
            arm = [(sx - sgn*10, 140), (sx + sgn*40, 200), (cx + sgn*60, 470), (cx + sgn*10, 470), (sx - sgn*40, 250)]
            c.poly(arm, PALE); c.ink(arm, 3.2, closed=True)
            continue
        if kind == 'pedro_patio' and sgn == -1 and pose != 'calmo':  # mão aberta pra frente: "eu não!"
            arm = [(sx + 10, 140), (sx - 60, 200), (sx - 120, 330), (sx - 90, 360), (sx - 20, 260)]
            c.poly(arm, acol); c.ink(arm, 3.2, closed=True)
            hand(c, sx - 116, 352, 2.9, lit=True, seed=7, sc=1.15)
            continue
        ex = sx + sgn*40
        arm = [(sx - sgn*10, 140), (ex, 200), (ex + sgn*14, 560), (ex - sgn*40, 570), (sx - sgn*30, 260)]
        c.poly(arm, acol); c.ink(arm, 3.2, closed=True)
        hand(c, arm[2][0] - sgn*16, arm[2][1] + 4, 0.0, lit=sgn < 0, seed=sgn + 3, sc=1.1 if kind.startswith('pedro') else 1.0)
    if kind == 'jesus_preso':
        tied_hands(c, cx, 480, seed=20)
    if kind == 'jesus_praia':     # pão na outra mão
        c.reseed(91)
        br = c.ellipse_pts(cx + sw + 30, 600, 46, 28, 12); c.poly(br, GOLD); c.ink(br, 2.6, closed=True)
        for k in (-1, 0, 1):
            c.ink([(cx + sw + 30 + k*20 - 6, 590), (cx + sw + 30 + k*20 + 6, 606)], 1.8, GOLD_D)
    im = hard_shadow(c.im, ((cx + 60)*K, 0), ((cx + 200)*K, 1180*K), SHADE, side=-1)
    return im, foot_y + 12

# ================================================================ objetos
def fogueira(praia=False):
    c = Canvas(560, 440, seed=31)
    cx = 280
    c.reseed(1)
    if praia:   # pedras em roda
        for k in range(9):
            a = math.pi*k/8
            st = c.ellipse_pts(cx + 200*math.cos(a)*(-1), 360 + 20*math.sin(a), 34, 22, 10, 0.08)
            c.poly(st, PALE_D); c.ink(st, 2.2, closed=True)
    for k, (x0, x1, y0, y1) in enumerate(((cx - 170, cx + 120, 360, 320), (cx - 120, cx + 170, 320, 362))):   # lenha
        lg = [(x0, y0 - 16), (x1, y1 - 16), (x1 + 8, y1 + 12), (x0 - 8, y0 + 12)]
        c.poly(lg, hexc('#5c3624'), smooth=False); c.ink(lg, 2.6, closed=True)
    mound = c.ellipse_pts(cx, 340, 150, 40, 16, 0.08)
    c.poly(mound, hexc('#3a2018')); c.ink(mound, 2.6, closed=True)
    c.reseed(2)
    for k in range(40):   # brasas acesas
        x = c.rng.uniform(cx - 130, cx + 130); y = c.rng.uniform(318, 366)
        r = c.rng.uniform(4, 10)
        col = [EMBER, GOLD, RED][k % 3]
        c.d.ellipse([(x - r)*K, (y - r*0.6)*K, (x + r)*K, (y + r*0.6)*K], fill=col + (255,))
    if not praia:   # chama alta da noite no pátio
        fl = [(cx - 110, 330), (cx - 90, 210), (cx - 40, 250), (cx - 20, 90), (cx + 30, 200), (cx + 70, 130), (cx + 100, 250), (cx + 120, 330)]
        c.poly(fl, RED); c.ink(fl, 3.0, closed=True)
        fi = [(cx - 70, 330), (cx - 50, 250), (cx - 10, 270), (cx + 10, 170), (cx + 40, 250), (cx + 80, 330)]
        c.poly(fi, GOLD)
        fc = [(cx - 30, 330), (cx, 250), (cx + 30, 330)]
        c.poly(fc, PALE)
        for (sx, sy) in ((cx - 60, 60), (cx + 50, 40), (cx + 110, 90)):    # faíscas
            c.d.ellipse([(sx - 4)*K, (sy - 4)*K, (sx + 4)*K, (sy + 4)*K], fill=GOLD + (255,))
    else:          # chama baixa, peixe em cima das brasas, pão ao lado
        fl = [(cx - 120, 334), (cx - 80, 280), (cx - 30, 300), (cx, 260), (cx + 40, 296), (cx + 90, 276), (cx + 120, 334)]
        c.poly(fl, GOLD); c.ink(fl, 2.4, closed=True)
        for k, fx in enumerate((cx - 70, cx + 40)):
            fi = [(fx - 60, 300), (fx - 20, 280), (fx + 30, 286), (fx + 50, 300), (fx + 70, 284), (fx + 70, 318), (fx + 50, 304), (fx + 30, 316), (fx - 20, 320)]
            c.poly(fi, BLUE_D if k == 0 else PALE_D); c.ink(fi, 2.4, closed=True)
            c.d.ellipse([(fx - 44)*K, (296)*K, (fx - 36)*K, (304)*K], fill=INK + (255,))
            c.ink([(fx - 10, 286), (fx - 4, 316)], 1.2, FINE); c.ink([(fx + 10, 286), (fx + 16, 316)], 1.2, FINE)
        for bx in (cx + 200, cx + 236):
            br = c.ellipse_pts(bx, 390, 30, 18, 12); c.poly(br, GOLD); c.ink(br, 2.2, closed=True)
            c.ink([(bx - 10, 384), (bx + 4, 394)], 1.6, GOLD_D)
    return hard_shadow(c.im, (300*K, 0), (380*K, 440*K), SHADE, side=-1)

def galo():
    c = Canvas(440, 460, seed=41)
    c.reseed(1)
    for k, col in enumerate((BLUE_D, INK, BLUE)):    # rabo em foice
        a0 = 0.4 + k*0.25
        arc = [(130 - 110*math.cos(a), 220 - 150*math.sin(a + k*0.1)) for a in np.linspace(a0, a0 + 1.6, 8)]
        c.ink(arc, 14 - k*3, col, taper=0.25)
    bd = c.ellipse_pts(200, 260, 110, 80, 16, 0.04); c.poly(bd, RED); c.ink(bd, 3.4, closed=True)
    wing = [(140, 250), (230, 230), (270, 270), (220, 310), (150, 300)]
    c.poly(wing, RED_D); c.ink(wing, 2.6, closed=True)
    c.dash_row([(160, 270), (230, 262)], gap=12, length=8, w=1.3, color=GOLD, angle_off=1.4)
    nk = [(250, 230), (290, 120), (330, 110), (330, 200), (300, 260)]
    c.poly(nk, GOLD); c.ink(nk, 3.0, closed=True)
    c.ticks(270, 140, 320, 240, 12, 8, 1.3, GOLD_D, angle=1.2)
    hd = c.ellipse_pts(320, 110, 42, 38, 12); c.poly(hd, GOLD); c.ink(hd, 3.0, closed=True)
    comb = [(296, 80), (302, 46), (318, 70), (330, 36), (342, 66), (358, 50), (356, 90)]
    c.poly(comb, RED, smooth=False); c.ink(comb, 2.4, closed=True)
    bk = [(356, 104), (400, 96), (360, 124)]       # bico aberto: cantando
    c.poly(bk, GOLD_D, smooth=False); c.ink(bk, 2.2, closed=True)
    bk2 = [(356, 120), (394, 132), (356, 130)]
    c.poly(bk2, GOLD_D, smooth=False); c.ink(bk2, 2.0, closed=True)
    wat = [(344, 132), (356, 160), (340, 168), (332, 140)]
    c.poly(wat, RED); c.ink(wat, 2.0, closed=True)
    c.d.ellipse([(326)*K, (98)*K, (338)*K, (110)*K], fill=INK + (255,))
    for lx in (180, 230):
        c.ink([(lx, 330), (lx + 4, 420)], 6, GOLD_D)
        for d_ in (-20, 0, 22):
            c.ink([(lx + 4, 420), (lx + 4 + d_, 436)], 3, GOLD_D)
    for k in range(3):     # ondas do canto
        r = 30 + k*22
        arc = [(400 + r*math.cos(a), 112 + r*math.sin(a)) for a in np.linspace(-0.6, 0.6, 6)]
        c.ink(arc, 2.4, INK, taper=0.3)
    return hard_shadow(c.im, (260*K, 0), (330*K, 460*K), SHADE, side=-1)

# ================================================================ montagem
ANCHOR = {'pedro': 230, 'jesus': 190, 'empregada': 125, 'homem': 125, 'outro': 125}

def figure(kind, who, expr, hs, pose=None):
    """pose='calmo': sem o gesto da ficha (Pedro com as mãos baixas, empregada sem apontar)"""
    b, fy = body(kind, pose)
    h = head(who, expr)
    hb = h.getbbox()
    hsm = h.resize((int(h.width*hs), int(h.height*hs)), Image.LANCZOS)
    face_bottom = FACES[who][1] + FACES[who][3]          # queixo do rosto (sem barba, sem véu)
    chin = face_bottom*K*hs if who in ('empregada', 'jesus') else hb[3]*hs
    anchor = ANCHOR[who]*K
    top = int(chin - anchor) + 20
    canvas = Image.new('RGBA', (b.width, b.height + top + 40), (0, 0, 0, 0))
    canvas.alpha_composite(b, (0, top))
    if who in ('empregada', 'jesus'):     # véu e cabelo caem por trás dos ombros: cabeça por baixo do corpo? não, por cima
        pass
    canvas.alpha_composite(hsm, (int(350*K - 300*K*hs), 20))
    return canvas.crop(canvas.getbbox())

def main():
    SW, SH = 2400, 3260
    sheet = Image.new('RGB', (SW, SH), (239, 230, 210))
    d = ImageDraw.Draw(sheet)
    label(d, (60, 70), 'FICHA DO ELENCO · DUAS FOGUEIRAS', 60, INK, 'lm')
    label(d, (60, 130), 'Desenho feito em código · paleta travada · nenhuma imagem de IA', 34, FINE, 'lm', FONT8)
    label(d, (60, 185), 'Lucas 22 e João 21 · para o vídeo da lição "Deus me aceita de volta?"', 30, INK, 'lm', FONT8)
    for i, (nome, col) in enumerate(PALETA):
        x = 1560 + i*164
        d.rounded_rectangle([x, 40, x + 136, 120], 14, fill=col, outline=INK, width=4)
        label(d, (x + 68, 150), nome, 24, INK)

    figs = [('pedro_patio', 'pedro', 'shock', 'PEDRO · NO PÁTIO', 'capa marrom, rosto vermelho\ndo fogo, mão: "eu não!"'),
            ('pedro_praia', 'pedro', 'joy', 'PEDRO · NA PRAIA', 'capa encharcada, descalço\nna areia, pingando'),
            ('jesus_preso', 'jesus', 'stern', 'JESUS · PRESO', 'mãos amarradas; o olhar\nfirme de Lucas 22:61'),
            ('jesus_praia', 'jesus', 'joy', 'JESUS · NA PRAIA', 'mão estendida, pão;\n"Venha comigo!"'),
            ('empregada', 'empregada', 'talk', 'A EMPREGADA', 'véu vermelho; o dedo\nda 1ª acusação'),
            ('homem', 'homem', 'talk', 'O HOMEM (GUARDA)', 'capacete e lança;\n2ª acusação'),
            ('outro', 'outro', 'talk', 'O OUTRO', 'turbante azul; a 3ª,\n"também é galileu"')]
    rendered = []
    for kind, who, ex, nome, nota in figs:
        hs = {'pedro': 0.92, 'jesus': 0.9, 'empregada': 0.82, 'homem': 0.86, 'outro': 0.9}[who]
        rendered.append((figure(kind, who, ex, hs), nome, nota))
    slots = [360, 330, 330, 360, 360, 330, 330]
    scale = min([1300/max(im.height for im, _, _ in rendered)] + [sw/im.width for (im, _, _), sw in zip(rendered, slots)])
    base_y = 1380
    x = 20
    sil = []
    for (im, nome, nota), sw in zip(rendered, slots):
        im2 = im.resize((int(im.width*scale), int(im.height*scale)), Image.LANCZOS)
        if im2.width > sw:
            f = sw/im2.width; im2 = im2.resize((sw, int(im2.height*f)), Image.LANCZOS)
        sheet.paste(im2, (x + (sw - im2.width)//2, base_y - im2.height), im2)
        label(d, (x + sw//2, base_y + 40), nome, 28, INK)
        for k, line in enumerate(nota.split('\n')):
            label(d, (x + sw//2, base_y + 80 + k*30), line, 21, FINE, 'mm', FONT8)
        sil.append(im2)
        x += sw

    exprs = {'pedro': [('neutral', 'NEUTRO'), ('talk', 'FALANDO'), ('shock', 'MEDO'), ('grief', 'CHORO'), ('joy', 'ALEGRIA')],
             'jesus': [('neutral', 'NEUTRO'), ('talk', 'FALANDO'), ('stern', 'OLHAR FIRME'), ('blink', 'PISCA'), ('joy', 'SORRISO')]}
    for row, (who, nome) in enumerate((('pedro', 'PEDRO'), ('jesus', 'JESUS'))):
        y0 = 1580 + row*560
        label(d, (60, y0 + 20), f'CABEÇAS DE {nome}', 38, INK, 'lm')
        for i, (e, en) in enumerate(exprs[who]):
            h = head(who, e)
            h = h.crop(h.getbbox())
            f = 440/h.height; h = h.resize((int(h.width*f), 440), Image.LANCZOS)
            cxh = 260 + i*470
            sheet.paste(h, (cxh - h.width//2, y0 + 50), h)
            label(d, (cxh, y0 + 515), en, 30, INK)

    # objetos: as duas fogueiras (o mesmo objeto) e o galo
    y0 = 2700
    label(d, (60, y0), 'OBJETOS', 38, INK, 'lm')
    f1, f2, g = fogueira(False), fogueira(True), galo()
    for im, xx, nome in ((f1, 60, 'BRASAS 1 · PÁTIO (noite)'), (f2, 560, 'BRASAS 2 · PRAIA (manhã)'), (g, 1060, 'O GALO')):
        f = 360/im.height; im = im.resize((int(im.width*f), 360), Image.LANCZOS)
        sheet.paste(im, (xx, y0 + 40), im)
        label(d, (xx + im.width//2, y0 + 425), nome, 24, INK)
    # silhuetas
    xs = 1560
    label(d, (xs, y0), 'SILHUETA (64 px, ampliada 3x)', 26, INK, 'lm')
    yy = y0 + 40
    for i, im in enumerate(sil):
        a = im.getchannel('A')
        s = Image.new('RGBA', im.size, INK + (255,)); s.putalpha(a)
        f = 64/im.height; s = s.resize((max(1, int(im.width*f)), 64), Image.LANCZOS)
        big = s.resize((s.width*3, s.height*3), Image.NEAREST)
        sheet.paste(big, (xs + (i % 4)*200, yy + (i//4)*210), big)
    out = os.path.join(OUT, 'ficha_elenco_duas_fogueiras.png')
    sheet.save(out)
    sheet.resize((SW//2, SH//2), Image.LANCZOS).save(os.path.join(OUT, 'ficha_pedro_preview.png'))
    print(out)

if __name__ == '__main__':
    main()
