"""Vídeo: "Ela foi buscar água e voltou sem o pote" (João 4), no ESTILO REFERÊNCIA (PADRAO_GRAFICO §0.1).
Desenho em código (samaritana_cast) + vozes ElevenLabs. Uso: python3 filme.py info | still 3.5 10 | audio | <ini> <fim>"""
import json, math, os, random, subprocess, sys, pickle, unicodedata
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
TOON = os.path.join(HERE, '../toon')
sys.path.insert(0, TOON)
import samaritana_cast as SC
from kit import Canvas, hexc, K

FW, FH, FPS = 1080, 1920, 30
WW, WH = 1300, 2311
FONT = SC.FONT; FONT8 = SC.FONT8
BLK = SC.BLK
CAP = (240, 192, 44)

def dur(p):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout)
def spring(t, k=9.0, w=18.0): return 0.0 if t <= 0 else 1 - math.exp(-k*t)*math.cos(w*t)
def ease(x): x = min(max(x, 0), 1); return x*x*(3 - 2*x)

_rs = {}
def sized(fig, key, h):
    """cache de figuras já redimensionadas (economiza tempo de render)"""
    h = int(round(h/4))*4
    k = (key, h)
    if k not in _rs:
        s = h/fig.height
        _rs[k] = fig.resize((max(1, int(fig.width*s)), h), Image.LANCZOS)
        if len(_rs) > 160: _rs.pop(next(iter(_rs)))
    return _rs[k]

def put(img, A, key, cx, feet, h, flip=False, blur=0):
    im = sized(A[key], key, h)
    if flip: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    if blur: im = im.filter(ImageFilter.GaussianBlur(blur))
    img.alpha_composite(im, (int(cx - im.width/2), int(feet - im.height)))

def put_im(img, im, cx, feet, h):
    s = h/im.height; im = im.resize((max(1, int(im.width*s)), max(1, int(h))), Image.LANCZOS)
    img.alpha_composite(im, (int(cx - im.width/2), int(feet - im.height)))

def cam(img, z, cx, cy):
    hw, hh = FW/2/z, FH/2/z
    if img.width >= 2*hw: cx = min(max(cx, hw), img.width - hw)
    if img.height >= 2*hh: cy = min(max(cy, hh), img.height - hh)
    a = 1/z
    return img.transform((FW, FH), Image.AFFINE, (a, 0, cx - FW/2*a, 0, a, cy - FH/2*a), resample=Image.BICUBIC).convert('RGBA')

# ---------------------------------------------------------------- tempos reais das falas
FALAS = {f['id']: f for f in json.load(open(f'{HERE}/falas.json', encoding='utf-8'))}
N = len(FALAS)
GAP = {1: .3, 2: .55, 3: .4, 4: .05, 5: 2.9, 6: .5, 7: .25, 8: .4, 9: .4, 10: .2, 11: .4, 12: .4, 13: .35, 14: 3.2,
       15: .4, 16: .45, 17: .5, 18: 1.6}
def words(i, t0):
    j = json.load(open(f'{HERE}/voz/stt/fala{i}.json'))
    return [dict(w=w['text'], s=t0 + w['start'], e=t0 + w['end']) for w in j['words'] if w['type'] == 'word']
T, D, W = {}, {}, {}
t = 2.6                      # capa (1 s) + chegada da mulher ao poço
for i in range(1, N + 1):
    T[i] = t; D[i] = dur(f'{HERE}/voz/proc/fala{i}.wav'); W[i] = words(i, t)
    t += D[i] + GAP[i]
END = round(t, 2)
FINAL = round(END + 3.6, 2)
def _n(x):
    x = unicodedata.normalize('NFKD', x.lower()); return ''.join(ch for ch in x if ch.isalnum())
def at(i, txt, k=0): return [w for w in W[i] if _n(w['w']) == _n(txt)][k]
def s(i, txt, k=0, off=-0.06): return at(i, txt, k)['s'] + off
def e(i): return W[i][-1]['e']

