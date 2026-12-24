"""Composição final: quadros fr/FF_QQQ.png -> f/0000.jpg a 1430.jpg (1080x1920), com legenda, relógio, notas de lei e chicote.
  python3 compoe.py                         tudo, 4 processos (só refaz o que falta ou ficou velho)
  python3 compoe.py 57 60 100-120           só esses quadros do vídeo (refaz sempre)
  python3 compoe.py --de am_a --para tmp/x 57    lê de outra pasta (prévia pequena é ampliada; usa o quadro mais próximo da mesma fala)
  python3 compoe.py --legendas              lista os blocos de legenda com os tempos"""
import cv2,numpy as np,json,sys,os,math,functools,glob
from PIL import Image,ImageDraw,ImageFont
from concurrent.futures import ProcessPoolExecutor
cv2.setNumThreads(1); W,H,FPS=1080,1920,24
T={int(k):v for k,v in json.load(open("tempo.json")).items()}; FT={int(k):v for k,v in json.load(open("falas_t.json")).items()}
SEQ=[(l,k) for l in T for k in range(T[l]["n"])]; INI={l:T[l]["ini"] for l in T}; N=len(SEQ)
assert all(SEQ[INI[l]]==(l,0) for l in T) and N==1431,(N,"tempo.json não fecha")
G=lambda l,s: INI[l]/FPS+s                      # segundo da fala -> segundo do vídeo
CHICOTE={4:1,5:-1,8:1,11:-1,12:1,16:-1}         # só onde muda o lugar
J,C_="../filho/Jost.ttf","../filho/Cinzel.ttf"; PRETO=(20,12,16,255)
COR={"narrador":(255,214,40,255),"editor":(255,255,255,255),"golpista":(255,184,112,255),"produtor":(255,240,200,255)}
NOTA=[(G(2,4.66),G(2,5.5),"Código Civil, art. 661, § 1º"),(G(5,1.7),G(5,3.0),"Lei 8.935/1994, art. 8º"),(G(5,4.0),G(5,5.375),"Código Civil, art. 686"),(G(11,1.6),G(11,3.5),"Código Civil, art. 682, I")]
RELOGIO=[(G(3,3.54),1.3,24,24),(G(5,3.075),.87,24,20),(G(8,.32),1.3,20,16),(G(11,.05),1.3,16,15),(G(12,.04),1.3,15,0)]   # início, duração, de, para
for a,b,_ in NOTA:
    for r in RELOGIO: assert b<=r[0]+1e-6 or a>=r[0]+r[1]-1e-6,("nota e relógio juntos",a,r)
suave=lambda x:(lambda t:t*t*(3-2*t))(min(1,max(0,x)))
mola=lambda x:1 if x>=1 else 1+2.7*(x-1)**3+1.7*(x-1)**2 if x>0 else 0   # passa um pouco do ponto e volta
@functools.lru_cache(None)
def fonte(p,t,w): f=ImageFont.truetype(p,t); f.set_variation_by_axes([w]); return f
def pm(im):                                      # PIL RGBA -> BGRA pré-multiplicado
    o=np.array(im).astype(np.float32)[...,[2,1,0,3]]; o[...,:3]*=o[...,3:]/255; return o
def cola(q,t,cx,cy,e=1,op=1):
    if op<=0 or e<=.02: return q
    if abs(e-1)>.002: t=cv2.resize(t,None,fx=e,fy=e,interpolation=cv2.INTER_AREA if e<1 else cv2.INTER_LINEAR)
    h,w=t.shape[:2]; x,y=int(round(cx-w/2)),int(round(cy-h/2)); x0,y0=max(0,x),max(0,y); x1,y1=min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0: return q
    t=t[y0-y:y1-y,x0-x:x1-x]*op; s=q[y0:y1,x0:x1]; s[:]=s*(1-t[...,3:]/255)+t[...,:3]; return q
