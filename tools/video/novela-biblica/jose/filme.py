"""Filme "O irmão que eles venderam" (José do Egito), 16:9, cerca de 8 min, no padrão aprovado (mescla: rosto ref2 +
cenário cartum). Roteiro: docs/video/roteiros/discipulado-jose-do-egito-perdoar.md (com os cortes de §6).
Uso:
  python3 filme.py plano          -> linha do tempo (tempos de cada plano e de cada fala) em linha_do_tempo.json
  python3 filme.py quadros        -> folha de quadros (um quadro por plano) para conferir
  python3 filme.py render         -> filme_sem_audio.mp4 (render paralelo)"""
import hashlib, json, math, os, sys, wave, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'toon'))
import cartum as CT
import cenarios as CN
import elenco as EL
import render_rapido as RR

W, H, FPS = 1920, 1080, 30
FONT = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
OURO = (240, 192, 44)
FALAS = {f['id']: f for f in json.load(open(os.path.join(HERE, 'falas.json'), encoding='utf-8'))}

# ================================================================ adereços desenhados por plano
def prostrados(t, n, y, x0, x1, e=1.0, cores=None):
    """irmãos ajoelhados com o rosto no chão, vistos de frente: costas curvadas, cabeça baixa, mãos no chão"""
    cores = cores or [(170, 60, 40), (50, 80, 140), (70, 112, 70), (200, 150, 80), (120, 80, 60), (150, 150, 120),
                      (110, 130, 90), (150, 110, 150), (196, 160, 110), (90, 60, 46), (120, 38, 26)]
    for i in range(n):
        x = x0 + (x1 - x0)*(i + 0.5)/n + (i % 2)*14
        yy = y + (i % 2)*30*e
        c = cores[i % len(cores)]; cs = tuple(int(v*0.72) for v in c)
        P = lambda a, b: (x + a*e, yy + b*e)
        t.forma([P(-90, 40), P(-100, -30), P(-60, -100), P(0, -120), P(60, -100), P(100, -30), P(90, 40)], c,
                sombra=([P(10, -120), P(60, -100), P(100, -30), P(90, 40), P(20, 40)], cs))
        t.forma([P(-40, 20), P(-46, -30), P(0, -52), P(46, -30), P(40, 20)], (60, 40, 30) if i % 3 else (150, 110, 70))   # nuca/pano
        for sg in (-1, 1):
            t.forma([P(sg*70, 30), P(sg*110, 36), P(sg*112, 56), P(sg*66, 54)], (206, 124, 98), contorno=4)

