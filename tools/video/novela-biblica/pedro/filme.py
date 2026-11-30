"""Vídeo completo: "Duas fogueiras" (Lucas 22 e João 21). Desenho de tinta em código + vozes ElevenLabs.
Uso: python3 filme.py info | still 3.5 10 | audio | <quadro_ini> <quadro_fim>"""
import json, math, os, random, subprocess, sys, pickle, unicodedata
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
TOON = os.path.join(HERE, '../toon')
sys.path.insert(0, TOON)
import pedro_cast as PC
from kit import Canvas, INK, FINE, hexc, hard_shadow, K
from render import finish

FW, FH, FPS = 1080, 1920, 30
WW, WH = 1300, 2311
FONT = os.path.join(TOON, 'fonts/package/files/nunito-latin-900-normal.woff')
FONT8 = FONT.replace('900', '800')
B, BD, PALE, PALE_D = PC.BLUE, PC.BLUE_D, PC.PALE, PC.PALE_D
GOLD, GOLD_D, RED, RED_D, SKIN = PC.GOLD, PC.GOLD_D, PC.RED, PC.RED_D, PC.SKIN
EMBER, NIGHT = PC.EMBER, PC.NIGHT
YEL = (255, 226, 26)
SHADE = (0.72, 0.68, 0.97)

# ---------------------------------------------------------------- utilidades
def dur(p):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p],
                                capture_output=True, text=True).stdout)
def spring(t, k=9.0, w=18.0): return 0.0 if t <= 0 else 1 - math.exp(-k*t)*math.cos(w*t)
def ease(x): x = min(max(x, 0), 1); return x*x*(3 - 2*x)

def put(world, fig, cx, feet, height, rot=0.0, flip=False):
    s = height/fig.height
    im = fig.resize((max(1, int(fig.width*s)), max(1, int(fig.height*s))), Image.LANCZOS)
    if flip: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    if rot: im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    world.alpha_composite(im, (int(cx - im.width/2), int(feet - im.height)))

def cam(img, z, cx, cy):
    hw, hh = FW/2/z, FH/2/z
    if img.width >= 2*hw: cx = min(max(cx, hw), img.width - hw)
    if img.height >= 2*hh: cy = min(max(cy, hh), img.height - hh)
    a = 1/z
    return img.transform((FW, FH), Image.AFFINE, (a, 0, cx - FW/2*a, 0, a, cy - FH/2*a), resample=Image.BICUBIC).convert('RGBA')

def night(im, amt=0.38):
    """luz da noite: claro vira salmão, escuro vira cobalto (paleta travada)"""
    a = np.asarray(im).astype(np.float32)
    rgb, al = a[..., :3], a[..., 3:]
    l = rgb.mean(axis=2, keepdims=True)/255
    m = np.array([43, 58, 138], np.float32)*(1 - l) + np.array([240, 160, 138], np.float32)*l
    return Image.fromarray(np.concatenate([rgb*(1 - amt) + m*amt, al], axis=2).clip(0, 255).astype(np.uint8))

def warm(im, amt=0.22):
    a = np.asarray(im).astype(np.float32)
    a[..., :3] = a[..., :3]*(1 - amt) + np.array([255, 170, 110], np.float32)*amt*(a[..., :3].mean(axis=2, keepdims=True)/255)
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))

# ---------------------------------------------------------------- tempos reais das falas
FALAS = {f['id']: f for f in json.load(open(f'{HERE}/falas.json', encoding='utf-8'))}
N = len(FALAS)
GAP = {1: .2, 2: .7, 3: .45, 4: .25, 5: .45, 6: .2, 7: .45, 8: .15, 9: .2, 10: 2.1, 11: .6, 12: 1.1, 13: 1.0,
       14: .35, 15: .3, 16: .35, 17: .15, 18: .6, 19: .45, 20: 1.5}
def words(i, t0):
    j = json.load(open(f'{HERE}/voz/stt/fala{i}.json'))
    return [dict(w=w['text'], s=t0 + w['start'], e=t0 + w['end']) for w in j['words'] if w['type'] == 'word']
T, D, W = {}, {}, {}
t = 2.4            # capa (1 s) + plano de abertura da roda em volta do fogo
for i in range(1, N + 1):
    T[i] = t; D[i] = dur(f'{HERE}/voz/proc/fala{i}.wav'); W[i] = words(i, t)
    t += D[i] + GAP[i]
END = round(t, 2)            # fim do gancho congelado
FINAL = round(END + 3.6, 2)  # cartela com o link
def _n(x):
    x = unicodedata.normalize('NFKD', x.lower())
    return ''.join(ch for ch in x if ch.isalnum())
def at(i, txt, k=0):
    hits = [w for w in W[i] if _n(w['w']) == _n(txt)]
    return hits[k]
def s(i, txt, k=0, off=-0.06): return at(i, txt, k)['s'] + off
def e(i): return W[i][-1]['e']

SHOTS = [
    ('capa', 0, 1.0), ('roda', 1.0, T[1]),
    ('acusa', T[1], s(1, 'estava')), ('dedo', s(1, 'estava'), T[2]),
    ('nega1', T[2], e(2) + 0.15),
    ('brasas', e(2) + 0.15, s(3, 'só')), ('brasas2', s(3, 'só'), s(3, 'duas', 1) - 0.25), ('duas', s(3, 'duas', 1) - 0.25, T[4]),
    ('ceia', T[4], T[5]), ('ceiaJ', T[5], s(5, 'você')), ('ceiaP', s(5, 'você'), s(5, 'não')), ('ceiaJ2', s(5, 'não'), T[6]),
    ('passo', T[6], T[7]), ('nega2', T[7], T[8]),
    ('hora', T[8], T[9]), ('galileu', T[9], T[10]), ('nega3', T[10], e(10) + 0.3),
    ('galo', e(10) + 0.3, T[12]),
    ('olhar', T[12], s(12, 'Então', 1)), ('saiu', s(12, 'Então', 1), s(12, 'chorou')), ('choro', s(12, 'chorou'), T[13]),
    ('lago', T[13], s(13, 'Pedro')), ('vestiu', s(13, 'Pedro'), s(13, 'jogou')), ('pulo', s(13, 'jogou'), T[14]),
    ('praia', T[14], s(14, 'quem')), ('jesusfogo', s(14, 'quem'), T[15]),
    ('pergunta', T[15], T[16]), ('lista', T[16], T[17]),
    ('triste', T[17], T[18]), ('amo', T[18], T[19]),
    ('fogueira', T[19], s(19, 'Antes')), ('olhou', s(19, 'Antes'), T[20]), ('chamado', T[20], e(20) + 0.25), ('congela', e(20) + 0.25, END),
    ('cartela', END, FINAL + 1),
]

def caps():
    out = []
    for i in range(1, N + 1):
        cur = []
        for w in W[i]:
            cur.append(w)
            if len(cur) == 3 or w['w'][-1] in '.,?:!;':
                out.append(cur); cur = []
        if cur: out.append(cur)
    res = []
    for ch in out:
        txt = ' '.join(w['w'] for w in ch).upper()
        for c_ in '.,"“”:;': txt = txt.replace(c_, '')
        res.append((ch[0]['s'], ch[-1]['e'] + 0.22, txt))
    return res
CAPS = caps()

# ---------------------------------------------------------------- cenários
def stars(c, n, y1):
    c.dots(0, 0, WW, y1, n, 2.0, PALE, 220)

