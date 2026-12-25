import subprocess,cv2,glob,os,json,sys,numpy as np
from multiprocessing import Pool
cv2.setNumThreads(1)
def f(p):
    r=os.path.realpath(p); j=json.loads(subprocess.check_output(["ffprobe","-v","error","-select_streams","v:0","-show_entries","stream=width,height:format=duration","-of","json",r])); W,H=j["streams"][0]["width"],j["streams"][0]["height"]; D=float(j["format"]["duration"])
    w,h=(90,160) if H>W else (160,90) if W>H else (120,120)
    b=subprocess.run(["ffmpeg","-v","quiet","-threads","1","-t","60","-i",r,"-an","-vf",f"fps=10,scale={w}:{h}:flags=area","-f","rawvideo","-pix_fmt","bgr24","-"],capture_output=True).stdout
    A=np.frombuffer(b,np.uint8).reshape(-1,h,w,3); T=np.arange(len(A))/10; S=[];V=[];C=[];E=[]
    for q in A[::3]:
        z=cv2.cvtColor(q,cv2.COLOR_BGR2HSV); g=cv2.cvtColor(q,cv2.COLOR_BGR2GRAY); S.append(z[...,1].mean()); V.append(z[...,2].mean()); C.append(g.std()); E.append((cv2.Canny(g,80,160)>0).mean()*100)
    A=A.astype(np.int16)
    d=np.abs(A[1:]-A[:-1]).mean((1,2,3))
    # corte: salto grande contra a vizinhanca
    m=np.array([np.median(d[max(0,k-5):k+6]) for k in range(len(d))]); cut=[k for k in range(len(d)) if d[k]>14 and d[k]>2.5*m[k]+4]
    cut=[k for j,k in enumerate(cut) if j==0 or k-cut[j-1]>3]; tc=[T[k+1] for k in cut]
    # imagem nova: diferenca contra 1 s antes (pega corte, zoom, entrada)
    n1=10; dn=np.abs(A[n1:]-A[:-n1]).mean((1,2,3)); lt=np.diff([0]+tc+[float(T[-1])])
    est=0;mx=0
    for x in d<1.2: est=est+1 if x else 0; mx=max(mx,est)
    return os.path.basename(p)[:-4],dict(dur=D,forma=W/H,cortes_min=len(tc)/T[-1]*60,plano_med=float(np.median(lt)),plano_max=float(lt.max()),cortes_3s=sum(t<=3.05 for t in tc),mudou_em_1s=float(np.median(dn)),mudou_em_1s_ini=float(np.median(dn[:30])),parado_pct=float((d<1.2).mean()*100),parado_max_s=mx/10,movimento=float(d.mean()),saturacao=float(np.mean(S)),brilho=float(np.mean(V)),contraste=float(np.mean(C)),detalhe=float(np.mean(E)))
if __name__=="__main__":
    F=sorted(glob.glob("v/*.mp4")); 
    with Pool(4) as p: R=dict(p.imap_unordered(f,F,chunksize=2))
    json.dump(R,open("vis.json","w"),default=float); print(len(R))
