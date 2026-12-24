import json,urllib.request,urllib.error,os,time,subprocess,sys
import numpy as np, wave
from concurrent.futures import ThreadPoolExecutor
O="tmp/hein/"
def ler(p): return np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",p,"-f","f32le","-ac","1","-ar","48000","-"]),np.float32).copy()
def grava(p,x):
    w=wave.open(p,"wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(48000); w.writeframes((np.clip(x,-1,1)*32767).astype("<i2").tobytes()); w.close()
def rms(y,h=240,n=960): return np.array([np.sqrt((y[max(0,i-n//2):i+n//2]**2).mean()) for i in range(0,len(y),h)])
def saldo(): return json.loads(subprocess.check_output(["curl","-s","-H","xi-api-key: dummy","https://api.elevenlabs.io/v1/user/subscription"]))["character_count"]
def scribe(p):
    for k in range(6):
        d=json.loads(subprocess.check_output(["curl","-s","-H","xi-api-key: dummy","-F","model_id=scribe_v1","-F","language_code=por","-F",f"file=@{p}","https://api.elevenlabs.io/v1/speech-to-text"]))
        if "text" in d: return d
        time.sleep(3+3*k)
    return {"text":"ERRO "+str(d)[:200]}
def tts(n,b):
    o=O+n+".mp3"
    if os.path.exists(o): return
    for k in range(6):
        try:
            r=urllib.request.Request("https://api.elevenlabs.io/v1/text-to-speech/zoe2cQFqDDW4DteHDEWI?output_format=mp3_44100_128",json.dumps(b).encode(),{"xi-api-key":"dummy","Content-Type":"application/json"}); open(o,"wb").write(urllib.request.urlopen(r,timeout=60).read()); return
        except urllib.error.HTTPError as e:
            if e.code!=429: print(n,e.code,e.read()[:200]); return
            time.sleep(3+3*k)
def corta(n,src):
    y=ler(src); h=240
    e=rms(y); db=20*np.log10(e/e.max()+1e-9)
    a=np.where(db>-42)[0]; i=max(0,a[0]*h-int(.03*48000)); j=min(len(y),a[-1]*h+int(.06*48000)); z=y[i:j].copy()
    f=int(.008*48000); z[:f]*=np.linspace(0,1,f); f=int(.04*48000); z[-f:]*=np.linspace(1,0,f)
    # volume: RMS da parte falada = -16,9 dB como as vizinhas, pico <= -4
    r=np.sqrt((z**2).mean()); g=10**(-16.9/20)/r; g=min(g,10**(-4/20)/abs(z).max()); z*=g
    grava(O+n+".wav",z); return len(z)/48000
def ctx(n):
    a=ler("vz/p14.wav"); b=ler("vz/p16.wav"); h=ler(O+n+".wav")
    x=np.zeros((61+26+134)*2000,np.float32)
    for y,q in((a,0),(h,61),(b,87)):
        s=int((q/24+.02)*48000); y=y[:len(x)-s]; x[s:s+len(y)]+=y
    grava(O+"ctx_"+n+".wav",x); return scribe(O+"ctx_"+n+".wav")
if __name__=="__main__":
    print("saldo",saldo()); J={}
    P="Mas quem te contou? O velho é surdo!"
    for k,(t,st) in enumerate([("Hein?",.35),("Hein?",.5),("Heein?",.4),("Heein?!",.6),("Hein?!",.3)]): J[f"m{k}"]=dict(text=t,model_id="eleven_multilingual_v2",previous_text=P+" O velho, de mão na orelha, respondeu bem alto:",seed=101+k,voice_settings=dict(stability=st,similarity_boost=.8))
    for k,t in enumerate(["[confused, hard of hearing, loud] Hein?","[innocent, playful old man] Heein?","[shouting, can't hear] HEIN?","[puzzled] Heeein?!","[loud, cupping his ear] Hein?","[playful] Hein? Hein?"]): J[f"v{k}"]=dict(text=t,model_id="eleven_v3",seed=201+k,voice_settings=dict(stability=.5))
    with ThreadPoolExecutor(2) as ex: list(ex.map(lambda i:tts(*i),J.items()))
    print("saldo",saldo())
    S={n:O+n+".mp3" for n in J if os.path.exists(O+n+".mp3")}; S.update({f"old_{q}":f"../som8/{q}.mp3" for q in["h1","h2","i1","i2","i3","i4","i5","i6"]})
    def av(i):
        n,s=i; d=corta(n,s); return n,d,scribe(O+n+".wav")["text"], (ctx(n)["text"][:75] if .4<d<1.15 else "-")
    with ThreadPoolExecutor(2) as ex:
        for r in ex.map(av,S.items()): print(r[0],round(r[1],2),"|",r[2],"|",r[3],flush=True)
    print("saldo",saldo())
