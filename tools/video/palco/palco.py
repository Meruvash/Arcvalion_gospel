"""Palco 2.5D sem Blender: pintura de fundo projetada no chão e no horizonte, recortes em pé com paralaxe exata, sombra, boca, cabeça rígida.
Unidades em metros. Chão em y=0; personagens em z=0 (perto) a z=8 (fundo). Câmera: x, alvo y, h = metros visíveis na vertical no plano z=0."""
import cv2,numpy as np,json,os,math,functools
cv2.setNumThreads(1); D=6.; ZB=18.; OLHO=1.45
s_,c_=math.sin,math.cos
lerp=lambda a,b,k:a+(b-a)*k
def ez(x): x=min(1,max(0,x)); return x*x*(3-2*x)
def out(x): x=min(1,max(0,x)); return 1-(1-x)**3
def mola(x): return 1 if x>=1 else 1+2.7*(x-1)**3+1.7*(x-1)**2 if x>0 else 0
def golpe(t,W,a=1,d=.16):
    v=0
    for w in W: x=t-w+.06; v=max(v,(ez(x/.12) if x<.12 else math.exp(-(x-.12)/d/1.6)) if x>0 else 0)
    return a*v
@functools.lru_cache(160)
def tex(n):
    im=cv2.imread(f"tx/{n}.png",cv2.IMREAD_UNCHANGED); assert im is not None,n
    if im.shape[2]==3: im=np.dstack([im,np.full(im.shape[:2],255,np.uint8)])
    return im
@functools.lru_cache(64)
def premul(n,modo=""):
    im=tex(n).astype(np.float32); a=im[...,3:]/255; c=im[...,:3]
    if modo=="gelo":                                  # congelado: azul-gelo, com brilho nas partes claras
        l=(c*np.array([.11,.59,.30],np.float32)).sum(2,keepdims=True)/255; g=np.array([255,214,150],np.float32)*(.25+.85*l)+l**3*60; c=np.clip(c*.22+g*.78,0,255)
    return np.dstack([c*a,im[...,3:]]).astype(np.float32)
_sm=lambda t:(lambda u:u*u*(3-2*u))(np.clip(t,0,1))
CAB=json.load(open("cab.json")) if os.path.exists("cab.json") else {}      # nome: [queixo y0, colarinho y1, junta x, junta y, (x0,x1 separa a mão)]
def gira_cabeca(im,n,a):
    """cabeça rígida, só o pescoço cede"""
    c=CAB.get(n.split("/")[-1].rsplit("_",1)[0] if n.startswith("b/") else n)
    if not c or abs(a)<1e-3: return im
    y0,y1,jx,jy=c[:4]; h,w=im.shape[:2]; Hh=min(h,int(y1)+30); Y,X=np.mgrid[0:Hh,0:w].astype(np.float32); W=_sm((y1-Y)/(y1-y0))
    if len(c)>4: W=W*_sm((X-c[4])/(c[5]-c[4]))
    A=-a*W; x,y=X-jx,Y-jy; o=im.copy(); p=60; src=cv2.copyMakeBorder(im,p,0,p,p,cv2.BORDER_CONSTANT); o[:Hh]=cv2.remap(src,(jx+x*np.cos(A)-y*np.sin(A)+p).astype(np.float32),(jy+x*np.sin(A)+y*np.cos(A)+p).astype(np.float32),cv2.INTER_LINEAR); return o
class Fundo:
    def __init__(s,n,hor,esc=1.0,luz=1.):
        """hor = altura do horizonte na pintura (0 = topo)"""
        im=tex(n)[...,:3]; s.im=cv2.copyMakeBorder(im,0,300,900,900,cv2.BORDER_REFLECT_101).astype(np.float32)*luz; s.h,s.w=im.shape[:2]; s.f0=s.h*D/4.9*esc; s.vh=hor*s.h; s.uc=s.w/2+900
    def desenha(s,C):
        W,H,f=C.W,C.H,C.f; A=H/2-f*(C.cy-C.ty)/D; wb=1/(D+ZB); r=s.f0/f
        # u0 = uc + f0*((u-W/2)/f + cx*w), v0 = vh + f0*OLHO*w ; w=(v-A)/(f*cy)
        v=np.arange(H,dtype=np.float32); w=np.maximum((v-A)/(f*C.cy),wb); vb=A+f*C.cy*wb
        v0=np.where(v>=vb,s.vh+s.f0*OLHO*w,s.vh+s.f0*OLHO*wb+(v-vb)*r); u=np.arange(W,dtype=np.float32)
        mx=(s.uc+r*(u-W/2))[None,:]+(s.f0*C.cx*w)[:,None]; my=np.repeat(v0[:,None],W,1)
        return cv2.remap(s.im,mx.astype(np.float32),my.astype(np.float32),cv2.INTER_LINEAR if r<1.4 else cv2.INTER_AREA,borderMode=cv2.BORDER_REFLECT_101)
