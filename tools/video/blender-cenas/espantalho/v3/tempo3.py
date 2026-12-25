"""tempos novos: cada quadro novo aponta para o instante equivalente da cena antiga (casando palavra com palavra)"""
import json,subprocess,wave,numpy as np,math,os
from concurrent.futures import ThreadPoolExecutor
P="../pron/"; ST=json.load(open(P+"estado.json")); T=json.load(open("tempo.json")); FT=json.load(open("falas_t.json")); S=48000
def le(p): w=wave.open(p); return np.frombuffer(w.readframes(w.getnframes()),"<i2").astype(np.float32)/32768
MESMA={"5","9","11","13","15","16","18","20"}; N={"1":98,"2":121,"3":45,"4":33,"6":160,"7":74,"8":59,"10":25,"12":16,"17":75,"19":144,"21":84,"22":58,"23":139,"24":54,"25":72}
def stt(l):
    o=f"v3/t{l}.json"
    if not os.path.exists(o): json.dump(json.loads(subprocess.check_output(["curl","-s","-H","xi-api-key: dummy","-F","model_id=scribe_v1","-F","language_code=por","-F",f"file=@{P}ok/p{l}.wav","https://api.elevenlabs.io/v1/speech-to-text"])),open(o,"w"))
    return [w for w in json.load(open(o))["words"] if w["type"]=="word"]
with ThreadPoolExecutor(2) as ex: list(ex.map(stt,[l for l in T if l not in MESMA]))
T2={};F2={};M={}; q=0
for l in T:
    y=le(P+f"ok/p{l}.wav"); n0=T[l]["n"]
    if l in MESMA:                      # mesma gravação: alinha pela onda e mantém os quadros
        z=le(f"vz/p{l}.wav"); a=np.abs(y[::48]); b=np.abs(z[::48]); L=len(a)+len(b); c=np.fft.irfft(np.fft.rfft(b,L*2)*np.conj(np.fft.rfft(a,L*2))); k=int(c.argmax()); k=k-L*2 if k>L else k; of=k/1000
        n=n0; w=FT[l]["w"]; M[l]=list(range(n))
        y=np.concatenate([np.zeros(int(of*S),np.float32),y]) if of>=0 else y[int(-of*S):]
        print(l,"mesma gravação, desloca",round(of,3),"s; dura",round(len(y)/S,2),"de",round(n/24,2))
    else:
        W=stt(l); ps=T[l]["texto"].split(); n=N[l]; du=len(y)/S
        if len(W)!=len(ps): print("CONFERIR",l,[x["text"] for x in W],ps); W=None
        w=[[p,round(x["start"],2),round(x["end"],2)] for p,x in zip(ps,W)] if W else [[p,round(u*du/T[l]["fala_s"],2),round(v*du/T[l]["fala_s"],2)] for p,u,v in FT[l]["w"]]
        X=[0]; Y=[0]
        for (p,a,b),(p0,a0,b0) in zip(w,FT[l]["w"]):
            for u,v in((a,a0),(b,b0)):
                if u>X[-1]+.03 and v>Y[-1]+.01: X.append(u); Y.append(v)
        X.append(max(X[-1]+.05,(n-1)/24)); Y.append((n0-1)/24); m=np.interp(np.arange(n)/24,X,Y)*24; m=np.convolve(np.pad(m,3,mode="edge"),np.ones(5)/5,"same")[3:-3]; m[0]=0; m[-1]=n0-1; M[l]=[round(float(v),3) for v in np.maximum.accumulate(np.clip(m,0,n0-1))]
        if du>n/24: print("SOBRA",l,du,n/24)
    ww=wave.open(f"v3/vz/p{l}.wav","wb"); ww.setnchannels(1); ww.setsampwidth(2); ww.setframerate(S); ww.writeframes((np.clip(y,-1,1)*32767).astype("<i2").tobytes()); ww.close()
    T2[l]=dict(quem=T[l]["quem"],texto=T[l]["texto"],ini=q,n=n,fala_s=round(len(y)/S,3)); F2[l]=dict(dur=round(len(y)/S,3),w=w); q+=n
json.dump(T2,open("v3/tempo.json","w"),ensure_ascii=False,indent=0); json.dump(F2,open("v3/falas_t.json","w"),ensure_ascii=False); json.dump(M,open("v3/mapa.json","w")); print("total",q,round(q/24,2),"s; refazer",sum(T2[l]["n"] for l in T if l not in MESMA))
def r(l): subprocess.run(["../rhu/Rhubarb-Lip-Sync-1.14.0-Linux/rhubarb","-q","-r","phonetic","-f","json","--extendedShapes","GHX","-o",f"v3/lip/{l}.json",f"v3/vz/p{l}.wav"],check=True)
with ThreadPoolExecutor(4) as ex: list(ex.map(r,[l for l in T if T[l]["quem"]!="narrador"]))
