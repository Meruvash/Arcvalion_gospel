"""Cenários de "O irmão que eles venderam" no estilo cartum de contorno grosso (cartum.py), 1920x1080.
Cada função devolve uma imagem RGBA. Uso: python3 cenarios.py -> ficha_cenarios.png (conferência)"""
import math, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'toon'))
import cartum as CT
from cartum import Tela, W, H, catmull

INK = CT.INK
rng = np.random.default_rng(7)

def grad(t, cores, y0=0, y1=H, x0=0, x1=W):
    """faixa com degradê vertical (só céu e luz, como na referência)"""
    S = CT.S; h = int((y1 - y0)*S); w = int((x1 - x0)*S)
    ys = np.linspace(0, 1, h)[:, None]
    pos = np.linspace(0, 1, len(cores))
    a = np.zeros((h, 3))
    for ch in range(3):
        a[:, ch] = np.interp(ys[:, 0], pos, [c[ch] for c in cores])
    im = Image.fromarray(np.repeat(a[:, None, :], w, axis=1).astype(np.uint8)).convert('RGBA')
    t.img.paste(im, (int(x0*S), int(y0*S)))

def brilho(t, x, y, r, cor, forca=0.6):
    S = CT.S
    m = Image.new('L', t.img.size, 0); ImageDraw.Draw(m).ellipse([(x - r)*S, (y - r)*S, (x + r)*S, (y + r)*S], fill=int(255*forca))
    m = m.filter(ImageFilter.GaussianBlur(r*S*0.45))
    t.img.paste(Image.new('RGBA', t.img.size, cor + (255,)), (0, 0), m)

def morros(t, base, amp, cor, sombra, seed, contorno=5):
    r = np.random.default_rng(seed)
    pts = [(-40, H + 40)]
    ph = r.uniform(0, 6)
    for x in range(-40, W + 81, 80):
        pts.append((x, base - amp*(0.55 + 0.45*math.sin(x/260 + ph)) - r.uniform(0, amp*0.15)))
    pts.append((W + 80, H + 40))
    t.forma(pts, cor, contorno=contorno, sombra=([(p[0], p[1] + 26) for p in pts], sombra))

def palmeira(t, px, py, h=140, esc=1.0):
    t.linha([(px, py), (px + 8*esc, py - h*0.55), (px + 4*esc, py - h)], w=9*esc, cor=(96, 60, 32))
    for ang in (-160, -120, -70, -25, 15, 200):
        a = math.radians(ang)
        t.forma([(px + 4*esc, py - h), (px + 4*esc + 70*esc*math.cos(a), py - h + 44*esc*math.sin(a) + 22*esc),
                 (px + 4*esc + 84*esc*math.cos(a), py - h + 50*esc*math.sin(a) + 36*esc)], (70, 120, 64), suave=False, contorno=4)

def ovelha(t, x, y, e=1.0):
    t.elipse(x, y, 34*e, 22*e, (240, 234, 220), contorno=4)
    t.elipse(x + 30*e, y - 6*e, 13*e, 11*e, (60, 50, 46), contorno=3)
    for dx in (-16, 12):
        t.linha([(x + dx*e, y + 18*e), (x + dx*e, y + 34*e)], w=4, cor=(60, 50, 46))

def camelo(t, x, y, e=1.0, cor=(70, 44, 30)):
    """silhueta de camelo com carga, para a caravana no horizonte"""
    P = lambda a, b: (x + a*e, y + b*e)
    t.forma([P(-70, -60), P(-40, -100), P(0, -84), P(30, -110), P(60, -70), P(90, -96), P(110, -130), P(130, -126), P(120, -90),
             P(84, -50), P(70, -30), P(-70, -30)], cor, contorno=3)
    for dx in (-56, -30, 40, 64):
        t.linha([P(dx, -34), P(dx + 2, 0)], w=max(3, 6*e), cor=cor)
    t.forma([P(-40, -96), P(20, -100), P(26, -130), P(-36, -128)], (170, 110, 60), contorno=3)