class Cam:
    def __init__(s,W,H,cx,ty,h,cy=None,rol=0.): s.W,s.H,s.cx,s.ty,s.h,s.cy,s.rol=W,H,cx,ty,h,cy or OLHO,rol; s.f=H*D/h
    def ponto(s,x,y,z): w=1/(D+z); return s.W/2+s.f*(x-s.cx)*w, s.H/2-s.f*(s.cy-s.ty)/D+s.f*(s.cy-y)*w, s.f*w
def cola(q,t,M,dst):
    """t pré-multiplicado, M = afim fonte->tela"""
    H,W=q.shape[:2]; h,w=t.shape[:2]; P=M@np.array([[0,w,w,0],[0,0,h,h],[1,1,1,1]],np.float64); x0,x1=max(0,int(P[0].min())-1),min(W,int(P[0].max())+2); y0,y1=max(0,int(P[1].min())-1),min(H,int(P[1].max())+2)
    if x1<=x0 or y1<=y0: return
    e=math.hypot(M[0,0],M[1,0])
    if e<.5:                                         # redução grande: diminui antes para não serrilhar
        k=max(1,int(1/e)); t=cv2.resize(t,(w//k,h//k),interpolation=cv2.INTER_AREA); M=M@np.diag([w/(w//k),h/(h//k),1.])
    N=M.copy(); N[0,2]-=x0; N[1,2]-=y0; r=cv2.warpAffine(t,N[:2],(x1-x0,y1-y0),flags=cv2.INTER_CUBIC if e>1.05 else cv2.INTER_LINEAR); a=np.clip(r[...,3:]/255,0,1)*dst; s=q[y0:y1,x0:x1]; s[:]=s*(1-a)+np.clip(r[...,:3],0,255)*dst
def sombra(q,C,x,z,larg,op=.42,dx=.12):
    u,v,e=C.ponto(x+dx,0,z); a,b=larg*e/2,min(larg*.13,.13+.02*larg)*e; v-=b*.25
    x0,x1=int(max(0,u-a*1.5)),int(min(C.W,u+a*1.5)); y0,y1=int(max(0,v-b*2)),int(min(C.H,v+b*2))
    if x1<=x0 or y1<=y0: return
    Y,X=np.mgrid[y0:y1,x0:x1].astype(np.float32); d=((X-u)/a)**2+((Y-v)/b)**2; m=np.clip(1.25-d,0,1)[...,None]*op; s=q[y0:y1,x0:x1]; s[:]=s*(1-m)+np.array([28,16,40],np.float32)*m
LIPS={}
def forma(l,t):
    if l not in LIPS: LIPS[l]=json.load(open(f"lip/{l}.json"))["mouthCues"]
    f="X"
    for c in LIPS[l]:
        if c["start"]<=t+.035: f=c["value"]
    return f
def ator(q,C,n,x,z,alt,fala=None,t=0,rol=0,sx=1,sy=1,dy=0,cab=0,modo="",espelho=False,op=1,sombra_=1,vida=0.,larg=None,ax=.5):
    """n = desenho; alt = altura do desenho em metros; fala = nº da fala (mexe a boca); cab = giro da cabeça em rad; vida = semente da respiração"""
    base=n
    if fala is not None and os.path.exists(f"tx/b/{n}_X.png"):
        f=forma(fala,t); p="p" if os.path.exists(f"tx/b/{n}_Xp.png") and (t+fala*.7)%2.3<.125 else ""; base=f"b/{n}_{f}{p}"; a={"D":1,"C":.7,"E":.7,"H":.7,"B":.3}.get(f,0); sy*=1+.0045*a
    elif vida and os.path.exists(f"tx/b/{n}_Xp.png") and modo=="" and (t+vida*1.7)%3.1<.125: base=f"b/{n}_Xp"
    if vida and modo=="": sy*=1+.004*s_(t*2.6+vida); rol+=.006*s_(t*1.7+vida*2)
    im=premul(base,modo); im=gira_cabeca(im,base,cab) if cab else im; h,w=im.shape[:2]; u,v,e=C.ponto(x,dy,z); k=alt*e/h
    if sombra_: sombra(q,C,x,z,larg or min(1.1,alt*w/h*.75),.42*op*sombra_)
    c,s=c_(rol),s_(rol); m=-1 if espelho else 1; M=np.array([[c*k*sx*m,-s*k*sy,0],[s*k*sx*m,c*k*sy,0],[0,0,1.]]); p=M@np.array([w*ax,h,0]); M[0,2]=u-p[0]; M[1,2]=v-p[1]; cola(q,im,M,op)
