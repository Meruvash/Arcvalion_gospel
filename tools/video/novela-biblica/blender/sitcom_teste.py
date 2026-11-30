"""Teste de 10 s no ESTILO SITCOM (animação limitada de TV), montado no Blender só por código.
Personagens recortados com articulações (quadril, pescoço, ombro, cotovelo, mão), bocas por som (sincronia labial pelas
palavras do scribe_v1), piscadas, sobrancelhas, caminhada e três câmeras. Traço preto grosso e limpo, cores chapadas.
Desenho original: nenhum personagem de série existente.

Uso: blender -b --factory-startup -P sitcom_teste.py -- [render|blend] [quadro_ini quadro_fim]"""
import bpy, json, math, os, subprocess, sys, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
VOZ = os.path.join(HERE, '../samaritana/voz')
OUT = os.path.join(HERE, 'out_sitcom')
FPS = 30
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []

# ---------------------------------------------------------------- tempos das falas
def dur(p):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p],
                                capture_output=True, text=True).stdout)
def words(i):
    j = json.load(open(f'{VOZ}/stt/fala{i}.json'))
    return [(w['text'], w['start'], w['end']) for w in j['words'] if w['type'] == 'word']
T1 = 1.5
D1 = dur(f'{VOZ}/proc/fala1.wav')
T2 = T1 + D1 + 0.4
D2 = dur(f'{VOZ}/proc/fala2.wav')
END = T2 + D2 + 0.8
NF = int(END*FPS)
W1 = [(w, T1 + s, T1 + e) for w, s, e in words(1)]
W2 = [(w, T2 + s, T2 + e) for w, s, e in words(2)]
def fr(t): return int(round(t*FPS)) + 1
def at(ws, txt): return next(x for x in ws if norm(x[0]).startswith(norm(txt)))
def norm(x):
    x = unicodedata.normalize('NFKD', x.lower()); return ''.join(c for c in x if c.isalpha())

# ---------------------------------------------------------------- cena
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'CYCLES'
sc.cycles.samples = 12
sc.cycles.use_denoising = False
sc.cycles.max_bounces = 0
sc.cycles.use_adaptive_sampling = False
sc.render.film_transparent = False
sc.view_settings.view_transform = 'Standard'      # cor exata (sem curva de filme)
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
sc.render.fps = FPS
sc.frame_start, sc.frame_end = 1, NF
sc.render.image_settings.file_format = 'PNG'
sc.render.filepath = OUT + '/'
world = bpy.data.worlds.new('mundo'); sc.world = world
world.use_nodes = True
world.node_tree.nodes['Background'].inputs[0].default_value = (0.55, 0.78, 0.95, 1)
COL = sc.collection

def hexc(h):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16)/255 for i in (0, 2, 4)]
    return tuple((x/12.92) if x <= 0.04045 else ((x + 0.055)/1.055)**2.4 for x in c) + (1,)   # sRGB -> linear

_mats = {}
def mat(h):
    if h in _mats: return _mats[h]
    m = bpy.data.materials.new(h); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    em = nt.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value = hexc(h); em.inputs[1].default_value = 1.0
    out = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(em.outputs[0], out.inputs[0])
    _mats[h] = m; return m

INK = '#141014'
def empty(name, loc=(0, 0, 0), parent=None):
    e = bpy.data.objects.new(name, None); COL.objects.link(e)
    e.parent = parent; e.location = loc; e.empty_display_size = 20
    return e

def _curve(name, pts, closed, smooth):
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '2D'; cu.resolution_u = 14
    sp = cu.splines.new('BEZIER'); sp.bezier_points.add(len(pts) - 1)
    for bp, (x, y) in zip(sp.bezier_points, pts):
        bp.co = (x, y, 0)
        bp.handle_left_type = bp.handle_right_type = 'AUTO' if smooth else 'VECTOR'
    sp.use_cyclic_u = closed
    return cu

