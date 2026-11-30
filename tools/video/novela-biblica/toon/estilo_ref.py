"""Teste do estilo da referência (docs/video/novela-biblica/PROMPT_ESTILO_REFERENCIA.md), só em código.
Close de Pedro na fogueira, à noite: traço preto fino, pele rosa, olho de íris azul, cenário pintado com luz e foco raso."""
import math, os
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from kit import Canvas, hexc, catmull, mask_with, K

OUT = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(OUT, 'fonts/package/files/nunito-latin-900-normal.woff')
FW, FH = 1080, 1920

# paleta medida na referência
BLK = hexc('#0b0b0e')
SKIN, SKIN_W, SKIN_SH = hexc('#d690a7'), hexc('#cc6a7f'), hexc('#b47390')
BLUSH, FRECK = hexc('#e8737f'), hexc('#d9733f')
HAIR, HAIR_L = hexc('#2e1c18'), hexc('#4a2f27')
IRIS, WHITE = hexc('#5b9ad6'), hexc('#f3eef0')
CLOAK, CLOAK_D = hexc('#8a5a3c'), hexc('#5e3a28')
TUNIC = hexc('#6f7fa8')
NAVY, NAVY2, NAVY3 = hexc('#141a33'), hexc('#242b49'), hexc('#2c447b')
EMBER, FIREL, WARM = hexc('#ff8a3a'), hexc('#ffc56b'), hexc('#eeb894')
CAP = (240, 192, 44)

def line(c, pts, w=2.0, closed=False):
    """traço da referência: preto, fino e quase uniforme"""
    c.ink(pts, w, BLK, taper=0.12, wobble=0.25, closed=closed, swell=0.12)

