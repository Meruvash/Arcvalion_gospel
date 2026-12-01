"""Capa do YouTube (1280x720): José governador com olhos marejados e os irmãos com o rosto no chão."""
import os, sys
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import filme as F, elenco as EL
F.TL = F.linha_do_tempo()
img = F.fundo('salao').copy()
t = F.CT.Tela(); F.prostrados(t, 11, 1010, 80, 1840, 1.0); ad = t.final()
sp = EL.sprite('jose', s=1.05, expr='triste', lagrima=True, olhar=-0.35)
img.alpha_composite(sp, (int(1300 - sp.width/2), 40)); img.alpha_composite(ad)
img = img.convert('RGB').resize((1280, 720), Image.LANCZOS)
d = ImageDraw.Draw(img); f = ImageFont.truetype(F.FONT, 92); f2 = ImageFont.truetype(F.FONT, 50)
d.text((40, 120), 'VENDIDO', font=f, fill=(255, 255, 255), stroke_width=8, stroke_fill=(10, 6, 4))
d.text((40, 225), 'PELOS IRMÃOS', font=f, fill=F.OURO, stroke_width=8, stroke_fill=(10, 6, 4))
d.text((44, 345), '22 anos depois...', font=f2, fill=(255, 255, 255), stroke_width=6, stroke_fill=(10, 6, 4))
img.save(os.path.join(HERE, 'capa_youtube.png')); print('ok')
