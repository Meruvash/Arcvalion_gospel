import json,urllib.request,urllib.error,os,time,sys
from concurrent.futures import ThreadPoolExecutor
F={f["id"]:f for f in json.load(open("../espantalho/falas.json"))}
VZ={"narrador":"plASsyS7JE6GCAvx9uIc","produtor":"zoe2cQFqDDW4DteHDEWI","gerente":"zhza6dIY7yb1xz5MKTvQ","editor":"jEMMnqfzSCpo1eh8s9YJ"}
TAG={2:"[desperate, pleading] ",3:"[smug, cheerful] ",4:"[skeptical] ",5:"[smug, casual] ",8:"[puzzled] ",9:"[nervous] ",11:"[too enthusiastic, nervous] ",13:"[nervous, quick] ",16:"[triumphant] ",18:"[indignant, shouting] ",20:"[worried] ",24:"[screaming for help] ",25:"[calm, amused, playful] "}
CTX="Hoje eu vou te contar uma história que aconteceu no interior do Brasil, lá na roça, em Rondônia. "
def corpo(l,k):
    f=F[l]; t=f["texto"].replace("STJ","S.T.J."); q=f["quem"]
    if q=="editor": return dict(text=t,model_id="eleven_multilingual_v2",previous_text=CTX,seed=300+k*17,voice_settings=[dict(stability=.65,similarity_boost=.7,style=0,use_speaker_boost=True),dict(stability=.8,similarity_boost=.6,style=0,use_speaker_boost=False),dict(stability=.8,similarity_boost=.7,style=0,use_speaker_boost=True)][k%3])
    if q=="narrador" and k%2: return dict(text=t,model_id="eleven_multilingual_v2",previous_text=CTX,seed=300+k*17,voice_settings=dict(stability=.5,similarity_boost=.85,style=.2))
    return dict(text=(TAG.get(l,"") if k%3<2 else "")+t,model_id="eleven_v3",language_code="pt",seed=300+k*17,voice_settings=dict(stability=.5))
def g(a):
    l,k=a; o=f"cand/{l}_{k}.mp3"
    if os.path.exists(o) and os.path.getsize(o)>2500: return
    for z in range(8):
        try: d=urllib.request.urlopen(urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VZ[F[l]['quem']]}?output_format=mp3_44100_128",json.dumps(corpo(l,k)).encode(),{"xi-api-key":"dummy","Content-Type":"application/json"}),timeout=60).read(); open(o+".t","wb").write(d); os.replace(o+".t",o); return
        except urllib.error.HTTPError as e:
            if e.code!=429: print(l,k,e.code,e.read()[:160],flush=True); return
            time.sleep(2+2*z)
if __name__=="__main__":
    A,B=map(int,sys.argv[1:3]); L=[int(x) for x in sys.argv[3].split(",")] if len(sys.argv)>3 else list(F)
    with ThreadPoolExecutor(3) as ex: list(ex.map(g,[(l,k) for l in L for k in range(A,B)]))
