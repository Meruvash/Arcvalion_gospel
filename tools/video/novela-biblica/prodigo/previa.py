"""Prévia narrada (batidas 0 a 2) do vídeo "Ele voltou pedindo emprego e ganhou uma festa".
Estilo: desenho de tinta à maneira de cel antigo (padrão do teste do Zaqueu + ficha do elenco)."""
import json, math, os, random, subprocess, sys, pickle
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
TOON = os.path.join(HERE, '../toon')
sys.path.insert(0, TOON)
import prodigo_cast as PC
from kit import Canvas, INK, FINE, hexc, hard_shadow, K
from render import finish  # mesmo acabamento de desenho antigo do teste do Zaqueu

FW, FH, FPS = 1080, 1920, 30
WW, WH = 1300, 2311
FONT = os.path.join(TOON, 'fonts/package/files/nunito-latin-900-normal.woff')
SKY = hexc('#b9d2f0')
B, BD, PALE, PALE_D = PC.BLUE, PC.BLUE_D, PC.PALE, PC.PALE_D
GOLD, GOLD_D, RED, RED_D = PC.GOLD, PC.GOLD_D, PC.RED, PC.RED_D
SKIN, SKIN_D, SKIN_L = PC.SKIN, PC.SKIN_D, PC.SKIN_L
MUD = hexc('#7a5238')
SHADE = (0.72, 0.68, 0.97)

def dur(p):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout)

# ---------------------------------------------------------------- tempos (da narração real)
T1 = 1.0
D1 = dur(f'{HERE}/voz/proc/fala1.wav'); D2 = dur(f'{HERE}/voz/proc/fala2.wav')
T2 = T1 + D1 + 0.35
END = T2 + D2 + 0.9
def words(i, t0):
    j = json.load(open(f'{HERE}/voz/stt/fala{i}.json'))
    return [dict(w=w['text'], s=t0 + w['start'], e=t0 + w['end']) for w in j['words'] if w['type'] == 'word']
W1, W2 = words(1, T1), words(2, T2)
def at(ws, txt, k=0):
    hits = [w for w in ws if txt.lower() in w['w'].lower()]
    return hits[k]
C_ACABOU = at(W1, 'acabou')['s'] - 0.05
C_O = at(W2, 'O')['s'] - 0.08 if any(w['w'] == 'O' for w in W2) else W2[4]['s'] - 0.08
C_MINHA = at(W2, 'minha')['s'] - 0.05
C_FIM2 = W2[-1]['e'] + 0.12
SHOTS = [('capa', 0, T1), ('patio', T1, C_ACABOU), ('chiq', C_ACABOU, T2), ('selo', T2, C_O),
         ('fala', C_O, C_MINHA), ('pai', C_MINHA, C_FIM2), ('bolsa', C_FIM2, END)]

def chunks():
    out = []
    for ws in (W1, W2):
        cur = []
        for w in ws:
            cur.append(w)
            end_punct = w['w'][-1] in '.,?:!'
            if len(cur) == 3 or end_punct:
                out.append(cur); cur = []
        if cur: out.append(cur)
    merged = []
    for ch in out:                     # bloco de 1 palavra curta junta com o anterior (ex.: "TÁ EM LUCAS 15")
        if merged and len(ch) == 1 and len(merged[-1]) <= 3 and ch[0]['w'][0].isdigit():
            merged[-1] = merged[-1] + ch
        else:
            merged.append(ch)
    out = merged
    res = []
    for i, ch in enumerate(out):
        txt = ' '.join(w['w'] for w in ch).upper()
        for ch_ in '.,"“”:;':
            txt = txt.replace(ch_, '')
        res.append((ch[0]['s'], ch[-1]['e'] + 0.25, txt))
    return res
CAPS = chunks()