SHOTS = [
    ('capa', 0, 1.0), ('chega', 1.0, T[1]), ('pede', T[1], T[2]),
    ('desconfia', T[2], s(2, 'Então')), ('ouve', s(2, 'Então'), T[3]),
    ('cima', T[3], T[4]), ('dois', T[4], T[5]), ('jesus_agua', T[5], e(5) + 0.25),
    ('pedra', e(5) + 0.25, T[6]), ('balde', T[6], T[7]),
    ('marido', T[7], T[8]), ('naotenho', T[8], T[9]),
    ('pedras', T[9], s(9, 'agora')), ('vergonha', s(9, 'agora'), T[10]),
    ('profeta', T[10], T[11]), ('monte', T[11], T[12]),
    ('levanta', T[12], s(12, 'adoram')), ('levanta2', s(12, 'adoram'), T[13]),
    ('sabe', T[13], T[14]), ('sou', T[14], e(14) + 0.35), ('reacao', e(14) + 0.35, e(14) + 1.2),
    ('discipulos', e(14) + 1.2, T[15]),
    ('pote', T[15], T[16]), ('cidade', T[16], s(16, 'Será')), ('cidade2', s(16, 'Será'), T[17]), ('trilha', T[17], T[18]),
    ('final', T[18], END), ('cartela', END, FINAL + 1),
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
        txt = ' '.join(w['w'] for w in ch)
        for c_ in '"“”': txt = txt.replace(c_, '')
        txt = txt[0].upper() + txt[1:]
        res.append((ch[0]['s'], ch[-1]['e'] + 0.22, txt))
    return res
CAPS = caps()

# ---------------------------------------------------------------- cenários pintados
def poco_world():
    bg = SC.cenario_poco(WW, WH)
    return bg

def topo_poco():
    """vista de cima do poço: aro de pedra, escuro fundo, a água brilhando lá embaixo"""
    c = Canvas(FW, FH, seed=900)
    c.d.rectangle([0, 0, FW*K, FH*K], fill=hexc('#dcb88a') + (255,))
    c.reseed(901); c.dots(0, 0, FW, FH, 500, 2.4, hexc('#a47c56'), 200)
    cx, cy = FW/2, FH/2 - 60
    ring = c.ellipse_pts(cx, cy, 470, 470, 40); c.poly(ring, SC.STONE, jitter=0.3)
    for k in range(28):                                       # pedras do aro
        a = 2*math.pi*k/28
        SC.line(c, [(cx + 330*math.cos(a), cy + 330*math.sin(a)), (cx + 470*math.cos(a), cy + 470*math.sin(a))], 1.4)
    SC.line(c, ring, 2.6, closed=True)
    inner = c.ellipse_pts(cx, cy, 330, 330, 36); c.poly(inner, hexc('#120d10'), jitter=0); SC.line(c, inner, 2.4, closed=True)
    for r, col in ((250, '#1a1418'), (170, '#221b22'), (100, '#2c2a40')):
        c.poly(c.ellipse_pts(cx, cy, r, r, 30), hexc(col), jitter=0)
    wt = c.ellipse_pts(cx, cy, 60, 60, 20); c.poly(wt, hexc('#5b7fb8'), jitter=0)
    c.poly(c.ellipse_pts(cx - 14, cy - 16, 20, 12, 12), hexc('#cfe0f6'), jitter=0)     # o sol refletido lá no fundo
    im = c.finish(1.0)
    return im

def borda_poco():
    """close da borda do poço, de lado: onde ficam as pedrinhas"""
    c = Canvas(FW, FH, seed=910)
    y = np.linspace(0, 1, FH)[:, None, None]
    sky = np.array([150, 180, 220], np.float32)*(1 - y) + np.array([246, 220, 180], np.float32)*y
    base = Image.fromarray(np.broadcast_to(sky, (FH, FW, 3)).astype(np.uint8)).convert('RGBA').filter(ImageFilter.GaussianBlur(4))
    c.im.alpha_composite(base.resize((FW*K, FH*K)))
    top = [(-20, 980), (FW + 20, 940), (FW + 20, 1060), (-20, 1100)]
    c.poly(top, SC.STONE, smooth=False, jitter=0.3); SC.line(c, top[:2], 2.6, n=1)
    wall = [(-20, 1100), (FW + 20, 1060), (FW + 20, FH + 20), (-20, FH + 20)]
    c.poly(wall, SC.STONE_D, smooth=False, jitter=0.3); SC.line(c, wall[:2], 2.6, n=1)
    c.reseed(911)
    for row in range(6):
        yy = 1160 + row*130
        x = -60 + (row % 2)*90
        while x < FW:
            w = c.rng.uniform(160, 240)
            SC.line(c, [(x, yy), (x + w - 14, yy - 4)], 1.4, n=1); SC.line(c, [(x + w - 10, yy - 4), (x + w - 10, yy + 120)], 1.2, n=1)
            x += w
    c.ticks(0, 990, FW, 1080, 40, 10, 1.2, BLK, angle=0.05)
    return c.finish(1.0)

def pedrinha(seed):
    c = Canvas(120, 90, seed=seed)
    p = c.ellipse_pts(60, 48, 46, 30, 12, 0.12); c.poly(p, hexc('#9a8a7a'), jitter=0.3)
    c.poly(c.ellipse_pts(48, 38, 18, 8, 8), hexc('#c8baa8'), jitter=0); SC.line(c, p, 2.0, closed=True)
    return c.finish(1.0)

def cidade_bg():
    """a praça de Sicar à tarde: casas de pedra e barro, portas e janelas, luz quente baixa"""
    W_, H_ = WW, WH
    y = np.linspace(0, 1, H_)[:, None, None]
    sky = np.array([240, 150, 110], np.float32)*(1 - y) + np.array([250, 214, 160], np.float32)*y
    im = Image.fromarray(np.broadcast_to(sky, (H_, W_, 3)).astype(np.uint8)).convert('RGBA')
    c = Canvas(W_, H_, seed=920)
    rng = random.Random(3)
    x = -40
    k = 0
    while x < W_:
        w = rng.uniform(260, 360); top = rng.uniform(700, 980)
        fr = [(x, top), (x + w, top), (x + w, 1760), (x, 1760)]
        c.poly(fr, hexc(['#d9a878', '#c99a74', '#e0b48a'][k % 3]), smooth=False, jitter=0.4)
        c.poly([(x + w*0.6, top), (x + w, top), (x + w, 1760), (x + w*0.75, 1760)], hexc('#b48a86'), smooth=False, jitter=0.2)  # sombra azulada
        SC.line(c, fr + [fr[0]], 2.2, n=1)
        c.poly([(x - 10, top - 20), (x + w + 10, top - 20), (x + w + 10, top + 6), (x - 10, top + 6)], hexc('#a87a58'), smooth=False)
        dx = x + w*0.3; door = [(dx, 1760), (dx, 1500), (dx + 50, 1460), (dx + 100, 1500), (dx + 100, 1760)]
        c.poly(door, hexc('#2e1c18'), smooth=False); SC.line(c, door, 1.8, n=1)
        wx = x + w*0.62
        win = [(wx, top + 140), (wx + 70, top + 140), (wx + 70, top + 230), (wx, top + 230)]
        c.poly(win, hexc('#2e1c18'), smooth=False); SC.line(c, win + [win[0]], 1.6, n=1)
        c.ticks(x + 10, top + 30, x + w - 10, 1740, 12, 16, 1.0, BLK, angle=0.05)
        x += w; k += 1
    c.poly([(0, 1760), (W_, 1760), (W_, H_), (0, H_)], hexc('#d4b088'), smooth=False)
    c.dots(0, 1780, W_, H_, 300, 2.2, hexc('#a47c56'), 200)
    im.alpha_composite(c.finish(1.0))
    return im

def gente(n, seed, h=520, warm=True):
    """multidão em silhueta com contorno quente (como a roda de gente da referência)"""
    out = []
    rng = random.Random(seed)
    for k in range(n):
        c = Canvas(260, 700, seed=seed + k)
        ph = h*rng.uniform(0.85, 1.1)
        cx, py = 130, 690
        body = [(cx - 90, py), (cx - 72, py - ph*0.55), (cx - 44, py - ph*0.74), (cx + 44, py - ph*0.74), (cx + 72, py - ph*0.55), (cx + 90, py)]
        c.poly(body, hexc('#3a2a3e'), smooth=False, jitter=0.4)
        c.poly(c.ellipse_pts(cx, py - ph*0.84, 44, 52, 14), hexc('#3a2a3e'), jitter=0.2)
        if rng.random() < 0.5:     # véu
            c.poly([(cx - 52, py - ph*0.80), (cx, py - ph*0.96), (cx + 52, py - ph*0.80), (cx + 70, py - ph*0.55), (cx - 70, py - ph*0.55)], hexc('#2c3a6a'), jitter=0.3)
        c.ink(body[:3], 5, hexc('#ffb46a') if warm else hexc('#8aa0d0'), taper=0.2)
        out.append(c.finish(1.0))
    return out

def trilha_bg():
    bg = SC.cenario_poco(WW, WH)
    a = np.asarray(bg.convert('RGB')).astype(np.float32)
    a = a*np.array([1.05, 0.88, 0.78], np.float32)                       # fim de tarde
    bg = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA')
    d = ImageDraw.Draw(bg, 'RGBA')
    d.polygon([(560, 1180), (720, 1180), (1100, WH), (180, WH)], fill=(232, 204, 160, 255))           # a trilha
    d.line([(560, 1180), (180, WH)], fill=BLK + (140,), width=3); d.line([(720, 1180), (1100, WH)], fill=BLK + (140,), width=3)
    return bg

# ---------------------------------------------------------------- elenco (cache)
def cast():
    p = os.path.join(HERE, 'cast_full.pkl')
    if os.path.exists(p): return pickle.load(open(p, 'rb'))
    A = {}
    for ex in ('neutral', 'talk', 'blink', 'joy', 'firm'):
        A[('j_sit', ex)] = SC.figure('jesus', ex, 'sit')
        A[('j_off', ex)] = SC.figure('jesus', ex, 'sit_offer')
        A[('j_de_pe', ex)] = SC.figure('jesus', ex, 'down')
    for ex in ('neutral', 'talk', 'smirk', 'shock', 'grief', 'joy', 'blink'):
        A[('m_ombro', ex)] = SC.figure('mulher', ex, 'pote_ombro')
        A[('m_peito', ex)] = SC.figure('mulher', ex, 'pote_peito')
        A[('m_mao', ex)] = SC.figure('mulher', ex, 'down')
    for ex in ('talk', 'neutral'):
        A[('m_aponta', ex)] = SC.figure('mulher', ex, 'apontar')
    for ex in ('joy', 'talk'):
        A[('m_abre', ex)] = SC.figure('mulher', ex, 'bracos_abertos', 'tarde')
        A[('m_corre', ex)] = SC.figure('mulher', ex, 'corre')
    A[('d1', 'shock')] = SC.figure('disc1', 'shock', 'pao'); A[('d2', 'shock')] = SC.figure('disc2', 'shock', 'down')
    A[('d1', 'blink')] = SC.figure('disc1', 'blink', 'pao'); A[('d2', 'blink')] = SC.figure('disc2', 'blink', 'down')
    A['pote'] = SC.pote(1.0); A['pote_deitado'] = SC.pote(1.0, 0)
    A['poco'] = SC.poco(1.0)
    A['mundo'] = poco_world(); A['mundo_blur'] = A['mundo'].filter(ImageFilter.GaussianBlur(9))
    A['topo'] = topo_poco(); A['borda'] = borda_poco()
    A['pedras'] = [pedrinha(930 + k) for k in range(7)]
    A['cidade'] = cidade_bg(); A['cidade_blur'] = A['cidade'].filter(ImageFilter.GaussianBlur(6))
    A['trilha'] = trilha_bg()
    A['gente'] = gente(8, 950); A['gente_tarde'] = gente(10, 970, 420)
    pickle.dump(A, open(p, 'wb'))
    return A

def speaking(i, t): return any(w['s'] <= t <= w['e'] for w in W[i])
def talking(i, t, base='neutral', talk='talk'): return talk if speaking(i, t) and int(t*8) % 2 == 0 else base
def blinky(t, base, every=2.6, off=0.0): return 'blink' if (t + off) % every < 0.1 else base

# posições no mundo do poço (o mesmo mundo para planos abertos e closes)
POCO_X, POCO_Y = 640, 1720          # centro da borda da frente do poço
J_X, M_X, FEET = 330, 1010, 1900

def mundo(A, t, jkey, mkey, mx=M_X, mfeet=FEET + 40, jshow=True, mshow=True, mflip=True):
    w = A['mundo'].copy()
    d = ImageDraw.Draw(w, 'RGBA')
    for x, r in ((J_X, 150), (mx, 120)):          # sombra curta de meio-dia
        d.ellipse([x - r, FEET - 18, x + r, FEET + 22], fill=(120, 84, 70, 100))
    if jshow: put(w, A, jkey, J_X, FEET, 1050)
    pw = A['poco']; put_im(w, pw, POCO_X, POCO_Y + 160, 420)
    if mshow: put(w, A, mkey, mx, mfeet, 1120, flip=mflip)
    return w

def close(bg, A, key, t, x=540, top=200, h=4300, flip=False, bob=True):
    """close de cabeça e ombros (corpo de quadrinho: a figura é grande e sai pela base do quadro)"""
    img = bg.copy()
    h = h*0.8; top = top + 90             # cabeça inteira no quadro, com ar em cima
    dy = 6*math.sin(t*2*math.pi/1.9) if bob else 0
    put(img, A, key, x, top + h + dy, h, flip=flip)
    return img

def sun_glow(img, x, y, r=520, a=150):
    g = Image.new('L', img.size, 0); ImageDraw.Draw(g).ellipse([x - r, y - r, x + r, y + r], fill=a)
    g = g.filter(ImageFilter.GaussianBlur(r/3))
    lay = Image.new('RGBA', img.size, (255, 244, 214, 255)); lay.putalpha(g)
    img.alpha_composite(lay)

def dust(img, t, n=40, col=(255, 236, 200)):
    d = ImageDraw.Draw(img, 'RGBA')
    for k in range(n):
        r = random.Random(k); x = (r.uniform(0, FW) + t*r.uniform(10, 30)) % FW; y = (r.uniform(0, FH) - t*r.uniform(8, 20)) % FH
        rr = r.uniform(1.5, 3.5); d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=col + (int(r.uniform(90, 180)),))

