"""Preview (um quadro) do melhor nível que o desenho em código alcança perto da referência (PROMPT_ESTILO_REFERENCIA.md):
close da samaritana por cima do ombro de Jesus, sol de fim de tarde atrás dela, contorno de luz, foco raso, poeira e névoa."""
import math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops
import samaritana_cast as SC

OUT = os.path.dirname(os.path.abspath(__file__))
FW, FH = 1080, 1920
rng = np.random.default_rng(11)

def noise(h, w, scale, seed):
    r = np.random.default_rng(seed)
    sm = r.normal(0, 1, (max(2, h//scale), max(2, w//scale))).astype(np.float32)
    return np.asarray(Image.fromarray(sm).resize((w, h), Image.BICUBIC))

# ---------------------------------------------------------------- fundo pintado: fim de tarde na Samaria
def fundo():
    yy, xx = np.mgrid[0:FH, 0:FW].astype(np.float32)
    y = yy/FH
    sky = (np.array([92, 96, 150], np.float32)*(1 - y)[..., None]**1.4 +
           np.array([241, 136, 106], np.float32)*(1 - (1 - y)**1.4)[..., None])          # azul lavanda -> pêssego (#f1886a)
    a = sky
    sun = (FW*0.74, FH*0.30)
    g = np.exp(-(((xx - sun[0])/260)**2 + ((yy - sun[1])/260)**2))[..., None]
    g2 = np.exp(-(((xx - sun[0])/700)**2 + ((yy - sun[1])/520)**2))[..., None]
    a = a*(1 - 0.9*g) + np.array([255, 236, 190], np.float32)*0.9*g
    a = a*(1 - 0.35*g2) + np.array([255, 190, 130], np.float32)*0.35*g2
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA')
    d = ImageDraw.Draw(im, 'RGBA')
    # montes em camadas, mais azulados e claros quanto mais longe (perspectiva aérea)
    for k, (base, amp, col) in enumerate(((880, 90, (170, 130, 160)), (980, 120, (140, 100, 140)), (1090, 70, (110, 78, 112)))):
        pts = [(0, FH)]
        for x in range(0, FW + 41, 40):
            pts.append((x, base - amp*(0.6 + 0.4*math.sin(x/170 + k*2.1)) - 30*noise(1, 60, 6, k)[0, min(59, x//18)]))
        pts.append((FW, FH))
        d.polygon(pts, fill=col + (255,))
    # oliveiras e casas de pedra ao longe (vão ficar fora de foco)
    for k in range(22):
        x = rng.uniform(-40, FW + 40); yb = rng.uniform(1080, 1220); r = rng.uniform(30, 70)
        d.ellipse([x - r, yb - r*0.8, x + r, yb + r*0.6], fill=(92, 84, 70, 255))
    for k in range(5):
        x = 80 + k*210 + rng.uniform(-30, 30); w = rng.uniform(70, 120); h = rng.uniform(60, 110)
        d.rectangle([x, 1180 - h, x + w, 1180], fill=(214, 156, 120, 255)); d.rectangle([x + w*0.6, 1180 - h, x + w, 1180], fill=(150, 104, 112, 255))
    d.polygon([(0, 1200), (FW, 1170), (FW, FH), (0, FH)], fill=(196, 140, 96, 255))     # chão de terra quente
    im = im.filter(ImageFilter.GaussianBlur(16))                                          # foco raso: fundo bem desfocado
    a = np.asarray(im.convert('RGB')).astype(np.float32)
    # raios de sol saindo de trás da cabeça dela
    ang = np.arctan2(yy - sun[1], xx - sun[0])
    rays = (0.5 + 0.5*np.sin(ang*14 + 0.7))**6 * np.exp(-np.hypot(xx - sun[0], yy - sun[1])/900)
    a = a + np.array([255, 210, 150], np.float32)*0.28*rays[..., None]
    a += noise(FH, FW, 140, 3)[..., None]*5
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA'), sun

# ---------------------------------------------------------------- luz da cena sobre a figura + contorno de luz (rim light)
def iluminar(fig, sun_xy, origin, warm_side=1.0):
    a = np.asarray(fig).astype(np.float32)
    h, w = a.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    gx = (xx + origin[0] - sun_xy[0]); gy = (yy + origin[1] - sun_xy[1])
    dist = np.hypot(gx, gy)
    lit = np.clip(1.0 - dist/1700, 0, 1)[..., None]                       # mais perto do sol, mais quente
    warm = np.array([1.10, 0.95, 0.82], np.float32); cool = np.array([0.74, 0.72, 0.92], np.float32)
    a[..., :3] = np.clip(a[..., :3]*(cool*(1 - lit*warm_side) + warm*lit*warm_side), 0, 255)
    al = Image.fromarray(a[..., 3].astype(np.uint8))
    er = al.filter(ImageFilter.MinFilter(9))
    edge = np.asarray(ImageChops.subtract(al, er)).astype(np.float32)/255
    # só a borda virada para o sol acende
    nx = np.asarray(al.filter(ImageFilter.GaussianBlur(6))).astype(np.float32)
    gxs = np.gradient(nx, axis=1); gys = np.gradient(nx, axis=0)
    face = np.clip(-(gxs*(gx/(dist + 1)) + gys*(gy/(dist + 1)))/8, 0, 1)
    rim = np.clip(edge*face*2.2, 0, 1)[..., None]
    a[..., :3] = a[..., :3]*(1 - rim) + np.array([255, 226, 170], np.float32)*rim
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

def put(img, fig, cx, top, h):
    s = h/fig.height
    f = fig.resize((int(fig.width*s), int(fig.height*s)), Image.LANCZOS)
    img.alpha_composite(f, (int(cx - f.width/2), int(top)))
    return f, (int(cx - f.width/2), int(top))

def main():
    bg, sun = fundo()
    img = bg.copy()
    # A SAMARITANA: close, desconfiada, pote no ombro; o sol atrás da cabeça
    m = SC.figure('mulher', 'smirk', 'pote_ombro', light='tarde')
    s = 3700/m.height
    m2 = m.resize((int(m.width*s), int(m.height*s)), Image.LANCZOS)
    ox, oy = int(640 - m2.width/2), 520
    m2 = iluminar(m2, sun, (ox, oy))
    sh = Image.new('RGBA', m2.size, (40, 20, 40, 0)); sh.putalpha(m2.getchannel('A').point(lambda v: int(v*0.35)))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)), (ox - 24, oy + 30))        # sombra suave dela no ar (profundidade)
    img.alpha_composite(m2, (ox, oy))
    # JESUS em primeiro plano, de costas (cabelo e ombro com o manto), fora de foco e na contraluz
    fg = Image.new('RGBA', (FW, FH), (0, 0, 0, 0)); d = ImageDraw.Draw(fg)
    d.polygon([(-160, FH), (-140, 1560), (60, 1440), (330, 1460), (430, 1600), (470, FH)], fill=(150, 52, 46, 255))      # ombro e manto
    d.ellipse([-210, 1020, 330, 1600], fill=(46, 28, 24, 255))                                                        # nuca e cabelo
    for k in range(9):
        x0 = -150 + k*55
        d.line([(x0, 1080 + abs(k - 4)*20), (x0 + 30, 1400), (x0 + 10, 1560)], fill=(78, 52, 40, 255), width=8)
    d.line([(250, 1080), (330, 1250), (300, 1460)], fill=(255, 214, 160, 255), width=10)                             # contorno de luz no cabelo
    img.alpha_composite(fg.filter(ImageFilter.GaussianBlur(14)))
    # poeira e faíscas de luz flutuando no sol
    lay = Image.new('RGBA', (FW, FH), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for k in range(160):
        x = rng.uniform(0, FW); y = rng.uniform(0, FH*0.85)
        near = math.exp(-math.hypot(x - sun[0], y - sun[1])/600)
        r = rng.uniform(1.2, 4.2)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 226, 170, int(60 + 180*near)))
    img = Image.alpha_composite(img, lay.filter(ImageFilter.GaussianBlur(6)))
    img = Image.alpha_composite(img, lay.filter(ImageFilter.GaussianBlur(1.2)))
    # névoa quente baixa e vinheta
    a = np.asarray(img.convert('RGB')).astype(np.float32)
    yy, xx = np.mgrid[0:FH, 0:FW].astype(np.float32)
    haze = np.exp(-((yy - 1250)/260)**2)[..., None]
    a = a*(1 - 0.12*haze) + np.array([255, 200, 150], np.float32)*0.12*haze
    vig = (1 - 0.35*(((xx - FW/2)/(FW*0.75))**2 + ((yy - FH*0.45)/(FH*0.7))**2))[..., None]
    a *= np.clip(vig, 0.55, 1)
    # bloom forte nas luzes, grão fino
    bl = np.asarray(Image.fromarray(np.clip((a - 165)*2.2, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(26))).astype(np.float32)
    a = 255 - (255 - a)*(1 - 0.42*bl/255)
    a += rng.normal(0, 4.2, a.shape[:2])[..., None]
    img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    # legenda do estilo referência
    d = ImageDraw.Draw(img)
    f = ImageFont.truetype(SC.FONT, 84)
    txt = 'O senhor é judeu,'
    d.text((FW/2 + 5, 1446), txt, font=f, fill=(20, 12, 8), anchor='mm', stroke_width=11, stroke_fill=(20, 12, 8))
    d.text((FW/2, 1440), txt, font=f, fill=(240, 192, 44), anchor='mm', stroke_width=10, stroke_fill=(28, 18, 10))
    out = os.path.join(OUT, 'preview_ref.png'); img.save(out); print(out)

if __name__ == '__main__':
    main()