# ---------------------------------------------------------------- cenários
def patio():
    c = Canvas(WW, WH, seed=301)
    c.d.rectangle([0, 0, WW*K, WH*K], fill=SKY + (255,))
    for i, (x, y, s) in enumerate([(240, 260, 1.0), (980, 180, 0.8), (760, 520, 0.6)]):
        c.reseed(310 + i)
        cl = [(x + 170*s*(1 + 0.25*math.sin(a*3 + i))*math.cos(a), y + 60*s*(1 + 0.25*math.sin(a*3 + i))*math.sin(a)*(0.6 if math.sin(a) > 0 else 1))
              for a in np.linspace(0, 2*math.pi, 16, endpoint=False)]
        c.poly(cl, PALE); c.ink(cl, 1.6, FINE, closed=True, alpha=170)
    # colinas azuis e campos dourados em faixas
    c.reseed(320)
    hills = [(0, 1180), (260, 1090), (520, 1150), (800, 1060), (1060, 1130), (1300, 1080), (1300, 1500), (0, 1500)]
    c.poly(hills, hexc('#9aa6de')); c.ink(hills[:6], 1.8, FINE, alpha=180)
    for k, (y, col) in enumerate([(1220, GOLD), (1300, hexc('#d9b45a')), (1380, GOLD)]):
        band = [(0, y), (1300, y - 30), (1300, y + 90), (0, y + 110)]
        c.poly(band, col); c.dash_row([(20, y + 40), (1280, y + 14)], gap=30, length=14, w=1.4, color=GOLD_D, angle_off=1.4)
    # casa do pai: pedra creme, terraço, porta em arco, vasos de barro
    c.reseed(330)
    front = [(60, 1000), (700, 1000), (700, 1720), (60, 1720)]
    c.poly(front, PALE, smooth=False)
    side = [(700, 1000), (800, 960), (800, 1690), (700, 1720)]
    c.poly(side, hexc('#a69bd6'), smooth=False)
    roof = [(40, 1000), (720, 1000), (820, 960), (130, 960)]
    c.poly(roof, hexc('#d9c49b'), smooth=False)
    c.ink(front + [front[0]], 3.4); c.ink([side[0], side[1], side[2], side[3]], 3.0); c.ink(roof + [roof[0]], 2.4)
    for yy in np.arange(1050, 1700, 52):                 # fiadas de pedra quebradas
        x0 = 70
        while x0 < 680:
            x1 = x0 + c.rng.uniform(50, 110)
            c.ink([(x0, yy), (min(x1, 690), yy + c.rng.uniform(-2, 2))], 1.4, FINE, alpha=180)
            x0 = x1 + c.rng.uniform(14, 30)
    door = [(300, 1720), (300, 1460), (370, 1400), (440, 1460), (440, 1720)]
    c.poly(door, hexc('#4a2e3e'), smooth=False); c.ink(door, 3.0)
    c.ink([(370, 1410), (370, 1720)], 1.6, FINE)
    for wx in (120, 540):
        win = [(wx, 1150), (wx + 80, 1150), (wx + 80, 1250), (wx, 1250)]
        c.poly(win, hexc('#4a2e3e'), smooth=False); c.ink(win + [win[0]], 2.4)
    for px in (470, 560):                                 # vasos
        jar = c.ellipse_pts(px, 1680, 34, 44, 12, 0.03); c.poly(jar, RED); c.ink(jar, 2.4, closed=True)
        c.ink([(px - 24, 1650), (px + 24, 1650)], 2.0, RED_D)
    # chão do pátio
    gr = [(0, 1720), (1300, 1700), (1300, WH), (0, WH)]
    c.poly(gr, hexc('#e6cf9c'), smooth=False)
    c.reseed(340); c.ticks(0, 1760, 1300, WH, 120, 10, 1.4, GOLD_D, angle=0.1, alpha=200)
    c.dots(0, 1760, 1300, WH, 160, 1.6, GOLD_D, 160)
    im = c.finish(1.0)
    return hard_shadow(im, (800, 900), (980, 2311), SHADE, side=-1)