def barras_prata(t, x, y, n=20, e=1.0):
    for k in range(n):
        bx = x + (k % 5)*46*e - 100*e; by = y - (k // 5)*22*e
        t.forma([(bx, by), (bx + 40*e, by), (bx + 34*e, by - 18*e), (bx + 6*e, by - 18*e)], (200, 208, 220), suave=False, contorno=3,
                sombra=([(bx + 22*e, by), (bx + 40*e, by), (bx + 34*e, by - 18*e), (bx + 20*e, by - 18*e)], (140, 150, 166)))

def capa(t, x, y, e=1.0):
    P = lambda a, b: (x + a*e, y + b*e)
    t.forma([P(-60, -120), P(80, -110), P(120, 60), P(60, 160), P(-40, 170), P(-110, 40)], (120, 80, 52),
            sombra=([P(40, -110), P(80, -110), P(120, 60), P(60, 160), P(30, 100)], (86, 56, 36)))
    for k in range(3):
        t.linha([P(-30 + k*40, -90), P(-50 + k*46, 150)], w=3)

def mesa_banquete(t):
    t.forma([(-20, 820), (W + 20, 810), (W + 20, H + 20), (-20, H + 20)], CT.MADEIRA, suave=False,
            sombra=([(-20, 980), (W + 20, 970), (W + 20, H + 20), (-20, H + 20)], CT.MADEIRA_S))
    for k in range(10):
        x = 120 + k*180
        t.elipse(x, 860, 60, 18, (236, 230, 214), contorno=4)
        t.elipse(x, 850, 34, 12, (190, 120, 60), contorno=3)
    t.elipse(1700, 860, 110, 30, (236, 230, 214), contorno=5)                # o prato de Benjamim, cinco vezes maior
    for k in range(5):
        t.elipse(1660 + k*20, 836 - (k % 2)*14, 34, 20, (190, 120, 60), contorno=3)

def marcas_parede(t):
    for k in range(5):
        for q in range(4):
            t.linha([(300 + k*70 + q*12, 300), (300 + k*70 + q*12, 360)], w=4, cor=(30, 26, 30))
        t.linha([(296 + k*70, 340), (346 + k*70, 316)], w=4, cor=(30, 26, 30))

def sacos_fila(t, aberto=None, copo=False):
    for k in range(11):
        x = 140 + k*150; y = 980 - (k % 2)*20
        CN.saco(t, x, y, 0.8, aberto=(aberto == k))
    if copo:
        CN.copo_prata(t, 140 + 10*150, 870, 0.55)

def bau_prata(t):
    t.forma([(1500, 980), (1500, 860), (1800, 860), (1800, 980)], (120, 70, 40), suave=False)
    barras_prata(t, 1660, 860, 15, 0.9)

def montes_trigo(t):
    for k, (x, w, h) in enumerate(((700, 260, 200), (1000, 320, 260), (1340, 280, 210), (1640, 240, 180))):
        t.forma([(x - w/2, 1000), (x - w*0.3, 1000 - h*0.7), (x, 1000 - h), (x + w*0.3, 1000 - h*0.7), (x + w/2, 1000)], (232, 190, 90),
                sombra=([(x, 1000 - h), (x + w*0.3, 1000 - h*0.7), (x + w/2, 1000), (x + 20, 1000)], (196, 150, 60)))
        for q in range(8):
            xx = x - w*0.35 + q*w*0.1
            t.linha([(xx, 990 - h*0.2), (xx + 6, 980 - h*0.45)], w=2, cor=(176, 130, 50))

def bebe(t, x, y):
    """o primeiro filho de José, Manassés, enrolado em linho, no colo"""
    t.forma([(x - 170, y + 40), (x - 150, y - 50), (x + 130, y - 80), (x + 190, y - 10), (x + 160, y + 60), (x - 100, y + 90)], (244, 236, 216),
            sombra=([(x - 170, y + 40), (x + 160, y + 60), (x - 100, y + 90)], (204, 190, 160)))
    t.elipse(x + 120, y - 60, 52, 48, (232, 150, 120), contorno=5)
    t.linha([(x + 100, y - 62), (x + 112, y - 58)], w=3); t.linha([(x + 132, y - 62), (x + 144, y - 58)], w=3)
    t.linha([(x + 110, y - 36), (x + 122, y - 32), (x + 134, y - 36)], w=3)
    for k in range(3):
        t.linha([(x - 120 + k*60, y - 30), (x - 90 + k*60, y + 70)], w=3)

def corda(t, x, y, e=1.0):
    """Simeão amarrado: voltas de corda sobre o peito e os braços"""
    for k in range(3):
        yy = y + k*70*e
        t.linha([(x - 330*e, yy + 20*e), (x, yy + 40*e), (x + 330*e, yy + 20*e)], w=16*e, cor=CT.INK)
        t.linha([(x - 330*e, yy + 20*e), (x, yy + 40*e), (x + 330*e, yy + 20*e)], w=10*e, cor=(196, 160, 100))

def botao_seguir(t, a=1.0):
    t.d.rounded_rectangle([780*CT.S, 470*CT.S, 1140*CT.S, 590*CT.S], radius=60*CT.S, fill=(220, 40, 40, int(255*a)), outline=CT.INK, width=int(6*CT.S))

# ================================================================ planos
# p: fundo, falas, pre/pos (s), pers [(nome, x_centro, y_topo, s, {voz, espelho, gesto, mud})], ad (adereços), cam (zoom inicial, final,
#    centro inicial, final), fx (poeira/estrelas/brilho), cor (multiplicadores RGB), sfx [(nome, s)], titulo
def per(nome, x, y, s, **kw): return (nome, x, y, s, kw)
PLANOS = [
 dict(fundo='estrada', falas=[1], pre=1.0, ad=lambda t: sacos_fila(t), pers=[per('admin', 1500, 120, 0.62, voz='administrador', espelho=True)], cam=(1.0, 1.08), sfx=[('prata', 0.2)]),
 dict(fundo='estrada', falas=[2], ad=lambda t: sacos_fila(t), pers=[per('irmao_x1', 1250, 300, 0.42), per('irmao_x3', 1550, 320, 0.42), per('juda_v', 640, 130, 0.62, voz='juda', gesto='mostra', expr='bravo')], cam=(1.04, 1.0)),
 dict(fundo='estrada', falas=[3], pre=0.5, pos=1.0, ad=lambda t: sacos_fila(t, aberto=10, copo=True), pers=[per('benjamim', 1600, 420, 0.5, espelho=True)], cam=(1.0, 1.25, (960, 540), (1480, 760)), sfx=[('prata', 1.6), ('susto', 2.6)]),
 dict(fundo='salao', falas=[4], pre=0.5, ad=lambda t: prostrados(t, 11, 1000, 120, 1800, 1.0), pers=[per('jose', 800, 40, 0.62)], cam=(1.0, 1.06)),
 dict(fundo='salao', falas=[5], pos=3.2, pers=[per('jose', 800, 20, 1.0, lagrima=True, olhar=-0.35)], cam=(1.0, 1.12, (800, 420), (800, 380)), sfx=[('sting', 6.0)], titulo=('O IRMÃO QUE', 'ELES VENDERAM', 6.4)),
 # ---- Ato 1, o poço
 dict(fundo='tenda', falas=[6], pre=0.6, pers=[per('irmao1', 1500, 330, 0.42, espelho=True), per('irmao2', 1720, 340, 0.42, espelho=True), per('jaco', 520, 150, 0.6), per('jose17', 1040, 190, 0.58, expr='riso')], cam=(1.0, 1.05)),
 dict(fundo='dota_vazio', falas=[7], pers=[per('irmao1', 1350, 260, 0.5, espelho=True), per('irmao2', 1650, 280, 0.5, espelho=True), per('jose17', 600, 150, 0.6, voz='jose', expr='riso')], cam=(1.0, 1.04)),
 dict(fundo='campo_sonho', falas=[8], pos=0.8, cam=(1.0, 1.15, (960, 600), (960, 640)), fx='brilho'),
 dict(fundo='dota_vazio', falas=[9], pers=[per('irmao1', 900, 60, 0.95, voz='irmao1', expr='riso', espelho=True)], cam=(1.0, 1.06)),
 dict(fundo='ceu_sonho', falas=[76], pos=0.8, cam=(1.0, 1.12, (960, 540), (960, 500)), fx='brilho'),
 dict(fundo='tenda', falas=[77], pers=[per('jose17', 1350, 200, 0.55, espelho=True, expr='medo'), per('jaco', 640, 110, 0.7, voz='jaco', gesto='aponta', expr='bravo')], cam=(1.0, 1.04)),
 dict(fundo='tenda', falas=[78], pers=[per('irmao1', 560, 230, 0.5, expr='bravo'), per('irmao2', 860, 250, 0.48, expr='bravo'), per('jaco', 1400, 150, 0.6, espelho=True, expr='sereno', olhar=0.4)], cam=(1.0, 1.06)),
 dict(fundo='dota', falas=[10], pre=0.4, pers=[per('jose17', 260, 520, 0.22), per('irmao1', 1300, 160, 0.62, voz='irmao1', gesto='aponta', espelho=True, expr='bravo')], cam=(1.0, 1.04), sfx=[('vento', 0.0)]),
 dict(fundo='dota', falas=[11], pers=[per('irmao2', 960, 60, 0.95, voz='irmao2', expr='riso')], cam=(1.05, 1.0)),
 dict(fundo='dota', falas=[12], pers=[per('ruben', 900, 120, 0.7, voz='ruben', gesto='mostra')], cam=(1.0, 1.05)),
 dict(fundo='dota', falas=[13], pre=0.3, ad=lambda t: CN.tunica(t, 600, 840, 0.55, 0.4), pers=[per('irmao1', 1350, 260, 0.45), per('irmao2', 1620, 280, 0.45, espelho=True), per('irmao_x0', 1080, 300, 0.42)], cam=(1.0, 1.06)),
 dict(fundo='poco_dentro', falas=[], pre=4.0, pers=[per('jose17', 960, 330, 0.36, expr='medo', olhar=0.0)], cam=(1.12, 1.0), sfx=[('eco', 0.2)]),
 dict(fundo='deserto', falas=[14], pre=0.4, pers=[per('juda', 520, 130, 0.66, voz='juda', espelho=False)], cam=(1.0, 1.05), sfx=[('camelos', 0.0)]),
 dict(fundo='deserto', falas=[15], pers=[per('juda', 560, 130, 0.66, voz='juda', gesto='aponta', expr='riso')], cam=(1.03, 1.0)),
 dict(fundo='deserto', falas=[16], pre=0.6, pos=0.8, ad=lambda t: barras_prata(t, 960, 1000, 20, 1.6), pers=[per('jose17', 300, 380, 0.4, expr='triste')], cam=(1.0, 1.15, (960, 700), (960, 820)), sfx=[('prata', 0.3)]),
 dict(fundo='dota', falas=[17], pre=0.3, pers=[per('ruben', 900, 120, 0.7, voz='ruben', expr='medo')], cam=(1.0, 1.08)),
 dict(fundo='tenda', falas=[18], ad=lambda t: CN.tunica(t, 1250, 760, 0.6, 0.0, sangue=True), pers=[per('irmao2', 1500, 140, 0.62, voz='irmao2', espelho=True, expr='neutro')], cam=(1.0, 1.05)),
 dict(fundo='tenda', falas=[19], pers=[per('jaco', 760, 90, 0.85, voz='jaco', expr='medo')], cam=(1.0, 1.06)),
 dict(fundo='tenda', falas=[20], pos=1.0, pers=[per('jaco', 900, 60, 0.95, olhos='fechados', expr='triste')], cam=(1.0, 1.1), cor=(0.85, 0.8, 0.85)),
 # ---- Ato 2, a capa
 dict(fundo='casa_egito', falas=[21], pre=0.6, pers=[per('potifar', 1500, 160, 0.6, espelho=True), per('jose_esc', 700, 150, 0.62, barba=None, expr='sereno')], cam=(1.0, 1.05)),
 dict(fundo='casa_egito', falas=[22], pers=[per('mulher', 1300, 120, 0.68, espelho=True, expr='sereno', olhar=-0.5), per('jose_esc', 420, 330, 0.4, barba=None, expr='neutro')], cam=(1.0, 1.05)),
 dict(fundo='casa_egito', falas=[23], pers=[per('jose_esc', 900, 80, 0.85, voz='jose', barba=None, expr='bravo')], cam=(1.0, 1.06)),
 dict(fundo='casa_egito', falas=[24], pre=0.4, ad=lambda t: capa(t, 1150, 760, 1.2), pers=[per('mulher', 1500, 140, 0.62, espelho=True, expr='riso')], cam=(1.0, 1.12, (960, 540), (1200, 640)), sfx=[('passos', 0.1)]),
 dict(fundo='casa_egito', falas=[25], ad=lambda t: capa(t, 1180, 720, 0.9), pers=[per('potifar', 520, 150, 0.62, expr='bravo'), per('mulher', 1380, 130, 0.64, voz='mulher', espelho=True, gesto='aponta', expr='bravo')], cam=(1.0, 1.04)),
 # ---- Ato 3, a cadeia
 dict(fundo='cadeia', falas=[26], pre=0.6, pers=[per('jose_esc', 960, 160, 0.62, expr='triste')], cam=(1.0, 1.08), sfx=[('porta', 0.0)], cor=(0.9, 0.9, 1.0)),
 dict(fundo='cadeia', falas=[27], pers=[per('copeiro', 560, 230, 0.55), per('copeiro', 1420, 230, 0.55, espelho=True, tiara=(90, 90, 160), roupa=((200, 190, 160), (160, 150, 120))), per('jose_esc', 980, 140, 0.6, expr='sereno')], cam=(1.0, 1.04)),
 dict(fundo='cadeia', falas=[28], pers=[per('copeiro', 1420, 200, 0.6, espelho=True, expr='neutro'), per('jose_esc', 680, 120, 0.66, voz='jose', gesto='mostra', expr='sereno')], cam=(1.0, 1.04)),
 dict(fundo='cadeia', falas=[29], pers=[per('jose_esc', 900, 60, 0.92, voz='jose', expr='triste')], cam=(1.0, 1.05)),
 dict(fundo='cadeia', falas=[30], pers=[per('jose_esc', 900, 40, 1.05, voz='jose', expr='triste', lagrima=True)], cam=(1.04, 1.1)),
 dict(fundo='cadeia', falas=[79], pre=0.4, pers=[per('copeiro', 600, 200, 0.6, expr='riso'), per('copeiro', 1350, 220, 0.58, espelho=True, expr='medo', tiara=(90, 90, 160), roupa=((200, 190, 160), (160, 150, 120)))], cam=(1.0, 1.05)),
 dict(fundo='cadeia', falas=[31], pre=0.4, pos=1.4, ad=marcas_parede, pers=[per('jose_esc', 1200, 300, 0.5, expr='triste', olhos='fechados')], cam=(1.0, 1.1, (960, 540), (700, 430)), sfx=[('porta', 0.6)], cor=(0.85, 0.85, 0.95)),
 # ---- Ato 4, o palácio
 dict(fundo='nilo_vacas', falas=[32], pre=0.4, cam=(1.0, 1.1)),
 dict(fundo='trono', falas=[33], pers=[per('rei', 1400, 130, 0.6, espelho=True, expr='neutro'), per('copeiro', 600, 200, 0.6, voz='copeiro', expr='medo')], cam=(1.0, 1.04)),
 dict(fundo='trono', falas=[34], pers=[per('copeiro', 900, 80, 0.85, voz='copeiro', expr='triste')], cam=(1.0, 1.06)),
 dict(fundo='cadeia', falas=[35], pre=0.2, pers=[per('jose', 960, 140, 0.62, colar=False, expr='sereno')], cam=(1.12, 1.0), sfx=[('passos_rapidos', 0.0)], cor=(1.08, 1.02, 0.95)),
 dict(fundo='trono', falas=[36], pers=[per('rei', 1450, 150, 0.56, espelho=True), per('jose', 640, 140, 0.62, voz='jose', colar=False, gesto='mostra', expr='sereno')], cam=(1.0, 1.04)),
 dict(fundo='fartura_fome', falas=[37], pre=0.3, cam=(1.0, 1.06)),
 dict(fundo='trono', falas=[80], pers=[per('rei', 1450, 150, 0.56, espelho=True, expr='neutro'), per('jose', 640, 140, 0.62, voz='jose', colar=False, gesto='mostra', expr='sereno')], cam=(1.0, 1.05)),
 dict(fundo='trono', falas=[38], pers=[per('rei', 960, 60, 0.92, voz='rei', expr='sereno')], cam=(1.0, 1.05)),
 dict(fundo='trono', falas=[39], pos=1.2, pers=[per('jose', 640, 140, 0.62, expr='sereno'), per('rei', 1400, 130, 0.6, voz='rei', espelho=True, gesto='mostra')], cam=(1.0, 1.06), sfx=[('sting', 3.6)], fx='poeira'),
 dict(fundo='armazem', falas=[81], pre=0.4, ad=montes_trigo, pers=[per('jose', 400, 300, 0.45, expr='riso')], cam=(1.0, 1.08)),
 dict(fundo='salao', falas=[82, 83], pre=0.4, pos=1.2, ad=lambda t: bebe(t, 800, 800), pers=[per('jose', 800, 60, 0.7, voz='jose', expr='sereno', lagrima=True)], cam=(1.0, 1.08)),
 # ---- Ato 5, os sacos de trigo
 dict(fundo='armazem', falas=[40], pre=0.4, ad=lambda t: prostrados(t, 10, 1010, 300, 1700, 0.8), pers=[per('jose', 1500, 220, 0.42, espelho=True)], cam=(1.0, 1.08)),
 dict(fundo='campo_sonho', falas=[], pre=1.6, cam=(1.0, 1.1), fx='brilho', sfx=[('sting', 0.1)]),
 dict(fundo='salao', falas=[41], pers=[per('jose', 800, 30, 1.0, expr='neutro', olhar=-0.35, lagrima=True)], cam=(1.0, 1.08, (800, 420), (800, 400))),
 dict(fundo='salao', falas=[42], pers=[per('jose', 800, 60, 0.75, voz='jose', expr='bravo')], cam=(1.0, 1.05)),
 dict(fundo='salao', falas=[43], pers=[per('irmao_x1', 1300, 300, 0.45), per('juda_v', 760, 130, 0.66, voz='juda', gesto='mostra', expr='medo')], cam=(1.0, 1.04)),
 dict(fundo='salao', falas=[44], pos=0.6, pers=[per('jose', 800, 30, 1.0, voz='jose', expr='bravo')], cam=(1.06, 1.12), sfx=[('porta', 1.4)]),
 dict(fundo='salao', falas=[84], pers=[per('jose', 800, 60, 0.75, voz='jose', gesto='aponta', expr='bravo')], cam=(1.0, 1.05)),
 dict(fundo='salao', falas=[45], pre=0.3, pers=[per('irmao_x3', 1500, 260, 0.48, espelho=True), per('ruben', 1150, 200, 0.55, espelho=True), per('irmao1', 640, 130, 0.64, voz='irmao1', expr='triste', idade=0.4)], cam=(1.0, 1.04)),
 dict(fundo='salao', falas=[46], pers=[per('jose', 300, 260, 0.45, expr='neutro', olhar=0.5), per('ruben', 1150, 120, 0.68, voz='ruben', espelho=True, expr='bravo', gesto='aponta')], cam=(1.0, 1.04)),
 dict(fundo='casa_egito_noite', falas=[47], pos=0.8, pers=[per('jose', 960, 120, 0.7, expr='triste', olhos='fechados')], cam=(1.0, 1.08)),
 dict(fundo='salao', falas=[85], pre=0.3, pos=1.0, ad=lambda t: corda(t, 960, 700, 1.0), pers=[per('ruben', 500, 300, 0.48, expr='medo'), per('juda_v', 1450, 280, 0.5, espelho=True, expr='triste'), per('irmao1', 960, 150, 0.75, expr='medo', idade=0.4)], cam=(1.0, 1.06), sfx=[('porta', 0.4)]),
 dict(fundo='acampamento', falas=[48], pre=0.4, ad=lambda t: CN.saco(t, 960, 1020, 1.2, aberto=True), pers=[per('irmao2', 1450, 200, 0.6, voz='irmao2', espelho=True, expr='medo')], cam=(1.0, 1.05), sfx=[('prata', 0.4), ('fogo', 0.0)]),
 dict(fundo='acampamento', falas=[49], pers=[per('irmao1', 600, 140, 0.66, voz='irmao1', expr='medo', idade=0.4), per('ruben', 1350, 220, 0.55, espelho=True, expr='medo')], cam=(1.0, 1.05)),
 dict(fundo='tenda', falas=[50], pers=[per('benjamim', 1180, 260, 0.52, expr='triste'), per('jaco', 760, 130, 0.66, voz='jaco', expr='bravo')], cam=(1.0, 1.04)),
 dict(fundo='tenda', falas=[51], pers=[per('juda_v', 900, 110, 0.72, voz='juda', expr='sereno')], cam=(1.0, 1.06)),
 # ---- Ato 6, o banquete e o copo
 dict(fundo='salao', falas=[86], pre=0.4, pers=[per('benjamim', 960, 80, 0.85, expr='neutro', olhar=0.3)], cam=(1.0, 1.06)),
 dict(fundo='salao', falas=[52], pre=0.4, pers=[per('benjamim', 1400, 240, 0.55, espelho=True, expr='medo'), per('jose', 640, 120, 0.68, voz='jose', expr='sereno', lagrima=True)], cam=(1.0, 1.05)),
 dict(fundo='casa_egito_noite', falas=[], pre=3.2, pers=[per('jose', 960, 120, 0.7, expr='triste', olhos='fechados', lagrima=True)], cam=(1.0, 1.06)),
 dict(fundo='salao', falas=[53], pre=0.3, pos=0.8, ad=mesa_banquete, pers=[per(n, 160 + i*172, 400 - i*4, 0.36) for i, n in enumerate(['ruben', 'irmao1', 'irmao_x0', 'irmao2', 'juda_v', 'irmao_x1', 'irmao_x2', 'irmao_x3', 'irmao_x4'])] + [per('benjamim', 1700, 380, 0.38, expr='riso', olhar=-0.6)], cam=(1.0, 1.1, (960, 540), (1300, 600)), sfx=[('riso', 5.0)]),
 dict(fundo='salao', falas=[54], pers=[per('admin', 1450, 170, 0.6, espelho=True), per('jose', 660, 110, 0.68, voz='jose', gesto='aponta', expr='neutro')], cam=(1.0, 1.04)),
 dict(fundo='estrada', falas=[55], pre=0.3, pos=0.6, ad=lambda t: sacos_fila(t, aberto=10, copo=True), pers=[per('benjamim', 1600, 420, 0.5, espelho=True)], cam=(1.25, 1.0, (1480, 760), (960, 540)), sfx=[('prata', 0.4)], cor=(0.95, 0.9, 0.85)),
 dict(fundo='salao', falas=[56], ad=lambda t: prostrados(t, 11, 1010, 120, 1800, 0.9), pers=[per('jose', 800, 60, 0.62, voz='jose', gesto='aponta', expr='neutro')], cam=(1.0, 1.05)),
 # ---- Ato 7, Judá
 dict(fundo='salao', falas=[57], pre=0.6, pers=[per('juda_v', 900, 60, 0.92, voz='juda', expr='triste')], cam=(1.0, 1.06)),
 dict(fundo='salao', falas=[58], pers=[per('jose', 800, 30, 1.0, expr='neutro', lagrima=True, olhar=-0.3)], cam=(1.0, 1.08)),
 dict(fundo='salao', falas=[59], pre=0.2, pers=[per('benjamim', 1500, 320, 0.5, espelho=True, expr='triste'), per('juda_v', 760, 60, 0.85, voz='juda', expr='triste', lagrima=True)], cam=(1.0, 1.06)),
 dict(fundo='salao', falas=[60], pre=0.4, pos=0.8, pers=[per('jose', 800, 20, 1.05, expr='triste', lagrima=True)], cam=(1.0, 1.1)),
 # ---- Ato 8, Eu sou José
 dict(fundo='salao', falas=[61], pre=0.2, pers=[per('jose', 800, 80, 0.72, voz='jose', gesto='aponta', expr='bravo')], cam=(1.06, 1.0), sfx=[('porta', 1.6)]),
 dict(fundo='salao', falas=[62], pre=1.4, pos=1.2, pers=[per('jose', 800, 20, 1.05, voz='jose', expr='triste', lagrima=True)], cam=(1.0, 1.12), sfx=[('sting', 0.2)]),
 dict(fundo='salao', falas=[63], pers=[per('irmao1', 1500, 300, 0.48, espelho=True, expr='medo'), per('ruben', 1250, 260, 0.5, espelho=True, expr='medo'), per('jose', 620, 110, 0.68, voz='jose', gesto='mostra', expr='sereno', lagrima=True)], cam=(1.0, 1.04)),
 dict(fundo='salao', falas=[64], pers=[per('irmao_x3', 400, 320, 0.48, expr='medo'), per('ruben', 1450, 280, 0.5, espelho=True, expr='medo'), per('juda_v', 920, 160, 0.66, expr='medo', lagrima=True)], cam=(1.0, 1.06)),
 dict(fundo='salao', falas=[65], pos=0.6, pers=[per('jose', 800, 30, 1.0, voz='jose', expr='sereno', lagrima=True)], cam=(1.0, 1.08)),
 dict(fundo='salao', falas=[66], ad=bau_prata, pers=[per('benjamim', 1080, 200, 0.6, expr='riso', lagrima=True, espelho=True), per('jose', 760, 160, 0.62, expr='riso', lagrima=True)], cam=(1.0, 1.06), sfx=[('prata', 2.6)]),
 dict(fundo='estrada', falas=[67], pos=0.8, pers=[per('irmao_x0', 1350, 340, 0.42, espelho=True), per('irmao2', 1600, 320, 0.42, espelho=True), per('jose', 560, 140, 0.62, voz='jose', gesto='aponta', expr='riso')], cam=(1.0, 1.04), sfx=[('riso', 2.0)]),
 # ---- Epílogo
 dict(fundo='canaa_fora', falas=[68], pre=0.3, pers=[per('irmao2', 1200, 150, 0.66, voz='irmao2', expr='riso', espelho=True)], cam=(1.0, 1.04)),
 dict(fundo='canaa_fora', falas=[69], pos=0.8, pers=[per('jaco', 800, 90, 0.82, voz='jaco', expr='riso', lagrima=True)], cam=(1.0, 1.08)),
 dict(fundo='canaa_fora', falas=[87, 88], pre=0.6, pos=1.6, pers=[per('jaco', 1080, 140, 0.68, voz='jaco', espelho=True, expr='riso', lagrima=True, olhos='fechados'), per('jose', 820, 150, 0.66, expr='triste', lagrima=True, olhos='fechados')], cam=(1.0, 1.1), fx='poeira'),
 dict(fundo='tenda', falas=[70], pre=0.5, pers=[per('irmao1', 1400, 230, 0.5, espelho=True, expr='medo', idade=0.6), per('ruben', 560, 220, 0.52, expr='medo', idade=0.6), per('juda_v', 980, 170, 0.6, expr='medo', idade=0.7)], cam=(1.0, 1.05), cor=(0.8, 0.8, 0.9)),
 dict(fundo='salao', falas=[71], ad=lambda t: prostrados(t, 10, 1010, 180, 1740, 0.9), pers=[per('jose', 800, 60, 0.62, expr='triste', idade=0.3)], cam=(1.0, 1.05)),
 dict(fundo='salao', falas=[72], pers=[per('jose', 800, 30, 1.0, voz='jose', expr='triste', lagrima=True, idade=0.3)], cam=(1.0, 1.06)),
 dict(fundo='salao', falas=[73], pos=1.6, pers=[per('jose', 800, 20, 1.05, voz='jose', expr='sereno', lagrima=True, idade=0.3)], cam=(1.06, 1.16), fx='poeira', sfx=[('sting', 0.1)]),
 dict(fundo='nilo_final', falas=[74], pre=0.6, pos=0.6, pers=[per('jose', 960, 560, 0.3, expr='sereno')], cam=(1.0, 1.06)),
 dict(fundo='nilo_final', falas=[75], pos=0.6, pers=[per('jose', 960, 560, 0.3, expr='sereno')], cam=(1.06, 1.1), seguir=True),
 dict(fundo='cartela', falas=[], pre=7.0, cartela=True),
]
GAP = 0.45                                                   # pausa entre falas do mesmo plano

def linha_do_tempo():
    t = 0.0; out = []
    for i, p in enumerate(PLANOS):
        ini = t; t += p.get('pre', 0.5)
        fl = []
        for k, fid in enumerate(p['falas']):
            fl.append((fid, round(t, 3))); t += FALAS[fid]['dur'] + (GAP if k < len(p['falas']) - 1 else 0)
        t += p.get('pos', 1.0)
        out.append(dict(i=i, ini=round(ini, 3), fim=round(t, 3), falas=fl))
    return out

# ================================================================ fundos, sprites e envelopes (pré-calculados)
FUNDOS = {}
def fundo(nome):
    if nome not in FUNDOS:
        cache = os.path.join(HERE, 'cache', f'fundo_{nome}.png')
        if os.path.exists(cache):
            FUNDOS[nome] = Image.open(cache).convert('RGBA')
        else:
            if nome == 'dota_vazio': im = CN.dota(poco=False)
            elif nome == 'casa_egito_noite': im = CN.casa_egito(noite=True)
            else: im = CN.CENAS[nome]()
            os.makedirs(os.path.dirname(cache), exist_ok=True); im.save(cache); FUNDOS[nome] = im
    return FUNDOS[nome]

SPR = {}
def chave(nome, s, boca, olhos, kw):
    mud = {k: v for k, v in kw.items() if k not in ('voz', 'espelho', 'gesto')}
    return (nome, round(s, 3), boca, olhos, kw.get('gesto'), json.dumps(mud, sort_keys=True, default=str))

def _faz_sprite(args):
    nome, s, boca, olhos, gesto, mud = args
    mud = json.loads(mud)
    for k in ('roupa', 'tiara'):
        if k in mud and isinstance(mud[k], list):
            mud[k] = tuple(tuple(x) if isinstance(x, list) else x for x in mud[k])
    olhos = mud.pop('olhos', olhos)
    return args, EL.sprite(nome, s=s, boca=boca, olhos=olhos, gesto=gesto, **mud)

def prepara_sprites(procs=4):
    pedidos = set()
    for p in PLANOS:
        for (nome, x, y, s, kw) in p.get('pers', []):
            estados = [('fechada', 'abertos'), ('fechada', 'fechados')]
            if kw.get('voz'): estados.append(('aberta', 'abertos'))
            for boca, olhos in estados:
                pedidos.add(chave(nome, s, boca, olhos, kw))
    falta = [k for k in pedidos if k not in SPR]
    cache = os.path.join(HERE, 'cache', 'sprites')
    os.makedirs(cache, exist_ok=True)
    def arq(k): return os.path.join(cache, hashlib.md5(json.dumps(k).encode()).hexdigest() + '.png')
    novos = []
    for k in falta:
        if os.path.exists(arq(k)): SPR[k] = Image.open(arq(k)).convert('RGBA')
        else: novos.append(k)
    if novos:
        import multiprocessing as mp
        with mp.get_context('fork').Pool(procs) as pool:
            for k, im in pool.imap_unordered(_faz_sprite, novos):
                SPR[k] = im; im.save(arq(k))
    print('sprites:', len(pedidos), 'novos:', len(novos))

ENV = {}
def envelope(fid):
    """volume da fala por quadro (boca abre quando passa do limiar)"""
    if fid not in ENV:
        w = wave.open(os.path.join(HERE, 'voz', 'proc', f'fala{fid}.wav'))
        a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32)/32768
        hop = w.getframerate()//FPS
        n = len(a)//hop
        rms = np.sqrt(np.mean(a[:n*hop].reshape(n, hop)**2, axis=1))
        ENV[fid] = rms/(rms.max() + 1e-6)
    return ENV[fid]

