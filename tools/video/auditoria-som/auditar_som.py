"""auditar_som.py: escuta a narração som por som (fonemas) com DOIS modelos independentes e compara com a pronúncia brasileira.
Uso:  python auditar_som.py falas.json PASTA            audita PASTA/p{id}.wav (falas.json = [{"id","quem","texto"}])
      python auditar_som.py falas.json --candidatas PASTA   ordena PASTA/{id}_{k}.mp3 da melhor para a pior
      python auditar_som.py --prova plantados.json PASTA      prova a régua: e{i} tem de reprovar e c{i} tem de passar
Sai com erro 1 se alguma fala reprovar. Instalação e limites: LEIAME.md. Pasta dos modelos: variável SOM_MODELOS (padrão ./modelos)."""
import os,sys,glob
RAIZ=os.environ.get("SOM_MODELOS",os.path.join(os.path.dirname(os.path.abspath(__file__)),"modelos"))
import json,re,numpy as np,onnxruntime as ort,librosa,espeakng_loader
from phonemizer.backend.espeak.wrapper import EspeakWrapper
EspeakWrapper.set_library(espeakng_loader.get_library_path()); EspeakWrapper.set_data_path(espeakng_loader.get_data_path())
from phonemizer import phonemize
V=json.load(open(RAIZ+"/vocab.json")); I={v:k for k,v in V.items()}; BL=V["<pad>"]
o=ort.SessionOptions(); o.intra_op_num_threads=4; S=ort.InferenceSession(RAIZ+"/model.onnx",o)
def logits(p):
    x,_=librosa.load(p,sr=16000); x=np.concatenate([np.zeros(3200),x,np.zeros(3200)]).astype(np.float32); x=(x-x.mean())/np.sqrt(x.var()+1e-7); z=S.run(None,{S.get_inputs()[0].name:x[None]})[0][0]; z=z-z.max(1,keepdims=True); P=np.exp(z); return P/P.sum(1,keepdims=True)
def ouve(p,P=None):
    P=logits(p) if P is None else P; a=P.argmax(1); R=[]; ant=-1
    for t,k in enumerate(a):
        if k!=ant and k not in(BL,) and k>3: R.append([I[int(k)],t*.02-.2,t*.02-.18,float(P[t,k])])
        elif k==ant and k>3: R[-1][2]=t*.02-.18; R[-1][3]=max(R[-1][3],float(P[t,k]))
        ant=k
    return R
def esperado(t): return re.sub(r"ɾə(?=[^aeiouɐɛɔæʊʏy\s])","ɾ",phonemize([t],language="pt-br",backend="espeak",with_stress=False,preserve_punctuation=False)[0].strip())
import unicodedata
# correções à pronúncia do espeak (ele erra algumas palavras do português)
FIXO={"seca":"seka","espantalho":"espɐ̃taʎu","stj":"ɛsitɛʒɔta","perdi":"peɾdʒi","perdeu":"peɾdeu","perda":"peɾda","cortava":"koɾtava","é":"ɛ","ué":"uɛ","levou":"levou","chuva":"ʃuva","pouco":"pouku","sou":"sou","e":"i","o":"u","os":"us","do":"du","no":"nu","que":"ki","se":"si","de":"dʒi","tem":"tẽi","sim":"sĩ","bônus":"bonus","qualquer":"kuaukɛr","mais":"mais","mas":"mas","dívida":"dʒivida","discreta":"dʒiskrɛta","sexta":"sesta","rural":"xurau","vencer":"vẽser","agrônoma":"aɡronoma","socorro":"sokoxu","onde":"õdʒi","quando":"kuɐ̃du","muito":"mũitu","há":"a","tá":"ta","ne":"ne"}
M=[("tʃ","T"),("dʒ","D"),("ɐ̃ʊ̃","ÃU"),("ɐ̃","Ã"),("ʊ̃","U"),("ũ","UN"),("ĩ","IN"),("ẽ","EN"),("õ","ON"),("ɪ̃","IN"),("oʊ","OU"),("aʊ","AU"),("ʎ","LI"),("lj","LI"),("ɲ","NI"),("ŋ","N"),("ʃ","X"),("ʒ","J"),("ɡ","G"),("g","G"),("ʁ","H"),("χ","H"),("x","H"),("h","H"),("ɾ","R"),("ɹ","R"),("r","R"),("ɻ","R"),("æ","A"),("ɐ","A"),("ə","A"),("ʌ","A"),("ɑ","A"),("ɜ","A"),("a","A"),("ɛ","E"),("e","E"),("ɪ","I"),("i","I"),("y","I"),("j","I"),("ɨ","Y"),("ɔ","O"),("o","O"),("ʊ","U"),("u","U"),("w","U"),("ʉ","U"),("ɯ","U"),("θ","S"),("ð","d"),("β","v"),("ɫ","U")]
def cls(s):
    s=re.sub(r"[ː\d\s'ˈˌ.:]","",s); o=""
    while s:
        for a,b in M:
            if s.startswith(a): o+=b; s=s[len(a):]; break
        else:
            if unicodedata.category(s[0])!="Mn": o+=s[0]
            s=s[1:]
    return re.sub(r"(.)\1+",r"\1",o)
