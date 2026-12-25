"""crivo_pronuncia.py: três juízes, nenhum vê o texto. Passa só o que os três aprovam.
1) ouvido de fonemas treinado com fala de brasileiros (UFJF): escreve os SONS, e a régua compara com a pronúncia certa (g2p.py)
2 e 3) dois transcritores (faster-whisper medium e large-v3): têm de ouvir o mesmo texto
Uso: python crivo_pronuncia.py falas.json PASTA      audita PASTA/p{id}.wav; falas.json = [{"id","quem","texto"}]
     python crivo_pronuncia.py --prova plantados.json PASTA     prova a régua com erros plantados"""
import os,json,re,subprocess,numpy as np,torch
from transformers import Wav2Vec2ForCTC
RAIZ=os.environ.get("SOM_MODELOS",os.path.join(os.path.dirname(os.path.abspath(__file__)),"modelos"))
VP=json.load(open(RAIZ+"/ptm/vocab.json")); IP={v:k for k,v in VP.items()}; torch.set_num_threads(4); MP=Wav2Vec2ForCTC.from_pretrained(RAIZ+"/ptm").eval()
def wav(p,v=1.): return np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",p,"-f","f32le","-ac","1","-ar","16000","-"]),np.float32).copy()
def post(p):
    x=wav(p); x=np.concatenate([np.zeros(3200),x,np.zeros(4800)]).astype(np.float32); x=(x-x.mean())/np.sqrt(x.var()+1e-7)
    with torch.no_grad(): return torch.log_softmax(MP(torch.tensor(x)[None]).logits[0],-1).numpy()
def dec(L):
    a=L.argmax(1); o=[]; u=-1
    for t,k in enumerate(a):
        if k!=u and k>3: o.append(IP[int(k)])
        u=k
    return "".join(" " if c=="|" else c for c in o)
from g2p import pal
import sys,glob
TOK=sorted([k for k in VP if len(k)<=2 and not k.startswith("<") and k!="|"],key=len,reverse=True)
def toks(s):
    o=[]; 
    while s:
        if s[0] in "EO": o.append(s[0]); s=s[1:]; continue
        for t in TOK:
            if s.startswith(t): o.append(t); s=s[len(t):]; break
        else: s=s[1:]
    return o
VG=set("aeiouɛɔãẽĩõũEO"); NAS=dict(zip("ãẽĩõũ","aeiou"))
def cs(e,o,fraca,fim_=False):
    if e==o or {e,o} in({"i","j"},{"u","w"},{"w̃","w"},{"j̃","j"}): return 0
    if e=="E": return 0 if o in "eɛ" else 1
    if e=="O": return 0 if o in "oɔ" else 1
    if fraca and {e,o} in({"e","i"},{"o","u"},{"e","ɛ"},{"o","ɔ"}): return .05
    if e in "ɛɔ" and o in "eo": return .45           # o ouvido tende a fechar vogal aberta: sozinho não reprova
    if NAS.get(e)==o: return .6
    if NAS.get(o)==e or {e,o}=={"ɲ","j̃"}: return .15
    if {e,o}=={"s","z"}: return .6 if not fim_ else .1
    if {e,o} in({"s","ʃ"},{"z","ʒ"},{"r","χ"},{"ɲ","n"},{"ʎ","l"},{"t","tʃ"},{"d","dʒ"}): return .5
    return 1
def ci(o,ant,prox):
    if o in("j̃","w̃"): return .05
    if o in("j","w") or (o=="o" and ant=="i" and prox=="w"): return .15
    if o=="i": return .2 if ant and ant not in VG else .6
    if o in VG and (o==ant or o==prox): return .05
    return 1
def cd(e,ant,prox,fim):
    if e in("j̃","w̃"): return .05
    if e in("w","j"): return .7 if not fim else .4
    if e=="χ" and fim: return .1
    if e in VG and (ant==e or prox==e): return .05
    if e in VG and fim and prox in VG: return .2
    return 1
