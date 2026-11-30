"""Vídeo completo: "Ele voltou pedindo emprego e ganhou uma festa" (Lucas 15). Desenho de tinta em código + narração ElevenLabs."""
import json, math, os, random, subprocess, sys, pickle
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../toon')); sys.path.insert(0, HERE)
import prodigo_cast as PC
import previa as PV
from kit import Canvas, INK, FINE, hexc, hard_shadow, K
from render import finish

FW, FH, FPS = 1080, 1920, 30
WW, WH = PV.WW, PV.WH
FONT = PV.FONT
put, spring, ease = PV.put, PV.spring, PV.ease
def cam(img, z, cx, cy):
    hw, hh = FW/2/z, FH/2/z
    if img.width >= 2*hw: cx = min(max(cx, hw), img.width - hw)
    if img.height >= 2*hh: cy = min(max(cy, hh), img.height - hh)
    return PV.cam(img, z, cx, cy)
B, BD, PALE, PALE_D = PC.BLUE, PC.BLUE_D, PC.PALE, PC.PALE_D
GOLD, GOLD_D, RED, RED_D, SKIN, SKIN_D = PC.GOLD, PC.GOLD_D, PC.RED, PC.RED_D, PC.SKIN, PC.SKIN_D
YEL = (255, 226, 26)

# ---------------------------------------------------------------- tempos reais das falas
GAP = {1: .35, 2: .35, 3: .3, 4: .4, 5: .4, 6: .35, 7: .35, 8: .5, 9: .45}
T, D, W = {}, {}, {}
t = 1.0
for i in range(1, 11):
    T[i] = t; D[i] = PV.dur(f'{HERE}/voz/proc/fala{i}.wav'); W[i] = PV.words(i, t)
    t += D[i] + GAP.get(i, 0)
END = round(T[10] + D[10] + 2.2, 2)
def _n(x): return ''.join(ch for ch in x.lower() if ch.isalnum() or ch in 'áàâãéêíóôõúç')
def at(i, txt, k=0):
    hits = [w for w in W[i] if _n(w['w']) == _n(txt)] or [w for w in W[i] if _n(txt) in _n(w['w'])]
    return hits[k]
def s(i, txt, k=0, off=-0.06): return at(i, txt, k)['s'] + off

SHOTS = [
    ('capa', 0, T[1]),
    ('patio', T[1], s(1, 'acabou')), ('chiq1', s(1, 'acabou'), T[2]),
    ('selo', T[2], s(2, 'mais') - 0.12), ('fala', s(2, 'mais') - 0.12, s(2, 'minha')), ('paiR', s(2, 'minha'), T[3]),
    ('bolsa', T[3], s(3, 'Repartiu')), ('parte', s(3, 'Repartiu'), T[4]),
    ('noite', T[4], s(4, 'Veio')), ('fome', s(4, 'Veio'), T[5]),
    ('chiq2', T[5], s(5, 'ali') - 0.15), ('caiu', s(5, 'ali') - 0.15, s(5, 'ensaiou')), ('ensaia', s(5, 'ensaiou'), T[6]),
    ('avista', T[6], s(6, 'Correu')), ('corre', s(6, 'Correu'), s(6, 'abraçou') - 0.2), ('abraco', s(6, 'abraçou') - 0.2, s(6, 'pediu')),
    ('lista', s(6, 'pediu'), T[7]),
    ('emprego', T[7], s(7, 'Voltou')), ('festa', s(7, 'Voltou'), T[8]), ('palavra', T[8], T[9]),
    ('convite', T[9], T[10]), ('cartela', T[10], END + 1),
]

def caps():
    out = []
    for i in range(1, 11):
        cur = []
        for w in W[i]:
            cur.append(w)
            if len(cur) == 3 or w['w'][-1] in '.,?:!;':
                out.append(cur); cur = []
        if cur: out.append(cur)
    merged = []
    for ch in out:
        if merged and len(ch) == 1 and len(merged[-1]) <= 3 and ch[0]['w'][0].isdigit():
            merged[-1] = merged[-1] + ch
        else:
            merged.append(ch)
    res = []
    for ch in merged:
        txt = ' '.join(w['w'] for w in ch).upper()
        for c_ in '.,"“”:;': txt = txt.replace(c_, '')
        res.append((ch[0]['s'], ch[-1]['e'] + 0.25, txt))
    return res
CAPS = caps()

# ---------------------------------------------------------------- cenários novos
def sky_bg(c, col):
    c.d.rectangle([0, 0, WW*K, WH*K], fill=col + (255,))

