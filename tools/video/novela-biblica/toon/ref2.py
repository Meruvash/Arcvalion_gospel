"""Quadros de prova no traço da referência, desenhados em código (sem IA):
rosto anguloso de quadrinho, SOMBRAS PRETAS SÓLIDAS (sob o queixo, lado do nariz, gola), olho amendoado de pálpebra pesada,
lábio salmão, muitas sardas, cabelo em mechas com fios, hachura fina na roupa, fundo pintado desfocado com luz de cinema.
Cores medidas nos quadros da referência (pele ~#e8989c, lábio ~#f66e66). Uso: python3 ref2.py"""
import math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops
from kit import Canvas, hexc, mask_with, K
import samaritana_cast as SC

OUT = os.path.dirname(os.path.abspath(__file__))
FW, FH = 1080, 1920
BLK = hexc('#0c0a0d')
SKIN, SKIN_SH, SKIN_HI = hexc('#e8989c'), hexc('#c67a90'), hexc('#f4b4ac')
BLUSH, FRECK = hexc('#ee7f86'), hexc('#c8603e')
LIP, LIP_D = hexc('#f06e66'), hexc('#c4504e')
WHITE = hexc('#f6f1ee')
IRIS_J, IRIS_M = hexc('#7a5230'), hexc('#6e4a2c')
HAIR_J, HAIR_JL = hexc('#3a2218'), hexc('#6a4430')
HAIR_M = hexc('#2a1a16')
VEIL, VEIL_L, VEIL_D = hexc('#2f4f9a'), hexc('#5a7ccc'), hexc('#1b2b5a')
CREAM, CREAM_D = hexc('#ece2cc'), hexc('#c8b9a0')
RED, RED_D = hexc('#b8443a'), hexc('#7e2a26')
OCHRE, OCHRE_D = hexc('#d9a64a'), hexc('#a87a30')
CLAY, CLAY_D, CLAY_L = hexc('#c06a3e'), hexc('#82402a'), hexc('#e09868')
CAP = (240, 192, 44)
rng = np.random.default_rng(3)

def L(c, pts, w=2.2, closed=False, col=None):
    c.ink(pts, w, col or BLK, taper=0.15, wobble=0.25, closed=closed, swell=0.15)

def fill(c, pts, col, smooth=True):
    c.poly(pts, col, jitter=0.2, smooth=smooth)

def shade_in(c, region_pts, shadow_pts, col):
    """pinta 'shadow_pts' só dentro de 'region_pts' (sombra de borda dura)"""
    m = Canvas(c.w, c.h); m.poly(region_pts, col, jitter=0)
    s = Canvas(c.w, c.h); s.poly(shadow_pts, col, jitter=0, smooth=False)
    c.im.alpha_composite(mask_with(s.im, m.im))

def hatch(c, x0, y0, x1, y1, n, ang, length, w=1.1, col=None, seed=0):
    r = np.random.default_rng(seed)
    for k in range(n):
        x = r.uniform(x0, x1); y = r.uniform(y0, y1)
        L(c, [(x, y), (x + length*math.cos(ang), y + length*math.sin(ang))], w, col=col)

def freckles(c, cx, cy, rx, ry, n, seed=0):
    r = np.random.default_rng(seed)
    for k in range(n):
        a = r.uniform(0, 2*math.pi); d = math.sqrt(r.uniform(0, 1))
        x, y = cx + rx*d*math.cos(a), cy + ry*d*math.sin(a)
        rr = r.uniform(1.6, 3.6)
        c.d.ellipse([(x - rr)*K, (y - rr)*K, (x + rr)*K, (y + rr)*K], fill=FRECK + (int(r.uniform(150, 230)),))