def patio_noite():
    """pátio da casa do sumo sacerdote: muro de pedra, porta à esquerda, galeria em arco ao fundo, lua"""
    c = Canvas(WW, WH, seed=1101)
    c.d.rectangle([0, 0, WW*K, WH*K], fill=hexc('#1b2350') + (255,))
    halo = c.ellipse_pts(1040, 330, 170, 170, 20); c.poly(halo, hexc('#2c3a7a'))
    moon = c.ellipse_pts(1040, 330, 92, 92, 18); c.poly(moon, PALE); c.ink(moon, 2.2, closed=True)
    c.reseed(1102); stars(c, 70, 760)
    wall = [(0, 760), (WW, 740), (WW, 1780), (0, 1780)]
    c.poly(wall, hexc('#a8708a'), smooth=False)
    c.ink([(0, 760), (WW, 740)], 3.4)
    c.poly([(0, 730), (WW, 712), (WW, 760), (0, 778)], hexc('#7a5a8a'), smooth=False)    # beiral do muro
    c.ink([(0, 730), (WW, 712)], 3.0)
    c.reseed(1103)
    for yy in np.arange(810, 1760, 58):                                                   # fiadas de pedra
        x0 = c.rng.uniform(-40, 20)
        while x0 < WW:
            x1 = x0 + c.rng.uniform(60, 130)
            c.ink([(x0, yy), (x1, yy + c.rng.uniform(-2, 2))], 1.4, FINE, alpha=170)
            x0 = x1 + c.rng.uniform(14, 30)
    # galeria em arco (onde Jesus está preso), ao fundo à direita
    for ax in (900, 1120):
        arch = [(ax - 90, 1560), (ax - 90, 1120), (ax - 60, 1040), (ax, 1010), (ax + 60, 1040), (ax + 90, 1120), (ax + 90, 1560)]
        c.poly(arch, hexc('#1f2652'), smooth=True); c.ink(arch, 3.0)
    for lx in (990, 1230):                                                                 # tochas
        c.ink([(lx, 1180), (lx, 1290)], 6, GOLD_D)
        fl = [(lx - 18, 1180), (lx, 1120), (lx + 18, 1180)]; c.poly(fl, GOLD); c.ink(fl, 1.8, closed=True)
    # porta de madeira à esquerda
    door = [(90, 1780), (90, 1400), (180, 1330), (270, 1400), (270, 1780)]
    c.poly(door, hexc('#4a2e3e'), smooth=False); c.ink(door, 3.4)
    for dx in (130, 180, 230):
        c.ink([(dx, 1390 if dx == 180 else 1370), (dx, 1770)], 1.4, FINE)
    c.d.ellipse([(245 - 6)*K, (1590 - 6)*K, (245 + 6)*K, (1590 + 6)*K], fill=GOLD + (255,))
    # chão de lajes
    gr = [(0, 1780), (WW, 1780), (WW, WH), (0, WH)]
    c.poly(gr, hexc('#5a4a7a'), smooth=False)
    c.reseed(1104)
    for y in range(1830, WH, 80):
        c.dash_row([(0, y), (WW, y - 8)], gap=70, length=46, w=1.6, color=FINE, angle_off=0.05, alpha=170)
    c.dots(0, 1800, WW, WH, 140, 1.8, hexc('#3a2f5a'), 200)
    im = hard_shadow(c.finish(1.0), (980, 700), (1160, 2311), SHADE, side=-1)
    # luz da fogueira assada no cenário (círculo quente no meio do pátio)
    gl = Image.new('L', (WW, WH), 0); gd = ImageDraw.Draw(gl)
    gd.ellipse([650 - 620, 1950 - 520, 650 + 620, 1950 + 520], fill=120)
    gl = gl.filter(ImageFilter.GaussianBlur(160))
    warmc = Image.new('RGBA', (WW, WH), (255, 150, 95, 255)); warmc.putalpha(gl)
    im.alpha_composite(warmc)
    return im

def fora_noite():
    """lado de fora do portão: rua estreita, escura, uma réstia de lua"""
    c = Canvas(WW, WH, seed=1201)
    c.d.rectangle([0, 0, WW*K, WH*K], fill=hexc('#141a3e') + (255,))
    c.reseed(1202); stars(c, 40, 600)
    for i, (x0, top) in enumerate(((-40, 620), (820, 540))):
        fr = [(x0, top), (x0 + 520, top + 40), (x0 + 520, 1820), (x0, 1820)]
        c.poly(fr, hexc('#2b3a8a'), smooth=False); c.ink(fr + [fr[0]], 3.0)
        c.ticks(x0 + 20, top + 40, x0 + 500, 1800, 14, 18, 1.3, FINE, angle=0.05)
    c.poly([(470, 600), (900, 560), (980, 1820), (380, 1820)], hexc('#3e4fb0'), smooth=False)   # réstia de lua
    gr = [(0, 1820), (WW, 1820), (WW, WH), (0, WH)]
    c.poly(gr, hexc('#22264a'), smooth=False)
    c.dash_row([(0, 1900), (WW, 1890)], gap=80, length=50, w=1.4, color=FINE, angle_off=0.05, alpha=150)
    return c.finish(1.0)

def ceia_bg():
    """a sala da ceia: parede fria, facho de luz quente, mesa baixa com pão, cálice e lamparina"""
    c = Canvas(WW, WH, seed=1301)
    c.d.rectangle([0, 0, WW*K, WH*K], fill=hexc('#2b3a8a') + (255,))
    c.reseed(1302)
    c.ticks(0, 0, WW, 1600, 40, 22, 1.3, hexc('#22264a'), angle=0.05)
    c.poly([(80, 0), (520, 0), (1180, 1700), (420, 1700)], hexc('#c98a7a'), smooth=False)          # facho de luz
    c.poly([(0, 1600), (WW, 1600), (WW, WH), (0, WH)], hexc('#3a2f5a'), smooth=False)               # chão
    return c.finish(1.0)

def mesa():
    c = Canvas(1300, 420, seed=1311)
    top = [(20, 120), (1280, 120), (1240, 200), (60, 200)]
    c.poly(top, hexc('#7a4a30'), smooth=False); c.ink(top + [top[0]], 3.4)
    c.poly([(60, 200), (1240, 200), (1240, 260), (60, 260)], hexc('#5c3624'), smooth=False); c.ink([(60, 260), (1240, 260)], 3)
    c.dash_row([(70, 160), (1230, 160)], gap=60, length=40, w=1.3, color=FINE, angle_off=0.05)
    for bx in (300, 380):                                                                     # pão
        br = c.ellipse_pts(bx, 112, 56, 30, 12); c.poly(br, GOLD); c.ink(br, 2.6, closed=True)
        c.ink([(bx - 20, 104), (bx + 4, 118)], 1.8, GOLD_D)
    cup = [(640, 120), (624, 40), (700, 40), (684, 120)]                                       # cálice
    c.poly(cup, GOLD_D, smooth=False); c.ink(cup + [cup[0]], 2.6)
    c.poly([(626, 40), (698, 40), (694, 54), (630, 54)], RED_D, smooth=False)
    lamp = c.ellipse_pts(960, 104, 66, 24, 12); c.poly(lamp, hexc('#c98a5a')); c.ink(lamp, 2.6, closed=True)   # lamparina
    fl = [(1016, 96), (1030, 40), (1044, 96)]; c.poly(fl, GOLD); c.ink(fl, 1.8, closed=True)
    return c.finish(1.0)

