"""Vozes de "Os 7 sinais de Jesus contados por quem recebeu" (cerca de 9 min): um falante por fala. eleven_multilingual_v2.
Uso: python3 gerar_vozes.py todas|ids [semente_base]"""
import json, os, sys, time, urllib.request, urllib.error
HERE = os.path.dirname(os.path.abspath(__file__))
VOZES = {  # voice_id, stability, style (as mesmas vozes dos outros episódios sempre que o papel se repete)
    "narrador":   ("plASsyS7JE6GCAvx9uIc", 0.45, 0.25),  # Marcio, o narrador de sempre
    "jesus":      ("4r3G9XKliGgVZLKMgjik", 0.60, 0.10),  # Lair, escolhida pelo editor (a mesma em todos os episódios)
    "pedro":      ("hwnuNyWkl9DjdTFykrN6", 0.38, 0.40),  # Adriano, o Pedro de "Duas fogueiras"
    "maria":      ("Eyspt3SYhZzXd1Jd3J8O", 0.45, 0.30),  # Bia
    "marta":      ("UZ8QqWVrz7tMdxiglcLh", 0.42, 0.40),  # Livia
    "oficial":    ("Qrdut83w0Cr152Yb4Xn3", 0.40, 0.40),  # Paulo: firme, brasileiro
    "empregado":  ("7u8qsX4HQsSHJ0f8xsQZ", 0.45, 0.35),  # João Pedro
    "paralitico": ("YNOujSUmHtgN6anjqXPf", 0.45, 0.35),  # Victor Power: cansado, mais velho
    "andre":      ("Hmn4B9B77pf6ttydteJ8", 0.40, 0.35),  # Kaique
    "discipulo":  ("ycxdm1PRMs962FxyyuJ0", 0.40, 0.35),  # Otto
    "cego":       ("dX7gRq1dIvLTgUaWpEFn", 0.45, 0.35),  # Rafael Valente: jovem, quente
    "fariseu":    ("IlrWo5tGgTuxNTHyGhWD", 0.38, 0.45),  # Vagner de Souza: cortante
    "tome":       ("y3X5crcIDtFawPx7bcNq", 0.45, 0.35),  # Eliel: grave
}
falas = json.load(open(f"{HERE}/falas.json", encoding="utf-8"))
ids = {f["id"] for f in falas} if sys.argv[1] == "todas" else {int(x) for x in sys.argv[1].split(",")}
base = int(sys.argv[2]) if len(sys.argv) > 2 else 100
os.makedirs(f"{HERE}/voz", exist_ok=True)
for f in falas:
    if f["id"] not in ids: continue
    out = f"{HERE}/voz/fala{f['id']}.mp3"
    if os.path.exists(out) and sys.argv[1] == "todas": continue
    vid, stab, style = VOZES[f["quem"]]
    if f.get("estavel"): stab, style = 0.85, 0.0                     # fala que a voz insistia em encurtar ("pra")
    body = json.dumps({"text": f.get("tts", f["fala"]), "model_id": "eleven_multilingual_v2", "seed": base*f["id"],
                       "voice_settings": {"stability": stab, "similarity_boost": 0.85, "style": style}}).encode()
    for wait in (0, 10, 30, 60):
        time.sleep(wait)
        try:
            r = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{vid}?output_format=mp3_44100_128", body,
                                       {"xi-api-key": "dummy", "Content-Type": "application/json"})
            open(out, "wb").write(urllib.request.urlopen(r, timeout=240).read()); print("fala", f["id"], f["quem"], "ok", flush=True); break
        except urllib.error.HTTPError as e:
            print("fala", f["id"], "HTTP", e.code, e.read()[:200], flush=True)
            if e.code not in (429, 500, 502, 503): break
