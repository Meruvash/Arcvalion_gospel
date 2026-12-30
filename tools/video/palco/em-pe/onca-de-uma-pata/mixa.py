"""python3 mixa.py -> mix_V.wav : voz na frente, trilha recuando, efeito no quadro certo"""
import json,subprocess,wave,numpy as np
S=48000; SQ=json.load(open("seq_V.json")); N=(SQ[-1][1]+SQ[-1][2])*2000; T={int(k):v for k,v in json.load(open("tempo.json")).items()}; F={int(k):v["w"] for k,v in json.load(open("falas_t.json")).items()}; INI={l:i/24 for l,i,_ in SQ}; DU={l:n/24 for l,_,n in SQ}
def ler(p,af=None): return np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",p,*(["-af",af] if af else []),"-f","f32le","-ac","1","-ar","48000","-"]),np.float32).copy()
def grava(p,x): w=wave.open(p,"wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(S); w.writeframes((np.clip(x,-1,1)*32767).astype("<i2").tobytes()); w.close()
def med(p): r=subprocess.run(["ffmpeg","-hide_banner","-i",p,"-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True).stderr.split("Summary")[-1]; g=lambda k:float(r.split(k)[1].split()[0]); return g("I:"),g("Peak:")
def lufs(x): grava("tmp/_m.wav",x); return med("tmp/_m.wav")[0]
db=lambda v:10**(v/20); w=lambda l,p,k=0,f=0:[x for x in F[l] if x[0].lower().strip(".,?!:")==p][k][2 if f else 1]; fs=lambda l:T[l]["fala_s"]
VZ,MU,FX=(np.zeros(N,np.float32) for _ in range(3)); t_=np.arange(N)/S
def soma(b,y,t): i=int(round(t*S)); y=y[max(0,-i):max(0,N-i)]; i=max(0,i); b[i:i+len(y)]+=y
for l in INI: soma(VZ,ler(f"voz/p{l}.wav",None),INI[l])
VZ*=db(-16-lufs(VZ)); d=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0","trilha.mp3"])); y=ler("trilha.mp3",f"atempo={d/(N/S):.4f}"); MU[:min(N,len(y))]=y[:N]; MU*=db(-21-lufs(MU))
SECO={4:-14.,8:-60.,12:-60.,13:-60.,19:-60.,20:-24.,23:-30.,24:-60.,25:-60.}      # trilha some nestas
gd=np.zeros(N,np.float32)
for l in INI:
    a,b=INI[l]-(.45 if l in SECO else .10),INI[l]+fs(l)+(.45 if l in SECO else .05); gd=np.minimum(gd,SECO.get(l,-9.)*np.clip(np.minimum((t_-a)/.12+1,(b-t_)/.2+1),0,1))
MU*=(10**(gd/20)).astype(np.float32); MU*=np.clip((N/S-t_)/.25,0,1).astype(np.float32)
# fala, segundo, efeito, inicio, dur, pico dB
E=[(1,-.02,"lambe",0,.45,-17),(1,.62,"whoosh",0,None,-28),(2,fs(2)-1.9,"grilo",0,1.6,-36),(2,fs(2)-.9,"sino",0,1.4,-30),(4,-.05,"rugido",0,1.6,-15),(4,w(4,"sogra",0,1)+.02,"nhac",0,.7,-9),(5,w(5,"minha"),"carimbao",0,.5,-24),(6,fs(6)-.05,"risada",0,.5,-20),
(7,0,"caminhao",0,1.0,-17),(7,w(7,"você")-.1,"corre",0,1.3,-19),(7,w(7,"e"),"motorche",.3,1.6,-28),(7,fs(7)-.10,"mugido",0,1.6,-15),(8,0,"grilo",0,2.0,-30),(8,w(8,"bezerro")+.12,"whoosh",0,None,-15),(9,w(9,"vinte")-.03,"pop",0,.4,-19),
(11,fs(11)-.10,"risada",0,1.5,-14),(12,.0,"risada",.2,1.4,-24),(12,fs(12)-.02,"grilo",0,.6,-28),(13,w(13,"iguais")-.12,"whoosh",0,None,-20),(13,w(13,"iguais")+.20,"carimbo2",0,.6,-13),(15,w(15,"sábado")-.03,"pop",0,.4,-18),(16,0,"caminhao",0,1.0,-19),(16,.2,"murmurio",0,1.6,-26),(16,w(16,"só"),"virada",0,None,-16),(17,fs(17)-.3,"mugido",0,1.2,-22),
(19,fs(19)+.30,"grilo",0,1.2,-20),(20,fs(20)-.05,"galope",0,.95,-11),(21,fs(21)-.05,"galope",.5,.95,-11),(22,fs(22)-.02,"galope",0,.95,-11),(22,fs(22)+.85,"mugido",0,1.1,-17),(22,fs(22)+1.95,"cospe",0,.3,-20),(22,fs(22)+2.65+.20,"carimbo2",0,.6,-8),(22,fs(22)+3.68,"virada",0,None,-14),
(23,0,"sino",0,.8,-24),(23,w(23,"ela"),"sino",0,2.2,-19),(23,fs(23)+.12,"passao",0,.8,-9),(23,fs(23)+1.30,"carimbao",0,.6,-15),(24,fs(24)+.05,"grilo",0,.4,-26),(25,fs(25)+.33,"virada",0,None,-13),(25,fs(25)+.55,"passao",0,.4,-12),(25,fs(25)+.97,"passao",0,.4,-12),(25,fs(25)+1.39,"passao",0,.4,-12),(25,fs(25)+1.80,"passao",0,.5,-12),(25,fs(25)+.5,"guincho",0,.9,-24)]
for l in(8,):
    for i in range(6): E.append((8,w(8,"no")-.10+.17*i,"botas",0,.16,-15-i))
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
