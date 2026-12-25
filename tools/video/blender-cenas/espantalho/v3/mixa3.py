"""mixagem do surdo (AG9): voz na frente, trilha recuando sob a voz, efeitos no tempo do quadro. python3 mixa.py -> mix3.wav"""
from hein_ag9 import *
S=48000; Q=1627; N=Q*2000; TT=json.load(open("v3/tempo.json")); F=json.load(open("v3/falas_t.json"))
INI={int(l):v["ini"]/24 for l,v in TT.items()}
def lufs(x,extra=""):
    grava("tmp/_m.wav",np.clip(x,-1,1)); r=subprocess.run("ffmpeg -hide_banner -i tmp/_m.wav -af ebur128=peak=true -f null - 2>&1",shell=True,capture_output=True,text=True).stdout.split("Summary")[-1]
    g=lambda k:float(r.split(k)[1].split()[0]); return g("I:"),g("Peak:")
db=lambda v:10**(v/20)
VZ=np.zeros(N,np.float32); MU=np.zeros(N,np.float32); FX=np.zeros(N,np.float32); AM=np.zeros(N,np.float32)
def soma(bus,y,t):
    i=int(round(t*S)); y=y[:max(0,N-i)]; bus[i:i+len(y)]+=y
for l in INI: soma(VZ,ler(f"v3/vz/p{l}.wav"),INI[l]+.02)
VZ*=db(-16-lufs(VZ)[0])
# trilha: base e recuo de 4 dB sob a voz
y=ler("trilha.mp3"); FIMT=len(y)-int(np.argmax(np.abs(y[::-1])>.01)); y=y[:N].copy(); MU[:len(y)]=y; MU*=db(-20.5-lufs(MU)[0])
e=np.repeat(np.array([np.sqrt((VZ[i:i+480]**2).mean()) for i in range(0,N,480)]),480)[:N]>db(-38)
k=int(.12*S); c=np.convolve(e.astype(np.float32)[::480],np.ones(41)/41,"same"); g=np.interp(np.arange(N)/480,np.arange(len(c)),np.clip(c*2.2,0,1)); t_=np.arange(N)/S; gd_=np.zeros(N,np.float32)
for l,v in TT.items():                       # a trilha já está baixa ANTES da 1ª sílaba e só volta depois da última
    a,b=v["ini"]/24-.10,v["ini"]/24+v["fala_s"]+.05; ex=-90. if l in("3","24") else -15. if l=="8" else -10.; gd_=np.minimum(gd_,ex*np.clip(np.minimum((t_-a)/.10+1,(b-t_)/.12+1),0,1))
