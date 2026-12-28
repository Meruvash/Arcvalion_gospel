"""python3 mixa.py -> mix_V.wav : voz na frente, trilha recuando, efeito no quadro certo"""
import json,subprocess,wave,numpy as np
from planos import T as _T
S=48000; SQ=json.load(open("seq_V.json")); N=(SQ[-1][1]+SQ[-1][2])*2000; T={int(k):v for k,v in json.load(open("tempo.json")).items()}; F={int(k):v["w"] for k,v in json.load(open("falas_t.json")).items()}; INI={l:i/24 for l,i,_ in SQ}; DU={l:n/24 for l,_,n in SQ}
def ler(p,af=None): return np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",p,*(["-af",af] if af else []),"-f","f32le","-ac","1","-ar","48000","-"]),np.float32).copy()
def grava(p,x): w=wave.open(p,"wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(S); w.writeframes((np.clip(x,-1,1)*32767).astype("<i2").tobytes()); w.close()
def med(p): r=subprocess.run(["ffmpeg","-hide_banner","-i",p,"-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True).stderr.split("Summary")[-1]; g=lambda k:float(r.split(k)[1].split()[0]); return g("I:"),g("Peak:")
def lufs(x): grava("tmp/_m.wav",x); return med("tmp/_m.wav")[0]
db=lambda v:10**(v/20); w=lambda l,p,k=0,f=0:[x for x in F[l] if x[0].lower().strip(".,?!:")==p][k][2 if f else 1]; fs=lambda l:T[l]["fala_s"]
VZ,MU,FX=(np.zeros(N,np.float32) for _ in range(3)); t_=np.arange(N)/S
def soma(b,y,t): i=int(round(t*S)); y=y[max(0,-i):max(0,N-i)]; i=max(0,i); b[i:i+len(y)]+=y
for l in INI: soma(VZ,ler(f"voz/p{l}.wav","highpass=f=170,lowpass=f=6200,aecho=0.85:0.5:34:0.16" if l==23 else None),INI[l])
VZ*=db(-16-lufs(VZ)); d=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0","trilha.mp3"])); y=ler("trilha.mp3",f"atempo={d/(N/S):.4f}"); MU[:min(N,len(y))]=y[:N]; MU*=db(-21-lufs(MU))
SECO={23:-60.,25:-60.,28:-60.,20:-24.,1:-14.,6:-60.,17:-60.,18:-60.,22:-60.,29:-60.,32:-60.}      # trilha some nestas
gd=np.zeros(N,np.float32)
for l in INI:
    a,b=INI[l]-(.45 if l in SECO else .10),INI[l]+fs(l)+(.45 if l in SECO else .05); gd=np.minimum(gd,SECO.get(l,-9.)*np.clip(np.minimum((t_-a)/.12+1,(b-t_)/.2+1),0,1))
MU*=(10**(gd/20)).astype(np.float32); MU*=np.clip((N/S-t_)/.25,0,1).astype(np.float32)
# fala, segundo, efeito, inicio, dur, pico dB
E=[(1,0,"motorche",.3,1.4,-24),(1,w(1,"caseiro",0,1)+.02,"buzina",0,.5,-20),(2,w(2,"caseiro",0,1)+.10,"whoosh",0,None,-20),(2,w(2,"dono"),"pop",0,.4,-18),(3,w(3,"sexta-feira"),"pop",0,.4,-19),(3,w(3,"leilão")-.05,"carimbao",0,.6,-17),(4,w(4,"e")+.05,"portrange",0,1.6,-18),(4,fs(4)-.3,"caminhao",0,1.0,-24),
(5,w(5,"pagar")-.17,"toc",0,1.4,-15),(5,w(5,"não")-.05,"pop",0,.4,-20),(6,w(6,"fiado",0,1)+.03,"carimbao",0,.4,-20),(7,.1,"botas",0,2.1,-18),(8,fs(8)+.05,"virada",0,None,-16),(9,w(9,"sal")-.1,"sal",0,1.4,-15),(10,-.12,"cospe",0,.45,-12),(10,w(10,"metade"),"pop",0,.4,-19),(11,0,"corre",0,1.8,-17),
(15,fs(15)+.05,"carimbo2",0,.6,-8),(15,fs(15)+.22,"persiana",0,.6,-9),(16,.45,"gole",0,.9,-24),(17,fs(17)+.45,"grilo",0,.9,-24),(18,w(18,"aceito",0,1)+.10,"tecla",0,1.0,-30),(18,w(18,"áudio")-.35,"ding",0,None,-13),(18,fs(18)+.6,"whoosh",0,None,-20),
(19,0,"murmurio",.6,1.2,-26),(22,fs(22)+.15,"clique",0,.4,-13),(23,fs(23)+.02,"murmurio",0,1.2,-15),(25,fs(25)+.05,"virada",0,None,-12),(26,w(26,"falsa"),"carimbao",0,.6,-13),(26,fs(26)+.06,"carimbo2",0,.6,-9),(28,fs(28)+.12,"risada",0,1.5,-14),(29,fs(29)+.10,"guincho",0,1.2,-22),(29,fs(29)+.15,"caminhao",0,1.0,-24),
(30,0,"grilo",0,3.2,-28),(30,w(30,"pé")-.2,"passos",0,1.2,-20),(31,0,"grilo",1,2.6,-32),(32,fs(32)+.30,"pop",0,.4,-16),(32,fs(32)+1.2,"portrange",.2,.6,-17),(32,fs(32)+1.74,"carimbo2",0,.6,-9)]
for l,t,n,a,b,p in E:
    y=ler(f"fx/{n}.mp3"); b=b or len(y)/S; y=y[int(a*S):int((a+b)*S)].copy()
    if len(y)<200: continue
    y*=db(p)/(abs(y).max()+1e-9); m=min(int(.08*S),len(y)//3); y[-m:]*=np.linspace(1,0,m); y[:96]*=np.linspace(0,1,96); soma(FX,y,INI[l]+t)
# efeito baixa em cima das palavras (menos os que vivem no silencio)
for l in INI: FX*=(1-.55*np.clip(np.minimum((t_-INI[l])/.05,(INI[l]+fs(l)-t_)/.05),0,1)).astype(np.float32)
y=ler("fx/brisa.mp3","highpass=f=90"); m=S//2; r=np.linspace(0,1,m); y=np.concatenate([y[-m:]*(1-r)+y[:m]*r,y[m:-m]]); AM=np.tile(y,N//len(y)+1)[:N]; AM=AM*db(-45)/np.sqrt((AM**2).mean())   # ar leve: sem buraco mudo
X=VZ+MU+FX+AM.astype(np.float32); gg=-14.5-lufs(X*.5)-6.02
for _ in range(5):
    grava("tmp/_p.wav",X*.35); subprocess.run(["ffmpeg","-v","error","-y","-i","tmp/_p.wav","-af",f"volume={gg+9.119:.3f}dB:precision=float,aresample=192000,alimiter=limit={db(-1.9):.4f}:attack=3:release=60:level=0:latency=1,aresample=48000,apad=whole_len={N},atrim=end_sample={N},pan=stereo|c0=c0|c1=c0","-c:a","pcm_s16le","mix_V.wav"],check=True); I,P=med("mix_V.wav")
    if abs(I+14.5)<.1: break
    gg+=-14.5-I
print("mix",N/S,"s",I,"LUFS",P,"dBTP")
