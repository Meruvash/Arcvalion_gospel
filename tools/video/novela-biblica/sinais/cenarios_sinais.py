"""Cenários de "Os 7 sinais de Jesus" no estilo cartum de contorno grosso (o mesmo de jose/cenarios.py), 1920x1080.
Uso: python3 cenarios.py -> ficha_cenarios.png (conferência)"""
import math, os, sys
import numpy as np
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'jose'))
sys.path.insert(0, os.path.join(HERE, '..', 'toon'))
import cartum as CT
from cartum import Tela, W, H
import cenarios as JC
from cenarios import grad, brilho, morros, palmeira, ovelha
INK = CT.INK
PEDRA, PEDRA_S = (214, 196, 160), (176, 156, 120)

def parede_pedra(t, y1=860, base=(196, 170, 130), seed=3, bloco=(150, 64)):
    r = np.random.default_rng(seed); S = CT.S; bw, bh = bloco
    t.ret(0, 0, W, y1, base, contorno=0)
    for row, y in enumerate(range(-20, y1, bh)):
        off = 0 if row % 2 else bw//2
        for x in range(-bw + off, W, bw):
            v = r.uniform(-14, 14); c = tuple(int(min(255, max(0, q + v))) for q in base)
            t.d.rounded_rectangle([(x + 3)*S, (y + 3)*S, (x + bw - 3)*S, (y + bh - 3)*S], radius=6*S, fill=c)
            t.d.rounded_rectangle([x*S, y*S, (x + bw)*S, (y + bh)*S], radius=6*S, outline=tuple(int(q*0.6) for q in base), width=int(3*S))

def chao(t, y, cor, sombra=None):
    t.forma([(-40, y), (W + 40, y - 10), (W + 40, H + 40), (-40, H + 40)], cor, suave=False,
            sombra=([(-40, y + 200), (W + 40, y + 190), (W + 40, H + 40), (-40, H + 40)], sombra or tuple(int(v*0.85) for v in cor)))

def lamparina(t, x, y, e=1.0, acesa=True):
    if acesa: brilho(t, x, y - 30*e, 140*e, (255, 190, 90), 0.55)
    t.forma([(x - 40*e, y), (x - 20*e, y - 26*e), (x + 30*e, y - 26*e), (x + 54*e, y - 14*e), (x + 30*e, y)], (176, 108, 60), contorno=4)
    if acesa:
        t.forma([(x + 42*e, y - 18*e), (x + 50*e, y - 54*e), (x + 60*e, y - 20*e)], (255, 220, 100), contorno=3)

def pote(t, x, y, e=1.0, cheio=None):
    """pote de pedra grande (Caná); cheio = None, 'agua' ou 'vinho'"""
    P = lambda a, b: (x + a*e, y + b*e)
    t.forma([P(-70, 0), P(-90, -120), P(-76, -230), P(-50, -260), P(50, -260), P(76, -230), P(90, -120), P(70, 0)], PEDRA,
            sombra=([P(20, -260), P(50, -260), P(76, -230), P(90, -120), P(70, 0), P(30, 0)], PEDRA_S))
    t.elipse(x, y - 258*e, 52*e, 14*e, (90, 70, 50) if not cheio else ((90, 150, 200) if cheio == 'agua' else (130, 20, 40)), contorno=4)
    for k in range(2):
        t.linha([P(-80, -150 + k*60), P(80, -150 + k*60)], w=3, cor=(150, 130, 96))

def potes_titulo(acesos=7, oitavo=False):
    """os sete potes de pedra na escuridão; 'acesos' brilham; o oitavo fica escuro (ou aceso, no fim)"""
    t = Tela(); t.ret(0, 0, W, H, (18, 12, 10), contorno=0)
    for k in range(8):
        x = 190 + k*220
        on = k < acesos or (k == 7 and oitavo)
        if on: brilho(t, x, 600, 150, (255, 200, 110) if k < 7 else (255, 250, 220), 0.7)
        pote(t, x, 760, 0.75, cheio='vinho' if on and k < 7 else None)
    chao(t, 760, (40, 28, 22))
    return t.final()

