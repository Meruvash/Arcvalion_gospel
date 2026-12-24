import json,urllib.request,subprocess,re,unicodedata,sys
from concurrent.futures import ThreadPoolExecutor
from v4 import d
P={"narrador":("plASsyS7JE6GCAvx9uIc","eleven_multilingual_v2",{"stability":.45,"similarity_boost":.85,"style":.25},""),"vizinho":("ZAYPVq9zNssSHWCf6pko","eleven_v3",None,"[shouting from afar, annoyed] "),"morador":("362PVGN0qz9gh4Hb4qdA","eleven_v3",None,"[old countryside man, calm, curious] "),"filho":("7u8qsX4HQsSHJ0f8xsQZ","eleven_v3",None,"[happy, warm, calling out] ")}
N=lambda s:re.sub(r"[^a-z ]","",unicodedata.normalize("NFD",s.lower().replace("-"," ")).encode("ascii","ignore").decode()).split()
def g(x):
    import os,time
    if os.path.exists(f'vz/{x["id"]}.mp3') and x['id']!=1: return x['id'],'ja'
    i,q,t=x["id"],x["quem"],x["texto"]; v,m,s,tag=P[q]
    for sd in (100*i,100*i+7,100*i+19,100*i+31):
        b={"text":tag+t,"model_id":m,"seed":sd}
        if s: b["voice_settings"]=s
        else: b["language_code"]="pt"
        r=urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{v}?output_format=mp3_44100_128",json.dumps(b).encode(),{"xi-api-key":"dummy","Content-Type":"application/json"}); f=f"vz/c{i}_{sd}.mp3"
        for k in range(6):
            try: open(f,"wb").write(urllib.request.urlopen(r,timeout=60).read()); break
            except Exception: time.sleep(3+2*k)
        j=json.loads(subprocess.check_output(["curl","-s","-H","xi-api-key: dummy","-F","model_id=scribe_v1","-F","language_code=por","-F",f"file=@{f}","https://api.elevenlabs.io/v1/speech-to-text"])).get("text","")
        if N(j)==N(t): break
    subprocess.run(["cp",f,f"vz/{i}.mp3"]); return i,q,N(j)==N(t),j
with ThreadPoolExecutor(3) as ex:
    for r in ex.map(g,[x for x in d if x["quem"]!="editor"]): print(r,flush=True)