def pal(w):
    k=re.sub(r"[^\w]","",w.lower()); return cls(FIXO[k] if k in FIXO else esperado(k))
VO="AEIOUÃY"
SOT={frozenset("Dd"),frozenset("Tt"),frozenset("sX"),frozenset("IY"),frozenset("EY"),frozenset("zJ")}
LEVE={frozenset(x):c for x,c in(("EI",.1),("OU",.1),("AÃ",.1),("HR",.15),("sz",.15),("TX",.3),("DJ",.3),("mN",.1),("nN",0),("lU",.2),("AE",.35),("UY",.35),("JD",.3),("Hk",.6))}
def sub(a,b):
    if a==b: return 0
    k=frozenset((a,b)); return .08 if k in SOT else LEVE[k] if k in LEVE else .8 if a in VO and b in VO else 1.
def ins(c): return {"I":.12,"U":.12,"Y":.12,"N":.15,"H":.15,"A":.3,"E":.3,"O":.3,"Ã":.3}.get(c,.9)
def dele(E,i):
    x,k,fim=E[i]; a=E[i-1][0] if i else ""; b=E[i+1][0] if i+1<len(E) else ""
    if x=="N": return .45 if b and b not in VO and not fim and a!="Ã" else .05
    if x=="U" and a in "AEO" or x=="I" and a in "AEO": return .1 if a=="O" or fim else .45 if x=="U" and not fim else .15
    if x=="R": return .15 if fim or (b and b not in VO) else .6
    if x=="s" and fim: return .35
    if a==x: return .02
    if fim and x in VO: return .3 if b and b in VO else .45
    if x in "YI": return .3
    return .7 if x in VO else 1.
