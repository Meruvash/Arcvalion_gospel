"""Mixagem do filme do José: vozes nos tempos da linha_do_tempo.json, efeitos, trilha em 3 partes com abaixamento sob a voz.
Saída: filme_audio.wav e depois filme_audio_final.wav (loudnorm em 2 passadas, -14,5 LUFS / -1,5 dBTP)."""
import json, os, subprocess, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
SR = 44100
def le(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()
import filme as F
TL = json.load(open(f'{HERE}/linha_do_tempo.json'))
N = int((TL[-1]['fim'] + 1.0)*SR)
voz = np.zeros((N, 2), np.float32); fx = np.zeros((N, 2), np.float32); mus = np.zeros((N, 2), np.float32)
def poe(buf, a, t, g=1.0):
    i = int(t*SR); j = min(N, i + len(a)); buf[i:j] += a[:j - i]*g
for s in TL:
    for fid, t0 in s['falas']:
        poe(voz, le(f'{HERE}/voz/proc/fala{fid}.wav'), t0)
for i, p in enumerate(F.PLANOS):
    for nome, off in p.get('sfx', []):
        arq = f'{HERE}/sfx/{nome}.mp3'
        if os.path.exists(arq):
            g = {'fogo': 0.35, 'vento': 0.35, 'camelos': 0.35, 'riso': 0.4, 'sting': 0.55}.get(nome, 0.6)
            poe(fx, le(arq), TL[i]['ini'] + off, g)
# trilha: 3 partes, cada uma começa no início do seu ato, com fade de 2 s na emenda
inicios = [0.0, TL[21]['ini'] - 1.0, TL[40]['ini'] - 1.0]
fins = [TL[21]['ini'] + 1.0, TL[40]['ini'] + 1.0, TL[-1]['fim'] + 1.0]
for k, (a, b) in enumerate(zip(inicios, fins)):
    arq = f'{HERE}/trilha{k + 1}.mp3'
    if not os.path.exists(arq): continue
    m = le(arq); dur = int((b - a)*SR)
    if len(m) < dur:                                        # se a música for mais curta, segura o fim em silêncio
        m = np.concatenate([m, np.zeros((dur - len(m), 2), np.float32)])
    m = m[:dur].copy(); fd = int(2.0*SR)
    m[:fd] *= np.linspace(0, 1, fd)[:, None]; m[-fd:] *= np.linspace(1, 0, fd)[:, None]
    poe(mus, m, a)
# abaixa a trilha quando há voz (envelope suave)
env = np.abs(voz).max(axis=1)
win = int(0.25*SR); cs = np.concatenate([[0], np.cumsum(env)])          # média móvel rápida (soma acumulada)
env = np.interp(np.arange(N), np.arange(N - win + 1) + win//2, (cs[win:] - cs[:-win])/win)
duck = 1 - 0.72*np.clip(env/0.05, 0, 1)
mix = voz*1.0 + fx + mus*0.32*duck[:, None]
mix = np.clip(mix, -1, 1)
import wave
w = wave.open(f'{HERE}/filme_audio.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((mix*32767).astype(np.int16).tobytes()); w.close()
# loudnorm em 2 passadas
r = subprocess.run(['ffmpeg', '-hide_banner', '-i', f'{HERE}/filme_audio.wav', '-af', 'loudnorm=I=-14.5:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
j = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
af = (f"loudnorm=I=-14.5:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:"
      f"measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{HERE}/filme_audio.wav', '-af', af, '-ar', str(SR), f'{HERE}/filme_audio_final.wav'], check=True)
print('ok')