def saco(t, x, y, e=1.0, cor=(206, 176, 120), aberto=False):
    P = lambda a, b: (x + a*e, y + b*e)
    t.forma([P(-60, 0), P(-70, -80), P(-40, -140), P(-20, -150), P(20, -150), P(40, -140), P(70, -80), P(60, 0)], cor,
            sombra=([P(10, -150), P(40, -140), P(70, -80), P(60, 0), P(20, 0)], tuple(int(v*0.78) for v in cor)))
    if aberto:
        t.elipse(x, y - 150*e, 34*e, 12*e, (110, 80, 40), contorno=4)
        for k in range(6):
            t.elipse(x - 20*e + k*8*e, y - 154*e + (k % 2)*4, 6*e, 4*e, (232, 196, 96), contorno=0)
    else:
        t.forma([P(-24, -150), P(24, -150), P(16, -172), P(-16, -172)], cor, contorno=4)
        t.linha([P(-26, -146), P(26, -146)], w=5, cor=(120, 70, 40))
    for k in range(3):
        t.linha([P(-40 + k*30, -30), P(-34 + k*30, -100)], w=2)

def copo_prata(t, x, y, e=1.0):
    P = lambda a, b: (x + a*e, y + b*e)
    t.forma([P(-70, -180), P(70, -180), P(56, -90), P(20, -60), P(-20, -60), P(-56, -90)], (196, 204, 214),
            sombra=([P(20, -180), P(70, -180), P(56, -90), P(20, -60)], (132, 142, 158)))
    t.forma([P(-16, -62), P(16, -62), P(14, -14), P(-14, -14)], (176, 184, 196), suave=False)
    t.forma([P(-70, 4), P(-50, -22), P(50, -22), P(70, 4)], (196, 204, 214), suave=False)
    t.elipse(x, y - 180*e, 70*e, 16*e, (126, 134, 150), contorno=5)
    t.linha([P(-44, -156), P(-38, -100)], w=7, cor=(255, 255, 255))

def tunica(t, x, y, e=1.0, ang=0.0, sangue=False):
    """a túnica longa de mangas compridas, estendida"""
    ca, sa = math.cos(ang), math.sin(ang)
    P = lambda a, b: (x + (a*ca - b*sa)*e, y + (a*sa + b*ca)*e)
    t.forma([P(-70, -200), P(70, -200), P(190, -150), P(210, -80), P(80, -110), P(90, 200), P(-90, 200), P(-80, -110), P(-210, -80), P(-190, -150)],
            (52, 84, 150), sombra=([P(10, -200), P(70, -200), P(190, -150), P(210, -80), P(80, -110), P(90, 200), P(20, 200)], (32, 54, 104)))
    for k in range(3):
        t.linha([P(-90 + k*4, 190 - k*12), P(90 - k*4, 190 - k*12)], w=4, cor=(226, 176, 60))
    if sangue:
        for (a, b, r) in ((-30, 0, 50), (40, 80, 36), (-50, 120, 30), (110, -130, 26)):
            t.forma([P(a - r, b), P(a, b - r*0.8), P(a + r, b - r*0.2), P(a + r*0.6, b + r*0.7), P(a - r*0.5, b + r*0.8)], (150, 20, 24), contorno=0)

# ================================================================ os cenários
def ceu_fim_tarde(t, sol=(1500, 300)):
    grad(t, [(118, 96, 150), (238, 150, 110), (252, 210, 150)], 0, 700)
    brilho(t, sol[0], sol[1], 260, (255, 230, 170), 0.8)
    t.elipse(sol[0], sol[1], 80, 80, (255, 240, 200), contorno=0)

