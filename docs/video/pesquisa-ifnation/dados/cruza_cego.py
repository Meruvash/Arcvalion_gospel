import json,csv,numpy as np
from collections import Counter
rng=np.random.default_rng(1)
V={r['id']:r for r in csv.DictReader(open('dados/ifnation.csv'))}; K=json.load(open('dados/chave_cega.json')); A=[json.load(open(f'saida/cego{i}.json')) for i in(1,2)]
C=[c for c in sorted(K) if c not in("T17","T30","T38","T71","T68")]
rk=lambda x:np.argsort(np.argsort(np.array(x)+1e-9*rng.random(len(x)))).astype(float)
def rank(x):
    x=np.asarray(x,float); u,i,c=np.unique(x,return_inverse=True,return_counts=True); e=np.cumsum(c); return (e-(c-1)/2)[i]
r=lambda a,b:np.corrcoef(rank(a),rank(b))[0,1]
y=np.log([int(V[K[c]]['visualizacoes']) for c in C]); d=np.array([int(V[K[c]]['dias_no_ar']) for c in C],float)
def par(a,b,z):
    f=lambda q:rank(q)-np.polyval(np.polyfit(rank(z),rank(q),1),rank(z)); return np.corrcoef(f(a),f(b))[0,1]
print("n",len(C),"dias x views",round(r(d,y),2)); m=0
for k in A[0][C[0]]:
    a=[np.array([x[c][k] for c in C],float) for x in A]; s=a[0]+a[1]; o=par(s,y,d); p=np.mean([abs(par(rng.permutation(s),y,d))>=abs(o) for _ in range(3000)])
    b=[ (lambda i:par(s[i],y[i],d[i]))(rng.integers(0,len(C),len(C))) for _ in range(1500)]
    print(f"{k:12s} concordam {r(*a):.2f} | j1 {r(a[0],y):+.2f} j2 {r(a[1],y):+.2f} | juntos {r(s,y):+.2f} sem data {o:+.2f} [{np.percentile(b,2.5):+.2f},{np.percentile(b,97.5):+.2f}] p {p:.3f}")
s=np.array([A[0][c]['aposta']+A[1][c]['aposta'] for c in C]); q=np.argsort(-s); n=len(C)//4
print("aposta alta mediana",np.exp(np.median(y[q[:n]])).round(),"baixa",np.exp(np.median(y[q[-n:]])).round()); print("acerto do top10 real:",[(c,V[K[c]]['titulo'][7:50],int(V[K[c]]['visualizacoes']),int(s[C.index(c)]/2)) for c in sorted(C,key=lambda c:-int(V[K[c]]['visualizacoes']))[:14]])
print("10 mais apostados:",[(V[K[C[i]]]['titulo'][7:50],int(np.exp(y[i]).round()),int(s[i]/2)) for i in q[:12]])
print("desvio log10",(y/np.log(10)).std().round(2))
