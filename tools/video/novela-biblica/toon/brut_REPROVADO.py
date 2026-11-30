"""Brutalismo Mitológico Cinematográfico: teste de 10 s (Lucas 15:20), pai e filho.
Tudo desenhado em código: polígonos angulares, sombras chapadas densas, luz cromática, textura de tinta e papel."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops
from kit import Canvas, catmull, K

OUT = os.path.dirname(os.path.abspath(__file__))
FW, FH, FPS = 1080, 1920, 30
CINZEL = os.path.join(OUT, 'fonts/cinzel/package/files/cinzel-latin-700-normal.woff')

def hx(h): h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
# paleta: preto, vermelho queimado, dourado envelhecido, azul profundo (+ papel)
BLACK = hx('#0d0b0f'); INKC = hx('#120d0c')
RED = hx('#8c2e1f'); RED_L = hx('#b8462a'); RED_D = hx('#5a1c14')
GOLD = hx('#b8923e'); GOLD_L = hx('#e2c47e'); GOLD_D = hx('#7d6127')
BLUE = hx('#1b2a4d'); BLUE_M = hx('#2e3f6e'); BLUE_L = hx('#55698f'); BLUE_D = hx('#111a32')
PAPER = hx('#e6d7b8')
SKIN_LIT, SKIN_MID, SKIN_SH = hx('#c48c5c'), hx('#7c4630'), hx('#2a3358')

# ------------------------------------------------------------ utilitários
def C(w=FW, h=FH, seed=1):
    return Canvas(w, h, seed)

def P(c, pts, col, j=0.8):
    c.poly(pts, col, jitter=j, smooth=False)

def L(c, pts, w=3.0, col=INKC, taper=0.15, alpha=255):
    """traço anguloso: segmentos retos, pressão e pontas finas"""
    c.ink(pts, w, col, taper=taper, wobble=0.35, n=1, alpha=alpha, swell=0.25)

def done(c, w=FW, h=FH):
    return c.im.resize((w, h), Image.LANCZOS)

def rim(img, col, width=4, alpha=230, dx=0, dy=0):
    """contorno de luz (rim light) em volta da silhueta, deslocado para o lado da luz"""
    a = img.getchannel('A')
    big = a.filter(ImageFilter.MaxFilter(width*2 + 1))
    big = ImageChops.offset(big, dx, dy)
    ring = ImageChops.subtract(big, a)
    out = Image.new('RGBA', img.size, col + (0,)); out.putalpha(ring.point(lambda v: v*alpha//255))
    out.alpha_composite(img)
    return out

def bands(c, y0, y1, cols, x0=0, x1=None, wave=6, seed=0):
    """faixas horizontais chapadas (céu à maneira de painel decorativo)"""
    x1 = x1 or c.w
    n = len(cols); r = random.Random(seed)
    hs = [y0 + (y1 - y0)*i/n for i in range(n + 1)]
    for i, col in enumerate(cols):
        top = [(x, hs[i] + r.uniform(-wave, wave)) for x in np.linspace(x0, x1, 9)]
        pts = [(x0, y1 + 50)] + top + [(x1, y1 + 50)]
        P(c, pts, col, 0)

# ------------------------------------------------------------ PLANO 1: paisagem monumental
def p1_layers():
    W, H = 1300, 2310
    sky = C(W, H, 10)
    bands(sky, 0, 1300, ['#0f1730', '#16223f', '#1f2d52', '#3a3a5e', '#6a3a3c', '#8c2e1f', '#a8552f', '#c08a48'][::1] and
          [hx(x) for x in ['#0f1730', '#16223f', '#1f2d52', '#3a3a5e', '#6a3a3c', '#8c2e1f', '#a8552f', '#c08a48']], seed=1)
    # sol enorme e baixo
    sun = sky.ellipse_pts(780, 1190, 300, 300, 40)
    P(sky, sun, GOLD_L, 0)
    for i, (yy, ww) in enumerate([(1060, 520), (1120, 700), (1180, 900)]):   # nuvens em fitas que cortam o sol
        P(sky, [(780 - ww/2, yy), (780 + ww/2, yy - 6), (780 + ww/2 - 40, yy + 16), (780 - ww/2 + 30, yy + 20)], hx('#a8552f'), 0)
    for yy in (380, 520, 700):
        sky.reseed(yy)
        x = sky.rng.uniform(100, 600)
        P(sky, [(x, yy), (x + 520, yy - 10), (x + 470, yy + 12), (x + 40, yy + 16)], hx('#2a3762'), 0)
    sky_im = done(sky, W, H)

    far = C(W, H, 11)   # montanhas distantes, azul pálido (perspectiva atmosférica)
    pk = [(0, 1260), (120, 1080), (210, 1150), (340, 960), (470, 1130), (560, 1060), (700, 1240), (1300, 1250), (1300, 1500), (0, 1500)]
    P(far, pk, hx('#3f4f7a')); L(far, pk[:8], 2.0, hx('#2a3660'))
    # névoa dourada entre camadas
    P(far, [(0, 1250), (1300, 1240), (1300, 1290), (0, 1300)], hx('#6a5a62'), 0)
    far_im = done(far, W, H)

    mid = C(W, H, 12)   # morros com fileiras de ciprestes estilizados
    hill = [(0, 1380), (260, 1290), (520, 1330), (760, 1260), (1000, 1210), (1300, 1250), (1300, 1700), (0, 1700)]
    P(mid, hill, BLUE_M); L(mid, hill[:6], 3.0, BLUE_D)
    # faces iluminadas pelo sol (planos dourados duros)
    P(mid, [(520, 1330), (760, 1260), (700, 1330), (560, 1360)], hx('#6b5a4a'), 0)
    for i in range(16):
        mid.reseed(100 + i)
        tx = 40 + i*80 + mid.rng.uniform(-20, 20); ty = 1340 - 40*math.sin(i*0.6) + mid.rng.uniform(-10, 10)
        h = mid.rng.uniform(90, 150)
        tree = [(tx, ty - h), (tx + 16, ty - h*0.55), (tx + 12, ty), (tx - 12, ty), (tx - 16, ty - h*0.55)]
        P(mid, tree, BLUE_D, 0.3)
        P(mid, [(tx, ty - h), (tx - 16, ty - h*0.55), (tx - 12, ty), (tx - 4, ty)], hx('#3a3f55'), 0.2)
    # casa do pai: bloco anguloso no morro, janela acesa
    hs = [(940, 1200), (1080, 1196), (1086, 1110), (1010, 1086), (934, 1112)]
    P(mid, hs, BLUE_D); L(mid, hs + [hs[0]], 3.0, BLACK)
    P(mid, [(1010, 1086), (1086, 1110), (1080, 1196), (1040, 1196)], BLACK, 0.3)
    P(mid, [(964, 1140), (990, 1140), (990, 1172), (964, 1172)], GOLD_L, 0)
    mid_im = done(mid, W, H)

    near = C(W, H, 13)  # primeiro plano preto, estrada brilhando
    gr = [(0, 1560), (300, 1500), (640, 1470), (900, 1440), (1300, 1420), (1300, H), (0, H)]
    P(near, gr, BLACK)
    road = [(640, 1470), (700, 1468), (660, 1600), (760, 1800), (720, 2310), (420, 2310), (560, 1800), (600, 1600)]
    P(near, road, hx('#3a1a14'), 0.5)
    L(near, [(640, 1470), (600, 1600), (560, 1800), (420, 2310)], 3, RED_L, alpha=200)
    L(near, [(700, 1468), (660, 1600), (760, 1800), (720, 2310)], 2.5, GOLD_D, alpha=200)
    # pedras e capim em ticks
    for i in range(70):
        near.reseed(300 + i)
        x = near.rng.uniform(0, W); y = near.rng.uniform(1520, H)
        if 380 < x < 780: continue
        L(near, [(x, y), (x + near.rng.uniform(-6, 6), y - near.rng.uniform(10, 26))], 1.6, hx('#3a2a2a'))
    near_im = done(near, W, H)
    return dict(sky=sky_im, far=far_im, mid=mid_im, near=near_im)

def walker(step):
    """silhueta pequena do filho andando (2 poses)"""
    c = C(120, 260, 20)
    lean = 4
    body = [(46, 70), (74, 70), (80, 150), (70, 160), (50, 160), (40, 150)]
    P(c, body, BLACK, 0.3)
    P(c, [(48, 30), (72, 30), (76, 60), (60, 72), (44, 60)], BLACK, 0.3)       # cabeça
    P(c, [(40, 36), (80, 36), (86, 110), (34, 110)], BLACK, 0.3)               # manto/cabelo
    if step == 0:
        P(c, [(50, 150), (60, 150), (40, 250), (30, 250)], BLACK, 0.3); P(c, [(62, 150), (72, 150), (88, 248), (78, 250)], BLACK, 0.3)
    else:
        P(c, [(52, 150), (62, 150), (58, 250), (48, 250)], BLACK, 0.3); P(c, [(60, 150), (70, 150), (70, 250), (60, 250)], BLACK, 0.3)
    return done(c, 120, 260)

# ------------------------------------------------------------ PLANO 2: close do filho
def son_body():
    c = C(seed=30)
    # céu de fundo (fora de foco, depois desfocado)
    return c

def son_bg():
    c = C(seed=31)
    bands(c, 0, FH, [hx(x) for x in ['#141d38', '#2a2f52', '#5a2f34', '#8c2e1f', '#a8552f', '#8c2e1f', '#3a1a1e', '#0d0b0f']], seed=3, wave=10)
    P(c, [(0, 1500), (300, 1420), (700, 1460), (1080, 1380), (1080, FH), (0, FH)], BLACK, 0)
    return done(c).filter(ImageFilter.GaussianBlur(6))

def son_bust():
    c = C(seed=32)
    # pescoço comprido com tendões
    nk = [(480, 980), (600, 980), (618, 1240), (462, 1240)]
    P(c, nk, SKIN_MID)
    P(c, [(540, 980), (600, 980), (618, 1240), (556, 1240)], SKIN_SH, 0.3)
    P(c, [(480, 990), (600, 990), (590, 1060), (500, 1050)], BLACK, 0.3)          # sombra do queixo no pescoço
    L(c, [(512, 1080), (526, 1230)], 2.2, BLACK); L(c, [(574, 1080), (562, 1230)], 2.2, BLACK)
    L(c, nk[1:3], 3.2); L(c, [nk[0], nk[3]], 3.2)
    # ombros largos e ossudos sob o manto rasgado
    cl = [(110, FH), (140, 1420), (300, 1280), (462, 1230), (540, 1300), (618, 1230), (790, 1280), (950, 1420), (980, FH)]
    P(c, cl, RED)
    # dobras em planos de sombra preta e azul
    for f in ([(300, 1280), (420, 1330), (360, 1700), (220, 1900)], [(790, 1280), (700, 1360), (760, 1720), (900, 1910)],
              [(540, 1300), (590, 1460), (520, 1700), (560, 1920), (470, 1920), (470, 1600)]):
        P(c, f, RED_D, 0.6)
    P(c, [(618, 1230), (790, 1280), (950, 1420), (980, FH), (760, FH), (700, 1500)], BLACK, 0.6)   # lado sem luz
    # borda rasgada (zigue-zague) e corda
    zig = []
    for i in range(14):
        x = 150 + i*60
        zig.append((x, 1700 + (40 if i % 2 else 0) + c.rng.uniform(-14, 14)))
    L(c, zig, 2.4, BLACK)
    L(c, [(380, 1330), (540, 1380), (700, 1330)], 5, GOLD_D)
    L(c, cl, 4.2)
    # luz vermelha de recorte no ombro direito (sol atrás)
    L(c, [(790, 1280), (950, 1420), (980, 1700)], 7, RED_L, alpha=230)
    return done(c)

def son_head(up):
    """cabeça angulosa, magra; up=True quando ergue o rosto e a luz dourada pega os olhos"""
    c = C(seed=33)
    face = [(420, 700), (404, 840), (432, 930), (452, 1010), (520, 1082), (562, 1080), (628, 1004), (650, 924), (676, 834), (662, 700), (540, 660)]
    P(c, face, SKIN_MID)
    # planos de luz dourada (só quando ergue)
    if up:
        P(c, [(420, 700), (540, 660), (540, 760), (470, 800), (404, 840)], SKIN_LIT, 0.4)      # testa esq.
        P(c, [(404, 840), (470, 820), (500, 880), (432, 930)], SKIN_LIT, 0.4)                  # maçã do rosto
        P(c, [(520, 1082), (452, 1010), (500, 1000), (540, 1050)], SKIN_LIT, 0.4)              # queixo
    # metade direita em sombra azul, núcleos em preto
    P(c, [(540, 660), (662, 700), (676, 834), (650, 924), (628, 1004), (562, 1080), (552, 1000), (580, 900), (560, 760)], SKIN_SH, 0.4)
    for sock in ([(440, 780), (520, 770), (530, 820), (450, 826)], [(570, 772), (650, 784), (642, 830), (566, 822)]):
        P(c, sock, BLACK, 0.4)                                                                 # órbitas fundas
    P(c, [(432, 930), (470, 900), (480, 960), (452, 1010)], BLACK, 0.4)                        # bochecha cavada esq.
    P(c, [(650, 924), (612, 900), (604, 960), (628, 1004)], BLACK, 0.4)                        # bochecha cavada dir.
    # olhos
    if up:
        for ex in (486, 606):
            eye = [(ex - 26, 806), (ex, 794), (ex + 26, 804), (ex, 814)]
            P(c, eye, hx('#d9c7a0'), 0.2)
            c.d.ellipse([(ex - 6)*K, (800)*K, (ex + 6)*K, (812)*K], fill=BLACK + (255,))
            c.d.ellipse([(ex - 3)*K, (801)*K, (ex)*K, (804)*K], fill=GOLD_L + (255,))
    else:
        for ex in (486, 606):
            L(c, [(ex - 24, 812), (ex, 820), (ex + 24, 812)], 4, BLACK)                        # olhar baixo
    # sobrancelhas: cunhas pesadas
    P(c, [(430, 772), (526, 754), (528, 770), (444, 788)] if up else [(430, 780), (526, 770), (526, 784), (440, 794)], BLACK, 0.3)
    P(c, [(566, 754), (660, 772), (648, 788), (566, 770)] if up else [(566, 770), (660, 782), (650, 794), (566, 784)], BLACK, 0.3)
    # nariz longo e reto
    ns = [(532, 790), (520, 950), (540, 968), (566, 952), (552, 790)]
    P(c, ns, SKIN_MID, 0.3)
    P(c, [(552, 790), (566, 952), (540, 968), (548, 830)], SKIN_SH, 0.2)
    L(c, [(532, 800), (520, 950), (540, 968)], 2.6, GOLD if up else BLACK)
    P(c, [(512, 962), (568, 962), (560, 984), (520, 984)], BLACK, 0.3)
    # boca fina, barba por fazer
    L(c, [(500, 1018), (540, 1024), (580, 1014)], 3, BLACK)
    for i in range(40):
        c.reseed(400 + i)
        x = c.rng.uniform(450, 630); y = c.rng.uniform(990, 1070)
        L(c, [(x, y), (x + 1, y + 5)], 1.4, hx('#1b1f36'))
    # contorno
    L(c, face, 4.0)
    # cabelo em lâminas compridas (marca do filho): cai dos dois lados do rosto
    hair = [(372, 1080), (390, 900), (380, 760), (410, 600), (480, 520), (560, 506), (640, 530), (700, 610), (712, 760), (700, 900), (716, 1070),
            (664, 980), (676, 840), (650, 720), (600, 660), (540, 650), (470, 676), (430, 730), (420, 850), (436, 990)]
    P(c, hair, BLACK, 1.0)
    for k in range(9):                                       # mechas em fios de luz azul
        c.reseed(500 + k)
        x = c.rng.uniform(410, 680)
        L(c, [(x, 540 + c.rng.uniform(0, 30)), (x + c.rng.uniform(-30, 30), 700)], 1.6, BLUE_M)
    L(c, [(700, 610), (712, 760), (700, 900), (716, 1070)], 6, RED_L, alpha=230)    # luz de recorte vermelha
    L(c, [(640, 530), (700, 610)], 5, RED_L, alpha=200)
    if up:
        L(c, [(380, 760), (410, 600), (480, 520)], 4, GOLD, alpha=200)
    return done(c)

# ------------------------------------------------------------ PLANO 3: close do pai
def dad_bg():
    c = C(seed=40)
    bands(c, 0, FH, [hx(x) for x in ['#0f1730', '#16223f', '#2a2f52', '#6a3a3c', '#a8552f', '#c08a48', '#6a3a3c', '#16223f']], seed=5, wave=10)
    P(c, [(0, 0), (260, 0), (240, FH), (0, FH)], BLACK, 0)        # batente da porta, à esquerda
    P(c, [(900, 0), (1080, 0), (1080, FH), (920, FH)], BLACK, 0)
    return done(c).filter(ImageFilter.GaussianBlur(7))

def dad_bust():
    c = C(seed=41)
    # ombros enormes, manto azul profundo com barra vermelha e dourada
    m = [(0, FH), (40, 1380), (220, 1200), (420, 1150), (660, 1150), (860, 1200), (1040, 1380), (1080, FH)]
    P(c, m, BLUE)
    P(c, [(540, 1150), (660, 1150), (860, 1200), (1040, 1380), (1080, FH), (640, FH), (600, 1500)], BLACK, 0.6)  # lado sem luz
    P(c, [(40, 1380), (220, 1200), (300, 1230), (160, 1500), (100, FH), (0, FH)], hx('#3f5384'), 0.5)            # plano iluminado
    for f in ([(220, 1200), (330, 1300), (260, 1700)], [(860, 1200), (760, 1330), (820, 1760)]):
        L(c, f, 3.0, BLACK)
    trim = [(300, 1230), (420, 1380), (460, FH), (420, FH), (380, 1400), (270, 1260)]
    P(c, trim, RED); L(c, trim, 2.2)
    L(c, [(290, 1250), (400, 1390), (440, FH)], 3, GOLD, alpha=230)
    L(c, m, 4.4)
    L(c, [(40, 1380), (220, 1200), (420, 1150)], 6, GOLD_L, alpha=220)   # luz dourada de recorte no ombro esquerdo
    return done(c)

def dad_head(see):
    """rosto largo e anguloso, nariz adunco, órbitas fundas; see=True: reconhece o filho"""
    c = C(seed=42)
    face = [(390, 640), (372, 780), (392, 900), (430, 980), (650, 980), (690, 900), (706, 780), (688, 640), (540, 600)]
    P(c, face, SKIN_MID)
    P(c, [(390, 640), (540, 600), (530, 720), (450, 760), (372, 780)], SKIN_LIT, 0.4)        # testa iluminada
    P(c, [(372, 780), (450, 770), (470, 860), (392, 900)], SKIN_LIT, 0.4)                    # maçã esq.
    P(c, [(540, 600), (688, 640), (706, 780), (690, 900), (650, 980), (560, 980), (590, 840), (560, 720)], SKIN_SH, 0.4)
    # rugas angulosas (idade como estrutura)
    for ln in ([(420, 690), (520, 676)], [(430, 712), (510, 700)], [(574, 680), (660, 692)]):
        L(c, ln, 2.0, BLACK)
    # órbitas e olhos
    for ex, side in ((470, -1), (614, 1)):
        sock = [(ex - 52, 744), (ex + 44, 740), (ex + 40, 806), (ex - 48, 806)]
        P(c, sock, BLACK, 0.4)
        if see:
            eye = [(ex - 30, 776), (ex, 760), (ex + 30, 774), (ex, 792)]
            P(c, eye, hx('#dccaa2'), 0.2)
            c.d.ellipse([(ex - 6)*K, (770)*K, (ex + 6)*K, (782)*K], fill=BLACK + (255,))
            c.d.ellipse([(ex - 3)*K, (771)*K, (ex)*K, (774)*K], fill=GOLD_L + (255,))
        else:
            eye = [(ex - 26, 782), (ex, 774), (ex + 26, 782), (ex, 788)]
            P(c, eye, hx('#9a8a6a'), 0.2)
            L(c, [(ex - 28, 778), (ex, 772), (ex + 28, 778)], 4.5, BLACK)
        # bolsas empilhadas
        L(c, [(ex - 34, 818), (ex, 826), (ex + 30, 818)], 2.0, BLACK)
        L(c, [(ex - 28, 834), (ex, 842), (ex + 26, 834)], 1.6, hx('#2a1a14'))
    # sobrancelhas brancas e fartas em lâminas (sobem quando reconhece)
    lift = -26 if see else 0
    for x0, x1, s in ((410, 520, -1), (566, 676, 1)):
        br = [(x0, 734 + lift + (8 if s < 0 else -4)), (x1, 724 + lift + (-4 if s < 0 else 8)), (x1 - (10 if s < 0 else -10), 746 + lift), (x0 + 6, 752 + lift)]
        P(c, br, PAPER if s < 0 else hx('#8f8aa0'), 0.6)
        L(c, br + [br[0]], 1.6)
    # nariz adunco
    ns = [(526, 760), (510, 860), (494, 908), (520, 930), (566, 920), (578, 860), (558, 760)]
    P(c, ns, SKIN_MID, 0.3)
    P(c, [(526, 760), (510, 860), (494, 908), (512, 900), (532, 800)], SKIN_LIT, 0.2)
    P(c, [(558, 760), (578, 860), (566, 920), (544, 900)], SKIN_SH, 0.2)
    L(c, ns, 3.2)
    # barba enorme em lâminas: clara do lado da luz, azul e preta do outro
    beard = [(392, 880), (430, 980), (480, 1010), (540, 1000), (600, 1010), (650, 980), (690, 880), (720, 1000), (690, 1110), (640, 1180), (600, 1300),
             (560, 1220), (540, 1330), (512, 1220), (470, 1300), (440, 1180), (390, 1110), (362, 1000)]
    P(c, beard, hx('#cbbd9a'), 1.0)
    P(c, [(540, 1000), (600, 1010), (650, 980), (690, 880), (720, 1000), (690, 1110), (640, 1180), (600, 1300), (560, 1220), (540, 1330)], hx('#4a5478'), 1.0)
    for k in range(18):                                     # mechas em lâmina
        c.reseed(700 + k)
        x = c.rng.uniform(400, 690); y = c.rng.uniform(1010, 1120)
        L(c, [(x, y), (x + c.rng.uniform(-20, 20), y + c.rng.uniform(70, 150))], 1.8, hx('#2a2a3a') if x > 540 else hx('#8a7a5a'))
    L(c, beard + [beard[0]], 3.4)
    # bigode e boca (abre quando reconhece)
    if see:
        P(c, [(500, 958), (580, 958), (572, 1000), (508, 1000)], BLACK, 0.3)
    mus = [(452, 960), (540, 936), (628, 960), (600, 984), (540, 966), (480, 984)]
    P(c, mus, hx('#d6c8a4'), 0.5); L(c, mus + [mus[0]], 2.4)
    L(c, face, 4.2)
    # pano de cabeça em dobras angulosas, listrado
    cl = [(330, 1000), (340, 760), (380, 600), (470, 520), (610, 520), (700, 600), (740, 760), (760, 1000), (712, 1000), (700, 760), (660, 640),
          (540, 610), (420, 640), (380, 760), (370, 1000)]
    P(c, cl, hx('#c9b383'), 0.6)
    P(c, [(540, 520), (610, 520), (700, 600), (740, 760), (760, 1000), (712, 1000), (700, 760), (660, 640), (540, 610)], hx('#3a4670'), 0.6)
    for off in (16, 40):
        L(c, [(340 + off*0.3, 980), (350 + off*0.4, 760), (390 + off*0.6, 610 + off*0.6), (470, 520 + off), (610, 520 + off), (690, 600 + off*0.6), (730 - off*0.3, 760), (748 - off*0.3, 990)],
          5, RED, taper=0.05, alpha=230)
    L(c, cl + [cl[0]], 3.6)
    L(c, [(330, 1000), (340, 760), (380, 600), (470, 520)], 6, GOLD_L, alpha=220)   # luz dourada de recorte
    return done(c)

# ------------------------------------------------------------ PLANO 4: o pai corre diante do sol
def run_bg():
    W, H = 1500, FH
    c = C(W, H, 50)
    bands(c, 0, 1300, [hx(x) for x in ['#0f1730', '#1b2a4d', '#3a3a5e', '#6a3a3c', '#8c2e1f', '#a8552f', '#c08a48']], x1=W, seed=7)
    sun = c.ellipse_pts(760, 1080, 420, 420, 48)
    P(c, sun, GOLD_L, 0)
    for yy, ww in ((980, 700), (1060, 860), (1140, 980)):
        P(c, [(760 - ww/2, yy), (760 + ww/2, yy - 8), (760 + ww/2 - 50, yy + 18), (760 - ww/2 + 40, yy + 22)], hx('#c08a48'), 0)
    # crista do morro em preto, estrada
    ridge = [(0, 1330), (300, 1300), (700, 1290), (1100, 1300), (1500, 1320), (1500, H), (0, H)]
    P(c, ridge, BLACK, 0.5)
    L(c, [(0, 1330), (300, 1300), (700, 1290), (1100, 1300), (1500, 1320)], 4, GOLD_D, alpha=220)
    return done(c, W, H)

def limb(c, pts, w0, w1, col=BLACK):
    """membro em blocos de largura constante (coxa larga -> canela fina), juntas redondas"""
    for i in range(len(pts) - 1):
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]
        wa = w0 + (w1 - w0)*i/(len(pts) - 1); wb = w0 + (w1 - w0)*(i + 1)/(len(pts) - 1)
        dx, dy = x1 - x0, y1 - y0; ln = math.hypot(dx, dy) or 1
        nx, ny = -dy/ln, dx/ln
        P(c, [(x0 + nx*wa/2, y0 + ny*wa/2), (x1 + nx*wb/2, y1 + ny*wb/2), (x1 - nx*wb/2, y1 - ny*wb/2), (x0 - nx*wa/2, y0 - ny*wa/2)], col, 0.3)
        r = wb/2
        c.d.ellipse([(x1 - r)*K, (y1 - r)*K, (x1 + r)*K, (y1 + r)*K], fill=col + (255,))

def runner(phase, t):
    """silhueta do pai correndo para a esquerda: corpo inclinado, manto e pano de cabeça voando"""
    c = C(800, 900, 60)
    w = math.sin(t*14); w2 = math.sin(t*14 + 1.3)
    # manto: lâminas grandes voando pra trás
    mant = [(410, 160), (490, 190), (590 + 15*w, 200), (680 + 20*w, 230 - 20*w), (620 + 15*w, 280), (690 + 20*w2, 340 + 15*w2), (580, 360), (500, 420), (460, 300)]
    P(c, mant, BLACK, 0.6)
    # tronco largo
    torso = [(330, 230), (460, 220), (500, 300), (480, 470), (360, 480), (310, 400)]
    P(c, torso, BLACK, 0.4)
    # cabeça com pano caindo pra trás e barba em lâmina pra frente
    head = [(300, 140), (380, 110), (430, 150), (430, 240), (330, 250), (290, 200)]
    P(c, head, BLACK, 0.4)
    cloth = [(310, 126), (390, 100), (440, 130), (510 + 15*w2, 160), (480, 190), (530 + 18*w, 220), (440, 240)]
    P(c, cloth, BLACK, 0.5)
    beard = [(286, 196), (336, 250), (300, 330), (262, 300), (250, 240)]
    P(c, beard, BLACK, 0.5)
    poses = {
        0: dict(fl=[(360, 460), (250, 600), (150, 790)], bl=[(450, 460), (580, 600), (720, 700)], fa=[(350, 260), (250, 360), (190, 320)], ba=[(450, 260), (560, 360), (620, 330)]),
        1: dict(fl=[(380, 460), (340, 630), (330, 810)], bl=[(440, 460), (500, 610), (430, 720)], fa=[(360, 260), (320, 380), (280, 420)], ba=[(440, 260), (470, 380), (510, 420)]),
        2: dict(fl=[(440, 460), (560, 610), (690, 760)], bl=[(360, 460), (270, 600), (200, 720)], fa=[(440, 260), (550, 350), (610, 340)], ba=[(350, 260), (260, 360), (210, 330)]),
    }
    p = poses[phase]
    for lm, w0, w1 in ((p['bl'], 62, 34), (p['ba'], 40, 26), (p['fl'], 64, 36), (p['fa'], 42, 28)):
        limb(c, lm, w0, w1)
    for foot in (p['fl'][-1], p['bl'][-1]):
        P(c, [(foot[0] - 40, foot[1] - 12), (foot[0] + 20, foot[1] - 16), (foot[0] + 24, foot[1] + 10), (foot[0] - 42, foot[1] + 10)], BLACK, 0.3)
    im = done(c, 800, 900).rotate(10, resample=Image.BICUBIC, center=(400, 780))   # inclinado pra frente
    return rim(im, GOLD_L, width=5, alpha=235, dx=5, dy=-4)

def son_far():
    c = C(80, 180, 61)
    P(c, [(30, 20), (50, 20), (54, 50), (60, 120), (56, 178), (24, 178), (20, 120), (26, 50)], BLACK, 0.3)
    return rim(done(c, 80, 180), GOLD_L, 2, 200, 2, -1)

# ------------------------------------------------------------ câmera, acabamento e legenda
def cam(img, z, cx, cy):
    """mostra a região centrada em (cx, cy) da camada com zoom z, no tamanho do quadro"""
    a = 1/z
    return img.transform((FW, FH), Image.AFFINE, (a, 0, cx - FW/2*a, 0, a, cy - FH/2*a), resample=Image.BICUBIC)

def spring(t, k=9.0, w=18.0):
    if t <= 0: return 0.0
    return 1 - math.exp(-k*t)*math.cos(w*t)
def ease(x): x = min(max(x, 0), 1); return x*x*(3 - 2*x)

_cache = {}
def paper():
    if 'p' not in _cache:
        rng = np.random.default_rng(9)
        low = np.asarray(Image.fromarray((rng.normal(0, 1, (48, 27))*40 + 128).clip(0, 255).astype(np.uint8)).resize((FW, FH), Image.BICUBIC)).astype(np.float32)/255 - 0.5
        fib = rng.normal(0, 1, (FH, FW)).astype(np.float32)
        fib = np.asarray(Image.fromarray(((fib*30) + 128).clip(0, 255).astype(np.uint8)).filter(ImageFilter.BoxBlur(1)).resize((FW, FH))).astype(np.float32)/255 - 0.5
        streak = np.asarray(Image.fromarray(((rng.normal(0, 1, (FH, FW // 12))*40) + 128).clip(0, 255).astype(np.uint8)).resize((FW, FH), Image.BILINEAR)).astype(np.float32)/255 - 0.5
        _cache['p'] = (1 + 0.06*low + 0.05*fib + 0.025*streak)[..., None]
        yy, xx = np.mgrid[0:FH, 0:FW].astype(np.float32)
        r = np.sqrt(((xx - FW/2)/(FW/2))**2 + ((yy - FH/2)/(FH/2))**2)
        _cache['v'] = (1 - 0.38*np.clip(r - 0.45, 0, 1)**1.4)[..., None]
    return _cache['p'], _cache['v']

def finish(img, f):
    img = img.filter(ImageFilter.GaussianBlur(0.7)).filter(ImageFilter.UnsharpMask(radius=3, percent=70, threshold=0))
    a = np.asarray(img).astype(np.float32)/255
    pap, vig = paper()
    a = a*pap
    # bloom só no dourado mais claro
    br = np.clip(a.mean(axis=2, keepdims=True) - 0.62, 0, 1)/0.38
    bl = np.asarray(Image.fromarray((br[..., 0]*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(22))).astype(np.float32)[..., None]/255
    a = a + bl*np.array([0.20, 0.13, 0.05], np.float32)
    # pretos de tinta (não digitais), leve tom quente no meio
    lift = np.array([0.05, 0.035, 0.035], np.float32)
    a = lift + a*(1 - lift)
    a *= vig
    a += np.random.default_rng(f).normal(0, 0.014, (FH, FW, 1)).astype(np.float32)
    return Image.fromarray((np.clip(a, 0, 1)*255).astype(np.uint8))

CAPS = [(0.15, 2.6, 'QUANDO O RAPAZ', 'AINDA ESTAVA LONGE'), (2.75, 5.1, 'DE CASA,', ''), (5.35, 7.5, 'O PAI O AVISTOU.', ''),
        (7.7, 8.9, 'E, COM MUITA PENA', 'DO FILHO,'), (8.95, 10.0, 'CORREU.', '')]

def caption(img, t):
    for t0, t1, l1, l2 in CAPS:
        if t0 <= t < t1:
            a = min(1, (t - t0)/0.18)*min(1, (t1 - t)/0.12)
            lay = Image.new('RGBA', (FW, FH), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
            big = l1 == 'CORREU.'
            font = ImageFont.truetype(CINZEL, 120 if big else 66)
            for k, line in enumerate([l1, l2]):
                if not line: continue
                y = (1540 if not big else 1480) + k*86
                d.text((FW/2, y), line, font=font, fill=GOLD_L + (int(255*a),), anchor='mm',
                       stroke_width=4, stroke_fill=BLACK + (int(230*a),))
            out = img.convert('RGBA'); out.alpha_composite(lay)
            img = out.convert('RGB')
    # crédito discreto
    return img

# ------------------------------------------------------------ quadros
def assets():
    import pickle
    p = os.path.join(OUT, 'brut_assets.pkl')
    if os.path.exists(p): return pickle.load(open(p, 'rb'))
    A = dict(p1=p1_layers(), walk=[walker(0), walker(1)], son_bg=son_bg(), son_bust=son_bust(),
             son_down=son_head(False), son_up=son_head(True), dad_bg=dad_bg(), dad_bust=dad_bust(),
             dad_calm=dad_head(False), dad_see=dad_head(True), run_bg=run_bg(), run=[runner(i, 0) for i in range(3)],
             son_far=son_far())
    pickle.dump(A, open(p, 'wb'))
    return A

def frame(f, A):
    t = f/FPS
    fr = Image.new('RGBA', (FW, FH), BLACK + (255,))
    if t < 2.6:                                                    # PLANO 1
        u = t/2.6
        z = 1.0 + 0.07*ease(u); cx = 650 - 20*u; cy = 1155 + 10*u
        L1 = A['p1']
        for name, par in (('sky', 0.3), ('far', 0.5), ('mid', 0.75)):
            fr.alpha_composite(cam(L1[name], 1 + (z - 1)*par, 650 + (cx - 650)*par, 1155 + (cy - 1155)*par))
        # filho pequeno subindo a estrada (passo a 4 qps), com sombra comprida
        wk = A['walk'][(f//4) % 2]
        lay = L1['near'].copy()
        wx, wy = int(560 + 30*u), int(1640 - 80*u)
        sh = Image.new('RGBA', (40, 240), BLACK + (160,)).rotate(-30, expand=True)
        lay.alpha_composite(sh, (wx - 10, wy + 160))
        lay.alpha_composite(wk, (wx, wy))
        fr.alpha_composite(cam(lay, z, cx, cy))
        # brasas/poeira dourada subindo (vida no fundo)
        d = ImageDraw.Draw(fr)
        for i in range(30):
            r = random.Random(i)
            x = (r.uniform(0, FW) + t*20) % FW; y = (r.uniform(0, FH) - t*r.uniform(30, 70)) % FH
            d.ellipse([x, y, x + 3, y + 3], fill=GOLD_L + (120,))
    elif t < 5.2:                                                  # PLANO 2
        u = (t - 2.6)/2.6
        z = 1.34 + 0.06*u
        fr.alpha_composite(cam(A['son_bg'], 1 + (z - 1)*0.4, FW/2 - 30*u, FH/2))
        up = t >= 3.7
        k = spring(t - 3.7, 10, 20) if up else 0
        body = cam(A['son_bust'], z, FW/2, 1010 + 10*math.sin(t*3))
        fr.alpha_composite(body)
        hd = A['son_up'] if up else A['son_down']
        # cabeça presa ao pescoço: só gira um pouco em torno da base do queixo
        ang = (8*(1 - k)) if up else 8 + 1.5*math.sin(t*2)
        hd2 = hd.rotate(ang, resample=Image.BICUBIC, center=(540, 1060))
        fr.alpha_composite(cam(hd2, z*(1 + 0.02*k), FW/2, 1010 - 60 + 10*math.sin(t*3)))
    elif t < 7.6:                                                  # PLANO 3
        u = (t - 5.2)/2.4
        see = t >= 6.0
        k = spring(t - 6.0, 10, 22) if see else 0
        z = 1.12 + 0.06*ease(u) + 0.08*k
        fr.alpha_composite(cam(A['dad_bg'], 1 + (z - 1)*0.4, FW/2, FH/2))
        breath = 5*math.sin(t*2.2)
        fr.alpha_composite(cam(A['dad_bust'], z, FW/2, 1000 + breath*0.5))
        hd = A['dad_see'] if see else A['dad_calm']
        ang = -3*k + (1 - k)*1.2*math.sin(t*1.7)
        hd2 = hd.rotate(ang, resample=Image.BICUBIC, center=(540, 1150))
        fr.alpha_composite(cam(hd2, z, FW/2, 1000 + breath*0.5 - 6*k))
    else:                                                          # PLANO 4
        u = (t - 7.6)/2.4
        bg = A['run_bg']
        cx = 830 - 160*u
        fr.alpha_composite(cam(bg, 1.0, cx, FH/2))
        phase = [0, 1, 2, 1][(f//4) % 4]
        rn = runner(phase, t)
        x = int(860 - 520*u - (cx - FW/2)); y = 1300 - 700 + int(10*abs(math.sin(t*12)))
        fr.alpha_composite(rn, (x - 400, y - 135))
        sf = A['son_far']
        fr.alpha_composite(sf, (int(40 - (cx - 830)*0.0), 1300 - 170))
        # poeira dos pés
        d = ImageDraw.Draw(fr)
        for i in range(14):
            r = random.Random(100 + i)
            age = (t*3 + r.random()) % 1
            px = x + 120 + age*160 + r.uniform(-20, 20); py = 1290 - age*40 + r.uniform(-10, 10)
            d.ellipse([px, py, px + 10*(1 - age) + 2, py + 6*(1 - age) + 2], fill=GOLD_D + (int(180*(1 - age)),))
    img = finish(fr.convert('RGB'), f)
    return caption(img, t)

def main():
    A = assets()
    if sys.argv[1] == 'still':
        for ts in sys.argv[2:]:
            frame(int(float(ts)*FPS), A).save(os.path.join(OUT, f'b_still_{ts}.png'))
        return
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    os.makedirs(os.path.join(OUT, 'bframes'), exist_ok=True)
    for f in range(lo, hi):
        frame(f, A).save(os.path.join(OUT, f'bframes/{f:04d}.png'), compress_level=1)

if __name__ == '__main__':
    main()