def shape(name, pts, color, z=0, parent=None, line=5.0, smooth=True):
    """forma chapada com contorno preto (o contorno é um tubo pelo perímetro, um pouco à frente)"""
    cu = _curve(name, pts, True, smooth); cu.fill_mode = 'BOTH'
    ob = bpy.data.objects.new(name, cu); COL.objects.link(ob); ob.parent = parent; ob.location = (0, 0, z)
    ob.data.materials.append(mat(color))
    if line:
        cl = _curve(name + '_linha', pts, True, smooth); cl.fill_mode = 'NONE'; cl.bevel_depth = line; cl.bevel_resolution = 1
        ol = bpy.data.objects.new(name + '_linha', cl); COL.objects.link(ol); ol.parent = ob; ol.location = (0, 0, 0.05)
        ol.scale = (1, 1, 0.002)
        ol.data.materials.append(mat(INK))
    return ob

def stroke(name, pts, w=4.0, z=0, parent=None, color=INK, smooth=True):
    cu = _curve(name, pts, False, smooth); cu.fill_mode = 'NONE'; cu.bevel_depth = w; cu.bevel_resolution = 1
    cu.use_fill_caps = True
    ob = bpy.data.objects.new(name, cu); COL.objects.link(ob); ob.parent = parent; ob.location = (0, 0, z)
    ob.scale = (1, 1, 0.002)
    ob.data.materials.append(mat(color)); return ob

def oval(cx, cy, rx, ry, n=12, rot=0.0):
    out = []
    for k in range(n):
        a = 2*math.pi*k/n
        x, y = rx*math.cos(a), ry*math.sin(a)
        out.append((cx + x*math.cos(rot) - y*math.sin(rot), cy + x*math.sin(rot) + y*math.cos(rot)))
    return out

def key(ob, path, f, val, idx=None):
    if idx is None: setattr(ob, path, val); ob.keyframe_insert(path, frame=f)
    else:
        getattr(ob, path)[idx] = val; ob.keyframe_insert(path, index=idx, frame=f)

def show(ob, f, vis):
    """liga/desliga um objeto (e os filhos) num quadro"""
    for o in [ob] + list(ob.children_recursive):
        o.hide_render = not vis; o.keyframe_insert('hide_render', frame=f)
        o.hide_viewport = not vis; o.keyframe_insert('hide_viewport', frame=f)

# ---------------------------------------------------------------- paleta do teste (sitcom: chapado, sem sombra)
SKIN, SKIN_D = '#e2a77c', '#c98a62'
HAIR = '#4a2c1e'
CREAM, RED, SASH = '#efe4cf', '#c0453a', '#3f6fc0'
VEIL, VEIL_L = '#2f4f9a', '#4f72c4'
OCHRE = '#d6a742'
CLAY = '#c06a3e'
STONE, STONE_D = '#cdbb9c', '#a8957a'
WHITE = '#fbf7f0'
MOUTH, TONGUE, TEETH = '#5a1a20', '#d9707a', '#fbf7f0'

# ---------------------------------------------------------------- cenário (meio-dia, chapado)
bg = empty('cenario')
shape('ceu', [(-2000, -700), (2000, -700), (2000, 2600), (-2000, 2600)], '#8cc6ee', -100, bg, line=0, smooth=False)
shape('sol', oval(520, 1050, 110, 110, 16), '#ffe9a0', -90, bg, line=5)
for k, (x, y, s) in enumerate(((-480, 880, 1.0), (260, 720, 0.8), (-60, 1200, 0.7))):
    shape(f'nuvem{k}', [(x - 160*s, y), (x - 120*s, y + 50*s), (x - 40*s, y + 80*s), (x + 50*s, y + 70*s), (x + 140*s, y + 40*s),
                        (x + 170*s, y), (x + 60*s, y - 20*s), (x - 80*s, y - 20*s)], WHITE, -85, bg, line=4)
shape('monte', [(-1600, -150), (-700, 420), (-300, 560), (150, 380), (700, 160), (1600, -150)], '#9fb0d8', -80, bg, line=5)
shape('colinas', [(-1600, -250), (-900, 30), (-300, -60), (400, 60), (1000, -40), (1600, -180), (1600, -400), (-1600, -400)],
      '#a9c46e', -70, bg, line=5)
