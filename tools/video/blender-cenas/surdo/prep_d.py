"""prepara os desenhos do bloco D: giro da cadeira quadro a quadro, papel carimbado na mão, desfocados e gota. python3 prep_d.py"""
import cv2,numpy as np,os,json,sys
R=lambda n:cv2.imread(f"tx/{n}.png",-1)
ex=lambda n:os.path.exists(f"tx/{n}.png")
S=dict(go_co="co_co",n_balcao="n_cafe")
def pre(i): f=i.astype(np.float32); f[...,:3]*=f[...,3:]/255; return f
def des(f): a=np.maximum(f[...,3:],1e-3)/255; g=f.copy(); g[...,:3]/=a; return np.clip(g,0,255).astype(np.uint8)
def borra(n,novo,s):
    i=R(n if ex(n) else S.get(n,"co_co")); m=int(3*s); f=cv2.copyMakeBorder(pre(i),m,0,m,m,cv2.BORDER_CONSTANT); cv2.imwrite(f"tx/{novo}.png",des(cv2.GaussianBlur(f,(0,0),s)))
borra("go_co","d_go_co",9)
if ex("go_susto"): borra("go_susto","d_go_susto",5)
if ex("so_susto"): borra("so_susto","d_so_susto",5)
# gota de suor a nanquim
g=np.zeros((300,200,4),np.uint8); p=np.array([[100,12]]+[[100+80*np.cos(a),200+80*np.sin(a)] for a in np.linspace(-.35,np.pi+.35,40)],np.int32); cv2.fillPoly(g,[p],(30,20,20,255),cv2.LINE_AA); c=p.mean(0); q=(p-[100,190])*.80+[100,193]; cv2.fillPoly(g,[q.astype(np.int32)],(250,215,150,255),cv2.LINE_AA); cv2.ellipse(g,(72,205),(12,28),15,0,360,(255,255,255,255),-1,cv2.LINE_AA); cv2.imwrite("tx/d_gota.png",g)
# giro
NG=39; FIM=27   # quadros do plano 12c; em FIM assenta em cad_5
def giro():
    C=[pre(R(f"cad_{i}")) for i in range(1,6)] if all(ex(f"cad_{i}") for i in range(1,6)) else [pre(R(n)) for n in("dr_co","dr_tc","dr_pe","dr_tq","dr_fr")]
    H=max(c.shape[0] for c in C); W=int(max(c.shape[1] for c in C)*1.15); K=[]; M=[]
    for c in C:
        o=np.zeros((H,W,4),np.float32); h,w=c.shape[:2]; a=c[...,3]; pe=np.where(a[int(h*.93):].max(0)>128)[0]; cx=w/2; x0=int(round(W/2-cx)); xa=max(0,x0); xb=min(W,x0+w); o[H-h:,xa:xb]=c[:,xa-x0:xb-x0]; K.append(o); u=np.where(o[int(H*.1):int(H*.75),:,3].max(0)>128)[0]; M.append((u.min(),u.max()))
    json.dump(dict(H=H,W=W,M=[[int(a) for a in m] for m in M]),open("tmp/d/giro.json","w"))
    def ang(q):   # 0 a 4, lento no começo, embala, assenta com um leve passar do ponto
        t=min(1,max(0,q/FIM)); t=t**1.25; e=t*t*t*(t*(6*t-15)+10); return 4*e
    X,Y=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
    pesoY=np.clip((H*.93-Y)/(H*.13),0,1); pesoY=pesoY*pesoY*(3-2*pesoY)   # o pé não se mexe
    def leva(i,l,r):   # estica o recorte i para a silhueta ir de l a r (só acima do pé)
        a,b=M[i]; sx=a+(X-l)*(b-a)/(r-l); return cv2.remap(K[i],(X+(sx-X)*pesoY).astype(np.float32),Y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
    for q in range(NG):
        t=ang(q); i=min(3,int(t)); f=t-i; v=abs(ang(q+.5)-ang(q-.5)); 
        if t>=3.995: o=K[4]
        elif t<.005: o=K[0]
        else:
            s=f*f*(3-2*f); l=M[i][0]*(1-s)+M[i+1][0]*s; r=M[i][1]*(1-s)+M[i+1][1]*s; m=float(f>=.5)
            if m<=0: o=leva(i,l,r)
            elif m>=1: o=leva(i+1,l,r)
            else: o=leva(i,l,r)*(1-m)+leva(i+1,l,r)*m
        b=int(v*W*.13*(1.9 if .004<t<3.995 and (int(ang(q-1)+.5)!=int(t+.5) or int(ang(q+1)+.5)!=int(t+.5)) else 1))   # rastro na horizontal, proporcional à velocidade
        if b>=3: o=o*(1-pesoY[...,None])+cv2.blur(o,(b|1,1))*pesoY[...,None]
        cv2.imwrite(f"tx/giro/g{q:02d}.png",des(o))
giro()

# procuração carimbada dentro do papel em branco que ele segura, com os dedos por cima
def sentac():
    if not ex("dr_senta_papel"): return
    from bocas import boca,F,P
    p=R("p_proc_c")[...,:3]; h,w=p.shape[:2]; m=14; p=p[m:h-m,m:w-m]; h,w=p.shape[:2]; o=R("dr_senta_papel"); q=np.float32([[344,452],[720,452],[720,973],[345,973]]); M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),q); H,W=o.shape[:2]
    ss=3; Ms=np.diag([ss,ss,1.])@M; t=cv2.resize(cv2.warpPerspective(p,Ms,(W*ss,H*ss),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE),(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)
    f=o[...,:3].astype(np.int32); cr=((f[...,0]>185)&(f[...,1]>215)&(f[...,2]>230)).astype(np.uint8); re=np.zeros((H,W),np.uint8); re[454:972,346:719]=1; cr*=re; n,l,st,_=cv2.connectedComponentsWithStats(cr); k=(l==1+st[1:,4].argmax()).astype(np.uint8); k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)); a=cv2.GaussianBlur(k.astype(np.float32),(0,0),.7)[...,None]
    pt=P["dr_senta_papel"]; os.makedirs("tx/b",exist_ok=True)
    def grava(i,n): i=i.copy(); i[...,:3]=np.clip(i[...,:3]*(1-a)+t*a,0,255); cv2.imwrite(f"tx/{n}.png",i)
    grava(o,"dr_sentac")
    for x in F:
        for pi in ((0,1) if pt[3] else (0,)): grava(boca(o,pt,x,pi),f"b/dr_sentac_{x}{'p' if pi else ''}")
