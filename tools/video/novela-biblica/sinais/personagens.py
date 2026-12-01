"""Elenco v2 de "Os 7 sinais de Jesus" (pedido do editor, 01/12/2026: "personagens diferentes, com traços diferentes, com
aparências semelhantes ao que nós temos dos personagens históricos").

Cada personagem tem rosto próprio, e nada de molde único:
- o formato do rosto (largura, maxilar e queixo);
- o nariz (reto, aquilino, largo, pequeno ou arrebitado);
- os olhos (tamanho, distância, inclinação e cor);
- as sobrancelhas, a boca, as orelhas e as rugas da idade;
- o cabelo, a barba e a cobertura de cabeça;
- o corpo (largura, altura e criança) e a roupa.

As aparências seguem a iconografia tradicional:
- Jesus de cabelo comprido repartido ao meio, barba cheia, túnica clara e manto;
- Pedro mais velho, de cabelo e barba grisalhos e curtos, encaracolados, e testa alta;
- João jovem e sem barba, de cabelo comprido;
- Maria de véu azul sobre o branco;
- Madalena de cabelo ruivo e manto vermelho;
- os fariseus com o xale de oração listrado e as franjas.

O traço é o mesmo do cartum aprovado: contorno preto grosso e sombra chapada, com a luz vindo da esquerda.
A interface é igual à do elenco anterior: sprite(nome, s, boca, olhos, gesto, **mudanças).
Uso: python3 personagens.py -> ficha_elenco.png"""
import math, os, sys
import numpy as np
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'toon'))
import cartum as CT
INK = CT.INK

def esc(c, f): return tuple(int(max(0, min(255, v*f))) for v in c[:3])
def mist(a, b, k): return tuple(int(a[i]*(1 - k) + b[i]*k) for i in range(3))

PELES = {'clara': (232, 176, 140), 'oliva': (204, 150, 110), 'morena': (180, 120, 86), 'escura': (128, 82, 58)}

