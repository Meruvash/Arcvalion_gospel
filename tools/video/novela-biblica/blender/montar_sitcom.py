"""Monta o teste sitcom: quadros do Blender + legenda (palavra a palavra) + vozes, ambiente e trilha. Saída: teste_sitcom.mp4"""
import json, os, subprocess
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
S = os.path.join(HERE, '../samaritana')
FONT = os.path.join(HERE, '../toon/fonts/package/files/nunito-latin-900-normal.woff')
FPS = 30
CAP = (240, 192, 44)

def dur(p):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout)
def words(i, t0):
    j = json.load(open(f'{S}/voz/stt/fala{i}.json'))
    return [(w['text'], t0 + w['start'], t0 + w['end']) for w in j['words'] if w['type'] == 'word']
T1 = 1.5; D1 = dur(f'{S}/voz/proc/fala1.wav'); T2 = T1 + D1 + 0.4; D2 = dur(f'{S}/voz/proc/fala2.wav'); END = T2 + D2 + 0.8
caps = []
for ws in (words(1, T1), words(2, T2)):
    cur = []
    for w in ws:
        cur.append(w)
        if len(cur) == 3 or w[0][-1] in '.,?!:':
            caps.append(cur); cur = []
    if cur: caps.append(cur)
caps = [(c[0][1], c[-1][2] + 0.2, ' '.join(w[0] for w in c)) for c in caps]

frames = sorted(f for f in os.listdir(f'{HERE}/out_sitcom') if f.endswith('.png'))
os.makedirs(f'{HERE}/out_sitcom_leg', exist_ok=True)
for k, fn in enumerate(frames):
    t = k/FPS
    im = Image.open(f'{HERE}/out_sitcom/{fn}').convert('RGB')
    cur = [c for c in caps if c[0] <= t < c[1]]
    if cur:
        s_, e_, txt = cur[-1]
        size = 92
        while ImageDraw.Draw(im).textbbox((0, 0), txt, font=ImageFont.truetype(FONT, size), stroke_width=10)[2] > 960 and size > 56:
            size -= 4
        f = ImageFont.truetype(FONT, size); d = ImageDraw.Draw(im)
        a = (t - s_)*FPS < 3
        d.text((545, 1556), txt, font=f, fill=(20, 12, 8), anchor='mm', stroke_width=11, stroke_fill=(20, 12, 8))
        d.text((540, 1550), txt, font=f, fill=tuple(int(v*(0.55 if a else 1)) for v in CAP), anchor='mm', stroke_width=10, stroke_fill=(28, 18, 10))
    im.save(f'{HERE}/out_sitcom_leg/{k:04d}.png', compress_level=1)

ins = ['-i', f'{S}/voz/proc/fala1.wav', '-i', f'{S}/voz/proc/fala2.wav', '-i', f'{S}/trilha_mix.wav',
       '-i', f'{S}/sfx/meiodia.mp3', '-i', f'{S}/sfx/passos.mp3', '-i', f'{S}/sfx/whoosh.mp3', '-i', f'{S}/sfx/whoosh.mp3']
ms = lambda t: int(t*1000)
fc = (f'[0]adelay={ms(T1)}|{ms(T1)}[a];[1]adelay={ms(T2)}|{ms(T2)}[b];[2]atrim=0:{END:.2f},volume=0.9,afade=t=out:st={END - 1:.2f}:d=1[c];'
      f'[3]atrim=0:{END:.2f},volume=0.3[d];[4]atrim=0:1.6,volume=0.5[e];'
      f'[5]atrim=0:1,volume=0.18,adelay={ms(T1 + 0.15)}|{ms(T1 + 0.15)}[f];[6]atrim=0:1,volume=0.18,adelay={ms(T2 - 0.2)}|{ms(T2 - 0.2)}[g];'
      f'[a][b][c][d][e][f][g]amix=inputs=7:normalize=0,atrim=0:{END:.2f},loudnorm=I=-14.5:TP=-1.5:LRA=11[out]')
subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', fc, '-map', '[out]', '-ar', '48000', f'{HERE}/teste_sitcom_audio.wav'], check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', f'{HERE}/out_sitcom_leg/%04d.png', '-i', f'{HERE}/teste_sitcom_audio.wav',
                '-c:v', 'libx264', '-crf', '19', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest',
                '-movflags', '+faststart', f'{HERE}/teste_sitcom.mp4'], check=True)
print('ok', len(frames), 'quadros', round(END, 2), 's')