# ================================================================ cabeça no estilo da referência
@lru_cache(maxsize=None)
def head(expr='shock'):
    c = Canvas(700, 860, seed=5)
    cx, cy, rx, ry = 350, 420, 205, 250
    shock, talk, grief = expr == 'shock', expr == 'talk', expr == 'grief'
    drop = 26 if shock else 0
    # rosto: forma mais natural (testa larga, maxilar quadrado)
    c.reseed(1)
    face = []
    for i in range(28):
        a = 2*math.pi*i/28 - math.pi/2
        x, y = cx + rx*math.cos(a), cy + ry*math.sin(a)
        s = math.sin(a)
        if s > 0.3:
            x += math.cos(a)*34*s**2; y += drop*s**3
        face.append((x, y))
    # orelhas
    for sgn in (-1, 1):
        ex = cx + sgn*(rx - 6)
        ear = [(ex, 380), (ex + sgn*34, 368), (ex + sgn*46, 410), (ex + sgn*32, 470), (ex, 478)]
        c.poly(ear, SKIN, jitter=0.2); line(c, ear, 2.0)
        line(c, [(ex + sgn*14, 392), (ex + sgn*28, 420), (ex + sgn*16, 452)], 1.4)
    c.poly(face, SKIN, jitter=0.15)
    mask = Canvas(700, 860); mask.poly(face, SKIN, jitter=0.15)
    # luz da fogueira: lado esquerdo e de baixo quente; direito em sombra azulada
    sh = Canvas(700, 860, seed=2)
    sh.poly([(cx + 40, 160), (cx + 320, 160), (cx + 320, 760), (cx + 90, 760), (cx + 70, 520), (cx + 110, 380)], SKIN_SH, smooth=False, jitter=0)
    c.im.alpha_composite(mask_with(sh.im, mask.im))
    # bochechas chapadas e sardas
    c.reseed(3)
    for sgn, col in ((-1, BLUSH), (1, hexc('#c86f86'))):
        b = c.ellipse_pts(cx + sgn*120, 520, 38, 30, 14); c.poly(b, col, jitter=0)
    for k in range(46):
        x = cx + c.rng.uniform(-150, 150); y = c.rng.uniform(470, 560)
        if abs(x - cx) < 30: continue
        r = c.rng.uniform(1.8, 3.4)
        c.d.ellipse([(x - r)*K, (y - r)*K, (x + r)*K, (y + r)*K], fill=FRECK + (200,))
    line(c, face, 2.6, closed=True)
    # rugas finas de pescador (testa e pés de galinha)
    c.reseed(4)
    for yy in (268, 286, 304):
        line(c, [(cx - 80, yy + 4), (cx - 20, yy - 4), (cx + 30, yy), (cx + 85, yy - 6)], 1.2)
    for sgn in (-1, 1):
        for k in range(3):
            line(c, [(cx + sgn*150, 420 + k*10), (cx + sgn*178, 410 + k*16)], 1.0)
    # olhos: branco, íris azul, pupila, pálpebra pesada
    ey = 425
    for sgn in (-1, 1):
        ex = cx + sgn*86
        c.reseed(10 + sgn)
        if shock:
            e = c.ellipse_pts(ex, ey, 36, 38, 16); c.poly(e, WHITE, jitter=0); line(c, e, 2.2, closed=True)
            c.d.ellipse([(ex - 5)*K, (ey - 3)*K, (ex + 5)*K, (ey + 7)*K], fill=BLK + (255,))
            br = [(ex - 40, ey - 64), (ex, ey - 82), (ex + 40, ey - 66)]
        else:
            e = c.ellipse_pts(ex, ey + 4, 34, 18, 16); c.poly(e, WHITE, jitter=0)
            ir = c.ellipse_pts(ex + sgn*-2, ey + 6, 15, 15, 14); c.poly(ir, IRIS, jitter=0)
            c.d.ellipse([(ex - 6)*K, (ey)*K, (ex + 6)*K, (ey + 12)*K], fill=BLK + (255,))
            c.d.ellipse([(ex - 9)*K, (ey - 2)*K, (ex - 4)*K, (ey + 3)*K], fill=WHITE + (255,))
            low = 0.5 if grief else 0.15
            lid = [(ex - 38, ey - 20), (ex + 38, ey - 20), (ex + 36, ey - 10 + 26*low), (ex, ey - 8 + 30*low), (ex - 36, ey - 10 + 26*low)]
            c.poly(lid, SKIN_W, jitter=0)
            line(c, [(ex - 38, ey - 8 + 26*low), (ex, ey - 12 + 30*low), (ex + 38, ey - 6 + 26*low)], 3.2)
            line(c, [(ex - 30, ey + 22), (ex, ey + 26), (ex + 30, ey + 20)], 1.2)
            if grief:
                tr = [(ex + sgn*12, ey + 26), (ex + sgn*18, ey + 48), (ex + sgn*12, ey + 58), (ex + sgn*6, ey + 48)]
                c.poly(tr, hexc('#bcd3ef')); line(c, tr, 1.2, closed=True)
            br = ([(ex - sgn*40, ey - 52), (ex, ey - 58), (ex + sgn*40, ey - 78)] if grief
                  else [(ex - 40, ey - 50), (ex, ey - 60), (ex + 40, ey - 52)])
        c.ink(br, 7, HAIR, taper=0.35, swell=0.2, wobble=0.2)
        c.ticks(br[0][0], br[1][1] - 4, br[2][0], br[1][1] + 6, 8, 7, 1.0, BLK)
    # vincos de testa franzida, bolsas e maçãs do rosto (o rosto da referência é cheio de traço fino)
    c.reseed(15)
    for k in (-1, 1):
        line(c, [(cx + k*14, 372), (cx + k*20, 340)], 1.3)
        line(c, [(cx + k*60, 470), (cx + k*86, 478), (cx + k*112, 470)], 1.1)
        line(c, [(cx + k*66, 482), (cx + k*90, 492), (cx + k*114, 484)], 0.9)
        line(c, [(cx + k*150, 500), (cx + k*140, 540), (cx + k*118, 566)], 1.2)
    for k in range(14):
        x = cx + c.rng.uniform(-120, 120); y = c.rng.uniform(250, 330)
        line(c, [(x, y), (x + c.rng.uniform(10, 26), y + c.rng.uniform(-4, 4))], 0.9)
    # nariz: só o traço do lado da sombra e a narina
    c.reseed(20)
    line(c, [(cx + 12, 400), (cx + 20, 470), (cx + 44, 530), (cx + 34, 552), (cx + 12, 556)], 2.2)
    line(c, [(cx - 40, 532), (cx - 46, 548), (cx - 30, 558), (cx - 8, 554)], 1.8)
    line(c, [(cx - 14, 410), (cx - 20, 470), (cx - 34, 520)], 1.1)
    for nx in (cx - 22, cx + 20):
        c.d.ellipse([(nx - 7)*K, (546)*K, (nx + 7)*K, (553)*K], fill=BLK + (255,))
    # barba e bigode: massa chapada escura com fios soltos por dentro (sem cachos)
    c.reseed(30)
    bd = [(cx - rx - 8, 470), (cx - rx + 10, 600), (cx - 150, 690 + drop), (cx - 60, 728 + drop), (cx + 60, 728 + drop),
          (cx + 150, 690 + drop), (cx + rx - 10, 600), (cx + rx + 8, 470), (cx + 150, 560), (cx + 70, 596), (cx, 604),
          (cx - 70, 596), (cx - 150, 560)]
    c.poly(bd, HAIR, jitter=0.4)
    for k in range(26):
        x = c.rng.uniform(cx - 170, cx + 170); y = c.rng.uniform(610, 700 + drop)
        c.ink([(x, y), (x + c.rng.uniform(-6, 6), y + c.rng.uniform(16, 30))], 1.4, HAIR_L, taper=0.4, swell=0.1)
    line(c, bd[:8], 2.4)
    mu = [(cx - 110, 586), (cx - 50, 562), (cx, 572), (cx + 50, 562), (cx + 110, 586), (cx + 60, 598), (cx, 590), (cx - 60, 598)]
    c.poly(mu, HAIR, jitter=0.2); line(c, mu, 1.8, closed=True)
    # boca
    my = 618
    if shock:
        m = c.ellipse_pts(cx, my + 12 + drop*0.6, 26, 32, 14); c.poly(m, hexc('#3a1016'), jitter=0); line(c, m, 2.2, closed=True)
        t = c.ellipse_pts(cx, my + 30 + drop*0.6, 16, 8, 12); c.poly(t, hexc('#c75a6b'), jitter=0)
    elif talk:
        m = c.ellipse_pts(cx, my + 6, 24, 12, 12); c.poly(m, hexc('#3a1016'), jitter=0); line(c, m, 2.0, closed=True)
    else:
        line(c, [(cx - 34, my + 4), (cx, my), (cx + 34, my + 6)], 2.4)
    # cabelo: massa chapada com fios soltos por dentro
    c.reseed(40)
    cap = [(cx - rx - 18, 400), (cx - rx - 10, 260), (cx - 120, 160), (cx, 136), (cx + 120, 160), (cx + rx + 10, 260),
           (cx + rx + 18, 400), (cx + rx - 6, 350), (cx + 150, 300), (cx + 90, 250), (cx + 20, 262), (cx - 40, 240),
           (cx - 110, 262), (cx - 160, 300), (cx - rx + 6, 350)]
    c.poly(cap, HAIR, jitter=0.6)
    for k in range(30):
        a = c.rng.uniform(math.pi*1.05, math.pi*1.95)
        r0 = c.rng.uniform(0.55, 0.9)
        x0, y0 = cx + (rx + 6)*r0*math.cos(a), 300 + 150*r0*math.sin(a)
        c.ink([(x0, y0), (x0 + 10*math.cos(a + 1.3), y0 + 24), (x0 + 6*math.cos(a + 1.3), y0 + 46)], 1.5, HAIR_L, taper=0.5, swell=0.1)
    line(c, cap[:7], 2.4)
    fr = [(cx - 170, 250)]
    for k in range(9):
        x = cx - 170 + k*42
        fr += [(x + 14, 300 + (k % 3)*14 + (8 if k % 2 else 0)), (x + 30, 262)]
    fr += [(cx + 190, 250), (cx + 140, 200), (cx - 140, 200)]
    c.poly(fr, HAIR, smooth=False, jitter=0.8); line(c, fr[:-3], 1.6)
    for k in range(5):     # mechas soltas
        x = cx - 140 + k*62
        line(c, [(x, 150 + abs(k - 2)*12), (x + 14, 120 + abs(k - 2)*12), (x + 30, 132 + abs(k - 2)*12)], 1.6)
    return c.im

