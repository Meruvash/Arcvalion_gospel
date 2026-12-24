from base import *
import cv2,numpy as np
random.seed(2412); S.sort(key=lambda x:x["ordem"]); n=len(S); A=[]
for b in range(4):
    B=sorted(S[b*n//4:(b+1)*n//4],key=lambda x:x["outlier"]); m=len(B); k=m//3
    # terços do bloco; dentro deles, sorteio nas pontas e no miolo para separar bem os grupos
    for g,(i,j) in dict(baixo=(0,int(m*.28)),medio=(int(m*.36),int(m*.64)),alto=(int(m*.72),m)).items():
        for x in random.sample(B[i:j],7): x["grupo"]=g; x["epoca"]=b; A.append(x)
random.shuffle(A)
for q,x in enumerate(A): x["cod"]=f"J{q+1:02d}"
json.dump(A,open("amostra.json","w"),ensure_ascii=False,indent=1)
def g(x):
    L=[cv2.resize(cv2.imread(f"f0/{x['id']}.jpg"),(405,720))]
    for k in (1,2,3):
        try:
            b=np.frombuffer(r.urlopen(f"https://i.ytimg.com/vi/{x['id']}/hq{k}.jpg",timeout=20).read(),np.uint8); i=cv2.imdecode(b,1); cv2.imwrite(f"folha/{x['cod']}_{k}.png",i); L.append(cv2.resize(i,None,fx=720/i.shape[0],fy=720/i.shape[0])[:, :][:, (lambda w:slice(max(0,w//2-203),w//2+202))(int(i.shape[1]*720/i.shape[0]))])
        except Exception as e: L.append(np.zeros((720,405,3),np.uint8))
    cv2.imwrite(f"folha/{x['cod']}.jpg",np.hstack([cv2.copyMakeBorder(a,0,0,0,8,0) for a in L]))
with cf.ThreadPoolExecutor(6) as ex: list(ex.map(g,A))
for a in range(3): json.dump([dict(cod=x["cod"],id=x["id"],titulo=re.sub(r"#\w+","",x["titulo"]).strip(),folha=f"{os.getcwd()}/folha/{x['cod']}.jpg") for x in A[a*28:(a+1)*28]],open(f"cod/lote{a+1}.json","w"),ensure_ascii=False,indent=0)
for g_ in("baixo","medio","alto"): v=[x["outlier"] for x in A if x["grupo"]==g_]; print(g_,len(v),round(st.median(v),2),round(min(v),2),round(max(v),2),"ads",sum(x["ad"] for x in A if x["grupo"]==g_))