# ================================================================ cabeça
def cabeca(t, cx, top, s, p, boca='fechada', olhos='abertos'):
    P = lambda x, y: (cx + x*s, top + y*s)
    pele = PELES[p.get('pele', 'oliva')]; pele_s = esc(pele, 0.80); pele_l = mist(pele, (255, 240, 220), 0.25)
    cab = p.get('cor_cabelo', (60, 40, 28)); cab_s = esc(cab, 0.7); cab_l = mist(cab, (255, 255, 255), 0.25)
    idade = p.get('idade', 0.3); expr = p.get('expr', 'neutro'); fem = p.get('fem', False)
    w = p.get('larg', 175); jaw = p.get('maxilar', 135); chin_y = p.get('queixo_y', 630); chin_w = p.get('queixo', 52)
    top_y = p.get('testa_y', 90); eye_y = p.get('olho_y', 330); edx = p.get('olho_dx', 82)
    estilo = p.get('cabelo', 'curto')
    # ---------------- cabelo de trás / véu de trás
    cob = p.get('cobertura')
    if cob in ('veu', 'tallit'):
        vc = p.get('veu_cor', (236, 230, 214))
        v = [P(-w - 70, 820), P(-w - 60, 380), P(-w - 30, 150), P(-90, 30), P(0, 10), P(90, 30), P(w + 30, 150), P(w + 60, 380), P(w + 70, 820)]
        t.forma(v, vc, sombra=([P(20, 0), P(w + 80, 120), P(w + 80, 830), P(w - 20, 830)], esc(vc, 0.8)))
        if p.get('veu2'):                                   # véu de baixo (Maria: branco por baixo do azul)
            t.forma([P(-w + 10, 700), P(-w + 4, 240), P(0, 170), P(w - 4, 240), P(w - 10, 700)], p['veu2'], contorno=4)
    elif estilo in ('longo_meio', 'longo_liso', 'longo_ruivo', 'longo_ondulado'):
        comp = {'longo_meio': 800, 'longo_liso': 720, 'longo_ruivo': 900, 'longo_ondulado': 860}[estilo]
        pts = [P(-w - 40, 200), P(-w - 70, 420), P(-w - 60, comp - 60), P(-w + 10, comp), P(-60, comp - 50),
               P(60, comp - 50), P(w - 10, comp), P(w + 60, comp - 60), P(w + 70, 420), P(w + 40, 200), P(0, top_y - 50)]
        t.forma(pts, cab, sombra=([P(30, 0), P(w + 90, 200), P(w + 90, comp + 20), P(40, comp + 20)], cab_s))
        for k in range(5):                                  # mechas
            xx = -w - 40 + k*22
            t.linha([P(xx, 300), P(xx - 16, 500), P(xx + 6, comp - 80)], w=2.2*s*2, cor=cab_s)
            t.linha([P(-xx, 300), P(-xx + 16, 500), P(-xx - 6, comp - 80)], w=2.2*s*2, cor=cab_s)
    # ---------------- pescoço
    nk = p.get('pescoco', 58 if fem else 70)
    t.forma([P(-nk, 520), P(nk, 520), P(nk + 14, 740), P(0, 770), P(-nk - 14, 740)], pele, contorno=4,
            sombra=([P(-nk - 20, 560), P(nk + 20, 560), P(nk + 20, 660), P(0, 690), P(-nk - 20, 660)], pele_s))
    if p.get('pomo', not fem): t.linha([P(-6, 650), P(4, 672), P(-2, 690)], w=2.5*s*2)
    # ---------------- orelhas
    if cob not in ('veu', 'tallit') and estilo not in ('longo_meio', 'longo_liso', 'longo_ruivo', 'longo_ondulado'):
        for sg in (-1, 1):
            ex = sg*(w - 6)
            t.forma([P(ex, eye_y - 10), P(ex + sg*40, eye_y - 26), P(ex + sg*50, eye_y + 30), P(ex + sg*30, eye_y + 86), P(ex, eye_y + 80)],
                    pele if sg < 0 else pele_s, contorno=5)
            t.linha([P(ex + sg*14, eye_y + 6), P(ex + sg*30, eye_y + 20), P(ex + sg*22, eye_y + 56)], w=2*s*2)
    # ---------------- rosto
    face = [P(-w*0.82, top_y + 90), P(-w*0.5, top_y + 10), P(0, top_y - 6), P(w*0.5, top_y + 10), P(w*0.82, top_y + 90),
            P(w, eye_y - 20), P(w*0.98, eye_y + 80), P(jaw, 520), P(jaw*0.7 + chin_w*0.3, chin_y - 50), P(chin_w, chin_y - 6), P(0, chin_y + 8),
            P(-chin_w, chin_y - 6), P(-jaw*0.7 - chin_w*0.3, chin_y - 50), P(-jaw, 520), P(-w*0.98, eye_y + 80), P(-w, eye_y - 20)]
    sombra_face = [P(w*0.35, top_y - 20), P(w + 30, top_y), P(w + 30, chin_y + 30), P(chin_w*0.2, chin_y + 30), P(w*0.30, 520), P(w*0.42, eye_y + 60),
                   P(w*0.55, eye_y - 60)]
    t.forma(face, pele, sombra=(sombra_face, pele_s))
    t.elipse(cx - w*0.45*s, top + (eye_y + 110)*s, 34*s, 22*s, mist(pele, (230, 110, 100), 0.35), contorno=0)   # rubor
    t.elipse(cx - w*0.5*s, top + (eye_y - 150)*s, 30*s, 14*s, pele_l, contorno=0)                                 # brilho da testa
    # rugas e marcas da idade
    if idade > 0.45:
        for k in range(int(1 + (idade - 0.4)*6)):
            t.linha([P(-80, top_y + 80 + k*20), P(0, top_y + 70 + k*20), P(80, top_y + 80 + k*20)], w=1.6*s*2, cor=esc(pele, 0.6))
        for sg in (-1, 1):
            t.linha([P(sg*(edx + 50), eye_y + 6), P(sg*(edx + 74), eye_y - 6)], w=1.6*s*2, cor=esc(pele, 0.6))
            t.linha([P(sg*(edx + 50), eye_y + 20), P(sg*(edx + 74), eye_y + 22)], w=1.6*s*2, cor=esc(pele, 0.6))
            t.linha([P(sg*48, eye_y + 160), P(sg*72, eye_y + 236)], w=2.2*s*2, cor=esc(pele, 0.6))
    if idade > 0.2 and not fem:
        for sg in (-1, 1):
            t.linha([P(sg*edx - 30, eye_y + 46), P(sg*edx + 24, eye_y + 50)], w=1.4*s*2, cor=esc(pele, 0.7))
    # ---------------- olhos
    olho_tam = p.get('olho_tam', 1.0); iris = p.get('iris', (70, 50, 34)); incl = p.get('olho_incl', 0)
    lid = {'neutro': 0.30, 'sereno': 0.42, 'triste': 0.45, 'bravo': 0.36, 'medo': 0.0, 'riso': 0.5}[expr]
    lid = min(0.8, lid + p.get('palpebra', 0))
    look = p.get('olhar', -0.15)
    for sg in (-1, 1):
        ox, oy = sg*edx, eye_y
        rx, ry = 40*olho_tam, 22*olho_tam*(1.25 if expr == 'medo' else 1.0)
        if olhos == 'fechados':
            t.linha([P(ox - rx, oy - 2), P(ox, oy + 10), P(ox + rx, oy - 2)], w=4*s*2)
            if fem:
                for k in range(3): t.linha([P(ox + sg*(rx - 6 - k*10), oy + 2), P(ox + sg*(rx + 4 - k*10), oy + 14)], w=2*s*2)
            continue
        alm = [P(ox - rx, oy + incl*sg*-4), P(ox - rx*0.4, oy - ry), P(ox + rx*0.4, oy - ry), P(ox + rx, oy - incl*sg*-4 - 2),
               P(ox + rx*0.4, oy + ry*0.85), P(ox - rx*0.4, oy + ry*0.85)]
        t.forma(alm, (250, 246, 238), contorno=3)
        ix = ox + look*rx*0.5
        t.elipse(cx + ix*s, top + (oy + 2)*s, 16*olho_tam*s, 17*olho_tam*s, iris, contorno=2)
        t.elipse(cx + ix*s, top + (oy + 2)*s, 7*olho_tam*s, 7*olho_tam*s, (14, 10, 8), contorno=0)
        t.elipse(cx + (ix - 5)*s, top + (oy - 4)*s, 4*s, 4*s, (255, 255, 255), contorno=0)
        if lid > 0:                                          # pálpebra superior cobrindo parte do olho
            yl = oy - ry + 2*ry*lid*0.8
            t.forma([P(ox - rx - 4, oy - ry - 8), P(ox + rx + 4, oy - ry - 8), P(ox + rx + 2, yl + 2), P(ox - rx - 2, yl)], pele_s, contorno=0, suave=False)
            t.linha([P(ox - rx - 2, yl), P(ox + rx + 2, yl + 2)], w=2.6*s*2)
        t.linha([P(ox - rx - 4, oy + (2 if sg < 0 else -2)), P(ox - rx*0.4, oy - ry - 2), P(ox + rx*0.4, oy - ry - 2), P(ox + rx + 4, oy)], w=(5 if not fem else 6)*s*2)
        if fem:
            t.linha([P(ox + sg*rx, oy - 4), P(ox + sg*(rx + 16), oy - 14)], w=3*s*2)
        if idade > 0.5 or p.get('olheira'):
            t.linha([P(ox - rx*0.7, oy + ry + 8), P(ox, oy + ry + 14), P(ox + rx*0.7, oy + ry + 8)], w=1.6*s*2, cor=esc(pele, 0.62))
        if p.get('lagrima'):
            t.forma([P(ox + 4, oy + ry + 4), P(ox + 12, oy + ry + 30), P(ox + 4, oy + ry + 44), P(ox - 4, oy + ry + 30)], (200, 230, 255), contorno=2)
    # ---------------- sobrancelhas
    bg = p.get('sobr', 14); bc = p.get('cor_sobr', cab)
    by = {'neutro': (-8, -14, -6), 'sereno': (-6, -12, -8), 'triste': (6, -14, -20), 'bravo': (-22, -10, 10), 'medo': (2, -24, -22), 'riso': (-10, -18, -10)}[expr]
    for sg in (-1, 1):
        x0, x1 = sg*(edx - 46), sg*(edx + 46)
        y0 = eye_y - 52 + by[2]; ym = eye_y - 60 + by[1]; y1 = eye_y - 48 + by[0]
        t.forma([P(x0, y0), P((x0 + x1)/2, ym), P(x1, y1), P(x1, y1 + bg*0.5), P((x0 + x1)/2, ym + bg), P(x0, y0 + bg)], bc, contorno=2)
    # ---------------- nariz
    nar = p.get('nariz', 'reto'); ny = p.get('nariz_y', 470); nl = p.get('nariz_larg', 1.0)
    if nar == 'aquilino':
        ponte = [P(-4, eye_y - 10), P(14, eye_y + 50), P(30, ny - 60), P(26, ny - 10), P(12, ny + 4)]
    elif nar == 'arrebitado':
        ponte = [P(-2, eye_y + 10), P(4, ny - 60), P(14, ny - 14), P(4, ny)]
    elif nar == 'pequeno':
        ponte = [P(0, eye_y + 40), P(6, ny - 40), P(10, ny - 10)]
    else:
        ponte = [P(0, eye_y - 4), P(8, eye_y + 80), P(16, ny - 30), P(18, ny - 6)]
    t.forma(ponte + [P(36*nl, ny - 4), P(40*nl, ny - 40), P(30, eye_y + 40)], pele_s, contorno=0)
    t.linha(ponte, w=3*s*2)
    base = [P(-30*nl, ny - 18), P(-34*nl, ny + 2), P(-14*nl, ny + 10), P(0, ny + 4), P(14*nl, ny + 10), P(34*nl, ny + 2), P(30*nl, ny - 18)]
    t.linha(base, w=3*s*2)
    for sg in (-1, 1):
        t.elipse(cx + sg*16*nl*s, top + (ny + 2)*s, 7*nl*s, 4*s, esc(pele, 0.45), contorno=0)
    # ---------------- boca
    my = p.get('boca_y', 548); mw = p.get('boca_larg', 46); lab = p.get('labio', mist(pele, (190, 70, 70), 0.35))
    if boca == 'aberta':
        mo = [P(-mw*0.8, my - 4), P(0, my - 8), P(mw*0.8, my - 4), P(mw*0.55, my + 26), P(0, my + 34), P(-mw*0.55, my + 26)]
        t.forma(mo, (70, 20, 24), contorno=3)
        t.forma([P(-mw*0.6, my - 3), P(mw*0.6, my - 3), P(mw*0.5, my + 6), P(-mw*0.5, my + 6)], (250, 246, 236), contorno=0, suave=False)
        t.forma([P(-mw*0.4, my + 22), P(mw*0.4, my + 22), P(mw*0.3, my + 32), P(-mw*0.3, my + 32)], (190, 80, 80), contorno=0)
    else:
        curva = {'riso': 14, 'sereno': 6, 'triste': -10, 'bravo': -6, 'medo': -4, 'neutro': 0}[expr]
        t.forma([P(-mw*0.7, my + 4), P(0, my + 22 + p.get('labio_grosso', 0)), P(mw*0.7, my + 4), P(0, my + 8)], lab, contorno=0)
        t.linha([P(-mw, my - curva*0.6), P(-mw*0.4, my + curva*0.3), P(0, my + curva*0.4), P(mw*0.4, my + curva*0.3), P(mw, my - curva*0.6)], w=3.4*s*2)
    # ---------------- barba
    bar = p.get('barba'); bcor = p.get('cor_barba', cab)
    if bar:
        comp = {'curta': chin_y + 30, 'cheia': chin_y + 90, 'longa': chin_y + 190, 'pontuda': chin_y + 140, 'rala': chin_y + 20}[bar]
        lado = jaw + 6
        beard = [P(-w + 6, eye_y + 60), P(-lado - 4, 520), P(-chin_w - 50, comp - 40), P(0, comp), P(chin_w + 50, comp - 40), P(lado + 4, 520),
                 P(w - 6, eye_y + 60), P(w - 40, eye_y + 150), P(mw + 30, my - 30), P(0, my - 36), P(-mw - 30, my - 30), P(-w + 40, eye_y + 150)]
        if bar == 'pontuda':
            beard[3] = P(0, comp + 20); beard[2] = P(-chin_w - 30, comp - 60); beard[4] = P(chin_w + 30, comp - 60)
        bsh = [P(10, my - 40), P(w + 20, eye_y + 40), P(w + 20, comp + 30), P(10, comp + 30)]
        if bar == 'rala':
            for k in range(26):
                a = -1 + 2*k/25
                t.linha([P(a*(jaw + 10), 520 + abs(a)*-40 + 40), P(a*(jaw + 4), 540 + 40)], w=2*s*2, cor=bcor)
        else:
            t.forma(beard, bcor, sombra=(bsh, esc(bcor, 0.72)))
            for k in range(9):
                xx = -jaw + 20 + k*(2*jaw - 40)/8
                t.linha([P(xx, 560 + abs(xx)*0.1), P(xx*0.9, comp - 40 - abs(xx)*0.3)], w=1.8*s*2, cor=esc(bcor, 0.6))
            # boca por cima da barba
            if boca == 'aberta':
                t.forma([P(-mw*0.7, my - 4), P(mw*0.7, my - 4), P(mw*0.5, my + 28), P(-mw*0.5, my + 28)], (70, 20, 24), contorno=3)
            else:
                t.forma([P(-mw*0.6, my + 2), P(0, my + 16), P(mw*0.6, my + 2), P(0, my + 6)], lab, contorno=2)
        must = [P(-mw - 26, my + 10), P(-mw*0.6, my - 26), P(0, my - 18), P(mw*0.6, my - 26), P(mw + 26, my + 10), P(mw*0.5, my - 4), P(0, my - 6), P(-mw*0.5, my - 4)]
        t.forma(must, bcor, contorno=3)
    # ---------------- cabelo da frente
    if cob == 'veu' or cob == 'tallit':
        vc = p.get('veu_cor', (236, 230, 214))
        fr = [P(-w - 50, 420), P(-w - 30, 170), P(-120, 40), P(0, 20), P(120, 40), P(w + 30, 170), P(w + 50, 420), P(w + 10, 260), P(w*0.6, 150),
              P(0, top_y + 40), P(-w*0.6, 150), P(-w - 10, 260)]
        if fem and estilo != 'escondido':
            t.forma([P(-w*0.8, 230), P(-w*0.5, top_y + 50), P(0, top_y + 40), P(w*0.5, top_y + 50), P(w*0.8, 230), P(w*0.3, 150), P(-w*0.3, 150)], cab, contorno=4)
        t.forma(fr, vc, sombra=([P(30, 0), P(w + 60, 160), P(w + 60, 430), P(w - 10, 260)], esc(vc, 0.8)))
        if cob == 'tallit':
            for k in range(3):
                t.linha([P(-w - 30 - k*6, 300 - k*10), P(-w*0.55, 74 - k*14), P(w*0.55, 74 - k*14), P(w + 30 + k*6, 300 - k*10)], w=6*s*2, cor=p.get('listra', (40, 70, 150)))
            t.forma([P(-26, top_y + 30), P(26, top_y + 30), P(28, top_y + 80), P(-28, top_y + 80)], (24, 18, 16), suave=False, contorno=3)   # filactério
        if p.get('faixa'):
            t.linha([P(-w - 20, 200), P(0, 150), P(w + 20, 200)], w=12*s*2, cor=p['faixa'])
        return
    if cob == 'turbante':
        tc = p.get('turbante_cor', (230, 220, 190))
        tu = [P(-w - 30, 230), P(-w - 10, 100), P(-80, -10), P(80, -10), P(w + 10, 100), P(w + 30, 230), P(0, 200)]
        t.forma(tu, tc, sombra=([P(20, -20), P(w + 40, 80), P(w + 40, 240), P(30, 210)], esc(tc, 0.78)))
        for k in range(3):
            t.linha([P(-w, 200 - k*50), P(0, 120 - k*44), P(w, 200 - k*50)], w=3*s*2, cor=esc(tc, 0.7))
        if p.get('joia'): t.elipse(cx, top + 120*s, 16*s, 20*s, p['joia'], contorno=3)
        return
    if estilo == 'longo_meio':                  # Jesus: repartido ao meio, ondulado, caindo dos lados do rosto
        for sg in (-1, 1):
            t.forma([P(0, top_y - 30), P(sg*w*0.6, top_y - 20), P(sg*(w + 30), 160), P(sg*(w + 44), 380), P(sg*(w + 20), 560), P(sg*(w - 6), 420),
                     P(sg*(w - 18), 260), P(sg*(w*0.55), top_y + 50), P(sg*20, top_y + 20)], cab,
                    sombra=([P(sg*40, top_y), P(sg*(w + 60), 140), P(sg*(w + 60), 600), P(sg*(w + 10), 560)], cab_s) if sg > 0 else None)
            for k in range(3):
                t.linha([P(sg*(30 + k*40), top_y), P(sg*(w*0.6 + k*20), 120 + k*20), P(sg*(w + 10), 300 + k*40)], w=2*s*2, cor=cab_s)
    elif estilo in ('longo_liso', 'longo_ruivo', 'longo_ondulado'):
        franja = [P(-w - 20, 300), P(-w - 10, 150), P(-w*0.5, top_y - 34), P(w*0.4, top_y - 40), P(w + 20, 140), P(w + 26, 330), P(w - 4, 220),
                  P(w*0.3, top_y + 50), P(-w*0.2, top_y + 70), P(-w + 10, 190)]
        t.forma(franja, cab, sombra=([P(w*0.2, top_y - 60), P(w + 40, 120), P(w + 40, 340), P(w*0.3, top_y + 60)], cab_s))
        for k in range(5):
            t.linha([P(-w*0.6 + k*w*0.3, top_y - 20), P(-w*0.4 + k*w*0.32, top_y + 40)], w=2*s*2, cor=cab_s)
    elif estilo == 'grisalho_calvo':            # Pedro: testa alta, cachos curtos dos lados e atrás
        for sg in (-1, 1):                     # cabelo curto e crespo nas têmporas e atrás das orelhas, com a borda ondulada
            pts = [P(sg*(w*0.55), top_y + 40)]
            for k in range(7):
                a = k/6; yy = top_y + 60 + a*300; xx = w + 30 - a*10 + (14 if k % 2 else -4)
                pts.append(P(sg*xx, yy))
            pts += [P(sg*(w - 4), top_y + 380), P(sg*(w - 20), top_y + 200), P(sg*(w*0.6), top_y + 70)]
            t.forma(pts, cab, sombra=([P(sg*(w - 10), top_y), P(sg*(w + 60), top_y), P(sg*(w + 60), top_y + 400), P(sg*(w + 10), top_y + 400)], cab_s) if sg > 0 else None, contorno=4)
            for k in range(4):
                t.linha([P(sg*(w + 2), top_y + 90 + k*70), P(sg*(w + 16), top_y + 110 + k*70), P(sg*(w + 4), top_y + 130 + k*70)], w=2*s*2, cor=cab_s)
        t.forma([P(-w*0.3, top_y + 10), P(-w*0.1, top_y - 6), P(w*0.1, top_y - 6), P(w*0.3, top_y + 10), P(w*0.1, top_y + 26), P(-w*0.1, top_y + 26)], cab, contorno=3)
    elif estilo == 'calvo':
        for sg in (-1, 1):
            t.forma([P(sg*(w + 10), 340), P(sg*(w + 14), 200), P(sg*(w - 20), 150), P(sg*(w - 30), 300)], cab, contorno=4)
    elif estilo == 'cacheado':
        for k in range(15):
            a = math.pi*(0.04 + 0.92*k/14)
            x, y = -(w + 10)*math.cos(a), 250 - 220*math.sin(a)
            t.elipse(cx + x*s, top + y*s, 46*s, 40*s, cab if k % 2 else esc(cab, 0.85), contorno=4)
    elif estilo == 'despenteado':
        pts = [P(-w - 16, 330), P(-w - 34, 200)]
        for k in range(9):
            a = math.pi*(0.08 + 0.84*k/8); r = w + 46 + (k % 2)*22
            pts.append(P(-r*math.cos(a), 250 - (r - 10)*math.sin(a)))
        pts += [P(w + 34, 200), P(w + 16, 330), P(w - 6, 230), P(w*0.3, top_y + 50), P(-w*0.2, top_y + 34), P(-w + 6, 230)]
        t.forma(pts, cab, sombra=([P(20, -100), P(w + 80, 120), P(w + 80, 340), P(20, 200)], cab_s))
        for k in range(6):
            x0 = -w*0.7 + k*w*0.28
            t.linha([P(x0, top_y - 30), P(x0 + 18, top_y + 10), P(x0 + 6, top_y + 40)], w=2*s*2, cor=cab_s)
    elif estilo == 'raspado':
        t.forma([P(-w - 4, 280), P(-w + 6, 150), P(-w*0.5, top_y - 2), P(w*0.5, top_y - 2), P(w - 6, 150), P(w + 4, 280), P(w - 10, 200), P(0, top_y + 26), P(-w + 10, 200)],
                cab, contorno=4)
    else:                                       # curto
        pts = [P(-w - 10, 300), P(-w - 14, 170), P(-w*0.6, top_y - 30), P(0, top_y - 44), P(w*0.6, top_y - 30), P(w + 14, 170), P(w + 10, 300),
               P(w - 8, 210), P(w*0.4, top_y + 40), P(-w*0.1, top_y + 24), P(-w*0.5, top_y + 50), P(-w + 8, 210)]
        t.forma(pts, cab, sombra=([P(w*0.3, top_y - 60), P(w + 40, 150), P(w + 40, 310), P(w*0.4, top_y + 50)], cab_s))
        for k in range(4):
            t.linha([P(-w*0.5 + k*w*0.3, top_y - 20), P(-w*0.6 + k*w*0.3, top_y + 30)], w=2*s*2, cor=cab_s)
    if p.get('faixa'):
        t.linha([P(-w - 10, 190), P(0, top_y + 30), P(w + 10, 190)], w=12*s*2, cor=p['faixa'])

