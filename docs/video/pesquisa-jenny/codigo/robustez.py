from analise import *
def s(q,v):
    q=q.dropna(subset=[v]); r=stats.spearmanr(q[v].astype(float),q.y); return f"{r[0]:+.2f} (p={r[1]:.3f}, n={len(q)})"
D["ordem_"]=D.ordem; m=D.ordem.median(); N=D[D.ad==0]
for v in("obstaculos_t_min","n_obstaculos_t","mas_pct","personagem","historia_b","n_historia_b_t","q1_clareza","lacuna","facilidade","compartilhavel","conflito","dur_fala"):
    print(f"{v:18s} sem anúncio {s(N,v)} | antigos {s(N[N.ordem>m],v)} | novos {s(N[N.ordem<=m],v)}")
q=N.dropna(subset=["obstaculos_t_min"]); g=pd.cut(q.obstaculos_t_min,[-1,3,5,7,99]); print(q.groupby(g).outlier.agg(["count","median"]).round(2))
g=pd.cut(q.dur_fala,[0,30,34,38,45,99]); print(q.groupby(g).outlier.agg(["count","median"]).round(2))
b=q.assign(k=(q.obstaculos_t_min>=5).astype(int)); print(b.groupby(["k","historia_b"]).outlier.agg(["count","median"]).round(2))
a=b[b.k==1].outlier; c=b[b.k==0].outlier; rg=np.random.default_rng(3); r=[np.median(rg.choice(a,len(a)))/np.median(rg.choice(c,len(c))) for _ in range(4000)]; print("5+ obst/min vs menos: razão",round(a.median()/c.median(),2),"IC95",np.percentile(r,[2.5,97.5]).round(2),"p",round(stats.mannwhitneyu(a,c)[1],4))
print("aberturas de foreshadow presentes",D.foreshadow_pct.notna().groupby(D.grupo).mean().round(2).to_dict(),"payoff dito",D.payoff_pct.notna().groupby(D.grupo).mean().round(2).to_dict())