def estrada(sunset=False):
    c = Canvas(WW, WH, seed=501)
    sky_bg(c, hexc('#f2c98a') if sunset else PV.SKY)
    if sunset:
        sun = c.ellipse_pts(900, 980, 150, 150, 20); c.poly(sun, hexc('#fbe7a6'))
        for y, w_ in ((900, 520), (960, 640)):
            c.poly([(900 - w_/2, y), (900 + w_/2, y - 6), (900 + w_/2 - 40, y + 16), (900 - w_/2 + 30, y + 20)], hexc('#e7a35f'), smooth=False)
    c.reseed(502)
    hills = [(0, 1150), (300, 1060), (640, 1120), (980, 1040), (1300, 1100), (1300, 1500), (0, 1500)]
    c.poly(hills, hexc('#c8a0b0') if sunset else hexc('#9aa6de')); c.ink(hills[:5], 1.8, FINE, alpha=180)
    gr = [(0, 1180), (1300, 1140), (1300, WH), (0, WH)]
    c.poly(gr, GOLD if not sunset else hexc('#d79a4a'), smooth=False)
    for y in range(1240, WH, 90):
        c.dash_row([(0, y), (1300, y - 20)], gap=34, length=14, w=1.4, color=GOLD_D, angle_off=1.4)
    road = [(610, 1160), (660, 1160), (760, 1500), (980, WH), (380, WH), (560, 1500)]
    c.poly(road, hexc('#e8d3a4') if not sunset else hexc('#e9b97a'), smooth=False)
    c.ink([(610, 1160), (560, 1500), (380, WH)], 3.0); c.ink([(660, 1160), (760, 1500), (980, WH)], 3.0)
    c.dots(420, 1300, 900, WH, 120, 2.0, GOLD_D, 170)
    # casa do pai no morro, à esquerda
    hs = [(120, 1150), (330, 1150), (330, 1010), (250, 980), (120, 1010)]
    c.poly(hs, PALE, smooth=False); c.ink(hs + [hs[0]], 2.6)
    c.poly([(190, 1150), (190, 1080), (230, 1060), (270, 1080), (270, 1150)], hexc('#4a2e3e'), smooth=False)
    if sunset:
        c.poly([(140, 1040), (175, 1040), (175, 1075), (140, 1075)], hexc('#fbe7a6'), smooth=False)
    # oliveiras
    for x, y in ((80, 1250), (1150, 1230), (1000, 1320)):
        c.reseed(int(x))
        c.ink([(x, y + 140), (x + 6, y + 40)], 14, GOLD_D, taper=0.1)
        for k in range(7):
            b_ = c.ellipse_pts(x + c.rng.uniform(-70, 70), y + c.rng.uniform(-40, 30), 50, 34, 10, 0.1)
            c.poly(b_, hexc('#7d8a4a')); c.ink(b_, 1.6, closed=True)
    return c.finish(1.0)

def cidade(night=True):
    c = Canvas(WW, WH, seed=601)
    sky_bg(c, hexc('#1f2c66') if night else hexc('#c9c3b0'))
    if night:
        moon = c.ellipse_pts(980, 330, 90, 90, 18)
        halo = c.ellipse_pts(980, 330, 150, 150, 18); c.poly(halo, hexc('#34418a'))
        c.poly(moon, PALE); c.ink(moon, 2.2, closed=True)
        c.dots(0, 0, WW, 900, 60, 2.0, PALE, 220)
    lit = hexc('#f0a08a') if night else hexc('#d8c8a0')
    shd = hexc('#2b3a8a') if night else hexc('#9a93b0')
    xs = [-20, 220, 480, 760, 1020]
    for i, x0 in enumerate(xs):
        c.reseed(610 + i)
        w_ = 240; top = 820 + (i % 2)*140
        front = [(x0, top), (x0 + w_, top), (x0 + w_, 1700), (x0, 1700)]
        c.poly(front, lit, smooth=False)
        c.poly([(x0 + w_*0.55, top), (x0 + w_, top), (x0 + w_, 1700), (x0 + w_*0.75, 1700)], shd, smooth=False)   # luz em diagonal dura
        c.ink(front + [front[0]], 3.0)
        for wy in range(top + 80, 1600, 190):
            win = [(x0 + 40, wy), (x0 + 110, wy), (x0 + 110, wy + 90), (x0 + 40, wy + 90)]
            c.poly(win, (GOLD if night and c.rng.random() < 0.6 else hexc('#3a2a4a')), smooth=False); c.ink(win + [win[0]], 2.0)
        c.ticks(x0 + 10, top + 20, x0 + w_ - 10, 1680, 10, 16, 1.3, FINE, angle=0.05)
    gr = [(0, 1700), (1300, 1680), (1300, WH), (0, WH)]
    c.poly(gr, hexc('#3a3570') if night else hexc('#b8a98a'), smooth=False)
    for y in range(1740, WH, 70):                          # pedras do calçamento
        c.dash_row([(0, y), (1300, y - 10)], gap=60, length=40, w=1.6, color=FINE, angle_off=0.05, alpha=160)
    if night:
        for x in (180, 640, 1110):                         # lanternas
            c.ink([(x, 1080), (x, 1170)], 3)
            lan = c.ellipse_pts(x, 1200, 30, 40, 10); c.poly(lan, GOLD); c.ink(lan, 2.4, closed=True)
    return c.finish(1.0)

