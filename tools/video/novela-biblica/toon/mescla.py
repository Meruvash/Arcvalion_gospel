"""Mescla pedida pelo editor (01/12/2026): ROSTO no traço do "estilo referência v2" (ref2.py: sombra preta sólida,
olho amendoado de pálpebra pesada, sardas, lábio salmão, cabelo em mechas) dentro do CENÁRIO no estilo "cartum de
contorno grosso" (cartum.py: parede de pedra, janela com o Nilo, cortina, coluna, mesa, copo de prata).
Só uma imagem de teste, em 16:9. Uso: python3 mescla.py -> cartum/mescla_jose_governador.png"""
import math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import cartum as CT
import ref2 as R
from kit import Canvas, K

# a pele do corpo e das mãos (cartum) passa a ser a pele do ref2, para o rosto e as mãos combinarem
quente = lambda c: (int(c[0]), int(c[1]*0.90), int(c[2]*0.74))          # a mesma luz âmbar aplicada ao rosto
CT.PELE, CT.PELE_S, CT.PELE_L = quente(R.SKIN), quente(R.SKIN_SH), quente(R.SKIN_HI)

def jose_rosto(c, cx, top, s=1.0, olhar=-0.2):
    """José adulto no Egito, de barba feita (Gênesis 41:14), no traço do ref2"""
    P = lambda x, y: (cx + x*s, top + y*s)
    L, fill, shade_in = R.L, R.fill, R.shade_in
    # pescoço com a sombra preta sólida sob o queixo
    neck = [P(-100, 540), P(100, 540), P(106, 690), P(-106, 690)]
    fill(c, neck, R.SKIN, smooth=False)
    shade_in(c, neck, [P(20, 540), P(140, 540), P(140, 700), P(40, 700)], R.SKIN_SH)
    fill(c, [P(-96, 590), P(-20, 680), P(60, 690), P(112, 630), P(112, 540), P(-60, 540)], R.BLK, smooth=False)
    L(c, [P(-100, 560), P(-106, 690)], 5.0); L(c, [P(100, 560), P(106, 690)], 5.0)
    # orelhas (o cabelo curto deixa as orelhas à mostra)
    for sg in (-1, 1):
        e = [P(sg*176, 300), P(sg*214, 290), P(sg*228, 350), P(sg*212, 420), P(sg*178, 440)]
        fill(c, e, R.SKIN if sg < 0 else R.SKIN_SH); L(c, e, 5.0, closed=True)
        L(c, [P(sg*190, 320), P(sg*210, 352), P(sg*196, 400)], 1.6)
    # rosto anguloso, queixo quadrado de quem fez a barba
    face = [P(-150, 120), P(-184, 230), P(-188, 360), P(-170, 470), P(-128, 560), P(-70, 620), P(0, 636), P(70, 620),
            P(128, 560), P(170, 470), P(188, 360), P(184, 230), P(150, 120), P(0, 70)]
    fill(c, face, R.SKIN)
    shade_in(c, face, [P(60, 60), P(260, 60), P(260, 700), P(70, 700), P(120, 470), P(90, 330)], R.SKIN_SH)
    fill(c, [P(-150, 380), P(-110, 372), P(-104, 392), P(-146, 400)], R.SKIN_HI)
    for sgn, col in ((-1, R.BLUSH), (1, (208, 112, 138))):
        c.poly(c.ellipse_pts(cx + sgn*112*s, top + 432*s, 34*s, 24*s, 14), col, jitter=0)
    R.freckles(c, cx, top + 405*s, 140*s, 38*s, 38, seed=4)
    fill(c, [P(-70, 600), P(0, 618), P(70, 600), P(40, 636), P(0, 640), P(-40, 636)], R.SKIN_SH)       # sombra do queixo
    L(c, face, 6.0, closed=True)
    L(c, [P(-30, 596), P(0, 604), P(30, 596)], 1.4)                                                    # covinha do queixo
    # sobrancelhas, olhos de pálpebra pesada, nariz com mancha preta
    R.brow(c, [P(-150, 270), P(-100, 254), P(-40, 264)], 17*s, R.HAIR_J, 1)
    R.brow(c, [P(40, 264), P(100, 252), P(152, 266)], 17*s, R.HAIR_J, 2)
    R.eye(c, cx - 88*s, top + 320*s, 48*s, 21*s, R.IRIS_J, -1, lid=0.46, look=olhar)
    R.eye(c, cx + 88*s, top + 320*s, 48*s, 21*s, R.IRIS_J, 1, lid=0.46, look=olhar)
    for sg in (-1, 1):                                              # olhos marejados: brilho na pálpebra de baixo
        c.ink([P(sg*88 - 30, 338), P(sg*88, 343), P(sg*88 + 30, 336)], 2.6*s, (236, 244, 255), taper=0.3)
    fill(c, [P(14, 300), P(30, 420), P(58, 470), P(40, 488), P(18, 470), P(12, 380)], R.BLK)
    L(c, [P(-6, 300), P(-16, 420), P(-40, 468), P(-30, 488)], 2.0)
    L(c, [P(-34, 486), P(-10, 496), P(10, 494), P(36, 488)], 2.4)
    c.d.ellipse([P(-30, 478)[0]*K, P(-30, 478)[1]*K, P(-14, 486)[0]*K, P(-14, 486)[1]*K], fill=R.BLK + (255,))
    # boca fechada, séria: lábio de cima em traço, lábio de baixo salmão
    ly = 548
    L(c, [P(-46, ly), P(-14, ly - 6), P(0, ly - 3), P(14, ly - 6), P(46, ly)], 3.0)
    lo = [P(-36, ly + 4), P(0, ly + 2), P(36, ly + 4), P(20, ly + 22), P(-20, ly + 22)]
    fill(c, lo, R.LIP); L(c, lo[2:] + [lo[0]], 1.6)
    L(c, [P(-60, ly - 34), P(-48, ly - 8)], 1.4); L(c, [P(60, ly - 34), P(48, ly - 8)], 1.4)          # vincos do nariz à boca
    # cabelo curto e escuro, repartido de lado e penteado para trás (barba feita e cabelo de corte egípcio)
    cap = [P(-198, 330), P(-208, 200), P(-170, 70), P(-70, 6), P(60, 0), P(170, 46), P(210, 180), P(196, 330),
           P(180, 236), P(150, 168), P(80, 132), P(-40, 128), P(-130, 150), P(-176, 220)]
    fill(c, cap, R.HAIR_J)
    for k, (tx, ty, w) in enumerate(((-196, 220, 70), (-180, 150, 80), (-140, 100, 80))):       # lado esquerdo, para trás
        R.hair_clump(c, P(-70, 30 + k*8), P(tx, ty), w*s, R.HAIR_J, 4, bend=18, seed=70 + k)
    for k, (tx, ty, w) in enumerate(((200, 230, 80), (190, 150, 90), (150, 96, 90), (90, 60, 80))):  # lado direito, para trás
        R.hair_clump(c, P(-60, 26 + k*10), P(tx, ty), w*s, R.HAIR_J, 5, bend=-26, seed=80 + k)
    R.hair_clump(c, P(-50, 40), P(110, 140), 70*s, R.HAIR_J, 4, bend=-20, seed=90)                 # topete que cai de lado
    L(c, [P(-198, 330), P(-208, 200), P(-170, 70), P(-70, 6), P(60, 0), P(170, 46), P(210, 180), P(196, 330)], 5.5)
    L(c, [P(196, 330), P(180, 236), P(150, 168), P(110, 140)], 3.0)
    L(c, [P(-198, 330), P(-176, 220), P(-130, 150), P(-40, 128)], 3.0)
    for k in range(5):
        x0 = -40 + k*40
        L(c, [P(x0, 36), P(x0 + 60, 70), P(x0 + 110, 120)], 1.6, col=R.HAIR_JL)
    L(c, [P(-62, 20), P(-56, 60)], 2.0)                                                              # risca

