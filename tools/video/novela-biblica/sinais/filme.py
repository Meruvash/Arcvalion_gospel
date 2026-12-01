"""Filme "Os 7 sinais de Jesus contados por quem recebeu", 16:9, cerca de 9 min, no padrão aprovado (mescla: rosto ref2 +
cenário cartum). Roteiro aprovado pelo editor em 01/12/2026: docs/video/roteiros/os-7-sinais-de-jesus.md (versão 2).
Uso:
  python3 filme.py plano          -> linha do tempo em linha_do_tempo.json
  python3 filme.py quadros        -> folha de quadros (um quadro por plano) para conferir
  python3 filme.py render         -> filme_sem_audio.mp4 (render paralelo)"""
import hashlib, json, math, os, sys, wave, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'toon'))
import cartum as CT
import cenarios_sinais as CN
import personagens as EL
import render_rapido as RR

W, H, FPS = 1920, 1080, 30
FONT = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
OURO = (240, 192, 44)
FALAS = {f['id']: f for f in json.load(open(os.path.join(HERE, 'falas.json'), encoding='utf-8'))}
for _f in FALAS.values():                                     # duração de cada fala, medida no áudio tratado
    _p = os.path.join(HERE, 'voz', 'proc', f"fala{_f['id']}.wav")
    if os.path.exists(_p):
        _w = wave.open(_p); _f['dur'] = round(_w.getnframes()/_w.getframerate(), 3)
    else:
        _f['dur'] = len(_f['fala'].split())/2.4

# ================================================================ adereços desenhados por plano
def ampulheta(t, x, y, e=1.0, vazia=False):
    P = lambda a, b: (x + a*e, y + b*e)
    for yy in (-170, 170):
        t.forma([P(-110, yy - 18), P(110, yy - 18), P(110, yy + 18), P(-110, yy + 18)], CT.MADEIRA, suave=False, contorno=5)
    for sg in (-1, 1):
        t.linha([P(sg*92, -152), P(sg*92, 152)], w=10*e, cor=CT.MADEIRA)
    t.forma([P(-80, -150), P(80, -150), P(12, 0), P(80, 150), P(-80, 150), P(-12, 0)], (226, 236, 240), suave=False, contorno=5)
    if not vazia:
        t.forma([P(-62, -130), P(62, -130), P(10, -10), P(-10, -10)], (232, 190, 110), suave=False, contorno=0)
        t.forma([P(-30, 150), P(0, 110), P(30, 150)], (232, 190, 110), suave=False, contorno=0)
    else:
        t.forma([P(-76, 148), P(-40, 70), P(0, 50), P(40, 70), P(76, 148)], (232, 190, 110), suave=True, contorno=0)

def cesta(t, x, y, e=1.0):
    P = lambda a, b: (x + a*e, y + b*e)
    t.forma([P(-90, -40), P(90, -40), P(70, 40), P(-70, 40)], (176, 120, 60), suave=False, contorno=5)
    for k in range(5):
        t.elipse(x + (-64 + k*32)*e, y - 50*e, 22*e, 16*e, (220, 170, 90), contorno=3)
    for k in range(2):
        t.forma([P(-40 + k*60, -70), P(10 + k*60, -84), P(30 + k*60, -70), P(10 + k*60, -58)], (150, 170, 180), contorno=3)

def costas(t, n=9, seed=4):
    """gente descendo o monte de costas, indo embora"""
    r = np.random.default_rng(seed)
    cores = [(170, 60, 40), (50, 80, 140), (200, 150, 80), (120, 80, 60), (150, 150, 120), (110, 130, 90), (196, 160, 110)]
    for k in range(n):
        x = 160 + k*(1600/(n - 1)) + r.uniform(-40, 40); y = 820 + r.uniform(-60, 120); e = 0.9 + r.uniform(-0.2, 0.3)
        c = cores[k % len(cores)]; cs = tuple(int(v*0.72) for v in c)
        P = lambda a, b: (x + a*e, y + b*e)
        t.forma([P(-60, 200), P(-56, 20), P(-30, -10), P(30, -10), P(56, 20), P(60, 200)], c, sombra=([P(0, -10), P(30, -10), P(56, 20), P(60, 200), P(10, 200)], cs))
        t.elipse(x, y - 40*e, 34*e, 38*e, (60, 40, 30), contorno=5)

