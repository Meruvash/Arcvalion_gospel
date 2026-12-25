# paleta: quanto a cor muda de cena para cena, quantas cores ocupam o quadro e quanto o fundo (bordas) tem detalhe
import subprocess,glob,os,json,cv2,numpy as np
from multiprocessing import Pool
cv2.setNumThreads(1)
def f(p):
    r=os.path.realpath(p); i=json.loads(subprocess.check_output(["ffprobe","-v","error","-select_streams","v:0","-show_entries","stream=width,height","-of","json",r]))["streams"][0]; W,H=i["width"],i["height"]; w,h=(108,192) if H>W else (192,108) if W>H else (144,144)
    b=subprocess.run(["ffmpeg","-v","quiet","-threads","1","-skip_frame","noref","-t","60","-i",r,"-an","-vf",f"fps=1/2,scale={w}:{h}:flags=area","-f","rawvideo","-pix_fmt","bgr24","-"],capture_output=True).stdout
    A=np.frombuffer(b,np.uint8).reshape(-1,h,w,3); L=[cv2.cvtColor(a,cv2.COLOR_BGR2LAB).reshape(-1,3).astype(np.float32) for a in A]
    hs=[]; nc=[]; bd=[]
    for a,l in zip(A,L):
        q=(l//32).astype(int); k=q[:,0]*64+q[:,1]*8+q[:,2]; hi=np.bincount(k,minlength=512)/len(k); hs.append(hi); nc.append((np.sort(hi)[::-1].cumsum()<.8).sum()+1)
        g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY); e=cv2.Canny(g,80,160)>0; top=e[:int(h*.35)]; bd.append(top.mean()*100)
    hs=np.array(hs); D=[np.abs(hs[i]-hs[j]).sum()/2 for i in range(len(hs)) for j in range(i+2,len(hs))]
    m=np.array([l.mean(0) for l in L])
    return os.path.basename(p)[:-4],dict(cor_muda=float(np.mean(D))*100,luz_varia=float(m[:,0].std()),cores_quadro=float(np.median(nc)),detalhe_topo=float(np.median(bd)))
if __name__=="__main__":
    F=[x for x in sorted(glob.glob("v/*.mp4"))]
    with Pool(4) as p: R=dict(p.imap_unordered(f,F))
    json.dump(R,open("cor.json","w"),default=float); print(len(R))