PALAVRAS = {}
def palavras(fid):
    """palavras da fala (o texto do roteiro) com o tempo de cada uma (do scribe; se a contagem não bater, reparte)"""
    if fid not in PALAVRAS:
        txt = FALAS[fid]['fala'].split()
        stt = json.load(open(os.path.join(HERE, 'voz', 'stt', f'fala{fid}.json')))
        ws = [w for w in stt['words'] if w['type'] == 'word']
        if len(ws) == len(txt):
            PALAVRAS[fid] = [(txt[i], ws[i]['start'], ws[i]['end']) for i in range(len(txt))]
        else:
            d = FALAS[fid]['dur']; tot = sum(len(x) for x in txt)
            acc = 0.0; out = []
            for x in txt:
                dd = d*len(x)/tot; out.append((x, acc, acc + dd)); acc += dd
            PALAVRAS[fid] = out
    return PALAVRAS[fid]

def blocos(fid):
    """legenda em blocos de até 4 palavras / 24 letras, como na referência"""
    ws = palavras(fid); out = []; cur = []
    for w in ws:
        if cur and (len(cur) >= 4 or sum(len(x[0]) + 1 for x in cur) + len(w[0]) > 24):
            out.append(cur); cur = []
        cur.append(w)
        if w[0][-1] in '.!?;:' and len(cur) >= 2:
            out.append(cur); cur = []
    if cur: out.append(cur)
    return [(b, b[0][1], b[-1][2]) for b in out]