def ondas(t, x, y, larg=360):
    for k in range(6):
        xx = x - larg/2 + k*larg/5
        t.forma([(xx - 70, y + 40), (xx - 30, y - 8 - (k % 2)*12), (xx + 20, y - 14), (xx + 70, y + 40)], (40, 70, 110), contorno=4)
    t.forma([(x - larg, y + 30), (x + larg, y + 30), (x + larg, H + 40), (x - larg, H + 40)], (24, 40, 70), suave=False, contorno=0)

def faixas(t, x, y0, y1, larg):
    for k, y in enumerate(np.arange(y0, y1, 34)):
        t.linha([(x - larg, y), (x, y + 10 + (k % 2)*6), (x + larg, y)], w=5, cor=(170, 160, 140))

def biblia(t, x, y, e=1.0):
    P = lambda a, b: (x + a*e, y + b*e)
    t.forma([P(-200, 0), P(0, 20), P(200, 0), P(200, 60), P(0, 80), P(-200, 60)], (120, 30, 30), suave=False, contorno=5)
    t.forma([P(-190, -10), P(0, 14), P(190, -10), P(190, 40), P(0, 64), P(-190, 40)], (248, 242, 226), suave=False, contorno=4)
    for k in range(4):
        t.linha([P(-160, 4 + k*10), P(-30, 18 + k*10)], w=2, cor=(140, 130, 120)); t.linha([P(30, 18 + k*10), P(160, 4 + k*10)], w=2, cor=(140, 130, 120))

def botao_seguir(t, a=1.0):
    t.d.rounded_rectangle([780*CT.S, 470*CT.S, 1140*CT.S, 590*CT.S], radius=60*CT.S, fill=(220, 40, 40, int(255*a)), outline=CT.INK, width=int(6*CT.S))