def cana():
    """o casamento em Caná: pátio de casa de pedra com lamparinas, mesa e os seis potes"""
    t = Tela()
    parede_pedra(t, 860, (204, 176, 130), 5)
    for x in (300, 960, 1620):
        lamparina(t, x, 320, 1.2)
    t.forma([(0, 120), (W, 120), (W, 160), (0, 160)], (150, 60, 50), suave=False, contorno=4)    # faixa de festa
    for k in range(20):
        t.forma([(k*100, 160), (k*100 + 50, 210), (k*100 + 100, 160)], ((226, 176, 60) if k % 2 else (60, 120, 90)), suave=False, contorno=3)
    chao(t, 860, (176, 140, 100))
    for k in range(6):
        pote(t, 1260 + k*110, 900 + (k % 2)*16, 0.62)
    return t.final()

def estrada_galileia(noite=False):
    t = Tela()
    grad(t, [(130, 180, 226), (236, 226, 190)], 0, 620)
    t.elipse(1620, 150, 60, 60, (255, 246, 214), contorno=0)
    morros(t, 560, 90, (120, 160, 96), (96, 132, 76), 61)
    morros(t, 660, 60, (150, 176, 100), (124, 150, 80), 62)
    chao(t, 720, (204, 176, 120))
    t.forma([(760, 720), (1100, 720), (1600, H + 40), (260, H + 40)], (184, 150, 100), suave=False, contorno=4)
    for x in (160, 1760):
        JC.palmeira(t, x, 780, 220, 1.3)
    for k in range(5):                                               # oliveiras
        x = 420 + k*300 if k != 2 else 1420
        t.linha([(x, 720), (x + 6, 640)], w=12, cor=(100, 70, 46))
        t.elipse(x, 610, 70, 46, (110, 140, 90), contorno=5)
    return t.final()

def casa_rica():
    """o pai encontra o filho curado: pátio de casa rica em Cafarnaum"""
    t = Tela()
    parede_pedra(t, 860, (226, 214, 186), 8, (180, 70))
    t.ret(760, 260, 1160, 860, (90, 60, 40), contorno=7)
    grad(t, [(150, 196, 226), (240, 226, 190)], 280, 840, 780, 1140)
    morros(t, 0, 0, (0, 0, 0), (0, 0, 0), 1) if False else None
    for x in (380, 1540):
        t.forma([(x - 70, 860), (x - 60, 260), (x + 60, 260), (x + 70, 860)], (240, 232, 214), suave=False,
                sombra=([(x - 70, 860), (x - 60, 260), (x - 20, 260), (x - 26, 860)], (206, 196, 176)))
    t.forma([(0, 220), (W, 220), (W, 260), (0, 260)], (150, 60, 50), suave=False, contorno=4)
    chao(t, 860, (190, 160, 120))
    return t.final()

def betesda():
    """o tanque de Betesda: colunatas, água azul e esteiras de doentes"""
    t = Tela()
    grad(t, [(150, 190, 226), (236, 222, 190)], 0, 640)
    for k in range(9):                                               # colunata ao fundo
        x = 60 + k*230
        t.forma([(x - 40, 620), (x - 34, 220), (x + 34, 220), (x + 40, 620)], (232, 216, 180), suave=False,
                sombra=([(x - 40, 620), (x - 34, 220), (x - 8, 220), (x - 10, 620)], (196, 178, 140)))
        t.ret(x - 54, 196, x + 54, 222, (220, 200, 160), contorno=4)
    t.ret(0, 160, W, 198, (214, 194, 150), contorno=5)
    t.forma([(-40, 620), (W + 40, 610), (W + 40, 700), (-40, 710)], PEDRA, suave=False, contorno=5)
    t.forma([(-40, 700), (W + 40, 690), (W + 40, 860), (-40, 870)], (70, 140, 180), suave=False, contorno=5,
            sombra=([(-40, 800), (W + 40, 790), (W + 40, 860), (-40, 870)], (52, 112, 150)))
    for k in range(12):
        x = 60 + k*160
        t.linha([(x, 740 + (k % 3)*30), (x + 70, 740 + (k % 3)*30)], w=4, cor=(190, 226, 240))
    chao(t, 860, PEDRA, PEDRA_S)
    for k, x in enumerate((140, 520, 1480, 1800)):                    # esteiras
        t.forma([(x - 120, 980), (x + 120, 970), (x + 130, 1010), (x - 110, 1020)], (176, 150, 96), suave=False, contorno=4)
    return t.final()

