"""Palco em pé, por camadas: cada plano tem fundo, camadas (com profundidade) e câmera (zoom e deslocamento)."""
from palco import *
from PIL import Image,ImageDraw,ImageFont
W,H=1080,1920
T={int(k):v for k,v in json.load(open("tempo.json")).items()}; FT={int(k):v["w"] for k,v in json.load(open("falas_t.json")).items()}
def w(l,p,fim=False,k=0): return [x for x in FT[l] if x[0].lower().strip(".,?!:")==p][k][2 if fim else 1]
@functools.lru_cache(None)
def fnt(t,peso=800): f=ImageFont.truetype("Jost.ttf",t); f.set_variation_by_axes([peso]); return f
def _np(im): o=np.array(im).astype(np.float32)[...,[2,1,0,3]]; o[...,:3]*=o[...,3:]/255; return o
@functools.lru_cache(400)
def letra(t,tam,cor=(255,255,255),borda=.12,caixa=None,peso=800,gira=0,moldura=None):
    f=fnt(tam,peso); b=int(tam*borda); tw=int(max(f.getlength(x) for x in t.split("\n"))); n=t.count("\n")+1; mx=b+int(tam*.35); L=tw+2*mx; A=int(tam*1.12*n+tam*.3)+2*b; im=Image.new("RGBA",(L,A)); d=ImageDraw.Draw(im)
    if caixa: d.rounded_rectangle((0,0,L-1,A-1),int(tam*.22),fill=caixa,outline=moldura,width=max(3,int(tam*.08)) if moldura else 0)
    d.multiline_text((L/2,A/2-tam*.02),t,font=f,fill=cor,anchor="mm",align="center",spacing=int(tam*.02),stroke_width=b,stroke_fill=(20,12,16)); return _np(im.rotate(gira,expand=True,resample=Image.BICUBIC) if gira else im)
def poe(q,t,cx,cy,e=1,op=1):
    if e<=.02 or op<=0: return
    h,ww=t.shape[:2]; cola(q,t,np.array([[e,0,cx-ww*e/2],[0,e,cy-h*e/2],[0,0,1.]]),min(1,op))
# fundo: nome -> (arquivo, desfoque, luz BGR)
FU=dict(manha=("w_porteira",1.6,(1.,1.,1.)),tarde=("w_tarde",1.6,(1.,1.,1.)),coz=("w_coz",1.6,(1.,1.02,1.02)),cozq=("w_coz",2.4,(1.18,.90,.78)),cart=("w_cart",2.,(1.12,1.0,.80)),leilao=("w_leilao",2.,(1.,1.,1.)),leilaox=("w_leilao",3.,(.62,.62,1.05)),varanda=("w_varanda",1.6,(1.,1.,1.)),rica=("w_salarica",1.8,(1.,1.,1.)),vila=("w_pano1",2.2,(1.0,1.0,1.0)),piso=("w_coz",0,(1.,1.,1.)))
@functools.lru_cache(None)
def fun(n):
    a,b,l=FU[n]; im=tex(a)[...,:3].astype(np.float32); im=cv2.GaussianBlur(im,(0,0),b*im.shape[0]/1500) if b else im; return np.clip(im*np.array(l,np.float32),0,255)
