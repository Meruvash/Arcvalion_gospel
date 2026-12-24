import json,urllib.request,urllib.error,os,time,subprocess
from concurrent.futures import ThreadPoolExecutor
V={"narrador":("plASsyS7JE6GCAvx9uIc","eleven_multilingual_v2",dict(stability=.42,similarity_boost=.85,style=.3)),"produtor":("zoe2cQFqDDW4DteHDEWI","eleven_v3",dict(stability=.5)),"gerente":("zhza6dIY7yb1xz5MKTvQ","eleven_v3",dict(stability=.5))}
TAG={2:"[desperate, pleading] ",3:"[smug, cheerful] ",4:"[skeptical] ",5:"[smug, casual] ",8:"[puzzled] ",9:"[squeaky, trying not to move] ",11:"[too enthusiastic, nervous] ",13:"[nervous, quick] ",16:"[triumphant] ",18:"[indignant, shouting] ",20:"[worried, small voice] ",24:"[screaming for help] ",25:"[calm, amused, playful] "}
def g(a):
    f,k=a; o=f"voz/f{f['id']}_{k}.mp3"
    if os.path.exists(o): return
    v,m,s=V[f["quem"]]
    for z in range(7):
        try: r=urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{v}?output_format=mp3_44100_128",json.dumps(dict(text=TAG.get(f["id"],"")+f["texto"],model_id=m,seed=11+k*37,voice_settings=s)).encode(),{"xi-api-key":"dummy","Content-Type":"application/json"}); open(o,"wb").write(urllib.request.urlopen(r,timeout=60).read()); return
        except urllib.error.HTTPError as e:
            if e.code!=429: print(f["id"],e.code,e.read()[:150]); return
            time.sleep(2+2*z)
F=json.load(open("falas.json"))
with ThreadPoolExecutor(2) as e: list(e.map(g,[(f,k) for f in F if f["quem"]!="editor" for k in range(1 if f["quem"]=="narrador" else 2)]))
for f in sorted(os.listdir("voz")):
    if f[0]=="f" and f.endswith("mp3"): print(f,subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0","voz/"+f]).decode().strip(),end=" | ")
