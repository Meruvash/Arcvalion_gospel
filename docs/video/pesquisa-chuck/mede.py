"""mede a risada da plateia: som alto sem palavra depois da fala. Uso: python mede.py (lê t/*.json)"""
import json,subprocess,numpy as np
NOME={"sKKvKUbfOQU":("guardanapo",198),"KgjX0nzIFTw":("recrutadora",121),"8gU48gUmoqU":("elevador",61),"oPB2KaBVMZQ":("habilitacao",167),"kYk9WB889Fg":("sogro",308),"GecQwh2iwJY":("catedra",304),"xwdYHde4ZgM":("mae",226),"qglQloYv82Q":("segredos",178),"E7ap_eCWxYI":("piloto-irmaos",300),"N4u611vtThE":("terapia-irmaos",262),"y8fGHC0aicQ":("charlie-terapia",318),"YoLmxZeJDdw":("luminaria",301),"28y1F1mmaUo":("sobrinho",113),"HjAdZPXYThQ":("namorada-mae",293),"2donOR-tMuM":("segunda-opcao",191)}
R=[]; print("cena | dur | 1a risada | risadas/min | palavras entre risadas | palavras da fala que faz rir | risada (s) | maior trecho sem rir (s)")
for i,(n,fim) in NOME.items():
    d=json.load(open(f"t/{i}.json")); x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",d["arq"],"-ac","1","-ar","8000","-f","f32le","-"],capture_output=True).stdout,np.float32)
    db=lambda a,b:20*np.log10(np.sqrt((x[int(a*8000):int(b*8000)]**2).mean()+1e-12))
    W=[(w,a,b,k) for k,s in enumerate(d["s"]) for w,a,b in s["w"] if a<fim]; voz=np.median([db(a,b) for w,a,b,_ in W if b-a>.12]); L=[]; pal=0; fr=0
    for j,(w,a,b,k) in enumerate(W):
        pal+=1; fr+=1; prox=W[j+1][1] if j+1<len(W) else fim; g=prox-b
        if g>.7:
            m=[db(t,t+.2) for t in np.arange(b+.1,prox-.2,.2)] or [-99]; ri=np.sum(np.array(m)>voz-9)*.2
            if ri>=.6: L.append((b,pal,fr,ri)); pal=0
        if w.strip()[-1:] in ".?!" : fr=0 if g>.25 else fr
    t=[l[0] for l in L]; mg=max(np.diff([0]+t+[fim])) if t else fim; r=(n,fim,t[0],60*len(L)/fim,np.median([l[1] for l in L]),np.median([l[2] for l in L]),np.median([l[3] for l in L]),mg); R.append(r); print(" | ".join(str(round(v,1)) if not isinstance(v,str) else v for v in r))
A=np.array([r[1:] for r in R],float); print("mediana",np.round(np.median(A,0),1)); print("faixa 25-75",np.round(np.percentile(A,25,0),1),np.round(np.percentile(A,75,0),1))
