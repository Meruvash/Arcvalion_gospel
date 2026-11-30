import json, time, urllib.request, urllib.error, sys
def post(url, body, out):
    for i, wait in enumerate([0, 15, 30, 60, 120]):
        time.sleep(wait)
        r = urllib.request.Request(url, json.dumps(body).encode(), {"xi-api-key": "dummy", "Content-Type": "application/json"})
        try:
            d = urllib.request.urlopen(r, timeout=600).read()
            if d: open(out, "wb").write(d); print("ok", out); return True
        except urllib.error.HTTPError as e:
            print(out, "HTTP", e.code, e.read()[:300]); 
            if e.code not in (429, 500, 502, 503): return False
    return False
music = ("Original intimate instrumental underscore for a short animated parable, 76 BPM, D minor turning to D major. "
         "Fingerpicked nylon acoustic guitar, warm solo cello and soft string pad, light hand frame drum only in the second half, "
         "a gentle oud-like plucked ornament now and then for a Middle Eastern countryside color. Starts tender and a little "
         "melancholic, grows warmer in the middle, and the last 12 seconds become a joyful, dancing celebration with claps and "
         "tambourine, then resolve on a bright major chord. Instrumental only, no vocals, no choir, no humming. Mixed as a "
         "voice-over bed: sparse and quiet under narration, no busy solos. Do not imitate any existing song.")
post("https://api.elevenlabs.io/v1/music?output_format=mp3_44100_128", {"prompt": music, "music_length_ms": 62000, "model_id": "music_v1"}, "trilha.mp3")
S = {
 "whoosh": "short soft cartoon whoosh, swish of a camera whip pan, clean, no music",
 "coins": "small leather purse full of coins dropped into an open hand, coins jingle, close, dry",
 "pig": "two short friendly pig grunts and oinks in a muddy farm pen, light, no music",
 "sting": "soft single plucked string and gentle chime accent, warm, short reveal sting, no melody",
 "gasp": "elderly man small surprised breath intake, short gasp, no words",
 "birds": "distant countryside birds chirping, light breeze, calm morning ambience",
}
for k, txt in S.items():
    post("https://api.elevenlabs.io/v1/sound-generation", {"text": txt, "duration_seconds": 2.0 if k not in ("birds",) else 12.0, "prompt_influence": 0.5}, f"sfx/{k}.mp3")
