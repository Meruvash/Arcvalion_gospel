import re,json
T=json.load(open("tempo.json")); L=[]
for f in("cena_a.py","cena_b.py"):
    for m in re.finditer(r"^@pl\((\d+),\s*([^,]+),\s*([^)]+)\)",open(f).read(),re.M):
        try: a,b=eval(m[2]),eval(m[3])
        except Exception: print("ver",m[0]); continue
        q=T[m[1]]; L.append(dict(fala=int(m[1]),ini=q["ini"]+int(round(a*24)),fim=q["ini"]+(q["n"] if b>=9 else min(q["n"],int(round(b*24))))-1))
L.sort(key=lambda p:p["ini"]); json.dump(L,open("aud/planos.json","w")); print(len(L)); 
for p,q in zip(L,L[1:]):
    if p["fim"]+1!=q["ini"]: print("BURACO",p,q)