# ================================================================ composição de um quadro
TL = None
ESTATICO = {}
def base_plano(i):
    """fundo + adereços do plano (sem personagens), em cache"""
    if i not in ESTATICO:
        p = PLANOS[i]
        if p.get('cartela'):
            ESTATICO[i] = fundo('cartela').copy(); return ESTATICO[i]
        img = fundo(p['fundo']).copy()
        if p.get('ad'):
            t = CT.Tela(); p['ad'](t); ad = t.final()
            if not p.get('pers'): img.alpha_composite(ad)
            else: ESTATICO[(i, 'ad')] = ad
        ESTATICO[i] = img
    return ESTATICO[i]

def fala_ativa(i, tt):
    """(fid, tempo dentro da fala) da fala tocando no tempo tt do filme, dentro do plano i"""
    for fid, t0 in TL[i]['falas']:
        if t0 <= tt < t0 + FALAS[fid]['dur']: return fid, tt - t0
    return None, 0

def pisca(nome, x, f):
    per_ = 95 + (sum(map(ord, nome)) % 40); off = int(x*7) % per_
    return (f + off) % per_ < 4

FT = ImageFont.truetype(FONT, 62)
FT_T = ImageFont.truetype(FONT, 110)
FT_C = ImageFont.truetype(FONT, 58); FT_C2 = ImageFont.truetype(FONT, 40)

