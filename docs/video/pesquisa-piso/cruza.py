import json,statistics as st,numpy as np
K=json.load(open("chave_v.json")); R=[json.load(open(f"cego/{x}.json")) for x in "ab"]
def g(a): return "nossos" if a.startswith("N_") else {"Z":"Zelva","I":"IFNation","J":"Jenny","N":"Jenny","B":"Brasil"}[a[0]]
def m(v):
    o={}
    for r in R:
        x=r[v]; f=x["f"]; n=len(f); d=dict(acontece=100*f.count("A")/n,explica=100*f.count("E")/n,situacao=100*f.count("S")/n,pergunta_convite=100*(f.count("Q")+f.count("C"))/n,explica_ini=100*f[:6].count("E")/min(6,n),seguidas_E=max(map(len,"".join(c if c=="E" else " " for c in f).split() or [""])),prot=x["prot"],meta_s=x["meta_s"],viradas=x["viradas"],causa=x["causa"],aberto=x["aberto"],imagem=x["imagem"])
        for k in d: o.setdefault(k,[]).append(d[k])
    return o
M={v:m(v) for v in K}; G=["Zelva","IFNation","Jenny","Brasil","nossos"]
ig=sum(a==b for v in K for a,b in zip(R[0][v]["f"],R[1][v]["f"]))/sum(len(R[0][v]["f"]) for v in K); print("frases iguais entre leitores",round(ig,2))
print(f"{'':17}"+"".join(f"{x:>16}" for x in G)+"   concordância")
for k in M["V01"]:
    c=np.corrcoef([M[v][k][0] for v in K],[M[v][k][1] for v in K])[0,1]
    print(f"{k:17}"+"".join((lambda L:f"{st.median(L):7.1f} [{min(L):.0f};{max(L):.0f}]".rjust(16))([st.mean(M[v][k]) for v in K if g(K[v])==x]) for x in G)+f"   {c:.2f}")
for v in K:
    if g(K[v])=="nossos": print(K[v],{k:round(st.mean(x)) for k,x in M[v].items()})
B={"PjkYhAcOFLQ":"5,6mi"}
for v in K:
    if g(K[v])=="Brasil": print(K[v],{k:round(st.mean(M[v][k])) for k in("acontece","explica","causa","aberto")})
