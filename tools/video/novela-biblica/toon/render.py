import math, os, sys, pickle, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import zaqueu as Z

OUT = Z.OUT
FW, FH, FPS = Z.FW, Z.FH, Z.FPS
NF = int(Z.DUR*FPS)
S = Z.S
FONT = os.path.join(OUT, 'fonts/package/files/nunito-latin-900-normal.woff')

# ---------------------------------------------------------------- assets (cache)
def assets():
    p = os.path.join(OUT, 'assets.pkl')
    if os.path.exists(p):
        return pickle.load(open(p, 'rb'))
    A = {
        'sky': Z.sky_layer(), 'back': Z.back_layer(), 'tree': Z.tree_layer(), 'fg': Z.fg_leaves(),
        'body': Z.body(), 'arm_up': Z.arm('up'), 'arm_low': Z.arm('low'),
        'heads': {e: Z.head(e) for e in ('neutral', 'blink', 'smug', 'shock')},
        'crowd': [Z.person(s) for s in range(9)],
        'bird': [Z.bird(0), Z.bird(4)],
    }
    pickle.dump(A, open(p, 'wb'))
    return A

# ---------------------------------------------------------------- matemática
def T(dx, dy): return np.array([[1, 0, dx], [0, 1, dy], [0, 0, 1]], float)
def Sc(sx, sy): return np.array([[sx, 0, 0], [0, sy, 0], [0, 0, 1]], float)
def Rot(a):
    c, s = math.cos(a), math.sin(a); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]], float)

def ease(x): x = min(max(x, 0), 1); return x*x*(3-2*x)
def lerp(a, b, x): return a + (b-a)*x
def spring(t, k=9.0, w=18.0):
    """0 -> 1 com overshoot de mola"""
    if t <= 0: return 0.0
    return 1 - math.exp(-k*t)*math.cos(w*t)

def camera(t):
    # abre largo, empurra devagar, órbita leve, punch-in no susto
    if t < 3:
        x = ease(t/3); cx, cy, s = lerp(620, 590, x), lerp(1080, 1000, x), lerp(1.00, 1.07, x)
    elif t < 8.6:
        x = ease((t-3)/5.6); cx, cy, s = lerp(590, 572, x), lerp(1000, 860, x), lerp(1.07, 1.20, x)
        cx += 16*math.sin(t*0.9); cy += 6*math.sin(t*1.3)
    elif t < 9.0:
        x = ease((t-8.6)/0.4); cx, cy, s = 572 + 16*math.sin(t*0.9), lerp(860, 880, x), lerp(1.20, 1.16, x)
    else:
        k = spring(t-9.0, 10, 20)
        cx, cy, s = lerp(572, 556, k), lerp(880, 640, k), lerp(1.16, 1.52, k)
        amp = 14*math.exp(-(t-9.0)*5)
        cx += amp*math.sin(t*71); cy += amp*math.cos(t*63)
    return cx, cy, s

def cam_matrix(cam, par):
    cx, cy, s = cam
    lcx = Z.W/2 + (cx - Z.W/2)*par
    lcy = Z.H/2 + (cy - Z.H/2)*par
    ls = 1 + (s-1)*par
    return T(FW/2, FH/2) @ Sc(ls, ls) @ T(-lcx, -lcy)   # mundo -> saída

def draw(frame, img, M_world_from_local):
    """M: unidades locais do sprite -> mundo já combinado com câmera (-> saída). img em S px/unidade."""
    M = M_world_from_local @ Sc(1/S, 1/S)        # px do sprite -> saída
    inv = np.linalg.inv(M)
    a, b, c, d, e, f = inv[0, 0], inv[0, 1], inv[0, 2], inv[1, 0], inv[1, 1], inv[1, 2]
    lay = img.transform((FW, FH), Image.AFFINE, (a, b, c, d, e, f), resample=Image.BICUBIC)
    frame.alpha_composite(lay)

def place(pivot_local, pivot_world, rot=0.0, sx=1.0, sy=1.0):
    return T(*pivot_world) @ Rot(rot) @ Sc(sx, sy) @ T(-pivot_local[0], -pivot_local[1])

# ---------------------------------------------------------------- atuação
def expr_at(t):
    seq = [(0, 'neutral'), (0.62, 'blink'), (0.72, 'neutral'), (1.0, 'smug'), (1.55, 'neutral'), (1.9, 'smug'),
           (2.5, 'blink'), (2.6, 'neutral'), (3.2, 'smug'), (3.8, 'neutral'), (4.4, 'smug'), (5.0, 'blink'),
           (5.1, 'neutral'), (5.7, 'smug'), (6.2, 'neutral'), (6.75, 'blink'), (6.85, 'neutral'),
           (7.5, 'blink'), (7.6, 'neutral'), (9.0, 'shock')]
    cur = 'neutral'
    for t0, e in seq:
        if t >= t0: cur = e
    return cur