def legenda(img, bloco):
    d = ImageDraw.Draw(img)
    pal = [w[0] for w in bloco]
    dest = max(range(len(pal)), key=lambda k: len(pal[k].strip('.,!?;:')))
    tw = d.textlength(' '.join(pal), font=FT); x = W/2 - tw/2; y = 990
    for k, p in enumerate(pal):
        d.text((x, y), p, font=FT, fill=OURO if k == dest and len(p) > 3 else (255, 255, 255), anchor='lm', stroke_width=7, stroke_fill=(10, 6, 4))
        x += d.textlength(p + ' ', font=FT)

def poeira(img, f, n=60, seed=3, cor=(255, 230, 180)):
    r = np.random.default_rng(seed)
    lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for k in range(n):
        x0, y0, v = r.uniform(0, W), r.uniform(0, H), r.uniform(0.3, 1.2)
        x = (x0 + f*v*0.8) % W; y = (y0 - f*v*0.5) % H; rr = r.uniform(1.5, 3.5)
        a = int(120 + 100*math.sin(f*0.05 + k))
        d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=cor + (max(0, a),))
    img.alpha_composite(lay)

YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)
VIG = np.clip(1 - 0.22*(((XX - W*0.5)/(W*0.75))**2 + ((YY - H*0.45)/(H*0.8))**2), 0.7, 1)[..., None]
GRAOS = [np.random.default_rng(k).normal(0, 2.5, (H, W, 1)).astype(np.float32) for k in range(6)]

