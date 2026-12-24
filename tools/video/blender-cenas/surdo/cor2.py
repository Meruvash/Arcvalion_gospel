from cor import *
from concurrent.futures import ProcessPoolExecutor
AL=([59,39,47],[76,20,60]); J=[]
def g(a):
    arq,f,fx=a; b="bkcor/"+arq.replace("/","__")
    if not os.path.exists(b): shutil.copy(arq,b)
    aplica(b,arq,AL,f,fx); return arq
i=cv2.imread("tx/dn_final.png",-1); al=(i[...,3]>120); L=lab(i); yel=np.where(al&(L[...,2]>60)&(L[...,0]>70)&(L[...,1]<15))
print("dn_final",i.shape,"x do amarelo por faixa",[int(np.median(yel[1][(yel[0]>=y)&(yel[0]<y+150)])) if ((yel[0]>=y)&(yel[0]<y+150)).sum()>200 else None for y in range(0,i.shape[0],150)])
if __name__=="__main__":
    J=[("tx/do_orelha.png",1,None)]+[(p,1,None) for p in glob.glob("tx/b/do_orelha_*.png")]+[("tx/do_novela.png",.5,None)]+[(p,.5,None) for p in glob.glob("tx/b/do_novela_*.png")]
    with ProcessPoolExecutor(3) as e: print(len(list(e.map(g,J))))
    # polo do sócio: laranja menos neon, igual nas três imagens
    for n in ("so_ri","so_susto","d_so_susto","go_carro"):
        p=f"tx/{n}.png"
        if not os.path.exists(p): continue
        b=f"bkcor/{n}.png"
        if not os.path.exists(b): shutil.copy(p,b)
        i=cv2.imread(b,-1); h=cv2.cvtColor(i[...,:3],cv2.COLOR_BGR2HSV).astype(np.float32); m=((h[...,0]>=7)&(h[...,0]<=14)&(h[...,1]>232)&(h[...,2]>200)&(i[...,3]>100)).astype(np.float32); m=cv2.GaussianBlur(m,(0,0),.8)
        q=h.copy(); q[...,1]*=.86; q[...,2]*=.95; q=cv2.cvtColor(np.clip(q,0,255).astype(np.uint8),cv2.COLOR_HSV2BGR); i[...,:3]=(i[...,:3]*(1-m[...,None])+q*m[...,None]).astype(np.uint8); cv2.imwrite(p,i); print(n,round(float(m.mean()),3))
    for n in "do_assina do_orelha do_novela".split(): print(n,[np.round(x).astype(int).tolist() for x in med(n)])