def chiqueiro():
    c = Canvas(WW, WH, seed=401)
    c.d.rectangle([0, 0, WW*K, WH*K], fill=hexc('#efd9a8') + (255,))   # céu de tarde quente
    c.reseed(402)
    hills = [(0, 1150), (300, 1080), (700, 1120), (1000, 1050), (1300, 1100), (1300, 1500), (0, 1500)]
    c.poly(hills, hexc('#9aa6de'))
    hs = [(1040, 1060), (1100, 1060), (1100, 1020), (1070, 1004), (1040, 1020)]   # casa minúscula no horizonte
    c.poly(hs, B, smooth=False); c.ink(hs + [hs[0]], 1.6)
    gr = [(0, 1300), (1300, 1260), (1300, WH), (0, WH)]
    c.poly(gr, MUD, smooth=False)
    c.reseed(403)
    for i in range(14):                                   # poças de lama
        x = c.rng.uniform(0, WW); y = c.rng.uniform(1500, WH)
        p = c.ellipse_pts(x, y, c.rng.uniform(40, 120), c.rng.uniform(10, 26), 10, 0.1)
        c.poly(p, hexc('#5e3c28')); c.ink(p, 1.4, FINE, closed=True, alpha=200)
    c.dots(0, 1320, WW, WH, 220, 2.2, hexc('#4a2e1e'), 200)
    # cerca de madeira com veios
    for x in range(40, 1300, 210):
        post = [(x, 1180), (x + 34, 1176), (x + 36, 1520), (x - 2, 1524)]
        c.poly(post, GOLD_D, smooth=False); c.ink(post + [post[0]], 2.6)
        c.ticks(x + 4, 1200, x + 30, 1500, 6, 18, 1.2, FINE, angle=1.57)
    for yy in (1260, 1400):
        rail = [(0, yy), (1300, yy - 20), (1300, yy + 26), (0, yy + 46)]
        c.poly(rail, hexc('#a77a3a'), smooth=False); c.ink([(0, yy), (1300, yy - 20)], 2.6); c.ink([(0, yy + 46), (1300, yy + 26)], 2.2)
        c.dash_row([(10, yy + 22), (1290, yy + 2)], gap=40, length=24, w=1.2, color=FINE, angle_off=0.05)
    # cocho
    tr = [(760, 1780), (1180, 1760), (1160, 1880), (780, 1900)]
    c.poly(tr, GOLD_D, smooth=False); c.ink(tr + [tr[0]], 3.0)
    c.poly([(790, 1790), (1160, 1772), (1150, 1800), (800, 1820)], hexc('#5e3c28'), smooth=False)
    return c.finish(1.0)

# ---------------------------------------------------------------- personagens (cache)
def cast():
    p = os.path.join(HERE, 'cast.pkl')
    if os.path.exists(p): return pickle.load(open(p, 'rb'))
    A = {}
    for e in ('neutral', 'blink', 'joy'):
        A[('filho', e)] = PC.figure('filho_rico', 'filho', e, 0.95, reach=True)
    for e in ('neutral', 'blink', 'shock', 'grief'):
        A[('pai', e)] = PC.figure('pai', 'pai', e, 1.05)
    for e in ('grief', 'blink'):
        A[('trapo', e)] = PC.figure('filho_trapo', 'filho', e, 0.95)
    A['pig'] = PC.pig()
    A['patio'] = patio(); A['chiq'] = chiqueiro()
    pickle.dump(A, open(p, 'wb'))
    return A

def put(world, fig, cx, feet, height, rot=0.0, sy=1.0):
    """cola o personagem no mundo: centro x, pé em 'feet', altura em px do mundo"""
    s = height/fig.height
    im = fig.resize((max(1, int(fig.width*s)), max(1, int(fig.height*s*sy))), Image.LANCZOS)
    if rot:
        im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    world.alpha_composite(im, (int(cx - im.width/2), int(feet - im.height)))

def cam(img, z, cx, cy):
    a = 1/z
    return img.transform((FW, FH), Image.AFFINE, (a, 0, cx - FW/2*a, 0, a, cy - FH/2*a), resample=Image.BICUBIC)

def spring(t, k=9.0, w=18.0):
    return 0.0 if t <= 0 else 1 - math.exp(-k*t)*math.cos(w*t)
def ease(x): x = min(max(x, 0), 1); return x*x*(3 - 2*x)
def speaking(ws, t):
    return any(w['s'] <= t <= w['e'] for w in ws)

# posições fixas no pátio (mesmo mundo para os planos abertos e os closes)
PAI_X, FIL_X, FEET = 330, 930, 2080
PAI_H, FIL_H = 1330, 1230

