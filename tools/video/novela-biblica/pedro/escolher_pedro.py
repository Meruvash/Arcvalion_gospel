"""Pedro com voz consistente (pedido do editor, 30/11): gera candidatas das falas de Pedro e escolhe a mais parecida
com a fala 18 (a confissão, aprovada), medindo tom (F0 mediano), brilho (centroide espectral) e energia."""
import json, os, subprocess, sys, urllib.request
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
VID = "hwnuNyWkl9DjdTFykrN6"
REF = 18
def pcm(p):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32)/32768
def feats(p):
    x = pcm(p); n = 640; hop = 320
    f0s, cents, rms = [], [], []
    for i in range(0, len(x) - n, hop):
        fr = x[i:i + n]*np.hanning(n); r = np.sqrt((fr**2).mean())
        if r < 0.02: continue
        rms.append(r)
        sp = np.abs(np.fft.rfft(fr)); fq = np.fft.rfftfreq(n, 1/16000)
        cents.append((sp*fq).sum()/(sp.sum() + 1e-9))
        ac = np.correlate(fr, fr, 'full')[n - 1:]
        lo, hi = 16000//300, 16000//70
        k = lo + np.argmax(ac[lo:hi])
        if ac[k] > 0.3*ac[0]: f0s.append(16000/k)
    return np.array([np.median(f0s), np.median(cents), np.median(rms)])
def gen(text, seed, stab, style, out):
    body = json.dumps({"text": text, "model_id": "eleven_multilingual_v2", "seed": seed,
                       "voice_settings": {"stability": stab, "similarity_boost": 0.85, "style": style}}).encode()
    r = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VID}?output_format=mp3_44100_128", body,
                               {"xi-api-key": "dummy", "Content-Type": "application/json"})
    open(out, "wb").write(urllib.request.urlopen(r, timeout=240).read())
falas = {f["id"]: f for f in json.load(open(f"{HERE}/falas.json", encoding="utf-8"))}
ref = feats(f"{HERE}/voz/fala{REF}.mp3"); print("ref 18:", ref.round(3))
scale = np.array([ref[0], ref[1], ref[2]])
ids = [int(x) for x in sys.argv[1].split(",")]
for i in ids:
    best = None
    for j, (seed, stab, style) in enumerate(((1800, 0.38, 0.40), (1801 + i, 0.38, 0.40), (2800 + i, 0.55, 0.20), (3800 + i, 0.55, 0.20), (4800 + i, 0.50, 0.30))):
        out = f"{HERE}/voz/cand/fala{i}_{j}.mp3"
        if not os.path.exists(out): gen(falas[i]["fala"], seed, stab, style, out)
        f = feats(out); dist = float(np.sqrt((((f - ref)/scale)**2*np.array([3, 1, 0.5])).sum()))
        print(i, j, f.round(3), round(dist, 3))
        if best is None or dist < best[0]: best = (dist, j)
    os.replace(f"{HERE}/voz/cand/fala{i}_{best[1]}.mp3", f"{HERE}/voz/fala{i}.mp3")
    print("fala", i, "-> candidata", best[1])
