"""Trilha (/v1/music) e efeitos (/v1/sound-generation) de "Duas fogueiras". Descreve só o som."""
import json, os, time, urllib.request, urllib.error
HERE = os.path.dirname(os.path.abspath(__file__))
os.makedirs(f"{HERE}/sfx", exist_ok=True)
def post(url, body, out):
    if os.path.exists(out): print("já existe", out); return True
    for wait in [0, 15, 30, 60, 120]:
        time.sleep(wait)
        r = urllib.request.Request(url, json.dumps(body).encode(), {"xi-api-key": "dummy", "Content-Type": "application/json"})
        try:
            d = urllib.request.urlopen(r, timeout=600).read()
            if d: open(out, "wb").write(d); print("ok", out); return True
        except urllib.error.HTTPError as e:
            print(out, "HTTP", e.code, e.read()[:300])
            if e.code not in (429, 500, 502, 503): return False
    return False
music = ("Original cinematic instrumental underscore for a short animated drama, about 78 seconds. First half at night: "
         "low tense pulse, sparse plucked oud-like strings, dark low cello drone, soft hand drum heartbeat, rising tension "
         "in three small steps, then a sudden stop into near silence around 30 seconds. A sad, aching solo cello phrase "
         "follows for about 10 seconds. Then dawn: gentle shimmering strings and fingerpicked nylon guitar, light lapping "
         "water feeling, warm and hopeful, growing tender and luminous, ending on a calm, open major chord. Middle Eastern "
         "countryside color, restrained. Instrumental only, no vocals, no choir, no humming. Mixed as a bed under dialogue: "
         "sparse, quiet, no busy solos. Do not imitate any existing song.")
post("https://api.elevenlabs.io/v1/music?output_format=mp3_44100_128", {"prompt": music, "music_length_ms": 80000, "model_id": "music_v1"}, f"{HERE}/trilha.mp3")
S = {
 "whoosh": ("short soft cartoon whoosh, swish of a fast camera whip pan, clean, no music", 1.0),
 "brasa": ("close crackle and sharp pop of glowing charcoal embers in a small fire, a few distinct snaps, dry, no music", 2.5),
 "galo": ("a single rooster crowing loudly once at dawn, outdoors, clear, slight courtyard echo, no other sounds", 3.0),
 "multidao": ("small group of people murmuring quietly around a night fire in a stone courtyard, indistinct, no clear words", 8.0),
 "noite": ("calm night ambience, soft crickets, distant wind, a fire crackling faintly, no music", 10.0),
 "susto": ("short sharp breath intake of a startled man, gasp, no words", 1.0),
 "passo": ("one firm heavy step of a sandal on stone, close", 1.0),
 "splash": ("a man jumping into a calm lake from a boat, big water splash, then water settling", 2.5),
 "lago": ("calm lake at dawn, gentle small waves lapping on a pebble shore, distant birds, light breeze", 10.0),
 "sting": ("soft single deep plucked string and gentle low chime accent, warm, short reveal sting, no melody", 2.0),
 "risco": ("quick marker pen strike-through scribble on paper, one fast stroke", 0.8),
 "porta": ("old heavy wooden door creaking open and closing with a dull thud, in a stone courtyard", 2.0),
}
for k, (txt, d) in S.items():
    post("https://api.elevenlabs.io/v1/sound-generation", {"text": txt, "duration_seconds": d, "prompt_influence": 0.5}, f"{HERE}/sfx/{k}.mp3")
