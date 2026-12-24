import re,json,urllib.request as r,time,sys
t=open("ch.html",encoding="utf8").read(); d=json.loads(re.search(r"var ytInitialData = (\{.*?\});</script>",t,re.S).group(1)); key=re.search(r'"INNERTUBE_API_KEY":"([^"]+)"',t).group(1); ctx=json.loads(re.search(r'"INNERTUBE_CONTEXT":(\{.*?\}),"INNERTUBE_CONTEXT_CLIENT_NAME"',t).group(1))
def w(o,k,L):
    if isinstance(o,dict):
        for a,b in o.items():
            if a==k: L.append(b)
            w(b,k,L)
    elif isinstance(o,list):
        for x in o: w(x,k,L)
    return L
def n(s):
    m=re.search(r", ([\d.,]+|No) ?(thousand|million|billion)? views? - play",s); 
    if not m: return None
    return 0 if m[1]=="No" else int(round(float(m[1].replace(",",""))*{None:1,"thousand":1e3,"million":1e6,"billion":1e9}[m[2]]))
def pega(o):
    R=[]
    for x in w(o,"shortsLockupViewModel",[]):
        s=x["accessibilityText"]; e=w(x["onTap"],"videoId",[])[0]; R.append((e,re.sub(r", (?:[\d.,]+|No) ?(?:thousand|million|billion)? views? - play Short.*","",s,flags=re.S),n(s)))
    return R
V={}; ordem=[]
def add(R):
    k=0
    for i,ti,v in R:
        if i not in V: V[i]=(ti,v); ordem.append(i); k+=1
    return k
add(pega(d))
tok=w([x for x in w(d,"richGridRenderer",[])[0]["contents"] if "continuationItemRenderer" in x],"token",[])[0]; t0=time.time(); pg=0
while tok and time.time()-t0<100:
    q=r.Request(f"https://www.youtube.com/youtubei/v1/browse?key={key}&prettyPrint=false",data=json.dumps({"context":ctx,"continuation":tok}).encode(),headers={"content-type":"application/json"})
    try: o=json.loads(r.urlopen(q,timeout=30).read())
    except Exception as e: print("parou",e); break
    k=add(pega(o)); pg+=1; T=w([x for x in w(o,"continuationItems",[])],"token",[]) and w([x for y in w(o,"continuationItems",[]) for x in y if "continuationItemRenderer" in x],"token",[]); tok=T[-1] if T else None
    if not k: break
    time.sleep(.4)
json.dump([dict(ordem=i,id=x,titulo=V[x][0],views=V[x][1]) for i,x in enumerate(ordem)],open("censo.json","w"),ensure_ascii=False); print(len(ordem),"vídeos",pg,"páginas","fim" if not tok else "resta")
