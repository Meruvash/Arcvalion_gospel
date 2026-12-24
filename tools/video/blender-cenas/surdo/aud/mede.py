import re,json,cv2,numpy as np
from concurrent.futures import ProcessPoolExecutor
T=json.load(open("tempo.json")); P=[]
for f in "abcd":
    for l,a,b in re.findall(r"^@pl\((\d+),([\d.]+),([\d.]+)\)",open(f"cena_{f}.py").read(),re.M):
        n=T[l]["n"]; i=T[l]["ini"]; x=round(float(a)*24); y=min(n,round(float(b)*24)); P.append((int(l),i+x,i+y,x,f))
P.sort(key=lambda p:p[1]); json.dump([dict(fala=l,ini=a,fim=b-1,cena=f) for l,a,b,_,f in P],open("aud/planos.json","w"))
M=[(int(l),k) for l in sorted(T,key=int) for k in range(T[l]["n"])]
def le(i): return cv2.resize(cv2.imread("fr/%02d_%03d.png"%M[i])[...,:3],(270,480),interpolation=3).astype(np.float32)
def pl(p):
    l,a,b,_,_=p; F=[le(i) for i in range(a,b)]; g=[cv2.cvtColor(x.astype(np.uint8),cv2.COLOR_BGR2GRAY) for x in F]; r=[]
    for k in range(1,len(F)):
        fl=cv2.calcOpticalFlowFarneback(g[k-1],g[k],None,.5,4,21,3,7,1.5,0); h,w=g[0].shape; Y,X=np.mgrid[:h,:w].astype(np.float32); W=cv2.remap(F[k-1],X-fl[...,0],Y-fl[...,1],cv2.INTER_LINEAR,borderMode=1); m=np.median(fl.reshape(-1,2),0); r.append((a+k,float(abs(F[k]-W).mean()),float(np.hypot(*m)),float(F[k].mean()-F[k-1].mean()),float(abs(F[k]-F[k-1]).mean())))
    return p,r
if __name__=="__main__":
    with ProcessPoolExecutor(4) as ex: R=list(ex.map(pl,P))
    for (l,a,b,_,f),r in R:
        e=np.array([x[1] for x in r]); c=np.array([x[2] for x in r]); d=np.array([x[4] for x in r]); md=np.median(e); 
        s=[(x[0],round(x[1],1)) for x in r if x[1]>max(4*md,md+4)]; dc=[(r[k][0],round(abs(c[k]-c[k-1]),1)) for k in range(1,len(r)) if abs(c[k]-c[k-1])>4]; z=[x[0] for x in r if x[4]<.12]; br=[(x[0],round(x[3],1)) for x in r if abs(x[3])>5]
        print(f"fala {l:2d} {a:4d}-{b-1:4d} erro mediano {md:4.1f} | saltos {s[:9]} | câmera {dc[:7]} | parado {z[:6]} | luz {br[:5]}")