def quadro(f):
    tt = f/FPS
    i = next(k for k, s in enumerate(TL) if s['ini'] <= tt < s['fim']) if tt < TL[-1]['fim'] else len(TL) - 1
    p = PLANOS[i]; s = TL[i]
    u = (tt - s['ini'])/max(0.01, s['fim'] - s['ini'])
    img = base_plano(i).copy()
    fid, tf = fala_ativa(i, tt)
    for (nome, x, y, sc, kw) in p.get('pers', []):
        fala_minha = fid is not None and kw.get('voz') == FALAS[fid]['quem']
        boca = 'fechada'
        if fala_minha:
            e = envelope(fid); k = min(len(e) - 1, int(tf*FPS))
            boca = 'aberta' if e[k] > 0.28 else 'fechada'
        olhos = 'fechados' if (boca == 'fechada' and pisca(nome, x, f)) else 'abertos'
        k_ = chave(nome, sc, boca, olhos, kw)
        sp = SPR.get(k_) or SPR[chave(nome, sc, 'fechada', 'abertos', kw)]
        if kw.get('espelho'): sp = sp.transpose(Image.FLIP_LEFT_RIGHT)
        resp = 2*math.sin(tt*2.2 + x)                                  # respiração
        img.alpha_composite(sp, (int(x - sp.width/2), int(y + resp)))
    if (i, 'ad') in ESTATICO:
        img.alpha_composite(ESTATICO[(i, 'ad')])
    # câmera: empurrão lento
    z0, z1 = p.get('cam', (1.0, 1.04))[:2]
    c0 = p.get('cam', (1, 1, (960, 540)))[2] if len(p.get('cam', ())) > 2 else (960, 540)
    c1 = p.get('cam')[3] if len(p.get('cam', ())) > 3 else c0
    ease = u*u*(3 - 2*u)
    z = z0 + (z1 - z0)*ease; cx = c0[0] + (c1[0] - c0[0])*ease; cy = c0[1] + (c1[1] - c0[1])*ease
    w, h = W/z, H/z
    x0 = min(max(0, cx - w/2), W - w); y0 = min(max(0, cy - h/2), H - h)
    img = img.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + w, y0 + h))
    if p.get('fx') == 'poeira': poeira(img, f)
    if p.get('fx') == 'brilho': poeira(img, f, 90, 5, (255, 244, 200))
    if p.get('fundo') == 'acampamento': poeira(img, f, 30, 9, (255, 180, 90))
    if p.get('seguir'):
        a = min(1, max(0, (tt - s['ini'] - 1.2)/0.4)) * min(1, max(0, (s['fim'] - tt - 0.6)/0.4))
        if a > 0:
            t = CT.Tela(); botao_seguir(t, a); lay = t.final(); img.alpha_composite(lay)
            d = ImageDraw.Draw(img); d.text((960, 530), 'SEGUIR', font=FT_T, fill=(255, 255, 255, int(255*a)), anchor='mm', stroke_width=6, stroke_fill=(10, 6, 4))
    # cor do plano, vinheta e grão
    a = np.asarray(img.convert('RGB'), dtype=np.float32)
    if p.get('cor'): a *= np.array(p['cor'], np.float32)
    a = a*VIG + GRAOS[f % 6]
    # entrada e saída suaves (fundo preto) no começo e no fim do filme
    if tt < 0.6: a *= tt/0.6
    if tt > TL[-1]['fim'] - 1.0: a *= max(0, (TL[-1]['fim'] - tt)/1.0)
    img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(img)
    if p.get('titulo'):
        l1, l2, t0 = p['titulo']; dt = tt - s['ini'] - t0
        if dt > 0:
            al = min(1, dt/0.5)
            lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
            dl.text((960, 420), l1, font=FT_T, fill=(255, 255, 255, int(255*al)), anchor='mm', stroke_width=9, stroke_fill=(10, 6, 4, int(255*al)))
            dl.text((960, 560), l2, font=FT_T, fill=OURO + (int(255*al),), anchor='mm', stroke_width=9, stroke_fill=(10, 6, 4, int(255*al)))
            img = img.convert('RGBA'); img.alpha_composite(lay); img = img.convert('RGB'); d = ImageDraw.Draw(img)
    if p.get('cartela'):
        d.text((960, 380), 'Lição do Discipulado', font=FT_C2, fill=(240, 220, 190), anchor='mm')
        d.text((960, 470), 'O que significa perdoar?', font=FT_T, fill=OURO, anchor='mm', stroke_width=8, stroke_fill=(10, 6, 4))
        d.text((960, 590), 'opaladino.com.br/discipulado/perdoar', font=FT_C, fill=(255, 255, 255), anchor='mm', stroke_width=5, stroke_fill=(10, 6, 4))
        d.text((960, 700), 'Siga o canal', font=FT_C2, fill=(240, 220, 190), anchor='mm')
        d.text((960, 1040), 'Texto bíblico: NTLH, Sociedade Bíblica do Brasil', font=ImageFont.truetype(FONT, 24), fill=(200, 180, 150), anchor='mm')
    if fid is not None:
        for b, b0, b1 in blocos(fid):
            if b0 - 0.05 <= tf < b1 + 0.25:
                legenda(img, b); break
    return img

