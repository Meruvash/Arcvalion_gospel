"""texturas próprias do bloco B (prefixo cb_): desfoques, carimbo e interrogação"""
import cv2,numpy as np,os
from PIL import Image,ImageDraw,ImageFont
def desf(n,s,o):
    p=f"tx/{n}.png"
    if not os.path.exists(p): print("falta",n); return
    i=cv2.imread(p,-1).astype(np.float32)
    if i.shape[2]==3: i=np.dstack([i,np.full(i.shape[:2],255,np.float32)])
    m=int(s*3); op=i[...,3].min()>250; i=cv2.copyMakeBorder(i,m,m,m,m,cv2.BORDER_REPLICATE) if op else cv2.copyMakeBorder(i,m,m,m,m,cv2.BORDER_CONSTANT)
    a=i[...,3:]/255; c=cv2.GaussianBlur(i[...,:3]*a,(0,0),s); b=cv2.GaussianBlur(a,(0,0),s); r=np.dstack([c/np.maximum(b[...,None],1e-3),b*255])
    if op: r=r[m:-m,m:-m]
    cv2.imwrite(f"tx/{o}.png",np.clip(r,0,255).astype(np.uint8))
desf("w_escr",5,"cb_escr_d"); desf("dr_plano",9,"cb_drplano_d"); desf("do_co",7,"cb_doco_d"); desf("dr_co",7,"cb_drco_d"); desf("cad_1",10,"cb_cad_d")
F="../filho/Cinzel.ttf"
def f(s):
    q=ImageFont.truetype(F,s)
    try: q.set_variation_by_axes([900])
    except Exception: pass
    return q
im=Image.new("RGBA",(900,330)); d=ImageDraw.Draw(im); v=(196,22,26,255); d.rounded_rectangle((14,14,886,316),34,fill=(255,238,214,235),outline=v,width=22); d.rounded_rectangle((50,50,850,280),18,outline=v,width=7); q=f(112); b=d.textbbox((0,0),"CANCELADA",font=q); d.text((450-(b[0]+b[2])/2,165-(b[1]+b[3])/2),"CANCELADA",font=q,fill=v); im.save("tx/cb_carimbo.png")
im=Image.new("RGBA",(520,760)); d=ImageDraw.Draw(im); q=f(700); b=d.textbbox((0,0),"?",font=q,stroke_width=34); d.text((260-(b[0]+b[2])/2,380-(b[1]+b[3])/2),"?",font=q,fill=(255,206,40,255),stroke_width=34,stroke_fill=(24,16,22,255)); im.save("tx/cb_int.png")
y,x=np.mgrid[-1:1:400j,-1:1:400j]; r=np.hypot(x,y); al=np.clip((1-r)/.75,0,1)**.8; al=np.where(abs(r-.72)<.045,1,al*.8); cv2.imwrite("tx/cb_halo.png",np.dstack([np.full_like(r,70),np.full_like(r,225),np.full_like(r,255),al*255*(r<1)]).astype(np.uint8))
# ---- correções da auditoria independente
from glob import glob
def grava(o,i): cv2.imwrite(f"tx/{o}.png",np.clip(i,0,255).astype(np.uint8))
# doutor ao fundo: todas as bocas com o mesmo desfoque
desf("dr_plano",7,"cb_drplano_d")
for p in glob("tx/b/dr_plano_[A-HX]*.png"): n=p.split("/")[-1][:-4]; desf("b/"+n,7,"b/cb_drplano_d_"+n[len("dr_plano_"):])
desf("n_mesaesc",4,"cb_mesa_d"); desf("cad_1",7,"cb_cad_d")
# papel + mão numa camada própria; atrás do papel, o paletó completo (lapela e colarinho não se mexem mais)
K=1.048; P=lambda L: np.array([(x*K,y*K+350) for x,y in L],np.float32)
pap=P([(149,247),(475,237),(489,718),(232,727),(240,640),(172,594)]); mao=P([(232,727),(225,745),(197,770),(190,802),(127,838),(90,780),(90,690),(96,650),(110,620),(140,596),(166,588),(240,600),(280,640)])
def masc(L,sh):
    m=np.zeros(sh,np.uint8)
    for q in L: cv2.fillPoly(m,[np.round(q).astype(np.int32)],255)
    return cv2.GaussianBlur(m,(0,0),.8).astype(np.float32)/255
o=cv2.imread("tx/dr_mesa.png",-1).astype(np.float32); sh=o.shape[:2]; m=masc([pap,mao],sh); c=o.copy(); c[...,3]*=m; grava("cb_papel",c)
L_=o[...,:3].mean(2); L_[o[...,3]<250]=0; esc=cv2.boxFilter((cv2.GaussianBlur(L_,(0,0),5)<48).astype(np.float32),-1,(130,90),anchor=(0,0),borderType=cv2.BORDER_CONSTANT); la=cv2.boxFilter((np.abs(o[...,2]-o[...,0]-60)<75).astype(np.float32),-1,(130,90),anchor=(0,0),borderType=cv2.BORDER_CONSTANT); sc_=esc-la*.3; sc_[:1105]=9; sc_[1310:]=9; sc_[:,:200]=9; sc_[:,430:]=9; ty,tx_=np.unravel_index(sc_.argmin(),sc_.shape); print("tecido",ty,tx_,esc[ty,tx_]); t=o[ty:ty+90,tx_:tx_+130,:3]; t=np.hstack([t,t[:,::-1]]*3); t=np.vstack([t,t[::-1]]*4); y0,x0=590,150; fundo=np.zeros((*sh,3),np.float32); fundo[y0:y0+540,x0:x0+380]=t[:540,:380]; f8=fundo.astype(np.uint8).copy()
cv2.line(f8,(367,598),(508,818),(14,12,20),6,cv2.LINE_AA); cv2.polylines(f8,[np.array([(196,598),(203,640),(200,700)])],False,(14,12,20),5,cv2.LINE_AA); fundo=f8.astype(np.float32); mp=masc([pap+np.array([(-1,-1),(3,-1),(4,2),(-1,2),(0,0),(-1,2)],np.float32)],sh)[...,None]
mao_=masc([mao],sh)[...,None]
for p in glob("tx/b/dr_mesa_*.png"): i=cv2.imread(p,-1).astype(np.float32); a=mp*(1-mao_); i[...,:3]=i[...,:3]*(1-a)+fundo*a; grava("b/cb_dmesa_"+p.split("dr_mesa_")[-1][:-4],i)
i=o.copy(); a=mp*(1-mao_); i[...,:3]=i[...,:3]*(1-a)+fundo*a; grava("cb_dmesa",i)
# produtor: olhar desviado (para o chapéu) antes de olhar para o doutor
i=cv2.imread("tx/do_aflito.png",-1).astype(np.float32); q=i.copy(); Y,X=np.mgrid[:i.shape[0],:i.shape[1]]
for cx,cy,r,dx,dy in ((566.5,161.5,12,-13,3),(657,163,9.5,-3,2)):
    br=i[163:168,545:550,:3].reshape(-1,3).mean(0); w=np.clip(r+.5-np.hypot(X-cx,Y-cy),0,1)[...,None]; q[...,:3]=q[...,:3]*(1-w)+br*w
    M=np.float32([[1,0,dx],[0,1,dy]]); d=cv2.warpAffine(i[...,:3],M,(i.shape[1],i.shape[0])); w=np.clip(r-1-np.hypot(X-cx-dx,Y-cy-dy),0,1)[...,None]; q[...,:3]=q[...,:3]*(1-w)+d*w
grava("cb_aflito_ol",q)