def eye(c, x, y, w, h, iris, side, lid=0.35, lashes=False, look=0.0):
    """olho amendoado: branco, íris coberta pela pálpebra pesada, brilho, traço grosso de cima"""
    up = [(x - w, y + 2), (x - w*0.5, y - h), (x + w*0.4, y - h*1.05), (x + w, y - h*0.1)]
    lo = [(x + w, y - h*0.1), (x + w*0.4, y + h*0.7), (x - w*0.5, y + h*0.65), (x - w, y + 2)]
    shape = up + lo[1:-1]
    fill(c, shape, WHITE)
    ix = x + look*w*0.35
    ir = c.ellipse_pts(ix, y + h*0.05, h*0.82, h*0.82, 16); fill(c, ir, iris)
    c.d.ellipse([(ix - h*0.38)*K, (y + h*0.05 - h*0.38)*K, (ix + h*0.38)*K, (y + h*0.05 + h*0.38)*K], fill=BLK + (255,))
    c.d.ellipse([(ix - h*0.5)*K, (y - h*0.45)*K, (ix - h*0.18)*K, (y - h*0.13)*K], fill=WHITE + (255,))
    # pálpebra pesada (pele) cobrindo o alto da íris
    lidp = [(x - w - 4, y - 2), (x - w*0.5, y - h - 6), (x + w*0.4, y - h*1.05 - 6), (x + w + 4, y - h*0.1 - 2),
            (x + w*0.4, y - h*1.05 + h*2*lid), (x - w*0.5, y - h + h*2*lid)]
    fill(c, lidp, SKIN if side < 0 else SKIN_SH)
    L(c, [(x - w - 6, y + 4), (x - w*0.5, y - h + h*2*lid), (x + w*0.4, y - h*1.05 + h*2*lid), (x + w + 8, y - h*0.1 + 2)], 4.6)
    L(c, [(x + side*w*1.0, y - h*0.1), (x + side*w*1.25, y - h*0.4)], 3.0)                      # rabinho do olho
    L(c, [(x - w*0.7, y + h*0.62), (x, y + h*0.78), (x + w*0.7, y + h*0.5)], 1.4)                 # pálpebra de baixo
    L(c, [(x - w*0.8, y - h*1.6), (x, y - h*1.85), (x + w*0.8, y - h*1.5)], 1.6)                  # vinco
    L(c, [(x - w*0.5, y + h*1.25), (x + w*0.4, y + h*1.2)], 1.1)                                  # bolsa
    if lashes:
        for k in range(4):
            px = x - w*0.6 + k*w*0.45
            L(c, [(px, y - h + h*2*lid - 2), (px + side*6 + (k - 1.5)*3, y - h + h*2*lid - 18)], 1.8)

def brow(c, pts, thick, col, seed=0):
    up = [(x, y - thick*(0.6 if 0 < i < len(pts) - 1 else 0.3)) for i, (x, y) in enumerate(pts)]
    dn = [(x, y + thick*0.4) for x, y in pts[::-1]]
    fill(c, up + dn, col)
    r = np.random.default_rng(seed)
    for k in range(18):
        t = r.uniform(0, 1); i = min(len(pts) - 2, int(t*(len(pts) - 1))); f = t*(len(pts) - 1) - i
        x = pts[i][0] + (pts[i + 1][0] - pts[i][0])*f; y = pts[i][1] + (pts[i + 1][1] - pts[i][1])*f
        L(c, [(x, y + thick*0.3), (x + r.uniform(4, 10), y - thick*0.7)], 1.0)

def hair_clump(c, root, tip, width, col, strands=4, bend=0.0, seed=0):
    """mecha: um gomo de cabelo com fios por dentro; a ponta quebra o contorno"""
    (x0, y0), (x1, y1) = root, tip
    dx, dy = x1 - x0, y1 - y0; ln = math.hypot(dx, dy) or 1; nx, ny = -dy/ln, dx/ln
    mx, my = (x0 + x1)/2 + nx*bend, (y0 + y1)/2 + ny*bend
    pts = [(x0 - nx*width/2, y0 - ny*width/2), (mx - nx*width*0.45, my - ny*width*0.45), (x1, y1),
           (mx + nx*width*0.45, my + ny*width*0.45), (x0 + nx*width/2, y0 + ny*width/2)]
    fill(c, pts, col); L(c, pts[:4], 1.8)
    r = np.random.default_rng(seed)
    for k in range(strands):
        o = r.uniform(-0.35, 0.35)*width
        L(c, [(x0 + nx*o, y0 + ny*o), (mx + nx*o*0.8, my + ny*o*0.8), (x1 + nx*o*0.3 + (mx - x1)*0.2, y1 + ny*o*0.3 + (my - y1)*0.2)], 1.0,
          col=hexc('#120c0a'))

