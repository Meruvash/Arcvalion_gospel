import sys,os,json,subprocess; sys.path.insert(0,"../filho"); os.chdir(os.path.dirname(os.path.abspath(__file__)))
import cv2,numpy as np
from concurrent.futures import ProcessPoolExecutor
os.chdir("../filho"); import filme as Fm; os.chdir("../agro")
from filme import desl,final,particulas,cola,texto,lerp,ease,W,H
D=lambda p:float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p]))
NA=int(round((.25+D("voz/n1.wav")+.12)*24)); NB=187; N=NA+NB
def som():
    A="/home/user/elite-boardgamers/prototipos/arcvalion/som/audio/"; tB=NA/24
    P=[("voz/n1.wav",.25,1,0),("voz/f7.wav",tB+5/24,1.05,0),(A+"ato1/ef_vento_noite.mp3",0,.35,0),(A+"ato1/ef_vento_noite.mp3",8,.3,0),(A+"efeitos/golpe_1.mp3",.9,.22,0),(A+"efeitos/golpe_1.mp3",1.7,.18,0),("../filho/sfx/nevoa.mp3",4.0,.5,0),("../filho/sfx/impacto.mp3",4.75,.45,0),("../filho/sfx/impacto.mp3",tB,.35,0)]
    inp=[];f=[]
    for k,(a,t,v,c) in enumerate(P): inp+=["-i",a]; f.append(f"[{k}]aresample=48000,aformat=channel_layouts=stereo,volume={v},adelay={int(t*1000)}:all=1[x{k}]")
    f.append("".join(f"[x{k}]" for k in range(len(P)))+f"amix={len(P)}:normalize=0,atrim=0:{N/24},loudnorm=I=-15:TP=-2,aresample=48000[z]"); subprocess.run(["ffmpeg","-v","error","-y",*inp,"-filter_complex",";".join(f),"-map","[z]","mix.wav"],check=True); subprocess.run(["ffmpeg","-v","error","-y","-i","mix.wav","mix.mp3"],check=True)
    j=json.loads(subprocess.check_output(["curl","-s","-H","xi-api-key: dummy","-F","model_id=scribe_v1","-F","language_code=por","-F","file=@mix.mp3","https://api.elevenlabs.io/v1/speech-to-text"])); json.dump([(x["text"],x["start"],x["end"]) for x in j["words"] if x["type"]=="word"],open("w.json","w"),ensure_ascii=False); print(j["text"])
def leg():
    F=json.load(open("falas.json")); TX=(F[0]["texto"]+" "+F[6]["texto"]).split(); w=json.load(open("w.json")); k=next((k for k in range(len(w)-1) if w[k][0].lower()=="má" and w[k+1][0].lower().startswith("fé")),None); w=w if k is None else w[:k]+[["má-fé",w[k][1],w[k+1][2]]]+w[k+2:]; assert len(w)==len(TX),(len(w),len(TX)); L=[];c=[]
    for t,(x,a,b) in zip(TX,w):
        c.append((t,a,b))
        if len(c)==3 or t[-1] in ".?!,:" or t=="construiu": L.append([" ".join(q[0] for q in c),c[0][1],c[-1][2]]); c=[]
    for a,b in zip(L,L[1:]+[[0,N/24,0]]): a[2]=min(b[1]-.03,a[2]+.35)
    return L
def ler(i):
    p=f"b/{i:04d}.png" if i<NA else f"c/{i-NA:04d}.png"; q=cv2.imread(p).astype(np.float32); q=cv2.resize(q,(W,H),interpolation=cv2.INTER_LANCZOS4); g=cv2.GaussianBlur(q,(0,0),1.6); return np.clip(q+(q-g)*.55,0,255)
def quad(i):
    t=i/24; q=ler(i); c=NA/24
    if c-.17<t<c: x=(t-c+.17)/.17; q=desl(q,(540,760,2.0),x**2.4,2.4*x**1.4/.17/24)
    elif c<=t<c+.25: x=(t-c)/.25; q=desl(q,(540,760,1.4),(1-x)**3,3*(1-x)**2/.25/24)
    q=particulas(np.clip(q,0,255),t,34,3,(150,210,250),24,-30,(2,5),op=.55); q=final(np.clip(q,0,255),i).astype(np.float32)
    for s,a,b in leg():
        if a-.03<=t<b: k=min(1,(t-a+.05)/.09); q=cola(q,texto(s,"../filho/Jost.ttf",84,800,(255,214,40),10),540,1530,lerp(.93,1,k),k)
    cv2.imwrite(f"fin/{i:04d}.jpg",np.clip(q,0,255).astype(np.uint8),[1,96])
if __name__=="__main__":
    print(NA,NB,N)
    if "som" in sys.argv: som(); print(leg()[:4])
    else:
        with ProcessPoolExecutor(4) as ex: list(ex.map(quad,range(N),chunksize=8))
        subprocess.run(f"ffmpeg -v error -y -framerate 24 -i fin/%04d.jpg -i mix.wav -c:v libx264 -preset fast -crf 19 -maxrate 14M -bufsize 28M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -frames:v {N} previa.mp4".split(),check=True)
