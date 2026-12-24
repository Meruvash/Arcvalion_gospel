"""peças de apoio do bloco C: porteira em duas partes, desfocados, luz da TV, máscaras. python3 prep_c.py"""
import cv2,numpy as np,os
def le(n): return cv2.imread(f"tx/{n}.png",-1)
def bord(im,r,m=0):
    if im.shape[2]==3: im=np.dstack([im,np.full(im.shape[:2],255,np.uint8)])
    if m: im=cv2.copyMakeBorder(im,m,m,m,m,cv2.BORDER_CONSTANT,value=(0,0,0,0))
    a=im[...,3:].astype(np.float32)/255; p=cv2.GaussianBlur(im[...,:3]*a,(0,0),r); b=cv2.GaussianBlur(a,(0,0),r)
    return np.dstack([np.clip(p/np.maximum(b[...,None],1e-3),0,255),b*255]).astype(np.uint8)
def desf(n,r,m=0,s=None):
    s=s or f"zc_{n}_d"; f=f"tx/{s}.png"; o=f"tx/{n}.png"
    if os.path.exists(o) and (not os.path.exists(f) or os.path.getmtime(f)<os.path.getmtime(o)): cv2.imwrite(f,bord(le(n),r,m)); print(s)
g=le("n_porta"); w=g.shape[1]; al=g[...,3]
def corte(x0,x1,s):
    p=g[:,x0:x1]; ys,xs=np.where(p[...,3]>30); cv2.imwrite(f"tx/{s}.png",p[ys.min():ys.max()+1,xs.min():xs.max()+1])
corte(0,int(w*.25),"zc_porta_e"); corte(int(w*.25),w,"zc_porta_d")
N=512; y,x=np.mgrid[-1:1:N*1j,-1:1:N*1j]; a=np.clip(1-np.hypot(x,y),0,1)**1.6; cv2.imwrite("tx/zc_luz.png",np.dstack([np.full((N,N,3),255,np.uint8),(a*255).astype(np.uint8)]))
cv2.imwrite("tx/zc_cor.png",np.full((8,8,4),255,np.uint8))
desf("w_coz",3.5); desf("w_escr",4); desf("zc_mercado",5); desf("w_osmar",5)
desf("do_novela",9,40); desf("do_orelha",5,40)
cv2.imwrite("tx/zc_tv.png",le("n_tv")[352:1240])  # sem antena (tapava a neta) e sem pés
m=le("n_mesacafe").copy(); X0=706; m[:248,X0:,3]=0; r=m[248:274,X0:].copy()[::-1]; k=r[...,3]>0; t=m[222:248,X0:]; t[k]=r[k]; q=m[219:224,X0:975]; q[...]=(12,8,20,255); cv2.imwrite("tx/zc_mesatv.png",m)  # sem a tigela e o pote: ali fica a TV
# 9b: passagem de foco. cinco graus de desfoque, todos com a mesma margem (o desenho não muda de lugar)
import glob
MG=30; SIG=(0,1.5,3,4.5,6)
def graus(orig,nome):
    im=cv2.imread(orig,-1)
    if im.shape[2]==3: im=np.dstack([im,np.full(im.shape[:2],255,np.uint8)])
    for i,sg in enumerate(SIG): cv2.imwrite(f"tx/{nome}_{i}.png",bord(im,sg,MG) if sg else cv2.copyMakeBorder(im,MG,MG,MG,MG,cv2.BORDER_CONSTANT,value=(0,0,0,0)))
for f in glob.glob("tx/b/go_fala_*.png"): graus(f,"zc_f_"+os.path.basename(f)[:-4])
graus("tx/do_novela.png","zc_f_do_novela"); graus("tx/do_orelha.png","zc_f_do_orelha")
# sócio sem as pontas dos dedos que sobravam ao lado da manga do produtor (o resto da mão fica atrás dele)
s=le("so_ri"); x0,x1,y0,y1=290,440,660,990; s[y0:y1,x0:x1]=np.median(s[700:900,470:560].reshape(-1,4),0).astype(np.uint8); s[330:,:170,3]=0; cv2.imwrite("tx/zc_so_ri.png",s)  # e sem o cotovelo que aparecia no vão entre o braço e o pescoço do produtor
