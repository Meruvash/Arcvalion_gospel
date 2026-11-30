"""Trilha (/v1/music) e efeitos (/v1/sound-generation) de "Ela foi buscar água e voltou sem o pote". Descreve só o som."""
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
music = ("Original cinematic instrumental underscore for a short animated drama set at a desert well at noon, about 88 seconds. "
         "Opens with dry warm stillness: a soft sustained drone, a gentle fingerpicked oud-like lute and a breathy reed flute, "
         "light frame drum ticking like heat. Curious and a little guarded in the first third, a moment of suspended quiet "
         "around 30 seconds, then slowly opening and warming, strings rising with wonder around 50 seconds, a short hush, then "
         "a lively, joyful running rhythm with hand drums and claps from about 62 seconds, ending bright and peaceful on an "
         "open major chord. Middle Eastern countryside color, restrained and tasteful. Instrumental only, no vocals, no choir, "
         "no humming. Mixed as a bed under dialogue: sparse, quiet, no busy solos. Do not imitate any existing song.")
post("https://api.elevenlabs.io/v1/music?output_format=mp3_44100_128", {"prompt": music, "music_length_ms": 90000, "model_id": "music_v1"}, f"{HERE}/trilha.mp3")
S = {
 "whoosh": ("short soft cartoon whoosh, swish of a fast camera whip pan, clean, no music", 1.0),
 "eco": ("a small pebble dropped into a very deep stone well, a long silent fall, then a tiny distant plop in water with a hollow echo", 3.5),
 "meiodia": ("hot desert noon ambience, dry soft wind, distant cicadas, very sparse, calm, no music", 10.0),
 "passos": ("sandal footsteps on dry dirt approaching, then stopping", 2.0),
 "pote": ("a clay water jar set down on a stone ledge, dull ceramic knock", 1.0),
 "susto": ("short sharp breath intake of a startled woman, gasp, no words", 1.0),
 "pao": ("a round loaf of bread dropping onto dusty ground, soft thud", 1.0),
 "corrida": ("a woman running fast on a dirt path in sandals, quick footsteps fading away", 2.5),
 "cidade": ("small ancient village square, doors creaking open, people murmuring and calling, indistinct, no clear words", 6.0),
 "sting": ("soft single deep plucked string and gentle low chime accent, warm, short reveal sting, no melody", 2.0),
 "vento": ("warm gust of wind across an open field, soft, short", 2.0),
}
for k, (txt, d) in S.items():
    post("https://api.elevenlabs.io/v1/sound-generation", {"text": txt, "duration_seconds": d, "prompt_influence": 0.5}, f"{HERE}/sfx/{k}.mp3")
