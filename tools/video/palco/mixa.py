"""python3 mixa.py L|V -> mix_L.wav / mix_V.wav : voz na frente, trilha recuando antes da fala, efeito no quadro certo"""
import sys,json,subprocess,wave,numpy as np
M=sys.argv[1]; S=48000; SQ=json.load(open(f"seq_{M}.json")); N=(SQ[-1][1]+SQ[-1][2])*2000; T={int(k):v for k,v in json.load(open("tempo.json")).items()}; F={int(k):v["w"] for k,v in json.load(open("falas_t.json")).items()}; INI={l:i/24 for l,i,_ in SQ}; DU={l:n/24 for l,_,n in SQ}
def ler(p): return np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",p,"-f","f32le","-ac","1","-ar","48000","-"]),np.float32).copy()
def grava(p,x): w=wave.open(p,"wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(S); w.writeframes((np.clip(x,-1,1)*32767).astype("<i2").tobytes()); w.close()
def med(p): r=subprocess.run(["ffmpeg","-hide_banner","-i",p,"-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True).stderr.split("Summary")[-1]; g=lambda k:float(r.split(k)[1].split()[0]); return g("I:"),g("Peak:")
def lufs(x): grava("tmp/_m.wav",x); return med("tmp/_m.wav")[0]
db=lambda v:10**(v/20); w=lambda l,p,k=0,f=0:[x for x in F[l] if x[0].lower().strip(".,?!:")==p][k][2 if f else 1]
VZ,MU,FX,AM=(np.zeros(N,np.float32) for _ in range(4)); t_=np.arange(N)/S
def soma(b,y,t): i=int(round(t*S)); y=y[max(0,-i):max(0,N-i)]; i=max(0,i); b[i:i+len(y)]+=y
for l in [x for x in INI if x!=43]: soma(VZ,ler(f"voz/p{l}.wav"),INI[l])
VZ*=db(-16-lufs(VZ)); y=ler("trilha.mp3")
if M=="V": y=np.concatenate([y[:int(34*S)],y[int(-(N/S-33.4)*S):]]) if N/S>34 else y; k=int(.6*S); a=int(33.4*S); 
if M=="L" and len(y)>N: a=int(N*.55); b=len(y)-(N-a); k=int(1.2*S); r=np.linspace(0,1,k); y=np.concatenate([y[:a],y[a:a+k]*(1-r)+y[b:b+k]*r,y[b+k:]])
MU[:min(N,len(y))]=y[:N]; MU*=db(-21-lufs(MU))
FUNDO={4:-24.,7:-60.,13:-20.,15:-24.,24:-26.,37:-60.,39:-60.}   # falas que o crivo reprovou dentro do vídeo: trilha mais baixa
gd=np.zeros(N,np.float32); L=[x for x in sorted(INI,key=INI.get) if x!=43]
for j,l in enumerate(L):
    a,b=INI[l]-(.25 if l in FUNDO else .10),INI[l]+T[l]["fala_s"]+(.3 if l in FUNDO else .05); curta=T[l]["fala_s"]<1.7 and T[l]["quem"]!="narrador"
    if curta and j+1<len(L) and T[L[j+1]]["fala_s"]<1.7 and INI[L[j+1]]-b<1.: b=INI[L[j+1]]            # diálogo seco: a trilha não fica subindo e descendo
    gd=np.minimum(gd,(-90. if curta else FUNDO.get(l,-9.))*np.clip(np.minimum((t_-a)/.10+1,(b-t_)/.18+1),0,1))
MU*=(10**(gd/20)).astype(np.float32); MU*=np.clip((N/S-t_)/.4,0,1).astype(np.float32)
E=[(1,0,"turba",0,None,-20),(1,w(1,"pausa")+.12,"congela",0,1.4,-13),(2,w(2,"adubo") if 2 in INI else 0,"pop",0,.4,-20),(2,w(2,"posto") if 2 in INI else 0,"pop",0,.4,-20),(2,w(2,"banco") if 2 in INI else 0,"pop",0,.4,-19),(3,0,"caminhao",0,1.6,-28),(4,w(4,"apertou")+.02,"clique",0,.4,-12),(4,w(4,"apertou")+.22,"congela",0,1.4,-13),
(5,T[5]["fala_s"]+.35,"galinha",0,1.3,-19),(5,T[5]["fala_s"]+1.75,"gole",0,1.3,-18),(6,w(6,"acabou"),"bateria",0,1.1,-15),(7,-.12,"descongela",0,.9,-15),(7,w(7,"juros"),"pop",0,.4,-20),(8,w(8,"três"),"mugido",0,1.5,-20),(8,w(8,"só"),"moedas",0,.9,-20),(8,w(8,"sem")-.1,"guincho",0,1.6,-24),(9,.1,"passos",0,1.5,-22),(12,w(12,"aceitou"),"carimbao",0,.6,-10),(13,w(13,"pararam"),"congela",0,1.4,-14),(13,w(13,"cento"),"trator",0,4.4,-28),(15,w(15,"dois"),"pop",0,.4,-21),(15,w(15,"papéis"),"pop",0,.4,-21),(15,w(15,"junta"),"pop",0,.4,-21),
(20,w(20,"não")-.3,"guincho",0,1.8,-17),(22,.1,"folha",0,.5,-26),(23,w(23,"voltou"),"passos",0,1.2,-22),(26,T[26]["fala_s"]+.05,"pop",0,.4,-17),(27,.5,"range",0,4.5,-19),(31,T[31]["fala_s"]+.15,"farol",0,.5,-15),(32,w(32,"plano"),"papel",0,.6,-20),(33,w(33,"sessenta"),"pop",0,.4,-20),(35,w(35,"aprovado"),"carimbao",0,.6,-10),(35,w(35,"trator")-.2,"trator",0,4.,-22),(38,0,"trator",.5,3.,-27),(40,w(40,"só"),"salto",0,1.6,-16),(41,.05,"cliques",0,1.2,-15),(42,T[42]["fala_s"]+.1,"clique",0,.4,-14),(43,0,"trator",0,4.8,-26),(43,4.4,"trator",.3,4.8,-26),(43,2.2,"galinha",0,1.3,-24)]
for l,t,n,a,b,p in E:
    if l not in INI: continue
    y=ler(f"fx/{n}.mp3"); b=b or len(y)/S; b=min(b,DU[l]-t+.35) if n in("trator","turba","range","caminhao") else b
    if n=="turba": b=w(1,"pausa")+.12
    y=y[int(a*S):int(b*S)]
    if len(y)<200: continue
    y*=db(p)/(abs(y).max()+1e-9); m=min(int(.06*S),len(y)//3); y[-m:]*=np.linspace(1,0,m); y[:96]*=np.linspace(0,1,96); soma(FX,y,INI[l]+t)
# efeito não cobre a primeira palavra das falas curtas
for l in L:
    if T[l]["fala_s"]<1.7 and T[l]["quem"]!="narrador": FX*=(1-.92*np.clip(np.minimum((t_-INI[l]+.05)/.05,(INI[l]+T[l]["fala_s"]-t_)/.08),0,1)).astype(np.float32)
for l,p in((4,'apertou'),(7,'com'),(7,'juros'),(15,'junta')):              # efeito fora da palavra que ele cobria
    if l in INI: a,b=INI[l]+w(l,p),INI[l]+w(l,p,0,1); FX*=(1-.9*np.clip(np.minimum((t_-a+.12)/.06,(b+.04-t_)/.06),0,1)).astype(np.float32)
y=ler("fx/passaros.mp3"); AM[:]=np.tile(y,N//len(y)+1)[:N]; AM*=db(-47)/np.sqrt((AM**2).mean())
for l in FUNDO:
    if l in INI: AM*=(1-.9*np.clip(np.minimum((t_-INI[l]+.2)/.1,(INI[l]+T[l]['fala_s']+.15-t_)/.1),0,1)).astype(np.float32)
X=VZ+MU+FX+AM; gg=-14.5-lufs(X*.5)-6.02
for _ in range(5):
    grava("tmp/_p.wav",X*.35); subprocess.run(["ffmpeg","-v","error","-y","-i","tmp/_p.wav","-af",f"volume={gg+9.119:.3f}dB:precision=float,aresample=192000,alimiter=limit={db(-1.9):.4f}:attack=3:release=60:level=0:latency=1,aresample=48000,apad=whole_len={N},atrim=end_sample={N},pan=stereo|c0=c0|c1=c0","-c:a","pcm_s16le",f"mix_{M}.wav"],check=True); I,P=med(f"mix_{M}.wav")
    if abs(I+14.5)<.1: break
    gg+=-14.5-I
print("mix",M,N/S,"s",I,"LUFS",P,"dBTP")