shape('chao', [(-2000, -330), (2000, -330), (2000, -2000), (-2000, -2000)], '#e8c98e', -60, bg, line=5, smooth=False)
shape('trilha', [(380, -330), (520, -330), (900, -2000), (100, -2000)], '#f2dcae', -55, bg, line=4, smooth=False)
# palmeira
pal = empty('palmeira', (-760, -330, -50), bg)
shape('tronco', [(-24, 0), (24, 0), (10, 560), (-14, 560)], '#9a6a3e', 0, pal, line=5, smooth=False)
for k in range(6):
    a = math.radians(-10 + k*40 - 90 if k < 3 else 150 + (k - 3)*40 - 90)
    f = empty(f'folha{k}', (0, 560, 1 + k*0.1), pal); f.rotation_euler.z = math.radians(-60 + k*24)
    shape(f'fol{k}', [(0, 0), (90, 40), (220, 20), (300, -40), (200, -10), (80, -16)], '#5f9a3c', 0, f, line=4)
# poço
poco = empty('poco', (-250, -250, 0), bg)
shape('poco_borda', oval(0, 0, 230, 60, 16), STONE, 140, poco, line=6)
shape('poco_buraco', oval(0, 6, 170, 38, 16), '#2a2026', 141, poco, line=4)
shape('poco_corpo', [(-230, 0), (230, 0), (230, -270), (160, -300), (0, -316), (-160, -300), (-230, -270)], STONE, 145, poco, line=6)
for k in range(3):
    stroke(f'pedras{k}', [(-226, -70 - k*80), (-120, -84 - k*84), (0, -88 - k*86), (120, -84 - k*84), (226, -70 - k*80)], 3, 146, poco)
for k, x in enumerate((-160, -40, 80, 190)):
    stroke(f'junta{k}', [(x, -10 - (k % 2)*40), (x, -60 - (k % 2)*40)], 3, 146, poco)

# ---------------------------------------------------------------- peças de rosto
def eye(name, x, y, rx, ry, parent, z, lashes=False, lid=0.0):
    e = empty(name, (x, y, z), parent)
    shape(name + '_branco', oval(0, 0, rx, ry, 14), WHITE, 0, e, line=4)
    pup = empty(name + '_pup', (0, 0, 2), e)
    shape(name + '_pupila', oval(0, 0, rx*0.36, ry*0.36, 10), '#1a1416', 0, pup, line=0)
    shape(name + '_brilho', oval(-rx*0.12, ry*0.12, rx*0.11, ry*0.11, 8), WHITE, 1, pup, line=0)
    lid_piv = empty(name + '_palp', (0, ry + 2, 4), e)          # pálpebra desce de cima (piscada)
    shape(name + '_palpebra', [(-rx - 6, 0), (rx + 6, 0), (rx + 6, -2*ry - 8), (-rx - 6, -2*ry - 8)], SKIN, 0, lid_piv, line=0, smooth=False)
    stroke(name + '_cilio', [(-rx - 6, -2*ry - 8), (0, -2*ry - 12), (rx + 6, -2*ry - 8)], 4, 1, lid_piv)
    lid_piv.scale = (1, lid, 1)
    lid_piv['base'] = lid
    if lashes:
        for k in (-1, 0, 1):
            stroke(f'{name}_lash{k}', [(k*rx*0.6, ry*0.92), (k*rx*0.8 + (6 if x > 0 else -6), ry*1.35)], 3, 3, e)
    return e, pup, lid_piv

VIS = ['rest', 'M', 'A', 'E', 'O', 'U', 'F', 'C']
def mouths(name, parent, z, w=1.0, lips=None):
    """uma boca por som; só uma fica visível por vez"""
    m = {}
    root = empty(name, (0, 0, z), parent)
    def grp(k):
        g = empty(f'{name}_{k}', (0, 0, 0), root); m[k] = g; return g
    stroke(f'{name}_rest', [(-26*w, 2), (0, -4), (26*w, 4)], 4.5, 0, grp('rest'))
    stroke(f'{name}_M', [(-24*w, 0), (0, -1), (24*w, 0)], 6, 0, grp('M'))
    for k, (rx, ry, teeth, tongue) in {'A': (26, 24, True, True), 'E': (30, 12, True, False), 'O': (16, 20, False, True),
                                        'U': (10, 11, False, False), 'F': (24, 9, True, False), 'C': (20, 10, True, False)}.items():
        g = grp(k)
        shape(f'{name}_{k}_dentro', oval(0, -ry*0.3, rx*w, ry, 14), MOUTH, 0, g, line=4)
        if tongue: shape(f'{name}_{k}_lingua', oval(0, -ry*0.95, rx*0.55*w, ry*0.4, 10), TONGUE, 0.6, g, line=0)
        if teeth: shape(f'{name}_{k}_dentes', [(-rx*0.8*w, ry*0.55), (rx*0.8*w, ry*0.55), (rx*0.7*w, ry*0.18), (-rx*0.7*w, ry*0.18)],
                        TEETH, 0.6, g, line=0, smooth=False)
    if lips:
        stroke(f'{name}_labio', [(-16*w, -16), (0, -20), (16*w, -16)], 3, 1, root, color=lips)
    return m