@lru_cache(maxsize=None)
def shoulders():
    """ombros e capa do Pedro, com mãos levantadas (o "eu não!")"""
    c = Canvas(1100, 900, seed=8)
    cx = 550
    tun = [(cx - 300, 900), (cx - 290, 280), (cx - 150, 150), (cx, 130), (cx + 150, 150), (cx + 290, 280), (cx + 300, 900)]
    c.poly(tun, TUNIC, jitter=0.3)
    for k in range(9):
        x = cx - 240 + k*60
        line(c, [(x, 360 + (k % 3)*20), (x + 8, 520 + (k % 2)*40)], 1.2)
    for sgn in (-1, 1):
        cl = [(cx + sgn*120, 140), (cx + sgn*300, 230), (cx + sgn*420, 520), (cx + sgn*440, 900), (cx + sgn*200, 900), (cx + sgn*150, 420), (cx + sgn*70, 200)]
        c.poly(cl, CLOAK, jitter=0.4)
        c.poly([(cx + sgn*330, 400), (cx + sgn*430, 600), (cx + sgn*440, 900), (cx + sgn*320, 900)], CLOAK_D, jitter=0.3)
        line(c, cl, 2.4, closed=True)
        for k in range(5):
            line(c, [(cx + sgn*(220 + k*36), 320 + k*40), (cx + sgn*(240 + k*36), 520 + k*60)], 1.1)
        # patches e pontos de costura
        p = [(cx + sgn*260, 640), (cx + sgn*340, 650), (cx + sgn*336, 730), (cx + sgn*256, 722)]
        c.poly(p, hexc('#9c6a48'), smooth=False, jitter=0.6); line(c, p, 1.4, closed=True)
        c.dash_row(p + [p[0]], gap=11, length=6, w=1.0, color=BLK, angle_off=1.57)
    # pescoço
    nk = [(cx - 120, 0), (cx + 120, 0), (cx + 140, 170), (cx - 140, 170)]
    c.poly(nk, SKIN_SH, smooth=False, jitter=0); line(c, [(cx - 120, 0), (cx - 140, 168)], 2.0); line(c, [(cx + 120, 0), (cx + 140, 168)], 2.0)
    line(c, [(cx - 150, 150), (cx, 200), (cx + 150, 150)], 2.4)
    return c.im
    # mãos levantadas, palmas pra frente (grandes, com pelos em tracinho)
    for sgn in (-1, 1):
        hx, hy = cx + sgn*360, 300
        c.reseed(60 + sgn)
        arm = [(cx + sgn*290, 900), (cx + sgn*300, 560), (hx - sgn*40, 420), (hx + sgn*40, 410), (cx + sgn*420, 600), (cx + sgn*400, 900)]
        c.poly(arm, CLOAK, jitter=0.3); line(c, arm, 2.2, closed=True)
        palm = [(hx - 56, 410), (hx - 62, 330), (hx - 40, 300), (hx + 40, 300), (hx + 62, 330), (hx + 56, 410)]
        c.poly(palm, SKIN, jitter=0.2)
        for i, off in enumerate((-42, -14, 14, 42)):
            L = (64, 78, 74, 56)[i]
            f = [(hx + off - 13, 310), (hx + off - 12, 310 - L), (hx + off, 300 - L), (hx + off + 12, 310 - L), (hx + off + 13, 310)]
            c.poly(f, SKIN, jitter=0.1); line(c, f, 1.8)
            line(c, [(hx + off - 8, 312 - L*0.5), (hx + off + 8, 312 - L*0.5)], 1.0)
        th = [(hx - sgn*56, 380), (hx - sgn*100, 340), (hx - sgn*108, 312), (hx - sgn*86, 306), (hx - sgn*52, 340)]
        c.poly(th, SKIN, jitter=0.1); line(c, th, 1.8)
        line(c, palm, 2.0, closed=True)
        line(c, [(hx - 30, 360), (hx, 380), (hx + 34, 356)], 1.0)
        c.ticks(hx - 50, 420, hx + 50, 470, 14, 6, 1.0, BLK)
    return c.im

