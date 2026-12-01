"""Trilha dos 7 sinais: 4 partes com composition_plan, cada trecho alinhado aos planos do filme (linha_do_tempo.json). ElevenLabs /v1/music. Só instrumental, nada de imitar obra existente."""
import json, os, sys, time, urllib.request, urllib.error
HERE = os.path.dirname(os.path.abspath(__file__))
G = ["epic cinematic orchestral film score", "ancient Galilee and Jerusalem", "oud", "duduk", "ney flute", "frame drums and darbuka",
     "big warm strings", "wordless choir pads", "emotional, memorable main theme", "high production value", "instrumental"]
NG = ["vocals", "lyrics", "singing words", "electronic", "EDM", "synth bass", "rock", "drum kit", "distorted guitar", "lo-fi"]
def sec(nome, ini, fim, pos, neg=()):
    return {"section_name": nome, "positive_local_styles": pos, "negative_local_styles": list(neg), "duration_ms": int(round((fim - ini)*1000)), "lines": []}
PARTES = {
 "trilha_a": [
  sec("Gancho", 0, 20.0, ["dark suspense", "a sharp orchestral stab on the first second", "low pulsing drum", "unanswered questions", "mysterious"]),
  sec("Título", 20.0, 27.3, ["first statement of the main theme on duduk", "wordless choir swell", "goosebumps"]),
  sec("Caná", 27.3, 47.1, ["warm festive village wedding", "hand drums and plucked oud", "light and joyful, then a hush"]),
  sec("Água em vinho", 47.1, 61.4, ["wonder", "shimmering harp and celesta", "smiling discovery"], ["drums"]),
  sec("O pai aflito", 61.4, 81.7, ["urgent anxious pulse", "low strings", "a father's fear"]),
  sec("O filho vive", 81.7, 90.0, ["relief", "warm strings resolve"], ["drums"]),
  sec("Betesda", 90.0, 106.3, ["lonely and still", "solo ney flute", "thirty eight years of waiting"], ["drums"]),
  sec("Levante-se", 106.3, 113.4, ["hopeful lift", "strings rise"]),
  sec("Os pães", 113.4, 140.4, ["abundance and joy", "full warm strings", "main theme bright", "a crowd celebrating", "then a faint shadow at the end"]),
 ],
 "trilha_b": [
  sec("O lago à noite", 140.4, 154.0, ["night storm on a lake", "rolling timpani", "wind-like strings", "awe and fear", "then calm"]),
  sec("Eles vão embora", 154.0, 186.0, ["disappointment", "slow descending strings", "sad duduk", "abandonment"], ["drums"]),
  sec("Pedro fica", 186.0, 194.8, ["small warm loyal motif", "soft"], ["drums"]),
  sec("O cego", 194.8, 224.1, ["curious, gentle", "plucked strings", "light breaking through"]),
  sec("Os líderes", 224.1, 251.5, ["oppressive tension", "low ostinato", "cold"]),
  sec("Jesus foi procurá-lo", 251.5, 264.3, ["tender emotional reveal", "solo cello", "main theme softly", "tears"], ["drums"]),
 ],
 "trilha_c": [
  sec("Betânia de luto", 264.3, 319.5, ["mourning", "slow sorrowful strings", "suspense of waiting"], ["drums"]),
  sec("Jesus chorou", 319.5, 334.9, ["very tender", "solo duduk over sustained strings", "grief and love"], ["drums"]),
  sec("Lázaro, venha para fora", 334.9, 343.8, ["building tension then a huge triumphant release", "choir pads", "brass"]),
  sec("O plano de matar", 343.8, 354.0, ["dark conspiracy", "low drums", "menace"]),
  sec("A hora chegou", 354.0, 363.4, ["ominous ticking", "the main theme in a minor key"]),
  sec("A cruz", 363.4, 372.7, ["profound grief", "lament", "strings and low choir"], ["drums"]),
  sec("Silêncio", 372.7, 384.2, ["almost silence", "a single faint sustained low note", "emptiness"], ["drums", "melody"]),
 ],
 "trilha_d": [
  sec("A promessa do templo", 384.2, 395.8, ["mysterious pulse", "anticipation building", "choir pads"]),
  sec("O oitavo sinal", 395.8, 417.2, ["dawn", "a huge emotional release", "full orchestra and wordless choir", "main theme at full power", "joy"]),
  sec("Tomé duvida", 417.2, 432.1, ["restless doubt", "muted low strings"]),
  sec("Meu Senhor e meu Deus", 432.1, 452.2, ["slow heartfelt build", "awe", "climax of the film", "tears of joy"]),
  sec("Reflexão", 452.2, 470.8, ["reflective and calm", "piano-like plucked harp", "soft strings"], ["drums"]),
  sec("Aplicação", 470.8, 491.8, ["warm hopeful", "gentle invitation", "modern intimacy"], ["drums"]),
  sec("Por que estes sinais", 491.8, 507.0, ["main theme one last time, majestic", "choir"]),
  sec("Final", 507.0, 528.3, ["peaceful", "ends softly on an open major chord"], ["drums"]),
 ],
}
if __name__ == "__main__":
  for nome, secoes in PARTES.items():
      out = f"{HERE}/{nome}.mp3"
      if os.path.exists(out): print("já existe", out); continue
      body = {"composition_plan": {"positive_global_styles": G, "negative_global_styles": NG, "sections": secoes}, "model_id": "music_v1"}
      for wait in (0, 20, 60, 120):
          time.sleep(wait)
          try:
              r = urllib.request.Request("https://api.elevenlabs.io/v1/music?output_format=mp3_44100_192", json.dumps(body).encode(),
                                         {"xi-api-key": "dummy", "Content-Type": "application/json"})
              open(out, "wb").write(urllib.request.urlopen(r, timeout=900).read()); print("ok", out, flush=True); break
          except urllib.error.HTTPError as e:
              print(nome, "HTTP", e.code, e.read()[:400], flush=True)
              if e.code not in (429, 500, 502, 503): break