def viseme(ch):
    if ch in 'mbp': return 'M'
    if ch in 'fv': return 'F'
    if ch in 'a': return 'A'
    if ch in 'ei': return 'E'
    if ch in 'o': return 'O'
    if ch in 'u': return 'U'
    return 'C'

def lipsync(m, ws, t_end_rest):
    """bocas pela grafia de cada palavra, distribuída no tempo da palavra; troca no máximo a cada 2 quadros"""
    seq = []
    for w, s, e in ws:
        letters = [c for c in norm(w)]
        if not letters: continue
        step = (e - s)/len(letters)
        for k, ch in enumerate(letters):
            seq.append((fr(s + k*step), viseme(ch)))
        seq.append((fr(e) + 1, 'rest'))
    out, last_f, last_v = [], -9, None
    for f, v in seq:
        if v == last_v: continue
        if f - last_f < 2 and out: out[-1] = (out[-1][0], v); last_v = v; continue
        out.append((f, v)); last_f, last_v = f, v
    for k in m:                                       # começa em repouso
        show(m[k], 1, k == 'rest')
    for f, v in out:
        for k in m: show(m[k], f, k == v)
    return out

def blink(lid, f):
    b = lid.get('base', 0.0)
    for df, s in ((0, b), (1, 1.0), (3, 1.0), (5, b)):
        key(lid, 'scale', f + df, s, 1)

def hand(name, parent, z, color=SKIN, open_=True, flip=False):
    """mão de desenho animado: luva com 4 dedos marcados por traço e polegar"""
    g = empty(name, (0, 0, z), parent)
    sg = -1 if flip else 1
    L = 1.0 if open_ else 0.62
    shape(name + '_luva', [(-30, 4), (30, 4), (36, -50), (34, -96*L), (18, -122*L), (-2, -126*L), (-20, -122*L), (-34, -100*L), (-36, -50)],
          color, 0, g, line=4.5)
    for x in (-12, 4, 18):
        stroke(f'{name}_vinco{x}', [(x - 2, -124*L + 8), (x, -124*L + 40)], 3, 0.2, g)
    shape(name + '_polegar', [(sg*28, -20), (sg*58, -46), (sg*66, -70), (sg*50, -78), (sg*30, -60)], color, 0.4, g, line=4)
    return g

def arm(name, parent, shoulder, z, sleeve, up_len=135, fo_len=120, w0=58, w1=46, hand_open=True, flip=False):
    """ombro -> cotovelo -> punho -> mão; o antebraço fica atrás da ponta arredondada do braço (sem junta aparente)"""
    sh = empty(name + '_ombro', (shoulder[0], shoulder[1], z), parent)
    r = w1/2 + 4
    shape(name + '_braco', [(-w0/2, 14), (w0/2, 14), (r, -up_len + 4), (r*0.7, -up_len - r*0.6), (0, -up_len - r*0.85),
                             (-r*0.7, -up_len - r*0.6), (-r, -up_len + 4)], sleeve, 0, sh, line=5, smooth=False)
    el = empty(name + '_cotovelo', (0, -up_len + 4, -0.5), sh)
    shape(name + '_antebraco', [(-w1/2, 6), (w1/2, 6), (w1/2 - 4, -fo_len + 22), (-w1/2 + 4, -fo_len + 22)], sleeve, 0, el, line=5, smooth=False)
    shape(name + '_pulso', [(-15, -fo_len + 28), (15, -fo_len + 28), (15, -fo_len - 2), (-15, -fo_len - 2)], SKIN, -0.2, el, line=4, smooth=False)
    wr = empty(name + '_punho', (0, -fo_len, 0.3), el)
    hand(name + '_mao', wr, 0.5, open_=hand_open, flip=flip)
    return sh, el, wr

