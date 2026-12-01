"""Texto por cima das thumbnails de IA (Higgsfield, gpt_image_2_6, pedido do editor em 01/12/2026). O texto é posto em
código para as letras e os acentos saírem perfeitos. Uso: python3 thumb_ia_texto.py"""
import os, sys
from PIL import Image, ImageEnhance, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import thumbnails as T
def faz(base, linhas, saida):
    img = Image.open(os.path.join(HERE, 'thumbs', 'ia', base)).convert('RGBA').resize((T.W2, T.H2), Image.LANCZOS)
    y = 70
    for txt, tam, dour in linhas:
        T.texto(img, (90, y), txt, tam, dourado=dour, borda=18); y += int(tam*1.08)
    im = ImageEnhance.Contrast(img.convert('RGB')).enhance(1.05).resize((1280, 720), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 50, 2))
    p = os.path.join(HERE, 'thumbs', saida); im.save(p, quality=95); print(p)
faz('ia_4.png', [('ELES', 250, False), ('NÃO SABIAM', 250, True)], 'thumb_IA1_eles_nao_sabiam.jpg')
faz('ia_4.png', [('22 ANOS', 260, False), ('DEPOIS...', 260, True)], 'thumb_IA2_22_anos_depois.jpg')
faz('ia_2.png', [('ELES', 250, False), ('NÃO SABIAM', 250, True)], 'thumb_IA3_eles_nao_sabiam_b.jpg')
