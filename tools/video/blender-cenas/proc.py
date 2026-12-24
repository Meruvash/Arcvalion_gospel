import subprocess,json
from v4 import d
from concurrent.futures import ThreadPoolExecutor
def D(p): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p]))
def f(x):
    i=x["id"]; e=x["quem"]=="editor"; s=f"voz/fala{i}.mp3" if e else f"vz/{i}.mp3"; o=f"vz/p{i}.wav"
    af="silenceremove=start_periods=1:start_threshold=-48dB:stop_periods=-1:stop_duration=0.24:stop_threshold=-45dB"+(",atempo=1.08" if x["quem"]=="narrador" else ",atempo=1.04" if e else "")+",loudnorm=I=-17:TP=-3"
    subprocess.run(["ffmpeg","-v","error","-y","-i",s,"-af",af,"-ar","48000","-ac","1",o],check=True); j=json.loads(subprocess.check_output(["curl","-s","-H","xi-api-key: dummy","-F","model_id=scribe_v1","-F","language_code=por","-F",f"file=@{o}","https://api.elevenlabs.io/v1/speech-to-text"]))
    return i,round(D(o),3),[[w["text"],round(w["start"],2),round(w["end"],2)] for w in j["words"] if w["type"]=="word"]
with ThreadPoolExecutor(5) as ex: R=list(ex.map(f,d))
J={str(i):dict(dur=a,w=w) for i,a,w in R}; json.dump(J,open("falas_t.json","w"),ensure_ascii=False)
for x in d: q=J[str(x["id"])]; print(x["id"],q["dur"],len(q["w"]),len(x["texto"].split())," ".join(f"{a}@{b}" for a,b,c in q["w"]))
G=.17; L=[x["id"] for x in d]; C=[x["id"] for x in d if not x.get("so_instagram")]
for n,v in(("longa",L),("curta",C)): print(n,len(v),round(sum(J[str(i)]["dur"]+G for i in v)+1,1))