sentac()

# rastro horizontal para a corrida de câmera da fala 14
def rastro(n,b):
    if not ex(n): return
    i=pre(R(n)); m=b//2+2 if n[:2]!="w_" else 0; f=cv2.copyMakeBorder(i,0,0,m,m,cv2.BORDER_CONSTANT) if m else i; f=cv2.blur(f,(b|1,1),borderType=cv2.BORDER_REFLECT if not m else cv2.BORDER_CONSTANT); f=f[:,m:f.shape[1]-m] if m else f; cv2.imwrite(f"tx/r_{n}.png",des(f))
for n,b in (("go_susto",190),("so_susto",190),("do_novela",170),("w_cart",80),("n_balcao",240)): rastro(n,b)

borra("do_novela","d_do_novela",7); borra("n_balcao","d_n_balcao",8)
# golpista andando: corpo + perna de apoio (A) separados da perna no ar (B), e o ponto do pé de cada uma, para travar o apoio no piso
DIV=[[(292,540),(292,780),(297,850),(304,900)],[(295,540),(295,760),(296,800),(300,880)],[(292.5,540),(292.5,640),(296,780)],[(294,540),(295,800),(303,850),(310,905)],
[(296,540),(296,840),(290,890)],[(294,540),(303.5,600),(309,640),(309,660),(305.5,700),(292,740),(289,800),(287,885)],[(303,540),(303,600),(298,680),(297,720),(297,775)],[(296.5,540),(299,600),(296.5,640),(291.5,680),(291.5,862)]]   # linha que separa as duas pernas em cada desenho
def pernas():
    J=[]
    for i in range(8):
        im=R(f"mv_go_{i}"); H,W=im.shape[:2]; X,Y=np.meshgrid(np.arange(W)+.5,np.arange(H)+.5); dv=np.interp(Y[:,0],[p[1] for p in DIV[i]],[p[0] for p in DIV[i]])[:,None]; yb=DIV[i][-1][1]
        m=((X>dv)&(X<380) if i<4 else (X<dv)&(X>235))&(Y>545)&(Y<yb); B=im.copy(); B[...,3]=B[...,3]*m
        n,l,st,_=cv2.connectedComponentsWithStats((B[...,3]>20).astype(np.uint8)); B[l!=1+st[1:,4].argmax(),3]=0
        A=im.copy(); A[m&(Y>551),3]=0; y2=np.where((B[...,3]>128).any(1))[0].max(); xb=np.where((B[y2-6:y2,:,3]>128).any(0))[0].mean()
        a=(A[...,3]>128); a[:,:236]=0; a[:,380:]=0; ys=np.where(a.any(1))[0].max(); xs=np.where(a[ys-6:ys].any(0))[0].mean(); J.append(dict(W=W,H=H,ap=[float(xs),float(ys)],ar=[float(xb),float(y2)])); cv2.imwrite(f"tx/mv_goA_{i}.png",A); cv2.imwrite(f"tx/mv_goB_{i}.png",B)
    json.dump(J,open("tmp/d/pernas.json","w")); print([(j["ap"],j["ar"]) for j in J])
pernas()
