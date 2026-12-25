from palco import *
from PIL import Image,ImageDraw,ImageFont
T={int(k):v for k,v in json.load(open("tempo.json")).items()}; FT={int(k):v["w"] for k,v in json.load(open("falas_t.json")).items()}
def w(l,p,fim=False,k=0):
    """segundo (dentro da fala) em que a palavra é dita"""
    L=[x for x in FT[l] if x[0].lower().strip(".,?!:")==p]; return L[k][2 if fim else 1]
@functools.lru_cache(None)
def fnt(t,peso=800,arq="Jost.ttf"): f=ImageFont.truetype(arq,t); f.set_variation_by_axes([peso]); return f
@functools.lru_cache(400)
def letra(t,tam,cor=(255,255,255),borda=.12,caixa=None,peso=800,gira=0,moldura=None,arq="Jost.ttf"):
    f=fnt(tam,peso,arq); b=int(tam*borda); tw=int(max(f.getlength(x) for x in t.split("\n"))); n=t.count("\n")+1; mx=b+int(tam*.35); W=tw+2*mx; H=int(tam*1.12*n+tam*.3)+2*b; im=Image.new("RGBA",(W,H)); d=ImageDraw.Draw(im)
    if caixa: d.rounded_rectangle((0,0,W-1,H-1),int(tam*.22),fill=caixa,outline=moldura,width=max(3,int(tam*.08)) if moldura else 0)
    d.multiline_text((W/2,H/2-tam*.02),t,font=f,fill=cor,anchor="mm",align="center",spacing=int(tam*.02),stroke_width=b,stroke_fill=(20,12,16)); im=im.rotate(gira,expand=True,resample=Image.BICUBIC) if gira else im
    o=np.array(im).astype(np.float32)[...,[2,1,0,3]]; o[...,:3]*=o[...,3:]/255; return o
def poe(q,t,cx,cy,e=1,op=1):
    if e<=.02 or op<=0: return
    h,ww=t.shape[:2]; cola(q,t,np.array([[e,0,cx-ww*e/2],[0,e,cy-h*e/2],[0,0,1.]]),min(1,op))
@functools.lru_cache(None)
def icone(tam,tipo="pausa",cor=(90,214,255)):
    S=tam; im=Image.new("RGBA",(S,S)); d=ImageDraw.Draw(im); g=S*.05; d.ellipse((g,g,S-g,S-g),fill=(14,20,44,225),outline=cor+(255,),width=int(S*.055)); c=(255,255,255,255)
    if tipo=="pausa":
        for x in(.35,.55): d.rounded_rectangle((S*x,S*.28,S*(x+.11),S*.72),S*.02,fill=c)
    else: d.polygon([(S*.38,S*.27),(S*.38,S*.73),(S*.74,S*.5)],fill=c)
    o=np.array(im).astype(np.float32)[...,[2,1,0,3]]; o[...,:3]*=o[...,3:]/255; return o
FZ=None
def fundo(n):
    global FZ
    FZ=FZ or {}
    if n not in FZ: FZ[n]=Fundo(*{"faz":("w_faz",HFAZ),"col":("w_col",HFAZ),"seca":("w_seca",.385,.9),"manha":("w_faz",HFAZ,1.,np.array([1.10,1.05,.97],np.float32)),"tarde":("w_faz",HFAZ,1.,np.array([.92,.88,1.08],np.float32))}[n])
    return FZ[n]
