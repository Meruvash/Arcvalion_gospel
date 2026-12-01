"""Mescla pedida pelo editor (01/12/2026): ROSTO no traço do "estilo referência v2" (ref2.py: sombra preta sólida,
olho amendoado de pálpebra pesada, sardas, lábio salmão, cabelo em mechas) dentro do CENÁRIO no estilo "cartum de
contorno grosso" (cartum.py: parede de pedra, janela com o Nilo, cortina, coluna, mesa, copo de prata).
Só uma imagem de teste, em 16:9. Uso: python3 mescla.py -> cartum/mescla_jose_governador.png"""
import os
import numpy as np
from PIL import Image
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
    R.freckles(c, cx, top + 405*s, 145*s, 42*s, 55, seed=4)
    fill(c, [P(-70, 600), P(0, 618), P(70, 600), P(40, 636), P(0, 640), P(-40, 636)], R.SKIN_SH)       # sombra do queixo
    L(c, face, 6.0, closed=True)
    L(c, [P(-30, 596), P(0, 604), P(30, 596)], 1.4)                                                    # covinha do queixo
    # sobrancelhas, olhos de pálpebra pesada, nariz com mancha preta
    R.brow(c, [P(-150, 270), P(-100, 254), P(-40, 264)], 17*s, R.HAIR_J, 1)
    R.brow(c, [P(40, 264), P(100, 252), P(152, 266)], 17*s, R.HAIR_J, 2)
    R.eye(c, cx - 88*s, top + 320*s, 48*s, 21*s, R.IRIS_J, -1, lid=0.46, look=olhar)
    R.eye(c, cx + 88*s, top + 320*s, 48*s, 21*s, R.IRIS_J, 1, lid=0.46, look=olhar)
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
    # cabelo curto, escuro, penteado para o lado em mechas
    cap = [P(-196, 330), P(-204, 200), P(-160, 60), P(-60, 0), P(60, -4), P(170, 50), P(208, 190), P(194, 330),
           P(176, 220), P(140, 150), P(40, 120), P(-60, 128), P(-150, 160), P(-178, 230)]
    fill(c, cap, R.HAIR_J); L(c, cap, 5.5, closed=True)
    for k in range(8):
        x0 = -170 + k*46
        R.hair_clump(c, P(x0, 20 + abs(x0)*0.15), P(x0 + 60, 150 + abs(x0 + 60)*0.2), 70*s, R.HAIR_J, 4, bend=-14, seed=60 + k)
    for k in range(5):
        x0 = -120 + k*55
        L(c, [P(x0, 40), P(x0 + 40, 90), P(x0 + 70, 140)], 1.4, col=R.HAIR_JL)

def luz_quente(fig):
    """a mesma luz âmbar do cenário sobre o rosto (sem o contorno de luz, que virava auréola de figurinha)"""
    a = np.asarray(fig).astype(np.float32)
    a[..., 0] *= 1.0; a[..., 1] *= 0.90; a[..., 2] *= 0.74
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

def main():
    t = CT.Tela()
    CT.cenario(t)
    CT.jose(t, cabeca=False)                           # corpo, colar e pingente do cartum
    cen = t.final()                                    # cenário + corpo, em 1920x1080
    c = Canvas(CT.W, CT.H, seed=3)
    jose_rosto(c, 800, 40, s=0.80)
    rosto = luz_quente(c.finish(1.0))
    cen.alpha_composite(rosto)
    t2 = CT.Tela()
    CT.mesa_e_objetos(t2)                              # mesa, copo e mãos por cima de tudo
    cen.alpha_composite(t2.final())
    img = CT.acabamento(cen)
    CT.legenda(img, ['Eles', 'não', 'o', 'reconheceram.'], {'reconheceram'})
    p = os.path.join(CT.OUT, 'cartum', 'mescla_jose_governador.png'); img.save(p); print(p)

if __name__ == '__main__':
    main()