# ---------------------------------------------------------------- JESUS (sentado na borda do poço)
J = empty('jesus', (-250, -238, 200))
shape('j_saia', [(-108, 10), (108, 10), (150, -230), (120, -262), (-120, -262), (-150, -230)], CREAM, 0, J, line=6)
stroke('j_dobra1', [(-40, -40), (-60, -230)], 3, 1, J); stroke('j_dobra2', [(40, -40), (62, -230)], 3, 1, J)
for k, x in enumerate((-60, 60)):
    shape(f'j_pe{k}', oval(x, -270, 40, 18, 12), SKIN, 0.5, J, line=4.5)
    stroke(f'j_sandalia{k}', [(x - 30, -262), (x + 30, -262)], 4, 1.2, J, color='#7a4a2a')
tronco = empty('j_tronco', (0, 0, 2), J)
shape('j_torso', [(-100, 0), (100, 0), (118, 220), (80, 262), (-80, 262), (-118, 220)], CREAM, 0, tronco, line=6)
shape('j_manto', [(-118, 220), (-80, 262), (-40, 262), (110, 40), (100, 0), (40, 0)], RED, 0.5, tronco, line=5, smooth=False)
shape('j_faixa', [(-104, 8), (104, 8), (104, 40), (-104, 40)], SASH, 1, tronco, line=4.5, smooth=False)
pesc = empty('j_pescoco', (0, 262, 3), tronco)
shape('j_pesco', [(-30, -20), (30, -20), (28, 26), (-28, 26)], SKIN_D, -1.5, pesc, line=4.5, smooth=False)
JH = empty('j_cabeca', (0, 14, 1), pesc)
shape('j_cabelo_tras', [(-150, 150), (-140, 260), (-60, 300), (60, 300), (140, 260), (150, 150), (160, -30), (110, -60),
                        (90, 120), (-90, 120), (-110, -60), (-160, -30)], HAIR, -3, JH, line=6)
shape('j_rosto', [(-104, 140), (-96, 220), (-50, 262), (0, 270), (50, 262), (96, 220), (104, 140), (96, 60), (60, 10), (0, -6),
                  (-60, 10), (-96, 60)], SKIN, 0, JH, line=6)
shape('j_barba', [(-104, 120), (-90, 56), (-56, 4), (0, -22), (56, 4), (90, 56), (104, 120), (80, 92), (50, 74), (0, 70),
                  (-50, 74), (-80, 92)], HAIR, 1, JH, line=5)
shape('j_franja', [(-110, 190), (-90, 250), (-40, 280), (0, 284), (40, 280), (90, 250), (110, 190), (70, 236), (10, 250),
                   (0, 236), (-10, 250), (-70, 236)], HAIR, 3, JH, line=5)
jeL = eye('j_olhoE', -40, 158, 21, 22, JH, 2, lid=0.32); jeR = eye('j_olhoD', 40, 158, 21, 22, JH, 2, lid=0.32)   # olhar calmo
jbL = empty('j_sobE', (-40, 194, 4), JH); shape('j_sobrE', [(-30, -4), (28, 2), (28, 12), (-30, 8)], HAIR, 0, jbL, line=3, smooth=False)
jbR = empty('j_sobD', (40, 194, 4), JH); shape('j_sobrD', [(-28, 2), (30, -4), (30, 8), (-28, 12)], HAIR, 0, jbR, line=3, smooth=False)
stroke('j_nariz', [(4, 150), (14, 118), (22, 106), (8, 100)], 4.5, 4, JH)
shape('j_bigode', [(-46, 96), (-20, 106), (0, 100), (20, 106), (46, 96), (30, 84), (0, 88), (-30, 84)], HAIR, 4, JH, line=4)
jm = mouths('j_boca', empty('j_boca_piv', (0, 74, 5), JH), 0, w=0.9)
jA_sh, jA_el, jA_wr = arm('j_bracoE', tronco, (-104, 230), 4, CREAM)        # braço que oferece (lado do quadro esquerdo)
jB_sh, jB_el, jB_wr = arm('j_bracoD', tronco, (104, 230), 4, CREAM, flip=True)
jA_sh.rotation_euler.z = math.radians(-12); jA_el.rotation_euler.z = math.radians(58)      # mãos no colo
jB_sh.rotation_euler.z = math.radians(12); jB_el.rotation_euler.z = math.radians(-58)