MU*=(10**(gd_/20)).astype(np.float32)
t_=np.arange(N)/S; s13=INI[13]+1.15; q=np.clip(np.minimum((t_-s13)/.10,(INI[15]-t_)/.05),0,1); MU*=(1-q).astype(np.float32)      # silêncio na piada do regador
MU*=np.clip((N/S-t_)/.5,0,1).astype(np.float32)
# efeitos: (fala, segundo na fala, arquivo, de, até, pico em dBFS, velocidade)
E=[(5, 0.95, 'poeira', 0, 0.7, -20, 1), (6, 1.324, 'moedas', 0, 1.0, -20, 1), (6, 4.047, 'carimbao', 0, 0.6, -9, 1), (6, 5.306, 'folha', 0, 0.6, -17, 1), (7, 0.08, 'pontape', 0, 2.0, -22, 1), (7, 2.115, 'janela', 0, 0.9, -14, 1), (7, 2.446, 'lanterna', 0, 0.7, -18, 1), (13, 1.45, 'lata', 0, 0.8, -19, 1), (13, 2.1, 'agua', 0, 1.35, -10, 1), (15, 0.0, 'pinga', 0, 1.2, -22, 1), (16, 0.9, 'pinga', 0, 1.2, -24, 1), (17, 1.44, 'virada', 0, 0.25, -24, 1.1), (21, 1.145, 'folha', 0, 0.5, -31, 1), (22, 0.764, 'carimbao', 0, 0.6, -10, 1), (24, 0.0, 'trovao', 0, .55, -24, 1), (24, 1.62, 'trovao', 0, 2.2, -15, 0.9), (25, 1.856, 'trovao', 0, 1.0, -18, 0.85)]
for l,t,n,a,b,p,v in E:
    y=ler(f"fx/{n}.mp3")[int(a*S):int(b*S)]; y=np.interp(np.arange(0,len(y)-1,v),np.arange(len(y)),y).astype(np.float32)
    if n=='giro2': y=np.tanh(4*y/abs(y).max()).astype(np.float32)   # adensa o rangido da cadeira
    y*=db(p)/abs(y).max(); m=min(int(.06*S),len(y)//3); y[-m:]*=np.linspace(1,0,m); y[:96]*=np.linspace(0,1,96); soma(FX,y,INI[l]+t)
def cama(arq,v,L):
    y=ler(f"fx/{arq}.mp3"); m=int(.3*S); y=y[:len(y)-len(y)%2]; r=np.linspace(0,1,m); z=y[:-m].copy(); z[:m]=z[:m]*r+y[-m:]*(1-r); b=np.tile(z,int(N/len(z))+2)[:N]; b*=db(v)/np.sqrt((b**2).mean()); t=np.arange(N)/S; w=sum(np.clip(np.minimum((t-a)/.15,(c-t)/.15),0,1) for a,c in L); return (b*w).astype(np.float32)
G=lambda l,x=0:INI[l]+x
AM=cama("brisa",-46,[(0,G(6)),(G(8),G(13,1.2)),(G(13,1.2),G(22)),(G(23),G(24))])+cama("brisa",-38,[(G(13,1.2),G(13,2.1))])+cama("grilos",-42,[(G(7),G(8))])+cama("temporal",-50,[(G(24,.1),G(24,1.65))])+cama("temporal",-38,[(G(24,1.65),N/S+1)])
q3=1-np.clip(np.minimum((t_-INI[3]+.10)/.08,(INI[3]+1.70-t_)/.08),0,1); AM*=q3.astype(np.float32); FX*=q3.astype(np.float32)   # fala 3: o "Que" abre a frase e some sob qualquer ruído
M=VZ+MU+FX+AM
# ganho + limitador com sobreamostragem até -14,5 LUFS e pico verdadeiro <= -1,5
gd=-14.5-lufs(M*.5)[0]-6.02
for _ in range(5):
    grava("tmp/_p.wav",M*.35); subprocess.run(["ffmpeg","-v","error","-y","-i","tmp/_p.wav","-af",f"volume={gd+9.119:.3f}dB:precision=float,aresample=192000,alimiter=limit={db(-1.9):.4f}:attack=3:release=60:level=0:latency=1,aresample=48000,apad=whole_len={N},atrim=end_sample={N},pan=stereo|c0=c0|c1=c0","-c:a","pcm_s16le","mix3.wav"],check=True)
    r=subprocess.run("ffmpeg -hide_banner -i mix3.wav -af ebur128=peak=true -f null - 2>&1",shell=True,capture_output=True,text=True).stdout.split("Summary")[-1]; I=float(r.split("I:")[1].split()[0]); P=float(r.split("Peak:")[1].split()[0])
    if abs(I+14.5)<.1: break
    gd+=-14.5-I
print("mix",I,"LUFS pico",P,"dBTP ganho",round(gd,2)); 
fala=np.zeros(N,bool)
for l in INI:
    for _,a,z in F[str(l)]["w"]: fala[int((INI[l]+a)*S):int((INI[l]+z)*S)]=1
R=lambda x,m:round(20*np.log10(np.sqrt((x[m]**2).mean())+1e-9),1)
print("na fala: voz",R(VZ,fala),"trilha",R(MU,fala),"efeitos",R(FX,fala)," | fora da fala: trilha",R(MU,~fala)); print("LUFS voz",lufs(VZ)[0],"trilha",lufs(MU)[0])
for l in INI:
    for p_,a,z in F[str(l)]["w"]:
        m=slice(int((INI[l]+a)*S),int((INI[l]+z)*S)); d=R(VZ,m)-R(FX+MU+AM,m)
        if d<6: print("  palavra apertada:",l,p_,round(d,1),"dB acima do resto")
grava("tmp/voz.wav",VZ); grava("tmp/fx.wav",FX)
