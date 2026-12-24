"""Traços da IDEIA x desempenho. Uso: python3 ideia.py a.csv b.csv (dois leitores cegos)."""
import sys,numpy as np,pandas as pd
d=pd.read_csv("dados/narrativa.csv").set_index("cod")
a,b=[pd.read_csv(f).set_index("cod").reindex(d.index) for f in sys.argv[1:3]]
y=np.log(d.outlier); r=np.random.default_rng(1); ad=d.ad.values.astype(bool)
print("traco | acordo% kappa | n1 | mediana com/sem | razao media geom [IC95] p | so sem anuncio: razao p | leitor A, B razao")
def raz(m,yy): return np.exp(yy[m].mean()-yy[~m].mean())
def p(m,yy):
    o=abs(yy[m].mean()-yy[~m].mean()); c=0
    for _ in range(5000):
        q=r.permutation(m); c+=abs(yy[q].mean()-yy[~q].mean())>=o
    return (c+1)/5001
Y=y.values; saida=[]
C=dict((c,((a[c]+b[c])==2).values) for c in a.columns)
C["segredo_ou_juiz + proximo"]=(C["segredo"]|C["juiz"])&C["proximo"]
C["segredo + proximo"]=C["segredo"]&C["proximo"]
C["juiz + limite"]=C["juiz"]&C["limite"]
C["proibido + proximo"]=C["proibido"]&C["proximo"]
for c,m in C.items():
    if c in a:
        po=(a[c]==b[c]).mean(); pe=a[c].mean()*b[c].mean()+(1-a[c].mean())*(1-b[c].mean()); k=(po-pe)/(1-pe); ac=f"{po*100:.0f} {k:.2f}"
    else: ac="-"
    if m.sum()<4: print(c,"n",m.sum()); continue
    bs=[raz(m[i],Y[i]) for i in (r.integers(0,84,84) for _ in range(3000)) if 0<m[i].sum()<84]
    lo,hi=np.percentile(bs,[2.5,97.5]); pv=p(m,Y)
    ma,ya=m[~ad],Y[~ad]
    ab=" ".join(f"{raz(z[c].values==1,Y):.2f}" for z in (a,b)) if c in a else ""
    print(f"{c} | {ac} | {m.sum()} | {np.exp(np.median(Y[m])):.2f}/{np.exp(np.median(Y[~m])):.2f} | {raz(m,Y):.2f} [{lo:.2f};{hi:.2f}] p={pv:.3f} | {raz(ma,ya):.2f} p={p(ma,ya):.3f} | {ab}")
    saida.append((c,m.sum(),raz(m,Y),lo,hi,pv,raz(ma,ya)))
pd.DataFrame(saida,columns="traco n razao ic_lo ic_hi p razao_sem_anuncio".split()).round(3).to_csv("dados/ideia_tracos.csv",index=False)
z=a.add(b)/2; z.insert(0,"id",d.id); z.to_csv("dados/ideia_classificacao.csv")
m=C["segredo"]; print(d[m][["titulo","outlier"]].sort_values("outlier").to_string())