# ================================================================ cenário pintado
def noise(h, w, scale, seed):
    rng = np.random.default_rng(seed)
    sm = rng.normal(0, 1, (max(2, h//scale), max(2, w//scale))).astype(np.float32)
    return np.asarray(Image.fromarray(sm).resize((w, h), Image.BICUBIC))

@lru_cache(maxsize=None)
def patio_bg():
    """pátio à noite: muro de pedra, roda de gente fora de foco, brilho da fogueira embaixo"""
    W, H = FW + 200, FH + 200
    y = np.linspace(0, 1, H)[:, None, None]
    sky = np.array(NAVY, np.float32)*(1 - y) + np.array(NAVY2, np.float32)*y
    a = np.broadcast_to(sky, (H, W, 3)).copy()
    # brilho da fogueira (radial, embaixo à esquerda)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    g = np.exp(-(((xx - W*0.3)/(W*0.55))**2 + ((yy - H*1.02)/(H*0.42))**2))[..., None]
    a = a*(1 - 0.85*g) + np.array(EMBER, np.float32)*0.85*g
    a += noise(H, W, 90, 1)[..., None]*6 + noise(H, W, 18, 2)[..., None]*3
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im, 'RGBA')
    rng = np.random.default_rng(4)
    # muro de pedra em fiadas, iluminado de baixo
    for row in range(16):
        yb = 120 + row*86
        x = -rng.uniform(0, 120)
        while x < W:
            w = rng.uniform(130, 230)
            lit = max(0, (yb - 700)/1100)
            col = tuple(int(NAVY3[i]*(1 - lit) + WARM[i]*lit*0.7) for i in range(3))
            d.rounded_rectangle([x + 4, yb + 4, x + w - 4, yb + 80], 10, fill=col + (110,), outline=BLK + (120,), width=2)
            x += w
    # roda de gente: silhuetas escuras com contorno quente
    for k in range(7):
        px = 80 + k*170 + rng.uniform(-30, 30); ph = rng.uniform(520, 640); py = H - 120
        body = [(px - 90, py), (px - 70, py - ph*0.55), (px - 40, py - ph*0.72), (px + 40, py - ph*0.72), (px + 70, py - ph*0.55), (px + 90, py)]
        d.polygon(body, fill=(30, 24, 40, 255))
        d.ellipse([px - 48, py - ph - 10, px + 48, py - ph*0.70], fill=(36, 26, 42, 255))
        d.line(body[:3], fill=EMBER + (200,), width=5)
    im = im.filter(ImageFilter.GaussianBlur(9))       # foco raso: fundo desfocado
    return im

def overlay_fx(img, t):
    """faíscas subindo, fogo desfocado em primeiro plano, raios de luz, grão"""
    W, H = img.size
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    rng = np.random.default_rng(7)
    for k in range(70):
        x0, y0, sp = rng.uniform(0, W), rng.uniform(0, H), rng.uniform(40, 140)
        y = (y0 - sp*t) % H; x = x0 + 20*math.sin(t*1.3 + k)
        r = rng.uniform(2, 6)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 190, 90, int(rng.uniform(120, 230))))
    sp = lay.filter(ImageFilter.GaussianBlur(1.5))
    glow = lay.filter(ImageFilter.GaussianBlur(8))
    img = Image.alpha_composite(Image.alpha_composite(img.convert('RGBA'), glow), sp)
    # chamas desfocadas em primeiro plano (embaixo)
    fg = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(fg)
    for k in range(9):
        x = 60 + k*130 + 30*math.sin(t*3 + k); h = 260 + 80*math.sin(t*4.1 + k*1.7)
        d.polygon([(x - 90, H + 20), (x, H - h), (x + 90, H + 20)], fill=(255, 140, 50, 200))
        d.polygon([(x - 50, H + 20), (x + 10, H - h*0.6), (x + 60, H + 20)], fill=(255, 214, 120, 220))
    img = Image.alpha_composite(img, fg.filter(ImageFilter.GaussianBlur(26)))
    a = np.asarray(img.convert('RGB')).astype(np.float32)
    # bloom e grão
    bl = np.asarray(Image.fromarray(np.clip((a - 170)*2, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(22))).astype(np.float32)
    a = 255 - (255 - a)*(1 - 0.35*bl/255)
    a += np.random.default_rng(int(t*30)).normal(0, 4.5, a.shape[:2])[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

def warm_light(fig):
    """luz da fogueira vindo de baixo e da esquerda sobre a figura: multiplica quente / azula o resto"""
    a = np.asarray(fig).astype(np.float32)
    h, w = a.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    g = np.clip(1.15 - (xx/w)*0.9 - (1 - yy/h)*0.35, 0, 1)[..., None]
    warm = np.array([1.08, 0.90, 0.78], np.float32); cool = np.array([0.80, 0.80, 0.96], np.float32)
    a[..., :3] = np.clip(a[..., :3]*(cool*(1 - g) + warm*g), 0, 255)
    return Image.fromarray(a.astype(np.uint8))

def caption(img, txt):
    d = ImageDraw.Draw(img)
    f = ImageFont.truetype(FONT, 76)
    d.text((FW/2 + 4, 1286), txt, font=f, fill=(20, 12, 8), anchor='mm', stroke_width=9, stroke_fill=(20, 12, 8))
    d.text((FW/2, 1280), txt, font=f, fill=CAP, anchor='mm', stroke_width=8, stroke_fill=(28, 18, 10))
    return img

def frame(t, expr='shock', cap='Mulher, eu nem'):
    bg = patio_bg()
    z = 1 + 0.04*t                                       # câmera sempre aproximando
    W, H = bg.size
    cw, ch = int(FW/z), int(FH/z)
    x0 = int((W - cw)/2 + 30*math.sin(t*0.6)); y0 = int((H - ch)/2)
    img = bg.crop((x0, y0, x0 + cw, y0 + ch)).resize((FW, FH), Image.LANCZOS).convert('RGBA')
    sh = shoulders(); hd = head(expr)
    s1 = (FW*1.25)/sh.width*z
    sh2 = sh.resize((int(sh.width*s1), int(sh.height*s1)), Image.LANCZOS)
    s2 = 1.32*z
    hd2 = hd.resize((int(hd.width*s2/K*1.0), int(hd.height*s2/K*1.0)), Image.LANCZOS)
    breathe = 6*math.sin(t*2.2)
    sx = int(FW/2 - sh2.width/2); sy = int(FH - sh2.height + 260 + breathe)
    fig = Image.new('RGBA', (FW, FH), (0, 0, 0, 0))
    fig.alpha_composite(sh2, (sx, max(sy, -2000)))
    # o queixo/barba encosta no pescoço (cabeça presa)
    neck_top = sy + int(0*s1)
    hx = int(FW/2 - hd2.width/2); hy = neck_top - int(hd2.height*0.84) + int(60*s1) + 150
    fig.alpha_composite(hd2, (hx, hy + int(breathe*0.6)))
    fig = warm_light(fig)
    img.alpha_composite(fig)
    img = overlay_fx(img, t)
    return caption(img, cap)

if __name__ == '__main__':
    import sys
    os.makedirs(os.path.join(OUT, 'ref_frames'), exist_ok=True)
    if len(sys.argv) > 1 and sys.argv[1] == 'clipe':
        import subprocess
        d = os.path.join(OUT, 'ref_frames/clipe'); os.makedirs(d, exist_ok=True)
        for i in range(int(4*24)):
            t = i/24
            e = 'shock' if t < 2 else 'grief'
            frame(t, e, 'Mulher, eu nem' if t < 1 else ('conheço esse homem!' if t < 2 else 'chorou amargamente.')).save(f'{d}/f{i:04d}.png')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '24', '-i', f'{d}/f%04d.png', '-c:v', 'libx264', '-crf', '20', '-pix_fmt', 'yuv420p', os.path.join(OUT, 'ref_frames/teste_estilo_ref.mp4')])
        sys.exit()
    for t, e in ((0.0, 'shock'), (1.6, 'grief')):
        frame(t, e, 'Mulher, eu nem' if e == 'shock' else 'chorou amargamente.').save(os.path.join(OUT, f'ref_frames/teste_{e}.png'))
    print('ok')