def compara(texto,L):
    ps=texto.split(); E=[]
    for i,w in enumerate(ps):
        q=pal(w); a,_,b=q.partition("ˈ"); t=toks(a)+(toks(b) if b else []); f=len(toks(a)) if b else -1
        for k,x in enumerate(t): E.append((x,i,k==len(t)-1,k!=f and (f>=0 or len(t)<=2)))
    O=toks(dec(L).replace(" ","")); n,m=len(E),len(O); D=np.zeros((n+1,m+1)); B={}
    cdi=lambda i: cd(E[i][0],E[i-1][0] if i else "",E[i+1][0] if i+1<n else "",E[i][2]); cij=lambda j: ci(O[j],O[j-1] if j else "",O[j+1] if j+1<m else "")
    for i in range(1,n+1): D[i,0]=D[i-1,0]+cdi(i-1); B[i,0]="d"
    for j in range(1,m+1): D[0,j]=D[0,j-1]+cij(j-1); B[0,j]="i"
    for i in range(1,n+1):
        for j in range(1,m+1): D[i,j],B[i,j]=min((D[i-1,j-1]+cs(E[i-1][0],O[j-1],E[i-1][3],E[i-1][2]),"s"),(D[i-1,j]+cdi(i-1),"d"),(D[i,j-1]+cij(j-1),"i"))
    W=[[w,0.,""] for w in ps]; i,j=n,m
    while i or j:
        b=B[i,j]
        if b=="s": k=E[i-1][1]; W[k][1]+=cs(E[i-1][0],O[j-1],E[i-1][3],E[i-1][2]); W[k][2]=O[j-1]+W[k][2]; i-=1; j-=1
        elif b=="d": W[E[i-1][1]][1]+=cdi(i-1); i-=1
        else: k=E[max(0,i-1)][1]; W[k][1]+=cij(j-1); W[k][2]=O[j-1]+W[k][2]; j-=1
    return W
def extenso(n):
    """0 a 999 por extenso: o transcritor escreve "180" quando ouve "cento e oitenta" """
    U="zero um dois três quatro cinco seis sete oito nove dez onze doze treze quatorze quinze dezesseis dezessete dezoito dezenove".split(); D="_ _ vinte trinta quarenta cinquenta sessenta setenta oitenta noventa".split(); C="_ cento duzentos trezentos quatrocentos quinhentos seiscentos setecentos oitocentos novecentos".split()
    if n==100: return "cem"
    if n>=100: return C[n//100]+(" e "+extenso(n%100) if n%100 else "")
    return U[n] if n<20 else D[n//10]+(" e "+U[n%10] if n%10 else "")
def mesmo_som(a,b):
    """os dois textos soam iguais? Número em algarismo (até 999) vale o mesmo que por extenso"""
    a,b=(re.sub(r"\b\d{1,3}\b",lambda m:extenso(int(m[0])),x) for x in(a,b))
    IG={"para":"pra","está":"tá","estão":"tão","estava":"tava"}      # o transcritor passa a fala para a escrita formal; o som quem confere é o ouvido de fonemas
    a,b=(re.sub(r"\w+",lambda m:IG.get(m[0].lower(),m[0]),x) for x in(a,b))
    a,b=(re.sub(r"\bpra os\b","pros",re.sub(r"\bpra o\b","pro",re.sub(r"\bpra a\b","pra",x))) for x in(a,b))
    s=lambda t:re.sub(r"(.)\1",r"\1","".join(pal(w).replace("ˈ","") for w in re.sub(r"[^\w\sáéíóúâêôãõàç]"," ",t).split()).replace("E","e").replace("O","o"))
    return s(a)==s(b)
_w={}
def whisper(p,nome):
    if nome not in _w:
        from faster_whisper import WhisperModel; _w[nome]=WhisperModel(nome,device="cpu",compute_type="int8",cpu_threads=4)
    s,_=_w[nome].transcribe(np.concatenate([wav(p),np.zeros(8000,np.float32)]),language="pt",beam_size=5,temperature=0.,condition_on_previous_text=False,vad_filter=False); return " ".join(x.text.strip() for x in s)
def ouvido(p,texto):
    W=compara(texto,post(p)); e=[(w,round(c,2),o) for w,c,o in W if c>=.6]; return round(sum(c for _,c,_ in W if c>=.25),2),e

def julga(p,t):
    s,e=ouvido(p,t); m,l=whisper(p,"medium"),whisper(p,"large-v3"); a,b=mesmo_som(t,m),mesmo_som(t,l)
    return (not e and s<=.8 and (a and b)),dict(sons=dec(post(p)),erros=e,medium=m,large=l)
if __name__=="__main__":
    a=sys.argv[1:]
    if a[0]=="--prova":
        C=json.load(open(a[1])); n=f=0
        for i,(c,e,p) in enumerate(C): x,y=ouvido(f"{a[2]}/e{i}.mp3",c)[1],ouvido(f"{a[2]}/c{i}.mp3",c)[1]; n+=any(w[0]==p for w in x); f+=bool(y); print(i,p,"plantado:",x,"| certo:",y)
        print(f"achou {n} de {len(C)}; alarme em {f} gravações certas"); sys.exit(n<.75*len(C))
    ruim=[]
    for f in json.load(open(a[0])):
        ok,d=julga(f"{a[1]}/p{f['id']}.wav",f["texto"]); print("passou " if ok else "REPROVA",f["id"],f["texto"],"|",d["sons"],"" if ok else d); ok or ruim.append(f["id"])
    print("RESULTADO:","APROVADO" if not ruim else f"REPROVADO nas falas {ruim}"); sys.exit(bool(ruim))
