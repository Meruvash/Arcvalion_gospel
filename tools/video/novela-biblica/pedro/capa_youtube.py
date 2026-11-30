"""Capa do YouTube (1280x720) de "Duas fogueiras": Pedro assustado na fogueira da noite, Jesus na da manhã."""
import os, sys
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import filme as F
A = F.cast()
W_, H_ = 1280, 720
img = Image.new('RGBA', (W_, H_))
left = A['patio'].crop((150, 1150, 150 + 650, 1150 + 730)).resize((640, 720))
F.put(left, A['fog1'], 330, 720, 200); F.fire_fx(left, 330, 690, 0.7, 0.4)
right = A['praia'].crop((400, 1250, 400 + 650, 1250 + 730)).resize((640, 720))
F.put(right, A['fog2'], 330, 720, 200); F.embers_fx(right, 330, 700, 0.7, 0.4)
img.paste(left, (0, 0)); img.paste(right, (640, 0))
F.put(img, A[('pp', 'shock')], 300, 720 + 560, 1220)
F.put(img, A[('jr', 'neutral')], 990, 720 + 560, 1220)
d = ImageDraw.Draw(img)
d.line([(640, 0), (640, H_)], fill=F.INK + (255,), width=8)
font = lambda s: ImageFont.truetype(F.FONT, s)
d.text((640, 90), 'NEGOU 3 VEZES', font=font(104), fill=(255, 255, 255, 255), anchor='mm', stroke_width=10, stroke_fill=F.INK + (255,))
d.text((640, 640), 'e Jesus perguntou 3 vezes', font=font(64), fill=F.YEL + (255,), anchor='mm', stroke_width=7, stroke_fill=F.INK + (255,))
img = F.finish(img.convert('RGB').resize((1080, 608)).resize((W_, H_)), 0) if False else img.convert('RGB')
img.save(os.path.join(HERE, 'capa_youtube.png'))
print('ok')
