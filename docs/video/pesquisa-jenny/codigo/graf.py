from analise import *
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
B,O,A_="#257de0","#f47230","#00b894"; T1,T2,GR="#191919","#666666","#e6e6e6"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":11,"text.color":T1,"axes.labelcolor":T2,"xtick.color":T2,"ytick.color":T2,"axes.edgecolor":GR,"axes.spines.top":False,"axes.spines.right":False,"axes.grid":True,"grid.color":GR,"grid.linewidth":.8,"axes.axisbelow":True})
def tit(f,t,s): f.text(.02,.975,t,fontsize=15,fontweight="bold",va="top"); f.text(.02,.915,s,fontsize=10.5,color=T2,va="top")
def sal(f,n): f.savefig(f"out/{n}.png",dpi=170,facecolor="white"); plt.close(f)
# 1 repostagens
R=[x for x in json.load(open("reposts.json")) if x["o1"]>=3780]; f,a=plt.subplots(figsize=(8,7)); f.subplots_adjust(top=.85,left=.12,right=.96,bottom=.11)
a.scatter([x["v1"]/1e6 for x in R],[x["v2"]/1e6 for x in R],s=62,color=B,edgecolor="white",linewidth=1.5,zorder=3); a.plot([.2,300],[.2,300],color=T2,lw=1.2,ls="--"); a.set_xscale("log"); a.set_yscale("log"); a.text(70,95,"mesmo resultado",color=T2,rotation=40,fontsize=9.5,ha="center")
fm=matplotlib.ticker.FuncFormatter(lambda v,_:f"{v:g}".replace(".",",")); a.xaxis.set_major_formatter(fm); a.yaxis.set_major_formatter(fm); a.set_xlabel("1ª postagem (milhões de visualizações, escala log)"); a.set_ylabel("2ª postagem (milhões, escala log)")
for t,l in (("Secret Room","Quarto secreto"),("Cucumber","Pepino")):
    for x in R:
        if t in x["titulo"]: a.annotate(l,(x["v1"]/1e6,x["v2"]/1e6),xytext=(-8,9),textcoords="offset points",fontsize=9.5,ha="right"); break
tit(f,"O mesmo vídeo, postado duas vezes",f"{len(R)} histórias idênticas. No caso típico, a 2ª rendeu 8,6 vezes menos;\na ordem se manteve em parte (rho 0,46)."); sal(f,"1-repostagens")
# 2 obstáculos por minuto
q=D[D.ad==0].dropna(subset=["obstaculos_t_min"]); f,a=plt.subplots(figsize=(8,6)); f.subplots_adjust(top=.84,left=.12,right=.96,bottom=.12); rng=np.random.default_rng(2)
F=[(-1,3,"até 3"),(3,5,"3 a 5"),(5,7,"5 a 7"),(7,99,"mais de 7")]
for i,(lo,hi,l) in enumerate(F):
    v=q[(q.obstaculos_t_min>lo)&(q.obstaculos_t_min<=hi)].outlier; a.scatter(i+rng.uniform(-.17,.17,len(v)),v,s=46,color=B,alpha=.45,edgecolor="white",linewidth=1); a.plot([i-.28,i+.28],[v.median()]*2,color=T1,lw=2.5); a.text(i+.31,v.median(),f"{v.median():.1f}x".replace(".",","),va="center",fontweight="bold")
