"""Thumbnails do YouTube (1280x720, desenhadas em 2560x1440 e reduzidas): 3 versões para o teste A/B do YouTube.
Sem imagem de IA: tudo sai do elenco e dos cenários do filme. Uso: python3 thumbnails.py"""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import elenco as EL, cenarios as CN, filme as F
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
    """José chorando em close, irmãos com o rosto no chão embaixo: VENDIDO PELOS IRMÃOS"""
    img = fundo('salao', 8, 0.7)
    brilho(img, 1820, 620, 620, (255, 190, 100), 0.7)
    sp = contorno_luz(EL.sprite('jose', s=1.55, expr='triste', lagrima=True, olhar=-0.45), larg=12)
    img.alpha_composite(sp, (int(1820 - sp.width/2), 60))
    t = CT.Tela(W2, H2); F.prostrados(t, 7, 1400*1, 60, 1500, 1.25); img.alpha_composite(t.final())
    texto(img, (90, 170), 'VENDIDO', 230)
    texto(img, (90, 420), 'PELOS IRMÃOS', 200, dourado=True)
    texto(img, (100, 660), '22 anos depois...', 110)
    return acabamento(img)

def capa_b():
    """o governador e os irmãos de joelhos: ELES NÃO O RECONHECERAM"""
    img = fundo('salao', 4, 0.8)
    brilho(img, 1280, 520, 700, (255, 200, 120), 0.6)
    sp = contorno_luz(EL.sprite('jose', s=1.2, expr='neutro', lagrima=True, olhar=-0.3), larg=10)
    img.alpha_composite(sp, (int(1280 - sp.width/2), 260))
    t = CT.Tela(W2, H2); F.prostrados(t, 9, 1380, 0, W2, 1.5); img.alpha_composite(t.final())
    texto(img, (1280, 40), 'ELES NÃO O', 190, ancora='ma')
    texto(img, (1280, 230), 'RECONHECERAM', 210, dourado=True, ancora='ma')
    return acabamento(img)

def capa_c():
    """o copo de prata no saco do caçula: O COPO ESTAVA NO SACO DELE"""
    img = fundo('estrada', 6, 0.65)
    brilho(img, 820, 900, 520, (255, 240, 200), 0.75)
    t = CT.Tela(W2, H2)
    CN.saco(t, 820, 1380, 2.2, aberto=True); CN.copo_prata(t, 820, 1080, 1.6)
    img.alpha_composite(t.final())
    sp = contorno_luz(EL.sprite('benjamim', s=1.3, expr='medo', olhar=-0.6), larg=10)
    img.alpha_composite(sp, (int(1900 - sp.width/2), 140))
    texto(img, (80, 90), 'QUEM', 200)
    texto(img, (80, 300), 'ROUBOU', 200, dourado=True)
    texto(img, (80, 510), 'O COPO?', 200)
    return acabamento(img)

if __name__ == '__main__':
    os.makedirs(os.path.join(HERE, 'thumbs'), exist_ok=True)
    for nome, fn in (('A_vendido_pelos_irmaos', capa_a), ('B_nao_o_reconheceram', capa_b), ('C_quem_roubou_o_copo', capa_c)):
        im = fn(); p = os.path.join(HERE, 'thumbs', f'thumb_{nome}.jpg'); im.save(p, quality=95); print(p, os.path.getsize(p)//1024, 'KB')