HFAZ=.59
# ---- lugares fixos do terreiro
PX,DX,AX,IX,GX=-1.55,-.45,.62,1.32,2.05     # produtor, Dr., adubo, diesel, gerente
ALT=dict(do_fr=1.75,do_ue=1.8,do_onde=1.18,do_aflito=1.12,do_entrega=1.16,do_controle=1.16,do_cafe=1.16,do_paga=1.14,do_bracos=1.12,ge_fr=1.62,ge_aponta=1.62,ge_para=1.62,ge_mec=1.64,ge_mec2=1.12,ge_sofa=1.0,ge_bico=1.62,ge_controle=1.02,dr_olha=1.8,dr_dedo=1.16,dr_abre=1.06,dr_final=1.2,dr_papel=1.2,dr_p_anda=1.78,ad_cobra=1.72,di_cobra=1.82,ad_voto=1.05,di_voto=1.08,ad_pensa=.95,ch_fr=1.95,tr_lado=1.95,tr_lencol=1.95,gu_lado=2.5,tr_colhe=2.0,tr_dirige=2.02,tr_colhe_b=2.02,tr_colhe3=2.02,tr_colhe2=2.0,va_anda=1.5,gal_0=.42,gal_1=.42)
MEIO={"do_onde","do_aflito","do_entrega","do_controle","do_cafe","do_paga","do_bracos","ge_mec2","ge_sofa","ge_controle","dr_dedo","dr_abre","dr_final","dr_papel","ad_voto","di_voto","ad_pensa"}   # desenhos da cintura para cima: a base sai do quadro
TOPO=dict(do=1.75,dr=1.80,ge=1.62,ad=1.72,di=1.82)
TOPN=dict(ad_voto=1.88,di_voto=1.92); topn=lambda n:TOPN.get(n,TOPO[n[:2]])
def A(q,C,n,x,z=0,**k):
    a=ALT[n]*k.pop("e",1)
    if n in MEIO: k.setdefault("sombra_",0); k["dy"]=topn(n)-a+k.get("dy",0)
    ator(q,C,n,x,z,a,**k)
P=[]
def pl(l,a,b,L,V=None,fundo_="faz",cab=1):
    """L = câmera deitada (x0,x1,topo0,topo1,H0,H1); V = câmera em pé. topo = altura do alto da cabeça; ela fica a 13% do alto do quadro"""
    def d(f): P.append(dict(l=l,a=a,b=b,L=L,V=V,f=f,fundo=fundo_)); return f
    return d
def base_meio(p):
    """altura em que acaba a figura desenhada da cintura para cima: o quadro tem de cortar antes"""
    if "bm" not in p:
        import inspect; t=inspect.getsource(p["f"]); L=[topn(n)-ALT[n] for n in MEIO if f'"{n}"' in t and "_livre" not in t]; p["bm"]=max(L)+.035 if L else None
    return p["bm"]
def camera(p,k,W,H):
    c=p["L"] if W>H or not p["V"] else p["V"]; e=ez(k)*.8+k*.2; h=lerp(c[4],c[5],e); mt=(.13+.10*ez((max(c[4],c[5])-1.6)/.6) if not base_meio(p) else .13) if W>H else .26; topo=lerp(c[2],c[3],e); b=base_meio(p)
    if b:
        m=(topo-b)/(1-mt); q=max(c[4],c[5]); h=min(h,m*h/q) if q>m else h
    return Cam(W,H,lerp(c[0],c[1],e),topo+mt*h-.5*h,h)
def pausado(q,C,t,k=1.):
    """luz fria e ícone de pausa"""
    q[:]=q*(1-.16*k)+q.mean(2,keepdims=True)*np.array([1.12,1.0,.90],np.float32)*.16*k
def flash(q,t,a=.9,cor=(255,250,235)):
    if 0<=t<.22: m=a*(1-t/.22)**1.5; q[:]=q*(1-m)+np.array(cor,np.float32)*m
def cobradores(q,C,t,gelo=False,x=0,ge="ge_para",vida=1,ordem=("ad","di","ge"),dx=(0,0,0),faz=None):
    """os três cobradores no lugar deles"""
    for i,(p,n,X,z) in enumerate((("di","di_cobra",IX,.55),("ad","ad_cobra",AX,.1),("ge",ge,GX,0))):
        if p in ordem:
            g=gelo if not isinstance(gelo,(set,tuple)) else p in gelo; b=0 if g else abs(s_(t*9+i*2))*.03
            A(q,C,n,X+x+dx[i],z,modo="gelo" if g else "",dy=b,rol=0 if g else .03*s_(t*8+i),t=t)
def chao_trator(q,C,x=3.3,z=2.4,n="tr_lado",**k): A(q,C,n,x,z,larg=2.6,**k)