def avalia(p,texto,R=None):
    ps=texto.split(); E=[]
    for i,w in enumerate(ps): c=pal(w); E+=[(x,i,k==len(c)-1) for k,x in enumerate(c)]
    R=ouve(p) if R is None else R; O=[(x,a,b,f) for f,a,b,pr in R for x in cls(f)]; n,m=len(E),len(O); D=np.zeros((n+1,m+1)); B={}
    for i in range(1,n+1): D[i,0]=D[i-1,0]+dele(E,i-1); B[i,0]="d"
    for j in range(1,m+1): D[0,j]=D[0,j-1]+ins(O[j-1][0]); B[0,j]="i"
    for i in range(1,n+1):
        for j in range(1,m+1): D[i,j],B[i,j]=min((D[i-1,j-1]+sub(E[i-1][0],O[j-1][0]),"s"),(D[i-1,j]+dele(E,i-1),"d"),(D[i,j-1]+ins(O[j-1][0]),"i"))
    i,j=n,m; W=[dict(p=w,e=pal(w),n=0.,o="",s=[],t=[9e9,-1]) for w in ps]
    while i or j:
        b=B[i,j]
        if b=="s":
            x,y=E[i-1][0],O[j-1][0]; w=W[E[i-1][1]]; prox=E[i][0] if i<n else ""; w["n"]+=.1 if x=="s" and y=="J" and prox in list("dDbGmnlvJz") else .15 if x=="Ã" and y in "UO" and w["e"]=="nÃU" else sub(x,y);   # "antej de" e "num tenho" são normais
            w["o"]=y+w["o"]; w["t"]=[min(w["t"][0],O[j-1][1]),max(w["t"][1],O[j-1][2])]; nx=E[i][0] if i<n else ""
            if (x+y) in("Dd","Tt") or (x=="s" and y=="X" and nx and nx not in VO): w["s"].insert(0,x+">"+y)
            i-=1; j-=1
        elif b=="d": W[E[i-1][1]]["n"]+=dele(E,i-1); i-=1
        else: k=E[min(i,n-1)][1] if i==0 or (i<n and not E[i-1][2]) else E[i-1][1]; W[k]["n"]+=ins(O[j-1][0]); W[k]["o"]=O[j-1][0]+W[k]["o"]; j-=1
    for w in W:
        if w["e"]=="nÃU" and w["o"] in("nU","nUN","nO","nON","nÃ","nÃN"): w["n"]=.1     # "num", "nũ": fala corrida normal
    return W
# vogal aberta ou fechada (é/ê, ó/ô): "sêca" (falta de chuva) não é "séca" (verbo). Palavra: vogal certa da sílaba forte.
ABERTA={"seca":"ê","perda":"ê","novo":"ô","nova":"ó","pouco":"ô","foto":"ó","agora":"ó","discreta":"é","bônus":"ô","produtor":"ô","favor":"ô","socorro":"ô","sexta":"ê","prova":"ó","mostra":"ó","consegue":"é","pede":"é","é":"é","ué":"é","qualquer":"é","cadê":"ê","choveu":"ê","perdeu":"ê","levou":"ô","vencer":"ê","roça":"ó","negócio":"ó","jogo":"ô","porco":"ô","corpo":"ô","dono":"ô","hora":"ó","ele":"ê","ela":"é","leva":"é","certo":"é","terra":"é","serra":"é","cerca":"ê","erro":"ê","acordo":"ô","posse":"ó","cobra":"ó","gosto":"ô"}
SOM={"e":"ê","eː":"ê","eɪ":"ê","ɛ":"é","ɛː":"é","o":"ô","oː":"ô","oʊ":"ô","ɔ":"ó","ɔː":"ó"}
def abertura(w,R,t):
    """devolve a troca ("ê>é") se o som forte da palavra saiu com a vogal errada"""
    k=re.sub(r"[^\w]","",w.lower()); c=ABERTA.get(k)
    if not c: return None
    fam="êé" if c in "êé" else "ôó"; L=[(SOM[f],p) for f,a,b,p in R if f in SOM and SOM[f] in fam and t[0]-.03<=a<=t[1]+.03]
    if k in("consegue","levou","favor","produtor","vencer","socorro","agora","choveu","mostra","discreta") : L=L[-1:] if k!="agora" else L[-1:]
    return f"{c}>{L[0][0]}" if L and all(x!=c and p>=.5 for x,p in L) else None
def sotaque(R):
    """marcas de português de Portugal: vogal ɨ e s chiado antes de consoante"""
    s=[f for f,*_ in R]; return sum(f=="ɨ" for f in s)/max(1,sum(cls(f)[:1] in tuple(VO) for f in s if cls(f)))
