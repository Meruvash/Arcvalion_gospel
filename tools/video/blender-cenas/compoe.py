import cv2,numpy as np,json,sys,os,re,math,functools
from PIL import Image,ImageDraw,ImageFont
from concurrent.futures import ProcessPoolExecutor
from v4 import d
cv2.setNumThreads(1); V=sys.argv[1]; W,H=1080,1920; T=json.load(open("tempo.json"))[V]; FT=json.load(open("falas_t.json")); TX={x["id"]:x["texto"] for x in d}; QM={x["id"]:x["quem"] for x in d}
SEQ=[(l,k) for l,q in T for k in range(q)]; INI={}; a=0
for l,q in T: INI[l]=a; a+=q
N=len(SEQ); CORTE=[INI[l] for l,_ in T]
CHICOTE={5:1,7:-1,9:1,12:1,14:-1,16:1,20:-1,21:1,27:1,29:1}   # linhas que entram com chicote de câmera
@functools.lru_cache(None)
def fonte(p,t,w): f=ImageFont.truetype(p,t); f.set_variation_by_axes([w]); return f
@functools.lru_cache(None)
def texto(t,p,tam,w,cor,borda=9,caixa=None):
    f=fonte(p,tam,w); L=t.split("\n"); dm=ImageDraw.Draw(Image.new("RGBA",(4,4))); ws=[dm.textlength(x,font=f) for x in L]; lh=int(tam*1.22); Wd=int(max(ws))+borda*2+70; Hd=lh*len(L)+borda*2+30; im=Image.new("RGBA",(Wd,Hd),(0,0,0,0)); q=ImageDraw.Draw(im)
    if caixa: q.rounded_rectangle((0,0,Wd-1,Hd-1),26,fill=caixa)
    for i,x in enumerate(L): q.text((Wd/2,15+borda+lh*(i+.5)),x,font=f,fill=cor,anchor="mm",stroke_width=borda,stroke_fill=(20,12,16,255))
    o=np.array(im).astype(np.float32)[...,[2,1,0,3]]; o[...,:3]*=o[...,3:]/255; return o
def cola(q,t,cx,cy,e=1,op=1):
    if e!=1: t=cv2.resize(t,None,fx=e,fy=e,interpolation=cv2.INTER_AREA if e<1 else cv2.INTER_CUBIC)
    h,w=t.shape[:2]; x,y=int(cx-w/2),int(cy-h/2); x0,y0=max(0,x),max(0,y); x1,y1=min(W,x+w),min(H,y+h); t=t[y0-y:y1-y,x0-x:x1-x]*op; s=q[y0:y1,x0:x1]; s[:]=s*(1-t[...,3:]/255)+t[...,:3]; return q
J,C_="../filho/Jost.ttf","../filho/Cinzel.ttf"
LG=[]
for l,q in T:
    tk=TX[l].split(); w=[x for x in FT[str(l)]["w"]]
    if l==1: w=[x for x in w if x[0].lower()!="a"]
    assert len(tk)==len(w),(l,len(tk),len(w)); P=[[]]
    for p,x in zip(tk,w):
        P[-1].append((p,x[1]))
        if p[-1] in ".?!,:;…" and p!="Dr.": P.append([])
    for f in [p for p in P if p]:
        n=math.ceil(len(" ".join(y for y,_ in f))/21); import itertools; tam=lambda c:len(" ".join(y for y,_ in c))
        r=min((([f[a:b] for a,b in zip((0,)+ct,ct+(len(f),))]) for ct in itertools.combinations(range(1,len(f)),n-1)),key=lambda r:(max(tam(c) for c in r),-min(tam(c) for c in r)))
        for c in r: LG.append([INI[l]+c[0][1]*24," ".join(y for y,_ in c),l])
for i in range(len(LG)): LG[i].append(min(N,LG[i+1][0]) if i+1<len(LG) else N)
COR={"narrador":(255,214,40,255),"editor":(255,255,255,255)}
NOTA={11:("Lei 12.651/2012, art. 2º, § 2º",.4),12:("Código Civil, arts. 1.419 e 1.475",.5),13:("Código Tributário, art. 130",.5),18:("5 anos, sem ninguém reclamar,\naté 50 hectares e sem ter outro imóvel\n(Código Civil, arts. 1.208 e 1.239)",1.1),19:("Consulta de embargos: gov.br/ibama",1.6)}
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); VIN=(1-.20*np.clip(np.hypot((xx-540)/760,(yy-960)/1250)-.45,0,1)**1.3)[...,None]
def arq(l,k): return f"fr/{l:02d}_{k:03d}.png"
def quadro(i):
    l,k=SEQ[i]; q=cv2.imread(arq(l,k))[...,:3].astype(np.float32)
    for l2,q2 in T:
        dx=CHICOTE.get(l2); c=INI[l2]
        if dx and c>0 and -3<=i-c<3:
            t=(i-c+3.5)/7; e=t*t*(3-2*t); s=int(W*(e if i<c else e-1))*dx; q=cv2.warpAffine(q,np.float32([[1,0,-s],[0,1,0]]),(W,H),borderMode=cv2.BORDER_REFLECT_101); b=int(260*math.sin(math.pi*t))|1; q=cv2.blur(q,(b,1))
    q=(q-128)*1.05+128+1; q*=VIN
    s=i/24
    for a,t,l2,b in LG:
        if a-1<=i<(b-1 if b<N else b): e=min(1,(i-a+1.5)/3); q=cola(q,texto(t,J,86,800,COR.get(QM[l2],(255,190,120,255)),10),540,(1325 if l2==19 and 'embargo' in t else 1545),.92+.08*e,e)
    if l in NOTA:
        t,t0=NOTA[l]; e=min(1,max(0,(k/24-t0)/.18)); 
        if e>0: q=cola(q,texto(t,J,44 if l==18 else 42,700,(255,244,224,255),3,(24,14,20,215)),540,(205 if l==18 else 195)-(1-e)*20,1,e)
    if l==33:
        e=min(1,max(0,(k/24-.15)/.25)); 
        if e>0: q=cola(q,texto("Dr. Pelicioni",C_,96,800,(255,214,70,255),8),540,215,1.1-.1*e,e)
    os.makedirs(f"f_{V}",exist_ok=True); cv2.imwrite(f"f_{V}/{i:04d}.jpg",np.clip(q,0,255).astype(np.uint8),[1,96])
if __name__=="__main__":
    if len(sys.argv)>2: A=[int(x) for x in sys.argv[2:]]
    else: A=[i for i in range(N) if not os.path.exists(f"f_{V}/{i:04d}.jpg")]
    with ProcessPoolExecutor(4) as ex: list(ex.map(quadro,A,chunksize=4))
    print(V,N,N/24)