# ---------------------------------------------------------------- A SAMARITANA (em pé, com o pote no ombro)
M = empty('mulher', (900, -560, 220))
for k, x in enumerate((-40, 40)):
    pe = empty(f'm_pe{k}', (x, 0, -1), M)
    shape(f'm_pe{k}_f', oval(0, 10, 34, 15, 12), SKIN, 0, pe, line=4.5)
MB = empty('m_corpo', (0, 0, 0), M)
shape('m_vestido', [(-80, 520), (80, 520), (110, 300), (150, 20), (0, 10), (-150, 20), (-110, 300)], OCHRE, 0, MB, line=6)
shape('m_barra', [(-148, 60), (148, 60), (150, 20), (-150, 20)], VEIL, 0.5, MB, line=4, smooth=False)
stroke('m_dobra', [(-30, 300), (-50, 40)], 3, 1, MB); stroke('m_dobra2', [(40, 280), (60, 40)], 3, 1, MB)
shape('m_cinto', [(-100, 330), (100, 330), (102, 300), (-102, 300)], VEIL, 1, MB, line=4, smooth=False)
mp = empty('m_pescoco', (0, 520, 2), MB)
shape('m_pesco', [(-26, -16), (26, -16), (24, 22), (-24, 22)], SKIN_D, -1.5, mp, line=4.5, smooth=False)
MH = empty('m_cabeca', (0, 10, 1), mp)
shape('m_veu_tras', [(-140, 160), (-120, 270), (-40, 310), (40, 310), (120, 270), (140, 160), (160, -60), (90, -80),
                     (90, 100), (-90, 100), (-90, -80), (-160, -60)], VEIL, -3, MH, line=6)
shape('m_rosto', [(-92, 140), (-86, 210), (-46, 250), (0, 258), (46, 250), (86, 210), (92, 140), (82, 70), (48, 16), (0, 0),
                  (-48, 16), (-82, 70)], SKIN, 0, MH, line=6)
shape('m_cabelo', [(-92, 200), (-60, 236), (0, 246), (60, 236), (92, 200), (40, 214), (0, 206), (-40, 214)], HAIR, 1, MH, line=4)
shape('m_veu_frente', [(-104, 160), (-96, 250), (-40, 296), (0, 302), (40, 296), (96, 250), (104, 160), (86, 214), (40, 244),
                       (0, 250), (-40, 244), (-86, 214)], VEIL, 3, MH, line=5)
stroke('m_faixa', [(-98, 226), (-40, 262), (0, 268), (40, 262), (98, 226)], 6, 3.6, MH, color='#e0b040')
meL = eye('m_olhoE', -38, 150, 22, 26, MH, 2, lashes=True); meR = eye('m_olhoD', 38, 150, 22, 26, MH, 2, lashes=True)
mbL = empty('m_sobE', (-38, 194, 4), MH); stroke('m_sobrE', [(-24, -4), (0, 4), (24, 0)], 4, 0, mbL, color=HAIR)
mbR = empty('m_sobD', (38, 194, 4), MH); stroke('m_sobrD', [(-24, 0), (0, 4), (24, -4)], 4, 0, mbR, color=HAIR)
stroke('m_nariz', [(2, 140), (10, 112), (16, 102), (4, 98)], 4, 4, MH)
for k, x in enumerate((-58, 58)):
    shape(f'm_bochecha{k}', oval(x, 104, 16, 10, 10), '#e88a7a', 0.6, MH, line=0)
