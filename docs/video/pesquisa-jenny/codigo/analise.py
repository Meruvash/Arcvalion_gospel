from base import *
import numpy as np,warnings; warnings.filterwarnings("ignore")
import pandas as pd
from scipy import stats
D=pd.DataFrame(json.load(open("dados.json"))); V=pd.DataFrame(json.load(open("S.json")))[["id","brilho","saturacao","contraste","cor","bordas"]]; D=D.merge(V,on="id",how="left"); D["y"]=np.log10(D.outlier)
D["paga_no_fim"]=D["payoff_pct"]
IDE="novidade incerteza lacuna complexidade facilidade familiaridade originalidade contraste_x restricao conflito emocao visual objetivo tendencia compartilhavel personagem".split()
VARS=[c for c in "novidade incerteza lacuna complexidade facilidade familiaridade originalidade restricao conflito emocao visual objetivo tendencia compartilhavel personagem dur_fala palavras wpm palavras_frase fk silabas liga_mas liga_entao liga_e voce causal mas_pct fim_gancho fim_gancho_pct foreshadow_pct primeiro_obstaculo_pct reviravolta_pct climax_pct payoff_pct depois_payoff n_obstaculos_t obstaculos_t_min n_viradas_t viradas_t_min n_promessas tempo_promessa historia_b n_historia_b_t infos_s perguntas surpresas q1_pessoas q1_objetos q1_focos q1_rosto_pct q1_objeto_pct q1_texto_palavras q1_acao_incomum q1_clareza q1_objeto_do_titulo cenarios brilho saturacao contraste cor bordas ad".split() if c in D]
if "contraste_ideia" in D: VARS.append("contraste_ideia")
rg=np.random.default_rng(7)
def boot(a,b,n=2000): i=[rg.integers(0,len(a),len(a)) for _ in range(n)]; r=[stats.spearmanr(a[k],b[k])[0] for k in i]; return np.nanpercentile(r,2.5),np.nanpercentile(r,97.5)
def parc(x,y,Z): 
    R=lambda v:stats.rankdata(v); Z=np.column_stack([np.ones(len(x))]+[R(z) for z in Z]); f=lambda v:v-Z@np.linalg.lstsq(Z,v,rcond=None)[0]; return stats.pearsonr(f(R(x)),f(R(y)))
L=[]
for v in VARS:
    q=D[list(dict.fromkeys([v,"y","ad","ordem","grupo"]))].copy(); q[v]=pd.to_numeric(q[v],errors="coerce"); q=q.dropna(subset=[v])
    if len(q)<25 or q[v].nunique()<2: continue
    a,b=q[v].values.astype(float),q.y.values; r,p=stats.spearmanr(a,b); lo,hi=boot(a,b); pr,pp=parc(a,b,[q.ordem.values]+([q.ad.values] if v!="ad" else [])); g={k:q[q.grupo==k][v].median() for k in("baixo","medio","alto")}
    L.append(dict(variavel=v,n=len(q),media=a.mean(),mediana=np.median(a),dp=a.std(ddof=1),p10=np.percentile(a,10),p25=np.percentile(a,25),p75=np.percentile(a,75),p90=np.percentile(a,90),**g,rho=r,ic_lo=lo,ic_hi=hi,p=p,rho_ctrl=pr,p_ctrl=pp))
E=pd.DataFrame(L).sort_values("p_ctrl"); m=len(E); q=(E.p_ctrl.values*m/np.arange(1,m+1)); E["q_fdr"]=np.minimum.accumulate(q[::-1])[::-1].clip(max=1); E.to_csv("estatistica.csv",index=False)
if __name__=="__main__":
    pd.set_option("display.width",220); pd.set_option("display.max_rows",99); print(E[["variavel","n","mediana","p25","p75","baixo","medio","alto","rho","ic_lo","ic_hi","rho_ctrl","p_ctrl","q_fdr"]].round(2).to_string(index=False))
    for c in("categoria","formato","q1_plano","q1_expressao"): print(D.groupby(c).outlier.agg(["count","median"]).round(2).sort_values("median",ascending=False).to_string())
    for c in("dec_palavras","dec_obstaculos_t","dec_viradas_t","dec_historia_b_t"):
        for g in("baixo","medio","alto"): M=np.array([x for x in D[D.grupo==g][c] if isinstance(x,list)]); print(c,g,M.mean(0).round(2))
    from sklearn.linear_model import RidgeCV; from sklearn.tree import DecisionTreeRegressor,export_text; from sklearn.preprocessing import StandardScaler; from sklearn.pipeline import make_pipeline
    X=D[[v for v in E.variavel]].apply(pd.to_numeric,errors="coerce"); X=X.fillna(X.median()); o=np.argsort(-D.ordem.values); c=int(len(o)*.65); tr,te=o[:c],o[c:]
    for nome,cols in dict(tudo=list(X),ideia=[v for v in X if v in VARS[:15]]+["ad"],roteiro=[v for v in X if v in VARS[15:42]]+["ad"],imagem=[v for v in X if v.startswith("q1") or v in("brilho","saturacao","contraste","cor","bordas","cenarios")]+["ad"],so_ad=["ad"]).items():
        M=make_pipeline(StandardScaler(),RidgeCV(np.logspace(0,4,30))).fit(X.iloc[tr][cols],D.y.iloc[tr]); print(nome,len(cols),"treino",round(stats.spearmanr(M.predict(X.iloc[tr][cols]),D.y.iloc[tr])[0],2),"TESTE",[round(k,2) for k in stats.spearmanr(M.predict(X.iloc[te][cols]),D.y.iloc[te])],"n",len(te))
    t=DecisionTreeRegressor(max_depth=2,min_samples_leaf=10).fit(X,D.y); print(export_text(t,feature_names=list(X)))
