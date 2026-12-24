# monta trilha.mp3 (60 s) na grade de 112 bpm: gancho | tensão | respiro | brincalhona | suspense | SILÊNCIO | vitória | pausa do "Hein?" | fecho
from hein_ag9 import *
S=48000; B,T_,U=[ler(f"tmp/{n}.mp3") for n in("tri_b","ten","sus")]; X=np.zeros(int(60*S),np.float32)
def poe(y,a,b,t,g=0,fi=.006,fo=.06):   # trecho a..b do arquivo no segundo t
    z=y[int(a*S):int(b*S)].copy(); n=int(fi*S); z[:n]*=np.linspace(0,1,n); n=int(fo*S); z[-n:]*=np.linspace(1,0,n)**1.5; i=int(t*S); z=z[:len(X)-i]; X[i:i+len(z)]+=z*10**(g/20)
poe(B,4.27,12.84,0,0)                      # gancho 0-8,57
poe(T_,.02,14.3,8.57,-1.5,fo=.8)           # tensão 8,57-21,4 (batida final em 21,42)
poe(B,30.0,34.25,21.44,5,fi=.3)            # respiro, viola abafada
poe(B,34.26,47.9,25.70,-.5,fo=.5)          # brincalhona até a batida de 38,6
poe(U,2.14,7.75,39.70,-1,fo=.12)           # suspense, corta seco em 45,30
poe(B,47.14,53.0,46.91,1.5,fo=.35)         # vitória entra com a batida em 46,92; para em 52,77
poe(B,53.57,59.6,54.10,1.5,fo=.3)          # fecho: batida final em 58,4
X[int(45.31*S):int(46.90*S)]=0; X[int(52.80*S):int(54.09*S)]=0
X*=10**(-1.5/20)/abs(X).max(); grava("tmp/trilha.wav",X)
subprocess.run(["ffmpeg","-v","error","-y","-i","tmp/trilha.wav","-ac","2","-b:a","192k","trilha.mp3"],check=True)
