"""corta cada fala do som pronto, com 0,06 s do som real antes (sem silêncio artificial: o degrau vira vogal fantasma). python3 recorta.py ARQ [pasta]"""
import json,subprocess,sys,os
T=json.load(open("v3/tempo.json")); d=sys.argv[2] if len(sys.argv)>2 else "../pron/daudio"; os.makedirs(d,exist_ok=True)
for l,t in T.items():
    a=max(0,t["ini"]/24-.06); z=t["ini"]/24+min(t["n"]/24+.02,t["fala_s"]+.12)
    subprocess.run(["ffmpeg","-v","error","-y","-i",sys.argv[1],"-ss",str(a),"-t",str(z-a),"-ac","1","-ar","48000",f"{d}/p{l}.wav"],check=True)