class Q:
    """z = zoom, (fx,fy) = ponto fixo do zoom (0 a 1), (px,py) = deslocamento em frações do quadro"""
    def __init__(s,fundo,z=1.,fx=.5,fy=.45,px=0,py=0,bx=.5,by=.5,bz=1.,treme=0,t=0,esp=False):
        s.q=None; s.z,s.fx,s.fy=z,fx,fy; s.px,s.py=px+treme*.006*s_(t*71),py+treme*.005*s_(t*83+1); im=fun(fundo); im=im[:,::-1].copy() if esp else im; h,ww=im.shape[:2]; e=max(W/ww,H/h)*bz*(1+(z-1)*.45)*1.04; sx=ww*e-W; sy=h*e-H; ox=-min(max(sx*bx-s.px*W*.4,0),sx); oy=-min(max(sy*by-s.py*H*.4,0),sy)
        s.q=cv2.warpAffine(im,np.array([[e,0,ox],[0,e,oy]]),(W,H),flags=cv2.INTER_CUBIC if e>1 else cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
    def pt(s,x,y,d=1.): z=1+(s.z-1)*d; return W*(s.fx+(x-s.fx)*z+s.px*d),H*(s.fy+(y-s.fy)*z+s.py*d),z
    def c(s,n,x,y,h,d=1.,fala=None,t=0,vida=0.,rol=0,sx=1,sy=1,esp=False,cab=0,op=1,luz=None,somb=0,ax=.5,mexe=1.,base=1.):
        """(x,y) = meio da base do desenho; h = altura em frações do quadro"""
        b=n
        if fala is not None and os.path.exists(f"tx/b/{n}_X.png"):
            f=forma(fala,t); p="p" if os.path.exists(f"tx/b/{n}_Xp.png") and (t+fala*.7)%2.3<.125 else ""; b=f"b/{n}_{f}{p}"; a={"D":1,"C":.7,"E":.7,"H":.7,"B":.3}.get(f,0); sy*=1+.006*a*mexe
        elif vida and os.path.exists(f"tx/b/{n}_Xp.png") and (t+vida*1.7)%3.1<.125: b=f"b/{n}_Xp"
        if vida: sy*=1+.0045*s_(t*2.6+vida); rol+=.006*mexe*s_(t*1.7+vida*2)
        im=premul(b)
        if cab: im=gira_cabeca(im,b,cab)
        if luz is not None: im=im*np.array([*luz,1.],np.float32); im[...,:3]=np.minimum(im[...,:3],im[...,3:])
        ih,iw=im.shape[:2]; u,v,z=s.pt(x,y,d); k=h*H*z/ih
        if somb:
            a,bb=iw*k*.42*somb,iw*k*.055*somb; x0,x1,y0,y1=int(max(0,u-a*1.5)),int(min(W,u+a*1.5)),int(max(0,v-bb*2)),int(min(H,v+bb*2))
            if x1>x0 and y1>y0: Y,X=np.mgrid[y0:y1,x0:x1].astype(np.float32); m=np.clip(1.25-((X-u)/a)**2-((Y-v+bb*.3)/bb)**2,0,1)[...,None]*.42*op; r=s.q[y0:y1,x0:x1]; r[:]=r*(1-m)+np.array([28,16,40],np.float32)*m
        c,s2=c_(rol),s_(rol); m=-1 if esp else 1; M=np.array([[c*k*sx*m,-s2*k*sy,0],[s2*k*sx*m,c*k*sy,0],[0,0,1.]]); p=M@np.array([iw*ax,ih*base,0]); M[0,2]=u-p[0]; M[1,2]=v-p[1]; cola(s.q,im,M,op); return M
    def tag(s,t,x,y,tam,e=1.,cx=(214,40,34),g=-3,d=1.,cor=(255,255,255)): u,v,z=s.pt(x,y,d); poe(s.q,letra(t,tam,cor,.05,cx+(255,),800,g,(255,255,255)),u,v,e*z)
    def esc(s,k): s.q*=k
    def flash(s,t,a=.8,cor=(235,250,255)):
        if 0<=t<.2: m=a*(1-t/.2)**1.5; s.q[:]=s.q*(1-m)+np.array(cor,np.float32)*m
P=[]
def pl(l,a,b): return lambda f:(P.append((l,a,b,f)),f)[1]
val=lambda x:x() if callable(x) else x
def achar(l,t):
    for L,a,b,f in P:
        if L==l:
            a,b=val(a),val(b); b=T[l]["n"]/24 if b>=9 else b
            if a-1e-6<=t<b: return f,a,b
    raise SystemExit(f"sem plano: fala {l} t={t:.2f}")
def quadro(l,k):
    t=k/24; f,a,b=achar(l,t); u=(t-a)/max(.05,b-a-1/24); return np.asarray(f(t,u,t-a).q)