def festa_bg(base):
    """o pátio à noite: superfícies iluminadas em salmão, sombras cobalto, lanternas"""
    a = np.asarray(base.convert('RGB')).astype(np.float32)
    lum = a.mean(axis=2, keepdims=True)/255
    night = np.array([43, 58, 138], np.float32)*(1 - lum) + np.array([240, 160, 138], np.float32)*lum
    a = a*0.35 + night*0.65
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8)).convert('RGBA')
    c = Canvas(WW, WH, seed=701)
    c.d.rectangle([0, 0, WW*K, 900*K], fill=hexc('#1f2c66') + (255,))
    moon = c.ellipse_pts(1050, 300, 80, 80, 16); c.poly(moon, PALE)
    c.dots(0, 0, WW, 880, 70, 2.0, PALE, 230)
    c.ink([(0, 980), (330, 1060), (650, 1000), (980, 1070), (1300, 990)], 3.0)     # cordão das lanternas
    over = c.finish(1.0)
    sky = over.crop((0, 0, WW, 900))
    im.alpha_composite(sky, (0, 0))
    return im

def calf():
    c = Canvas(560, 420, seed=801)
    bd = c.ellipse_pts(250, 220, 180, 100, 18, 0.03); c.poly(bd, PALE)
    for (x, y, r) in ((200, 200, 40), (300, 250, 34)):
        sp = c.ellipse_pts(x, y, r, r*0.8, 10, 0.1); c.poly(sp, GOLD)
    c.ink(bd, 3.4, closed=True)
    for lx in (140, 200, 300, 360):
        lg = [(lx - 16, 290), (lx + 16, 290), (lx + 14, 390), (lx - 14, 390)]
        c.poly(lg, PALE); c.ink(lg, 2.4, closed=True); c.poly([(lx - 14, 380), (lx + 14, 380), (lx + 14, 396), (lx - 14, 396)], INK, smooth=False)
    hd = c.ellipse_pts(430, 170, 72, 64, 12, 0.03); c.poly(hd, PALE); c.ink(hd, 3.0, closed=True)
    sn = c.ellipse_pts(470, 205, 36, 26, 10); c.poly(sn, SKIN); c.ink(sn, 2.4, closed=True)
    for e_ in ((400, 110), (450, 104)):
        ear = [(e_[0], e_[1] + 10), (e_[0] - 30, e_[1] - 10), (e_[0] + 4, e_[1] - 4)]; c.poly(ear, GOLD); c.ink(ear, 2.0, closed=True)
    c.ink([(424, 154), (436, 158)], 4.5)
    c.ink([(80, 200), (50, 260), (60, 300)], 3)
    return hard_shadow(c.im, (330*K, 0), (380*K, 420*K), (0.72, 0.68, 0.97), side=-1)

def item_card(kind):
    """inserção de objeto da lista (roupa, anel, sandálias)"""
    c = Canvas(700, 600, seed=900)
    if kind == 'roupa':
        rb = [(120, 160), (580, 160), (620, 470), (80, 470)]
        c.poly(rb, RED, smooth=False); c.ink(rb + [rb[0]], 4)
        c.ink([(100, 200), (600, 200)], 8, GOLD)
        PC.scroll_row(c, 110, 590, 440, 40, GOLD_D)
        for xx in (220, 350, 480):
            m = c.ellipse_pts(xx, 320, 30, 26, 10); c.poly(m, GOLD); c.ink(m, 2.4, closed=True)
    elif kind == 'anel':
        PC.hand(c, 350, 120, 0.0, lit=True, ring=True, sc=4.6, seed=4)
    else:  # sandálias
        for x0 in (160, 380):
            sole = c.ellipse_pts(x0 + 80, 320, 90, 200, 14, 0.02); c.poly(sole, GOLD_D); c.ink(sole, 3.4, closed=True)
            c.ink([(x0 + 20, 260), (x0 + 140, 360)], 12, RED_D); c.ink([(x0 + 140, 260), (x0 + 20, 360)], 12, RED_D)
    return c.finish(1.0)

