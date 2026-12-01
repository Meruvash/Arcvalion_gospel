"""Trilha nova (pedido do editor, 01/12/2026: "uma trilha muito boa"): 4 partes com composition_plan, cada trecho
alinhado aos planos do filme (linha_do_tempo.json). ElevenLabs /v1/music. Só instrumental, nada de imitar obra existente."""
import json, os, sys, time, urllib.request, urllib.error
HERE = os.path.dirname(os.path.abspath(__file__))
G = ["epic cinematic orchestral film score", "ancient Middle East", "oud", "duduk", "ney flute", "frame drums and darbuka",
     "big warm strings", "wordless choir pads", "emotional, memorable main theme", "high production value", "instrumental"]
NG = ["vocals", "lyrics", "singing words", "electronic", "EDM", "synth bass", "rock", "drum kit", "distorted guitar", "lo-fi"]
def sec(nome, ini, fim, pos, neg=()):
    return {"section_name": nome, "positive_local_styles": pos, "negative_local_styles": list(neg), "duration_ms": int(round((fim - ini)*1000)), "lines": []}
PARTES = {
 "trilha_a": [
  sec("Abertura em suspense", 0, 17.1, ["dawn suspense", "ticking frame drum", "low string ostinato", "a sharp orchestral stab near the end", "mysterious"]),
  sec("O governador", 17.1, 33.0, ["slow emotional swell", "wordless choir enters", "first statement of the main theme on duduk", "goosebumps"]),
  sec("A família de pastores", 33.0, 60.5, ["warm pastoral oud melody", "gentle strings", "nostalgic, innocent"], ["dark"]),
  sec("Sonhos e inveja", 60.5, 81.6, ["mystical shimmering harp and celesta", "then a growing shadow", "minor key"]),
  sec("A conspiração", 81.6, 99.7, ["menacing low ostinato", "pounding frame drums", "tension rising"]),
  sec("O poço e a caravana", 99.7, 117.3, ["hollow empty drone", "sparse", "then a slow caravan rhythm with camel bells"]),
  sec("O luto do pai", 117.3, 137.7, ["mournful duduk solo over sustained strings", "grief", "fading out"], ["drums"]),
 ],
 "trilha_b": [
  sec("Egito", 137.7, 153.9, ["elegant exotic Egyptian color", "harp", "light hand percussion", "the young man rises"]),
  sec("A acusação", 153.9, 162.1, ["sudden danger", "tremolo strings", "dissonant hit at the end"]),
  sec("A cadeia", 162.1, 209.1, ["dark and lonely", "slow solo ney flute", "a fragile hopeful motif", "long waiting"], ["drums"]),
  sec("O sonho do rei", 209.1, 228.1, ["mysterious pulse", "building anticipation", "choir pads"]),
  sec("Diante do rei", 228.1, 258.3, ["noble rising theme", "crescendo", "full strings and brass", "majestic royal fanfare at the end"]),
  sec("Governador e o filho", 258.3, 286.5, ["triumphant main theme", "then tender and warm, a lullaby feeling", "bittersweet"]),
 ],
 "trilha_c": [
  sec("Os irmãos diante dele", 286.5, 313.6, ["secret tension", "heartbeat-like low drum", "restrained main theme fragments"]),
  sec("A culpa", 313.6, 342.4, ["sorrowful strings", "remorse", "slow"], ["drums"]),
  sec("Benjamim", 342.4, 362.9, ["tender, fragile", "solo oud and soft strings", "longing"]),
  sec("O banquete", 362.9, 377.3, ["light playful feast", "hand drums and plucked strings", "a little humor"]),
  sec("O copo outra vez", 377.3, 395.9, ["reprise of the opening suspense", "ticking frame drum", "dread"]),
 ],
 "trilha_d": [
  sec("Judá", 395.9, 431.6, ["slow heartfelt build", "solo cello then strings join", "intensely emotional"], ["drums"]),
  sec("Eu sou José", 431.6, 451.4, ["a breath of silence for two seconds", "then a huge emotional release", "full orchestra and choir pads", "main theme at full power", "tears of joy"]),
  sec("Os abraços e o pai", 451.4, 481.5, ["joyful warm reunion", "soaring strings", "hopeful"]),
  sec("O medo e o perdão", 481.5, 500.8, ["quiet uncertainty", "then gentle forgiveness", "warm resolution"]),
  sec("Final", 500.8, 522.4, ["peaceful sunset", "main theme on duduk one last time", "ends softly on an open major chord"], ["drums"]),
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