@functools.lru_cache(None)
def texto(t,p,tam,w,cor,borda=9,caixa=None):
    f=fonte(p,tam,w); tw=int(f.getlength(t)); mx=borda+(30 if caixa else 24); Wd=tw+2*mx; Hd=int(tam*1.35)+2*borda+(10 if caixa else 0); im=Image.new("RGBA",(Wd,Hd)); q=ImageDraw.Draw(im)
    if caixa: q.rounded_rectangle((0,0,Wd-1,Hd-1),20,fill=caixa)
    q.text((Wd/2,Hd/2),t,font=f,fill=cor,anchor="mm",stroke_width=borda,stroke_fill=PRETO); return pm(im)
# ---------- legenda: blocos curtos, cada palavra entra na hora em que é dita ----------
TAM,PESO,BORDA,LARG,ALT=90,800,11,900,100
FRACA=set("o a os as e é um uma de do da no na em pra pro que se com mas sua te já tá não nem ele quem dr só seu lá".split()); COLA_={("vila","nova"),("dr","pelicioni"),("caminhonete","dele"),("como","comprador"),("mesmo","dia"),("outro","cartório")}
lp=lambda p:p.lower().strip(".,?!:;")
ESP=34   # espaço entre palavras, com folga para o contorno
def larg(ps): return sum(fonte(J,TAM,PESO).getlength(p) for p in ps)+ESP*(len(ps)-1)
def linhas(ps):
    if larg(ps)<=LARG: return [ps]
    c=[(max(larg(ps[:i]),larg(ps[i:]))+(90 if lp(ps[i-1]) in FRACA else 0)+(400 if (lp(ps[i-1]),lp(ps[i])) in COLA_ else 0),i) for i in range(1,len(ps))]; i=min(c)[1]; return [ps[:i],ps[i:]]
def custo(ps,prox):
    n=len(" ".join(ps)); 
    if len(ps)>1 and (n>27 or max(larg(x) for x in linhas(ps))>LARG): return 1e9
    c=(n-19)**2/9+(40 if n<9 else 0)+14
    if prox is not None and ps[-1][-1] not in ".?!,:": c+=10+(45 if lp(ps[-1]) in FRACA else 0)+(200 if (lp(ps[-1]),lp(prox)) in COLA_ else 0)
    for p in ps[:-1]: c+=1e9 if p[-1] in "?!:" or (p[-1]=="." and p!="Dr.") else 22 if p[-1]=="," else 0
    return c
LG=[]
for l in T:
    ps=T[l]["texto"].split(); tm=FT[l]["w"]; assert len(ps)==len(tm),(l,len(ps),len(tm)); n=len(ps); M=[(0,None)]+[None]*n
    for j in range(1,n+1): M[j]=min((M[i][0]+custo(ps[i:j],ps[j] if j<n else None),i) for i in range(max(0,j-7),j))
    ct=[n]
    while ct[-1]: ct.append(M[ct[-1]][1])
    ct=ct[::-1]
    for i,j in zip(ct,ct[1:]): LG.append(dict(l=l,p=ps[i:j],t=[INI[l]+max(0,round(tm[k][1]*FPS-.6)) for k in range(i,j)],fim=INI[l]+math.ceil(tm[j-1][2]*FPS)+11))
for i,b in enumerate(LG): b["a"]=b["t"][0]; f=INI[b["l"]]+T[b["l"]]["n"]; b["b"]=min(b["fim"] if b["l"]!=15 else f,f,LG[i+1]["t"][0] if i+1<len(LG) and LG[i+1]["l"]==b["l"] else f)
CORTES=[p["ini"] for p in json.load(open("aud/planos.json"))]
for b in LG:                                     # a legenda não sobra 1 a 4 quadros no plano seguinte
    for c in CORTES:
        if b["a"]<c-6 and 0<b["b"]-c<=4: b["b"]=c