# ---------------------------------------------------------------- personagens
def cast():
    p = os.path.join(HERE, 'cast_full.pkl')
    if os.path.exists(p): return pickle.load(open(p, 'rb'))
    A = {}
    for e in ('neutral', 'blink', 'joy', 'talk'):
        A[('filho', e)] = PC.figure('filho_rico', 'filho', e, 0.95, reach=True)
    for e in ('neutral', 'joy'):
        A[('rico', e)] = PC.figure('filho_rico', 'filho', e, 0.95)
    for e in ('neutral', 'blink', 'shock', 'grief', 'joy', 'talk'):
        A[('pai', e)] = PC.figure('pai', 'pai', e, 1.05)
    for e in ('grief', 'blink', 'shock', 'talk', 'neutral', 'joy'):
        A[('trapo', e)] = PC.figure('filho_trapo', 'filho', e, 0.95)
    A[('trapo_mao', 'grief')] = PC.figure('filho_trapo', 'filho', 'grief', 0.95, reach=True)
    for e in ('joy', 'blink', 'neutral'):
        A[('festa', e)] = PC.figure('filho_festa', 'filho', e, 0.95)
    A[('emp', 'joy')] = PC.figure('empregado', 'empregado', 'joy', 0.95)
    A['pig'] = PC.pig(); A['calf'] = calf()
    A['patio'] = PV.patio(); A['chiq'] = PV.chiqueiro()
    A['estrada'] = estrada(False); A['estrada_sol'] = estrada(True)
    A['noite'] = cidade(True); A['dia'] = cidade(False)
    A['festa'] = festa_bg(A['patio'])
    for k in ('roupa', 'anel', 'sandalias'): A['item_' + k] = item_card(k)
    pickle.dump(A, open(p, 'wb'))
    return A

def talking(i, t, base='neutral', talk='talk'):
    return talk if any(w['s'] <= t <= w['e'] for w in W[i]) and int(t*8) % 2 == 0 else base