def estrada():
    """madrugada na estrada de terra, a cidade egípcia ao longe (abertura e reprise)"""
    t = Tela()
    grad(t, [(70, 80, 140), (210, 140, 130), (250, 200, 150)], 0, 640)
    brilho(t, 300, 560, 260, (255, 220, 160), 0.7)
    t.elipse(300, 600, 70, 70, (255, 236, 196), contorno=0)
    # muralha e templos ao longe
    for k in range(9):
        x = 900 + k*110; h = 60 + (k % 3)*40
        t.ret(x, 600 - h, x + 100, 600, (196, 150, 120), contorno=4)
        t.ret(x + 34, 600 - h*0.5, x + 60, 600, (130, 86, 70), contorno=3)
    t.forma([(1350, 600), (1430, 470), (1510, 600)], (214, 166, 120), suave=False, contorno=4, sombra=([(1430, 470), (1510, 600), (1440, 600)], (176, 126, 92)))
    morros(t, 640, 40, (206, 160, 112), (180, 136, 92), 3)
    t.forma([(-40, 700), (W + 40, 680), (W + 40, H + 40), (-40, H + 40)], (214, 168, 110), suave=False,
            sombra=([(-40, 900), (W + 40, 880), (W + 40, H + 40), (-40, H + 40)], (190, 144, 92)))
    t.forma([(700, 680), (1040, 680), (1500, H + 40), (300, H + 40)], (190, 138, 86), suave=False, contorno=4)  # estrada
    for k in range(30):
        x, y = rng.uniform(0, W), rng.uniform(720, H)
        t.elipse(x, y, rng.uniform(4, 10), rng.uniform(3, 6), (160, 112, 70), contorno=0)
    for x in (120, 1780):
        palmeira(t, x, 760, 200, 1.3)
    return t.final()

def salao():
    t = Tela(); CT.cenario(t); return t.final()

def tenda():
    """interior da tenda de Jacó em Canaã, ao entardecer"""
    t = Tela()
    t.ret(0, 0, W, H, (150, 96, 60), contorno=0)
    for k in range(13):                                    # panos listrados
        x = -60 + k*160
        t.forma([(x, -20), (x + 160, -20), (x + 170, 820), (x - 10, 820)], ((168, 108, 66) if k % 2 else (136, 80, 50)), suave=False, contorno=3)
        for q in range(3):
            t.linha([(x + 40 + q*40, 0), (x + 44 + q*40, 800)], w=2, cor=(110, 64, 40))
    t.forma([(0, 0), (W, 0), (W, 120), (W/2, 200), (0, 120)], (110, 66, 42), suave=False, contorno=5)
    for x in (340, 1580):                                  # estacas
        t.ret(x - 16, 140, x + 16, 820, (100, 62, 36), contorno=5)
    # abertura da tenda à direita: morros no fim de tarde
    t.forma([(1200, 160), (1500, 160), (1560, 820), (1140, 820)], (236, 160, 110), suave=False, contorno=6)
    grad(t, [(236, 150, 110), (252, 206, 150)], 170, 600, 1160, 1540)
    t.forma([(1150, 600), (1250, 520), (1360, 560), (1450, 500), (1550, 580), (1560, 820), (1140, 820)], (150, 120, 80), contorno=4)
    t.forma([(1200, 160), (1290, 160), (1250, 820), (1140, 820)], (176, 112, 70), suave=False, contorno=5)        # aba
    t.forma([(-20, 800), (W + 20, 790), (W + 20, H + 20), (-20, H + 20)], (120, 74, 44), suave=False)
    t.forma([(200, 860), (1300, 850), (1360, 1040), (140, 1050)], (160, 50, 40), suave=False, contorno=5)            # tapete
    for k in range(6):
        t.linha([(240 + k*190, 870), (220 + k*200, 1030)], w=4, cor=(220, 170, 70))
    brilho(t, 520, 560, 220, (255, 196, 110), 0.5)
    t.forma([(500, 640), (540, 640), (556, 610), (520, 600), (484, 610)], (168, 98, 52), contorno=4)
    t.forma([(520, 598), (510, 576), (520, 540), (532, 576)], (255, 214, 90), contorno=3)
    return t.final()

