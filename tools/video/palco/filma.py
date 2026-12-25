"""python3 filma.py SAIDA L|V [t] [falas...]   t = amostra de 3 quadros por plano, pequeno"""
import sys; from planos import *
def achar(l,t):
    for p in P:
        a=p["a"]() if callable(p["a"]) else p["a"]; b=p["b"]() if callable(p["b"]) else p["b"]; fim=T[l]["n"]/24 if l in T else 0; b=fim if b>=9 else b
        if p["l"]==l and a-1e-6<=t<b: return p,a,b
    raise SystemExit(f"sem plano: fala {l} t={t:.2f}")
yv=None
def quadro(l,k,W,H):
    t=k/24; p,a,b=achar(l,t); C=camera(p,(t-a)/max(.05,b-a-1/24),W,H); q=fundo(p["fundo"]).desenha(C); p["f"](q,C,t,W,H); return q
if __name__=="__main__":
    S,M=sys.argv[1:3]; R=sys.argv[3:]; am="t" in R; F=[int(x) for x in R if x!="t"] or list(T); os.makedirs(S,exist_ok=True); W,H=(1920,1080) if M=="L" else (1080,1920)
    for l in F:
        ks=range(T[l]["n"])
        if am:
            ks=[]
            for p in P:
                if p["l"]!=l: continue
                a=p["a"]() if callable(p["a"]) else p["a"]; b=p["b"]() if callable(p["b"]) else p["b"]; b=T[l]["n"]/24 if b>=9 else b; ks+=[int(math.ceil(a*24+x*(b-a)*24)) for x in(.08,.55,.92)]
        for k in ks:
            o=f"{S}/{l:02d}_{k:03d}.jpg"
            if os.path.exists(o) and not am: continue
            q=np.clip(quadro(l,k,W,H),0,255).astype(np.uint8); q=cv2.resize(q,None,fx=.33,fy=.33,interpolation=cv2.INTER_AREA) if am else q; cv2.imwrite(o+".tmp.jpg",q,[1,95]); os.replace(o+".tmp.jpg",o)
