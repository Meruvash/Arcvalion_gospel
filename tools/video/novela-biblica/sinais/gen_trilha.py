"""Trilha dos 7 sinais: 4 partes com composition_plan, cada trecho alinhado aos planos do filme (linha_do_tempo.json). ElevenLabs /v1/music. Só instrumental, nada de imitar obra existente."""
import json, os, sys, time, urllib.request, urllib.error
HERE = os.path.dirname(os.path.abspath(__file__))
G = ["epic cinematic orchestral film score", "ancient Galilee and Jerusalem", "oud", "duduk", "ney flute", "frame drums and darbuka",
     "big warm strings", "wordless choir pads", "emotional, memorable main theme", "high production value", "instrumental"]
NG = ["vocals", "lyrics", "singing words", "electronic", "EDM", "synth bass", "rock", "drum kit", "distorted guitar", "lo-fi"]
def sec(nome, ini, fim, pos, neg=()):
    return {"section_name": nome, "positive_local_styles": pos, "negative_local_styles": list(neg), "duration_ms": int(round((fim - ini)*1000)), "lines": []}
PARTES = {   # versão 3: abertura em cena no túmulo de Lázaro (tempos da linha_do_tempo.json)
 "trilha_a": [
  sec("Abertura no túmulo", 0, 14.0, ["dark suspense", "low tense drone", "slow heartbeat drum", "building tension", "a huge orchestral stab at the very end"]),
  sec("Corte para o preto", 14.0, 18.2, ["near silence", "a single low sustained note fading"], ["drums", "melody"]),
  sec("Título", 18.2, 35.9, ["first statement of the main theme on duduk", "wordless choir swell", "goosebumps", "epic"]),
  sec("Caná", 35.9, 55.7, ["warm festive village wedding", "hand drums and plucked oud", "light and joyful, then a hush"]),
  sec("Água em vinho", 55.7, 70.0, ["wonder", "shimmering harp and celesta", "smiling discovery"], ["drums"]),
  sec("O pai aflito", 70.0, 90.3, ["urgent anxious pulse", "low strings", "a father's fear"]),
  sec("O filho vive", 90.3, 98.6, ["relief", "warm strings resolve"], ["drums"]),
  sec("Betesda", 98.6, 114.9, ["lonely and still", "solo ney flute", "thirty eight years of waiting"], ["drums"]),
  sec("Levante-se", 114.9, 122.0, ["hopeful lift", "strings rise"]),
  sec("Os pães", 122.0, 151.7, ["abundance and joy", "full warm strings", "main theme bright", "a crowd celebrating", "then a faint shadow at the end"]),
 ],
 "trilha_b": [
  sec("O lago à noite", 151.7, 165.3, ["night storm on a lake", "rolling timpani", "wind-like strings", "awe and fear", "then calm"]),
  sec("Eles vão embora", 165.3, 194.9, ["disappointment", "slow descending strings", "sad duduk", "abandonment"], ["drums"]),
  sec("Pedro fica", 194.9, 206.1, ["small warm loyal motif", "soft"], ["drums"]),
  sec("O cego", 206.1, 235.4, ["curious, gentle", "plucked strings", "light breaking through"]),
  sec("Os líderes", 235.4, 262.8, ["oppressive tension", "low ostinato", "cold"]),
  sec("Jesus foi procurá-lo", 262.8, 275.6, ["tender emotional reveal", "solo cello", "main theme softly", "tears"], ["drums"]),
 ],
 "trilha_c": [
  sec("Betânia de luto", 275.6, 333.5, ["mourning", "slow sorrowful strings", "suspense of waiting", "the tension of the opening returns"], ["drums"]),
  sec("Jesus chorou", 333.5, 348.9, ["very tender", "solo duduk over sustained strings", "grief and love"], ["drums"]),
  sec("Lázaro, venha para fora", 348.9, 357.7, ["building tension then a huge triumphant release", "choir pads", "brass"]),
  sec("O plano de matar", 357.7, 367.9, ["dark conspiracy", "low drums", "menace"]),
  sec("A hora chegou", 367.9, 377.4, ["ominous ticking", "the main theme in a minor key"]),
  sec("A cruz", 377.4, 386.6, ["profound grief", "lament", "strings and low choir"], ["drums"]),
  sec("Silêncio", 386.6, 398.1, ["almost silence", "a single faint sustained low note", "emptiness"], ["drums", "melody"]),
 ],
 "trilha_d": [
  sec("A promessa do templo", 398.1, 409.8, ["mysterious pulse", "anticipation building", "choir pads"]),
  sec("O oitavo sinal", 409.8, 431.1, ["dawn", "a huge emotional release", "full orchestra and wordless choir", "main theme at full power", "joy"]),
  sec("Tomé duvida", 431.1, 446.1, ["restless doubt", "muted low strings"]),
  sec("Meu Senhor e meu Deus", 446.1, 466.1, ["slow heartfelt build", "awe", "climax of the film", "tears of joy"]),
  sec("Reflexão", 466.1, 484.7, ["reflective and calm", "plucked harp", "soft strings"], ["drums"]),
  sec("Aplicação", 484.7, 505.8, ["warm hopeful", "gentle invitation", "intimate"], ["drums"]),
  sec("Por que estes sinais", 505.8, 521.0, ["main theme one last time, majestic", "choir"]),
  sec("Final", 521.0, 545.2, ["peaceful", "ends softly on an open major chord"], ["drums"]),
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
