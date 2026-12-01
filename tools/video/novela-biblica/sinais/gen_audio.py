"""Efeitos (/v1/sound-generation) do filme dos 7 sinais. Descreve só o som."""
import json, os, time, urllib.request, urllib.error
HERE = os.path.dirname(os.path.abspath(__file__))
os.makedirs(f"{HERE}/sfx", exist_ok=True)
def post(url, body, out):
    if os.path.exists(out): print("já existe", out); return True
    for wait in [0, 15, 30, 60, 120]:
        time.sleep(wait)
        r = urllib.request.Request(url, json.dumps(body).encode(), {"xi-api-key": "dummy", "Content-Type": "application/json"})
        try:
            d = urllib.request.urlopen(r, timeout=900).read()
            if d: open(out, "wb").write(d); print("ok", out, flush=True); return True
        except urllib.error.HTTPError as e:
            print(out, "HTTP", e.code, e.read()[:300], flush=True)
            if e.code not in (429, 500, 502, 503): return False
    return False
S = {
 "festa": ("village wedding party in ancient times, hand drums far, people talking and laughing softly, no words", 5.0),
 "agua": ("water poured from a clay jar into a big stone jar, gentle splashing", 3.0),
 "pedra": ("a very heavy round stone rolling slowly across rock, deep grinding rumble", 4.0),
 "trovao": ("distant deep rolling thunder, dark sky, no rain", 5.0),
}
for k, (txt, d) in S.items():
    post("https://api.elevenlabs.io/v1/sound-generation", {"text": txt, "duration_seconds": d, "prompt_influence": 0.5}, f"{HERE}/sfx/{k}.mp3")