for i in range(len(LG)-1): assert LG[i]["b"]<=LG[i+1]["a"],LG[i]
def legenda(q,i):
    for b in LG:
        if b["a"]<=i<b["b"]:
            L=linhas(b["p"]); cor=COR[T[b["l"]]["quem"]]; f=fonte(J,TAM,PESO); esp=ESP; k=0
            for n,ps in enumerate(L):
                x=540-larg(ps)/2; y=(1600 if 223<=b['a']<240 else 1545)+(n-(len(L)-1)/2)*ALT
                for p in ps:
                    w=f.getlength(p); d=i-b["t"][k]; k+=1
                    if d>=0: cola(q,texto(p,J,TAM,PESO,cor,BORDA),x+w/2,y,(1.10,1.05,1.0)[min(d,2)])
                    x+=w+esp
    return q
# ---------- relógio de bolso desenhado: ponteiro gira, número corre e salta ao chegar ----------
def mostrador(v,fase):
    S=3; D=236; im=Image.new("RGBA",(D*S,D*S)); q=ImageDraw.Draw(im); c=D*S/2; R=lambda r:(c-r*S,c-r*S,c+r*S,c+r*S); cy=12*S
    def ci(r,**k): b=R(r); q.ellipse((b[0],b[1]+cy,b[2],b[3]+cy),**k)
    q.rounded_rectangle((c-15*S,2*S,c+15*S,34*S),6*S,fill=(226,160,52),outline=PRETO,width=5*S)
    for s in(-1,1): q.ellipse((c+s*62*S-24*S,24*S,c+s*62*S+24*S,72*S),fill=(226,160,52),outline=PRETO,width=5*S)
    ci(101,fill=PRETO); ci(95,fill=(236,172,60)); ci(83,fill=PRETO); ci(79,fill=(255,246,222))
    cor=((70,150,80),(240,130,30),(214,40,34))[fase]; b=R(75)
    if v>.05: q.pieslice((b[0],b[1]+cy,b[2],b[3]+cy),-90,-90+360*v/24,fill=cor+(255,))
    ci(48,fill=(255,246,222))
    for k in range(12):
        a=k*math.pi/6; r0=(60 if k%3 else 54)*S; q.line([(c+math.sin(a)*r0,c+cy-math.cos(a)*r0),(c+math.sin(a)*74*S,c+cy-math.cos(a)*74*S)],fill=PRETO,width=(4 if k%3 else 7)*S)
    for a,r,w in((v/24*2*math.pi,66,9),(v/8*2*math.pi,40,11)):
        p=[(c-math.sin(a)*12*S,c+cy+math.cos(a)*12*S),(c+math.sin(a)*r*S,c+cy-math.cos(a)*r*S)]; q.line(p,fill=PRETO,width=w*S)
    ci(10,fill=(214,40,34),outline=PRETO,width=4*S); return pm(im.resize((D,D),Image.LANCZOS))
def relogio(q,s):
    for a,dur,de,pa in RELOGIO:
        t=s-a+1e-6
        if not 0<=t<dur: continue
        op=min(1,(dur-t)/.10); ent=mola((t+.04)/.22); ch=(.48 if dur>1 else .32) if de!=pa else .20; g=suave((t-ch*.25)/(ch*.75)); v=de+(pa-de)*g
        salto=1+.16*math.exp(-(t-ch)*9)*abs(math.cos((t-ch)*16)) if t>=ch else 1; n=int(round(v)); fim=pa==0 and t>=ch; n=max(n,2)
        fase=2 if n<=16 else 1 if n<=20 else 0; cor=((255,244,214,255),(255,178,60,255),(255,92,70,255))[fase]
        A=texto("ACABOU" if fim else "FALTAM",J,56,800,(255,255,255,255),9); B=texto("O TEMPO" if fim else f"{n} HORAS" if n!=1 else "1 HORA",J,98,900,cor,12)
        tr=math.sin(t*70)*5*math.exp(-max(0,t-ch)*7) if t>=ch else math.sin(t*70)*2
        xt=650; cola(q,A,xt,150-(1-ent)*60,1,op); cola(q,B,xt,242-(1-ent)*60,ent*salto*(1 if t>=ch else .94),op)
        m=mostrador(v,fase); M=cv2.getRotationMatrix2D((118,118),tr,1); m=cv2.warpAffine(m,M,(236,236),flags=cv2.INTER_LINEAR); cola(q,m,222,212-(1-ent)*60,ent*(1+(salto-1)*.5),op)
    return q
