from base import *
import cv2,numpy as np
from scipy import stats
h={}
for p in os.listdir("f0"):
    i=cv2.imread("f0/"+p); h[p[:-4]]=cv2.resize(cv2.cvtColor(i,cv2.COLOR_BGR2GRAY),(18,32),interpolation=cv2.INTER_AREA).astype(float).ravel()
R=[]
for k,v in P.items():
    v=sorted((x for x in v if x["id"] in h),key=lambda x:-x["ordem"]); u=[v[0]] if v else []
    for x in v[1:]:
        for a in u:
            if np.corrcoef(h[a["id"]],h[x["id"]])[0,1]>=.95: R.append(dict(titulo=a["titulo"],id1=a["id"],id2=x["id"],o1=a["ordem"],o2=x["ordem"],v1=a["views"],v2=x["views"])); break
        else: u.append(x)
json.dump(R,open("reposts.json","w"),ensure_ascii=False,indent=0)
def rel(L,t):
    a=np.log10([x["v1"] for x in L]); b=np.log10([x["v2"] for x in L]); s=stats.spearmanr(a,b); rg=np.random.default_rng(1); B=[stats.spearmanr(a[i],b[i])[0] for i in (rg.integers(0,len(a),len(a)) for _ in range(3000))]
    d=np.abs(a-b-np.median(a-b)); print(f"{t}: n={len(L)} rho={s[0]:.2f} IC95 [{np.nanpercentile(B,2.5):.2f};{np.nanpercentile(B,97.5):.2f}] p={s[1]:.3f} | razão mediana 1ª/2ª = {10**np.median(a-b):.1f}x | 2ª maior que a 1ª em {np.mean(b>a):.0%} | variação típica extra: {10**np.median(d):.1f}x")
    return a,b
rel(R,"todos"); N=[x for x in R if x["o1"]>=3780]; a,b=rel(N,"histórias (1ª postagem até meados de 2025)"); rel([x for x in R if x["o1"]<3780],"clipes")
print(sorted((x["v2"],x["v1"],x["titulo"][:30]) for x in N)[-8:])