def pose(t):
    """retorna parâmetros do boneco"""
    br = math.sin(t*2*math.pi/1.6)
    P = dict(body_rot=0.0, body_dx=0.0, body_dy=0.0, sx=1.0, sy=1.0 + 0.012*br,
             head_rot=0.0, head_dy=0.0, arm_up=math.radians(-150), arm_low=math.radians(22), leaves=0.0)
    # 0-2s: rico e convencido: queixo pra cima, risadinha
    if t < 2.0:
        P['head_rot'] = math.radians(-6)*ease(t/0.4)
        if 1.0 < t < 2.0:
            P['head_rot'] += math.radians(2.5)*abs(math.sin(t*18))  # risadinha: balança, não sobe
    # 2-3s: "baixinho": encolhe e volta com mola
    elif t < 3.0:
        k = spring(t-2.0, 8, 16)
        P['sx'] = 1 + 0.05*(1-k); P['sy'] = 0.92 + 0.08*k
        P['head_rot'] = math.radians(-6)*(1-ease((t-2)/0.3))
    # 3-5s: espia, afasta as folhas
    elif t < 5.0:
        x = ease((t-3.0)/0.5)
        P['body_rot'] = math.radians(4)*x; P['head_rot'] = math.radians(8)*x
        P['arm_up'] = math.radians(lerp(-150, -126, x)) + math.radians(3)*math.sin(t*9)
        P['leaves'] = x
        P['body_dx'] = -8*x
    # 5-9s: olha para baixo, procurando; congela em "olhou pra cima"
    elif t < 9.0:
        x = ease((t-5.0)/0.4)
        P['body_rot'] = math.radians(lerp(4, 2, x)); P['head_rot'] = math.radians(lerp(8, 12, x))
        P['arm_up'] = math.radians(-126); P['leaves'] = 1
        if 7.0 <= t < 9.0:   # congela; respiração presa
            P['sy'] = 1.0
            if t > 8.6:      # antecipação
                a = ease((t-8.6)/0.4)
                P['body_dy'] = 6*a; P['head_rot'] = math.radians(lerp(12, 16, a))
    # 9-10s: SUSTO: cabeça pra trás, corpo recua, mão solta o galho
    else:
        k = spring(t-9.0, 9, 19)
        P['head_rot'] = math.radians(lerp(16, -14, k))
        P['body_rot'] = math.radians(lerp(2, -7, k)); P['body_dy'] = lerp(6, -18, k)
        P['arm_up'] = math.radians(lerp(-126, -196, k)); P['arm_low'] = math.radians(lerp(22, 70, k))
        P['leaves'] = 1
        P['sx'] = 1 - 0.03*k; P['sy'] = 1 + 0.04*k
    return P

CAPS = [(0.0, 'ZAQUEU ERA RICO'), (1.0, 'CHEFE DOS COBRADORES'), (2.0, 'E BEM BAIXINHO'),
        (3.0, 'A MULTIDÃO TAPAVA'), (4.0, 'SUBIU NUMA ÁRVORE'), (5.0, 'PRA VER JESUS'),
        (6.0, 'JESUS CHEGOU ALI'), (7.0, 'OLHOU PRA CIMA'), (8.0, 'E CHAMOU:'), (9.0, 'ZAQUEU!')]

CROWD = [(130, 1930), (300, 1990), (470, 1950), (640, 2000), (810, 1960), (980, 1990), (210, 2110), (560, 2120), (900, 2110)]

# ---------------------------------------------------------------- acabamento de desenho antigo
_cache = {}
def finish(img, f):
    if 'vig' not in _cache:
        yy, xx = np.mgrid[0:FH, 0:FW].astype(np.float32)
        r = np.sqrt(((xx-FW/2)/(FW/2))**2 + ((yy-FH/2)/(FH/2))**2)
        _cache['vig'] = (1 - 0.22*np.clip(r-0.35, 0, 1)**1.6)[..., None]
        rng = np.random.default_rng(3)
        def low():
            sm = rng.normal(0, 1, (36, 20)).astype(np.float32)
            return np.asarray(Image.fromarray(sm).resize((FW, FH), Image.BICUBIC))[..., None]
        _cache['m1'], _cache['m2'] = low(), low()
    # 1) amacia a tinta ~1px e unsharp (borda clara fina em cada traço)
    img = img.filter(ImageFilter.GaussianBlur(0.9)).filter(ImageFilter.UnsharpMask(radius=5, percent=60, threshold=0))
    # 2) croma borrado mais que o brilho e fora de registro 2px
    ycc = img.convert('YCbCr')
    Y, Cb, Cr = ycc.split()
    Cb = Cb.filter(ImageFilter.GaussianBlur(2.2)); Cr = Cr.filter(ImageFilter.GaussianBlur(2.2))
    Cb = Image.fromarray(np.roll(np.asarray(Cb), -2, axis=1)); Cr = Image.fromarray(np.roll(np.asarray(Cr), 2, axis=1))
    img = Image.merge('YCbCr', (Y, Cb, Cr)).convert('RGB')
    a = np.asarray(img).astype(np.float32)/255
    # 3) manchas lentas nas áreas chapadas
    ph = (math.sin(f/FPS*0.9)+1)/2
    m = _cache['m1']*(1-ph) + _cache['m2']*ph
    a = a*(1 + 0.03*m)
    # 4) bloom suave
    bl = np.asarray(Image.fromarray((np.clip(a-0.72, 0, 1)*255/0.28).astype(np.uint8)).filter(ImageFilter.GaussianBlur(14))).astype(np.float32)/255
    a = 1 - (1-a)*(1-0.16*bl)
    # 5) tom quente, pretos levantados para marrom
    a[..., 0] *= 1.03; a[..., 2] *= 0.95
    L = np.array([0.17, 0.10, 0.07], np.float32)*0.55
    a = L + a*(1-L)
    # 6) vinheta + grão só no brilho
    a *= _cache['vig']
    g = np.random.default_rng(f).normal(0, 0.016, (FH, FW, 1)).astype(np.float32)
    a = a + g
    return Image.fromarray((np.clip(a, 0, 1)*255).astype(np.uint8))