# ================================================================ cabeça de Jesus (de frente), em coordenadas do quadro
def jesus_close(c, cx, top, s=1.0, talk=False, part='all'):
    P = lambda x, y: (cx + x*s, top + y*s)
    if part == 'back':
        back = [P(-230, 60), P(-270, 320), P(-290, 640), P(-310, 900), P(310, 900), P(290, 640), P(270, 320), P(230, 60), P(0, -40)]
        fill(c, back, HAIR_J); L(c, back, 2.4, closed=True)
        return
    # cabelo de trás: cai até os ombros em mechas
    if part == 'all':
        back = [P(-230, 60), P(-270, 320), P(-280, 640), P(-300, 900), P(-200, 960), P(200, 960), P(300, 900), P(280, 640), P(270, 320), P(230, 60), P(0, -40)]
        fill(c, back, HAIR_J); L(c, back, 2.4, closed=True)
    for k in range(6):                                  # mechas que caem pela frente dos ombros, afinando
        sg = -1 if k < 3 else 1; i = k % 3
        hair_clump(c, P(sg*(178 + i*26), 300 + i*40), P(sg*(214 + i*22), 860 + i*30), 66*s, HAIR_J, 3, bend=sg*18, seed=k)
    # pescoço com a sombra preta sólida sob o queixo
    neck = [P(-112, 560), P(112, 560), P(124, 690), P(0, 800), P(-124, 690)]
    fill(c, neck, SKIN, smooth=False)
    shade_in(c, neck, [P(20, 560), P(140, 560), P(140, 820), P(40, 820)], SKIN_SH)
    fill(c, [P(-90, 600), P(-20, 690), P(60, 700), P(124, 640), P(124, 560), P(-60, 560)], BLK, smooth=False)
    L(c, [P(-112, 600), P(-122, 690)], 2.2); L(c, [P(112, 600), P(122, 690)], 2.2)
    # rosto anguloso
    face = [P(-150, 120), P(-185, 230), P(-190, 360), P(-172, 470), P(-130, 580), P(-60, 650), P(0, 668), P(60, 650), P(130, 580),
            P(172, 470), P(190, 360), P(185, 230), P(150, 120), P(0, 70)]
    fill(c, face, SKIN)
    shade_in(c, face, [P(60, 60), P(260, 60), P(260, 700), P(70, 700), P(120, 470), P(90, 330)], SKIN_SH)   # lado na sombra
    fill(c, [P(-150, 380), P(-110, 372), P(-104, 392), P(-146, 400)], SKIN_HI)                                # luz na maçã
    for sgn, col in ((-1, BLUSH), (1, hexc('#d0708a'))):
        b = c.ellipse_pts(cx + sgn*112*s, top + 432*s, 36*s, 26*s, 14); c.poly(b, col + (210,) if False else col, jitter=0)
    freckles(c, cx, top + 405*s, 150*s, 45*s, 70, seed=1)
    L(c, face, 2.6, closed=True)
    # sobrancelhas grossas e retas
    brow(c, [P(-150, 268), P(-100, 256), P(-40, 262)], 16*s, HAIR_J, 1)
    brow(c, [P(40, 262), P(100, 254), P(152, 266)], 16*s, HAIR_J, 2)
    eye(c, cx - 88*s, top + 318*s, 48*s, 21*s, IRIS_J, -1, lid=0.42)
    eye(c, cx + 88*s, top + 318*s, 48*s, 21*s, IRIS_J, 1, lid=0.42)
    # nariz longo: linha do lado da sombra + mancha preta sólida + narinas
    fill(c, [P(14, 300), P(30, 420), P(58, 470), P(40, 488), P(18, 470), P(12, 380)], BLK)
    L(c, [P(-6, 300), P(-16, 420), P(-40, 468), P(-30, 488)], 2.0)
    L(c, [P(-34, 486), P(-10, 496), P(10, 494), P(36, 488)], 2.4)
    c.d.ellipse([P(-30, 478)[0]*K, P(-30, 478)[1]*K, P(-14, 486)[0]*K, P(-14, 486)[1]*K], fill=BLK + (255,))
    # barba cheia em mechas e bigode; lábio salmão
    beard = [P(-178, 470), P(-160, 580), P(-110, 680), P(-40, 730), P(40, 730), P(110, 680), P(160, 580), P(178, 470),
             P(130, 540), P(70, 560), P(20, 600), P(-20, 600), P(-70, 560), P(-130, 540)]
    fill(c, beard, HAIR_J)
    for k in range(12):
        x = -140 + k*26
        hair_clump(c, P(x, 560 + abs(x)*0.1), P(x*1.05 + (6 if k % 2 else -6), 690 + (40 - abs(x)*0.25)), 34*s, HAIR_J, 2, bend=6, seed=20 + k)
    fill(c, [P(-130, 640), P(-40, 720), P(40, 722), P(130, 640), P(150, 700), P(40, 760), P(-40, 758), P(-150, 700)], hexc('#1c100c'))
    L(c, beard[:8], 2.4)
    lip_y = 575
    if talk:
        mo = [P(-34, lip_y - 6), P(0, lip_y - 10), P(34, lip_y - 6), P(22, lip_y + 22), P(0, lip_y + 26), P(-22, lip_y + 22)]
        fill(c, mo, hexc('#4a1418')); fill(c, [P(-24, lip_y - 4), P(24, lip_y - 4), P(20, lip_y + 4), P(-20, lip_y + 4)], WHITE, smooth=False)
        L(c, mo, 2.0, closed=True)
    lo = [P(-36, lip_y + 18), P(0, lip_y + 14), P(36, lip_y + 18), P(20, lip_y + 34), P(-20, lip_y + 34)]
    fill(c, lo, LIP); L(c, lo[2:] + [lo[0]], 1.6)
    must = [P(-80, lip_y - 4), P(-40, lip_y - 30), P(0, lip_y - 22), P(40, lip_y - 30), P(80, lip_y - 4), P(40, lip_y - 12), P(0, lip_y - 10), P(-40, lip_y - 12)]
    fill(c, must, HAIR_J); L(c, must, 1.8, closed=True)
    for k in range(8):
        x = -70 + k*20
        L(c, [P(x, lip_y - 24), P(x + 6, lip_y - 6)], 1.0, col=hexc('#120c0a'))
    # cabelo da frente repartido no meio, mechas sobre a testa
    for k in range(7):
        sg = -1 if k < 4 else 1; i = k if k < 4 else k - 4
        hair_clump(c, P(sg*(10 + i*30), 40 + i*6), P(sg*(110 + i*36), 230 + i*30), 80*s, HAIR_J, 4, bend=-sg*24, seed=40 + k)
    for k in range(4):
        x = -60 + k*40
        L(c, [P(x, 40), P(x + 8, 10), P(x + 22, 26)], 1.4)