a.set_yscale("log"); a.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v,_:f"{v:g}x".replace(".",","))); a.set_xticks(range(4),[f"{l}\n(n={((q.obstaculos_t_min>lo)&(q.obstaculos_t_min<=hi)).sum()})" for lo,hi,l in F]); a.set_xlim(-.5,3.65); a.set_xlabel("obstáculos novos por minuto"); a.set_ylabel("vezes o padrão do canal na época (log)"); a.grid(axis="x",visible=False)
tit(f,"Mais obstáculos por minuto, mais visualizações","64 histórias sem anúncio. Traço preto: mediana. Associação, não prova de causa (rho 0,35; p = 0,004)."); sal(f,"2-obstaculos")
# 3 ranking
NOM=dict(ad="É anúncio",obstaculos_t_min="Obstáculos por minuto",personagem="Personagem com papel (mãe, amigo)",n_historia_b_t="Aparições da história B",mas_pct="Transições de 'mas'",causal="Transições 'mas' + 'então'",q1_clareza="1º quadro claro sem som",conflito="Conflito",compartilhavel="Compartilhável",novidade="Novidade",lacuna="Lacuna de curiosidade",facilidade="Fácil de entender",payoff_pct="Resposta mais perto do fim",dur_fala="Duração",wpm="Palavras por minuto",fk="Dificuldade do texto",fim_gancho="Gancho mais longo",foreshadow_pct="Antecipar mais tarde",surpresas="Frases de surpresa",incerteza="Final imprevisível",q1_focos="Pontos de foco no 1º quadro",q1_acao_incomum="Ação incomum no 1º quadro",brilho="Brilho",saturacao="Saturação",cenarios="Troca de cenário",tendencia="Tema em alta")
e=E[E.variavel.isin(NOM)].sort_values("rho"); f,a=plt.subplots(figsize=(9,9.5)); f.subplots_adjust(top=.88,left=.37,right=.96,bottom=.07); y=range(len(e)); fo=((e.ic_lo>0)|(e.ic_hi<0)).values
for i,(_,x) in enumerate(e.iterrows()): c=B if fo[i] else "#a8a8a8"; a.plot([x.ic_lo,x.ic_hi],[i,i],color=c,lw=2); a.scatter(x.rho,i,s=58,color=c,edgecolor="white",linewidth=1.5,zorder=3)
a.axvline(0,color=T1,lw=1); a.set_yticks(list(y),[NOM[v] for v in e.variavel]); a.tick_params(axis="y",colors=T1); a.grid(axis="y",visible=False); a.set_xlabel("correlação com o desempenho (Spearman) e intervalo de 95%"); a.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v,_:f"{v:+.1f}".replace(".",",") if abs(v)>1e-9 else "0"))
tit(f,"O que acompanha o sucesso, e o que não acompanha","Azul: o intervalo não cruza o zero. Com correção para muitos testes,\nsó anúncio e obstáculos ficam na linha dos 5% (5,1%)."); sal(f,"3-ranking")
# 4 mapa temporal
f,X=plt.subplots(3,1,figsize=(9,7.5),sharex=True); f.subplots_adjust(top=.85,left=.17,right=.97,bottom=.09,hspace=.55)
from matplotlib.colors import LinearSegmentedColormap; cm=LinearSegmentedColormap.from_list("b",["#eef5fd","#8fbdf0",B,"#0f4a92"])
for a,(c,n) in zip(X,(("dec_obstaculos_t","Obstáculos novos"),("dec_viradas_t","Mudanças de rumo"),("dec_historia_b_t","História B em cena"))):
    M=np.array([np.array([x for x in D[D.grupo==g][c] if isinstance(x,list)]).mean(0) for g in("alto","medio","baixo")]); a.imshow(M,aspect="auto",cmap=cm,vmin=0,vmax=.7); a.set_yticks(range(3),["fortes","médios","fracos"]); a.set_title(n,loc="left",fontsize=11.5,color=T1); a.grid(False); a.set_xticks(range(10),[f"{k*10}–{k*10+10}%" for k in range(10)],fontsize=9); [s_.set_visible(False) for s_ in a.spines.values()]
    for i in range(3):
        for j in range(10): a.text(j,i,f"{M[i,j]:.1f}".replace(".",","),ha="center",va="center",fontsize=9,color="white" if M[i,j]>.42 else T1)
X[-1].set_xlabel("posição no vídeo"); tit(f,"Onde as coisas acontecem","Média de eventos por vídeo em cada décimo da fala. Os fortes criam problema novo também no meio (50–60%)."); sal(f,"4-mapa-temporal")
# 5 matriz
W=["obstaculos_t_min","mas_pct","causal","n_viradas_t","personagem","historia_b","conflito","lacuna","novidade","incerteza","facilidade","visual","q1_clareza","dur_fala","wpm","payoff_pct","ad","y"]; N2=dict(NOM,mas_pct="'Mas'",causal="Causal",n_viradas_t="Mudanças de rumo",historia_b="História B",visual="Ideia visual",personagem="Personagem",q1_clareza="1º quadro claro",y="DESEMPENHO")
C_=D[W].apply(pd.to_numeric,errors="coerce").corr("spearman"); C_.round(3).to_csv("matriz_correlacao.csv"); f,a=plt.subplots(figsize=(11,10)); f.subplots_adjust(top=.875,left=.2,right=.98,bottom=.2); dv=LinearSegmentedColormap.from_list("d",[O,"#f0f0f0",B]); a.imshow(C_,cmap=dv,vmin=-.8,vmax=.8); a.grid(False); a.set_xticks(range(len(W)),[N2[w] for w in W],rotation=50,ha="right"); a.set_yticks(range(len(W)),[N2[w] for w in W]); [s_.set_visible(False) for s_ in a.spines.values()]
for i in range(len(W)):
    for j in range(len(W)):
        if i!=j: a.text(j,i,f"{C_.iloc[i,j]:.1f}".replace(".",",").replace("-0,0","0,0"),ha="center",va="center",fontsize=8.5,color="white" if abs(C_.iloc[i,j])>.55 else T1)
tit(f,"Matriz de correlação","Azul: sobem juntas. Laranja: uma sobe, a outra desce. Última linha: desempenho."); sal(f,"5-matriz")