def luz_quente(fig):
    """a mesma luz âmbar do cenário sobre o rosto (sem o contorno de luz, que virava auréola de figurinha)"""
    a = np.asarray(fig).astype(np.float32)
    a[..., 0] *= 1.0; a[..., 1] *= 0.90; a[..., 2] *= 0.74
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

def sombra_na_parede(t, cx=800):
    """a sombra de José na parede, para a esquerda (a luz vem da janela)"""
    m = Image.new('L', t.img.size, 0); d = ImageDraw.Draw(m); S = CT.S
    d.ellipse([(cx - 330)*S, 70*S, (cx - 60)*S, 470*S], fill=120)
    d.polygon([((cx - 520)*S, 900*S), ((cx - 470)*S, 560*S), ((cx - 260)*S, 480*S), ((cx - 40)*S, 560*S), ((cx - 40)*S, 900*S)], fill=120)
    m = m.filter(ImageFilter.GaussianBlur(26*S))
    t.img.paste(Image.new('RGBA', t.img.size, (96, 46, 22, 255)), (0, 0), m)

def raios(img):
    """feixes de luz da janela e poeira dourada no ar"""
    lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for k, (a, b) in enumerate(((1200, 1320), (1380, 1480), (1560, 1650))):
        d.polygon([(a, 100), (b, 100), (b - 520, 860), (a - 640, 860)], fill=(255, 214, 150, 34))
    lay = lay.filter(ImageFilter.GaussianBlur(30))
    rng = np.random.default_rng(5); d = ImageDraw.Draw(lay)
    for k in range(70):
        x, y = rng.uniform(600, 1700), rng.uniform(120, 820); r = rng.uniform(1.5, 3.5)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 236, 190, int(rng.uniform(90, 200))))
    img.alpha_composite(lay)