def monte(multidao=True, vazio=False):
    """a colina junto ao lago da Galileia; com a multidão sentada (silhuetas) ou vazia"""
    t = Tela()
    grad(t, [(140, 190, 230), (236, 226, 196)], 0, 520)
    t.forma([(-40, 470), (W + 40, 460), (W + 40, 560), (-40, 570)], (90, 150, 190), suave=False, contorno=4)   # o lago
    for k in range(10):
        t.linha([(100 + k*180, 500 + (k % 2)*20), (160 + k*180, 500 + (k % 2)*20)], w=3, cor=(200, 230, 240))
    t.forma([(-40, 560), (400, 520), (900, 560), (1400, 520), (W + 40, 560), (W + 40, H + 40), (-40, H + 40)], (120, 168, 90),
            sombra=([(-40, 800), (W + 40, 780), (W + 40, H + 40), (-40, H + 40)], (100, 146, 74)))
    r = np.random.default_rng(71)
    if multidao and not vazio:
        cores = [(170, 60, 40), (50, 80, 140), (200, 150, 80), (120, 80, 60), (150, 150, 120), (110, 130, 90), (196, 160, 110), (150, 110, 150)]
        for row in range(5):
            y = 590 + row*46
            for k in range(26 - row*2):
                x = 40 + k*(1840/(25 - row*2)) + r.uniform(-20, 20)
                e = 0.5 + row*0.12
                c = cores[r.integers(len(cores))]
                t.forma([(x - 26*e, y + 40*e), (x - 22*e, y), (x + 22*e, y), (x + 26*e, y + 40*e)], c, contorno=3)
                t.elipse(x, y - 14*e, 14*e, 15*e, (180, 120, 90), contorno=3)
    return t.final()

def lago_noite(barco=True):
    t = Tela()
    grad(t, [(10, 14, 36), (30, 40, 80)], 0, 620)
    r = np.random.default_rng(81)
    for k in range(100):
        t.elipse(r.uniform(0, W), r.uniform(0, 520), r.uniform(1, 2.4), r.uniform(1, 2.4), (240, 240, 220), contorno=0)
    t.elipse(1500, 150, 46, 46, (240, 240, 214), contorno=0)
    morros(t, 560, 40, (20, 24, 44), (14, 16, 32), 82)
    t.forma([(-40, 580), (W + 40, 570), (W + 40, H + 40), (-40, H + 40)], (24, 40, 70), suave=False)
    for k in range(40):                                              # ondas
        x, y = r.uniform(0, W), r.uniform(620, H)
        t.forma([(x - 60, y), (x - 20, y - 22), (x + 20, y - 26), (x + 60, y)], (40, 70, 110), contorno=3)
    if barco:
        t.forma([(220, 760), (720, 760), (640, 860), (300, 860)], (90, 56, 34), suave=False, contorno=6,
                sombra=([(220, 760), (720, 760), (700, 790), (240, 790)], (70, 44, 26)))
        t.linha([(470, 760), (470, 420)], w=10, cor=(80, 50, 30))
        for k, x in enumerate((330, 410, 520, 600)):
            t.elipse(x, 740, 22, 24, (200, 130, 100), contorno=4)
            t.forma([(x - 34, 762), (x - 30, 740), (x + 30, 740), (x + 34, 762)], ((90, 80, 120), (120, 80, 60), (60, 90, 80), (110, 90, 60))[k], contorno=3)
    return t.final()

def sinagoga():
    t = Tela()
    parede_pedra(t, 860, (186, 168, 140), 11, (170, 70))
    for x in (260, 1660):
        t.forma([(x - 60, 860), (x - 54, 120), (x + 54, 120), (x + 60, 860)], (220, 204, 170), suave=False,
                sombra=([(x - 60, 860), (x - 54, 120), (x - 14, 120), (x - 16, 860)], (186, 168, 134)))
    t.ret(760, 330, 1160, 620, (110, 70, 40), contorno=6)              # armário dos rolos
    for k in range(5):
        x = 800 + k*76
        t.elipse(x + 20, 470, 26, 110, (236, 220, 180), contorno=4)
    for x in (560, 1360):
        lamparina(t, x, 300, 1.0)
    chao(t, 860, (150, 120, 90))
    return t.final()