def campo_sonho():
    """o sonho dos feixes, como pintura: o feixe de José de pé e onze feixes curvados em volta"""
    t = Tela()
    ceu_fim_tarde(t, (960, 260))
    morros(t, 560, 60, (176, 150, 96), (150, 124, 78), 5)
    t.forma([(-40, 600), (W + 40, 590), (W + 40, H + 40), (-40, H + 40)], (226, 180, 80), suave=False,
            sombra=([(-40, 860), (W + 40, 850), (W + 40, H + 40), (-40, H + 40)], (196, 150, 60)))
    for k in range(80):
        x, y = rng.uniform(0, W), rng.uniform(620, H)
        t.linha([(x, y), (x + rng.uniform(-6, 6), y - rng.uniform(16, 30))], w=2, cor=(176, 130, 50))
    def feixe(x, y, e, incl):
        ca, sa = math.cos(incl), math.sin(incl)
        P = lambda a, b: (x + (a*ca - b*sa)*e, y + (a*sa + b*ca)*e)
        t.forma([P(-40, 0), P(-30, -150), P(-60, -240), P(0, -280), P(60, -240), P(30, -150), P(40, 0)], (236, 190, 86),
                sombra=([P(0, 0), P(10, -150), P(60, -240), P(0, -280), P(30, -150), P(40, 0)], (196, 146, 56)))
        t.forma([P(-36, -130), P(36, -130), P(34, -110), P(-34, -110)], (150, 52, 34), suave=False, contorno=4)
        for k in range(5):
            t.linha([P(-30 + k*15, -190), P(-36 + k*18, -270)], w=3, cor=(176, 130, 50))
    for k in range(11):
        a = math.pi*(0.08 + 0.84*k/10)
        x = 960 - 720*math.cos(a); y = 1000 - 170*math.sin(a)
        feixe(x, y, 0.85 - 0.25*math.sin(a), (0.55 if x < 960 else -0.55))
    feixe(960, 900, 1.25, 0)
    brilho(t, 960, 640, 260, (255, 236, 170), 0.45)
    return t.final()

def dota(poco=True):
    """os pastos de Dotã: morros, ovelhas, uma acácia e o poço seco"""
    t = Tela()
    grad(t, [(150, 190, 220), (236, 214, 170)], 0, 600)
    t.elipse(1600, 160, 60, 60, (255, 244, 210), contorno=0)
    morros(t, 520, 80, (160, 160, 100), (132, 132, 80), 11)
    morros(t, 640, 60, (190, 170, 100), (160, 140, 80), 12)
    t.forma([(-40, 700), (W + 40, 690), (W + 40, H + 40), (-40, H + 40)], (206, 176, 104), suave=False,
            sombra=([(-40, 940), (W + 40, 930), (W + 40, H + 40), (-40, H + 40)], (178, 148, 84)))
    for x, y in ((240, 640), (330, 660), (1500, 650), (1620, 670), (1700, 640)):
        ovelha(t, x, y, 0.8)
    t.linha([(1760, 760), (1750, 560)], w=12, cor=(90, 60, 36))                                   # acácia
    t.forma([(1600, 560), (1760, 500), (1900, 540), (1840, 600), (1660, 600)], (90, 120, 60), contorno=5)
    if poco:
        t.elipse(960, 900, 230, 70, (150, 130, 110), contorno=6)
        t.elipse(960, 900, 170, 46, (30, 20, 16), contorno=5)
        for k in range(10):
            a = k/10*2*math.pi
            t.linha([(960 + 200*math.cos(a), 900 + 58*math.sin(a)), (960 + 220*math.cos(a + 0.2), 900 + 66*math.sin(a + 0.2))], w=3)
    return t.final()

