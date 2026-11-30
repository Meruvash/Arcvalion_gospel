"""Capa do YouTube (1280x720) da samaritana, no estilo referência."""
import os, sys
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import filme as F
A = F.cast()
bg = A['mundo_blur'].crop((0, 700, 1300, 700 + 731)).resize((1280, 720)).convert('RGBA')
F.sun_glow(bg, 640, 120, 380, 150)
F.put(bg, A, ('j_off', 'neutral'), 330, 720 + 1350, 2000)
F.put(bg, A, ('m_peito', 'shock'), 960, 720 + 1350, 1900, flip=True)
d = ImageDraw.Draw(bg)
f = lambda s: ImageFont.truetype(F.FONT, s)
d.text((640, 90), 'ELE SABIA TUDO', font=f(104), fill=(255, 255, 255, 255), anchor='mm', stroke_width=10, stroke_fill=F.BLK + (255,))
d.text((640, 650), 'e mesmo assim pediu água', font=f(62), fill=F.CAP + (255,), anchor='mm', stroke_width=7, stroke_fill=F.BLK + (255,))
F.SC.acabamento(bg, 3).save(os.path.join(HERE, 'capa_youtube.png')); print('ok')