def frame(f, A):
    t = f/FPS
    name, s0, s1 = next((sh for sh in SHOTS if sh[1] <= t < sh[2]), SHOTS[-1])
    u = min(1, max(0, (t - s0)/max(1e-3, s1 - s0)))
    if name == 'capa':
        bg = cam(A['mundo_blur'], 1.5, 900, 900)
        sun_glow(bg, 760, 380, 480, 170)
        img = close(bg, A, ('m_ombro', 'neutral'), t, x=520, top=700, h=4300)
    elif name == 'chega':
        k = ease(min(1, (t - s0)/(0.8*(s1 - s0))))
        w = mundo(A, t, ('j_sit', blinky(t, 'neutral')), ('m_ombro', 'neutral'), mx=1400 - 390*k, mfeet=FEET + 40 - 14*abs(math.sin(t*9))*(1 - k))
        img = cam(w, 1.02 + 0.06*ease(u), 660, 1400)
    elif name == 'pede':
        w = mundo(A, t, ('j_off', talking(1, t)), ('m_ombro', 'neutral'))
        img = cam(w, 1.75 + 0.12*ease(u), J_X + 120, 1270)
    elif name == 'desconfia':
        bg = cam(A['mundo_blur'], 1.6, 1000, 1200)
        ex = talking(2, t, 'smirk', 'talk')
        k = ease(min(1, (t - s0)/0.5))
        img = close(bg, A, ('m_peito', ex), t, x=560 + 40*k, top=230 + 30*k, h=4200, flip=True)   # recua com o pote
    elif name == 'ouve':
        bg = cam(A['mundo_blur'], 1.7, 500, 1300)
        img = close(bg, A, ('j_sit', blinky(t, 'neutral', 1.2)), t, x=540, top=240, h=4300)
        img = cam(img, 1.0 + 0.04*ease(u), 540, 900)
    elif name == 'dois':
        w = mundo(A, t, ('j_sit', blinky(t, 'neutral')), ('m_peito', blinky(t, 'smirk', 1.7)))
        img = cam(w, 1.2 + 0.1*ease(u), 660 + 40*u, 1380)
    elif name == 'cima':
        img = cam(A['topo'], 1.0 + 0.35*ease(u), FW/2, FH/2 - 60)
        img = img.rotate(8*u, resample=Image.BICUBIC, center=(FW/2, FH/2 - 60))
        img = img.convert('RGBA')
        if t > s(3, 'revelou') - 0.1:
            tagcard(img, ['João 4:26', '"Pois eu, que estou falando com você,', 'sou o Messias."'], t - s(3, 'revelou') + 0.1, y=360)
    elif name == 'jesus_agua':
        bg = cam(A['mundo_blur'], 1.7, 500, 1300)
        ex = talking(5, t, 'neutral') if t >= T[5] else blinky(t, 'neutral')
        img = close(bg, A, ('j_sit', ex), t, x=540, top=240, h=4300)
        img = cam(img, 1.0 + 0.05*ease(u), 540, 900)
    elif name == 'pedra':
        # ela solta uma pedrinha no poço: cai, cai... e só lá embaixo o eco
        img = cam(A['topo'], 1.35 + 0.5*ease(u), FW/2, FH/2 - 60)
        hc = Canvas(500, 400, seed=940); SC.hand(hc, 250, 40, math.pi/2, 1.4, 'open'); hand = hc.finish(1.0)
        img.alpha_composite(hand, (int(FW/2 - 250 - 40), int(140 - 40*ease(u))))
        k = min(1, max(0, (t - s0 - 0.25)/1.4))
        if k < 1:
            sc = 1 - 0.85*k
            p = A['pedras'][0].resize((max(4, int(120*sc*1.4)), max(3, int(90*sc*1.4))), Image.LANCZOS)
            img.alpha_composite(p, (int(FW/2 - 30*k - p.width/2), int(420 + (FH/2 - 60 - 420)*k - p.height/2)))
        else:
            d = ImageDraw.Draw(img, 'RGBA'); kk = min(1, (t - s0 - 1.65)/0.8)
            for r_ in range(3):                                                         # ondinha lá embaixo
                rr = 8 + kk*60 + r_*16
                d.ellipse([FW/2 - rr, FH/2 - 60 - rr*0.6, FW/2 + rr, FH/2 - 60 + rr*0.6], outline=(207, 224, 246, int(255*(1 - kk))), width=3)
    elif name == 'balde':
        bg = cam(A['mundo_blur'], 1.6, 1000, 1200)
        img = close(bg, A, ('m_mao', talking(6, t, 'smirk', 'talk')), t, x=520, top=230, h=4200, flip=True)
    elif name == 'marido':
        bg = cam(A['mundo_blur'], 1.7, 500, 1300)
        k = spring(t - s0, 9, 18)
        img = close(bg, A, ('j_sit', talking(7, t, 'firm', 'talk')), t, x=540, top=230 - 20*k, h=4300 + 120*k)
    elif name == 'naotenho':
        bg = cam(A['mundo_blur'], 1.6, 1000, 1200)
        ex = 'shock' if t < s0 + 0.35 else talking(8, t, 'shock', 'talk')
        img = close(bg, A, ('m_mao', ex), t, x=540, top=230, h=4200, flip=True)
    elif name == 'pedras':
        img = cam(A['borda'], 1.0 + 0.06*ease(u), FW/2, FH/2)
        cnt = 0
        marks = [s(9, 'cinco', 0, -0.2) + k*0.18 for k in range(5)]
        for k, m in enumerate(marks):
            if t >= m:
                cnt += 1
                drop = 1 - spring(t - m, 12, 22)
                img.alpha_composite(A['pedras'][k + 1], (int(150 + k*150), int(940 - 60*drop)))
        if t >= s(9, 'agora', 0, -0.4) if False else t >= marks[-1] + 0.5:
            img.alpha_composite(A['pedras'][6], (int(900), 930))                                     # a sexta, mais afastada
    elif name == 'vergonha':
        bg = cam(A['mundo_blur'], 1.6, 1000, 1200)
        img = close(bg, A, ('m_mao', blinky(t, 'grief', 1.6)), t, x=540, top=260, h=4200, flip=True)
        img = cam(img, 1.0 + 0.05*ease(u), 540, 900)
    elif name == 'profeta':
        w = mundo(A, t, ('j_sit', blinky(t, 'neutral')), ('m_mao', talking(10, t, 'neutral', 'talk')))
        img = cam(w, 1.6, M_X - 60, 1250)
    elif name == 'monte':
        w = mundo(A, t, ('j_sit', 'neutral'), ('m_aponta', 'neutral'), mflip=False)
        img = cam(w, 1.15 - 0.05*ease(u), 900 - 300*ease(u), 1300 - 300*ease(u))
    elif name in ('levanta', 'levanta2'):
        # Jesus se levanta; a câmera sobe com ele; o sol fica atrás da cabeça
        bg = cam(A['mundo_blur'], 1.5, 700, 900 - 200*ease(u))
        sun_glow(bg, 540, 330, 420, 190)
        key = ('j_de_pe', talking(12, t))
        top = 380 - 160*ease(min(1, (t - T[12])/0.8)) if name == 'levanta' else 220
        img = close(bg, A, key, t, x=540, top=top, h=4300)
        dust(img, t)
    elif name == 'sabe':
        bg = cam(A['mundo_blur'], 1.6, 1000, 1200)
        img = close(bg, A, ('m_mao', talking(13, t, 'neutral', 'talk')), t, x=540, top=240, h=4200, flip=True)
        img = cam(img, 1.0 + 0.06*ease(u), 540, 880)
    elif name == 'sou':
        bg = cam(A['mundo_blur'], 1.6, 700, 800)
        sun_glow(bg, 540, 330, 420, 190)
        k = spring(t - s(14, 'Messias', 0, 0), 10, 20) if t > s(14, 'Messias', 0, 0) else 0
        img = close(bg, A, ('j_de_pe', talking(14, t, 'firm', 'talk')), t, x=540, top=220, h=4300)
        img = cam(img, 1.0 + 0.22*k, 540, 700)
    elif name == 'reacao':
        bg = cam(A['mundo_blur'], 1.6, 1000, 1200)
        img = close(bg, A, ('m_mao', 'shock'), t, x=540, top=230, h=4200, flip=True)
        img = cam(img, 1.08, 540, 820)
    elif name == 'discipulos':
        w = A['mundo'].copy()
        k = ease(min(1, (t - s0)/0.6))
        put(w, A, ('d1', blinky(t - s0, 'shock', 0.9)), 330 + 80*(1 - k), FEET + 60, 1150)
        put(w, A, ('d2', 'shock'), 640 + 60*(1 - k), FEET + 30, 1250)
        put(w, A, ('j_sit', 'neutral'), 1080, FEET - 80, 820, flip=True)
        d = ImageDraw.Draw(w)
        drop = min(1, max(0, (t - s0 - 0.5)/0.5))
        bx, by = 440, FEET - 520 + 440*drop*drop                                                         # o pão que cai
        d.ellipse([bx - 50, by - 26, bx + 50, by + 26], fill=SC.BREAD + (255,), outline=BLK + (255,), width=4)
        img = cam(w, 1.25 + 0.05*ease(u), 640, 1450)
    elif name == 'pote':
        w = A['mundo'].copy()
        put_im(w, A['poco'], POCO_X, POCO_Y + 160, 420)
        put(w, A, ('j_sit', 'neutral'), J_X, FEET, 1050, blur=3)
        x = 860 + 380*ease(u); put(w, A, ('m_corre', 'joy'), x, FEET - 200, 640)                       # ela corre pela trilha
        put_im(w, A['pote'], 880, FEET + 40, 320)
        img = cam(w, 1.6 + 0.2*ease(u), 880, 1700)
    elif name == 'cidade':
        w = A['cidade'].copy()
        for k, g in enumerate(A['gente']):                                                               # gente nas portas
            appear = ease(min(1, max(0, (t - s0 - 0.25*k)/0.4)))
            if appear > 0:
                g2 = g.copy(); g2.putalpha(g.getchannel('A').point(lambda v: int(v*appear)))
                put_im(w, g2, 120 + k*150, 1800 + (k % 2)*30, 560)
        put(w, A, ('m_abre', talking(16, t, 'joy', 'talk')), 650, 2120, 1350)
        img = cam(w, 1.05 + 0.1*ease(u), 650, 1450)
    elif name == 'cidade2':
        bg = cam(A['cidade_blur'], 1.5, 650, 1300)
        img = close(bg, A, ('m_abre', talking(16, t, 'joy', 'talk')), t, x=540, top=330, h=3900)
        img = cam(img, 1.0 + 0.05*ease(u), 540, 900)
    elif name == 'trilha':
        w = A['trilha'].copy()
        for k, g in enumerate(A['gente_tarde']):
            prog = (u*0.6 + k*0.08) % 1
            x = 640 + (k - 4.5)*40*(0.3 + prog); y = 1200 + 1000*prog
            put_im(w, g, x, y, 140 + 520*prog)
        img = cam(w, 1.0 + 0.04*u, 650, 1300)
        sun_glow(img, 300, 300, 600, 140)
    elif name == 'final':
        w = A['mundo'].copy()
        put_im(w, A['poco'], POCO_X, POCO_Y + 160, 420)
        put(w, A, ('j_sit', 'neutral'), J_X, FEET, 1050, blur=5)
        put_im(w, A['pote'], 880, FEET + 40, 320)
        img = cam(w, 2.0 + 0.3*ease(u), 880, 1720)
    else:
        img = cartela(t - s0, A)
    img = img.convert('RGB')
    for (_, a, _b) in SHOTS[1:]:                                                                        # chicote entre planos
        dt = t - a
        if -2/FPS <= dt < 3/FPS and name not in ('final', 'cartela'):
            amt = int(60*(1 - abs(dt)*FPS/3))
            if amt > 4:
                arr = np.asarray(img).astype(np.float32); st = max(1, amt//6)
                rng_ = range(-amt, amt + 1, st)
                img = Image.fromarray((sum(np.roll(arr, s_, axis=1) for s_ in rng_)/len(rng_)).astype(np.uint8))
    img = SC.acabamento(img, f if name not in ('final',) else 7)
    if name == 'capa': img = capa_text(img)
    if name != 'cartela': img = caption(img, t)
    return img

def tagcard(img, lines, age, y=360):
    k = min(1, age/0.14); sc = 1.5 - 0.5*k
    tag = Image.new('RGBA', (900, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(tag)
    d.rounded_rectangle([6, 6, 894, 294], 22, fill=SC.CREAM + (255,), outline=SC.RED + (255,), width=10)
    d.text((450, 80), lines[0], font=ImageFont.truetype(FONT, 76), fill=SC.RED + (255,), anchor='mm')
    for j, ln in enumerate(lines[1:]):
        d.text((450, 160 + j*62), ln, font=ImageFont.truetype(FONT8, 44), fill=BLK + (255,), anchor='mm')
    tag = tag.rotate(-3, expand=True, resample=Image.BICUBIC)
    tag = tag.resize((int(tag.width*sc), int(tag.height*sc)), Image.LANCZOS)
    img.alpha_composite(tag, (int(FW/2 - tag.width/2), int(y - tag.height/2)))

def capa_text(img):
    lay = Image.new('RGBA', (FW, FH), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle([FW/2 - 150, 150, FW/2 + 150, 232], 16, fill=CAP + (255,))
    d.text((FW/2, 191), 'JOÃO 4', font=ImageFont.truetype(FONT, 54), fill=BLK + (255,), anchor='mm')
    d.text((FW/2, 360), 'ELE SABIA', font=ImageFont.truetype(FONT, 150), fill=(255, 255, 255, 255), anchor='mm', stroke_width=12, stroke_fill=BLK + (255,))
    d.text((FW/2, 520), 'TUDO', font=ImageFont.truetype(FONT, 150), fill=(255, 255, 255, 255), anchor='mm', stroke_width=12, stroke_fill=BLK + (255,))
    for j, ln in enumerate(('e mesmo assim', 'pediu água a ela')):
        d.text((FW/2, 650 + j*78), ln, font=ImageFont.truetype(FONT, 66), fill=CAP + (255,), anchor='mm', stroke_width=8, stroke_fill=BLK + (255,))
    out = img.convert('RGBA'); out.alpha_composite(lay); return out.convert('RGB')

def cartela(tt, A):
    c = Canvas(FW, FH, seed=990)
    c.d.rectangle([0, 0, FW*K, FH*K], fill=hexc('#f0eae2') + (255,))
    img = c.finish(1.0)
    put_im(img, A['poco'], 540, 1000, 260)
    put(img, A, ('j_sit', 'joy'), 300, 1000, 640)
    put_im(img, A['pote'], 780, 1000, 230)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([140, 1040, 940, 1120], 18, fill=CAP + (255,))
    d.text((540, 1081), 'LIÇÃO DO DISCIPULADO', font=ImageFont.truetype(FONT, 50), fill=BLK + (255,), anchor='mm')
    for i, ln in enumerate(('O QUE É', 'ADORAÇÃO?')):
        d.text((540, 1210 + i*112), ln, font=ImageFont.truetype(FONT, 104), fill=(255, 255, 255, 255), anchor='mm', stroke_width=10, stroke_fill=BLK + (255,))
    d.text((540, 1470), 'opaladino.com.br/discipulado', font=ImageFont.truetype(FONT, 50), fill=SC.RED + (255,), anchor='mm')
    d.text((540, 1530), '/adoracao', font=ImageFont.truetype(FONT, 50), fill=SC.RED + (255,), anchor='mm')
    ay = 1640 + 18*math.sin(tt*6)
    d.polygon([(500, ay), (580, ay), (580, ay + 50), (620, ay + 50), (540, ay + 110), (460, ay + 50), (500, ay + 50)], fill=CAP + (255,), outline=BLK + (255,))
    small = ImageFont.truetype(FONT8, 26)
    d.text((540, 1830), 'Texto bíblico: NTLH, Sociedade Bíblica do Brasil · João 4:1-42', font=small, fill=SC.RED_D + (255,), anchor='mm')
    d.text((540, 1866), 'Desenho feito em código · Vozes sintéticas (ElevenLabs)', font=small, fill=SC.RED_D + (255,), anchor='mm')
    return cam(img, 1.0 + 0.03*min(1, tt/4), FW/2, FH/2)

def caption(img, t):
    """legenda do estilo referência: amarelo-ouro, contorno escuro grosso, sombra deslocada, 1 a 3 palavras"""
    cur = [c for c in CAPS if c[0] <= t < c[1]]
    if not cur: return img
    s_, e_, txt = cur[-1]
    age = (t - s_)*FPS
    size = 96
    while True:
        font = ImageFont.truetype(FONT, size)
        bb = ImageDraw.Draw(Image.new('L', (1, 1))).textbbox((0, 0), txt, font=font, stroke_width=10)
        if bb[2] - bb[0] <= 960 or size < 56: break
        size -= 4
    lay = Image.new('RGBA', (FW, FH), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    a = 110 if age < 3 else 255
    d.text((FW/2 + 5, 1356), txt, font=font, fill=(20, 12, 8, int(a*0.8)), anchor='mm', stroke_width=11, stroke_fill=(20, 12, 8, int(a*0.8)))
    d.text((FW/2, 1350), txt, font=font, fill=CAP + (a,), anchor='mm', stroke_width=10, stroke_fill=(28, 18, 10, a))
    out = img.convert('RGBA'); out.alpha_composite(lay); return out.convert('RGB')

# ---------------------------------------------------------------- som
def audio():
    shot = {n: (a, b) for n, a, b in SHOTS}
    sfx = [('meiodia', 0.0, 0.25, shot['discipulos'][1]), ('passos', 1.0, 0.5, 2.0), ('pote', T[2] + 0.2, 0.4, 1),
           ('sting', T[3] + 0.05, 0.35, 2), ('eco', shot['pedra'][0] + 0.25, 0.8, 3.5),
           ('susto', T[8] - 0.05, 0.45, 1), ('vento', T[11], 0.35, 2), ('sting', s(14, 'Messias', 0, 0), 0.5, 2),
           ('susto', shot['reacao'][0], 0.4, 1), ('passos', shot['discipulos'][0], 0.45, 1.5), ('pao', shot['discipulos'][0] + 0.95, 0.6, 1),
           ('pote', T[15] - 0.1, 0.5, 1), ('eco', T[15] + 0.6, 0.45, 3.0), ('corrida', T[15] + 0.3, 0.5, 2.5),
           ('cidade', T[16] - 0.2, 0.35, D[16] + 0.6), ('vento', T[17], 0.25, 2), ('meiodia', T[17], 0.15, END - T[17]),
           ('sting', END + 0.1, 0.45, 2)]
    for (n, a, _b) in SHOTS[1:]:
        if n not in ('final', 'cartela', 'reacao'):
            sfx.append(('whoosh', a - 0.1, 0.18, 1))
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
    fc = ';'.join(flt) + ';' + ''.join(labs) + f'amix=inputs={len(labs)}:normalize=0,atrim=0:{FINAL:.2f}[out]'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', fc, '-map', '[out]', '-ar', '48000', f'{HERE}/filme_audio.wav'], check=True)
    # loudnorm em duas passadas: -14,5 LUFS e -1,5 dBTP
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', f'{HERE}/filme_audio.wav', '-af', 'loudnorm=I=-14.5:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    j = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
    af = (f"loudnorm=I=-14.5:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:"
          f"measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{HERE}/filme_audio.wav', '-af', af, '-ar', '48000', f'{HERE}/filme_audio_final.wav'], check=True)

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