# ================================================================ planos
# p: fundo, falas, pre/pos (s), pers [(nome, x_centro, y_topo, s, {voz, espelho, gesto, mud})], ad, cam, fx, cor, sfx, titulo, textos
def per(nome, x, y, s, **kw): return (nome, x, y, s, kw)
DISC = ['pedro', 'andre', 'joao', 'tome', 'disc1', 'disc2', 'disc3']
SEPIA = (1.05, 0.92, 0.72)
PLANOS = [
 # ---- abertura em cena: o túmulo de Lázaro (a cena volta inteira na 7ª rodada)
 dict(fundo='tumulo', falas=[1], pre=1.2, pers=[per('disc1', 380, 330, 0.44, expr='medo'), per('jesus', 1350, 120, 0.7, voz='jesus', espelho=True, gesto='aponta', expr='bravo')], cam=(1.1, 1.0), sfx=[('vento', 0.0)]),
 dict(fundo='tumulo', falas=[2], pers=[per('marta', 960, 50, 0.95, voz='marta', expr='medo', lagrima=True)], cam=(1.0, 1.06)),
 dict(fundo='tumulo_aberto', falas=[3], pre=0.2, cam=(1.0, 1.15, (960, 540), (760, 600)), sfx=[('pedra', 0.0)]),
 dict(fundo='tumulo_aberto', falas=[4], pos=0.3, pers=[per('jesus', 1300, 40, 1.0, voz='jesus', espelho=True, gesto='aponta', expr='bravo')], cam=(1.0, 1.08)),
 dict(fundo='tumulo_aberto', falas=[], pre=1.4, cam=(1.3, 2.6, (720, 640), (720, 640)), sfx=[('sting', 0.6)]),
 dict(fundo='preto', falas=[], pre=0.8),
 dict(fundo='potes0', falas=[5, 6], pre=0.2, cam=(1.0, 1.08)),
 dict(fundo='potes7', falas=[7, 8], cam=(1.0, 1.35, (960, 540), (1730, 600))),
 dict(fundo='potes7', falas=[9], pos=0.8, cam=(1.0, 1.05), titulo=('OS 7 SINAIS', 'DE JESUS', 0.1), sfx=[('sting', 0.1)]),
 # ---- 1 Caná
 dict(fundo='cana', falas=[10], pre=0.5, pers=[per('empregado2', 1700, 330, 0.36, espelho=True), per('dirigente', 1300, 250, 0.45, espelho=True), per('noivo', 700, 200, 0.55)], cam=(1.0, 1.06), sfx=[('festa', 0.0)]),
 dict(fundo='cana', falas=[11], pers=[per('jesus', 1350, 170, 0.62, espelho=True, expr='neutro'), per('maria', 620, 170, 0.62, voz='maria', expr='triste')], cam=(1.0, 1.04)),
 dict(fundo='cana', falas=[12], pers=[per('jesus', 900, 50, 0.95, voz='jesus', expr='sereno', olhar=0.2)], cam=(1.0, 1.06)),
 dict(fundo='cana', falas=[13], pre=0.2, pos=0.8, ad=lambda t: ampulheta(t, 960, 560, 1.3), cam=(1.0, 1.2), sfx=[('sting', 0.4)]),
 dict(fundo='cana', falas=[14, 15], pers=[per('empregado', 1450, 230, 0.55, espelho=True, expr='medo'), per('jesus', 640, 150, 0.66, voz='jesus', gesto='aponta', expr='sereno')], cam=(1.0, 1.05)),
 dict(fundo='cana', falas=[16], pers=[per('empregado', 300, 330, 0.45, expr='riso'), per('empregado2', 520, 340, 0.43, expr='riso'), per('dirigente', 1150, 120, 0.72, expr='riso', olhar=0.3)], cam=(1.0, 1.06, (960, 540), (1100, 500)), sfx=[('agua', 0.0)]),
 dict(fundo='cana', falas=[17], pers=[per('empregado', 700, 90, 0.82, expr='riso'), per('empregado2', 1250, 110, 0.8, espelho=True, expr='riso')], cam=(1.0, 1.06)),
 # ---- 2 o oficial
 dict(fundo='estrada', falas=[18], pre=0.6, pers=[per('oficial', 960, 180, 0.62, expr='medo')], cam=(1.0, 1.06), sfx=[('vento', 0.0)]),
 dict(fundo='estrada', falas=[19], pers=[per('oficial', 1450, 260, 0.5, espelho=True, expr='medo'), per('jesus', 700, 110, 0.72, voz='jesus', expr='neutro')], cam=(1.0, 1.04)),
 dict(fundo='estrada', falas=[20], pers=[per('oficial', 960, 60, 0.92, voz='oficial', gesto='mostra', expr='medo', lagrima=True)], cam=(1.0, 1.08)),
 dict(fundo='estrada', falas=[21, 22], pers=[per('jesus', 520, 170, 0.6, expr='sereno'), per('oficial', 1450, 330, 0.42, espelho=True, expr='triste')], cam=(1.0, 1.04)),
 dict(fundo='estrada', falas=[23], pers=[per('jesus', 900, 40, 1.0, voz='jesus', expr='sereno')], cam=(1.0, 1.08)),
 dict(fundo='casa_rica', falas=[24], pre=0.4, pers=[per('oficial', 640, 170, 0.62, expr='riso', lagrima=True), per('filho', 1180, 300, 0.48, expr='riso', espelho=True)], cam=(1.0, 1.05)),
 dict(fundo='casa_rica', falas=[25], pers=[per('empregado2', 960, 70, 0.9, voz='empregado', expr='riso')], cam=(1.0, 1.06), pos=0.8),
 # ---- 3 Betesda
 dict(fundo='betesda', falas=[26, 27], pre=0.5, pers=[per('paralitico', 1200, 430, 0.55, expr='triste', olhar=-0.5)], cam=(1.0, 1.12, (960, 540), (1150, 640)), sfx=[('agua', 0.0)]),
 dict(fundo='betesda', falas=[28], pers=[per('jesus', 800, 90, 0.82, voz='jesus', expr='sereno', gesto='mostra')], cam=(1.0, 1.05)),
 dict(fundo='betesda', falas=[29], pers=[per('paralitico', 960, 140, 0.9, voz='paralitico', expr='triste')], cam=(1.0, 1.07)),
 dict(fundo='betesda', falas=[30], pos=0.8, pers=[per('paralitico', 1400, 200, 0.6, espelho=True, expr='riso', idade=0.5), per('jesus', 620, 140, 0.66, voz='jesus', gesto='aponta', expr='sereno')], cam=(1.0, 1.05), sfx=[('sting', 2.4)]),
 dict(fundo='monte', falas=[31], pre=0.3, cam=(1.0, 1.1)),
 # ---- 4 os pães
 dict(fundo='monte', falas=[32], pers=[per('jesus', 700, 260, 0.52, expr='sereno'), per('menino', 1250, 470, 0.34, expr='riso', espelho=True)], cam=(1.0, 1.05)),
 dict(fundo='monte', falas=[33], ad=lambda t: cesta(t, 1330, 860, 1.2), pers=[per('menino', 1330, 450, 0.38, expr='riso', espelho=True), per('andre', 700, 100, 0.74, voz='andre', gesto='mostra', expr='neutro')], cam=(1.0, 1.05)),
 dict(fundo='cestos', falas=[34], pos=0.8, cam=(1.0, 1.1), fx='brilho', sfx=[('sting', 0.2)]),
 dict(fundo='monte', falas=[35, 36, 37], pers=[per('jesus', 1500, 330, 0.4, espelho=True, expr='triste')], cam=(1.0, 1.08, (960, 540), (1300, 560))),
 # ---- 5 o lago e a multidão que vai embora
 dict(fundo='lago_noite', falas=[38, 39], pre=0.6, ad=lambda t: ondas(t, 1420, 860, 300), pers=[per('jesus', 1420, 360, 0.32, expr='sereno')], cam=(1.0, 1.08), sfx=[('vento', 0.0)], fx='brilho'),
 dict(fundo='lago_noite', falas=[40], cam=(1.1, 1.25, (470, 700), (470, 720)), sfx=[('agua', 0.0)]),
 dict(fundo='lago_noite', falas=[41], pos=0.8, pers=[per('jesus', 900, 50, 0.95, voz='jesus', gesto='mostra', expr='sereno')], cam=(1.0, 1.06), fx='brilho'),
 dict(fundo='monte', falas=[42, 43], pre=0.4, pers=[per('jesus', 960, 230, 0.56, expr='neutro')], cam=(1.0, 1.05)),
 dict(fundo='monte', falas=[44, 45], pers=[per('jesus', 900, 40, 1.0, voz='jesus', expr='triste')], cam=(1.0, 1.06)),
 dict(fundo='monte_vazio', falas=[46], pos=1.0, ad=lambda t: costas(t, 11, 7), pers=[per('jesus', 300, 250, 0.45, expr='triste')], cam=(1.0, 1.08)),
 dict(fundo='monte_vazio', falas=[47, 48], pers=[per(n, 180 + i*250 + (i > 2)*560, 330 + (i % 2)*20, 0.4, espelho=i > 2) for i, n in enumerate(DISC[:6])] + [per('jesus', 960, 180, 0.6, expr='triste')], cam=(1.0, 1.06)),
 dict(fundo='monte_vazio', falas=[49, 50], pers=[per('jesus', 900, 40, 1.0, voz='jesus', expr='triste')], cam=(1.0, 1.06)),
 dict(fundo='monte_vazio', falas=[51], pos=0.8, pers=[per('pedro', 960, 60, 0.92, voz='pedro', expr='sereno', lagrima=True)], cam=(1.0, 1.06)),
 # ---- 6 o cego
 dict(fundo='rua', falas=[52], pre=0.5, pers=[per('cego', 1300, 430, 0.55, olhos='fechados', expr='triste')], cam=(1.0, 1.08)),
 dict(fundo='rua', falas=[53, 54], pers=[per('cego', 1350, 400, 0.52, olhos='fechados', expr='neutro'), per('disc2', 600, 160, 0.62, gesto='aponta', expr='bravo'), per('andre', 320, 260, 0.5)], cam=(1.0, 1.05)),
 dict(fundo='rua', falas=[55], pers=[per('disc2', 900, 60, 0.92, voz='discipulo', gesto='aponta', expr='neutro')], cam=(1.0, 1.06)),
 dict(fundo='rua', falas=[56], pers=[per('jesus', 900, 40, 1.0, voz='jesus', expr='sereno')], cam=(1.0, 1.06)),
 dict(fundo='rua', falas=[57], pers=[per('cego', 1300, 200, 0.62, olhos='fechados', espelho=True), per('jesus', 640, 150, 0.66, gesto='mostra', expr='sereno')], cam=(1.0, 1.05)),
 dict(fundo='betesda', falas=[58], pos=1.0, pers=[per('cego', 960, 50, 1.0, expr='riso', lagrima=True)], cam=(1.0, 1.1), fx='brilho', sfx=[('sting', 1.0)]),
 dict(fundo='sinagoga', falas=[59], pre=0.4, pers=[per('fariseu', 400, 200, 0.55, expr='bravo'), per('fariseu2', 1520, 210, 0.55, espelho=True, expr='bravo'), per('cego', 960, 170, 0.6, expr='neutro')], cam=(1.0, 1.04)),
 dict(fundo='sinagoga', falas=[60], pers=[per('cego', 960, 50, 0.95, voz='cego', expr='riso')], cam=(1.0, 1.06)),
 dict(fundo='sinagoga', falas=[61], pers=[per('fariseu', 900, 40, 0.98, voz='fariseu', gesto='aponta', expr='bravo')], cam=(1.04, 1.1)),
 dict(fundo='rua', falas=[62], pos=0.6, pers=[per('cego', 960, 230, 0.6, expr='triste')], cam=(1.12, 1.0), sfx=[('porta', 0.2)]),
 dict(fundo='sinagoga', falas=[63], pers=[per('fariseu', 560, 150, 0.6, olhos='fechados', expr='bravo'), per('fariseu2', 1360, 160, 0.6, espelho=True, olhos='fechados', expr='bravo')], cam=(1.0, 1.05)),
 dict(fundo='rua', falas=[64], pos=0.8, pers=[per('cego', 1300, 520, 0.36, expr='triste')], cam=(1.0, 1.06), cor=(0.85, 0.85, 0.95)),
 dict(fundo='rua', falas=[65], pre=0.3, pers=[per('jesus', 420, 260, 0.5, expr='sereno')], cam=(1.0, 1.06)),
 dict(fundo='rua', falas=[66], pers=[per('cego', 1320, 210, 0.62, espelho=True, expr='medo'), per('jesus', 640, 150, 0.66, gesto='mostra', expr='sereno')], cam=(1.0, 1.05), fx='brilho'),
 dict(fundo='rua', falas=[67], pos=1.0, pers=[per('cego', 960, 50, 0.98, voz='cego', expr='riso', lagrima=True)], cam=(1.0, 1.08), sfx=[('sting', 0.8)]),
 # ---- 7 Lázaro
 dict(fundo='betania', falas=[68, 69, 70], pre=0.5, pers=[per('marta', 760, 260, 0.52, expr='triste'), per('maria_b', 1150, 280, 0.5, espelho=True, expr='triste')], cam=(1.0, 1.06)),
 dict(fundo='estrada', falas=[71, 72], pers=[per('empregado', 1400, 230, 0.55, espelho=True, expr='medo'), per('jesus', 640, 160, 0.64, expr='neutro')], cam=(1.0, 1.04)),
 dict(fundo='estrada', falas=[73], pers=[per('jesus', 900, 50, 0.96, expr='sereno', olhar=0.3)], cam=(1.0, 1.06)),
 dict(fundo='estrada', falas=[74, 75], pers=[per(n, 1050 + i*240, 320 + (i % 2)*24, 0.42, espelho=True) for i, n in enumerate(DISC[:3])] + [per('jesus', 560, 140, 0.66, voz='jesus', gesto='mostra', expr='sereno')], cam=(1.0, 1.04)),
 dict(fundo='betania', falas=[76], pre=0.3, cam=(1.0, 1.08), sfx=[('vento', 0.0)]),
 dict(fundo='betania', falas=[77], pers=[per('marta', 960, 60, 0.95, voz='marta', expr='triste', lagrima=True)], cam=(1.0, 1.06)),
 dict(fundo='betania', falas=[78], pers=[per('jesus', 900, 40, 1.0, voz='jesus', expr='sereno')], cam=(1.0, 1.06)),
 dict(fundo='tumulo', falas=[79, 80], pers=[per('marta', 1500, 230, 0.55, espelho=True, expr='medo'), per('jesus', 1200, 200, 0.6, espelho=True, gesto='aponta', expr='sereno')], cam=(1.0, 1.05)),
 dict(fundo='tumulo', falas=[81], pers=[per('marta', 960, 60, 0.95, voz='marta', expr='medo')], cam=(1.0, 1.06)),
 dict(fundo='tumulo', falas=[82], pers=[per('jesus', 1250, 150, 0.7, espelho=True, expr='triste')], cam=(1.0, 1.06)),
 dict(fundo='tumulo', falas=[83], pos=1.4, pers=[per('jesus', 900, 20, 1.08, expr='triste', lagrima=True, olhar=0.0)], cam=(1.0, 1.12)),
 dict(fundo='tumulo', falas=[84, 85], pers=[per('fariseu2', 1700, 300, 0.42, espelho=True), per('marta', 1450, 290, 0.44, espelho=True, expr='triste'), per('jesus', 1080, 170, 0.6, espelho=True, expr='triste', lagrima=True)], cam=(1.0, 1.05)),
 dict(fundo='tumulo_aberto', falas=[86], pre=0.4, cam=(1.0, 1.06), sfx=[('pedra', 0.0)]),
 dict(fundo='tumulo_aberto', falas=[87], pers=[per('jesus', 1300, 80, 0.86, voz='jesus', espelho=True, gesto='aponta', expr='bravo')], cam=(1.0, 1.06)),
 dict(fundo='tumulo_aberto', falas=[88], pos=1.4, ad=lambda t: faixas(t, 720, 700, 1080, 160), pers=[per('lazaro', 720, 410, 0.45, expr='sereno', olhos='fechados')], cam=(1.0, 1.12, (960, 540), (760, 600)), fx='brilho', sfx=[('sting', 0.6)]),
 dict(fundo='conselho', falas=[89, 90], pre=0.4, pers=[per('fariseu', 560, 170, 0.6, expr='bravo'), per('fariseu2', 1360, 180, 0.6, espelho=True, expr='bravo')], cam=(1.0, 1.06), cor=(0.85, 0.8, 0.85)),
 # ---- 8 a hora, a cruz e o oitavo sinal
 dict(fundo='cana', falas=[91], pre=0.4, ad=lambda t: ampulheta(t, 960, 560, 1.3, vazia=True), cam=(1.0, 1.15), cor=SEPIA, sfx=[('sting', 0.2)]),
 dict(fundo='sala', falas=[92], pers=[per('jesus', 900, 50, 0.95, expr='sereno', olhar=0.3)], cam=(1.0, 1.06)),
 dict(fundo='cruz', falas=[93, 94, 95], pre=0.6, pos=1.4, cam=(1.0, 1.15, (960, 540), (960, 420)), sfx=[('trovao', 3.0)]),
 dict(fundo='tumulo_noite', falas=[96, 97, 98], pre=0.6, pos=3.5, cam=(1.0, 1.1), sfx=[('pedra', 0.0)]),
 dict(fundo='templo', falas=[99], cor=SEPIA, cam=(1.0, 1.05)),
 dict(fundo='templo', falas=[100], pos=0.8, pers=[per('jesus', 900, 40, 1.0, voz='jesus', expr='bravo')], cor=SEPIA, cam=(1.0, 1.08)),
 dict(fundo='tumulo_aurora', falas=[101], pre=0.4, pos=0.6, cam=(1.0, 1.08), fx='brilho', sfx=[('sting', 0.2)], textos=[('O OITAVO SINAL', 960, 200, 110, OURO)]),
 dict(fundo='tumulo_aurora', falas=[102], pers=[per('madalena', 1420, 230, 0.56, espelho=True, expr='triste')], cam=(1.0, 1.06), fx='brilho'),
 dict(fundo='tumulo_aurora', falas=[103], pers=[per('madalena', 1420, 230, 0.56, espelho=True, expr='triste', lagrima=True), per('jesus', 620, 150, 0.64, voz='jesus', expr='sereno')], cam=(1.0, 1.04), fx='brilho'),
 dict(fundo='tumulo_aurora', falas=[104], pos=0.4, pers=[per('jesus', 900, 40, 1.0, voz='jesus', expr='riso')], cam=(1.0, 1.08), fx='brilho'),
 dict(fundo='tumulo_aurora', falas=[], pre=1.8, pers=[per('madalena', 960, 50, 1.0, expr='riso', lagrima=True)], cam=(1.0, 1.08), fx='brilho', sfx=[('sting', 0.1)]),
 dict(fundo='sala', falas=[105], pre=0.3, pers=[per(n, 300 + i*220, 300 + (i % 2)*20, 0.42) for i, n in enumerate(['pedro', 'joao', 'andre'])] + [per('tome', 1450, 160, 0.62, espelho=True, expr='bravo')], cam=(1.0, 1.05)),
 dict(fundo='sala', falas=[106], pers=[per('tome', 960, 50, 0.95, voz='tome', expr='bravo')], cam=(1.0, 1.06)),
 dict(fundo='sala', falas=[107], pre=0.4, pers=[per('tome', 1450, 200, 0.6, espelho=True, expr='medo'), per('jesus', 640, 140, 0.66, expr='sereno')], cam=(1.0, 1.05), fx='brilho', sfx=[('sting', 0.2)]),
 dict(fundo='sala', falas=[108], pers=[per('jesus', 900, 40, 1.0, voz='jesus', gesto='mostra', expr='sereno')], cam=(1.0, 1.06), fx='brilho'),
 dict(fundo='sala', falas=[109], pre=0.4, pos=1.0, pers=[per('tome', 960, 40, 1.0, voz='tome', expr='triste', lagrima=True)], cam=(1.0, 1.1)),
 dict(fundo='sala', falas=[110], pos=0.8, pers=[per('jesus', 900, 40, 1.0, voz='jesus', expr='riso')], cam=(1.06, 1.0), fx='brilho'),
 dict(fundo='sala', falas=[111, 112, 113], pers=[per('tome', 1400, 200, 0.6, espelho=True, expr='sereno', lagrima=True), per('jesus', 640, 150, 0.66, expr='sereno')], cam=(1.0, 1.08)),
 dict(fundo='cartela', falas=[114], pre=0.3, pos=1.0, textos=[('C. S. LEWIS', 960, 420, 110, OURO), ('Cristianismo Puro e Simples', 960, 560, 58, (255, 255, 255))]),
 # ---- aplicação, sentença e convite
 dict(fundo='hoje', falas=[115, 116], pre=0.4, ad=lambda t: biblia(t, 960, 840, 1.3), pers=[per('hoje', 960, 160, 0.66, expr='sereno', olhar=0.0)], cam=(1.0, 1.06)),
 dict(fundo='hoje', falas=[117, 118], pers=[per('hoje', 960, 60, 0.92, expr='sereno', olhos='fechados')], cam=(1.0, 1.06), fx='brilho'),
 dict(fundo='potes7', falas=[119, 120], pre=0.4, cam=(1.0, 1.05)),
 dict(fundo='potes8', falas=[121], pos=2.0, cam=(1.0, 1.12, (960, 540), (1300, 560)), fx='brilho', sfx=[('sting', 0.3)]),
 dict(fundo='cana', falas=[122], pers=[per('empregado', 700, 90, 0.82, expr='riso'), per('empregado2', 1250, 110, 0.8, espelho=True, expr='riso')], cam=(1.0, 1.05)),
 dict(fundo='cana', falas=[123, 124], pos=1.0, pers=[per('empregado', 300, 330, 0.5, expr='riso'), per('empregado2', 1620, 340, 0.5, espelho=True, expr='riso')], cam=(1.0, 1.04), seguir=True),
 dict(fundo='cartela', falas=[], pre=11.0, cartela=True),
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
            im = CN.CENAS[nome]()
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
    for (txt, x, y, tam, cor) in p.get('textos', []):
        d.text((x, y), txt, font=ImageFont.truetype(FONT, tam), fill=cor, anchor='mm', stroke_width=max(4, tam//12), stroke_fill=(10, 6, 4))
    if p.get('cartela'):
        d.text((960, 380), 'Lição do Discipulado', font=FT_C2, fill=(240, 220, 190), anchor='mm')
        d.text((960, 470), 'Quem é Jesus Cristo?', font=FT_T, fill=OURO, anchor='mm', stroke_width=8, stroke_fill=(10, 6, 4))
        d.text((960, 590), 'opaladino.com.br/discipulado/quem-e-jesus', font=FT_C, fill=(255, 255, 255), anchor='mm', stroke_width=5, stroke_fill=(10, 6, 4))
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