def ceu_amanhecer(c, horizon):
    for y0, y1, col in ((0, 380, '#f2c9a8'), (380, 700, '#f6d3a8'), (700, horizon, '#fbe2b0')):
        c.d.rectangle([0, y0*K, WW*K, y1*K], fill=hexc(col) + (255,))
    sun = c.ellipse_pts(860, horizon - 10, 120, 120, 20); c.poly(sun, hexc('#fff0c0'))
    c.reseed(1402)
    for (x, y, sc) in ((240, 260, 1.0), (1000, 420, 0.7)):
        cl = [(x + 160*sc*math.cos(a), y + 40*sc*math.sin(a)) for a in np.linspace(0, 2*math.pi, 14, endpoint=False)]
        c.poly(cl, hexc('#f7b9a0')); c.ink(cl, 1.4, FINE, closed=True, alpha=150)

def lago_bg():
    c = Canvas(WW, WH, seed=1401)
    ceu_amanhecer(c, 1060)
    hills = [(0, 1080), (260, 980), (560, 1040), (900, 960), (1300, 1050), (1300, 1100), (0, 1100)]
    c.poly(hills, hexc('#9aa6de')); c.ink(hills[:5], 1.8, FINE, alpha=180)
    water = [(0, 1080), (WW, 1080), (WW, WH), (0, WH)]
    c.poly(water, B, smooth=False); c.ink([(0, 1080), (WW, 1080)], 2.4)
    c.reseed(1403)
    for y in range(1130, WH, 54):
        c.dash_row([(0, y), (WW, y + 6)], gap=90 + (y % 40), length=40, w=2.0, color=hexc('#8a9ae6'), angle_off=0.05)
    for y in range(1100, 1700, 36):                                                            # reflexo do sol
        w_ = 120 - (y - 1100)/8
        c.ink([(860 - w_, y), (860 + w_, y)], 4, hexc('#fbe2b0'), taper=0.4)
    sh = [(1050, 1090), (1300, 1070), (1300, 1160), (980, 1130)]                                # margem ao longe
    c.poly(sh, hexc('#e8c98a'), smooth=False); c.ink(sh + [sh[0]], 1.8)
    return c.finish(1.0)

def praia_bg():
    c = Canvas(WW, WH, seed=1501)
    ceu_amanhecer(c, 1000)
    water = [(0, 1000), (WW, 1000), (WW, 1380), (0, 1420)]
    c.poly(water, B, smooth=False)
    c.reseed(1502)
    for y in range(1040, 1380, 46):
        c.dash_row([(0, y), (WW, y)], gap=90, length=40, w=2.0, color=hexc('#8a9ae6'), angle_off=0.05)
    sand = [(0, 1420), (WW, 1380), (WW, WH), (0, WH)]
    c.poly(sand, hexc('#e8c98a'), smooth=False); c.ink([(0, 1420), (WW, 1380)], 2.6)
    c.ink([(0, 1440), (WW, 1400)], 3.0, PALE, taper=0.1)                                         # espuma
    c.dots(0, 1440, WW, WH, 260, 2.0, GOLD_D, 190)
    c.ticks(0, 1460, WW, WH, 60, 8, 1.2, FINE, angle=0.2, alpha=150)
    for k in range(12):                                                                          # seixos
        x = c.rng.uniform(0, WW); y = c.rng.uniform(1600, WH)
        p = c.ellipse_pts(x, y, c.rng.uniform(18, 34), c.rng.uniform(10, 18), 10, 0.1)
        c.poly(p, PALE_D); c.ink(p, 1.6, closed=True)
    # barco encostado ao longe, à esquerda
    hull = [(40, 1330), (330, 1330), (290, 1380), (80, 1380)]
    c.poly(hull, hexc('#7a4a30'), smooth=False); c.ink(hull + [hull[0]], 2.4)
    c.ink([(180, 1330), (186, 1180)], 4, hexc('#5c3624'))
    return hard_shadow(c.finish(1.0), (1000, 900), (1200, 2311), SHADE, side=-1)

def barco():
    c = Canvas(1100, 520, seed=1601)
    hull = [(20, 250), (1080, 250), (960, 470), (130, 470)]
    c.poly(hull, hexc('#7a4a30'), smooth=False); c.ink(hull + [hull[0]], 4)
    for y in (300, 350, 400, 440):
        c.ink([(40 + (y - 250)*0.5, y), (1060 - (y - 250)*0.55, y)], 1.6, FINE)
    c.poly([(20, 236), (1080, 236), (1080, 262), (20, 262)], hexc('#5c3624'), smooth=False)
    c.ink([(20, 236), (1080, 236)], 3)
    c.ink([(820, 250), (840, 20)], 9, hexc('#5c3624'), taper=0.05)                                # mastro
    net = [(860, 250), (1080, 250), (1100, 480), (990, 470)]
    c.poly(net, PALE_D, smooth=False)
    for k in range(8):
        c.ink([(870 + k*28, 250), (990 + k*14, 470)], 1.2, FINE)
        c.ink([(880, 270 + k*26), (1080, 260 + k*28)], 1.2, FINE)
    return c.finish(1.0)

def discipulo(blink=False, seed=0):
    """discípulo no barco, de costas para o vento: cabeça e ombros simples (figurante)"""
    c = Canvas(320, 360, seed=1700 + seed)
    sh = [(30, 360), (60, 250), (160, 220), (260, 250), (290, 360)]
    c.poly(sh, [PALE_D, B, RED_D][seed % 3]); c.ink(sh, 3, closed=True)
    hd = c.ellipse_pts(160, 140, 78, 86, 14, 0.04); c.poly(hd, SKIN); c.ink(hd, 3.2, closed=True)
    c.poly([(84, 120), (110, 60), (160, 50), (210, 60), (236, 120), (200, 96), (120, 96)], hexc('#3b2219'))
    bd = [(92, 160), (110, 220), (160, 250), (210, 220), (228, 160), (190, 190), (130, 190)]
    c.poly(bd, hexc('#3b2219') if seed % 2 else hexc('#7a6a5a')); c.ink(bd[:5], 2.2)
    for ex in (130, 190):
        if blink: c.ink([(ex - 12, 144), (ex + 12, 144)], 4)
        else:
            c.poly(c.ellipse_pts(ex, 142, 12, 10, 10), PC.LILAC); c.d.ellipse([(ex - 5)*K, (142 - 5)*K, (ex + 5)*K, (142 + 5)*K], fill=INK + (255,))
    nose = [(150, 150), (138, 184), (166, 188)]; c.ink(nose, 2.4)
    return hard_shadow(c.finish(1.0), (200, 0), (260, 360), SHADE, side=-1)

# ---------------------------------------------------------------- fogo animado
def glow_img(r, col=(255, 150, 80), a=150):
    m = Image.new('L', (2*r, 2*r), 0); ImageDraw.Draw(m).ellipse([0, 0, 2*r, 2*r], fill=a)
    m = m.filter(ImageFilter.GaussianBlur(r/3))
    g = Image.new('RGBA', (2*r, 2*r), col + (255,)); g.putalpha(m); return g
GLOW = glow_img(420)

