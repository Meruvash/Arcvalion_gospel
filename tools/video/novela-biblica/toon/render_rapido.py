"""Render rápido da Novela Bíblica (vale para todos os episódios).

O que muda em relação ao render antigo (medido em 01/12/2026 no filme da samaritana):
1. Acabamento (vinheta, brilho e grão) pré-calculado: a vinheta é uma matriz pronta, o grão vem de 12 texturas sorteadas
   uma vez, e o brilho (bloom) é calculado em meia resolução. Antes: 0,20 s por quadro.
2. Sem PNG no meio do caminho: cada processo manda os quadros crus direto para o ffmpeg, que grava um trecho do vídeo.
   Antes: 0,19 s por quadro só para gravar o PNG (e o ffmpeg ainda tinha de ler tudo de volta).
3. O elenco é carregado uma vez e dividido entre os processos (fork, sem copiar a memória).

Uso dentro de um filme.py:
    from render_rapido import Acabamento, render_paralelo
    ACAB = Acabamento()
    ...  img = ACAB(img, f)        # no lugar de finish()/acabamento()
    render_paralelo(lambda f: frame(f, A), n_quadros, 'saida_sem_audio.mp4', audio='filme_audio_final.wav')
"""
import os, subprocess, multiprocessing as mp
import numpy as np
from PIL import Image, ImageFilter

FW, FH, FPS = 1080, 1920, 30

class Acabamento:
    """vinheta + brilho suave + grão fino, com tudo o que não muda calculado uma vez só"""
    def __init__(self, w=FW, h=FH, vinheta=0.32, brilho=0.38, grao=4.0, n_grao=12, seed=7):
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        self.vig = np.clip(1 - vinheta*(((xx - w/2)/(w*0.8))**2 + ((yy - h*0.42)/(h*0.7))**2), 0.6, 1)[..., None]
        r = np.random.default_rng(seed)
        self.graos = [r.normal(0, grao, (h, w, 1)).astype(np.float32) for _ in range(n_grao)]
        self.brilho = brilho; self.w, self.h = w, h

    def __call__(self, img, f=0):
        a = np.asarray(img.convert('RGB'), dtype=np.float32)*self.vig
        small = Image.fromarray(np.clip((a[::2, ::2] - 170)*2.2, 0, 255).astype(np.uint8))      # luzes, em meia resolução
        bl = np.asarray(small.filter(ImageFilter.GaussianBlur(12)).resize((self.w, self.h), Image.BILINEAR), dtype=np.float32)
        a = 255 - (255 - a)*(1 - self.brilho*bl/255)
        a += self.graos[f % len(self.graos)]
        return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

_FN = None
def _trecho(args):
    lo, hi, path, crf = args
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{FW}x{FH}', '-r', str(FPS), '-i', '-',
           '-c:v', 'libx264', '-crf', str(crf), '-preset', 'veryfast', '-pix_fmt', 'yuv420p', path]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(lo, hi):
        p.stdin.write(_FN(f).convert('RGB').tobytes())
    p.stdin.close(); p.wait()
    return path

def render_paralelo(frame_fn, n, saida, audio=None, procs=None, crf=16, pasta=None):
    """divide os quadros entre os processos; cada um grava um trecho; no fim junta os trechos (e o áudio, se houver)"""
    global _FN
    _FN = frame_fn
    procs = procs or os.cpu_count() or 4
    pasta = pasta or os.path.join(os.path.dirname(os.path.abspath(saida)), 'trechos')
    os.makedirs(pasta, exist_ok=True)
    blocos = max(procs*3, 1)                                   # mais blocos que processos: ninguém fica parado no fim
    lim = [round(n*k/blocos) for k in range(blocos + 1)]
    jobs = [(lim[k], lim[k + 1], os.path.join(pasta, f't{k:03d}.mp4'), crf) for k in range(blocos) if lim[k + 1] > lim[k]]
    with mp.get_context('fork').Pool(procs) as pool:
        partes = pool.map(_trecho, jobs, chunksize=1)
    lista = os.path.join(pasta, 'lista.txt')
    open(lista, 'w').write(''.join(f"file '{p}'\n" for p in partes))
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lista]
    if audio: cmd += ['-i', audio, '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest']
    else: cmd += ['-c', 'copy']
    subprocess.run(cmd + ['-movflags', '+faststart', saida], check=True)
    for p in partes: os.remove(p)
    return saida
