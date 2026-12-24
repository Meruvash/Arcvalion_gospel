from base import *
import cv2,numpy as np,csv
from scipy import stats
def m(p):
    i=cv2.imread(p); H,W=i.shape[:2]; hsv=cv2.cvtColor(i,cv2.COLOR_BGR2HSV).astype(float); g=cv2.cvtColor(i,cv2.COLOR_BGR2GRAY); b,gr,r_=[i[...,k].astype(float) for k in range(3)]; rg=r_-gr; yb=.5*(r_+gr)-b
    e=cv2.Canny(g,80,180); ct=slice(int(H*.25),int(H*.7)),slice(int(W*.2),int(W*.8))
    return dict(brilho=hsv[...,2].mean()/2.55,saturacao=hsv[...,1].mean()/2.55,contraste=g.std(),cor=np.hypot(rg.std(),yb.std())+.3*np.hypot(rg.mean(),yb.mean()),bordas=100*(e>0).mean(),centro_vs_fundo=(e[ct]>0).mean()/max(1e-6,(e>0).mean()),quente=100*((hsv[...,0]<25)|(hsv[...,0]>165)).mean())
for x in S: x.update(m(f"f0/{x['id']}.jpg")); x["palavras_titulo"]=len(x["titulo"].split()); x["pergunta_titulo"]=int("?" in x["titulo"]); x["cifrao"]=int("$" in x["titulo"]); x["eu"]=int(bool(re.match(r"I |My ",x["titulo"]))); x["versus"]=int(bool(re.search(r"\bvs\b|or ",x["titulo"],re.I))); x["familia"]=int(bool(re.search(r"mom|dad|parent|grandma|brother|friend|family",x["titulo"],re.I)))
json.dump(S,open("S.json","w"),ensure_ascii=False)
y=np.log10([x["outlier"] for x in S]); V=["brilho","saturacao","contraste","cor","bordas","centro_vs_fundo","quente","palavras_titulo","pergunta_titulo","cifrao","eu","versus","familia","ad"]
ps=[]
for v in V:
    a=np.array([x[v] for x in S],float); s=stats.spearmanr(a,y); ps.append((s[1],v,s[0],np.median(a),np.percentile(a,25),np.percentile(a,75)))
ps.sort()
for i,(p,v,rh,md,q1,q3) in enumerate(ps): print(f"{v:16s} rho={rh:+.2f} p={p:.3f} q={min(1,p*len(ps)/(i+1)):.3f} med={md:.1f} [{q1:.1f};{q3:.1f}]")