def rua(porta_fora=False):
    """rua de pedra em Jerusalém (cego, Siloé, a porta da sinagoga)"""
    t = Tela()
    grad(t, [(150, 196, 230), (240, 226, 196)], 0, 500)
    for k, (x, w_, h_) in enumerate(((-40, 420, 520), (360, 360, 420), (1180, 380, 460), (1540, 440, 560))):
        y = 820 - h_
        base = (216, 196, 156) if k % 2 else (200, 176, 136)
        t.ret(x, y, x + w_, 820, base, contorno=6)
        t.ret(x + w_*0.35, 820 - 200, x + w_*0.6, 820, (90, 60, 40), contorno=5)
        t.ret(x + 40, y + 60, x + 110, y + 130, (60, 44, 34), contorno=4)
    t.forma([(720, 820), (760, 380), (1160, 380), (1200, 820)], (230, 214, 180), suave=False, contorno=0)   # rua ao fundo
    chao(t, 820, (196, 176, 140))
    r = np.random.default_rng(91)
    for k in range(60):
        x, y = r.uniform(0, W), r.uniform(840, H)
        t.d.rounded_rectangle([(x - 40)*CT.S, (y - 14)*CT.S, (x + 40)*CT.S, (y + 14)*CT.S], radius=8*CT.S, outline=(150, 130, 100), width=int(3*CT.S))
    return t.final()

def betania():
    t = Tela()
    grad(t, [(170, 190, 210), (226, 214, 196)], 0, 560)              # céu nublado de luto
    morros(t, 560, 60, (150, 150, 110), (124, 124, 90), 101)
    chao(t, 700, (190, 170, 120))
    t.ret(1100, 330, 1700, 720, (210, 186, 146), contorno=6)
    t.ret(1340, 520, 1460, 720, (80, 54, 36), contorno=5)
    for k in range(4):
        x = 160 + k*240
        t.linha([(x, 720), (x + 8, 600)], w=12, cor=(100, 70, 46))
        t.elipse(x, 570, 80, 50, (120, 140, 96), contorno=5)
    return t.final()

def tumulo(estado='fechado', luz='dia'):
    """o túmulo na rocha. estado: fechado, aberto, saindo (Lázaro). luz: dia, escuro (sábado), aurora"""
    t = Tela()
    ceu = {'dia': [(170, 190, 210), (226, 214, 196)], 'escuro': [(14, 16, 30), (44, 40, 60)], 'aurora': [(60, 60, 120), (236, 150, 110), (255, 214, 160)]}[luz]
    grad(t, ceu, 0, 700)
    if luz == 'aurora': brilho(t, 1500, 640, 300, (255, 220, 150), 0.8)
    rocha, rocha_s = ((150, 130, 110), (116, 98, 82)) if luz != 'escuro' else ((70, 64, 70), (50, 46, 54))
    t.forma([(-40, 900), (-40, 220), (300, 120), (900, 160), (1300, 260), (1500, 700), (1500, 900)], rocha,
            sombra=([(-40, 900), (-40, 220), (200, 180), (300, 900)], rocha_s))
    boca = (720, 640, 170, 210)
    t.elipse(boca[0], boca[1], boca[2], boca[3], (20, 14, 12), contorno=7)
    if estado == 'fechado':
        t.elipse(760, 660, 220, 220, (176, 160, 140) if luz != 'escuro' else (90, 84, 90), contorno=8)
        t.elipse(760, 660, 120, 120, (160, 144, 124) if luz != 'escuro' else (80, 74, 80), contorno=4)
    else:
        t.elipse(1080, 700, 200, 200, (176, 160, 140), contorno=8)
        t.elipse(1080, 700, 110, 110, (160, 144, 124), contorno=4)
        if luz == 'aurora': brilho(t, 720, 640, 160, (255, 246, 210), 0.5)
    chao(t, 880, (150, 140, 110) if luz != 'escuro' else (50, 46, 50))
    for x in (1620, 1800):
        t.linha([(x, 900), (x + 6, 700)], w=12, cor=(80, 60, 40))
        t.elipse(x, 660, 80, 60, (100, 130, 90) if luz != 'escuro' else (40, 50, 46), contorno=5)
    return t.final()

def conselho():
    t = Tela()
    parede_pedra(t, 860, (90, 70, 60), 13, (170, 70))
    for x in (380, 960, 1540):
        lamparina(t, x, 380, 1.3)
    t.ret(300, 700, 1620, 760, (90, 56, 34), contorno=6)
    chao(t, 860, (60, 44, 36))
    return t.final()

def cruz():
    t = Tela()
    grad(t, [(20, 16, 24), (60, 40, 50), (110, 60, 50)], 0, 760)
    t.forma([(-40, 900), (500, 760), (960, 700), (1420, 760), (W + 40, 900), (W + 40, H + 40), (-40, H + 40)], (50, 40, 40), contorno=6)
    for x, e in ((560, 0.7), (960, 1.0), (1360, 0.7)):
        t.ret(x - 16*e, 700 - 560*e, x + 16*e, 760, (40, 26, 20), contorno=5)
        t.ret(x - 150*e, 700 - 460*e, x + 150*e, 700 - 430*e, (40, 26, 20), contorno=5)
    return t.final()

