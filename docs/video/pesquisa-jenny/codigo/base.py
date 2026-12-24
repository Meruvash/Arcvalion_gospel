import json,re,statistics as st,random,collections,concurrent.futures as cf,urllib.request as r,os
C=json.load(open("censo.json"))
def norm(t):
    t=re.sub(r"#\w+|@\S+|[^\x00-\x7f]","",t.replace("’","'")).lower(); t=re.sub(r"\(.*?\)|ep\.?\s?\d+|pt\.?\s?\d+","",t); return re.sub(r"[^a-z0-9$ ]","",t).strip()
F=re.compile(r"subscribe|10m family|like to lock|wait for it|who can relate|behind the scenes|happy birthday|only trading|bitcoin|crypto|helium|nft|metaverse|gambling|blooper",re.I)
def historia(x):
    t=re.sub(r"^#(ad|sponsored)\s*","",x["titulo"],flags=re.I).strip(); return bool(x["views"]) and not F.search(t) and bool(re.match(r"[A-Z$0-9]",t)) and len(t.split())>=2
S=[x for x in C if 3911<=x["ordem"]<=4139 and historia(x)]; o={x["id"]:x for x in S}
for x in S:
    v=sorted((abs(y["ordem"]-x["ordem"]),y["views"]) for y in S if y["id"]!=x["id"] and norm(y["titulo"])!=norm(x["titulo"]))[:30]; x["ref"]=st.median(a for _,a in v); x["outlier"]=x["views"]/x["ref"]; x["ad"]=int(bool(re.search(r"#ad\b|#sponsored|partner|hostedby",x["titulo"],re.I)))
P=collections.defaultdict(list)
for x in C:
    if x["ordem"]>=3000 and x["views"] and not F.search(x["titulo"]) and len(norm(x["titulo"]))>7: P[norm(x["titulo"])].append(x)
P={k:v for k,v in P.items() if len(v)>1}
if __name__=="__main__":
    print("histórias",len(S),"títulos repetidos",len(P),sum(map(len,P.values())))
    ids={x["id"] for x in S}|{x["id"] for v in P.values() for x in v}
    def g(i):
        p=f"f0/{i}.jpg"
        if not os.path.exists(p):
            try: open(p,"wb").write(r.urlopen(f"https://i.ytimg.com/vi/{i}/frame0.jpg",timeout=20).read())
            except Exception as e: return i,str(e)
    with cf.ThreadPoolExecutor(6) as ex: print([e for e in ex.map(g,ids) if e][:5],len(ids))
    q=sorted(x["outlier"] for x in S); print("outlier quartis",[round(q[int(len(q)*k)],2) for k in (.1,.25,.5,.75,.9)],max(q))
