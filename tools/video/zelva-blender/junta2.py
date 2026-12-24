import subprocess,json,os
from voz2 import L
D=lambda p:float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p]))
G=[.2,.16,.18,.16,.14,.16,.18,.18,.16,.12,.18,.2]; t=0;ini=[];inp=[];f=[]
for i,(q,_) in enumerate(L,1):
    s=f"v2/voz/{'fala' if q=='e' else ''}{i}.mp3"; o=f"v2/voz/p{i}.wav"; af="silenceremove=start_periods=1:start_threshold=-48dB:stop_periods=-1:stop_duration=0.24:stop_threshold=-45dB"+(",atempo=1.08" if q=="n" else "")+",loudnorm=I=-17:TP=-3"; subprocess.run(["ffmpeg","-v","error","-y","-i",s,"-af",af,"-ar","48000","-ac","1",o],check=True)
    t+=G[i-1]; ini.append(round(t,3)); inp+=["-i",o]; f.append(f"[{i-1}]adelay={int(t*1000)}[a{i}]"); t+=D(o)
T=t+1.3; subprocess.run(["ffmpeg","-v","error","-y",*inp,"-filter_complex",";".join(f)+";"+"".join(f"[a{i}]" for i in range(1,13))+f"amix=12:normalize=0,apad=whole_dur={T}[z]","-map","[z]","v2/voz.wav"],check=True); subprocess.run(["ffmpeg","-v","error","-y","-i","v2/voz.wav","v2/voz.mp3"],check=True)
j=json.loads(subprocess.check_output(["curl","-s","-H","xi-api-key: dummy","-F","model_id=scribe_v1","-F","language_code=por","-F","file=@v2/voz.mp3","https://api.elevenlabs.io/v1/speech-to-text"])); w=[[x["text"],round(x["start"],2),round(x["end"],2)] for x in j["words"] if x["type"]=="word"]
o=[]
for x in w:
    if o and x[0].lower().startswith("fé") and o[-1][0].lower().strip('"') in("má","boa"): o[-1]=[o[-1][0]+"-"+x[0],o[-1][1],x[2]]
    else: o.append(x)
tx=[(p,i) for i,(q,l) in enumerate(L,1) for p in l.split()]; print(len(o),len(tx),"dur",round(T,2)); json.dump(dict(w=o,ini=ini,T=T,tx=tx),open("v2/tempos.json","w"),ensure_ascii=False)
k=0
if len(o)==len(tx):
    for i in range(1,13): print(i,ini[i-1]," ".join(f"{a}@{b[1]}" for (a,n),b in zip(tx,o) if n==i))
else: print(" ".join(x[0] for x in o))
