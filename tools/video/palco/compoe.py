"""junta cena + legenda + acabamento. python3 compoe.py L|V SAIDA_DIR [parte de N]   (V usa só as falas do curto)"""
import sys; from planos import *; from filma import quadro
M=sys.argv[1]; DIR=sys.argv[2]; pa,de=(int(x) for x in sys.argv[3:5]) if len(sys.argv)>4 else (0,1); W,H=(1920,1080) if M=="L" else (1080,1920)
SEQT=json.load(open(f"seq_{M}.json"))      # [[fala, quadro_ini_no_video, n], ...]
COR={"narrador":(255,214,40),"editor":(255,255,255),"gerente":(255,184,112),"produtor":(255,240,200)}
TAM,LARG,YB=(64,1500,985) if M=="L" else (84,930,1500)
FR=set("o a os as e é um uma de do da no na em pra pro que se com mas sua te já tá não nem ele quem dr só seu lá ao os".split())
def larg(ps): return fnt(TAM,800).getlength(" ".join(ps))
def blocos(l):
    """primeiro por frase; frase comprida se divide na vírgula ou no meio, nunca depois de palavra fraca"""
    W_=FT[l]; mx=66 if M=="L" else 40; B=[]
    tx=lambda a:" ".join(W_[j][0] for j in a)
    def parte(a):
        if len(tx(a))<=mx or len(a)<4: B.append(a); return
        def custo(k):
            p=W_[a[k-1]][0]; e,d=len(tx(a[:k])),len(tx(a[k:])); return abs(e-d)-(22 if p[-1] in ",:" else 0)+(60 if p.lower().strip(",") in FR or p.lower() in NUM else 0)+(200 if min(e,d)<9 else 0)
        k=min(range(1,len(a)),key=custo); parte(a[:k]); parte(a[k:])
    a=[]
    for i,x in enumerate(W_):
        a.append(i)
        if x[0][-1] in ".?!:" or i==len(W_)-1: parte(a); a=[]
    return B
NUM={"cento","oitenta","dois","três","sessenta","junta"}
BL={l:blocos(l) for l,_,_ in SEQT}
def legenda(q,l,k):
    t=k/24; W_=FT[l]
    for n,b in enumerate(BL[l]):
        a=W_[b[0]][1]-.04; f=W_[b[-1]][2]+.35; f=min(f,W_[BL[l][n+1][0]][1]-.04) if n+1<len(BL[l]) else f
        if a<=t<f:
            ps=[W_[j][0] for j in b]; L=[ps]
            if larg(ps)>LARG: i=min(range(1,len(ps)),key=lambda i:max(larg(ps[:i]),larg(ps[i:]))+(80 if ps[i-1].lower() in FR or ps[i-1].lower() in NUM else 0)); L=[ps[:i],ps[i:]]
            for r,x in enumerate(L): poe(q,letra(" ".join(x),TAM,COR[T[l]["quem"]],.13),W/2,YB+(r-(len(L)-1)/2)*TAM*1.18,1+.05*max(0,1-(t-a)/.09))
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); VIN=(1-.20*np.clip(np.hypot((xx-W/2)/(W*.70),(yy-H/2)/(H*.70))-.5,0,1)**1.3)[...,None]
if __name__=="__main__":
    os.makedirs(DIR,exist_ok=True); L=[(l,k,i+k) for l,i,n in SEQT for k in range(n)]; L=L[len(L)*pa//de:len(L)*(pa+1)//de]
    for l,k,i in L:
        o=f"{DIR}/{i:05d}.jpg"
        if os.path.exists(o): continue
        q=quadro(l,k,W,H); q[:]=((q-128)*1.06+130)*VIN; legenda(q,l,k); cv2.imwrite(o+".tmp.jpg",np.clip(q,0,255).astype(np.uint8),[1,95]); os.replace(o+".tmp.jpg",o)
    print("ok",pa,len(L))