def nota(q,s):
    for a,b,t in NOTA:
        if a<=s<b: e=min(1,(s-a+.03)/.16,(b-s)/.10); q=cola(q,texto(t,J,44,700,(255,244,224,255),0,(24,14,20,226)),540,268-(1-e)*14,1,e)
    return q
# ---------- anotação da fala 9: um bilhete em que o nome vai sendo escrito ----------
@functools.lru_cache(None)
def bilhete():
    w,h=860,150; im=Image.new("RGBA",(w,h)); q=ImageDraw.Draw(im); rg=np.random.default_rng(4); up=[(x,8+rg.integers(0,5)) for x in range(8,w-8,22)]; dn=[(x,h-10-rg.integers(0,7)) for x in range(w-10,8,-22)]
    q.polygon([(x+5,y+7) for x,y in up+dn],fill=(20,12,16,120)); q.polygon(up+dn,fill=(255,243,206,255)); q.line(up+dn+[up[0]],fill=PRETO,width=5,joint="curve"); q.line([(30,h-34),(w-32,h-34)],fill=(150,176,214,255),width=3); base=pm(im)
    tx=Image.new("RGBA",(w,h)); d=ImageDraw.Draw(tx); d.text((w/2,h/2-2),"OSMAR · VILA NOVA",font=fonte(J,74,700),fill=(30,48,128,255),anchor="mm"); f=fonte(J,74,700); x0=w/2-f.getlength("OSMAR · VILA NOVA")/2
    tx=tx.transform((w,h),Image.AFFINE,(1,.14,-.14*h/2,0,1,0),Image.BICUBIC); return base,pm(tx),x0,x0+f.getlength("OSMAR"),x0+f.getlength("OSMAR · "),w-x0
def letreiro(q,l,k):
    t=k/FPS-2.50
    if l!=9 or t<-1e-6: return q
    base,tx,x0,x1,x2,x3=bilhete(); x=x0+(x1-x0)*suave(t/.36) if t<.48 else x2+(x3-x2)*min(1,(t-.48)/.50); m=base.copy(); r=np.clip((x+12-np.arange(m.shape[1]))/6,0,1)[None,:,None].astype(np.float32); z=tx*r; m=m*(1-z[...,3:]/255)+z
    y0=80; Q=np.zeros((m.shape[0]+2*y0,m.shape[1]+140,4),np.float32); Q[y0:-y0,70:-70]=m
    if t<1.05:
        im=Image.new("RGBA",(Q.shape[1],Q.shape[0])); d=ImageDraw.Draw(im); px,py=x+76,y0+98+(math.sin(t*60)*20 if t<.98 else 0); u=np.array((.62,-.785)); n=np.array((.785,.62)); P=lambda a,b:tuple(np.array((px,py))+u*a+n*b)
        d.polygon([P(0,0),P(26,-11),P(26,11)],fill=(240,205,160),outline=PRETO); d.polygon([P(0,0),P(10,-4),P(10,4)],fill=PRETO); d.polygon([P(26,-11),P(118,-11),P(118,11),P(26,11)],fill=(236,150,40)); d.line([P(0,0),P(26,-11),P(118,-11),P(118,11),P(26,11),P(0,0)],fill=PRETO,width=5,joint="curve"); d.line([P(26,-11),P(26,11)],fill=PRETO,width=4); p=pm(im); Q=Q*(1-p[...,3:]/255)+p
    Q=cv2.warpAffine(Q,cv2.getRotationMatrix2D((Q.shape[1]/2,Q.shape[0]/2),1.6,1),(Q.shape[1],Q.shape[0]),flags=cv2.INTER_LINEAR); e=mola((t+.05)/.2); return cola(q,Q,540,1290,.6+.4*e,min(1,(t+.05)/.1))
