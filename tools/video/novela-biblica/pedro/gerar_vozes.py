"""Vozes de "Duas fogueiras": um falante por fala (sistema da novela). eleven_multilingual_v2.
Uso: python3 gerar_vozes.py 1,2,3 [semente_base]   (ou 'todas')"""
import json, os, sys, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__))
VOZES = {  # voice_id e ajustes
    "narrador":  ("plASsyS7JE6GCAvx9uIc", 0.45, 0.25),   # Marcio, o mesmo do filho pródigo
    "jesus":     ("4r3G9XKliGgVZLKMgjik", 0.60, 0.10),   # Lair, escolhida pelo editor em 30/11/2026
    "pedro":     ("hwnuNyWkl9DjdTFykrN6", 0.38, 0.40),   # Adriano: grave e rústico, pescador
    "empregada": ("rthJ5Dw4ng8Orz8mYafh", 0.38, 0.45),   # Luana: jovem e afiada
    "homem":     ("F7823wtD50WK1gnmgBk5", 0.40, 0.40),   # Matheus Moretti: firme, guarda
    "outro":     ("IlrWo5tGgTuxNTHyGhWD", 0.38, 0.45),   # Vagner de Souza: cortante, insinuante
}
falas = json.load(open(f"{HERE}/falas.json", encoding="utf-8"))
ids = {f["id"] for f in falas} if sys.argv[1] == "todas" else {int(x) for x in sys.argv[1].split(",")}
base = int(sys.argv[2]) if len(sys.argv) > 2 else 100
os.makedirs(f"{HERE}/voz", exist_ok=True)
for f in falas:
    if f["id"] not in ids: continue
    vid, stab, style = VOZES[f["quem"]]
    body = json.dumps({"text": f["fala"], "model_id": "eleven_multilingual_v2", "seed": base*f["id"],
                       "voice_settings": {"stability": stab, "similarity_boost": 0.85, "style": style}}).encode()
    r = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{vid}?output_format=mp3_44100_128", body,
                               {"xi-api-key": "dummy", "Content-Type": "application/json"})
    dados = urllib.request.urlopen(r, timeout=240).read()
    open(f"{HERE}/voz/fala{f['id']}.mp3", "wb").write(dados); print("fala", f["id"], f["quem"], "ok")