def fire_fx(img, x, y, sc, t, tall=True):
    """chamas que dançam e faíscas que sobem, por cima da fogueira desenhada (x, y = base das brasas)"""
    d = ImageDraw.Draw(img)
    g = GLOW.resize((int(GLOW.width*sc), int(GLOW.height*sc)))
    fl = 0.85 + 0.15*math.sin(t*23) * math.sin(t*7.3)
    g2 = g.copy(); g2.putalpha(g.getchannel('A').point(lambda v: int(v*fl)))
    img.alpha_composite(g2, (int(x - g.width/2), int(y - g.height*0.62)))
    h = (240 if tall else 90)*sc
    for k, (col, wk) in enumerate(((RED, 1.0), (GOLD, 0.7), (PALE, 0.38))):
        pts = []
        n = 7
        for j in range(n + 1):
            u = j/n
            px = x + (u - 0.5)*220*sc*wk
            tip = math.sin(u*math.pi)
            py = y - 10*sc - h*wk*tip*(0.7 + 0.3*math.sin(t*(9 + j*1.7) + j*2.1 + k))
            pts.append((px, py))
        pts = [(x - 120*sc*wk, y)] + pts + [(x + 120*sc*wk, y)]
        d.polygon(pts, fill=col + (255,), outline=INK + (255,) if k == 0 else None, width=max(1, int(3*sc)) if k == 0 else 0)
    for i in range(14):                                                                           # faíscas
        r = random.Random(i); age = (t*0.9 + r.random()) % 1
        px = x + r.uniform(-80, 80)*sc + 30*sc*math.sin(t*3 + i)
        py = y - h*0.6 - age*520*sc
        rr = max(1, int(5*sc*(1 - age)))
        d.ellipse([px - rr, py - rr, px + rr, py + rr], fill=(GOLD if i % 2 else EMBER) + (int(255*(1 - age)),))

def embers_fx(img, x, y, sc, t, live=1.0):
    """brasas que respiram (pulsam) — assinatura das duas fogueiras"""
    d = ImageDraw.Draw(img)
    for i in range(36):
        r = random.Random(500 + i)
        px = x + r.uniform(-120, 120)*sc; py = y + r.uniform(-18, 22)*sc
        p = 0.5 + 0.5*math.sin(t*r.uniform(3, 7) + i)
        rr = (3 + 5*p*live)*sc
        col = (255, int(120 + 100*p*live), int(40 + 40*p))
        d.ellipse([px - rr, py - rr*0.6, px + rr, py + rr*0.6], fill=col + (int(255*live) if live > 0 else 0,))

# ---------------------------------------------------------------- elenco (cache)
def cast():
    p = os.path.join(HERE, 'cast_full.pkl')
    if os.path.exists(p): return pickle.load(open(p, 'rb'))
    A = {}
    hs = {'pedro': 0.92, 'jesus': 0.9, 'empregada': 0.82, 'homem': 0.86, 'outro': 0.9}
    for ex in ('neutral', 'talk', 'shock', 'grief', 'blink'):
        A[('pp', ex)] = night(PC.figure('pedro_patio', 'pedro', ex, hs['pedro'], pose='calmo'))   # mãos baixas
        A[('ppn', ex)] = night(PC.figure('pedro_patio', 'pedro', ex, hs['pedro']))                # mão erguida: só quando nega
    for ex in ('neutral', 'talk', 'joy', 'blink'):
        A[('pc', ex)] = warm(PC.figure('pedro_patio', 'pedro', ex, hs['pedro']))             # na ceia
    for ex in ('neutral', 'joy', 'grief', 'talk', 'blink', 'shock'):
        A[('pr', ex)] = PC.figure('pedro_praia', 'pedro', ex, hs['pedro'])
    for ex in ('stern', 'neutral', 'blink'):
        A[('jp', ex)] = night(PC.figure('jesus_preso', 'jesus', ex, hs['jesus']), 0.3)
    for ex in ('talk', 'neutral', 'blink', 'joy'):
        A[('jc', ex)] = warm(PC.figure('jesus_praia', 'jesus', ex, hs['jesus']))               # na ceia
        A[('jr', ex)] = PC.figure('jesus_praia', 'jesus', ex, hs['jesus'])
    for who in ('empregada', 'homem', 'outro'):
        for ex in ('talk', 'neutral', 'shock', 'blink'):
            A[(who, ex)] = night(PC.figure(who, who, ex, hs[who], pose='calmo'))
    for ex in ('talk', 'neutral'):
        A[('empa', ex)] = night(PC.figure('empregada', 'empregada', ex, hs['empregada']))   # apontando
    A['fog1'] = PC.fogueira(False); A['fog2'] = PC.fogueira(True); A['galo'] = PC.galo()
    A['patio'] = patio_noite(); A['fora'] = fora_noite(); A['ceia'] = ceia_bg(); A['mesa'] = mesa()
    A['lago'] = lago_bg(); A['praia'] = praia_bg(); A['barco'] = barco()
    for k in range(3):
        A[('disc', k)] = discipulo(False, k); A[('discb', k)] = discipulo(True, k)
    A['patio_blur'] = A['patio'].filter(ImageFilter.GaussianBlur(7))
    A['praia_blur'] = A['praia'].filter(ImageFilter.GaussianBlur(7))
    A['ceia_blur'] = A['ceia'].filter(ImageFilter.GaussianBlur(6))
    pickle.dump(A, open(p, 'wb'))
    return A

def speaking(i, t): return any(w['s'] <= t <= w['e'] for w in W[i])
def talking(i, t, base='neutral', talk='talk'):
    return talk if speaking(i, t) and int(t*8) % 2 == 0 else base
def blinky(t, base, every=2.7, off=0.0):
    return 'blink' if (t + off) % every < 0.1 else base

# ---------------------------------------------------------------- quadros
FIRE_X, FIRE_Y = 650, 1990     # fogueira no mundo do pátio

def patio_world(A, t, cast_list, fire=True):
    """cast_list: [(sprite, x, feet, h, flip)] na ordem de profundidade"""
    w = A['patio'].copy()
    put(w, A['fog1'], FIRE_X, FIRE_Y + 40, 300)
    if fire: fire_fx(w, FIRE_X, FIRE_Y - 10, 1.0, t)
    for (sp, x, feet, h, fl) in cast_list:
        put(w, sp, x, feet, h, flip=fl)
    return w

def close(bg, fig, t, x=540, top=230, h=1720, flip=False, rot=0.0, bob=True):
    """close de cabeça e ombros, em coordenadas de quadro, com respiração"""
    img = bg.copy()
    h = h*1.5                      # cabeça e ombros: a cabeça ocupa metade do quadro
    br = 1 + (0.006*math.sin(t*2*math.pi/1.8) if bob else 0)
    put(img, fig, x, top + h*br, h*br, rot=rot, flip=flip)
    return img

