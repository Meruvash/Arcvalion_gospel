"""Vozes de "O irmão que eles venderam" (José do Egito, 8 min): um falante por fala. eleven_multilingual_v2.
Uso: python3 gerar_vozes.py todas|ids [semente_base]"""
import json, os, sys, time, urllib.request, urllib.error
HERE = os.path.dirname(os.path.abspath(__file__))
VOZES = {  # voice_id, stability, style
    "narrador":      ("plASsyS7JE6GCAvx9uIc", 0.45, 0.25),  # Marcio, o narrador de sempre
    "jose":          ("dX7gRq1dIvLTgUaWpEFn", 0.50, 0.30),  # Rafael Valente: jovem, quente
    "juda":          ("y3X5crcIDtFawPx7bcNq", 0.45, 0.30),  # Eliel: grave, rouco
    "ruben":         ("Hmn4B9B77pf6ttydteJ8", 0.40, 0.35),  # Kaique: suave, aflito
    "irmao1":        ("ycxdm1PRMs962FxyyuJ0", 0.40, 0.40),  # Otto: agressivo
    "irmao2":        ("tS45q0QcrDHqHoaWdCDR", 0.40, 0.40),  # Lax: sarcástico
    "jaco":          ("YNOujSUmHtgN6anjqXPf", 0.45, 0.35),  # Victor Power: sábio, dramático
    "mulher":        ("Eyspt3SYhZzXd1Jd3J8O", 0.40, 0.40),  # Bia: direta
    "copeiro":       ("7u8qsX4HQsSHJ0f8xsQZ", 0.45, 0.30),  # João Pedro: tímido, sem graça
    "administrador": ("Qrdut83w0Cr152Yb4Xn3", 0.50, 0.25),  # Paulo: firme, brasileiro (o Cassio soava português de Portugal, editor 01/12)
    "rei":           ("7i7dgyCkKt4c16dLtwT3", 0.50, 0.25),  # David: grave, ressonante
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
    body = json.dumps({"text": f["fala"], "model_id": "eleven_multilingual_v2", "seed": base*f["id"],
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