def bolsa_frame(u):
    c = Canvas(FW, FH, seed=700)
    c.d.rectangle([0, 0, FW*K, FH*K], fill=RED + (255,))
    c.reseed(701)
    for yy in range(0, FH, 46):
        c.dash_row([(0, yy), (FW, yy + 10)], gap=24, length=10, w=2, color=GOLD, angle_off=1.57)
    bg = c.finish(1.0).filter(ImageFilter.GaussianBlur(6))
    hc = Canvas(500, 500, seed=702); PC.hand(hc, 250, 330, math.pi, lit=True, sc=4.2, seed=3)
    hand = hc.finish(2.0)
    img = bg.copy(); img.alpha_composite(hand, (FW//2 - hand.width//2, 1000))
    fall = min(1, u/0.35); k = spring(u - 0.35, 12, 26) if u > 0.35 else 0
    py = -420 + (1210 + 420)*ease(fall) - (30*(1 - k) if u > 0.35 else 0)
    pc = Canvas(300, 320, seed=703)
    pu = [(80, 40), (220, 50), (270, 200), (240, 290), (70, 290), (30, 190)]
    pc.poly(pu, GOLD); pc.ink(pu, 6, closed=True); pc.ink([(70, 70), (230, 78)], 9)
    pc.dots(70, 120, 240, 270, 20, 4, GOLD_D, 255)
    purse = pc.finish(1.6)
    img.alpha_composite(purse, (FW//2 - purse.width//2 + 20, int(py)))
    return cam(img, 1.0 + 0.05*u, FW/2, FH/2)

_bolsa = {}
def frame(f, A):
    t = f/FPS
    name, s0, s1 = next((sh for sh in SHOTS if sh[1] <= t < sh[2]), SHOTS[-1])
    u = min(1, max(0, (t - s0)/max(1e-3, s1 - s0)))
    if name in ('capa', 'patio', 'chiq1', 'selo', 'fala', 'paiR'):
        # mesmos planos da prévia aprovada, com o tempo deslocado para o filme completo
        img = PV.frame(f, PV_A) if False else prev_shot(name, t, u, s0, A)
    elif name == 'bolsa':
        img = bolsa_frame(u)
    elif name == 'parte':
        w = A['estrada'].copy()
        sc = 1 - 0.75*ease(u)
        x = 700 - 60*u; feet = 2150 - 900*ease(u)
        bob = 10*abs(math.sin(t*9))*sc
        put(w, A[('rico', 'joy')], x, feet - bob, 1150*sc)
        PV.birds(w, t)
        img = cam(w, 1.0 + 0.04*u, 650, 1250)
    elif name == 'noite':
        w = A['noite'].copy()
        e = 'joy' if int(t*5) % 3 else 'neutral'
        put(w, A[('rico', e)], 650, 2120, 1200, rot=4*math.sin(t*6))
        d = ImageDraw.Draw(w)
        for i in range(26):                                 # moedas escorrendo da mão
            r = random.Random(i); age = (t*1.6 + r.random()) % 1
            x = 820 + r.uniform(-30, 60) + age*80; y = 1500 + age*600
            d.ellipse([x, y, x + 26, y + 18], fill=GOLD + (255,), outline=INK + (255,), width=3)
        img = cam(w, 1.05 + 0.06*u, 650, 1350)
    elif name == 'fome':
        w = A['dia'].copy()
        put(w, A[('trapo_mao', 'grief')], 650 + 80*(1 - u), 2120, 1150)
        d = ImageDraw.Draw(w)
        for i in range(14):                                 # folhas secas voando
            r = random.Random(50 + i); x = (r.uniform(0, WW) + t*260) % WW; y = 1500 + 300*math.sin(t*2 + i) + r.uniform(0, 400)
            d.polygon([(x, y), (x + 26, y + 8), (x + 10, y + 22)], fill=GOLD_D + (255,), outline=INK + (255,))
        img = cam(w, 1.02 + 0.08*ease(u), 650 - 40*u, 1400)
    elif name == 'chiq2':
        w = A['chiq'].copy(); bob = 8*math.sin(t*9)
        put(w, A['pig'], 980, 1900 + bob, 380)                          # porco comendo no cocho
        put(w, A['pig'].transpose(Image.FLIP_LEFT_RIGHT), 330, 2150 - bob, 360)
        put(w, A[('trapo', 'blink' if 0.48 < u < 0.53 else 'grief')], 620, 1990, 1150)
        img = cam(w, 1.02 + 0.5*ease(max(0, u - 0.45)/0.55), 650 + 150*ease(max(0, u - 0.45)/0.55), 1500 + 60*u)
    elif name in ('caiu', 'ensaia'):
        w = A['chiq'].copy()
        put(w, A['pig'], 980, 1900, 380)
        if name == 'caiu':
            e = 'grief' if t < s(5, 'caindo') else ('shock' if t < s(5, 'caindo') + 0.55 else 'neutral')
            k = spring(t - s(5, 'caindo'), 10, 20) if t >= s(5, 'caindo') else 0
        else:
            e = talking(5, t) if t >= s(5, 'Me', 0, 0) - 0.05 else 'neutral'; k = 1
        put(w, A[('trapo', e)], 620, 1990, 1150)
        img = cam(w, 2.3 + 0.1*k, 600, 1990 - 1150 + 330)
    elif name == 'avista':
        w = A['estrada_sol'].copy()
        put(w, A[('trapo', 'grief')], 760, 1300 + 40*u, 160 + 40*u)        # filho pequeno, ainda longe
        pe = 'shock' if t >= s(6, 'avistou') else 'neutral'
        put(w, A[('pai', pe)], 230, 1160, 230)                            # pai na porta da casa
        if t < s(6, 'quando'):
            img = cam(w, 1.0 + 0.04*u, 650, 1300)
        else:
            k = spring(t - s(6, 'quando'), 9, 18)
            w2 = A['estrada_sol'].copy()
            put(w2, A[('pai', pe)], 520, 2150, 1320)
            img = cam(w2, 1.85 + 0.12*k, 540, 2150 - 1320 + 420)
    elif name == 'corre':
        w = A['estrada_sol'].copy()
        put(w, A[('trapo', 'shock')], 860, 1700, 700)
        x = 200 + 420*ease(u); bob = 30*abs(math.sin(t*14))
        put(w, A[('pai', 'joy')], x, 1760 - bob, 900, rot=-10 + 4*math.sin(t*14))
        d = ImageDraw.Draw(w)
        for i in range(10):
            r = random.Random(i); age = (t*3 + r.random()) % 1
            px = x - 120 - age*140; py = 1740 - age*60
            d.ellipse([px, py, px + 40*(1 - age) + 6, py + 24*(1 - age) + 4], fill=GOLD_D + (int(200*(1 - age)),))
        img = cam(w, 1.15, 560, 1450)
    elif name == 'abraco':
        w = A['estrada_sol'].copy()
        fe = 'grief' if u < 0.5 else 'joy'
        put(w, A[('trapo', fe)], 720, 1880, 1000, rot=6)
        put(w, A[('pai', 'joy')], 540, 1900, 1120, rot=-8)
        # braços do pai envolvendo o filho (manga creme e mãos nas costas)
        d = Canvas(WW, WH, seed=950)
        arm = [(560, 1180), (700, 1150), (860, 1240), (880, 1320), (840, 1330), (700, 1250), (580, 1260)]
        d.poly(arm, PALE); d.ink(arm, 3.4, closed=True)
        PC.hand(d, 860, 1300, -1.2, lit=True, sc=1.6, seed=7)
        w.alpha_composite(d.finish(1.0))
        img = cam(w, 1.5 + 0.15*u, 640, 1350)
    elif name == 'lista':
        items = [('roupa', s(6, 'roupa', 0, -0.15)), ('anel', s(6, 'anel', 0, -0.1)), ('sandalias', s(6, 'sandálias', 0, -0.1)), ('bezerro', s(6, 'bezerro', 0, -0.1))]
        cur = 'emp'
        for nm, st in items:
            if t >= st: cur = nm
        bg = Canvas(FW, FH, seed=960); bg.d.rectangle([0, 0, FW*K, FH*K], fill=hexc('#f2c98a') + (255,))
        bg.reseed(961)
        for yy in range(0, FH, 60):
            bg.dash_row([(0, yy), (FW, yy + 14)], gap=40, length=16, w=2, color=GOLD, angle_off=1.4, alpha=160)
        img = bg.finish(1.0)
        if cur == 'emp':
            put(img, A[('emp', 'joy')], FW/2, 1800, 1500)
        elif cur == 'bezerro':
            cv = A['calf']; cv = cv.resize((cv.width*2//3, cv.height*2//3), Image.LANCZOS)
            img.alpha_composite(cv, (FW//2 - cv.width//2, 760))
        else:
            it = A['item_' + cur]; k = spring(t - dict(items)[cur], 12, 24)
            sc = 0.8 + 0.4*k
            it2 = it.resize((int(it.width*sc), int(it.height*sc)), Image.LANCZOS)
            img.alpha_composite(it2, (FW//2 - it2.width//2, 900 - it2.height//2))
    elif name == 'emprego':
        w = A['estrada_sol'].copy()
        put(w, A[('pai', 'joy')], 380, 2050, 1250)
        e = talking(7, t, 'neutral') if t < s(7, 'Ele') else 'shock'
        put(w, A[('trapo', e)], 900, 2050, 1150)
        img = cam(w, 2.0, 870, 2050 - 1150 + 360)
    elif name in ('festa', 'palavra'):
        w = A['festa'].copy()
        d = ImageDraw.Draw(w)
        for i, x in enumerate((160, 480, 800, 1120)):        # lanternas balançando
            yy = 1050 + 30*math.sin(i*1.1) + 8*math.sin(t*3 + i)
            d.ellipse([x - 34, yy - 44, x + 34, yy + 44], fill=GOLD + (255,), outline=INK + (255,), width=4)
            d.ellipse([x - 70, yy - 80, x + 70, yy + 80], outline=GOLD + (70,), width=10)
        for i in range(40):                                   # pétalas/confete
            r = random.Random(300 + i); x = (r.uniform(0, WW) + t*40) % WW; y = (r.uniform(0, WH) + t*r.uniform(80, 160)) % WH
            d.rectangle([x, y, x + 10, y + 6], fill=(RED if i % 3 else GOLD) + (255,))
        dance = 14*abs(math.sin(t*7))
        put(w, A[('emp', 'joy')], 1080, 2100 - dance*0.5, 1000)
        if name == 'festa':
            put(w, A[('pai', 'joy')], 420, 2100 - dance, 1300)
            put(w, A[('festa', 'joy' if int(t*3) % 4 else 'blink')], 780, 2100 - dance*0.8, 1220)
            img = cam(w, 1.0 + 0.08*u, 650, 1350)
        else:
            put(w, A[('festa', 'joy')], 780, 2100, 1220)
            put(w, A[('pai', talking(8, t, 'joy'))], 420, 2100, 1300)
            img = cam(w, 1.55 + 0.25*u, 560 + 80*math.sin(u*2.2), 1300)
    elif name == 'convite':
        w = A['chiq'].copy()
        g = ImageDraw.Draw(w)
        for r_, a_ in ((80, 35), (55, 60)):
            g.ellipse([1070 - r_, 1035 - r_, 1070 + r_, 1035 + r_], fill=(255, 226, 150, a_))
        hs = [(1036, 1062), (1104, 1062), (1104, 1018), (1070, 1000), (1036, 1018)]
        g.polygon(hs, fill=B + (255,), outline=INK + (255,))
        g.rectangle([1062, 1030, 1078, 1046], fill=(255, 240, 170, 255))
        img = cam(w, 1.05 + 1.1*ease(u), 650 + 420*ease(u), 1300 - 260*ease(u))
        lay = Image.new('RGBA', (FW, FH), (255, 200, 120, int(40*u)))
        img = img.convert('RGBA'); img.alpha_composite(lay)
    else:
        img = cartela(t - s0, A)
    img = img.convert('RGB')
    for (_, a, _b) in SHOTS[1:]:                              # chicote entre planos
        dt = t - a
        if -2/FPS <= dt < 3/FPS:
            amt = int(60*(1 - abs(dt)*FPS/3))
            if amt > 4:
                arr = np.asarray(img).astype(np.float32); st = max(1, amt//6)
                rng_ = range(-amt, amt + 1, st)
                img = Image.fromarray((sum(np.roll(arr, s_, axis=1) for s_ in rng_)/len(rng_)).astype(np.uint8))
    img = finish(img, f)
    if name == 'capa': img = PV.capa_text(img)
    if name != 'cartela': img = caption(img, t)
    return img

def prev_shot(name, t, u, s0, A):
    """planos da prévia (pátio, chiqueiro, selo, fala, reação do pai)"""
    if name == 'capa':
        w = A['chiq'].copy()
        put(w, A['pig'], 380, 2050, 360); put(w, A['pig'].transpose(Image.FLIP_LEFT_RIGHT), 980, 2160, 400)
        put(w, A[('trapo', 'grief')], 650, 2120, 950)
        return cam(w, 1.02, 650, 1160)
    if name == 'patio':
        h = s(1, 'herança', 0, 0); v = at(1, 'vivo')['e']
        pai_e = 'grief' if t >= v + 0.2 else ('shock' if t >= h else ('blink' if 0.55 < t - s0 < 0.65 else 'neutral'))
        fil_e = talking(1, t, 'neutral', 'joy') if t < v else 'neutral'
        k = spring(t - h, 9, 18) if t >= h else 0
        w = PV.patio_world(A, t, pai_e, fil_e, fil_rot=3); PV.birds(w, t)
        return cam(w, 1.0 + 0.07*ease(u) + 0.03*k, 650 - 20*u, 1250)
    if name == 'chiq1':
        w = A['chiq'].copy(); bob = 8*math.sin(t*9)
        put(w, A['pig'], 380, 2050 + bob, 360); put(w, A['pig'].transpose(Image.FLIP_LEFT_RIGHT), 980, 2160 - bob, 400)
        put(w, A[('trapo', 'blink' if 0.45 < u < 0.55 else 'grief')], 650, 1960, 1150)
        return cam(w, 1.04 + 0.12*ease(u), 650, 1500 - 120*u)
    if name in ('selo', 'fala'):
        fil_e = talking(2, t, 'neutral', 'talk')
        w = PV.patio_world(A, t, 'neutral', fil_e, fil_rot=3)
        img = cam(w, 2.35 + 0.12*ease(u), PV.FIL_X - 40, PV.FEET - PV.FIL_H + 330)
        if name == 'selo' and t > s0 + 0.15:
            k = min(1, (t - s0 - 0.15)/0.12); sc = 1.6 - 0.6*k
            tag = Image.new('RGBA', (620, 150), (0, 0, 0, 0)); d = ImageDraw.Draw(tag)
            d.rounded_rectangle([6, 6, 614, 144], 18, fill=PALE + (255,), outline=RED + (255,), width=10)
            d.text((310, 76), 'LUCAS 15:12 · NTLH', font=ImageFont.truetype(FONT, 56), fill=RED + (255,), anchor='mm')
            tag = tag.rotate(-6, expand=True, resample=Image.BICUBIC)
            tag = tag.resize((int(tag.width*sc), int(tag.height*sc)), Image.LANCZOS)
            img = img.convert('RGBA'); img.alpha_composite(tag, (int(FW/2 - tag.width/2), int(330 - tag.height/2)))
        return img
    # reação do pai
    pe = 'shock' if t < s(2, 'herança') else 'grief'
    k = spring(t - s0, 9, 18)
    w = PV.patio_world(A, t, pe, 'neutral')
    return cam(w, 2.05 + 0.15*k, PV.PAI_X + 20, PV.FEET - PV.PAI_H + 420 - 10*k)

def cartela(tt, A):
    c = Canvas(FW, FH, seed=990)
    c.d.rectangle([0, 0, FW*K, FH*K], fill=hexc('#efe6d2') + (255,))
    c.reseed(991)
    for yy in range(0, FH, 70):
        c.dash_row([(0, yy), (FW, yy + 12)], gap=50, length=18, w=1.4, color=PALE_D, angle_off=1.4)
    img = c.finish(1.0)
    # pai e filho na festa, no alto
    fig = A[('pai', 'joy')]; put(img, fig, 380, 980, 780)
    put(img, A[('festa', 'joy')], 700, 980, 720)
    d = ImageDraw.Draw(img)
    k = min(1, tt/0.4)
    d.rounded_rectangle([140, 1040, 940, 1120], 18, fill=YEL + (255,))
    d.text((540, 1081), 'LIÇÃO DO DISCIPULADO', font=ImageFont.truetype(FONT, 50), fill=INK + (255,), anchor='mm')
    for i, line in enumerate(('O QUE SIGNIFICA', 'ARREPENDER-SE?')):
        d.text((540, 1210 + i*112), line, font=ImageFont.truetype(FONT, 100), fill=(255, 255, 255, 255), anchor='mm', stroke_width=10, stroke_fill=INK + (255,))
    d.text((540, 1470), 'opaladino.com.br/discipulado', font=ImageFont.truetype(FONT, 50), fill=RED + (255,), anchor='mm')
    d.text((540, 1530), '/arrepender-se', font=ImageFont.truetype(FONT, 50), fill=RED + (255,), anchor='mm')
    ay = 1640 + 18*math.sin(tt*6)                            # seta pro link
    d.polygon([(500, ay), (580, ay), (580, ay + 50), (620, ay + 50), (540, ay + 110), (460, ay + 50), (500, ay + 50)], fill=YEL + (255,), outline=INK + (255,))
    small = ImageFont.truetype(PV.FONT.replace('900', '800'), 26)
    d.text((540, 1830), 'Texto bíblico: NTLH, Sociedade Bíblica do Brasil · Lucas 15:11-24', font=small, fill=FINE + (255,), anchor='mm')
    d.text((540, 1866), 'Desenho feito em código · Narração com voz sintética (ElevenLabs)', font=small, fill=FINE + (255,), anchor='mm')
    return cam(img, 1.0 + 0.03*min(1, tt/4), FW/2, FH/2)

def caption(img, t):
    cur = [c for c in CAPS if c[0] <= t < c[1]]
    if not cur: return img
    s_, e, txt = cur[-1]
    age = (t - s_)*FPS
    size = 112
    while True:
        font = ImageFont.truetype(FONT, size)
        bb = ImageDraw.Draw(Image.new('L', (1, 1))).textbbox((0, 0), txt, font=font, stroke_width=10)
        if bb[2] - bb[0] <= 960 or size < 60: break
        size -= 4
    lay = Image.new('RGBA', (FW, FH), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    a = 110 if age < 3 else 255
    d.text((FW/2 + 5, 1488), txt, font=font, fill=INK + (int(a*0.6),), anchor='mm', stroke_width=10, stroke_fill=INK + (int(a*0.6),))
    d.text((FW/2, 1480), txt, font=font, fill=YEL + (a,), anchor='mm', stroke_width=10, stroke_fill=INK + (a,))
    out = img.convert('RGBA'); out.alpha_composite(lay); return out.convert('RGB')

def audio():
    sfx = [('birds', T[1], 0.10, s(1, 'acabou') - T[1]), ('pig', s(1, 'acabou') + 0.2, 0.45, 2), ('sting', T[2] + 0.15, 0.4, 2),
           ('gasp', s(2, 'minha') + 0.05, 0.5, 2), ('coins', T[3] + 0.4, 0.6, 2), ('coins', T[4] + 0.3, 0.35, 2),
           ('pig', T[5] + 0.3, 0.4, 2), ('gasp', s(6, 'avistou', 0, 0), 0.45, 2), ('coins', s(6, 'anel', 0, 0), 0.25, 2),
           ('sting', T[10] + 0.1, 0.45, 2)]
    for (_, a, _b) in SHOTS[1:]:
        sfx.append(('whoosh', a - 0.1, 0.22, 2))
    ins, flt, labs = [], [], []
    for i in range(1, 11):
        ins += ['-i', f'{HERE}/voz/proc/fala{i}.wav']; ms = int(T[i]*1000)
        flt.append(f'[{i - 1}]adelay={ms}|{ms}[v{i}]'); labs.append(f'[v{i}]')
    ins += ['-i', f'{HERE}/trilha_mix.wav']
    flt.append(f'[10]atrim=0:{END:.2f},afade=t=out:st={END - 1.5:.2f}:d=1.5[mu]'); labs.append('[mu]')
    for j, (n, st, vol, dd) in enumerate(sfx):
        ins += ['-i', f'{HERE}/sfx/{n}.mp3']; ms = int(max(0, st)*1000)
        flt.append(f'[{11 + j}]atrim=0:{dd:.2f},volume={vol},adelay={ms}|{ms}[x{j}]'); labs.append(f'[x{j}]')
    fc = ';'.join(flt) + ';' + ''.join(labs) + f'amix=inputs={len(labs)}:normalize=0,atrim=0:{END:.2f}[mix];[mix]loudnorm=I=-14.5:TP=-1.5:LRA=11[out]'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', fc, '-map', '[out]', '-ar', '48000', f'{HERE}/filme_audio.wav'], check=True)

if __name__ == '__main__':
    A = cast()
    cmd = sys.argv[1]
    if cmd == 'info':
        print('END', END); [print(f'{a:6.2f} {b:6.2f} {n}') for n, a, b in SHOTS]
    elif cmd == 'still':
        for ts in sys.argv[2:]:
            frame(int(float(ts)*FPS), A).save(f'{HERE}/fs_{ts}.png')
    elif cmd == 'audio':
        audio()
    else:
        lo, hi = int(sys.argv[1]), int(sys.argv[2])
        os.makedirs(f'{HERE}/fframes', exist_ok=True)
        for f in range(lo, min(hi, int(END*FPS))):
            frame(f, A).save(f'{HERE}/fframes/{f:04d}.png', compress_level=1)