def poco_dentro():
    """olhando para dentro do poço: a boca de pedra e o céu lá em cima (para o close de José no fundo)"""
    t = Tela()
    t.ret(0, 0, W, H, (40, 30, 24), contorno=0)
    for k in range(18):
        a = k/18*2*math.pi
        for r0 in (380, 520, 660):
            x0, y0 = 960 + r0*math.cos(a), 540 + r0*0.75*math.sin(a)
            t.d.rounded_rectangle([(x0 - 70)*CT.S, (y0 - 40)*CT.S, (x0 + 70)*CT.S, (y0 + 40)*CT.S], radius=12*CT.S,
                                  fill=(70 + r0//20, 56 + r0//24, 44), outline=INK, width=int(3*CT.S))
    t.elipse(960, 540, 300, 220, (150, 190, 220), contorno=7)
    brilho(t, 960, 540, 260, (255, 255, 230), 0.5)
    return t.final()

def deserto():
    t = Tela()
    grad(t, [(160, 180, 210), (246, 210, 160)], 0, 620)
    t.elipse(400, 200, 70, 70, (255, 244, 210), contorno=0)
    morros(t, 640, 50, (226, 180, 120), (200, 150, 96), 21)
    t.forma([(-40, 720), (W + 40, 700), (W + 40, H + 40), (-40, H + 40)], (236, 190, 130), suave=False,
            sombra=([(-40, 920), (W + 40, 900), (W + 40, H + 40), (-40, H + 40)], (210, 160, 104)))
    for k, x in enumerate((900, 1080, 1260, 1440)):
        camelo(t, x, 700 - k*6, 0.9 - k*0.08)
    return t.final()

def casa_egito(noite=False):
    """casa de Potifar: colunas pintadas, porta, parede verde-água e friso"""
    t = Tela()
    parede = (120, 170, 160) if not noite else (60, 84, 96)
    t.ret(0, 0, W, H, parede, contorno=0)
    for y in (90, 130):
        t.ret(0, y, W, y + 26, (196, 58, 40) if y == 90 else (226, 176, 60), contorno=3)
    for k in range(24):
        t.forma([(k*80 + 10, 160), (k*80 + 70, 160), (k*80 + 40, 210)], (44, 96, 160), suave=False, contorno=3)
    t.ret(760, 280, 1160, 860, (60, 40, 30), contorno=7)                                       # porta
    grad(t, [(236, 170, 118), (252, 216, 160)], 300, 840, 780, 1140)
    palmeira(t, 980, 840, 300, 1.4)
    for x in (300, 1620):                                                                       # colunas
        t.forma([(x - 90, 860), (x - 80, 300), (x + 80, 300), (x + 90, 860)], (226, 200, 150), suave=False,
                sombra=([(x - 90, 860), (x - 80, 300), (x - 20, 300), (x - 26, 860)], (190, 160, 110)))
        for k, cor in enumerate(((44, 96, 160), (196, 58, 40), (44, 96, 160))):
            t.ret(x - 82, 320 + k*24, x + 82, 338 + k*24, cor, contorno=3)
        t.forma([(x - 130, 300), (x - 110, 230), (x + 110, 230), (x + 130, 300)], (226, 200, 150), suave=False)
    t.forma([(-40, 860), (W + 40, 850), (W + 40, H + 40), (-40, H + 40)], (184, 140, 96), suave=False)
    for k in range(12):
        t.linha([(k*170, 860), (k*170 - 120, H)], w=3, cor=(150, 110, 70))
    return t.final()

def cadeia():
    t = Tela()
    t.ret(0, 0, W, H, (70, 66, 70), contorno=0)
    r = np.random.default_rng(31)
    for row, y in enumerate(range(-30, 860, 90)):
        off = 0 if row % 2 else 90
        for x in range(-180 + off, W, 180):
            v = r.uniform(-12, 12)
            t.d.rounded_rectangle([(x + 4)*CT.S, (y + 4)*CT.S, (x + 176)*CT.S, (y + 86)*CT.S], radius=10*CT.S,
                                  fill=(int(86 + v), int(82 + v), int(88 + v)), outline=INK, width=int(3*CT.S))
    t.ret(1300, 150, 1420, 260, (200, 200, 170), contorno=6)                                     # janelinha
    for x in (1330, 1360, 1390):
        t.ret(x - 5, 150, x + 5, 260, (40, 36, 40), contorno=0)
    raio = Image.new('L', t.img.size, 0)
    ImageDraw.Draw(raio).polygon([(1300*CT.S, 150*CT.S), (1420*CT.S, 150*CT.S), (1000*CT.S, 1080*CT.S), (600*CT.S, 1080*CT.S)], fill=80)
    raio = raio.filter(ImageFilter.GaussianBlur(30*CT.S))
    t.img.paste(Image.new('RGBA', t.img.size, (255, 236, 190, 255)), (0, 0), raio)
    t.forma([(-40, 860), (W + 40, 850), (W + 40, H + 40), (-40, H + 40)], (96, 88, 80), suave=False)
    for k in range(40):
        x, y = r.uniform(0, W), r.uniform(880, H)
        t.linha([(x, y), (x + r.uniform(-30, 30), y + r.uniform(-6, 6))], w=3, cor=(196, 170, 100))
    return t.final()

def trono():
    t = Tela()
    t.ret(0, 0, W, H, (40, 60, 120), contorno=0)
    grad(t, [(30, 44, 96), (70, 90, 150)], 0, 860)
    for x in (160, 520, 1400, 1760):
        t.forma([(x - 110, 860), (x - 100, 120), (x + 100, 120), (x + 110, 860)], (226, 190, 120), suave=False,
                sombra=([(x - 110, 860), (x - 100, 120), (x - 30, 120), (x - 36, 860)], (186, 146, 86)))
        for k, cor in enumerate(((196, 58, 40), (30, 140, 130), (196, 58, 40))):
            t.ret(x - 102, 160 + k*26, x + 102, 180 + k*26, cor, contorno=3)
        t.forma([(x - 160, 120), (x - 130, 40), (x + 130, 40), (x + 160, 120)], (226, 190, 120), suave=False)
    t.forma([(700, 860), (720, 300), (960, 230), (1200, 300), (1220, 860)], (226, 176, 60), contorno=7,
            sombra=([(960, 230), (1200, 300), (1220, 860), (980, 860)], (178, 118, 24)))             # trono
    t.forma([(760, 860), (780, 380), (1140, 380), (1160, 860)], (196, 58, 40), suave=False, contorno=5)
    for k in range(3):
        t.forma([(560 - k*60, 860 + k*60), (1360 + k*60, 860 + k*60), (1380 + k*60, 920 + k*60), (540 - k*60, 920 + k*60)], (210, 176, 120), suave=False, contorno=5)
    brilho(t, 960, 400, 400, (255, 210, 120), 0.35)
    return t.final()

def nilo_vacas():
    """o sonho do rei: sete vacas gordas e sete magras na beira do Nilo"""
    t = Tela()
    ceu_fim_tarde(t, (1600, 240))
    t.forma([(-40, 560), (W + 40, 540), (W + 40, 700), (-40, 720)], (92, 132, 168), suave=False, contorno=5)
    for k in range(8):
        t.linha([(80 + k*230, 620), (160 + k*230, 620)], w=4, cor=(200, 220, 236))
    t.forma([(-40, 700), (W + 40, 690), (W + 40, H + 40), (-40, H + 40)], (120, 150, 80), suave=False)
    def vaca(x, y, gorda=True):
        bw = 90 if gorda else 54
        c = (226, 210, 190) if gorda else (176, 150, 130)
        t.elipse(x, y, bw, 52 if gorda else 34, c, contorno=5)
        t.elipse(x + bw + 20, y - 24, 30, 24, c, contorno=5)
        for dx in (-bw*0.6, -bw*0.2, bw*0.2, bw*0.6):
            t.linha([(x + dx, y + 40), (x + dx, y + 100)], w=7)
        if gorda:
            t.elipse(x - 20, y - 6, 24, 18, (110, 80, 60), contorno=0)
        else:
            for k in range(4):
                t.linha([(x - 30 + k*20, y - 20), (x - 30 + k*20, y + 20)], w=2)
    for k in range(7):
        vaca(140 + k*120 + (k % 2)*30, 820 + (k % 2)*60, True)
    for k in range(7):
        vaca(1100 + k*110 + (k % 2)*30, 860 + (k % 2)*60, False)
    return t.final()

def fartura_fome():
    t = Tela()
    grad(t, [(250, 214, 150), (236, 170, 110)], 0, 600, 0, 960)
    grad(t, [(200, 170, 140), (160, 110, 80)], 0, 600, 960, W)
    for k in range(4):
        x = 140 + k*200
        t.forma([(x - 80, 700), (x - 80, 520), (x, 420), (x + 80, 520), (x + 80, 700)], (236, 206, 150), contorno=5,
                sombra=([(x + 20, 440), (x + 80, 520), (x + 80, 700), (x + 20, 700)], (200, 166, 110)))
        t.elipse(x, 560, 22, 30, (70, 44, 30), contorno=4)
    t.forma([(-40, 700), (960, 700), (960, H + 40), (-40, H + 40)], (226, 180, 80), suave=False)
    for k in range(40):
        x, y = rng.uniform(0, 940), rng.uniform(720, H)
        t.linha([(x, y), (x, y - 30)], w=3, cor=(176, 130, 50))
    t.forma([(960, 700), (W + 40, 700), (W + 40, H + 40), (960, H + 40)], (170, 120, 80), suave=False)
    for k in range(25):                                                     # chão rachado
        x, y = rng.uniform(980, W), rng.uniform(720, H)
        t.linha([(x, y), (x + rng.uniform(-60, 60), y + rng.uniform(10, 40)), (x + rng.uniform(-90, 90), y + rng.uniform(30, 70))], w=3, suave=False)
    t.linha([(1300, 700), (1290, 560)], w=10, cor=(90, 60, 40))
    for a in (-0.8, -0.3, 0.4):
        t.linha([(1295, 600), (1295 + 80*math.cos(a), 600 - 60 + 40*math.sin(a))], w=5, cor=(90, 60, 40))
    t.ret(955, 0, 965, H, INK, contorno=0)
    return t.final()

def armazem():
    t = Tela()
    ceu_fim_tarde(t, (300, 200))
    for k in range(5):
        x = 900 + k*220
        t.forma([(x - 100, 760), (x - 100, 500), (x, 380), (x + 100, 500), (x + 100, 760)], (236, 206, 150), contorno=5,
                sombra=([(x + 20, 400), (x + 100, 500), (x + 100, 760), (x + 20, 760)], (200, 166, 110)))
        t.elipse(x, 560, 26, 34, (70, 44, 30), contorno=4)
    t.forma([(-40, 760), (W + 40, 750), (W + 40, H + 40), (-40, H + 40)], (214, 176, 120), suave=False)
    for k in range(6):
        saco(t, 120 + k*90, 900, 0.7)
    return t.final()

def acampamento():
    t = Tela()
    grad(t, [(14, 18, 44), (40, 50, 96)], 0, 700)
    r = np.random.default_rng(5)
    for k in range(120):
        x, y, rr = r.uniform(0, W), r.uniform(0, 640), r.uniform(1, 3)
        t.elipse(x, y, rr, rr, (255, 250, 220), contorno=0)
    t.elipse(1600, 160, 50, 50, (250, 246, 220), contorno=0)
    morros(t, 640, 60, (30, 34, 60), (20, 24, 44), 41)
    t.forma([(-40, 720), (W + 40, 710), (W + 40, H + 40), (-40, H + 40)], (60, 50, 60), suave=False)
    brilho(t, 960, 860, 380, (255, 150, 60), 0.6)
    for k, a in enumerate(np.linspace(0, 2*math.pi, 7)[:-1]):
        t.linha([(960 + 60*math.cos(a), 900), (960 - 60*math.cos(a), 880)], w=10, cor=(80, 50, 30))
    t.forma([(900, 900), (930, 800), (960, 740), (990, 800), (1020, 900)], (255, 170, 50), contorno=4)
    t.forma([(930, 900), (950, 830), (960, 790), (972, 830), (990, 900)], (255, 236, 140), contorno=0)
    for x in (300, 1600):
        t.forma([(x - 80, 760), (x - 60, 680), (x + 60, 680), (x + 90, 700), (x + 120, 660), (x + 130, 690), (x + 90, 760)], (30, 26, 36), contorno=3)
    return t.final()

def canaa_fora():
    t = Tela()
    grad(t, [(150, 190, 230), (240, 220, 180)], 0, 640)
    morros(t, 600, 70, (176, 160, 100), (150, 134, 80), 51)
    t.forma([(-40, 680), (W + 40, 670), (W + 40, H + 40), (-40, H + 40)], (200, 170, 110), suave=False)
    for k in range(3):                                                    # carretas no horizonte
        x = 1300 + k*160
        t.ret(x - 60, 640, x + 60, 680, (150, 100, 60), contorno=4)
        for dx in (-40, 40):
            t.elipse(x + dx, 690, 20, 20, (110, 70, 40), contorno=4)
    t.forma([(80, 700), (300, 420), (520, 700)], (130, 80, 56), suave=False, contorno=6,
            sombra=([(300, 420), (520, 700), (320, 700)], (100, 60, 42)))
    t.forma([(250, 700), (300, 560), (350, 700)], (40, 26, 20), suave=False, contorno=4)
    return t.final()

def nilo_final():
    t = Tela()
    grad(t, [(90, 70, 130), (236, 120, 90), (255, 196, 130)], 0, 640)
    brilho(t, 960, 560, 320, (255, 220, 150), 0.8)
    t.elipse(960, 600, 110, 110, (255, 232, 180), contorno=0)
    t.forma([(-40, 620), (W + 40, 610), (W + 40, 820), (-40, 830)], (210, 120, 90), suave=False, contorno=5)
    for k in range(10):
        t.linha([(860 + (k % 3)*40 - k*4, 640 + k*18), (1060 - (k % 3)*40 + k*4, 640 + k*18)], w=4, cor=(255, 214, 160))
    t.forma([(-40, 820), (W + 40, 810), (W + 40, H + 40), (-40, H + 40)], (80, 56, 50), suave=False)
    for x in (200, 360, 1600, 1760):
        palmeira(t, x, 830, 260, 1.4)
    for k in range(3):
        x = 1100 + k*180
        t.forma([(x - 70, 640), (x, 560), (x + 70, 640)], (150, 90, 80), suave=False, contorno=4)
    return t.final()

def cartela():
    t = Tela(); t.ret(0, 0, W, H, (40, 24, 16), contorno=0)
    brilho(t, 960, 540, 600, (120, 70, 30), 0.6)
    return t.final()

def ceu_sonho():
    """o segundo sonho: o sol, a lua e onze estrelas se curvando diante de José"""
    t = Tela()
    grad(t, [(16, 20, 54), (60, 50, 120), (180, 110, 120)], 0, H)
    r = np.random.default_rng(9)
    for k in range(140):
        x, y, rr = r.uniform(0, W), r.uniform(0, H*0.7), r.uniform(1, 2.5)
        t.elipse(x, y, rr, rr, (255, 250, 230), contorno=0)
    brilho(t, 960, 600, 240, (255, 236, 170), 0.55)
    def estrela(x, y, e, incl):
        pts = []
        for k in range(10):
            a = incl + k*math.pi/5 - math.pi/2; rr = (40 if k % 2 == 0 else 17)*e
            pts.append((x + rr*math.cos(a), y + rr*math.sin(a)))
        t.forma(pts, (255, 226, 120), suave=False, contorno=4)
    for k in range(11):
        a = math.pi*(0.1 + 0.8*k/10)
        estrela(960 - 640*math.cos(a), 760 - 420*math.sin(a), 1.0, 0.5 if k < 5 else -0.5)
    t.elipse(480, 330, 90, 90, (255, 214, 100), contorno=6)                                 # o sol, inclinado
    for k in range(12):
        a = k*math.pi/6
        t.linha([(480 + 110*math.cos(a), 330 + 110*math.sin(a)), (480 + 150*math.cos(a), 330 + 150*math.sin(a))], w=6, cor=(255, 214, 100))
    t.elipse(1440, 330, 80, 80, (236, 236, 214), contorno=6)                                # a lua
    t.elipse(1475, 310, 70, 72, (60, 50, 120), contorno=0)
    t.forma([(-40, 900), (W + 40, 880), (W + 40, H + 40), (-40, H + 40)], (40, 34, 60), suave=False)
    t.forma([(900, 900), (960, 700), (1020, 900)], (255, 236, 170), suave=False, contorno=5)   # o lugar de José, iluminado
    return t.final()

CENAS = dict(ceu_sonho=ceu_sonho, estrada=estrada, salao=salao, tenda=tenda, campo_sonho=campo_sonho, dota=dota, poco_dentro=poco_dentro,
             deserto=deserto, casa_egito=casa_egito, cadeia=cadeia, trono=trono, nilo_vacas=nilo_vacas, fartura_fome=fartura_fome,
             armazem=armazem, acampamento=acampamento, canaa_fora=canaa_fora, nilo_final=nilo_final, cartela=cartela)

def ficha():
    nomes = list(CENAS); cols = 4
    sheet = Image.new('RGB', (cols*480, math.ceil(len(nomes)/cols)*290), (0, 0, 0))
    for i, n in enumerate(nomes):
        im = CENAS[n]().convert('RGB').resize((470, 264))
        sheet.paste(im, ((i % cols)*480 + 5, (i//cols)*290 + 5))
        ImageDraw.Draw(sheet).text(((i % cols)*480 + 12, (i//cols)*290 + 272), n, fill=(255, 220, 160))
    out = os.path.join(HERE, 'ficha_cenarios.png'); sheet.save(out); print(out)

if __name__ == '__main__':
    ficha()