mm = mouths('m_boca', empty('m_boca_piv', (0, 62, 5), MH), 0, w=0.85, lips='#b04a55')
# braço do pote (lado direito do quadro) e braço livre
mA_sh, mA_el, mA_wr = arm('m_bracoD', MB, (92, 500), 4, OCHRE, up_len=125, fo_len=110, w0=50, w1=40, flip=True)
mA_sh.rotation_euler.z = math.radians(158); mA_el.rotation_euler.z = math.radians(4); mA_wr.rotation_euler.z = math.radians(-30)
pote = empty('m_pote', (232, 690, 1.0), MB)
shape('pote_corpo', [(-50, 120), (50, 120), (58, 96), (110, 40), (118, -40), (90, -110), (0, -136), (-90, -110), (-118, -40),
                     (-110, 40), (-58, 96)], CLAY, 0, pote, line=6)
shape('pote_boca', oval(0, 124, 54, 14, 12), '#8a4426', 0.5, pote, line=4)
stroke('pote_faixa', [(-112, 0), (0, -12), (112, 0)], 4, 0.6, pote, color='#e8a070')
mB_sh, mB_el, mB_wr = arm('m_bracoE', MB, (-92, 500), 4, OCHRE, up_len=125, fo_len=110, w0=50, w1=40)
mB_sh.rotation_euler.z = math.radians(-10); mB_el.rotation_euler.z = math.radians(10)

# ---------------------------------------------------------------- animação
# piscadas
for lid in (jeL[2], jeR[2]):
    for t in (0.6, 3.1, 6.4, 9.0): blink(lid, fr(t))
for lid in (meL[2], meR[2]):
    for t in (1.0, 4.4, 7.6): blink(lid, fr(t))
# a mulher chega andando (0 a 1,4 s) e para
key(M, 'location', 1, 900, 0); key(M, 'location', fr(1.4), 330, 0)
for f in range(1, fr(1.4) + 1, 2):
    ph = f/FPS*2*math.pi*2.2
    key(MB, 'location', f, abs(math.sin(ph))*10, 1)
    key(MB, 'rotation_euler', f, math.radians(2.5*math.sin(ph)), 2)
    for k, pe in enumerate((M.children[0], M.children[1])):
        key(pe, 'location', f, max(0, math.sin(ph + k*math.pi))*14, 1)
key(MB, 'location', fr(1.4) + 2, 0, 1); key(MB, 'rotation_euler', fr(1.4) + 2, 0, 2)
for pe in M.children[:2]: key(pe, 'location', fr(1.4) + 2, 0, 1)
# olhares: os dois se olham
for (pupL, pupR, dx) in ((jeL[1], jeR[1], 7), (meL[1], meR[1], -7)):
    for p in (pupL, pupR): key(p, 'location', 1, 0, 0); key(p, 'location', fr(1.6), dx, 0)
# JESUS: gesto de oferecer a mão no "Por favor", cabeça inclina, sobrancelhas sobem (gentil)
f0, f1 = fr(at(W1, 'por')[1]) - 3, fr(at(W1, 'favor')[2])
for ob, idx, a, b in ((jB_sh, 2, 12, 72), (jB_el, 2, -58, 22)):
    key(ob, 'rotation_euler', f0, math.radians(a), idx); key(ob, 'rotation_euler', f1, math.radians(b), idx)
    key(ob, 'rotation_euler', fr(T2 + 0.5), math.radians(b), idx); key(ob, 'rotation_euler', fr(T2 + 1.1), math.radians(a), idx)
key(jB_wr, 'rotation_euler', f0, 0, 2); key(jB_wr, 'rotation_euler', f1, math.radians(-25), 2)
key(jB_wr, 'rotation_euler', fr(T2 + 1.1), 0, 2)
key(JH, 'rotation_euler', fr(T1), 0, 2); key(JH, 'rotation_euler', fr(T1 + 0.5), math.radians(6), 2)
key(JH, 'rotation_euler', fr(T1 + D1), math.radians(4), 2); key(JH, 'rotation_euler', fr(T1 + D1 + 0.6), 0, 2)
for b, sgn in ((jbL, 1), (jbR, -1)):
    key(b, 'location', fr(T1), 194, 1); key(b, 'location', fr(T1 + 0.3), 202, 1); key(b, 'location', fr(T1 + D1 + 0.3), 194, 1)