def main():
    global TL
    TL = linha_do_tempo()
    json.dump(TL, open(os.path.join(HERE, 'linha_do_tempo.json'), 'w'), indent=0)
    modo = sys.argv[1] if len(sys.argv) > 1 else 'plano'
    print('duração', round(TL[-1]['fim'], 1), 's,', len(TL), 'planos')
    if modo == 'plano': return
    prepara_sprites()
    if modo == 'quadros':
        sel = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else range(len(TL))
        ims = []
        for i in sel:
            s = TL[i]; tt = s['falas'][0][1] + 0.4 if s['falas'] else (s['ini'] + s['fim'])/2
            ims.append(quadro(int(tt*FPS)).resize((480, 270)))
        cols = 6; sheet = Image.new('RGB', (cols*484, math.ceil(len(ims)/cols)*274), (0, 0, 0))
        for k, im in enumerate(ims): sheet.paste(im, ((k % cols)*484, (k//cols)*274))
        out = os.path.join(HERE, 'folha_quadros.png'); sheet.save(out); print(out)
    elif modo == 'render':
        for i in range(len(PLANOS)): base_plano(i)
        for fid in FALAS: envelope(fid); blocos(fid)
        RR.FW, RR.FH = W, H
        n = int(TL[-1]['fim']*FPS)
        RR.render_paralelo(quadro, n, os.path.join(HERE, 'filme_sem_audio.mp4'), crf=18)
        print('ok')

if __name__ == '__main__':
    main()
