"""Peças para capa deitada do YouTube (16:9, 3840x2160, o tamanho que o YouTube recomenda). Regras: docs/video/CAPAS_YOUTUBE.md
Uso: from capa import *;  C = Capa("fundo.png", ...); C.figura(...); C.texto(...); C.salva("a.jpg")   Coordenadas em fração do quadro (0 a 1)."""
import numpy as np, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageChops
W, H = 3840, 2160
AMARELO, BRANCO, PRETO = (255, 221, 20), (255, 255, 255), (14, 8, 12)
FONTE = os.environ.get("CAPA_FONTE", "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf")
def abre(p): return Image.open(p).convert("RGBA")
def cobre(im, w, h, ax=.5, ay=.5):
    e = max(w/im.width, h/im.height); im = im.resize((round(im.width*e), round(im.height*e)), Image.LANCZOS); x, y = int((im.width-w)*ax), int((im.height-h)*ay); return im.crop((x, y, x+w, y+h))
def tom(im, cor, f):
    """puxa a imagem para uma cor, sem perder o desenho"""
    a = np.asarray(im.convert("RGB")).astype(np.float32)/255; l = a.mean(2, keepdims=True); c = np.array(cor, np.float32)/255; b = np.where(l < .5, 2*l*c, 1-2*(1-l)*(1-c)); return Image.fromarray((np.clip(a*(1-f)+b*f, 0, 1)*255).astype(np.uint8)).convert("RGBA")
class Capa:
    def __init__(s, fundo, ax=.5, ay=.5, desfoque=10, claro=.8, cor=None, forca=.5, sat=1.2):
        f = cobre(abre(fundo) if isinstance(fundo, str) else fundo, W, H, ax, ay).filter(ImageFilter.GaussianBlur(desfoque)); f = tom(f, cor, forca) if cor else f
        s.im = ImageEnhance.Brightness(ImageEnhance.Color(f.convert("RGB")).enhance(sat)).enhance(claro).convert("RGBA")
    def vinheta(s, f=.55, cx=.5, cy=.5):
        y, x = np.mgrid[0:H:8, 0:W:8]; d = np.sqrt(((x/W-cx)/.75)**2+((y/H-cy)/.75)**2); a = Image.fromarray((np.clip((d-.45)/.7, 0, 1)*255*f).astype(np.uint8)).resize((W, H)); k = Image.new("RGBA", (W, H), PRETO+(255,)); k.putalpha(a); s.im.alpha_composite(k)
    def clarao(s, x, y, r, cor, op=.8):
        yy, xx = np.mgrid[0:H:8, 0:W:8]; d = np.hypot(xx-x*W, yy-y*H)/(r*H); a = Image.fromarray((np.clip(1-d, 0, 1)**2*255*op).astype(np.uint8)).resize((W, H)); k = Image.new("RGBA", (W, H), cor+(255,)); k.putalpha(a); s.im.alpha_composite(k)
    def figura(s, arq, x, topo, alt, luz=(255, 170, 60), aro=16, brilho=70, op=.95, vira=False, gira=0, claro=1.06, recorte=None):
        """x = centro, topo = alto da figura, alt = altura da figura inteira, tudo em fração da altura/largura do quadro; pode sair do quadro por baixo"""
        m = abre(arq) if isinstance(arq, str) else arq; m = m.crop(tuple(int(b*q) for b, q in zip(recorte, (m.width, m.height)*2))) if recorte else m; m = m.transpose(Image.FLIP_LEFT_RIGHT) if vira else m; e = alt*H/m.height; m = m.resize((round(m.width*e), round(m.height*e)), Image.LANCZOS); m = m.rotate(gira, expand=True, resample=Image.BICUBIC) if gira else m
        a = m.getchannel("A"); m = ImageEnhance.Brightness(m.convert("RGB")).enhance(claro); m.putalpha(a); p = 260; b = Image.new("L", (m.width+2*p, m.height+2*p)); b.paste(a, (p, p)); X, Y = round(x*W-m.width/2), round(topo*H)
        g = b.resize((b.width//4, b.height//4)); gr = lambda n: g.filter(ImageFilter.GaussianBlur(n/4)).point(lambda v: min(255, int(v*9))).filter(ImageFilter.GaussianBlur(1)).resize(b.size)
        def camada(al, cor, o):
            k = Image.new("RGBA", b.size, cor+(255,)); k.putalpha(al.point(lambda v: int(v*o))); t = Image.new("RGBA", (W, H)); t.paste(k, (X-p, Y-p)); s.im.alpha_composite(t)
        camada(g.filter(ImageFilter.GaussianBlur(brilho/2)).point(lambda v: min(255, int(v*1.5))).resize(b.size), luz, op); camada(gr(aro), luz, 1.)
        t = Image.new("RGBA", (W, H)); t.paste(m, (X, Y)); s.im.alpha_composite(t)
    def texto(s, partes, x, y, alt, gira=0, contorno=.13, entre=0):
        """partes = [(texto, cor), ...] na mesma linha; x, y = centro; alt = altura da letra maiúscula em fração do quadro"""
        f = ImageFont.truetype(FONTE, round(alt*H/.73)); c = round(alt*H*contorno); L = [f.getlength(t) for t, _ in partes]; w, h = int(sum(L)+6*c), int(alt*H*1.9+4*c); k = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(k); base = h//2
        for passo in (0, 1):
            xx = 3*c
            for (t, cor), l in zip(partes, L): d.text((xx, base+(c*.5 if not passo else 0)), t, font=f, anchor="lm", fill=PRETO if not passo else cor, stroke_width=c if not passo else 0, stroke_fill=PRETO); xx += l
        k = k.rotate(gira, expand=True, resample=Image.BICUBIC); t = Image.new("RGBA", (W, H)); t.paste(k, (round(x*W-k.width/2), round(y*H-k.height/2))); s.im.alpha_composite(t)
    def salva(s, arq):
        s.im.convert("RGB").save(arq, quality=93, subsampling=0)
def prova_celular(arqs, saida, fundo=(15, 15, 15)):
    """como a capa aparece de verdade: 360 px (celular) e 168 px (sugeridos), com o selo de duração no canto"""
    o = Image.new("RGB", (20+380*len(arqs), 340), fundo); d = ImageDraw.Draw(o)
    for i, a in enumerate(arqs):
        for w, y in ((360, 10), (168, 225)):
            m = Image.open(a).convert("RGB").resize((w, w*9//16), Image.LANCZOS); o.paste(m, (20+380*i, y)); h = w*9//16; d.rectangle((20+380*i+w-34, y+h-18, 20+380*i+w-4, y+h-4), fill=(0, 0, 0)); d.text((20+380*i+w-31, y+h-17), "3:00", fill="white")
    o.save(saida)