def frame(f, A):
    t = f/FPS
    name, s0, s1 = next((sh for sh in SHOTS if sh[1] <= t < sh[2]), SHOTS[-1])
    u = min(1, max(0, (t - s0)/max(1e-3, s1 - s0)))
    flash = False
    if name == 'capa':
        bg = cam(A['patio_blur'], 1.6, FIRE_X, 1700)
        img = close(bg, A[('pp', 'shock')], t, x=560, top=820, h=1700)
        fire_fx(img, 300, 1960, 1.4, t)
    elif name == 'roda':
        # abertura: Pedro se aquece na roda; a empregada entra pela esquerda, para e fica olhando para ele
        k = ease(min(1, (t - s0)/(0.75*(s1 - s0))))
        cl = [(A[('outro', blinky(t, 'neutral', 1.7))], 1060, 1930, 760, True),
              (A[('homem', 'neutral')], 250, 1910, 820, False),
              (A[('pp', blinky(t, 'neutral', 1.1))], 1010, 2250, 1120, False),
              (A[('empregada', 'neutral')], -120 + 400*k, 2230 - 14*abs(math.sin(t*9))*(1 - k), 1050, True)]
        w = patio_world(A, t, cl)
        img = cam(w, 1.0 + 0.04*ease(u), 650, 1600)
    elif name == 'acusa':
        # a empregada estica o braço e aponta para Pedro; a roda inteira vira para ele; Pedro ainda não entendeu
        lift = spring(t - s0, 9, 18)
        cl = [(A[('outro', 'neutral')], 1060, 1930, 760, t < s0 + 0.3),
              (A[('homem', 'neutral')], 250, 1910, 820, t > s0 + 0.3),
              (A[('pp', 'neutral' if t < s(1, 'homem') else 'shock')], 1010, 2250, 1120, False),
              (A[('empa', talking(1, t))], 300, 2230, 1050 + 10*lift, True)]
        w = patio_world(A, t, cl)
        img = cam(w, 1.02 + 0.08*ease(u), 650 + 30*ease(u), 1640)
    elif name == 'dedo':
        # por cima do ombro da empregada: o braço dela entra pela esquerda e o dedo aponta para o rosto de Pedro
        bg = cam(A['patio_blur'], 1.8, 950, 1700)
        img = close(bg, A[('pp', 'neutral' if t < s0 + 0.25 else 'shock')], t, x=700, top=300, h=1650)
        fg = Image.new('RGBA', (FW, FH), (0, 0, 0, 0))
        k = spring(t - s0, 10, 20)
        put(fg, A[('empa', talking(1, t))], -120 + 40*k, 2650, 2300, flip=True)
        img.alpha_composite(fg.filter(ImageFilter.GaussianBlur(2.5)))
    elif name == 'nega1':
        # só agora a mão sobe: "eu nem conheço esse homem!"
        bg = cam(A['patio_blur'], 1.8, 950 + 40*u, 1700)
        ex = talking(2, t, 'shock', 'talk')
        img = close(bg, A[('ppn', ex)], t, x=600 + 60*ease(u), top=300 + 30*ease(u), h=1700)     # recua meio passo
    elif name in ('brasas', 'brasas2'):
        # congela: zoom nas brasas, estalo; tudo escurece em volta
        w = A['patio'].copy(); put(w, A['fog1'], FIRE_X, FIRE_Y + 40, 300)
        embers_fx(w, FIRE_X, FIRE_Y + 8, 1.0, t)
        z = (2.6 + 0.8*ease(u)) if name == 'brasas' else (4.2 + 0.5*ease(u))
        img = cam(w, z, FIRE_X + (0 if name == 'brasas' else 60), FIRE_Y - 20)
        dark = Image.new('RGBA', (FW, FH), (20, 16, 40, 0)); dk = Image.new('L', (FW, FH), 150)
        ImageDraw.Draw(dk).ellipse([90, 520, 990, 1420], fill=0); dk = dk.filter(ImageFilter.GaussianBlur(90))
        dark.putalpha(dk); img.alpha_composite(dark)
        if t > s(3, 'palavra') - 0.1:
            tagcard(img, ['anthrakiá', 'João 18:18 · João 21:9'], t - s(3, 'palavra') + 0.1, y=430)
    elif name == 'duas':
        # as duas fogueiras lado a lado: noite e manhã
        img = Image.new('RGBA', (FW, FH), (0, 0, 0, 255))
        left = cam(A['patio'], 2.4, FIRE_X, FIRE_Y - 300).crop((270, 0, 810, FH))
        rt = A['praia'].copy(); put(rt, A['fog2'], 650, 1900, 300); embers_fx(rt, 650, 1868, 1.0, t)
        right = cam(rt, 2.4, 650, 1600).crop((270, 0, 810, FH))
        lw = A['patio'].copy(); put(lw, A['fog1'], FIRE_X, FIRE_Y + 40, 300); fire_fx(lw, FIRE_X, FIRE_Y - 10, 1.0, t)
        left = cam(lw, 2.4, FIRE_X, FIRE_Y - 300).crop((270, 0, 810, FH))
        k = ease(min(1, (t - s0)/0.3))
        img.paste(left, (int(-540*(1 - k)), 0)); img.paste(right, (int(540 + 540*(1 - k)), 0))
        ImageDraw.Draw(img).line([(540, 0), (540, FH)], fill=INK + (255,), width=10)
        for (x, txt, col) in ((270, 'JOÃO 18:18', NIGHT), (810, 'JOÃO 21:9', GOLD_D)):
            label(img, x, 420, txt, 64, col)
        put(img, A[('pp', 'neutral')], 270, 1920 + 900, 1500)
        put(img, A[('pr', 'neutral')], 810, 1920 + 900, 1500)
    elif name == 'ceia':
        w = A['ceia'].copy()
        bounce = 14*abs(math.sin(t*6)) if speaking(4, t) else 0
        put(w, A[('jc', blinky(t, 'neutral'))], 330, 1830, 1220)
        put(w, A[('pc', talking(4, t, 'joy', 'talk'))], 930, 1840 - bounce, 1240)
        put(w, A['mesa'], 650, 2040, 420)
        img = cam(w, 1.05 + 0.12*ease(u), 640 + 60*ease(u), 1450)
        flash = True
    elif name in ('ceiaJ', 'ceiaJ2'):
        bg = cam(A['ceia_blur'], 1.5, 400, 1300)
        img = close(bg, A[('jc', talking(5, t, 'neutral', 'talk'))], t, x=520, top=260, h=1720)
        flash = True
    elif name == 'ceiaP':
        bg = cam(A['ceia_blur'], 1.5, 950, 1300)
        img = close(bg, A[('pc', 'neutral' if u < 0.5 else 'blink' if u < 0.56 else 'neutral')], t, x=560, top=250, h=1720, flip=True)
        flash = True
    elif name == 'passo':
        k = ease(min(1, (t - s0)/0.5))
        cl = [(A[('outro', 'neutral')], 1040, 1930, 760, True),
              (A[('empregada', 'neutral')], 230, 1980, 860, False),
              (A[('homem', talking(6, t))], 420 + 160*k, 2150 + 40*k, 1120, False),
              (A[('pp', 'shock' if t > s0 + 0.4 else 'neutral')], 960, 2250, 1120, False)]
        w = patio_world(A, t, cl)
        img = cam(w, 1.15 + 0.12*ease(u), 700, 1600)
    elif name == 'nega2':
        bg = cam(A['patio_blur'], 1.8, 820, 1650)
        img = close(bg, A[('ppn', talking(7, t, 'neutral', 'talk'))], t, x=520, top=280, h=1700, flip=True)
    elif name == 'hora':
        # uma hora depois: a lua andou; o outro se aproxima
        k = ease(u)
        cl = [(A[('empregada', blinky(t, 'neutral'))], 230, 1980, 860, False),
              (A[('homem', 'neutral')], 380, 2020, 900, False),
              (A[('outro', 'neutral')], 1150 - 230*k, 2160, 1040, True),
              (A[('pp', 'neutral')], 760, 2250, 1120, False)]
        w = patio_world(A, t, cl)
        img = cam(w, 1.0 + 0.05*u, 650 + 80*u, 1500)
    elif name == 'galileu':
        bg = cam(A['patio_blur'], 1.7, 900, 1650)
        img = bg.copy()
        put(img, A[('empregada', 'neutral')], 150, 1500, 700)                                      # testemunhas ao fundo
        put(img, A[('homem', blinky(t, 'neutral', 1.9))], 930, 1480, 740)
        img = img.filter(ImageFilter.GaussianBlur(2.2)).convert('RGBA')
        lift = 3*ease(min(1, (t - s0)/0.4))                                                        # ergue o queixo
        img = close(img, A[('outro', talking(9, t))], t, x=560, top=300, h=1640, flip=True, rot=lift)
    elif name == 'nega3':
        bg = cam(A['patio_blur'], 1.9, 650, 1800)
        z = 1 + 0.08*ease(u)
        img = close(bg, A[('ppn', talking(10, t, 'shock', 'talk'))], t, x=540, top=240, h=1760)
        img = cam(img, z, 540, 760)
        fire_fx(img, 120, 1980, 1.2, t)
    elif name == 'galo':
        # o galo no alto do muro, contra a lua; o pátio em silêncio
        c = Canvas(FW, FH, seed=1801)
        c.d.rectangle([0, 0, FW*K, FH*K], fill=hexc('#1b2350') + (255,))
        halo = c.ellipse_pts(600, 760, 420, 420, 24); c.poly(halo, hexc('#2c3a7a'))
        moon = c.ellipse_pts(600, 760, 300, 300, 22); c.poly(moon, PALE); c.ink(moon, 3, closed=True)
        c.reseed(1802); c.dots(0, 0, FW, 1200, 50, 2.4, PALE, 220)
        wall = [(0, 1250), (FW, 1230), (FW, FH), (0, FH)]; c.poly(wall, hexc('#7a5a8a'), smooth=False); c.ink(wall[:2], 3.4)
        c.ticks(0, 1280, FW, FH, 26, 30, 1.4, FINE, angle=0.04)
        img = c.finish(1.0)
        crow = T[11] - 1.75                                                                         # o canto
        k = spring(t - crow, 8, 16) if t > crow else 0
        sc = 1.0 + 0.06*k
        put(img, A['galo'], 560, 1290, 900*sc)
        img = cam(img, 1.0 + 0.14*ease(u) + 0.05*k, 560, 980)
    elif name == 'olhar':
        # do outro lado do pátio, Jesus de mãos amarradas, entre guardas, vira o rosto e olha
        if u < 0.35:
            w = A['patio'].copy()
            put(w, A[('homem', 'neutral')], 1220, 1560, 620, flip=True)
            put(w, A[('jp', 'neutral' if u < 0.18 else 'stern')], 1010, 1560, 640)
            put(w, A['fog1'], FIRE_X, FIRE_Y + 40, 300); fire_fx(w, FIRE_X, FIRE_Y - 10, 1.0, t)
            put(w, A[('pp', 'grief')], 470, 2280, 1100, flip=True)
            img = cam(w, 1.25 + 0.3*ease(u/0.35), 820, 1500)
        else:
            bg = cam(A['patio_blur'], 2.2, 1010, 1300)
            k = spring(t - (s0 + 0.35*(s1 - s0)), 9, 18)
            img = close(bg, A[('jp', 'stern')], t, x=540, top=250 - 20*k, h=1760 + 60*k)
    elif name == 'saiu':
        w = A['patio'].copy()
        put(w, A['fog1'], FIRE_X, FIRE_Y + 40, 300); fire_fx(w, FIRE_X, FIRE_Y - 10, 1.0, t)
        x = 760 - 520*ease(u); bob = 12*abs(math.sin(t*8))
        put(w, A[('pp', 'grief')], x, 2000 - 200*ease(u) - bob, 1050 - 380*ease(u), flip=True)
        img = cam(w, 1.1, 520 - 120*u, 1550)
    elif name == 'choro':
        w = A['fora'].copy()
        sob = 6*math.sin(t*14)                                                                       # soluço
        put(w, A[('pp', 'grief')], 680, 2150 + sob, 1300, rot=4)
        img = cam(w, 1.2 + 0.12*ease(u), 680, 1500)
    elif name == 'lago':
        w = A['lago'].copy()
        bob = 8*math.sin(t*2.4)
        put(w, A['barco'], 560, 1700 + bob, 520)
        for k_, x in enumerate((340, 520)):
            put(w, A[('disc', k_)], x, 1470 + bob, 300)
        put(w, A[('pr', 'shock' if t > s(13, 'Jesus') else 'neutral')], 720, 1480 + bob, 520)
        put(w, A[('jr', 'neutral')], 1160, 1100, 150)                                                # Jesus pequeno na margem
        img = cam(w, 1.05 + 0.08*ease(u), 640, 1350)
    elif name == 'vestiu':
        w = A['lago'].copy(); bob = 8*math.sin(t*2.4)
        put(w, A['barco'], 560, 2100 + bob, 820)
        put(w, A[('pr', 'joy')], 640, 1900 + bob, 1250)
        img = cam(w, 1.3, 640, 1450)
    elif name == 'pulo':
        w = A['lago'].copy(); bob = 8*math.sin(t*2.4)
        put(w, A['barco'], 520, 1760 + bob, 560)
        land = 0.45
        if u < land:                                                                                  # arco do pulo
            k = u/land
            x = 760 + 330*k; y = 1470 - 380*math.sin(k*math.pi) + 260*k
            put(w, A[('pr', 'joy')], x, y, 560, rot=-70*k)
        else:
            k = (u - land)/(1 - land)
            d = ImageDraw.Draw(w)
            for r_ in range(3):                                                                       # anéis na água
                rr = 60 + (k*400 + r_*90)
                d.ellipse([1090 - rr, 1740 - rr*0.22, 1090 + rr, 1740 + rr*0.22], outline=PALE + (int(255*(1 - k)),), width=6)
            top = A[('pr', 'joy')]; top = top.crop((0, 0, top.width, int(top.height*0.42)))
            put(w, top, 1090, 1750 - 20*math.sin(k*6), 300)
            for i in range(18):                                                                       # gotas
                r = random.Random(i); a = r.uniform(-2.6, -0.5); sp = r.uniform(200, 420)
                tt = k*1.2
                px = 1090 + math.cos(a)*sp*tt; py = 1740 + math.sin(a)*sp*tt + 600*tt*tt
                if py < 1760: d.ellipse([px - 10, py - 14, px + 10, py + 14], fill=PALE + (255,), outline=INK + (255,), width=3)
        blink_ = (t - s0) % 0.8 < 0.12
        for k_, x in enumerate((300, 470)):                                                           # os outros piscam
            put(w, A[('discb' if blink_ else 'disc', k_)], x, 1530 + bob, 320)
        img = cam(w, 1.1, 760, 1450)
    elif name in ('praia', 'jesusfogo'):
        w = A['praia'].copy()
        put(w, A['fog2'], 760, 1980, 330); embers_fx(w, 760, 1945, 1.1, t)
        drip = ImageDraw.Draw(w)
        if name == 'praia':
            put(w, A[('pr', blinky(t, 'neutral', 1.3))], 360, 2240, 1150)
            for i in range(10):                                                                       # pingando
                r = random.Random(40 + i); age = (t*1.4 + r.random()) % 1
                px = 300 + r.uniform(-120, 160); py = 1600 + r.uniform(0, 300) + age*300
                drip.ellipse([px - 6, py - 9, px + 6, py + 9], fill=hexc('#bcd3ef') + (255,), outline=INK + (255,), width=2)
            img = cam(w, 1.05 + 0.25*ease(u), 640 + 120*u, 1750)
        else:
            put(w, A[('jr', blinky(t, 'neutral'))], 1060, 2120, 1180)
            put(w, A[('pr', 'shock')], 320, 2260, 1150)
            k = spring(t - s0, 9, 18)
            img = cam(w, 1.15 + 0.12*k, 860, 1650)
    elif name == 'pergunta':
        bg = cam(A['praia_blur'], 1.8, 900, 1500)
        img = close(bg, A[('jr', talking(15, t, 'neutral', 'talk'))], t, x=540, top=260, h=1720)
        embers_fx(img, 860, 1890, 1.6, t)
    elif name == 'lista':
        img = lista_card(t, A)
    elif name in ('triste', 'amo'):
        bg = cam(A['praia_blur'], 1.8, 380, 1550)
        if name == 'triste':
            ex = blinky(t, 'grief', 1.5)
            z = 1 + 0.05*ease(u)
        else:
            ex = 'talk' if speaking(18, t) and int(t*8) % 2 == 0 else 'grief'
            z = 1.06 + 0.06*ease(u)
        img = close(bg, A[('pr', ex)], t, x=540, top=250, h=1760)
        img = cam(img, z, 540, 800)
    elif name == 'fogueira':
        w = A['praia'].copy(); put(w, A['fog2'], 760, 1980, 330)
        live = 1 - ease(max(0, (u - 0.6)/0.4))                                                        # o estalo para
        embers_fx(w, 760, 1945, 1.1, t, live=max(0.25, live))
        img = cam(w, 2.6 + 0.6*ease(u), 760, 1880)
    elif name == 'olhou':
        bg = cam(A['praia_blur'], 1.8, 900, 1500)
        img = close(bg, A[('jr', blinky(t, 'neutral', 2.2))], t, x=540, top=250, h=1760)
        img = cam(img, 1.0 + 0.06*ease(u), 540, 820)
    elif name == 'chamado':
        bg = cam(A['praia_blur'], 1.5, 900, 1500)
        k = spring(t - s0, 8, 16)
        img = close(bg, A[('jr', talking(20, t, 'joy', 'talk'))], t, x=640 - 40*k, top=240, h=1720)
    elif name == 'congela':
        bg = cam(A['praia_blur'], 1.6, 380, 1500)
        img = close(bg, A[('pr', 'neutral')], 0.0, x=540, top=250, h=1760, bob=False)
        img = cam(img, 1.0 + 0.03*u, 540, 900)
    else:
        img = cartela(t - s0, A)
    img = img.convert('RGB')
    if flash:                                                                                         # lembrança: borda creme
        img = flashback(img)
    for (_, a, _b) in SHOTS[1:]:                                                                      # chicote entre planos
        dt = t - a
        if -2/FPS <= dt < 3/FPS and name not in ('congela', 'cartela'):
            amt = int(60*(1 - abs(dt)*FPS/3))
            if amt > 4:
                arr = np.asarray(img).astype(np.float32); st = max(1, amt//6)
                rng_ = range(-amt, amt + 1, st)
                img = Image.fromarray((sum(np.roll(arr, s_, axis=1) for s_ in rng_)/len(rng_)).astype(np.uint8))
    img = finish(img, f if name != 'congela' else int(T[N]*FPS))
    if name == 'capa': img = capa_text(img)
    if name != 'cartela': img = caption(img, t)
    return img

def label(img, x, y, txt, size, col):
    d = ImageDraw.Draw(img)
    d.text((x, y), txt, font=ImageFont.truetype(FONT, size), fill=(255, 255, 255, 255), anchor='mm', stroke_width=8, stroke_fill=INK + (255,))

def tagcard(img, lines, age, y=430):
    k = min(1, age/0.14); sc = 1.5 - 0.5*k
    tag = Image.new('RGBA', (860, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(tag)
    d.rounded_rectangle([6, 6, 854, 254], 22, fill=PALE + (255,), outline=RED + (255,), width=10)
    d.text((430, 92), lines[0], font=ImageFont.truetype(FONT, 92), fill=RED + (255,), anchor='mm')
    d.text((430, 190), lines[1], font=ImageFont.truetype(FONT, 50), fill=INK + (255,), anchor='mm')
    tag = tag.rotate(-4, expand=True, resample=Image.BICUBIC)
    tag = tag.resize((int(tag.width*sc), int(tag.height*sc)), Image.LANCZOS)
    img.alpha_composite(tag, (int(FW/2 - tag.width/2), int(y - tag.height/2)))

def flashback(img):
    """lembrança da ceia: borda creme e tom de papel antigo"""
    a = np.asarray(img).astype(np.float32)
    l = a.mean(axis=2, keepdims=True)
    a = a*0.75 + np.concatenate([l*1.05, l*0.92, l*0.72], axis=2)*0.25
    out = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    d = ImageDraw.Draw(out)
    d.rectangle([0, 0, FW, FH], outline=PALE, width=34)
    d.rectangle([34, 34, FW - 34, FH - 34], outline=INK, width=5)
    return out

NEG = ['"Mulher, eu nem conheço', 'esse homem!"', '"Homem, eu não sou', 'um deles."', '"Homem, eu não sei do que', 'é que você está falando!"']
def lista_card(t, A):
    c = Canvas(FW, FH, seed=1901)
    c.d.rectangle([0, 0, FW*K, FH*K], fill=hexc('#efe6d2') + (255,))
    c.reseed(1902)
    for yy in range(0, FH, 70):
        c.dash_row([(0, yy), (FW, yy + 12)], gap=50, length=18, w=1.4, color=PALE_D, angle_off=1.4)
    img = c.finish(1.0)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([180, 250, 900, 340], 18, fill=YEL + (255,))
    d.text((540, 296), 'AS 3 NEGAÇÕES · LUCAS 22', font=ImageFont.truetype(FONT, 48), fill=INK + (255,), anchor='mm')
    fnt = ImageFont.truetype(FONT, 54)
    strikes = [s(16, 'Três', 0, -0.05), s(16, 'Uma', 0, -0.05), s(16, 'negação', 0, -0.05)]
    for k in range(3):
        y0 = 470 + k*270
        d.text((90, y0), f'{k + 1}.', font=ImageFont.truetype(FONT, 70), fill=RED + (255,), anchor='lm')
        for j in range(2):
            d.text((180, y0 - 34 + j*70), NEG[2*k + j], font=fnt, fill=INK + (255,), anchor='lm')
        if t >= strikes[k]:
            p = min(1, (t - strikes[k])/0.18)
            for j in range(2):
                yl = y0 - 34 + j*70
                pj = min(1, max(0, p*2 - j))
                if pj > 0:
                    d.line([(170, yl + 6), (170 + 800*pj, yl - 4)], fill=RED + (255,), width=12)
    # Jesus e Pedro pequenos, embaixo
    put(img, A[('jr', 'neutral')], 330, 1400 + 760, 900)
    put(img, A[('pr', 'grief')], 760, 1400 + 760, 900)
    return cam(img, 1.0 + 0.04*min(1, (t - T[16])/2), FW/2, FH/2)

def capa_text(img):
    lay = Image.new('RGBA', (FW, FH), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle([FW/2 - 290, 150, FW/2 + 290, 232], 16, fill=YEL + (255,))
    d.text((FW/2, 191), 'LUCAS 22 · JOÃO 21', font=ImageFont.truetype(FONT, 54), fill=INK + (255,), anchor='mm')
    big = ImageFont.truetype(FONT, 150)
    for k, line in enumerate(('NEGOU JESUS', '3 VEZES')):
        size = 150
        while ImageDraw.Draw(Image.new('L', (1, 1))).textbbox((0, 0), line, font=ImageFont.truetype(FONT, size), stroke_width=12)[2] > 1000:
            size -= 6
        d.text((FW/2, 360 + k*165), line, font=ImageFont.truetype(FONT, size), fill=(255, 255, 255, 255), anchor='mm', stroke_width=12, stroke_fill=INK + (255,))
    d.text((FW/2, 640), 'e Jesus o esperou', font=ImageFont.truetype(FONT, 66), fill=YEL + (255,), anchor='mm', stroke_width=7, stroke_fill=INK + (255,))
    d.text((FW/2, 720), 'em outra fogueira', font=ImageFont.truetype(FONT, 66), fill=YEL + (255,), anchor='mm', stroke_width=7, stroke_fill=INK + (255,))
    out = img.convert('RGBA'); out.alpha_composite(lay); return out.convert('RGB')

def cartela(tt, A):
    c = Canvas(FW, FH, seed=990)
    c.d.rectangle([0, 0, FW*K, FH*K], fill=hexc('#efe6d2') + (255,))
    c.reseed(991)
    for yy in range(0, FH, 70):
        c.dash_row([(0, yy), (FW, yy + 12)], gap=50, length=18, w=1.4, color=PALE_D, angle_off=1.4)
    img = c.finish(1.0)
    put(img, A['fog2'], 540, 980, 230)
    put(img, A[('jr', 'joy')], 330, 1000, 760)
    put(img, A[('pr', 'joy')], 760, 1000, 740)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([140, 1040, 940, 1120], 18, fill=YEL + (255,))
    d.text((540, 1081), 'LIÇÃO DO DISCIPULADO', font=ImageFont.truetype(FONT, 50), fill=INK + (255,), anchor='mm')
    for i, line in enumerate(('DEUS ME ACEITA', 'DE VOLTA?')):
        d.text((540, 1210 + i*112), line, font=ImageFont.truetype(FONT, 100), fill=(255, 255, 255, 255), anchor='mm', stroke_width=10, stroke_fill=INK + (255,))
    d.text((540, 1470), 'opaladino.com.br/discipulado', font=ImageFont.truetype(FONT, 50), fill=RED + (255,), anchor='mm')
    d.text((540, 1530), '/deus-me-aceita-de-volta', font=ImageFont.truetype(FONT, 50), fill=RED + (255,), anchor='mm')
    ay = 1640 + 18*math.sin(tt*6)
    d.polygon([(500, ay), (580, ay), (580, ay + 50), (620, ay + 50), (540, ay + 110), (460, ay + 50), (500, ay + 50)], fill=YEL + (255,), outline=INK + (255,))
    small = ImageFont.truetype(FONT8, 26)
    d.text((540, 1830), 'Texto bíblico: NTLH, Sociedade Bíblica do Brasil · Lucas 22:31-62 · João 21:1-19', font=small, fill=FINE + (255,), anchor='mm')
    d.text((540, 1866), 'Desenho feito em código · Vozes sintéticas (ElevenLabs)', font=small, fill=FINE + (255,), anchor='mm')
    return cam(img, 1.0 + 0.03*min(1, tt/4), FW/2, FH/2)

def caption(img, t):
    cur = [c for c in CAPS if c[0] <= t < c[1]]
    if not cur: return img
    s_, e_, txt = cur[-1]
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

# ---------------------------------------------------------------- som
def audio():
    shot = {n: (a, b) for n, a, b in SHOTS}
    crow = T[11] - 1.75
    sfx = [('noite', 0.0, 0.18, shot['nega3'][1]), ('multidao', 1.0, 0.22, 8.5), ('passo', 1.3, 0.35, 1), ('passo', 1.75, 0.3, 1),
           ('susto', s(1, 'estava'), 0.45, 1), ('brasa', shot['brasas'][0], 0.8, 2.5), ('sting', shot['brasas'][0] + 0.05, 0.35, 2),
           ('brasa', shot['duas'][0] + 0.1, 0.5, 2), ('passo', T[6] - 0.05, 0.7, 1), ('passo', T[9] - 0.5, 0.5, 1),
           ('multidao', T[8], 0.2, 6), ('galo', crow, 0.9, 3), ('sting', T[12] + 0.6, 0.35, 2),
           ('porta', s(12, 'saiu', 0, 0) - 0.2, 0.5, 2), ('lago', T[13], 0.35, shot['pulo'][1] - T[13]),
           ('splash', shot['pulo'][0] + 0.45*(shot['pulo'][1] - shot['pulo'][0]) - 0.1, 0.8, 2.5),
           ('lago', T[14], 0.22, END - T[14]), ('brasa', T[14] + 0.1, 0.6, 2.5), ('brasa', s(14, 'brasas', 0, 0), 0.7, 2.5),
           ('risco', s(16, 'Três', 0, 0), 0.5, 0.8), ('risco', s(16, 'Uma', 0, 0), 0.5, 0.8), ('risco', s(16, 'negação', 0, 0), 0.5, 0.8),
           ('brasa', T[19], 0.45, 1.6), ('sting', END + 0.1, 0.45, 2)]
    for (n, a, _b) in SHOTS[1:]:
        if n not in ('congela', 'cartela', 'galo'):
            sfx.append(('whoosh', a - 0.1, 0.2, 1))
    ins, flt, labs = [], [], []
    for i in range(1, N + 1):
        ins += ['-i', f'{HERE}/voz/proc/fala{i}.wav']; ms = int(T[i]*1000)
        flt.append(f'[{i - 1}]adelay={ms}|{ms}[v{i}]'); labs.append(f'[v{i}]')
    ins += ['-i', f'{HERE}/trilha_mix.wav']
    flt.append(f'[{N}]atrim=0:{FINAL:.2f},afade=t=out:st={FINAL - 1.5:.2f}:d=1.5[mu]'); labs.append('[mu]')
    for j, (n, st, vol, dd) in enumerate(sfx):
        ins += ['-i', f'{HERE}/sfx/{n}.mp3']; ms = int(max(0, st)*1000)
        fo = max(0.05, dd - 0.4)
        flt.append(f'[{N + 1 + j}]atrim=0:{dd:.2f},afade=t=out:st={fo:.2f}:d=0.4,volume={vol},adelay={ms}|{ms}[x{j}]'); labs.append(f'[x{j}]')
    fc = ';'.join(flt) + ';' + ''.join(labs) + f'amix=inputs={len(labs)}:normalize=0,atrim=0:{FINAL:.2f}[mix];[mix]loudnorm=I=-14.5:TP=-1.5:LRA=11[out]'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', fc, '-map', '[out]', '-ar', '48000', f'{HERE}/filme_audio.wav'], check=True)

if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'info':
        print('END', END, 'FINAL', FINAL); [print(f'{a:6.2f} {b:6.2f} {n}') for n, a, b in SHOTS]; sys.exit()
    if cmd == 'audio':
        audio(); sys.exit()
    A = cast()
    if cmd == 'still':
        for ts in sys.argv[2:]:
            frame(int(float(ts)*FPS), A).save(f'{HERE}/fs_{ts}.png')
    else:
        lo, hi = int(sys.argv[1]), int(sys.argv[2])
        os.makedirs(f'{HERE}/fframes', exist_ok=True)
        for f in range(lo, min(hi, int(FINAL*FPS))):
            frame(f, A).save(f'{HERE}/fframes/{f:04d}.png', compress_level=1)