# ================================================================ corpo
def mao(t, x, y, s, pele, ang=math.pi/2, aberta=False):
    ca, sa = math.cos(ang), math.sin(ang)
    R = lambda a, b: (x + (a*ca - b*sa)*s, y + (a*sa + b*ca)*s)
    if aberta:
        t.forma([R(-30, -44), R(50, -50), R(100, -40), R(104, -20), R(60, -14), R(96, 0), R(96, 18), R(56, 16), R(86, 30), R(80, 46), R(20, 50), R(-30, 40)],
                pele, suave=False, contorno=4)
    else:
        t.forma([R(-30, -44), R(40, -50), R(70, -14), R(66, 30), R(20, 50), R(-30, 40)], pele, sombra=([R(10, -50), R(70, -14), R(66, 30), R(20, 50)], esc(pele, 0.8)), contorno=4)
        for k in range(3): t.linha([R(40, -30 + k*22), R(64, -26 + k*22)], w=2.5)

def recortado(t, pts, desenha):
    """desenha os detalhes numa camada à parte e cola só dentro da forma 'pts' (os pontos já suavizados); refaz o contorno"""
    from PIL import ImageChops
    S = CT.S
    td = CT.Tela(t.img.width//S, t.img.height//S); desenha(td)
    m = Image.new('L', t.img.size, 0); ImageDraw.Draw(m).polygon([(x*S, y*S) for x, y in pts], fill=255)
    t.img.paste(td.img, (0, 0), ImageChops.multiply(td.img.getchannel('A'), m))
    Q = [(x*S, y*S) for x, y in pts]
    t.d.line(Q + [Q[0], Q[1]], fill=INK, width=int(CT.OUTW*S), joint='curve')

def dobras(t, P, linhas, cor, w=3):
    for pts in linhas:
        t.linha([P(*q) for q in pts], w=w, cor=cor)

def barra_padrao(t, P, x0, x1, y, h, cor, cor2, tipo='listras'):
    """faixa decorada (barra da túnica, do manto ou do véu)"""
    t.forma([P(x0, y), P(x1, y), P(x1, y + h), P(x0, y + h)], cor, suave=False, contorno=3)
    if tipo == 'listras':
        t.linha([P(x0, y + h*0.3), P(x1, y + h*0.3)], w=3, cor=cor2); t.linha([P(x0, y + h*0.7), P(x1, y + h*0.7)], w=3, cor=cor2)
    elif tipo == 'zigue':
        n = max(2, int(abs(x1 - x0)/40)); pts = []
        for k in range(n + 1):
            pts.append(P(x0 + (x1 - x0)*k/n, y + (h*0.25 if k % 2 else h*0.75)))
        t.linha(pts, w=3, cor=cor2, suave=False)
    elif tipo == 'pontos':
        n = max(2, int(abs(x1 - x0)/34))
        for k in range(n):
            x = x0 + (x1 - x0)*(k + 0.5)/n; q = P(x, y + h/2)
            t.elipse(q[0], q[1], 5, 5, cor2, contorno=0)

def _detalhes_tunica(t, P, p, bw, r, rs, rd, rl, deb):
    t.forma([P(-bw*0.75, 140), P(-bw*0.55, 120), P(-bw*0.5, 1150), P(-bw*0.78, 1150)], rl, contorno=0)
    tecido = p.get('tecido', 'linho')
    for k in range(int(bw*2/26)):
        x = -bw + 13 + k*26
        if tecido == 'linho':
            t.linha([P(x, 60 + (k % 3)*20), P(x + 3, 1150)], w=1, cor=esc(r if x < bw*0.2 else rs, 0.93), suave=False)
        else:                                               # lã: tracinhos de trama
            for yy in range(120, 1150, 60):
                q = yy + (k % 2)*30
                t.linha([P(x, q), P(x + 8, q + 10)], w=1.4, cor=esc(r if x < bw*0.2 else rs, 0.88), suave=False)
    # dobras: caem do peito e da cintura até a barra, mais fundas embaixo do cinto
    dobras(t, P, [[(-bw*0.55, 620), (-bw*0.62, 860), (-bw*0.58, 1150)], [(-bw*0.2, 620), (-bw*0.26, 900), (-bw*0.18, 1150)],
                  [(bw*0.15, 620), (bw*0.10, 880), (bw*0.18, 1150)], [(bw*0.5, 620), (bw*0.58, 900), (bw*0.5, 1150)],
                  [(-bw*0.42, 200), (-bw*0.36, 380), (-bw*0.4, 540)], [(bw*0.3, 220), (bw*0.36, 400), (bw*0.3, 540)]], rd, w=3)
    for xx in (-bw*0.36, bw*0.32):                          # vincos fundos (cunhas de sombra)
        t.forma([P(xx - 10, 640), P(xx + 8, 640), P(xx + 22, 1150), P(xx - 22, 1150)], rd, contorno=0)
    if p.get('clavos'):                                     # as duas faixas verticais da túnica antiga
        for sg in (-1, 1):
            t.forma([P(sg*100, 20), P(sg*126, 20), P(sg*134, 1150), P(sg*104, 1150)], p['clavos'], suave=False, contorno=2)
    # barra decorada
    if p.get('barra'):
        barra_padrao(t, P, -bw - 30, bw + 30, 1050, 46, p['barra'], p.get('barra2', deb), p.get('barra_tipo', 'listras'))

def corpo(t, cx, y0, s, p, gesto=None):
    """corpo com roupa detalhada (pedido do editor, 01/12/2026): dobras, tecido, debrum na gola e nos punhos, barra
    decorada, cinto de pano com nó e pontas, manto com barra e sombra projetada"""
    P = lambda x, y: (cx + x*s, y0 + y*s)
    pele = PELES[p.get('pele', 'oliva')]
    r, rs = p.get('roupa', ((196, 176, 140), (156, 136, 100)))
    rd = esc(rs, 0.78); rl = mist(r, (255, 250, 240), 0.22)
    deb = p.get('debrum', esc(r, 0.55) if sum(r) > 380 else mist(r, (230, 200, 140), 0.45))
    bw = p.get('ombro', 340); crianca = p.get('crianca', False)
    if crianca: bw *= 0.72
    bar = p.get('barriga', 0)
    tronco = [P(-70, 0), P(-bw*0.6, 30), P(-bw, 110), P(-bw - 20 - bar*0.3, 300), P(-bw - 30 - bar, 700), P(-bw - 20, 1150),
              P(bw + 20, 1150), P(bw + 30 + bar, 700), P(bw + 20 + bar*0.3, 300), P(bw, 110), P(bw*0.6, 30), P(70, 0)]
    tpts = t.forma(tronco, r, sombra=([P(bw*0.15, 0), P(bw + 60, 60), P(bw + 80, 1160), P(bw*0.25, 1160)], rs))
    def detalhes_tunica(t):
        _detalhes_tunica(t, P, p, bw, r, rs, rd, rl, deb)
    recortado(t, tpts, detalhes_tunica)
    # gola com debrum e pontos de costura
    gola = p.get('gola', 'v')
    if gola == 'v':
        t.forma([P(-76, -6), P(0, 104), P(76, -6), P(54, -6), P(0, 70), P(-54, -6)], deb, contorno=3)
        for k in range(6):
            a = k/5
            for sg in (-1, 1):
                q = P(sg*(64 - 60*a), -2 + 90*a); t.elipse(q[0], q[1], 2.2*s*2, 2.2*s*2, esc(deb, 0.6), contorno=0)
    else:
        t.forma([P(-84, -2), P(0, 44), P(84, -2), P(78, 22), P(0, 68), P(-78, 22)], deb, contorno=3)
    if p.get('bordado'):
        t.forma([P(-96, 2), P(0, 66), P(96, 2), P(104, 34), P(0, 100), P(-104, 34)], p['bordado'], contorno=3)
        barra_padrao(t, P, -40, 40, 70, 0, p['bordado'], esc(p['bordado'], 0.6), 'pontos')
    # cinto de pano: faixa com vincos, nó e duas pontas com franja
    def _cinto(t):
        if True:
            c = p['cinto']; cs = esc(c, 0.72); cy = 560
            L, R = -bw - 40 - bar, bw + 40 + bar
            t.forma([P(L, cy), P(R, cy), P(R, cy + 54), P(L, cy + 54)], c, sombra=([P(R*0.3, cy), P(R + 10, cy), P(R + 10, cy + 60), P(R*0.3, cy + 60)], cs), contorno=4)
            for k in range(3): t.linha([P(L + 10, cy + 14 + k*14), P(R - 10, cy + 10 + k*16)], w=2, cor=cs)
            if not p.get('cinto_simples'):
                kx = -bw*0.3
                t.elipse(cx + kx*s, y0 + (cy + 28)*s, 34*s, 30*s, c, contorno=4)
                for dx, ang in ((-24, -10), (16, 12)):
                    t.forma([P(kx + dx - 14, cy + 50), P(kx + dx + 14, cy + 50), P(kx + dx + 22 + ang, cy + 250), P(kx + dx - 18 + ang, cy + 250)], c,
                            sombra=([P(kx + dx, cy + 50), P(kx + dx + 14, cy + 50), P(kx + dx + 22 + ang, cy + 250), P(kx + dx + 2 + ang, cy + 250)], cs), contorno=4)
                    for f in range(5): t.linha([P(kx + dx - 14 + ang + f*8, cy + 250), P(kx + dx - 14 + ang + f*8, cy + 280)], w=2.4, cor=c)
    if p.get('cinto'):
        recortado(t, tpts, _cinto)
    # manto
    manto = p.get('manto')
    if manto:
        m, ms = manto; tipo = p.get('manto_tipo', 'diagonal'); mb = p.get('manto_barra', mist(m, (236, 200, 120), 0.5)); md = esc(ms, 0.8)
        if tipo == 'diagonal':
            borda = [P(-bw*0.15, 40), P(bw + 30, 900)]
            t.forma([P(-bw*0.15 + 30, 60), P(bw + 40, 920), P(bw + 40, 1000), P(-bw*0.15 + 10, 120)], esc(r, 0.7), contorno=0)   # sombra projetada
            t.forma([P(-bw + 10, 110), P(-bw*0.5, 20), P(-bw*0.15, 40), P(bw + 30, 900), P(bw + 30, 1150), P(bw - 120, 1150), P(-bw - 30, 360)], m,
                    sombra=([P(-bw + 10, 110), P(-bw*0.5, 20), P(-bw*0.35, 40), P(-bw*0.6, 380), P(-bw - 30, 360)], ms))
            t.linha([P(-bw*0.15 + 6, 50), P(bw + 26, 906)], w=14*s*2, cor=mb, suave=False)                                     # barra do manto
            t.linha([P(-bw*0.15 + 6, 50), P(bw + 26, 906)], w=3, cor=esc(mb, 0.6), suave=False)
            dobras(t, P, [[(-bw*0.45, 80), (-bw*0.1, 420), (bw*0.5, 1000)], [(-bw*0.6, 150), (-bw*0.3, 520), (bw*0.2, 1100)],
                          [(-bw*0.75, 260), (-bw*0.55, 600), (-bw*0.2, 1150)], [(-bw*0.3, 60), (0, 300), (bw*0.6, 860)]], md, w=3.4)
            for k, (a, b2) in enumerate(((-bw*0.5, 320), (-bw*0.2, 600))):
                t.forma([P(a - 14, b2), P(a + 10, b2 - 10), P(a + 160, b2 + 330), P(a + 130, b2 + 340)], md, contorno=0)
        elif tipo == 'ombros':                              # manto caindo dos dois ombros, aberto na frente
            for sg in (-1, 1):
                t.forma([P(sg*(bw*0.25 - 26), 500), P(sg*(bw*0.45 - 30), 1150), P(sg*(bw*0.45 - 6), 1150), P(sg*(bw*0.25), 500)], esc(r, 0.7), contorno=0)
                t.forma([P(sg*60, 10), P(sg*(bw + 10), 100), P(sg*(bw + 40), 1150), P(sg*(bw*0.45), 1150), P(sg*(bw*0.25), 500), P(sg*90, 60)], m,
                        sombra=([P(sg*(bw*0.6), 120), P(sg*(bw + 50), 100), P(sg*(bw + 50), 1160), P(sg*(bw*0.7), 1160)], ms) if sg > 0 else None)
                t.linha([P(sg*92, 60), P(sg*(bw*0.25 + 4), 500), P(sg*(bw*0.45 + 8), 1150)], w=12*s*2, cor=mb)
                dobras(t, P, [[(sg*(bw*0.5), 140), (sg*(bw*0.55), 600), (sg*(bw*0.6), 1150)], [(sg*(bw*0.8), 160), (sg*(bw*0.85), 640), (sg*(bw*0.82), 1150)]], md, w=3.4)
            if p.get('broche'):
                for sg in (-1, 1): t.elipse(cx + sg*80*s, y0 + 50*s, 16*s, 16*s, p['broche'], contorno=3)
        elif tipo == 'xale':                                # xale de oração com listras, franjas e as borlas nas pontas
            for sg in (-1, 1):
                t.forma([P(sg*50, 0), P(sg*(bw + 20), 90), P(sg*(bw + 30), 860), P(sg*(bw*0.35), 860), P(sg*90, 60)], m,
                        sombra=([P(sg*(bw*0.7), 80), P(sg*(bw + 40), 90), P(sg*(bw + 40), 870), P(sg*(bw*0.8), 870)], ms) if sg > 0 else None, contorno=5)
                for k in range(3):
                    t.linha([P(sg*(bw*0.4), 760 + k*24), P(sg*(bw + 26), 760 + k*24)], w=8, cor=p.get('listra', (40, 70, 150)))
                for k in range(5):
                    t.linha([P(sg*(bw*0.42 + k*30), 862), P(sg*(bw*0.42 + k*30 + 4), 930)], w=3, cor=(236, 230, 214))
                for q in ((sg*(bw*0.38), 870), (sg*(bw + 26), 870)):                                                # borlas
                    t.linha([P(q[0], q[1]), P(q[0], q[1] + 110)], w=5, cor=(236, 230, 214))
                    for nk in range(3): t.elipse(cx + q[0]*s, y0 + (q[1] + 20 + nk*28)*s, 8*s, 8*s, (226, 220, 204), contorno=2)
                    t.linha([P(q[0], q[1] + 100), P(q[0], q[1] + 140)], w=3, cor=p.get('listra', (40, 70, 150)))
                dobras(t, P, [[(sg*(bw*0.6), 120), (sg*(bw*0.62), 500), (sg*(bw*0.58), 740)]], md, w=3)
    # braços: manga com dobras no cotovelo e punho com debrum
    def manga(pts, punho_a, punho_b, sombra=None):
        mp = t.forma(pts, r, sombra=sombra)
        recortado(t, mp, lambda td: td.linha([punho_a, punho_b], w=46*s, cor=deb, suave=False))
    for sg in (-1, 1):
        if gesto == 'aponta' and sg == 1:
            manga([P(bw - 20, 130), P(bw + 220, 250), P(bw + 280, 210), P(bw + 300, 270), P(bw + 220, 330), P(bw - 10, 280)], P(bw + 270, 214), P(bw + 292, 272),
                  ([P(bw - 10, 250), P(bw + 220, 310), P(bw + 220, 330), P(bw - 10, 280)], rs))
            dobras(t, P, [[(bw + 90, 200), (bw + 110, 230), (bw + 100, 270)], [(bw + 140, 220), (bw + 150, 250), (bw + 140, 290)]], rd, w=2.6)
            mao(t, cx + (bw + 310)*s, y0 + 240*s, s, pele, ang=-0.2)
        elif gesto == 'mostra' and sg == 1:
            manga([P(bw - 20, 140), P(bw + 40, 400), P(bw - 140, 470), P(bw - 170, 410), P(bw - 40, 360)], P(bw - 150, 474), P(bw - 176, 408),
                  ([P(bw + 20, 300), P(bw + 40, 400), P(bw - 40, 360)], rs))
            dobras(t, P, [[(bw + 4, 300), (bw - 30, 340), (bw - 60, 360)]], rd, w=2.6)
            mao(t, cx + (bw - 190)*s, y0 + 440*s, s, pele, ang=math.pi, aberta=True)
        elif gesto == 'bracos':
            manga([P(sg*(bw - 20), 130), P(sg*(bw + 200), 300), P(sg*(bw + 230), 360), P(sg*(bw + 160), 380), P(sg*(bw - 20), 300)], P(sg*(bw + 230), 356), P(sg*(bw + 166), 384))
            mao(t, cx + sg*(bw + 240)*s, y0 + 370*s, s, pele, ang=(0.3 if sg > 0 else math.pi - 0.3), aberta=True)
        elif gesto == 'maos_juntas':
            manga([P(sg*(bw - 10), 130), P(sg*(bw + 30), 400), P(sg*60, 520), P(sg*30, 460), P(sg*(bw - 40), 360)], P(sg*70, 524), P(sg*34, 456))
            if sg > 0: mao(t, cx, y0 + 470*s, s, pele, ang=-math.pi/2)
        else:
            manga([P(sg*(bw - 18), 130), P(sg*(bw + 36), 300), P(sg*(bw + 44), 560), P(sg*(bw - 36), 580), P(sg*(bw - 50), 300)], P(sg*(bw + 46), 556), P(sg*(bw - 38), 578),
                  ([P(sg*(bw - 6), 300), P(sg*(bw + 44), 560), P(sg*(bw + 4), 570)], rs) if sg > 0 else None)
            dobras(t, P, [[(sg*(bw - 30), 330), (sg*(bw), 350), (sg*(bw + 30), 340)], [(sg*(bw - 26), 380), (sg*(bw + 6), 404), (sg*(bw + 34), 392)],
                          [(sg*(bw - 10), 160), (sg*(bw + 4), 240)]], rd, w=2.4)
            mao(t, cx + sg*(bw + 4)*s, y0 + 604*s, s, pele, ang=math.pi/2)

# ================================================================ elenco
LINHO = ((242, 236, 220), (204, 194, 170))
VERM = ((168, 44, 36), (122, 28, 24))
AZUL = ((44, 84, 156), (28, 56, 110))
E = {
    # Jesus: o rosto da iconografia tradicional; cabelo castanho comprido repartido, barba cheia, olhar sereno; túnica clara e manto vermelho
    'jesus':     dict(clavos=(150, 60, 44), manto_barra=(206, 160, 80), debrum=(150, 60, 44), pele='oliva', larg=168, maxilar=128, queixo=46, queixo_y=626, olho_dx=80, olho_tam=1.05, iris=(86, 56, 30), nariz='reto', nariz_larg=0.95,
                      cabelo='longo_meio', cor_cabelo=(84, 50, 28), barba='cheia', cor_barba=(76, 44, 24), sobr=13, idade=0.3,
                      roupa=LINHO, manto=VERM, manto_tipo='diagonal', ombro=340, expr='sereno'),
    # Pedro: pescador mais velho e forte, testa alta, cabelo e barba grisalhos e encaracolados, nariz largo; manto azul
    'pedro':     dict(tecido='la', cinto=(120, 80, 46), debrum=(96, 66, 40), manto_barra=(200, 176, 120), pele='morena', larg=188, maxilar=160, queixo=64, queixo_y=630, olho_dx=86, olho_tam=0.92, nariz='largo', nariz_larg=1.35, testa_y=70,
                      cabelo='grisalho_calvo', cor_cabelo=(170, 166, 160), barba='cheia', cor_barba=(186, 182, 176), sobr=18, cor_sobr=(140, 136, 130), idade=0.7,
                      roupa=((150, 110, 70), (112, 78, 46)), manto=AZUL, manto_tipo='diagonal', ombro=390, barriga=20, expr='neutro'),
    # João: o mais jovem, sem barba, cabelo castanho-claro comprido, rosto delicado
    'joao':      dict(debrum=(150, 110, 60), cinto=(150, 110, 60), manto_barra=(220, 196, 130), pele='clara', larg=160, maxilar=118, queixo=40, queixo_y=600, olho_dx=78, olho_tam=1.1, iris=(80, 110, 70), nariz='pequeno',
                      cabelo='longo_liso', cor_cabelo=(150, 100, 56), sobr=10, idade=0.0,
                      roupa=((220, 200, 150), (180, 160, 110)), manto=((60, 120, 90), (40, 88, 64)), manto_tipo='diagonal', ombro=320, expr='sereno'),
    # André: irmão de Pedro, magro, cabelo e barba revoltos, rosto comprido
    'andre':     dict(tecido='la', debrum=(80, 90, 70), barra=(90, 100, 80), barra2=(60, 66, 52), pele='morena', larg=158, maxilar=120, queixo=44, queixo_y=650, olho_dx=76, olho_tam=0.95, nariz='aquilino', cabelo='despenteado',
                      cor_cabelo=(66, 44, 30), barba='cheia', cor_barba=(70, 48, 32), sobr=14, idade=0.45,
                      roupa=((120, 130, 110), (88, 96, 80)), ombro=310, cinto=(90, 60, 36), expr='neutro'),
    # Tomé: cabelo curto, barba curta, rosto quadrado, sobrancelhas grossas, desconfiado
    'tome':      dict(tecido='la', cinto=(110, 70, 40), debrum=(150, 110, 60), manto_barra=(200, 160, 90), pele='oliva', larg=178, maxilar=158, queixo=60, queixo_y=620, olho_dx=80, olho_tam=0.9, nariz='reto', nariz_larg=1.1, cabelo='curto',
                      cor_cabelo=(44, 30, 22), barba='curta', cor_barba=(50, 34, 24), sobr=19, idade=0.35, palpebra=0.1,
                      roupa=((90, 120, 70), (64, 88, 50)), manto=((140, 100, 60), (104, 72, 42)), manto_tipo='ombros', ombro=350, expr='bravo'),
    'disc1':     dict(tecido='la', cinto=(90, 60, 36), debrum=(110, 60, 36), pele='escura', larg=176, maxilar=146, queixo=56, olho_dx=84, nariz='largo', nariz_larg=1.3, cabelo='cacheado', cor_cabelo=(24, 18, 14),
                      barba='curta', cor_barba=(30, 22, 18), idade=0.3, roupa=((160, 90, 60), (120, 64, 40)), ombro=350, expr='neutro'),
    'disc2':     dict(cinto=(140, 100, 60), debrum=(60, 60, 96), pele='clara', larg=170, maxilar=140, queixo=50, olho_dx=80, nariz='arrebitado', cabelo='curto', cor_cabelo=(120, 60, 30),
                      barba='rala', cor_barba=(130, 70, 36), idade=0.15, roupa=((90, 90, 130), (64, 64, 96)), ombro=330, expr='neutro'),
    'disc3':     dict(tecido='la', cinto=(120, 80, 50), debrum=(140, 112, 70), barra=(150, 110, 60), barra_tipo='zigue', pele='morena', larg=182, maxilar=150, queixo=58, olho_dx=84, nariz='aquilino', nariz_larg=1.1, cabelo='calvo', cor_cabelo=(40, 30, 24),
                      barba='longa', cor_barba=(50, 40, 34), idade=0.55, roupa=((180, 150, 100), (140, 112, 70)), ombro=360, barriga=30, expr='neutro'),
    # Maria, mãe de Jesus: véu azul sobre véu branco, rosto suave de meia-idade
    'maria':     dict(debrum=(52, 92, 168), barra=(52, 92, 168), barra2=(244, 240, 230), cinto=(150, 120, 90), pele='oliva', fem=True, larg=150, maxilar=112, queixo=40, queixo_y=600, olho_dx=74, olho_tam=1.05, iris=(70, 50, 34), nariz='pequeno', nariz_larg=0.85,
                      cobertura='veu', veu_cor=(52, 92, 168), veu2=(244, 240, 230), cor_cabelo=(50, 32, 22), sobr=8, idade=0.35, boca_larg=38,
                      labio=(176, 96, 90), roupa=((214, 196, 170), (176, 158, 130)), ombro=300, expr='sereno'),
    # Maria Madalena: cabelo ruivo comprido aparecendo sob o manto vermelho
    'madalena':  dict(debrum=(160, 40, 50), cinto=(160, 40, 50), manto_barra=(220, 170, 90), broche=(220, 170, 90), pele='clara', fem=True, larg=152, maxilar=114, queixo=40, queixo_y=604, olho_dx=76, olho_tam=1.12, iris=(70, 110, 80), nariz='arrebitado', nariz_larg=0.8,
                      cabelo='longo_ruivo', cor_cabelo=(170, 74, 34), sobr=8, idade=0.2, boca_larg=38, labio_grosso=4, labio=(190, 80, 80),
                      roupa=((200, 170, 150), (160, 130, 112)), manto=((160, 40, 50), (116, 26, 36)), manto_tipo='ombros', ombro=300, expr='triste'),
    'marta':     dict(tecido='la', debrum=(196, 150, 70), cinto=(196, 150, 70), barra=(196, 150, 70), barra_tipo='zigue', barra2=(110, 60, 30), pele='morena', fem=True, larg=160, maxilar=128, queixo=46, queixo_y=610, olho_dx=76, olho_tam=0.95, nariz='aquilino', nariz_larg=0.95,
                      cobertura='veu', veu_cor=(196, 150, 70), cor_cabelo=(30, 20, 16), sobr=10, idade=0.45, boca_larg=40,
                      roupa=((150, 96, 60), (112, 68, 40)), ombro=320, expr='triste'),
    'maria_b':   dict(debrum=(120, 90, 130), cinto=(120, 90, 130), pele='oliva', fem=True, larg=148, maxilar=110, queixo=38, queixo_y=598, olho_dx=74, olho_tam=1.1, nariz='pequeno', cobertura='veu', veu_cor=(120, 90, 130),
                      cor_cabelo=(40, 26, 20), sobr=8, idade=0.2, boca_larg=36, roupa=((170, 150, 170), (130, 112, 130)), ombro=290, expr='triste'),
    # os empregados de Caná: um rapaz magro de cabelo raspado e um homem de pele escura, risonho
    'empregado': dict(tecido='la', debrum=(130, 100, 60), pele='morena', larg=164, maxilar=130, queixo=48, olho_dx=78, olho_tam=1.05, nariz='arrebitado', cabelo='raspado', cor_cabelo=(30, 22, 16),
                      idade=0.05, roupa=((176, 150, 110), (136, 112, 76)), cinto=(110, 70, 40), ombro=300, expr='riso'),
    'empregado2': dict(tecido='la', debrum=(96, 80, 60), pele='escura', larg=184, maxilar=160, queixo=62, olho_dx=84, olho_tam=0.95, nariz='largo', nariz_larg=1.4, cabelo='curto', cor_cabelo=(20, 16, 12),
                      barba='rala', cor_barba=(30, 24, 20), idade=0.4, labio_grosso=6, roupa=((130, 120, 100), (96, 88, 72)), cinto=(110, 70, 40), ombro=370, barriga=30, expr='riso'),
    # o mestre-sala, bem vestido e de barba pontuda
    'dirigente': dict(barra=(226, 176, 60), barra_tipo='zigue', barra2=(120, 40, 80), debrum=(226, 176, 60), pele='clara', larg=176, maxilar=140, queixo=48, queixo_y=640, olho_dx=80, olho_tam=0.9, nariz='aquilino', nariz_larg=1.1, cabelo='calvo',
                      cor_cabelo=(90, 60, 40), barba='pontuda', cor_barba=(100, 68, 46), idade=0.55, roupa=((120, 40, 80), (86, 26, 58)), bordado=(226, 176, 60),
                      cinto=(226, 176, 60), ombro=360, barriga=50, expr='riso'),
    'noivo':     dict(barra=(196, 58, 40), barra_tipo='pontos', barra2=(226, 176, 60), debrum=(196, 58, 40), pele='oliva', larg=166, maxilar=134, queixo=46, olho_dx=80, olho_tam=1.05, nariz='reto', cabelo='cacheado', cor_cabelo=(40, 26, 18),
                      barba='rala', idade=0.1, faixa=(226, 176, 60), roupa=LINHO, bordado=(196, 58, 40), cinto=(196, 58, 40), ombro=330, expr='medo'),
    # o oficial do rei: turbante e roupa rica, rosto de homem importante e aflito
    'oficial':   dict(barra=(226, 176, 60), barra_tipo='zigue', barra2=(60, 70, 120), debrum=(226, 176, 60), manto_barra=(226, 176, 60), broche=(226, 176, 60), pele='oliva', larg=180, maxilar=150, queixo=56, olho_dx=82, olho_tam=0.95, nariz='aquilino', nariz_larg=1.15, cobertura='turbante',
                      turbante_cor=(60, 70, 130), joia=(226, 176, 60), barba='curta', cor_barba=(40, 28, 20), cor_cabelo=(40, 28, 20), idade=0.45,
                      roupa=((60, 70, 120), (40, 46, 84)), bordado=(226, 176, 60), manto=VERM, manto_tipo='ombros', cinto=(226, 176, 60), ombro=360, expr='medo'),
    'filho':     dict(debrum=(196, 58, 40), cinto=(196, 58, 40), pele='oliva', crianca=True, larg=170, maxilar=136, queixo=50, queixo_y=590, olho_dx=78, olho_tam=1.25, nariz='pequeno', nariz_larg=0.8,
                      cabelo='cacheado', cor_cabelo=(40, 26, 18), idade=0.0, boca_larg=36, roupa=LINHO, expr='riso'),
    # o homem de Betesda: 38 anos doente, magro, cabelo e barba grisalhos e compridos, olhar cansado
    'paralitico': dict(tecido='la', debrum=(100, 94, 86), cinto=(90, 70, 50), cinto_simples=True, pele='morena', larg=150, maxilar=112, queixo=40, queixo_y=640, olho_dx=74, olho_tam=0.9, nariz='aquilino', nariz_larg=1.0,
                      cabelo='longo_ondulado', cor_cabelo=(120, 112, 104), barba='longa', cor_barba=(140, 132, 124), sobr=12, idade=0.85, palpebra=0.15, olheira=True,
                      roupa=((130, 124, 116), (96, 90, 84)), ombro=280, expr='triste'),
    'menino':    dict(tecido='la', debrum=(64, 104, 64), pele='morena', crianca=True, larg=172, maxilar=138, queixo=50, queixo_y=590, olho_dx=80, olho_tam=1.3, nariz='arrebitado', nariz_larg=0.8,
                      cabelo='despenteado', cor_cabelo=(36, 24, 18), idade=0.0, boca_larg=36, roupa=((90, 140, 90), (64, 104, 64)), cinto=(140, 90, 50), expr='riso'),
    # o cego de nascença: jovem, magro, roupa de mendigo; os olhos ficam fechados até ser curado
    'cego':      dict(tecido='la', debrum=(110, 90, 66), pele='morena', larg=160, maxilar=124, queixo=46, queixo_y=626, olho_dx=78, olho_tam=1.0, nariz='reto', nariz_larg=1.05, cabelo='longo_liso',
                      cor_cabelo=(30, 22, 16), barba='rala', cor_barba=(40, 30, 22), idade=0.2, roupa=((150, 130, 100), (114, 96, 72)), cinto=(90, 60, 36), ombro=300, expr='neutro'),
    # fariseus: xale de oração listrado sobre a cabeça, filactério na testa, barba longa
    'fariseu':   dict(barra=(40, 70, 150), barra2=(226, 176, 60), debrum=(226, 176, 60), cinto=(40, 70, 150), pele='clara', larg=172, maxilar=136, queixo=44, queixo_y=640, olho_dx=78, olho_tam=0.85, nariz='aquilino', nariz_larg=1.2, cobertura='tallit',
                      veu_cor=(240, 236, 224), listra=(40, 70, 150), barba='longa', cor_barba=(196, 190, 180), cor_cabelo=(190, 184, 176), sobr=16,
                      cor_sobr=(170, 166, 160), idade=0.8, palpebra=0.12, roupa=((40, 50, 80), (28, 34, 58)), manto=((240, 236, 224), (204, 196, 180)), manto_tipo='xale',
                      ombro=350, expr='bravo'),
    'fariseu2':  dict(barra=(120, 30, 30), barra2=(226, 176, 60), debrum=(226, 176, 60), cinto=(120, 30, 30), pele='morena', larg=184, maxilar=160, queixo=60, queixo_y=630, olho_dx=84, olho_tam=0.85, nariz='largo', nariz_larg=1.3, cobertura='tallit',
                      veu_cor=(226, 214, 186), listra=(120, 30, 30), barba='cheia', cor_barba=(26, 20, 16), cor_cabelo=(26, 20, 16), sobr=20, idade=0.5,
                      roupa=((90, 50, 50), (64, 34, 34)), manto=((226, 214, 186), (190, 176, 148)), manto_tipo='xale', listra_m=(120, 30, 30), ombro=380, barriga=40, expr='bravo'),
    # Lázaro, saindo do túmulo, enrolado em panos
    'lazaro':    dict(debrum=(210, 204, 190), pele='oliva', larg=162, maxilar=128, queixo=46, olho_dx=78, nariz='reto', cobertura='veu', veu_cor=(236, 232, 220), cor_cabelo=(40, 26, 20),
                      barba='curta', cor_barba=(46, 32, 24), idade=0.35, roupa=((236, 232, 220), (200, 194, 178)), ombro=320, expr='sereno'),
    # uma pessoa de hoje
    'hoje':      dict(tecido='la', debrum=(28, 62, 118), pele='morena', larg=166, maxilar=130, queixo=48, queixo_y=616, olho_dx=80, olho_tam=1.05, nariz='reto', cabelo='cacheado', cor_cabelo=(24, 16, 12),
                      idade=0.15, roupa=((40, 90, 160), (28, 62, 118)), gola='redonda', ombro=330, expr='sereno'),
}
ELENCO = E

SW, SH = 1500, 2100
def sprite(nome, s=0.8, boca='fechada', olhos='abertos', gesto=None, **mud):
    p = dict(E[nome]); p.update({k: v for k, v in mud.items() if v is not None or k in p})
    for k in ('roupa', 'manto'):
        if k in p and isinstance(p[k], list): p[k] = tuple(tuple(x) for x in p[k])
    t = CT.Tela(SW, SH)
    top = 140
    corpo(t, SW/2, top + 700*s, s*(0.9 if p.get('crianca') else 1.0), p, gesto=gesto)
    cabeca(t, SW/2, top, s, p, boca=boca, olhos=olhos)
    img = t.final()
    return img.crop(img.getbbox())

def ficha():
    nomes = list(E)
    cols = 7; cw, ch = 330, 470
    sheet = Image.new('RGB', (cols*cw, math.ceil(len(nomes)/cols)*ch), (70, 50, 40))
    for i, n in enumerate(nomes):
        im = sprite(n, s=0.7, olhos='fechados' if n == 'cego' else 'abertos')
        im.thumbnail((cw - 16, ch - 44))
        x, y = (i % cols)*cw + (cw - im.width)//2, (i//cols)*ch + 8
        sheet.paste(im, (x, y), im)
        ImageDraw.Draw(sheet).text(((i % cols)*cw + 10, (i//cols)*ch + ch - 30), n, fill=(255, 230, 180))
    out = os.path.join(HERE, 'ficha_elenco.png'); sheet.save(out); print(out)

def closes(nomes, out='closes.png'):
    ims = []
    for n in nomes:
        im = sprite(n, s=1.0); im = im.crop((0, 0, im.width, min(im.height, 900))); im.thumbnail((420, 520)); ims.append(im)
    sheet = Image.new('RGB', (len(ims)*430, 530), (70, 50, 40))
    for k, im in enumerate(ims): sheet.paste(im, (k*430 + (430 - im.width)//2, 5), im)
    sheet.save(os.path.join(HERE, out)); print(out)

if __name__ == '__main__':
    ficha()

NOMES = {'jesus': 'Jesus', 'pedro': 'Pedro', 'joao': 'João', 'andre': 'André', 'tome': 'Tomé', 'disc1': 'Discípulo 1', 'disc2': 'Discípulo 2',
         'disc3': 'Discípulo 3', 'maria': 'Maria, mãe de Jesus', 'madalena': 'Maria Madalena', 'marta': 'Marta', 'maria_b': 'Maria de Betânia',
         'empregado': 'Empregado de Caná', 'empregado2': 'Empregado de Caná 2', 'dirigente': 'Mestre-sala de Caná', 'noivo': 'O noivo',
         'oficial': 'O oficial do rei', 'filho': 'O filho do oficial', 'paralitico': 'O homem de Betesda', 'menino': 'O menino dos pães',
         'cego': 'O cego de nascença', 'fariseu': 'Fariseu 1', 'fariseu2': 'Fariseu 2', 'lazaro': 'Lázaro', 'hoje': 'Uma pessoa de hoje'}

def fotos(pasta='fotos_personagens', nomes=None):
    """uma foto por personagem (1200x1500), para o editor aprovar antes do vídeo"""
    from PIL import ImageFont
    d0 = os.path.join(HERE, pasta); os.makedirs(d0, exist_ok=True)
    f = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf', 56)
    for n in (nomes or E):
        bg = Image.new('RGB', (1200, 1500), (0, 0, 0)); a = np.zeros((1500, 1200, 3), np.float32)
        yy = np.linspace(0, 1, 1500)[:, None, None]; a[:] = (np.array([96, 70, 52])*(1 - yy) + np.array([40, 28, 22])*yy)
        bg = Image.fromarray(a.astype(np.uint8))
        im = sprite(n, s=0.62, olhos='fechados' if n == 'cego' else 'abertos'); im.thumbnail((1100, 1330))
        bg.paste(im, ((1200 - im.width)//2, 40), im)
        ImageDraw.Draw(bg).text((600, 1440), NOMES.get(n, n), font=f, fill=(255, 226, 160), anchor='mm', stroke_width=5, stroke_fill=(20, 12, 8))
        bg.save(os.path.join(d0, f'{n}.jpg'), quality=92)
    print(d0)