def caption(img, t, f):
    cur = None
    for t0, txt in CAPS:
        if t >= t0: cur = (t0, txt)
    if not cur: return img
    t0, txt = cur
    age = f - int(round(t0*FPS))
    size = 112
    while True:
        font = ImageFont.truetype(FONT, size)
        bb = ImageDraw.Draw(Image.new('L', (1, 1))).textbbox((0, 0), txt, font=font, stroke_width=10)
        if bb[2]-bb[0] <= 960 or size < 60: break
        size -= 4
    lay = Image.new('RGBA', (FW, FH), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    alpha = 110 if age < 3 else 255
    pop = 1.0
    bbox = d.textbbox((0, 0), txt, font=font, stroke_width=10)
    w = bbox[2]-bbox[0]
    x = (FW - w)/2; y = 1480
    d.text((x+5, y+8), txt, font=font, fill=(23, 11, 8, int(alpha*0.6)), stroke_width=10, stroke_fill=(23, 11, 8, int(alpha*0.6)))
    d.text((x, y), txt, font=font, fill=(255, 226, 26, alpha), stroke_width=10, stroke_fill=(23, 11, 8, alpha))
    out = img.convert('RGBA'); out.alpha_composite(lay)
    return out.convert('RGB')

# ---------------------------------------------------------------- quadro
def render_frame(f, A):
    t = f/FPS
    cam = camera(t)
    fr = Image.new('RGBA', (FW, FH), Z.SKY + (255,))
    # céu e casas
    draw(fr, A['sky'], cam_matrix(cam, 0.25))
    for i in range(3):   # pássaros (vida no fundo)
        bx = (-100 + (t*70 + i*260) % 1500); by = 520 + i*70 + 12*math.sin(t*3 + i)
        draw(fr, A['bird'][(f//4 + i) % 2], cam_matrix(cam, 0.3) @ T(bx, by))
    draw(fr, A['back'], cam_matrix(cam, 0.5))
    # multidão balançando
    Mc = cam_matrix(cam, 0.78)
    for i, (px, py) in enumerate(CROWD):
        bob = 10*math.sin(t*5.2 + i*1.7) + (6 if (t*3 + i) % 2 < 0.3 else 0)
        sway = math.radians(4)*math.sin(t*3.1 + i)
        draw(fr, A['crowd'][i], Mc @ place((110, 260), (px, py + bob), sway))
    # árvore
    Mt = cam_matrix(cam, 1.0)
    draw(fr, A['tree'], Mt)
    # boneco
    P = pose(t)
    Mb = place((380, 560), (560 + P['body_dx'], 1180 + P['body_dy']), P['body_rot'], P['sx'], P['sy'])
    shoulder_up = Mb @ np.array([505, 175, 1.0]); shoulder_low = Mb @ np.array([250, 185, 1.0]); neck = Mb @ np.array([380, 96, 1.0])
    draw(fr, A['arm_up'], Mt @ place((60, 60), shoulder_up[:2], P['body_rot'] + P['arm_up']))
    draw(fr, A['body'], Mt @ Mb)
    draw(fr, A['arm_low'], Mt @ place((60, 60), shoulder_low[:2], P['body_rot'] + P['arm_low']))
    head = A['heads'][expr_at(t)]
    draw(fr, head, Mt @ place((300, 556), (neck[0], neck[1]), P['body_rot'] + P['head_rot']))
    # folhas em primeiro plano (paralaxe maior, balançam)
    sw = math.radians(1.2)*math.sin(t*1.7)
    draw(fr, A['fg'], cam_matrix(cam, 1.3) @ place((Z.W/2, Z.H/2), (Z.W/2, Z.H/2), sw))
    img = finish(fr.convert('RGB'), f)
    return caption(img, t, f)

def main():
    A = assets()
    if len(sys.argv) > 1 and sys.argv[1] == 'still':
        for ts in sys.argv[2:]:
            f = int(float(ts)*FPS)
            render_frame(f, A).save(os.path.join(OUT, f'still_{ts}.png'))
        return
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    os.makedirs(os.path.join(OUT, 'frames'), exist_ok=True)
    for f in range(lo, hi):
        render_frame(f, A).save(os.path.join(OUT, f'frames/{f:04d}.png'), compress_level=1)

if __name__ == '__main__':
    main()
