"""gravar_ate_passar.py: grava cada fala, julga (crivo_pronuncia) e grava de novo até passar nos três juízes.
Uso: python gravar_ate_passar.py falas.json vozes.json SAIDA [rodadas=4]
vozes.json = {"narrador":"voice_id", ..., "editor":"voice_id"}. Entrega SAIDA/p{id}.wav e SAIDA/estado.json. Retoma de onde parou."""
from crivo_pronuncia import *
import wave,time,urllib.request,urllib.error
from concurrent.futures import ThreadPoolExecutor
CTX="Hoje eu vou te contar uma história que aconteceu no interior do Brasil, lá na roça. "; S=48000
def grava(f,voz,k,o):
    if os.path.exists(o) and os.path.getsize(o)>2500: return o
    t=re.sub(r"\bseca\b","sêca",f["texto"]); s=1000+k*7       # acento só para tirar dúvida; nunca escrever a palavra torta
    if f["quem"]=="editor": b=dict(text=t,model_id="eleven_multilingual_v2",previous_text=CTX,seed=s,voice_settings=dict(stability=[.65,.72,.8][k%3],similarity_boost=[.7,.6][k%2],style=0,use_speaker_boost=bool(k%2)))
    else: b=[dict(text=(f.get("tom","")+" "+t).strip(),model_id="eleven_v3",language_code="pt",seed=s,voice_settings=dict(stability=.5)),
             dict(text=t,model_id="eleven_turbo_v2_5",language_code="pt",previous_text=CTX,seed=s,voice_settings=dict(stability=.5,similarity_boost=.9,style=.25)),
             dict(text=t,model_id="eleven_multilingual_v2",previous_text=CTX,seed=s,voice_settings=dict(stability=.5,similarity_boost=.85,style=.2))][k%3]
    for z in range(8):
        try: d=urllib.request.urlopen(urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{voz}?output_format=mp3_44100_128",json.dumps(b).encode(),{"xi-api-key":"dummy","Content-Type":"application/json"}),timeout=60).read(); open(o,"wb").write(d); return o
        except urllib.error.HTTPError as e:
            if e.code!=429: print(f["id"],k,e.code,e.read()[:150]); return None
            time.sleep(2+2*z)
def prepara(p,o):                                           # corta com folga (nunca o fim da palavra) e nivela
    y=np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",p,"-f","f32le","-ac","1","-ar","48000","-"]),np.float32).copy(); h=240
    e=np.array([np.sqrt((y[max(0,i-480):i+480]**2).mean()) for i in range(0,len(y),h)]); a=np.where(20*np.log10(e/e.max()+1e-9)>-46)[0]; z=y[max(0,a[0]*h-1440):min(len(y),a[-1]*h+5760)].copy()
    z[:480]*=np.linspace(0,1,480); z[-4800:]*=np.linspace(1,0,4800)**.7; m=np.abs(z)>.02*abs(z).max(); z*=.1413/np.sqrt((z[m]**2).mean()); z=z if abs(z).max()<.85 else np.tanh(z/.8)*.8
    w=wave.open(o,"wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(S); w.writeframes((np.clip(z,-1,1)*32767).astype("<i2").tobytes()); w.close()
if __name__=="__main__":
    F,VZ,D=json.load(open(sys.argv[1])),json.load(open(sys.argv[2])),sys.argv[3]; R=int(sys.argv[4]) if len(sys.argv)>4 else 4; os.makedirs(D+"/tent",exist_ok=True); E=D+"/estado.json"; ST=json.load(open(E)) if os.path.exists(E) else {}
    for f in F:
        i=str(f["id"]); 
        if ST.get(i,{}).get("passou"): continue
        ST[i]=dict(passou=False)
        for r in range(R):
            with ThreadPoolExecutor(3) as ex: P=[p for p in ex.map(lambda k:grava(f,VZ[f["quem"]],k,f"{D}/tent/{i}_{k}.mp3"),range(r*6,r*6+6)) if p]
            N=[]
            for p in P: o=p[:-4]+".wav"; prepara(p,o); s,e=ouvido(o,f["texto"]); N.append((s+(9 if e else 0),o))
            for s,o in sorted(N):
                if s>=9: break
                ok,d=julga(o,f["texto"])
                if ok: os.replace(o,f"{D}/p{i}.wav"); ST[i]=dict(passou=True,rodada=r+1,**d); break
            if ST[i]["passou"]: break
        json.dump(ST,open(E,"w"),ensure_ascii=False,indent=1); print(i,"PASSOU" if ST[i]["passou"] else "NÃO PASSOU: mudar o texto ou a voz",f["texto"],flush=True)
