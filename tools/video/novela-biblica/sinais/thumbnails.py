"""Thumbnails do vídeo dos 7 sinais (1280x720, desenhadas em 2560x1440 e reduzidas): 3 versões para o teste A/B do YouTube.
Sem imagem de IA: tudo sai do elenco e dos cenários do filme. Uso: python3 thumbnails.py"""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import filme as F
import elenco_sinais as EL, cenarios_sinais as CN
import cartum as CT
W2, H2 = 2560, 1440
FONT = F.FONT
OURO1, OURO2 = (255, 214, 64), (236, 150, 20)

def fundo(nome, blur=6, escuro=0.75):
    im = F.fundo(nome).convert('RGB').resize((W2, H2), Image.LANCZOS).filter(ImageFilter.GaussianBlur(blur))
    return ImageEnhance.Brightness(im).enhance(escuro).convert('RGBA')

def brilho(img, x, y, r, cor, forca=0.8):
    m = Image.new('L', img.size, 0); ImageDraw.Draw(m).ellipse([x - r, y - r, x + r, y + r], fill=int(255*forca))
    m = m.filter(ImageFilter.GaussianBlur(r*0.5))
    img.paste(Image.new('RGBA', img.size, cor + (255,)), (0, 0), m)

def contorno_luz(sp, cor=(255, 220, 150), larg=10):
    """contorno de luz em volta do personagem (separa do fundo, como nas thumbnails que mais clicam)"""
    a = sp.getchannel('A')
    big = a.filter(ImageFilter.MaxFilter(larg*2 + 1)).filter(ImageFilter.GaussianBlur(larg*0.6))
    halo = Image.new('RGBA', sp.size, cor + (0,)); halo.putalpha(big)
    out = Image.new('RGBA', sp.size, (0, 0, 0, 0)); out.alpha_composite(halo); out.alpha_composite(sp)
    return out

def texto(img, xy, txt, tam, cor=(255, 255, 255), dourado=False, ancora='la', borda=16):
    d = ImageDraw.Draw(img); f = ImageFont.truetype(FONT, tam)
    x, y = xy
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text((x + 10, y + 14), txt, font=f, fill=(0, 0, 0, 200), anchor=ancora, stroke_width=borda, stroke_fill=(0, 0, 0, 200))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    if dourado:
        bbox = d.textbbox((x, y), txt, font=f, anchor=ancora, stroke_width=borda)
        d.text((x, y), txt, font=f, fill=(0, 0, 0), anchor=ancora, stroke_width=borda, stroke_fill=(12, 6, 2))
        m = Image.new('L', img.size, 0); ImageDraw.Draw(m).text((x, y), txt, font=f, fill=255, anchor=ancora)
        g = np.zeros((img.height, img.width, 3), np.float32)
        yy = np.clip((np.arange(img.height) - bbox[1])/max(1, bbox[3] - bbox[1]), 0, 1)[:, None]
        g[...] = (np.array(OURO1)*(1 - yy) + np.array(OURO2)*yy)[:, None, :][:, 0, :][:, None, :]
        img.paste(Image.fromarray(g.astype(np.uint8)).convert('RGBA'), (0, 0), m)
    else:
        d.text((x, y), txt, font=f, fill=cor, anchor=ancora, stroke_width=borda, stroke_fill=(12, 6, 2))

def acabamento(img):
    a = np.asarray(img.convert('RGB')).astype(np.float32)
    yy, xx = np.mgrid[0:H2, 0:W2].astype(np.float32)
    vig = np.clip(1 - 0.45*(((xx - W2*0.55)/(W2*0.7))**2 + ((yy - H2*0.5)/(H2*0.75))**2), 0.45, 1)[..., None]
    a = a*vig
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    im = ImageEnhance.Color(im).enhance(1.18); im = ImageEnhance.Contrast(im).enhance(1.08)
    im = im.resize((1280, 720), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
    return im

def capa_a():
    """Jesus em close, os potes acesos e o oitavo brilhando: O 8º SINAL"""
    img = fundo('potes8', 3, 0.95)
    brilho(img, 2200, 760, 420, (255, 250, 220), 0.8)
    sp = contorno_luz(EL.sprite('jesus', s=1.45, expr='sereno', olhar=0.25), larg=12)
    img.alpha_composite(sp, (int(700 - sp.width/2), 80))
    texto(img, (1350, 140), 'O 8º', 300, dourado=True)
    texto(img, (1350, 450), 'SINAL', 260)
    texto(img, (1360, 760), 'ninguém esperava', 110)
    return acabamento(img)

def capa_b():
    """a multidão indo embora de costas e Jesus triste: ELES FORAM EMBORA"""
    img = fundo('monte_vazio', 4, 0.85)
    t = CT.Tela(W2, H2); t.img = t.img  # costas em escala maior
    lay = CT.Tela(); F.costas(lay, 9, 7); im = lay.final().resize((W2, H2)); img.alpha_composite(im)
    brilho(img, 1900, 640, 560, (255, 200, 120), 0.5)
    sp = contorno_luz(EL.sprite('jesus', s=1.4, expr='triste', lagrima=True, olhar=-0.4), larg=12)
    img.alpha_composite(sp, (int(1950 - sp.width/2), 80))
    texto(img, (80, 120), 'DEPOIS DO', 170)
    texto(img, (80, 310), 'MILAGRE,', 170)
    texto(img, (80, 520), 'FORAM EMBORA', 190, dourado=True)
    return acabamento(img)

def capa_c():
    """o cego expulso e Jesus que foi atrás: ELE FOI ATRÁS"""
    img = fundo('rua', 5, 0.75)
    brilho(img, 1300, 700, 700, (255, 220, 150), 0.6)
    sp = contorno_luz(EL.sprite('cego', s=1.25, expr='riso', lagrima=True, olhar=0.5), larg=10)
    img.alpha_composite(sp.transpose(Image.FLIP_LEFT_RIGHT), (int(2050 - sp.width/2), 260))
    sp = contorno_luz(EL.sprite('jesus', s=1.35, expr='sereno', gesto='mostra'), larg=10)
    img.alpha_composite(sp, (int(1350 - sp.width/2), 140))
    texto(img, (70, 120), 'EXPULSO.', 190)
    texto(img, (70, 330), 'E JESUS', 190)
    texto(img, (70, 540), 'FOI ATRÁS', 200, dourado=True)
    return acabamento(img)

if __name__ == '__main__':
    os.makedirs(os.path.join(HERE, 'thumbs'), exist_ok=True)
    for nome, fn in (('A_o_oitavo_sinal', capa_a), ('B_foram_embora', capa_b), ('C_ele_foi_atras', capa_c)):
        im = fn(); p = os.path.join(HERE, 'thumbs', f'thumb_{nome}.jpg'); im.save(p, quality=95); print(p, os.path.getsize(p)//1024, 'KB')
