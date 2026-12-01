"""Elenco de "O irmão que eles venderam" no padrão aprovado em 01/12/2026 (mescla):
ROSTO no traço do ref2 (sombra preta sólida, pálpebra pesada, sardas, lábio salmão, mechas com fios) e CORPO/ROUPA no
cartum de contorno grosso (cartum.py). Cada personagem vira um sprite RGBA com 3 estados: normal, boca aberta e piscando.
Uso: python3 elenco.py  -> ficha_elenco.png (conferência)"""
import math, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'toon'))
import ref2 as R
import cartum as CT
from kit import Canvas, K

def quente(c, f=(1.0, 0.90, 0.74)):
    return tuple(int(min(255, v*m)) for v, m in zip(c[:3], f))

# peles (já com a luz âmbar do padrão aprovado); cada uma: base, sombra, luz, blush
PELES = {
    'clara':  (quente(R.SKIN), quente(R.SKIN_SH), quente(R.SKIN_HI), quente(R.BLUSH)),
    'morena': ((206, 124, 98), (166, 92, 86), (226, 150, 116), (210, 110, 96)),
    'escura': ((164, 96, 72), (124, 68, 62), (190, 122, 92), (170, 86, 72)),
}
INK = (12, 8, 10)

# ================================================================ cabeça (traço ref2), coordenadas locais da cabeça
def cabeca(c, cx, top, s, p, boca='fechada', olhos='abertos'):
    P = lambda x, y: (cx + x*s, top + y*s)
    L, fill, shade_in = R.L, R.fill, R.shade_in
    pele, pele_s, pele_l, blush = PELES[p.get('pele', 'clara')]
    hair = p.get('cor_cabelo', R.HAIR_J); hair_l = p.get('cor_cabelo_l', R.HAIR_JL)
    expr = p.get('expr', 'neutro'); idade = p.get('idade', 0.0)
    # cabelo de trás (comprido até o pescoço / ombro)
    if p.get('cabelo') in ('longo', 'grisalho_longo'):
        back = [P(-215, 120), P(-240, 330), P(-250, 600), P(-200, 700), P(200, 700), P(250, 600), P(240, 330), P(215, 120), P(0, 20)]
        fill(c, back, hair); L(c, back, 5.0, closed=True)
    if p.get('veu'):                                       # pano de cabeça (de trás)
        v = [P(-250, 760), P(-245, 330), P(-210, 110), P(-110, 0), P(0, -20), P(110, 0), P(210, 110), P(245, 330), P(250, 760)]
        fill(c, v, p['veu']); L(c, v, 5.5, closed=True)
        for sg in (-1, 1):
            fill(c, [P(sg*200, 420), P(sg*250, 470), P(sg*250, 760), P(sg*190, 760)], quente(p['veu'], (0.72, 0.68, 0.7)))
    # pescoço com a sombra preta sólida sob o queixo
    neck = [P(-100, 540), P(100, 540), P(106, 700), P(-106, 700)]
    fill(c, neck, pele, smooth=False)
    shade_in(c, neck, [P(20, 540), P(140, 540), P(140, 710), P(40, 710)], pele_s)
    fill(c, [P(-96, 590), P(-20, 680), P(60, 690), P(106, 630), P(106, 540), P(-60, 540)], R.BLK, smooth=False)
    L(c, [P(-100, 560), P(-106, 700)], 5.0); L(c, [P(100, 560), P(106, 700)], 5.0)
    if not p.get('veu') and p.get('cabelo') not in ('longo', 'grisalho_longo', 'peruca', 'nemes'):
        for sg in (-1, 1):
            e = [P(sg*176, 300), P(sg*214, 290), P(sg*228, 350), P(sg*212, 420), P(sg*178, 440)]
            fill(c, e, pele if sg < 0 else pele_s); L(c, e, 5.0, closed=True)
            L(c, [P(sg*190, 320), P(sg*210, 352), P(sg*196, 400)], 1.6)
    # rosto
    fem = p.get('fem', False)
    if fem:
        face = [P(-150, 140), P(-176, 250), P(-178, 360), P(-156, 460), P(-108, 548), P(-48, 600), P(0, 612), P(48, 600), P(108, 548),
                P(156, 460), P(178, 360), P(176, 250), P(150, 140), P(0, 96)]
    else:
        face = [P(-150, 120), P(-184, 230), P(-188, 360), P(-170, 470), P(-128, 560), P(-70, 620), P(0, 636), P(70, 620),
                P(128, 560), P(170, 470), P(188, 360), P(184, 230), P(150, 120), P(0, 70)]
    fill(c, face, pele)
    shade_in(c, face, [P(60, 60), P(260, 60), P(260, 700), P(70, 700), P(120, 470), P(90, 330)], pele_s)
    fill(c, [P(-150, 380), P(-110, 372), P(-104, 392), P(-146, 400)], pele_l)
    for sgn, col in ((-1, blush), (1, quente(blush, (0.92, 0.9, 1.0)))):
        c.poly(c.ellipse_pts(cx + sgn*112*s, top + 432*s, 34*s, 24*s, 14), col, jitter=0)
    nf = p.get('sardas', 38)
    if nf:
        R.freckles(c, cx, top + 405*s, 140*s, 38*s, nf, seed=p.get('seed', 4))
    if not fem:
        fill(c, [P(-70, 600), P(0, 618), P(70, 600), P(40, 636), P(0, 640), P(-40, 636)], pele_s)
    L(c, face, 6.0, closed=True)
    if idade > 0.3:                                        # rugas: testa, pés de galinha, sulcos
        for k in range(int(1 + idade*3)):
            L(c, [P(-90, 196 - k*16), P(0, 188 - k*16), P(90, 196 - k*16)], 1.4)
        for sg in (-1, 1):
            for k in range(2):
                L(c, [P(sg*150, 312 + k*14), P(sg*176, 300 + k*18)], 1.3)
            L(c, [P(sg*60, 470), P(sg*78, 560)], 1.8)
    # sobrancelhas pela expressão
    by = {'neutro': (270, 254, 264), 'bravo': (254, 262, 290), 'triste': (280, 262, 244), 'medo': (246, 230, 238),
          'sereno': (272, 260, 268), 'riso': (262, 246, 256)}[expr]
    bcol = p.get('cor_sobrancelha', hair)
    bt = (10 if fem else 17)*s
    R.brow(c, [P(-150, by[0]), P(-100, by[1]), P(-40, by[2])], bt, bcol, 1)
    R.brow(c, [P(40, by[2]), P(100, by[1]), P(152, by[0])], bt, bcol, 2)
    # olhos
    lid = {'neutro': 0.46, 'bravo': 0.40, 'triste': 0.52, 'medo': 0.12, 'sereno': 0.55, 'riso': 0.5}[expr]
    if olhos == 'fechados':
        for sg in (-1, 1):
            x = cx + sg*88*s; y = top + 320*s
            L(c, [(x - 48*s, y - 2*s), (x, y + 10*s), (x + 48*s, y - 2*s)], 4.6)
            L(c, [(x - 40*s, y - 36*s), (x, y - 44*s), (x + 40*s, y - 32*s)], 1.6)
    else:
        look = p.get('olhar', -0.2)
        R.SKIN, R.SKIN_SH = pele, pele_s                  # a pálpebra do ref2 usa a pele global: aqui, a do personagem
        R.eye(c, cx - 88*s, top + 320*s, 48*s, 21*s, p.get('iris', R.IRIS_J), -1, lid=lid, look=look, lashes=fem)
        R.eye(c, cx + 88*s, top + 320*s, 48*s, 21*s, p.get('iris', R.IRIS_J), 1, lid=lid, look=look, lashes=fem)
        if p.get('delineado'):                              # olho egípcio pintado
            for sg in (-1, 1):
                x = cx + sg*88*s
                c.ink([(x - sg*50*s, top + 318*s), (x + sg*50*s, top + 314*s), (x + sg*80*s, top + 300*s)], 4.5*s, R.BLK, taper=0.4)
        if p.get('lagrima'):
            for sg in (-1, 1):
                c.ink([P(sg*88 - 30, 338), P(sg*88, 343), P(sg*88 + 30, 336)], 2.6*s, (236, 244, 255), taper=0.3)
    # nariz com mancha preta (marca do traço ref2)
    fill(c, [P(14, 300), P(30, 420), P(58, 470), P(40, 488), P(18, 470), P(12, 380)], R.BLK)
    L(c, [P(-6, 300), P(-16, 420), P(-40, 468), P(-30, 488)], 2.0)
    L(c, [P(-34, 486), P(-10, 496), P(10, 494), P(36, 488)], 2.4)
    c.d.ellipse([P(-30, 478)[0]*K, P(-30, 478)[1]*K, P(-14, 486)[0]*K, P(-14, 486)[1]*K], fill=R.BLK + (255,))
    # boca
    ly = 548 if not fem else 540
    lip = p.get('labio', R.LIP)
    if boca == 'aberta':
        mo = [P(-40, ly - 6), P(0, ly - 10), P(40, ly - 6), P(26, ly + 26), P(0, ly + 32), P(-26, ly + 26)]
        fill(c, mo, (74, 20, 24)); fill(c, [P(-28, ly - 6), P(28, ly - 6), P(24, ly + 4), P(-24, ly + 4)], R.WHITE, smooth=False)
        L(c, mo, 2.4, closed=True)
        fill(c, [P(-24, ly + 22), P(24, ly + 22), P(18, ly + 32), P(-18, ly + 32)], lip)
    else:
        if expr in ('triste', 'bravo'):
            L(c, [P(-46, ly + 8), P(-14, ly - 2), P(14, ly - 2), P(46, ly + 8)], 3.0)
        elif expr in ('riso', 'sereno'):
            L(c, [P(-48, ly - 8), P(-16, ly + 4), P(16, ly + 4), P(48, ly - 8)], 3.0)
        elif expr == 'medo':
            o = c.ellipse_pts(cx, top + (ly + 8)*s, 18*s, 14*s, 12); fill(c, o, (74, 20, 24)); L(c, o, 2.2, closed=True)
        else:
            L(c, [P(-46, ly), P(-14, ly - 6), P(0, ly - 3), P(14, ly - 6), P(46, ly)], 3.0)
        if expr != 'medo':
            lo = [P(-36, ly + 6), P(0, ly + 4), P(36, ly + 6), P(20, ly + 22), P(-20, ly + 22)]
            fill(c, lo, lip); L(c, lo[2:] + [lo[0]], 1.6)
    if not fem:
        L(c, [P(-60, ly - 34), P(-48, ly - 8)], 1.4); L(c, [P(60, ly - 34), P(48, ly - 8)], 1.4)
    # barba
    barba = p.get('barba')
    if barba:
        bc = p.get('cor_barba', hair)
        comp = {'curta': 640, 'media': 700, 'cheia': 760, 'longa': 860}[barba]
        beard = [P(-184, 430), P(-170, 540), P(-120, comp - 80), P(-40, comp), P(40, comp), P(120, comp - 80), P(170, 540), P(184, 430),
                 P(130, 520), P(70, 524), P(36, 580), P(-36, 580), P(-70, 524), P(-130, 520)]
        if barba == 'curta':
            beard = [P(-184, 430), P(-160, 560), P(-90, 630), P(0, 650), P(90, 630), P(160, 560), P(184, 430),
                     P(130, 520), P(70, 524), P(36, 590), P(-36, 590), P(-70, 524), P(-130, 520)]
        fill(c, beard, bc)
        n = 12
        for k in range(n):
            x = -150 + k*300/(n - 1)
            R.hair_clump(c, P(x, 540 + abs(x)*0.1), P(x*1.04 + (6 if k % 2 else -6), comp - 30 - abs(x)*0.35), 34*s, bc, 2, bend=6, seed=20 + k)
        L(c, beard[:len(beard)//2 + 1], 4.5)
        must = [P(-84, ly - 4), P(-40, ly - 32), P(0, ly - 24), P(40, ly - 32), P(84, ly - 4), P(40, ly - 12), P(0, ly - 10), P(-40, ly - 12)]
        fill(c, must, bc); L(c, must, 2.2, closed=True)
        if boca == 'aberta':
            mo = [P(-34, ly - 2), P(34, ly - 2), P(22, ly + 24), P(-22, ly + 24)]
            fill(c, mo, (74, 20, 24)); L(c, mo, 2.0, closed=True)
    # cabelo da frente
    cab = p.get('cabelo', 'pontas')
    if cab in ('pontas', 'longo', 'grisalho_longo'):
        cap = [P(-196, 330), P(-204, 200), P(-160, 60), P(-60, 0), P(60, -4), P(170, 50), P(208, 190), P(194, 330),
               P(176, 220), P(140, 150), P(40, 120), P(-60, 128), P(-150, 160), P(-178, 230)]
        fill(c, cap, hair); L(c, cap, 5.5, closed=True)
        for k in range(8):
            x0 = -170 + k*46
            R.hair_clump(c, P(x0, 20 + abs(x0)*0.15), P(x0 + 60, 150 + abs(x0 + 60)*0.2), 70*s, hair, 4, bend=-14, seed=60 + k)
        for k in range(5):
            x0 = -120 + k*55
            L(c, [P(x0, 40), P(x0 + 40, 90), P(x0 + 70, 140)], 1.4, col=hair_l)
    elif cab == 'calvo':
        for sg in (-1, 1):
            side = [P(sg*186, 330), P(sg*196, 200), P(sg*160, 140), P(sg*150, 220), P(sg*176, 300)]
            fill(c, side, hair); L(c, side, 3.5, closed=True)
        L(c, [P(-150, 120), P(-60, 76), P(60, 76), P(150, 120)], 1.4)
    elif cab == 'cacheado':
        for k in range(14):
            a = math.pi*(0.05 + 0.9*k/13)
            x, y = -190*math.cos(a), 220 - 210*math.sin(a)
            o = c.ellipse_pts(cx + x*s, top + y*s, 46*s, 40*s, 12); fill(c, o, hair); L(c, o, 3.0, closed=True)
            L(c, [P(x - 16, y - 4), P(x + 4, y + 14)], 1.4, col=hair_l)
    elif cab == 'peruca':                                     # peruca egípcia preta, em bloco, com franja reta
        w = [P(-230, 560), P(-236, 220), P(-190, 60), P(-80, 0), P(80, 0), P(190, 60), P(236, 220), P(230, 560),
             P(170, 560), P(176, 300), P(166, 214), P(-166, 214), P(-176, 300), P(-170, 560)]
        fill(c, w, hair); L(c, w, 5.5, closed=True)
        for k in range(10):
            x = -210 + k*46
            L(c, [P(x, 40 + abs(x)*0.5), P(x + 4, 200 if abs(x) < 170 else 540)], 1.6, col=hair_l)
        c.ink([P(-170, 212), P(170, 212)], 6*s, p.get('tiara', CT.OURO), taper=0.05)
    elif cab == 'nemes':                                      # toucado do rei, listrado de azul e ouro
        n = [P(-300, 760), P(-260, 360), P(-220, 120), P(-120, 10), P(120, 10), P(220, 120), P(260, 360), P(300, 760),
             P(200, 760), P(176, 420), P(170, 200), P(-170, 200), P(-176, 420), P(-200, 760)]
        fill(c, n, CT.OURO); L(c, n, 6.0, closed=True)
        for k in range(9):
            for sg in (-1, 1):
                L(c, [P(sg*(140 + k*5), 30 + k*80), P(sg*(220 + k*9), 60 + k*80)], 10*s, col=(40, 70, 150))
        band = [P(-178, 230), P(-170, 196), P(170, 196), P(178, 230)]
        fill(c, band, (40, 70, 150)); L(c, band, 3.5, closed=True)
        c.ink([P(0, 200), P(0, 130)], 14*s, CT.OURO, taper=0.3)       # a serpente na testa, simplificada
    if p.get('veu'):                                          # pano de cabeça (da frente) e a faixa
        fr = [P(-232, 300), P(-212, 130), P(-110, 30), P(0, 10), P(110, 30), P(212, 130), P(232, 300), P(176, 220), P(100, 170),
              P(0, 156), P(-100, 170), P(-176, 220)]
        fill(c, fr, p['veu']); L(c, fr, 5.5, closed=True)
        for k in range(6):
            x = -150 + k*60
            L(c, [P(x, 60 + abs(x)*0.25), P(x + 18, 150 + abs(x)*0.15)], 1.6, col=quente(p['veu'], (1.25, 1.25, 1.25)))
        if p.get('faixa'):
            c.ink([P(-200, 170), P(-100, 120), P(0, 110), P(100, 120), P(200, 170)], 14*s, p['faixa'], taper=0.05)
    if idade > 0.5 and cab not in ('calvo',):
        for k in range(6):
            x = -150 + k*60
            L(c, [P(x, 60 + abs(x)*0.3), P(x + 20, 140 + abs(x)*0.2)], 1.4, col=(220, 214, 206))

# ================================================================ corpo (traço do cartum), plano médio até a cintura
def corpo(t, cx, y0, s, p, gesto=None):
    """y0 = base do pescoço; o corpo desce até y0 + 700*s"""
    P = lambda x, y: (cx + x*s, y0 + y*s)
    roupa, roupa_s = p.get('roupa', ((196, 160, 110), (156, 120, 80)))
    pele = PELES[p.get('pele', 'clara')]
    trono = [P(-60, 0), P(-200, 40), P(-320, 110), P(-360, 260), P(-370, 1150), P(370, 1150), P(360, 260), P(320, 110), P(200, 40), P(60, 0)]
    t.forma(trono, roupa, sombra=([P(-60, 0), P(-200, 40), P(-320, 110), P(-360, 260), P(-370, 1150), P(-200, 1150), P(-190, 300), P(-120, 80)], roupa_s))
    for xs in ((-250, 260, 1140), (250, 260, 1140), (-60, 160, 1140), (80, 170, 1140)):
        t.linha([P(xs[0], xs[1]), P(xs[0] + (8 if xs[0] > 0 else -8), (xs[1] + xs[2])/2), P(xs[0], xs[2])], w=3)
    gola = [P(-70, 0), P(0, 70), P(70, 0)]
    t.forma(gola + [P(70, 20), P(0, 96), P(-70, 20)], roupa_s, contorno=4, suave=False)
    if p.get('manto'):                                     # manto atravessado no ombro
        m, ms = p['manto']
        t.forma([P(-330, 120), P(-200, 40), P(-120, 60), P(370, 1000), P(370, 1150), P(-360, 300)], m,
                sombra=([P(-330, 120), P(-200, 40), P(-160, 50), P(-260, 300), P(-360, 300)], ms))
        for k in range(3):
            t.linha([P(-170 + k*50, 90 + k*20), P(240 + k*40, 1000)], w=3)
    if p.get('listras'):
        for k in range(4):
            t.linha([P(-340 + k*14, 300), P(-350 + k*14, 1140)], w=6, cor=p['listras'])
    if p.get('colar'):
        CT_colar(t, cx, y0 + 20*s, s)
    if p.get('cinto'):
        t.forma([P(-366, 520), P(366, 520), P(368, 570), P(-368, 570)], p['cinto'], suave=False, contorno=4)
    # braços
    for sg in (-1, 1):
        if gesto == 'aponta' and sg == 1:
            t.forma([P(320, 140), P(560, 250), P(620, 210), P(640, 270), P(560, 320), P(330, 260)], roupa,
                    sombra=([P(330, 230), P(560, 300), P(560, 320), P(330, 260)], roupa_s))
            mao(t, P(650, 236), s, pele, ang=-0.2)
        elif gesto == 'mostra' and sg == 1:                    # mão aberta, palma para cima, à frente do peito
            t.forma([P(320, 140), P(380, 400), P(200, 470), P(170, 410), P(300, 360)], roupa,
                    sombra=([P(360, 300), P(380, 400), P(300, 360)], roupa_s))
            mao(t, P(150, 440), s, pele, ang=math.pi)
        else:
            t.forma([P(sg*318, 130), P(sg*372, 300), P(sg*380, 560), P(sg*300, 580), P(sg*286, 300)], roupa,
                    sombra=([P(sg*330, 300), P(sg*380, 560), P(sg*340, 570)], roupa_s))
            mao(t, P(sg*344, 600), s, pele, ang=math.pi/2)

def CT_colar(t, cx, y, s):
    P = lambda a, b: (cx + a*s, y + b*s)
    O, OS = CT.OURO, CT.OURO_S
    base = [P(-200, 10), P(-110, -14), P(0, -22), P(110, -14), P(200, 10), P(164, 90), P(0, 128), P(-164, 90)]
    t.forma(base, O, sombra=([P(-200, 10), P(-164, 90), P(0, 128), P(-10, 100), P(-140, 60)], OS))
    for k, cor in enumerate(((44, 96, 160), (198, 58, 40), (30, 140, 130))):
        f = 0.25 + k*0.25
        arc = CT.catmull([P(-190 + 26*f, 12 + 70*f), P(-96, -2 + 100*f), P(0, -4 + 112*f), P(96, -2 + 100*f), P(190 - 26*f, 12 + 70*f)], closed=False, n=10)
        for q in arc[::2]:
            t.elipse(q[0], q[1], 7*s, 7*s, cor, contorno=2)

def mao(t, xy, s, pele, ang=math.pi/2):
    """mão fechada simples (punho levemente aberto), na direção 'ang'"""
    x, y = xy; ca, sa = math.cos(ang), math.sin(ang)
    R_ = lambda a, b: (x + (a*ca - b*sa)*s, y + (a*sa + b*ca)*s)
    t.forma([R_(-30, -44), R_(40, -50), R_(70, -14), R_(66, 30), R_(20, 50), R_(-30, 40)], pele[0],
            sombra=([R_(10, -50), R_(40, -50), R_(70, -14), R_(66, 30), R_(20, 50)], pele[1]))
    for k in range(3):
        t.linha([R_(40, -30 + k*22), R_(64, -26 + k*22)], w=2.5)

# ================================================================ personagens
VERM, AZUL, VERDE, OCRE, LINHO = ((170, 60, 40), (120, 38, 26)), ((50, 80, 140), (32, 52, 98)), ((70, 112, 70), (46, 78, 50)), ((200, 150, 80), (160, 112, 52)), ((244, 236, 216), (204, 190, 160))
ELENCO = {
    'jose17':  dict(pele='clara', cabelo='pontas', roupa=((52, 84, 150), (32, 54, 104)), listras=(226, 176, 60), cinto=(226, 176, 60), expr='sereno', sardas=46, seed=4),
    'jose_esc': dict(pele='clara', cabelo='pontas', barba='curta', roupa=((186, 160, 120), (146, 120, 84)), expr='triste', sardas=40, seed=4),
    'jose':    dict(pele='clara', cabelo='pontas', roupa=LINHO, colar=True, expr='neutro', sardas=38, seed=4),
    'juda':    dict(pele='morena', cabelo='longo', barba='cheia', cor_cabelo=(40, 24, 18), veu=(150, 70, 44), faixa=(60, 40, 30), roupa=OCRE, manto=VERM, expr='bravo', seed=8),
    'juda_v':  dict(pele='morena', cabelo='longo', barba='cheia', cor_cabelo=(40, 24, 18), cor_barba=(92, 80, 74), veu=(150, 70, 44), faixa=(60, 40, 30), roupa=OCRE, manto=VERM, expr='triste', idade=0.45, seed=8),
    'ruben':   dict(pele='clara', cabelo='longo', barba='media', cor_cabelo=(88, 52, 32), cor_cabelo_l=(130, 84, 56), veu=(60, 96, 150), roupa=((150, 150, 120), (110, 110, 86)), manto=AZUL, expr='triste', seed=9),
    'irmao1':  dict(pele='morena', cabelo='calvo', barba='curta', cor_cabelo=(30, 20, 16), roupa=((120, 80, 60), (86, 54, 40)), manto=VERDE, expr='bravo', sardas=20, seed=10),
    'irmao2':  dict(pele='clara', cabelo='cacheado', barba='curta', cor_cabelo=(60, 36, 24), cor_cabelo_l=(110, 70, 46), roupa=((170, 120, 60), (130, 86, 40)), expr='riso', seed=11),
    'benjamim': dict(pele='morena', cabelo='longo', cor_cabelo=(124, 66, 34), cor_cabelo_l=(176, 108, 60), barba='curta', cor_barba=(124, 66, 34), iris=(86, 112, 64), roupa=VERDE, expr='medo', sardas=0, seed=12),  # diferente de José: cabelo comprido ruivo, barba curta, olhos verdes (editor, 01/12)
    'jaco':    dict(pele='clara', cabelo='grisalho_longo', barba='longa', cor_cabelo=(226, 222, 214), cor_cabelo_l=(255, 255, 255), cor_barba=(236, 232, 224), cor_sobrancelha=(200, 196, 190), veu=(214, 200, 170), faixa=(120, 70, 40), roupa=((120, 90, 70), (86, 62, 48)), manto=((90, 60, 46), (64, 42, 32)), expr='triste', idade=0.9, seed=13),
    'mulher':  dict(pele='morena', fem=True, cabelo='peruca', cor_cabelo=(20, 16, 18), cor_cabelo_l=(70, 60, 70), delineado=True, labio=(196, 60, 70), roupa=LINHO, colar=True, expr='bravo', sardas=0, seed=14),
    'copeiro': dict(pele='morena', cabelo='peruca', cor_cabelo=(24, 18, 16), tiara=(198, 58, 40), roupa=LINHO, cinto=(198, 58, 40), expr='medo', sardas=10, seed=15),
    'admin':   dict(pele='escura', cabelo='calvo', cor_cabelo=(20, 14, 12), roupa=LINHO, colar=True, expr='bravo', sardas=0, seed=16),
    'rei':     dict(pele='morena', cabelo='nemes', barba=None, roupa=LINHO, colar=True, expr='sereno', sardas=0, seed=17),
    'potifar': dict(pele='escura', cabelo='peruca', cor_cabelo=(20, 14, 12), roupa=((196, 60, 40), (140, 40, 28)), colar=True, expr='bravo', sardas=0, seed=18),
}
for i, (cab, bar, cc, roupa, veu) in enumerate((('longo', 'media', (50, 30, 20), VERDE, (120, 100, 70)),
                                                 ('calvo', 'cheia', (34, 22, 16), AZUL, None),
                                                 ('cacheado', 'media', (70, 44, 26), OCRE, None),
                                                 ('longo', 'cheia', (30, 20, 14), VERM, (90, 110, 80)),
                                                 ('pontas', 'curta', (56, 36, 22), ((150, 110, 150), (110, 76, 110)), (170, 150, 100)),
                                                 ('longo', 'media', (40, 26, 18), ((110, 130, 90), (80, 96, 64)), None))):
    ELENCO[f'irmao_x{i}'] = dict(pele=('morena', 'clara')[i % 2], cabelo=cab, barba=bar, cor_cabelo=cc, roupa=roupa, veu=veu, expr='neutro', seed=30 + i)

# ================================================================ sprite: corpo + cabeça (s = escala da cabeça)
SW, SH = 1500, 2000                                       # tela do sprite; cabeça no alto, centro em x=750
def sprite(nome, s=0.8, boca='fechada', olhos='abertos', gesto=None, **mud):
    p = dict(ELENCO[nome]); p.update(mud)
    t = CT.Tela(SW, SH)
    top = 60
    corpo(t, SW/2, top + 690*s, s, p, gesto=gesto)
    img = t.final()
    c = Canvas(SW, SH, seed=3)
    cabeca(c, SW/2, top, s, p, boca=boca, olhos=olhos)
    img.alpha_composite(c.finish(1.0))
    return img.crop(img.getbbox())

def ficha():
    nomes = list(ELENCO)[:15]
    cols = 5; cw, ch = 420, 520
    sheet = Image.new('RGB', (cols*cw, math.ceil(len(nomes)/cols)*ch), (60, 40, 30))
    for i, n in enumerate(nomes):
        im = sprite(n, s=0.7, gesto='aponta' if n == 'irmao1' else None)
        im.thumbnail((cw - 20, ch - 50))
        x, y = (i % cols)*cw + (cw - im.width)//2, (i//cols)*ch + 10
        sheet.paste(im, (x, y), im)
        ImageDraw.Draw(sheet).text(((i % cols)*cw + 12, (i//cols)*ch + ch - 34), n, fill=(255, 230, 180), font=None)
    out = os.path.join(HERE, 'ficha_elenco.png'); sheet.save(out); print(out)

if __name__ == '__main__':
    ficha()