def patio_world(A, t, pai_e, fil_e, fil_rot=0):
    w = A['patio'].copy()
    br = math.sin(t*2*math.pi/1.7)
    put(w, A[('pai', pai_e)], PAI_X, FEET, PAI_H*(1 + 0.006*br))
    put(w, A[('filho', fil_e)], FIL_X, FEET, FIL_H*(1 + 0.006*math.sin(t*4)), rot=fil_rot)
    return w

def birds(img, t, par=1.0):
    d = ImageDraw.Draw(img)
    for i in range(3):
        bx = (-80 + (t*90 + i*300) % 1300); by = 300 + i*80 + 10*math.sin(t*3 + i)
        up = int(t*8 + i) % 2 == 0
        d.line([(bx, by + (0 if up else 10)), (bx + 18, by + 6), (bx + 36, by + (0 if up else 10))], fill=INK + (255,), width=4)

def frame(f, A):
    t = f/FPS
    shot = next(s for s in SHOTS if s[1] <= t < s[2]) if t < END else SHOTS[-1]
    name, s0, s1 = shot; u = (t - s0)/(s1 - s0)
    if name == 'capa':
        w = A['chiq'].copy()
        put(w, A['pig'], 380, 2050, 360); put(w, A['pig'].transpose(Image.FLIP_LEFT_RIGHT), 980, 2160, 400)
        put(w, A[('trapo', 'grief')], 650, 2120, 950)
        img = cam(w, 1.02, 650, 1160)
    elif name == 'patio':
        pai_e = 'shock' if t >= at(W1, 'herança')['s'] else ('blink' if 0.55 < t - s0 < 0.65 else 'neutral')
        if t >= at(W1, 'vivo')['e'] + 0.2: pai_e = 'grief'
        fil_e = 'joy' if speaking(W1, t) and int(t*7) % 2 == 0 and t < at(W1, 'vivo')['e'] else 'neutral'
        k = spring(t - at(W1, 'herança')['s'], 9, 18) if t >= at(W1, 'herança')['s'] else 0
        w = patio_world(A, t, pai_e, fil_e, fil_rot=3*(1 - k*0))
        birds(w, t)
        z = 1.0 + 0.07*ease(u) + 0.03*k
        img = cam(w, z, 650 - 20*u, 1250)
    elif name == 'chiq':
        w = A['chiq'].copy()
        bob = 8*math.sin(t*9)
        put(w, A['pig'], 380, 2050 + bob, 360); put(w, A['pig'].transpose(Image.FLIP_LEFT_RIGHT), 980, 2160 - bob, 400)
        put(w, A[('trapo', 'blink' if 0.45 < u < 0.55 else 'grief')], 650, 1960, 1150)
        d = ImageDraw.Draw(w)
        for i in range(12):                                # moscas
            r = random.Random(i); x = 650 + 260*math.sin(t*3 + i) + r.uniform(-60, 60); y = 1250 + 120*math.cos(t*4 + i*1.3)
            d.ellipse([x, y, x + 6, y + 6], fill=INK + (255,))
        img = cam(w, 1.04 + 0.12*ease(u), 650, 1500 - 120*u)
    elif name in ('selo', 'fala'):
        fil_e = 'joy' if speaking(W2, t) and int(t*8) % 2 == 0 else ('blink' if name == 'selo' and 0.5 < u < 0.58 else 'neutral')
        w = patio_world(A, t, 'neutral', fil_e, fil_rot=3)
        z = 2.35 + 0.12*ease(u)
        img = cam(w.filter(ImageFilter.GaussianBlur(0)) if True else w, z, FIL_X - 40, FEET - FIL_H + 330)
        if name == 'selo':                                 # selo LUCAS 15:12 carimbado
            k = min(1, (t - s0 - 0.15)/0.12) if t > s0 + 0.15 else 0
            if k > 0:
                sc = 1.6 - 0.6*k
                tag = Image.new('RGBA', (620, 150), (0, 0, 0, 0)); d = ImageDraw.Draw(tag)
                d.rounded_rectangle([6, 6, 614, 144], 18, fill=PALE + (255,), outline=RED + (255,), width=10)
                d.text((310, 76), 'LUCAS 15:12 · NTLH', font=ImageFont.truetype(FONT, 56), fill=RED + (255,), anchor='mm')
                tag = tag.rotate(-6, expand=True, resample=Image.BICUBIC)
                tag = tag.resize((int(tag.width*sc), int(tag.height*sc)), Image.LANCZOS)
                img = img.convert('RGBA'); img.alpha_composite(tag, (int(FW/2 - tag.width/2), int(330 - tag.height/2)))
    elif name == 'pai':
        pe = 'shock' if t < at(W2, 'herança')['s'] else 'grief'
        k = spring(t - s0, 9, 18)
        w = patio_world(A, t, pe, 'neutral')
        img = cam(w, 2.05 + 0.15*k, PAI_X + 20, FEET - PAI_H + 420 - 10*k)
    else:  # bolsa caindo na mão aberta
        c = Canvas(FW, FH, seed=700)
        c.d.rectangle([0, 0, FW*K, FH*K], fill=RED + (255,))
        c.reseed(701)
        for yy in range(0, FH, 46):
            c.dash_row([(0, yy), (FW, yy + 10)], gap=24, length=10, w=2, color=GOLD, angle_off=1.57)
        bg = c.finish(1.0).filter(ImageFilter.GaussianBlur(6))
        hc = Canvas(500, 500, seed=702)
        PC.hand(hc, 250, 330, math.pi, lit=True, sc=4.2, seed=3)
        hand = hc.finish(2.0)
        img = bg.copy(); img.alpha_composite(hand, (FW//2 - hand.width//2, 1000))
        fall = min(1, u/0.35)
        k = spring(u - 0.35, 12, 26) if u > 0.35 else 0
        py = -420 + (1210 + 420)*ease(fall) - (30*(1 - k) if u > 0.35 else 0)
        pc = Canvas(300, 320, seed=703)
        pu = [(80, 40), (220, 50), (270, 200), (240, 290), (70, 290), (30, 190)]
        pc.poly(pu, GOLD); pc.ink(pu, 6, closed=True)
        pc.ink([(70, 70), (230, 78)], 9)
        pc.dots(70, 120, 240, 270, 20, 4, GOLD_D, 255)
        pc.d.polygon([(250*K, 120*K), (262*K, 150*K), (292*K, 158*K), (262*K, 166*K), (250*K, 196*K), (238*K, 166*K), (208*K, 158*K), (238*K, 150*K)], fill=(255, 252, 235, 255))
        purse = pc.finish(1.6)
        img.alpha_composite(purse, (FW//2 - purse.width//2 + 20, int(py)))
        img = cam(img, 1.0 + 0.05*u, FW/2, FH/2)
    img = img.convert('RGB')
    # chicote de câmera entre planos (borrão horizontal de 4 quadros)
    for (_, a, _b) in SHOTS[1:]:
        dt = t - a
        if -2/FPS <= dt < 3/FPS:
            amt = int(60*(1 - abs(dt)*FPS/3))
            if amt > 4:
                arr = np.asarray(img).astype(np.float32)
                acc = sum(np.roll(arr, s, axis=1) for s in range(-amt, amt + 1, max(1, amt//6)))
                n = len(range(-amt, amt + 1, max(1, amt//6)))
                img = Image.fromarray((acc/n).astype(np.uint8))
    img = finish(img, f)
    if name == 'capa':
        img = capa_text(img)
    return caption(img, t)

def capa_text(img):
    lay = Image.new('RGBA', (FW, FH), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    tag = ImageFont.truetype(FONT, 54)
    d.rounded_rectangle([FW/2 - 170, 190, FW/2 + 170, 270], 16, fill=(255, 226, 26, 255))
    d.text((FW/2, 231), 'LUCAS 15', font=tag, fill=INK + (255,), anchor='mm')
    big = ImageFont.truetype(FONT, 150)
    for k, line in enumerate(('PEDIU A', 'HERANÇA')):
        d.text((FW/2, 400 + k*160), line, font=big, fill=(255, 255, 255, 255), anchor='mm', stroke_width=12, stroke_fill=INK + (255,))
    d.text((FW/2, 690), 'e foi parar no chiqueiro', font=ImageFont.truetype(FONT, 62), fill=(255, 226, 26, 255), anchor='mm', stroke_width=7, stroke_fill=INK + (255,))
    out = img.convert('RGBA'); out.alpha_composite(lay); return out.convert('RGB')

def caption(img, t):
    cur = [c for c in CAPS if c[0] <= t < c[1]]
    if not cur: return img
    s, e, txt = cur[-1]
    age = (t - s)*FPS
    size = 112
    while True:
        font = ImageFont.truetype(FONT, size)
        bb = ImageDraw.Draw(Image.new('L', (1, 1))).textbbox((0, 0), txt, font=font, stroke_width=10)
        if bb[2] - bb[0] <= 960 or size < 60: break
        size -= 4
    lay = Image.new('RGBA', (FW, FH), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    a = 110 if age < 3 else 255
    d.text((FW/2 + 5, 1488), txt, font=font, fill=INK + (int(a*0.6),), anchor='mm', stroke_width=10, stroke_fill=INK + (int(a*0.6),))
    d.text((FW/2, 1480), txt, font=font, fill=(255, 226, 26, a), anchor='mm', stroke_width=10, stroke_fill=INK + (a,))
    out = img.convert('RGBA'); out.alpha_composite(lay); return out.convert('RGB')

def audio():
    """narração + trilha + efeitos, nos tempos das palavras"""
    sfx = [('whoosh', C_ACABOU - 0.1, 0.35), ('pig', C_ACABOU + 0.2, 0.45), ('whoosh', T2 - 0.1, 0.3),
           ('sting', T2 + 0.15, 0.4), ('whoosh', C_O - 0.1, 0.25), ('gasp', C_MINHA + 0.05, 0.5),
           ('whoosh', C_FIM2 - 0.1, 0.3), ('coins', C_FIM2 + 0.33*(END - C_FIM2), 0.6), ('birds', T1, 0.10)]
    ins = ['-i', f'{HERE}/voz/proc/fala1.wav', '-i', f'{HERE}/voz/proc/fala2.wav', '-i', f'{HERE}/trilha_mix.wav']
    flt = [f'[0]adelay={int(T1*1000)}|{int(T1*1000)}[v1]', f'[1]adelay={int(T2*1000)}|{int(T2*1000)}[v2]',
           f'[2]atrim=0:{END:.2f},afade=t=out:st={END - 0.8:.2f}:d=0.8[mu]']
    labs = ['[v1]', '[v2]', '[mu]']
    for i, (n, st, vol) in enumerate(sfx):
        ins += ['-i', f'{HERE}/sfx/{n}.mp3']
        idx = 3 + i
        extra = f',atrim=0:{C_ACABOU - T1:.2f},afade=t=out:st={max(0, C_ACABOU - T1 - 0.5):.2f}:d=0.5' if n == 'birds' else ''
        flt.append(f'[{idx}]volume={vol}{extra},adelay={int(st*1000)}|{int(st*1000)}[s{i}]'); labs.append(f'[s{i}]')
    fc = ';'.join(flt) + ';' + ''.join(labs) + f'amix=inputs={len(labs)}:normalize=0,atrim=0:{END:.2f},loudnorm=I=-14.5:TP=-1.5[out]'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', fc, '-map', '[out]', '-ar', '48000', f'{HERE}/previa_audio.wav'], check=True)

if __name__ == '__main__':
    A = cast()
    if sys.argv[1] == 'info':
        print('T1', T1, 'T2', round(T2, 2), 'END', round(END, 2)); [print(s) for s in SHOTS]; [print(c) for c in CAPS]
    elif sys.argv[1] == 'still':
        for ts in sys.argv[2:]:
            frame(int(float(ts)*FPS), A).save(f'{HERE}/pv_{ts}.png')
    elif sys.argv[1] == 'audio':
        audio()
    else:
        lo, hi = int(sys.argv[1]), int(sys.argv[2])
        os.makedirs(f'{HERE}/frames', exist_ok=True)
        for f in range(lo, min(hi, int(END*FPS))):
            frame(f, A).save(f'{HERE}/frames/{f:04d}.png', compress_level=1)