def colar(t, cx=800):
    """colar largo egípcio com fileiras de contas e pingentes, e o pingente de ouro"""
    O, OS = CT.OURO, CT.OURO_S
    base = [(cx - 196, 590), (cx - 110, 560), (cx, 552), (cx + 110, 560), (cx + 196, 590), (cx + 160, 664), (cx, 700), (cx - 160, 664)]
    t.forma(base, O, sombra=([(cx - 196, 590), (cx - 160, 664), (cx, 700), (cx - 10, 676), (cx - 140, 636)], OS))
    for k, cor in enumerate(((44, 96, 160), (198, 58, 40), (30, 140, 130))):
        f = 0.25 + k*0.25
        arc = CT.catmull([(cx - 186 + 26*f, 592 + 60*f), (cx - 96, 578 + 88*f), (cx, 576 + 100*f), (cx + 96, 578 + 88*f), (cx + 186 - 26*f, 592 + 60*f)], closed=False, n=10)
        for q in arc[::2]:
            t.elipse(q[0], q[1], 7, 7, cor, contorno=2)
    for q in CT.catmull([(cx - 160, 664), (cx - 90, 690), (cx, 702), (cx + 90, 690), (cx + 160, 664)], closed=False, n=8)[::2]:
        t.forma([(q[0] - 8, q[1] - 2), (q[0] + 8, q[1] - 2), (q[0], q[1] + 22)], (44, 96, 160), contorno=3)
    t.linha([(cx - 110, 560), (cx, 552), (cx + 110, 560)], w=5)