# ================================================================ cabeça da samaritana
def mulher_close(c, cx, top, s=1.0, expr='smirk'):
    P = lambda x, y: (cx + x*s, top + y*s)
    veil = [P(-330, 1700), P(-290, 560), P(-250, 250), P(-160, 40), P(0, -20), P(160, 40), P(250, 250), P(290, 560), P(330, 1700)]
    fill(c, veil, VEIL); L(c, veil, 2.4)
    for sgn in (-1, 1):
        fill(c, [P(sgn*190, 480), P(sgn*290, 560), P(sgn*330, 1700), P(sgn*200, 1700)], VEIL_D)
        for k in range(5):
            L(c, [P(sgn*(190 + k*20), 300 + k*40), P(sgn*(220 + k*22), 1680)], 1.3)
    neck = [P(-92, 540), P(92, 540), P(100, 640), P(0, 700), P(-100, 640)]
    fill(c, neck, SKIN, smooth=False)
    shade_in(c, neck, [P(20, 540), P(118, 540), P(118, 780), P(50, 780)], SKIN_SH)
    fill(c, [P(-70, 580), P(-10, 640), P(50, 646), P(104, 600), P(104, 540), P(-50, 540)], BLK, smooth=False)
    face = [P(-138, 150), P(-168, 250), P(-172, 360), P(-150, 460), P(-104, 548), P(-46, 600), P(0, 614), P(46, 600), P(104, 548),
            P(150, 460), P(172, 360), P(168, 250), P(138, 150), P(0, 110)]
    fill(c, face, SKIN)
    shade_in(c, face, [P(70, 100), P(240, 100), P(240, 640), P(60, 640), P(110, 450), P(90, 330)], SKIN_SH)
    fill(c, [P(-138, 380), P(-100, 372), P(-96, 390), P(-134, 398)], SKIN_HI)
    for sgn, col in ((-1, BLUSH), (1, hexc('#d0708a'))):
        c.poly(c.ellipse_pts(cx + sgn*104*s, top + 424*s, 36*s, 26*s, 14), col, jitter=0)
    freckles(c, cx, top + 400*s, 140*s, 48*s, 110, seed=7)
    L(c, face, 2.6, closed=True)
    raised = expr == 'smirk'
    brow(c, [P(-140, 262 - (26 if raised else 0)), P(-96, 240 - (30 if raised else 0)), P(-44, 252 - (14 if raised else 0))], 8*s, HAIR_M, 3)
    brow(c, [P(44, 256), P(96, 248), P(140, 262)], 8*s, HAIR_M, 4)
    eye(c, cx - 82*s, top + 318*s, 46*s, 22*s, IRIS_M, -1, lid=0.28 if raised else 0.36, lashes=True, look=0.5)
    eye(c, cx + 82*s, top + 318*s, 46*s, 22*s, IRIS_M, 1, lid=0.42, lashes=True, look=0.5)
    fill(c, [P(10, 330), P(22, 420), P(44, 462), P(28, 476), P(12, 462), P(8, 390)], BLK)
    L(c, [P(-6, 320), P(-12, 420), P(-32, 458), P(-24, 476)], 1.8)
    L(c, [P(-28, 474), P(-6, 484), P(10, 482), P(30, 476)], 2.2)
    ly = 540
    if expr == 'smirk':      # meio sorriso irônico, um canto sobe
        up = [P(-44, ly), P(-16, ly - 12), P(0, ly - 8), P(16, ly - 12), P(50, ly - 10), P(20, ly + 4), P(-20, ly + 4)]
        lo = [P(-40, ly + 2), P(0, ly + 6), P(48, ly - 8), P(24, ly + 24), P(-16, ly + 26)]
        fill(c, up, LIP_D); fill(c, lo, LIP); L(c, [P(-44, ly), P(0, ly + 4), P(52, ly - 10)], 2.0)
        L(c, [P(50, ly - 10), P(62, ly - 20)], 1.6)
    else:
        mo = [P(-40, ly - 4), P(0, ly - 10), P(40, ly - 4), P(24, ly + 26), P(0, ly + 30), P(-24, ly + 26)]
        fill(c, mo, hexc('#4a1418')); fill(c, [P(-28, ly - 4), P(28, ly - 4), P(24, ly + 5), P(-24, ly + 5)], WHITE, smooth=False)
        L(c, mo, 2.0, closed=True)
    # cabelo cheio por baixo do véu: franja repartida no meio cobrindo o alto da testa e mechas pelas laterais do rosto
    hair = [P(-176, 200), P(-120, 130), P(-40, 112), P(0, 120), P(40, 112), P(120, 130), P(176, 200), P(182, 330), P(170, 450),
            P(150, 470), P(138, 360), P(120, 262), P(70, 226), P(16, 214), P(0, 200), P(-16, 214), P(-70, 226), P(-120, 262),
            P(-138, 360), P(-150, 470), P(-170, 450), P(-182, 330)]
    fill(c, hair, HAIR_M); L(c, hair, 2.0, closed=True)
    for sg in (-1, 1):
        for k in range(4):                              # mechas com fios na franja
            hair_clump(c, P(sg*(8 + k*34), 126), P(sg*(40 + k*36), 222 + k*12), 44*s, HAIR_M, 3, bend=-sg*12, seed=60 + k + (10 if sg > 0 else 0))
        for k in range(2):                              # mechas descendo pelas têmporas até o queixo
            hair_clump(c, P(sg*(150 + k*16), 240), P(sg*(152 + k*14), 470 + k*30), 40*s, HAIR_M, 2, bend=sg*10, seed=80 + k + (10 if sg > 0 else 0))
    for k in range(10):                                 # brilho no cabelo
        x = -120 + k*26
        L(c, [P(x, 140 + abs(x)*0.3), P(x + 8, 190 + abs(x)*0.25)], 1.0, col=hexc('#5a3a2e'))
    front = [P(-190, 260), P(-170, 120), P(-90, 40), P(0, 20), P(90, 40), P(170, 120), P(190, 260), P(150, 180), P(70, 130), P(0, 118),
             P(-70, 130), P(-150, 180)]
    fill(c, front, VEIL); L(c, front, 2.4, closed=True)
    c.ink([P(-178, 200), P(-90, 120), P(0, 104), P(90, 120), P(178, 200)], 9*s, OCHRE, taper=0.1, swell=0.05)
    for k in range(9):
        x = -150 + k*38
        L(c, [P(x, 60 + abs(x)*0.3), P(x + 14, 150 + abs(x)*0.2)], 1.2, col=VEIL_L)
    for sgn in (-1, 1):
        c.d.ellipse([(cx + sgn*176*s - 12)*K, (top + 400*s)*K, (cx + sgn*176*s + 12)*K, (top + 428*s)*K], outline=OCHRE + (255,), width=int(7*K))

