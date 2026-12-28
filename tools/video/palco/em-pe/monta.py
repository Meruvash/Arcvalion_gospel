"""tempo, palavras e bocas a partir das vozes aprovadas (voz/p*.wav). Gera tempo.json, falas_t.json, lip/, seq_L.json, seq_V.json"""
import difflib,json,subprocess,wave,os,sys
from concurrent.futures import ThreadPoolExecutor
F=json.load(open("falas.json")); S=48000
PA={1:.12,2:.18,3:.25,4:.55,5:.2,6:.35,7:.12,8:.55,9:.75,10:.4,11:.35,12:.1,13:.12,14:.1,15:.6,16:.5,17:1.1,18:1.9,19:.7,20:.25,21:.45,22:.75,23:.45,24:.35,25:.9,26:.4,27:.3,28:.9,29:.9,30:.7,31:.5,32:2.35}
def dur(l): w=wave.open(f"voz/p{l}.wav"); return w.getnframes()/S
def stt(l):
    o=f"tmp/t{l}.json"; h=f"{os.path.getsize(f'voz/p{l}.wav')}"
    if os.path.exists(o) and json.load(open(o)).get("_h")==h: return
    d=json.loads(subprocess.check_output(["curl","-s","-H","xi-api-key: dummy","-F","model_id=scribe_v1","-F","language_code=por","-F",f"file=@voz/p{l}.wav","https://api.elevenlabs.io/v1/speech-to-text"])); d["_h"]=h; json.dump(d,open(o,"w"))
def rh(l): subprocess.run(["../rhu/Rhubarb-Lip-Sync-1.14.0-Linux/rhubarb","-q","-r","phonetic","-f","json","--extendedShapes","GHX","-o",f"lip/{l}.json",f"voz/p{l}.wav"],check=True)
I=[f["id"] for f in F]
with ThreadPoolExecutor(2) as e: list(e.map(stt,I))
if "semboca" not in sys.argv:
    with ThreadPoolExecutor(3) as e: list(e.map(rh,[f["id"] for f in F if f["quem"]!="narrador"]))
T,FT,q={},{},0
for f in F:
    l=f["id"]; d=dur(l); PA[l]+=.17; ps=f["texto"].split(); W=[x for x in json.load(open(f"tmp/t{l}.json"))["words"] if x["type"]=="word"]
    if len(W)==len(ps): w=[[p,round(x["start"],2),round(x["end"],2)] for p,x in zip(ps,W)]
    else:
        nz=lambda x:x.lower().strip(".,?!:"); A_=[nz(p) for p in ps]; B_=[nz(x["text"]) for x in W]; w=[None]*len(ps)
        for op,i0,i1,j0,j1 in difflib.SequenceMatcher(None,A_,B_).get_opcodes():
            if op=="equal":
                for i,j in zip(range(i0,i1),range(j0,j1)): w[i]=[ps[i],W[j]["start"],W[j]["end"]]
            elif i1>i0:
                a=W[j0]["start"] if j1>j0 else W[j0-1]["end"]; b=W[j1-1]["end"] if j1>j0 else W[j0]["start"]; tot=sum(len(ps[i])+1 for i in range(i0,i1)); t=a
                for i in range(i0,i1): e=(b-a)*(len(ps[i])+1)/tot; w[i]=[ps[i],round(t,2),round(t+e*.95,2)]; t+=e
    n=int(round((d+PA[l])*24)); T[l]=dict(quem=f["quem"],texto=f["texto"],ini=q,n=n,fala_s=round(d,3)); FT[l]=dict(dur=round(d,3),w=w); q+=n
json.dump(T,open("tempo.json","w"),ensure_ascii=False,indent=0); json.dump(FT,open("falas_t.json","w"),ensure_ascii=False); json.dump([[l,v["ini"],v["n"]] for l,v in T.items()],open("seq_V.json","w")); print("total",q/24,"s"); print({l:round(v["ini"]/24,1) for l,v in T.items()})
