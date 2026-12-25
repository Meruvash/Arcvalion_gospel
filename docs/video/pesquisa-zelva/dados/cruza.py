import json,random,statistics as st,numpy as np
random.seed(1); K,N=json.load(open("chave.json")); R=[json.load(open(f"avaliador-{i}.json")) for i in(1,2)]; Z={v["cod"]:v for v in json.load(open("canal.json"))}; med=dict(zip(Z,json.load(open("medidas.json"))))
def vis(c): k=K[c]; return (Z[k]["exato"] or Z[k]["n"]) if c[0]=="A" else N[k] if c[0]=="B" else k[1]
def testa(C,t,f=lambda c:1.,nome=""):
    y=[np.log(vis(c)/f(c)) for c in C]; m=[[r[c][t] for c in C] for r in R]; conc=np.mean([a==b for a,b in zip(*m)]); s=[a+b for a,b in zip(*m)]
    a=[c for c,x in zip(C,s) if x==2]; b=[c for c,x in zip(C,s) if x==0]; rk=lambda v:np.array([(sum(q<x for q in v)+(sum(q==x for q in v)-1)/2) for x in v]); rs,ry=rk(s),rk(y)
    if len(set(s))<2: print(f"{nome}{t:16s} sem variação"); return
    o=np.corrcoef(rs,ry)[0,1]; p=np.mean([abs(np.corrcoef(rs,random.sample(list(ry),len(ry)))[0,1])>=abs(o)-1e-9 for _ in range(4000)])
    print(f"{nome}{t:16s} os dois sim {len(a):2d} mediana {st.median(map(vis,a)) if a else 0:>10,.0f} | os dois não {len(b):2d} mediana {st.median(map(vis,b)) if b else 0:>9,.0f} | concordam {conc:.0%} rho {o:+.2f} p {p:.3f}")
A=[c for c in K if c[0]=="A"]; B=[c for c in K if c[0]=="B"]; Cc=[c for c in K if c[0]=="C"]
for t in R[0]["A01"]: testa(A,t,nome="ZELVA ")
print(); cedo=[c for c in A if med[K[c]]["dias"]>=27]; tarde=[c for c in A if med[K[c]]["dias"]<27]
for t in("acao_estranha","plano","plano_escondido","virada_do_fraco","sofrimento"): testa(cedo,t,nome=f"ZELVA novembro({len(cedo)}) "); testa(tarde,t,nome=f"ZELVA dezembro({len(tarde)}) ")
print()
for t in R[0]["B01"]: testa(B,t,nome="NOSSOS ")
print()
for canal in("Literalmente Isso","GianGiu-Eng"):
    for t in("de_proposito","pergunta_tecnica"): testa([c for c in Cc if K[c][0]==canal],t,nome=canal[:12]+" ")
print("plano os dois:",sorted(K[c] for c in A if all(r[c]["plano"] for r in R)),"\nescondido:",sorted(K[c] for c in A if all(r[c]["plano_escondido"] for r in R)),"\nestranha",sorted(K[c] for c in A if all(r[c]["acao_estranha"] for r in R)),"\nsofr",sorted(K[c] for c in A if all(r[c]["sofrimento"] for r in R)))
print([ (K[c],N[K[c]]) for c in B if all(r[c]["plano"] for r in R)],"\n",[(K[c],N[K[c]]) for c in B if all(r[c]["entende_em_5s"] for r in R)],"\n",[(K[c],N[K[c]]) for c in B if all(r[c]["virada_do_fraco"] for r in R)])
