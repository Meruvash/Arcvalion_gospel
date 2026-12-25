# o que se mede sem julgamento: contra visualizações e contra a data
import json,re,statistics as st,cv2,numpy as np
from datetime import date
from multiprocessing import Pool
Z=json.load(open("z.json")); M=dict(nov=11,dez=12)
def rk(x): o=sorted(range(len(x)),key=lambda i:x[i]); r=[0]*len(x); [r.__setitem__(i,k) for k,i in enumerate(o)]; return r
def rho(a,b): return float(np.corrcoef(rk(a),rk(b))[0,1])
def f(v):
    W=json.load(open(f"t/{v['cod']}.json")); w=W["w"]; T=" ".join(x[0] for x in w); s=re.split(r"(?<=[.?!])\s",T); d=W["dur"]; m=re.match(r"(\d+) de (\w+)",v["data"]); g=date(2026,M[m[2]],int(m[1]))
    c=cv2.VideoCapture(f"v/{v['cod']}.mp4"); a=None; mv=[]; i=0
    while True:
        ok,q=c.read()
        if not ok: break
        if i%4==0:
            q=cv2.resize(q,(36,64)).astype(float)
            if a is not None: mv.append(abs(q-a).mean())
            a=q
        i+=1
    lk=float(re.match(r"[\d,]+",v["likes"])[0].replace(",","."))*1000
    return dict(dias=(date(2026,12,25)-g).days,duracao=d,palavras_min=len(w)/d*60,palavras_1a_frase=len(s[0].split()),palavras_por_frase=len(w)/len(s),movimento=float(np.mean(mv)),movimento_3s=float(np.mean(mv[:18])),curtidas_100=lk/v["exato"]*100)
if __name__=="__main__":
    with Pool(4) as p: R=p.map(f,Z)
    n=[v["exato"] or v["n"] for v in Z]; json.dump(R,open("med.json","w"))
    for k in R[0]: x=[r[k] for r in R]; print(f"{k:20s} fortes8 {st.median(x[:8]):7.1f}  fracos9 {st.median(x[13:]):7.1f}  rho views {rho(x,n):+.2f}  rho dias {rho(x,[r['dias'] for r in R]):+.2f}")
    for v,r in zip(Z,R): print(v["cod"],v["exato"],r["dias"],round(r["curtidas_100"],1),end=" | ")