def bracos_e_maos(t, cx=800):
    """antebraços de linho apoiados na mesa e mãos entrelaçadas (o anel de sinete do rei na direita)"""
    P_, PS = CT.PELE, CT.PELE_S
    for k in (-1, 1):
        t.forma([(cx + k*300, 760), (cx + k*360, 860), (cx + k*150, 940), (cx + k*80, 880), (cx + k*200, 800)], CT.LINHO,
                sombra=([(cx + k*360, 860), (cx + k*150, 940), (cx + k*130, 905), (cx + k*330, 830)], CT.LINHO_S))
        t.linha([(cx + k*260, 830), (cx + k*170, 880)], w=3)
        t.forma([(cx + k*150, 870), (cx + k*96, 860), (cx + k*80, 900), (cx + k*120, 930), (cx + k*160, 918)], P_)   # pulsos
    hands = [(cx - 110, 880), (cx - 70, 846), (cx, 836), (cx + 70, 846), (cx + 110, 880), (cx + 90, 930), (cx, 946), (cx - 90, 930)]
    t.forma(hands, P_, sombra=([(cx - 110, 900), (cx + 110, 900), (cx + 90, 930), (cx, 946), (cx - 90, 930)], PS))
    for k in range(4):                                       # dedos entrelaçados: nós alternados
        x = cx - 66 + k*44
        t.linha([(x, 852), (x + 6, 884), (x + 2, 918)], w=3)
        t.forma([(x + 6, 856), (x + 30, 852), (x + 32, 880), (x + 10, 884)], CT.PELE_L, contorno=0)
    t.linha([(cx - 40, 846), (cx - 6, 830), (cx + 30, 834)], w=4)                            # polegares cruzados por cima
    t.forma([(cx + 60, 900), (cx + 84, 896), (cx + 86, 914), (cx + 62, 918)], CT.OURO, contorno=4)

def feixe(t, x=1040, y=930):
    """um feixe de trigo deitado na mesa (lembra o sonho dos feixes, Gênesis 37:7)"""
    PALHA, PALHA_S, ESPIGA, ESPIGA_S = (214, 168, 74), (168, 120, 44), (236, 190, 86), (190, 140, 52)
    t.forma([(x, y - 18), (x + 250, y - 60), (x + 262, y - 4), (x + 6, y + 22)], PALHA,
            sombra=([(x, y + 4), (x + 262, y - 24), (x + 262, y - 4), (x + 6, y + 22)], PALHA_S))
    for k in range(6):
        t.linha([(x + 10, y - 12 + k*6), (x + 250, y - 54 + k*9)], w=2, cor=(140, 96, 34))
    for k, a in enumerate((-0.5, -0.3, -0.12, 0.05, 0.22, 0.4)):
        hx, hy = x + 250, y - 34 + k*5
        ex, ey = hx + 90*math.cos(a), hy + 90*math.sin(a)
        nx, ny = -math.sin(a)*14, math.cos(a)*14
        t.forma([(hx, hy), (hx + (ex - hx)*0.5 + nx, hy + (ey - hy)*0.5 + ny), (ex, ey), (hx + (ex - hx)*0.5 - nx, hy + (ey - hy)*0.5 - ny)],
                ESPIGA, contorno=4)
        for q in range(3):
            f = 0.3 + q*0.2
            t.linha([(hx + (ex - hx)*f - nx*0.6, hy + (ey - hy)*f - ny*0.6), (hx + (ex - hx)*f + nx*0.6, hy + (ey - hy)*f + ny*0.6)], w=2, cor=ESPIGA_S)
    t.forma([(x + 110, y - 52), (x + 136, y - 58), (x + 146, y + 12), (x + 120, y + 18)], (150, 52, 34), contorno=4)

def main():
    t = CT.Tela()
    CT.cenario(t)
    sombra_na_parede(t)
    CT.jose(t, cabeca=False)                           # tronco de linho do cartum
    colar(t)
    cen = t.final()
    raios(cen)
    c = Canvas(CT.W, CT.H, seed=3)
    jose_rosto(c, 800, 40, s=0.80, olhar=-0.35)
    cen.alpha_composite(luz_quente(c.finish(1.0)))
    t2 = CT.Tela()
    CT.mesa_e_objetos(t2, maos=False)
    feixe(t2)
    bracos_e_maos(t2)
    cen.alpha_composite(t2.final())
    img = CT.acabamento(cen)
    CT.legenda(img, ['Eles', 'não', 'o', 'reconheceram.'], {'reconheceram'})
    p = os.path.join(CT.OUT, 'cartum', 'mescla_jose_governador.png'); img.save(p); print(p)

if __name__ == '__main__':
    main()
