from analise import *
K={}
for a in(1,2,3): K.update({x["cod"]:x for x in json.load(open(f"cod/saida{a}.json"))})
Z={x["cod"]:x for x in json.load(open("cod2/saida.json"))}; O=[]
def val(k,v):
    x=k.get(v); d=(k.get("fim_fala") or 40)
    if v=="obst_min": return 60*len(k.get("obstaculos_t") or [])/d
    if v=="n_obst": return len(k.get("obstaculos_t") or [])
    if v=="n_viradas": return len(k.get("viradas_t") or [])
    if v=="mas": s=sum(k.get(q) or 0 for q in("trans_mas","trans_entao","trans_e")); return (k.get("trans_mas") or 0)/s if s else None
    return float(x) if isinstance(x,(int,float,bool)) else None
for v in IDE[:7]+["contraste"]+IDE[8:]+["n_obst","obst_min","n_viradas","mas","historia_b","payoff","fim_gancho","climax","surpresas","infos","q1_clareza","q1_focos","q1_rosto_pct","q1_acao_incomum","q1_pessoas"]:
    p=[(val(K[c],v),val(Z[c],v)) for c in Z]; p=[q for q in p if None not in q]
    a,b=np.array(p,float).T; r=stats.spearmanr(a,b)[0]; O.append(dict(variavel=v,n=len(p),concordancia_rho=r,dif_mediana=np.median(np.abs(a-b)),media1=a.mean(),media2=b.mean()))
O=pd.DataFrame(O).sort_values("concordancia_rho",ascending=False); O.to_csv("confiabilidade.csv",index=False); print(O.round(2).to_string(index=False))
y=D.set_index("cod").y; c=list(Z); print("obst/min do 2º avaliador x desempenho",stats.spearmanr([val(Z[k],"obst_min") for k in c],[y[k] for k in c]),"1º no mesmo n",stats.spearmanr([val(K[k],"obst_min") for k in c],[y[k] for k in c]))
