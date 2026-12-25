"""corta cada fala do som do vídeo pronto, com 0,06 s do som real antes. recorta.py ARQ L|V pasta"""
import json,subprocess,sys,os
from concurrent.futures import ThreadPoolExecutor as X
T=json.load(open("tempo.json")); v,M,d=sys.argv[1:4]; os.makedirs(d,exist_ok=True); J=[]
subprocess.run(["ffmpeg","-v","error","-y","-i",v,"-vn","-ac","1","-ar","48000",f"{d}/tudo.wav"],check=True)
def c(s):
    l,i,n=s; t=T[str(l)]; a=max(0,i/24-.06); z=i/24+min(n/24+.02,t["fala_s"]+.12); subprocess.run(["ffmpeg","-v","error","-y","-i",f"{d}/tudo.wav","-ss",str(a),"-t",str(z-a),f"{d}/p{l}.wav"],check=True)
Q=[s for s in json.load(open(f"seq_{M}.json")) if s[0]!=43]; list(X(4).map(c,Q)); F={str(f["id"]):f for f in json.load(open("falas.json"))}; json.dump([F[str(s[0])] for s in Q],open(f"{d}/falas.json","w"),ensure_ascii=False)
