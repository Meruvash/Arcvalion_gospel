"""3 Shorts verticais (1080x1920) cortados do filme completo, para divulgar o vídeo longo.
Layout: fundo com o próprio vídeo desfocado, o vídeo 16:9 no meio, gancho em cima e chamada para o vídeo completo embaixo.
Uso: python3 shorts.py"""
import os, subprocess
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
OURO = (255, 200, 40)
SRC = os.path.join(HERE, 'os_7_sinais_completo.mp4')
CORTES = [   # os 3 cortes do padrão do experimento: a cena de abertura, o segredo do meio e a virada principal
    ('short1_gancho', 0.0, 18.2, ['MORTO HAVIA', 'QUATRO DIAS.', 'TIREM A PEDRA!'], 2),
    ('short2_foi_atras', 231.5, 275.6, ['EXPULSO', 'E SOZINHO.', 'E JESUS FOI ATRÁS'], 2),
    ('short3_oitavo_sinal', 386.6, 466.1, ['SETE SINAIS.', 'E DEPOIS,', 'O OITAVO'], 2),
]
def overlay(linhas, dourada, out):
    im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FONT, 92)
    y = 250
    for k, l in enumerate(linhas):
        d.text((540, y), l, font=f, fill=OURO if k == dourada else (255, 255, 255), anchor='mm', stroke_width=10, stroke_fill=(10, 6, 4))
        y += 118
    f2 = ImageFont.truetype(FONT, 58); f3 = ImageFont.truetype(FONT, 46)
    d.rounded_rectangle([140, 1420, 940, 1560], radius=70, fill=(220, 40, 40, 235), outline=(10, 6, 4), width=6)
    d.text((540, 1490), '▶ HISTÓRIA COMPLETA', font=f2, fill=(255, 255, 255), anchor='mm')
    d.text((540, 1630), 'Os 7 sinais de Jesus, no canal', font=f3, fill=(255, 255, 255), anchor='mm', stroke_width=6, stroke_fill=(10, 6, 4))
    im.save(out)
for nome, a, b, linhas, dour in CORTES:
    ov = os.path.join(HERE, 'shorts', nome + '_ov.png'); overlay(linhas, dour, ov)
    dur = b - a
    fc = ("[0:v]split=2[a][b];"
          "[a]scale=-2:1920,crop=1080:1920,boxblur=30:2,eq=brightness=-0.18[bg];"
          "[b]scale=1080:-2[fg];"
          "[bg][fg]overlay=0:(1920-h)/2-60[v1];"
          "[v1][1:v]overlay=0:0,"
          f"fade=t=in:st=0:d=0.3,fade=t=out:st={dur - 0.5:.2f}:d=0.5[v]")
    out = os.path.join(HERE, 'shorts', nome + '.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.2f}', '-t', f'{dur:.2f}', '-i', SRC, '-i', ov,
                    '-filter_complex', fc, '-map', '[v]', '-map', '0:a',
                    '-af', f'afade=t=in:st=0:d=0.3,afade=t=out:st={dur - 0.6:.2f}:d=0.6',
                    '-c:v', 'libx264', '-crf', '20', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', '30',
                    '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', out], check=True)
    print(out, round(dur, 1), 's')