jvis = lipsync(jm, W1, 0)
# A SAMARITANA: desconfiada (uma sobrancelha erguida), mão no peito em "samaritana", palma aberta em "Então como é que"
key(mbL, 'location', fr(T2 - 0.2), 194, 1); key(mbL, 'location', fr(T2 + 0.15), 214, 1)
key(mbL, 'rotation_euler', fr(T2 + 0.15), math.radians(10), 2)
key(mbR, 'rotation_euler', fr(T2 + 0.15), math.radians(-8), 2); key(mbR, 'location', fr(T2 + 0.15), 188, 1)
key(MH, 'rotation_euler', fr(T2), 0, 2); key(MH, 'rotation_euler', fr(T2 + 0.4), math.radians(-7), 2)
fs = fr(at(W2, 'samaritana')[1]) - 4
key(mB_sh, 'rotation_euler', fs, math.radians(-10), 2); key(mB_sh, 'rotation_euler', fs + 6, math.radians(-4), 2)
key(mB_el, 'rotation_euler', fs, math.radians(10), 2); key(mB_el, 'rotation_euler', fs + 6, math.radians(128), 2)  # mão no peito
fe = fr(at(W2, 'entao')[1]) - 4
key(mB_sh, 'rotation_euler', fe, math.radians(-4), 2); key(mB_sh, 'rotation_euler', fe + 6, math.radians(-38), 2)
key(mB_el, 'rotation_euler', fe, math.radians(128), 2); key(mB_el, 'rotation_euler', fe + 6, math.radians(-112), 2)  # palma para cima, aberta
key(mB_wr, 'rotation_euler', fe, 0, 2); key(mB_wr, 'rotation_euler', fe + 6, math.radians(20), 2)
fa = fr(at(W2, 'pede')[1])
key(MH, 'rotation_euler', fa - 6, math.radians(-7), 2); key(MH, 'rotation_euler', fa + 4, math.radians(5), 2)
for b in (mbL, mbR):
    key(b, 'location', fa - 6, b.location[1], 1); key(b, 'location', fa + 2, 216, 1)
key(mbR, 'rotation_euler', fa - 6, math.radians(-8), 2); key(mbR, 'rotation_euler', fa + 2, 0, 2)
mvis = lipsync(mm, W2, 0)
# respiração leve dos dois
for f in range(1, NF + 1, 15):
    key(tronco, 'scale', f, 1 + 0.008*math.sin(f/FPS*2*math.pi/2.2), 1)

# ---------------------------------------------------------------- câmeras (ortográficas) e cortes
def camera(name, x, y, scale):
    cd = bpy.data.cameras.new(name); cd.type = 'ORTHO'; cd.ortho_scale = scale; cd.clip_start = 1; cd.clip_end = 5000
    co = bpy.data.objects.new(name, cd); COL.objects.link(co); co.location = (x, y, 2000)
    return co
cw = camera('cam_aberto', 0, 60, 2500)
cj = camera('cam_jesus', -250, 60, 1050)
cm = camera('cam_mulher', 330, -10, 1150)
key(cw.data, 'ortho_scale', 1, 2500); key(cw.data, 'ortho_scale', fr(T1 + 0.2), 2350)
key(cj.data, 'ortho_scale', fr(T1), 1080); key(cj.data, 'ortho_scale', fr(T2), 980)
key(cm.data, 'ortho_scale', fr(T2), 1180); key(cm.data, 'ortho_scale', fr(END), 1040)
for f, c in ((1, cw), (fr(T1 + 0.25), cj), (fr(T2 - 0.1), cm)):
    mk = sc.timeline_markers.new(c.name, frame=f); mk.camera = c
sc.camera = cw

if args and args[0] == 'blend':
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, 'sitcom_teste.blend'))
    print('BLEND_OK', NF)
elif args and args[0] == 'render':
    if len(args) >= 3:
        sc.frame_start, sc.frame_end = int(args[1]), min(int(args[2]), NF)
    os.makedirs(OUT, exist_ok=True)
    bpy.ops.render.render(animation=True)
    print('RENDER_OK', sc.frame_start, sc.frame_end)
elif args and args[0] == 'still':
    os.makedirs(OUT, exist_ok=True)
    for f in args[1:]:
        sc.frame_set(int(f)); sc.render.filepath = os.path.join(OUT, f'still_{int(f):04d}.png')
        bpy.ops.render.render(write_still=True)
    print('STILL_OK')
print('NF', NF, 'T1', T1, 'T2', round(T2, 2), 'END', round(END, 2))
