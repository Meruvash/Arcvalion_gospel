"""mixagem do surdo (AG9): voz na frente, trilha recuando sob a voz, efeitos no tempo do quadro. python3 mixa.py -> mix.wav"""
from hein_ag9 import *
S=48000; Q=1431; N=Q*2000; TT=json.load(open("tempo.json")); F=json.load(open("falas_t.json"))
INI={int(l):v["ini"]/24 for l,v in TT.items()}
def lufs(x,extra=""):
    grava("tmp/_m.wav",np.clip(x,-1,1)); r=subprocess.run("ffmpeg -hide_banner -i tmp/_m.wav -af ebur128=peak=true -f null - 2>&1",shell=True,capture_output=True,text=True).stdout.split("Summary")[-1]
    g=lambda k:float(r.split(k)[1].split()[0]); return g("I:"),g("Peak:")
db=lambda v:10**(v/20)
VZ=np.zeros(N,np.float32); MU=np.zeros(N,np.float32); FX=np.zeros(N,np.float32); AM=np.zeros(N,np.float32)
def soma(bus,y,t):
    i=int(round(t*S)); y=y[:max(0,N-i)]; bus[i:i+len(y)]+=y
for l in INI: soma(VZ,ler(f"vz/p{l}.wav"),INI[l]+.02)
VZ*=db(-16-lufs(VZ)[0])
# trilha: base e recuo de 4 dB sob a voz
y=ler("trilha.mp3")[:N]; MU[:len(y)]=y; MU*=db(-23.5-lufs(MU)[0])
e=np.repeat(np.array([np.sqrt((VZ[i:i+480]**2).mean()) for i in range(0,N,480)]),480)[:N]>db(-38)
k=int(.12*S); c=np.convolve(e.astype(np.float32)[::480],np.ones(25)/25,"same"); g=np.interp(np.arange(N)/480,np.arange(len(c)),np.clip(c*2.2,0,1)); MU*=db(-4.*1)**g
MU[int(45.31*S):int(46.90*S)]=0
# efeitos: (fala, segundo na fala, arquivo, de, até, pico em dBFS, velocidade)
E=[(1,.90,"pop",0,.12,-24,1.),(2,1.0,"caneta",.05,.90,-20,1),(2,4.44,"placa",0,.5,-11,1),(3,.44,"rasga",0,.62,-15,1),(3,2.35,"motor",0,1.7,-21,1),
 (5,1.77,"carimbo",0,.3,-15,1),*[(5,2.46+.085*i,"pop",0,.09,-20,1+.09*i) for i in range(6)],(5,3.1,"motor",.75,1.6,-25,1),(5,4.72,"pop",0,.12,-20,.8),
 (8,.06,"freio",0,1.75,-15,1),(8,2.58,"virada",0,.25,-21,1.2),(9,2.44,"pop",0,.12,-24,1),(10,1.09,"tv",0,.85,-13,1),
 (11,1.55,"carimbo",0,.4,-11,1),(11,2.70,"fone2",0,.40,-24,1),(11,2.88,"fone",0,.5,-16,1),
 *[(12,10/24*i,"passos",.98+.0,1.25,-24+1.3*i,1+.03*(i%2)) for i in range(0,7)],
 (12,4.78,"giro2",0,1.24,-9,1),(12,4.78,"giro",.15,1.35,-15,1),(12,5.90,"cadeira",.18,.5,-21,.8),
 (13,1.0,"papel",0,.4,-17,1),(14,1.17,"virada",0,.25,-24,1),(15,.84,"hein",0,.45,-17,1)]
for l,t,n,a,b,p,v in E:
    y=ler(f"fx/{n}.mp3")[int(a*S):int(b*S)]; y=np.interp(np.arange(0,len(y)-1,v),np.arange(len(y)),y).astype(np.float32)
    if n=='giro2': y=np.tanh(4*y/abs(y).max()).astype(np.float32)   # adensa o rangido da cadeira
    y*=db(p)/abs(y).max(); m=min(int(.06*S),len(y)//3); y[-m:]*=np.linspace(1,0,m); y[:96]*=np.linspace(0,1,96); soma(FX,y,INI[l]+t)
b=np.tile(ler("fx/passaros.mp3"),8)[:N]; t=np.arange(N)/S; w=sum(np.clip(np.minimum((t-a)/.25,(z-t)/.25),0,1) for a,z in((2.375,13.4),(25.96,27.9),(58.14,59.63))); AM=(b*db(-38+28)*w*.45).astype(np.float32)
M=VZ+MU+FX+AM
# ganho + limitador com sobreamostragem até -14,5 LUFS e pico verdadeiro <= -1,5
gd=-14.5-lufs(M*.5)[0]-6.02
for _ in range(5):
    grava("tmp/_p.wav",M*.35); subprocess.run(["ffmpeg","-v","error","-y","-i","tmp/_p.wav","-af",f"volume={gd+9.119:.3f}dB:precision=float,aresample=192000,alimiter=limit={db(-1.9):.4f}:attack=3:release=60:level=0:latency=1,aresample=48000,apad=whole_len={N},atrim=end_sample={N},pan=stereo|c0=c0|c1=c0","-c:a","pcm_s16le","mix.wav"],check=True)
    r=subprocess.run("ffmpeg -hide_banner -i mix.wav -af ebur128=peak=true -f null - 2>&1",shell=True,capture_output=True,text=True).stdout.split("Summary")[-1]; I=float(r.split("I:")[1].split()[0]); P=float(r.split("Peak:")[1].split()[0])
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