def assina(q,l,k):
    t=k/FPS
    if l==16 and .14<=t<1.6: e=suave((t-.10)/.22); o=min(e,(1.6-t)/.12,1); cola(q,texto("Dr. Pelicioni",C_,104,800,(255,214,70,255),10),540,188,1.08-.08*e,o); cola(q,texto("advogado",J,54,700,(255,250,238,255),8),540,282,1,min(o,suave((t-.24)/.2)))
    return q
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); VIN=(1-.20*np.clip(np.hypot((xx-540)/760,(yy-960)/1250)-.45,0,1)**1.3)[...,None]
DE,PARA,PERTO="fr","f",False
def arq(l,k):
    p=f"{DE}/{l:02d}_{k:03d}.png"
    if PERTO and not os.path.exists(p):
        c=glob.glob(f"{DE}/{l:02d}_*.png"); p=min(c,key=lambda x:abs(int(x[-7:-4])-k)) if c else p
    return p
def quadro(i):
    l,k=SEQ[i]; q=cv2.imread(arq(l,k)); assert q is not None,f"não abriu {arq(l,k)}"
    if q.shape[:2]!=(H,W): q=cv2.resize(q,(W,H),interpolation=cv2.INTER_CUBIC)
    q=q.astype(np.float32)
    for l2,dx in CHICOTE.items():
        c=INI[l2]
        if -3<=i-c<3: t=(i-c+3.5)/7; e=suave(t); s=int(W*(e if i<c else e-1))*dx; q=cv2.warpAffine(q,np.float32([[1,0,-s],[0,1,0]]),(W,H),borderMode=cv2.BORDER_REFLECT_101); q=cv2.blur(q,(int(260*math.sin(math.pi*t))|1,1))
    q=((q-128)*1.05+129)*VIN; s=i/FPS
    q=letreiro(q,l,k); q=legenda(q,i); q=relogio(q,s); q=nota(q,s); q=assina(q,l,k)
    d=f"{PARA}/{i:04d}.jpg"; cv2.imwrite(d+".tmp.jpg",np.clip(q,0,255).astype(np.uint8),[1,96]); os.replace(d+".tmp.jpg",d)
if __name__=="__main__":
    A=sys.argv[1:]
    if "--legendas" in A:
        for b in LG: print(f"{b['l']:2d} {b['a']/FPS:6.2f} a {b['b']/FPS:6.2f}  "+" / ".join(" ".join(x) for x in linhas(b["p"])))
        sys.exit()
    for o in("--de","--para"):
        if o in A: v=A[A.index(o)+1]; del A[A.index(o):A.index(o)+2]; DE,PARA,PERTO=(v,PARA,True) if o=="--de" else (DE,v,PERTO)
    os.makedirs(PARA,exist_ok=True); L=[]
    for x in A: a,_,b=x.partition("-"); L+=range(int(a),int(b or a)+1)
    if not L:
        falta=[f"{l:02d}_{k:03d}" for l,k in SEQ if not os.path.exists(arq(l,k))]
        if falta: print("FALTAM",len(falta),"quadros em",DE,falta[:12])
        me=os.path.getmtime(__file__); fr=set(falta); velho=lambda i:(lambda d:not os.path.exists(d) or os.path.getmtime(d)<max(me,os.path.getmtime(arq(*SEQ[i]))))(f"{PARA}/{i:04d}.jpg"); L=[i for i in range(N) if "%02d_%03d"%SEQ[i] not in fr and velho(i)]
    with ProcessPoolExecutor(4) as ex: list(ex.map(quadro,L,chunksize=4))
    print("ok",len(L),"quadros em",PARA,"| no total",len([x for x in os.listdir(PARA) if len(x)==8]),"de",N)