import torch
from transformers import Wav2Vec2ForCTC
torch.set_num_threads(4); M2=Wav2Vec2ForCTC.from_pretrained(RAIZ+"/xlsr").eval()
def ouve2(p):
    x,_=librosa.load(p,sr=16000); x=np.concatenate([np.zeros(3200),x,np.zeros(3200)]).astype(np.float32); x=(x-x.mean())/np.sqrt(x.var()+1e-7)
    with torch.no_grad(): P=torch.softmax(M2(torch.tensor(x)[None]).logits[0],-1).numpy()
    return ouve(p,P)
def dois(p,t):
    r1,r2=ouve(p),ouve2(p); a,b=avalia(p,t,r1),avalia(p,t,r2); O=[]
    for x,y in zip(a,b):
        v1,v2=abertura(x["p"],r1,x["t"]),abertura(y["p"],r2,y["t"]); e=.9 if v1 and v1==v2 else 0
        O.append(dict(p=x["p"]+(f"({v1})" if e else ""),e=x["e"],o1=x["o"],o2=y["o"],n1=x["n"]+e,n2=y["n"]+e,s=[z for z in x["s"] if z in y["s"]],t=x["t"]))
    return O,r1,r2
def nota(p,t):
    W,_,_=dois(p,t); m=[min(w["n1"],w["n2"]) for w in W]; x,_=librosa.load(p,sr=16000); e=librosa.feature.rms(y=x,frame_length=640,hop_length=160)[0]; db=20*np.log10(e/e.max()+1e-9); v=np.where(db>-40)[0]
    return dict(erro=round(sum(z for z in m if z>=.3),2),pior=round(max(m),2),sot=sum(len(w["s"]) for w in W),dur=round((v[-1]-v[0])/100,2),fim=round(float(db[-3:].mean()),0),pal=[f"{w['p']}[{w['e']}>{w['o1']},{w['o2']}]" for w,z in zip(W,m) if z>=.4],som=[w["p"]+"".join(w["s"]) for w in W if w["s"]])
LIMITE_ERRO,LIMITE_FIM=.40,-32      # soma dos desvios confirmados na fala; som ainda alto no fim = palavra cortada
def linha(i,q,v): r=v["erro"]>=LIMITE_ERRO or v["fim"]>LIMITE_FIM; print(("REPROVA " if r else "ok      ")+f"{i} {q} erro {v['erro']} sotaque {v['sot']} fim {v['fim']:.0f} dB",*v["pal"],*(["sotaque:"+",".join(v["som"])] if v["som"] else [])); return r
if __name__=="__main__":
    a=sys.argv[1:]
    if a[0]=="--prova":
        C=json.load(open(a[1])); bom=falso=0
        for i,(c,e,p) in enumerate(C): x=nota(f"{a[2]}/e{i}.mp3",c); y=nota(f"{a[2]}/c{i}.mp3",c); bom+=any(z.startswith(p) for z in x["pal"]); falso+=bool(y["pal"]); print(i,p,"plantado:",x["pal"],"| certo:",y["pal"])
        print(f"achou {bom} de {len(C)}; alarme em {falso} gravações certas"); sys.exit(bom<.7*len(C))
    F={f["id"]:f for f in json.load(open(a[0]))}
    if a[1]=="--candidatas":
        N={}
        for p in glob.glob(a[2]+"/*_*.mp3"): l=int(os.path.basename(p).split("_")[0]); N.setdefault(l,[]).append((nota(p,F[l]["texto"]),p))
        for l in sorted(N):
            for v,p in sorted(N[l],key=lambda z:z[0]["erro"]+.3*z[0]["sot"])[:3]: print(l,os.path.basename(p),v)
        sys.exit()
    ruim=[l for l,f in F.items() if linha(l,f["quem"],nota(f"{a[1]}/p{l}.wav",f["texto"]))]; print("RESULTADO:","APROVADO" if not ruim else f"REPROVADO nas falas {ruim}"); sys.exit(bool(ruim))
