"""Tratamento (silenceremove de pausas > 0,3 s; atempo) e conferência com scribe_v1, palavra por palavra.
Uso: python3 processar_vozes.py [ids]"""
import json, os, re, subprocess, sys, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__))
TEMPO = {"narrador": 1.08, "jesus": 1.0, "pedro": 1.04, "empregada": 1.04, "homem": 1.04, "outro": 1.04}
falas = json.load(open(f"{HERE}/falas.json", encoding="utf-8"))
ids = {int(x) for x in sys.argv[1].split(",")} if len(sys.argv) > 1 else {f["id"] for f in falas}
os.makedirs(f"{HERE}/voz/proc", exist_ok=True); os.makedirs(f"{HERE}/voz/stt", exist_ok=True)
def norm(s):
    s = unicodedata.normalize("NFKD", s.lower()); s = "".join(c for c in s if not unicodedata.combining(c))
    return re.findall(r"[a-z0-9]+", s)
ruins = []
for f in falas:
    if f["id"] not in ids: continue
    i = f["id"]; src = f"{HERE}/voz/fala{i}.mp3"; out = f"{HERE}/voz/proc/fala{i}.wav"
    af = ("silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,"
          "silenceremove=stop_periods=-1:stop_duration=0.3:stop_threshold=-45dB,"
          f"atempo={TEMPO[f['quem']]},"
          "loudnorm=I=-20:TP=-3:LRA=7")   # mesmo volume em todas as falas (consistência entre vozes)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af", af, "-ar", "44100", "-ac", "1", out], check=True)
    j = subprocess.run(["curl", "-s", "-H", "xi-api-key: dummy", "-F", "model_id=scribe_v1", "-F", "language_code=por",
                        "-F", f"file=@{out}", "https://api.elevenlabs.io/v1/speech-to-text"], capture_output=True, text=True).stdout
    json.dump(json.loads(j), open(f"{HERE}/voz/stt/fala{i}.json", "w"), ensure_ascii=False)
    got = norm(json.loads(j).get("text", "")); want = norm(f["fala"])
    ok = got == want
    print(i, f["quem"], "OK" if ok else "DIFERENTE", "|", json.loads(j).get("text"))
    if not ok: ruins.append(i)
print("refazer:", ",".join(map(str, ruins)) if ruins else "nada")