def templo():
    t = Tela()
    grad(t, [(150, 196, 230), (244, 230, 196)], 0, 720)
    t.forma([(300, 700), (300, 260), (960, 120), (1620, 260), (1620, 700)], (236, 222, 186), suave=False, contorno=7,
            sombra=([(300, 700), (300, 260), (600, 200), (600, 700)], (206, 190, 150)))
    for k in range(7):
        x = 420 + k*180
        t.ret(x - 26, 300, x + 26, 700, (246, 236, 210), contorno=4)
    t.ret(860, 420, 1060, 700, (210, 170, 70), contorno=6)
    chao(t, 700, (220, 200, 160))
    return t.final()

def sala_fechada():
    """a sala de portas trancadas onde Tomé encontra Jesus"""
    t = Tela()
    parede_pedra(t, 860, (150, 120, 96), 17, (160, 66))
    t.ret(1500, 260, 1760, 860, (80, 50, 30), contorno=7)
    t.ret(1490, 520, 1770, 560, (60, 40, 26), contorno=4)              # tranca
    lamparina(t, 600, 420, 1.3); lamparina(t, 1200, 420, 1.0)
    chao(t, 860, (110, 84, 64))
    return t.final()

def quarto_hoje():
    """uma pessoa de hoje: quarto simples, janela com luz da manhã, mesa com a Bíblia"""
    t = Tela()
    t.ret(0, 0, W, H, (226, 210, 186), contorno=0)
    t.ret(1200, 180, 1700, 640, (160, 200, 230), contorno=8)
    brilho(t, 1450, 410, 260, (255, 244, 210), 0.5)
    t.linha([(1450, 180), (1450, 640)], w=8); t.linha([(1200, 410), (1700, 410)], w=8)
    t.forma([(-40, 820), (W + 40, 810), (W + 40, H + 40), (-40, H + 40)], (150, 110, 80), suave=False)
    return t.final()

def cestos_cheios():
    t = Tela()
    JCm = monte(multidao=False)
    t.img.paste(JCm.resize((W*CT.S, H*CT.S)), (0, 0))
    for k, x in enumerate((380, 700, 1020, 1340, 1660)):
        y = 940 - (k % 2)*30
        t.forma([(x - 130, y - 120), (x + 130, y - 120), (x + 100, y), (x - 100, y)], (176, 120, 60), suave=False, contorno=6)
        for q in range(4):
            t.elipse(x - 80 + q*54, y - 140, 34, 26, (220, 170, 90), contorno=4)
    return t.final()

def cartela():
    return JC.cartela()

CENAS = dict(potes0=lambda: potes_titulo(0), potes7=lambda: potes_titulo(7), potes8=lambda: potes_titulo(7, True), cana=cana,
             estrada=estrada_galileia, casa_rica=casa_rica, betesda=betesda, monte=monte, monte_vazio=lambda: monte(vazio=True),
             cestos=cestos_cheios, lago_noite=lago_noite, sinagoga=sinagoga, rua=rua, betania=betania,
             tumulo=lambda: tumulo('fechado'), tumulo_aberto=lambda: tumulo('aberto'), tumulo_noite=lambda: tumulo('fechado', 'escuro'),
             tumulo_aurora=lambda: tumulo('aberto', 'aurora'), conselho=conselho, cruz=cruz, templo=templo, sala=sala_fechada,
             hoje=quarto_hoje, cartela=cartela, preto=lambda: Image.new('RGBA', (W, H), (0, 0, 0, 255)))

def ficha():
    nomes = list(CENAS); cols = 5
    sheet = Image.new('RGB', (cols*390, math.ceil(len(nomes)/cols)*240), (0, 0, 0))
    for i, n in enumerate(nomes):
        im = CENAS[n]().convert('RGB').resize((384, 216))
        sheet.paste(im, ((i % cols)*390 + 3, (i//cols)*240 + 3))
        ImageDraw.Draw(sheet).text(((i % cols)*390 + 10, (i//cols)*240 + 222), n, fill=(255, 220, 160))
    out = os.path.join(HERE, 'ficha_cenarios.png'); sheet.save(out); print(out)

if __name__ == '__main__':
    ficha()