# ================================================================ fundo pintado e acabamento
def noise(h, w, scale, seed):
    r = np.random.default_rng(seed)
    sm = r.normal(0, 1, (max(2, h//scale), max(2, w//scale))).astype(np.float32)
    return np.asarray(Image.fromarray(sm).resize((w, h), Image.BICUBIC))

def fundo(sun=(820, 560), blur=18, tarde=True):
    yy, xx = np.mgrid[0:FH, 0:FW].astype(np.float32)
    y = yy/FH
    top_c = np.array([70, 80, 140], np.float32) if tarde else np.array([110, 150, 210], np.float32)
    hz = np.array([241, 136, 106], np.float32) if tarde else np.array([246, 214, 168], np.float32)
    a = top_c*(1 - y[..., None])**1.3 + hz*(1 - (1 - y[..., None])**1.3)
    g = np.exp(-(((xx - sun[0])/230)**2 + ((yy - sun[1])/230)**2))[..., None]
    g2 = np.exp(-(((xx - sun[0])/700)**2 + ((yy - sun[1])/560)**2))[..., None]
    a = a*(1 - 0.92*g) + np.array([255, 238, 196], np.float32)*0.92*g
    a = a*(1 - 0.4*g2) + np.array([255, 186, 126], np.float32)*0.4*g2
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA')
    d = ImageDraw.Draw(im, 'RGBA')
    for k, (base, amp, col) in enumerate(((900, 120, (176, 128, 150)), (1010, 150, (140, 96, 128)), (1110, 70, (102, 70, 100)))):
        pts = [(0, FH)] + [(x, base - amp*(0.55 + 0.45*math.sin(x/160 + k*2.3))) for x in range(0, FW + 41, 40)] + [(FW, FH)]
        d.polygon(pts, fill=col + (255,))
    for k in range(18):
        x = rng.uniform(-40, FW + 40); yb = rng.uniform(1100, 1230); r = rng.uniform(30, 70)
        d.ellipse([x - r, yb - r*0.8, x + r, yb + r*0.6], fill=(84, 70, 66, 255))
    d.polygon([(0, 1210), (FW, 1180), (FW, FH), (0, FH)], fill=(190, 128, 92, 255))
    im = im.filter(ImageFilter.GaussianBlur(blur))
    a = np.asarray(im.convert('RGB')).astype(np.float32)
    ang = np.arctan2(yy - sun[1], xx - sun[0])
    rays = (0.5 + 0.5*np.sin(ang*7 + 0.5))**3*np.exp(-np.hypot(xx - sun[0], yy - sun[1])/700)
    rays = np.asarray(Image.fromarray((rays*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(14))).astype(np.float32)/255
    a = a + np.array([255, 214, 160], np.float32)*0.16*rays[..., None] + noise(FH, FW, 140, 3)[..., None]*4
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA')

def luz(img_fig, sun, warmth=1.0):
    """luz quente vindo do sol por cima da figura; o lado oposto esfria; contorno de luz na borda virada para o sol"""
    a = np.asarray(img_fig).astype(np.float32)
    h, w = a.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    d = np.hypot(xx - sun[0], yy - sun[1])
    lit = np.clip(1.15 - d/1500, 0, 1)[..., None]*warmth
    warm = np.array([1.08, 0.96, 0.86], np.float32); cool = np.array([0.80, 0.78, 0.95], np.float32)
    a[..., :3] = np.clip(a[..., :3]*(cool*(1 - lit) + warm*lit), 0, 255)
    al = Image.fromarray(a[..., 3].astype(np.uint8))
    edge = np.asarray(ImageChops.subtract(al, al.filter(ImageFilter.MinFilter(7)))).astype(np.float32)/255
    sm = np.asarray(al.filter(ImageFilter.GaussianBlur(5))).astype(np.float32)
    gx, gy = np.gradient(sm, axis=1), np.gradient(sm, axis=0)
    face = np.clip(-(gx*(xx - sun[0]) + gy*(yy - sun[1]))/(d + 1)/6, 0, 1)
    rim = np.clip(edge*face*2.5, 0, 1)[..., None]
    a[..., :3] = a[..., :3]*(1 - rim) + np.array([255, 228, 176], np.float32)*rim
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

def acabamento(img, seed=0):
    a = np.asarray(img.convert('RGB')).astype(np.float32)
    yy, xx = np.mgrid[0:FH, 0:FW].astype(np.float32)
    vig = np.clip(1 - 0.32*(((xx - FW/2)/(FW*0.8))**2 + ((yy - FH*0.42)/(FH*0.7))**2), 0.6, 1)[..., None]
    a *= vig
    bl = np.asarray(Image.fromarray(np.clip((a - 170)*2.2, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(24))).astype(np.float32)
    a = 255 - (255 - a)*(1 - 0.38*bl/255)
    a += np.random.default_rng(seed).normal(0, 4.0, a.shape[:2])[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

def poeira(img, sun, n=150, seed=1):
    r = np.random.default_rng(seed)
    lay = Image.new('RGBA', (FW, FH), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for k in range(n):
        x = r.uniform(0, FW); y = r.uniform(0, FH*0.85)
        near = math.exp(-math.hypot(x - sun[0], y - sun[1])/650); rr = r.uniform(1.2, 4.0)
        d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(255, 226, 170, int(50 + 190*near)))
    img = Image.alpha_composite(img, lay.filter(ImageFilter.GaussianBlur(5)))
    return Image.alpha_composite(img, lay.filter(ImageFilter.GaussianBlur(1.0)))

def legenda(img, txt, y=1450):
    d = ImageDraw.Draw(img); f = ImageFont.truetype(SC.FONT, 84)
    d.text((FW/2 + 5, y + 6), txt, font=f, fill=(20, 12, 8), anchor='mm', stroke_width=11, stroke_fill=(20, 12, 8))
    d.text((FW/2, y), txt, font=f, fill=CAP, anchor='mm', stroke_width=10, stroke_fill=(28, 18, 10))
    return img

# ================================================================ roupas dos closes
def roupa_jesus(c, cx, top, s=1.0):
    P = lambda x, y: (cx + x*s, top + y*s)
    tun = [P(-560, 1990), P(-480, 1080), P(-260, 960), P(-120, 940), P(0, 1040), P(120, 940), P(260, 960), P(480, 1080), P(560, 1990)]
    fill(c, tun, CREAM); L(c, tun, 2.4)
    fill(c, [P(-120, 940), P(0, 1040), P(120, 940), P(80, 1000), P(0, 1110), P(-80, 1000)], BLK)          # sombra da gola
    for k in range(8):
        x = -420 + k*110
        L(c, [P(x, 1120 + (k % 2)*30), P(x + 20, 1960)], 1.2)
    m = [P(-560, 1990), P(-500, 1060), P(-280, 950), P(-180, 960), P(80, 1990)]                         # manto vermelho no ombro
    fill(c, m, RED); L(c, m, 2.4)
    fill(c, [P(-300, 1120), P(-160, 1000), P(80, 1990), P(-100, 1990)], RED_D)
    hatch(c, cx - 480*s, top + 1100*s, cx - 60*s, top + 1960*s, 60, 1.15, 26*s, 1.0, seed=5)
    for k in range(5):
        L(c, [P(-450 + k*70, 1080 + k*20), P(-300 + k*90, 1990)], 1.4)

def roupa_mulher(c, cx, top, s=1.0):
    P = lambda x, y: (cx + x*s, top + y*s)
    d = [P(-560, 1990), P(-470, 1050), P(-250, 950), P(-110, 940), P(0, 990), P(110, 940), P(250, 950), P(470, 1050), P(560, 1990)]
    fill(c, d, OCHRE); L(c, d, 2.4)
    fill(c, [P(-110, 940), P(0, 990), P(110, 940), P(70, 980), P(0, 1040), P(-70, 980)], BLK)
    hatch(c, cx - 500*s, top + 1080*s, cx + 500*s, top + 1960*s, 90, 1.2, 22*s, 1.0, col=OCHRE_D, seed=9)
    for k in range(7):
        L(c, [P(-400 + k*130, 1100 + (k % 2)*40), P(-380 + k*130, 1960)], 1.2)
    p = [P(220, 1260), P(330, 1250), P(340, 1350), P(226, 1360)]
    fill(c, p, OCHRE_D); L(c, p, 1.4, closed=True); c.dash_row(p + [p[0]], gap=12, length=7, w=1.0, color=BLK, angle_off=1.57)

def pote_ombro(c, cx, top, s=1.0):
    P = lambda x, y: (cx + x*s, top + y*s)
    jar = [P(-60, 0), P(60, 0), P(70, 40), P(160, 130), P(176, 260), P(140, 380), P(0, 440), P(-140, 380), P(-176, 260), P(-160, 130), P(-70, 40)]
    fill(c, jar, CLAY)
    shade_in(c, jar, [P(40, -20), P(240, -20), P(240, 470), P(20, 470), P(90, 250)], CLAY_D)
    fill(c, [P(-130, 150), P(-96, 140), P(-112, 300), P(-146, 300)], CLAY_L)
    L(c, jar, 2.6, closed=True)
    c.ink([P(-172, 220), P(0, 236), P(172, 220)], 7*s, CLAY_L, taper=0.05)
    hatch(c, cx + 40*s, top + 180*s, cx + 160*s, top + 380*s, 30, 1.0, 20*s, 1.0, seed=11)
    fill(c, c.ellipse_pts(cx, top, 64*s, 16*s, 14), CLAY_D); L(c, c.ellipse_pts(cx, top, 64*s, 16*s, 14), 2.0, closed=True)

def mao_pote(c, x, y, s=1.0):
    P = lambda a, b: (x + a*s, y + b*s)
    arm = [P(-60, 420), P(40, 420), P(70, 60), P(-30, 40)]
    fill(c, arm, SKIN); shade_in(c, arm, [P(10, 0), P(90, 0), P(90, 440), P(20, 440)], SKIN_SH); L(c, arm, 2.2, closed=True)
    hatch(c, x - 40*s, y + 120*s, x + 40*s, y + 380*s, 30, -1.2, 10*s, 0.9, seed=13)       # pelinhos
    hand = [P(-70, 70), P(-80, -10), P(-50, -70), P(10, -90), P(70, -60), P(90, 10), P(60, 70)]
    fill(c, hand, SKIN); L(c, hand, 2.2, closed=True)
    for k in range(3):
        L(c, [P(-40 + k*34, -78 + k*6), P(-30 + k*34, -30)], 1.4)

# ================================================================ quadros
def quadro_jesus():
    sun = (900, 520)
    bg = fundo(sun)
    c = Canvas(FW, FH, seed=1)
    jesus_close(c, 540, 300, s=1.02, talk=True, part='back')
    roupa_jesus(c, 540, 60)
    jesus_close(c, 540, 300, s=1.02, talk=True, part='front')
    fig = luz(c.finish(1.0), sun)
    img = bg.copy(); img.alpha_composite(fig)
    img = poeira(img, sun)
    return legenda(acabamento(img, 1), 'me dê um pouco de água.')

def quadro_mulher():
    sun = (260, 520)
    bg = fundo(sun)
    c = Canvas(FW, FH, seed=2)
    pote_ombro(c, 840, 330, s=1.05)
    roupa_mulher(c, 540, 80)
    mao_pote(c, 770, 760, s=1.05)
    mulher_close(c, 520, 330, s=1.0, expr='smirk')
    fig = luz(c.finish(1.0), sun)
    img = bg.copy(); img.alpha_composite(fig)
    # Jesus em primeiro plano, de costas e fora de foco, à direita (por cima do ombro)
    fg = Image.new('RGBA', (FW, FH), (0, 0, 0, 0)); d = ImageDraw.Draw(fg)
    d.polygon([(FW - 420, FH), (FW - 380, 1600), (FW - 160, 1480), (FW + 160, 1500), (FW + 200, FH)], fill=(150, 52, 46, 255))
    d.ellipse([FW - 330, 1080, FW + 220, 1640], fill=(40, 26, 22, 255))
    for k in range(8):
        x0 = FW - 300 + k*60
        d.line([(x0, 1120 + abs(k - 4)*20), (x0 - 20, 1420), (x0 - 6, 1580)], fill=(74, 50, 40, 255), width=8)
    d.line([(FW - 300, 1110), (FW - 340, 1300), (FW - 300, 1480)], fill=(255, 214, 160, 255), width=9)
    img.alpha_composite(fg.filter(ImageFilter.GaussianBlur(14)))
    img = poeira(img, sun, seed=2)
    return legenda(acabamento(img, 2), 'O senhor é judeu,')

def quadro_aberto():
    """plano aberto ao entardecer: o poço, Jesus sentado na borda, ela chegando com o pote; sombras longas"""
    sun = (860, 760)
    bg = fundo(sun, blur=3)
    img = bg.copy()
    d = ImageDraw.Draw(img, 'RGBA')
    # sombras longas azuladas no chão, para a esquerda (sol à direita, baixo)
    for (x, w_) in ((470, 300), (860, 220)):
        d.polygon([(x - 50, 1560), (x + 50, 1560), (x - 520, 1700), (x - 640, 1680)], fill=(70, 60, 120, 120))
    pw = SC.poco(0.36)
    a = np.asarray(pw).astype(np.float32); a[..., :3] *= np.array([1.05, 0.9, 0.85], np.float32)
    pw = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    def put(fig, x, feet, h):
        s = h/fig.height; f = fig.resize((int(fig.width*s), int(fig.height*s)), Image.LANCZOS)
        f = luz(f, (sun[0] - (x - f.width/2), sun[1] - (feet - f.height)))
        img.alpha_composite(f, (int(x - f.width/2), int(feet - f.height)))
    img.alpha_composite(pw, (int(300 - pw.width/2), 1380))
    put(SC.figure('jesus', 'neutral', 'sit_offer', 'tarde'), 500, 1600, 560)
    put(SC.figure('mulher', 'neutral', 'pote_ombro', 'tarde'), 860, 1640, 680)
    img = poeira(img, sun, seed=3)
    return legenda(acabamento(img, 3), 'Era mais ou menos meio-dia')

if __name__ == '__main__':
    os.makedirs(os.path.join(OUT, 'ref2'), exist_ok=True)
    for nome, fn in (('ref2_jesus', quadro_jesus), ('ref2_mulher', quadro_mulher), ('ref2_aberto', quadro_aberto)):
        fn().save(os.path.join(OUT, 'ref2', nome + '.png')); print(nome)
