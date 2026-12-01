"""Trilha (/v1/music, 3 partes) e efeitos (/v1/sound-generation) do filme do José. Descreve só o som; nada de imitar música existente."""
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
BASE = ("Original cinematic instrumental underscore for an animated Bible drama set in ancient Canaan and Egypt. "
        "Middle Eastern color: oud-like lute, ney flute, frame drum, low strings, soft choir pads without words. "
        "Instrumental only, no vocals, no lyrics. Mixed as a bed under narration: sparse, restrained, no busy solos. "
        "Do not imitate any existing song or film score. ")
M = {
 "trilha1": (BASE + "About 125 seconds. Opens in suspense at dawn: low drone, ticking frame drum, a single tense string note "
             "(a stolen silver cup is found). Around 35 seconds a soft reveal swell, then a warm nostalgic pastoral theme for a family "
             "of shepherds, turning darker and menacing from 60 seconds (brothers plot against their brother), a hollow empty hush around "
             "90 seconds, and ends in grief, slow and mournful.", 125000),
 "trilha2": (BASE + "About 112 seconds. Starts quiet and exotic in an Egyptian house, a little seductive and dangerous around 20 seconds, "
             "a sudden drop into a dark prison at 27 seconds, lonely and hopeful at once, a long waiting pause around 60 seconds, then "
             "a mysterious dream motif, building steadily into a majestic, triumphant royal fanfare from about 80 seconds to the end.", 112000),
 "trilha3": (BASE + "About 230 seconds. Begins with tension and secrecy (a ruler tests his brothers), pulsing low drums, moments of "
             "restrained sorrow; a light playful moment around 85 seconds (a feast); suspense returns around 90 seconds; from 90 to 130 "
             "seconds a heartfelt confession builds slowly with strings; at about 140 seconds everything stops for a breath, then a huge "
             "emotional release with full strings and warm choir pad (a long lost brother reveals himself), tears and joy; from 190 seconds "
             "a gentle, peaceful resolution, warm sunset, ending softly on an open major chord.", 230000),
}
for k, (txt, ms) in M.items():
    post("https://api.elevenlabs.io/v1/music?output_format=mp3_44100_128", {"prompt": txt, "music_length_ms": ms, "model_id": "music_v1"}, f"{HERE}/{k}.mp3")
S = {
 "prata": ("a few small silver bars and coins clinking together, bright metallic, close", 1.5),
 "susto": ("short sharp breath intake of a startled young man, gasp, no words", 1.0),
 "sting": ("soft single deep plucked string and gentle low chime accent, warm, short reveal sting, no melody", 2.5),
 "vento": ("warm wind across open hills, sheep bleating far away, calm", 4.0),
 "eco": ("hollow echo inside a deep dry stone well, a little dust falling, distant wind above", 4.0),
 "camelos": ("a camel caravan passing in the desert, soft bells and camel grunts, far", 5.0),
 "passos": ("quick sandal footsteps running away on a stone floor", 2.0),
 "porta": ("heavy wooden prison door slamming shut with an iron bolt, echo", 2.0),
 "passos_rapidos": ("several guards running fast down a stone corridor", 2.5),
 "fogo": ("small campfire crackling at night, crickets", 6.0),
 "riso": ("a few men laughing softly and warmly together, short, no words", 2.0),
}
for k, (txt, d) in S.items():
    post("https://api.elevenlabs.io/v1/sound-generation", {"text": txt, "duration_seconds": d, "prompt_influence": 0.5}, f"{HERE}/sfx/{k}.mp3")
