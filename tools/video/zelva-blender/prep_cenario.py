import cv2,numpy as np
def chave(n,mag=False):
    im=cv2.imread(f"img/{n}.png").astype(np.float32); b,g,r=cv2.split(im)
    k=(np.minimum(b,r)-g) if mag else (g-np.maximum(b,r)); al=np.clip(1-(k-(40 if mag else 18))/(110 if mag else 90),0,1); al=cv2.erode(al,np.ones((3,3)))
    if mag: m=np.clip(g*1.05+12,0,255); b=np.minimum(b,m); r=np.minimum(r,m*1.12)
    else: g=np.minimum(g,np.maximum(b,r)*1.0)
    return np.dstack([b,g,r]),al
def salva(n,c,al,desf=0,tom=None,f=0):
    if tom is not None: c=c*(1-f)+np.array(tom,np.float32)*f
    p=np.dstack([c*al[...,None],al*255])
    if desf: m=int(desf*3); p=cv2.copyMakeBorder(p,m,m,m,m,cv2.BORDER_CONSTANT); p=cv2.GaussianBlur(p,(0,0),desf)
    a=p[...,3:]/255; c=np.where(a>.003,p[...,:3]/np.maximum(a,.003),0); cv2.imwrite(f"tx/{n}.png",np.clip(np.dstack([c,p[...,3]]),0,255).astype(np.uint8)); return p.shape
c,a=chave("z_barr"); c=c[:,26:]; a=a[:,26:]; print(salva("barr",c,a,1.6),salva("barr_b",c,a,7,(205,170,190),.18))
c,a=chave("z_soja",True); print(salva("soja",c[500:],a[500:],9,(110,80,96),.25))
for n in("k_do2","k_vi"):   # versões de fundo: fora de foco e levadas pela névoa
    im=cv2.imread(f"tx/{n}.png",-1).astype(np.float32); print(salva(n+"_b",im[...,:3],im[...,3]/255,5,(205,165,185),.20))
for n in("k_do","k_vi","k_do2","dr_a"):   # sombra comprida no chão
    a=cv2.imread(f"tx/{n}.png",-1)[...,3].astype(np.float32); a=cv2.resize(a,(256,512)); a=cv2.GaussianBlur(cv2.copyMakeBorder(a,20,20,20,20,cv2.BORDER_CONSTANT),(0,0),5); g=np.linspace(.15,1,a.shape[0])[:,None]; cv2.imwrite(f"tx/{n}_s.png",np.dstack([np.zeros_like(a)+110,np.zeros_like(a)+66,np.zeros_like(a)+92,a*g*.62]).astype(np.uint8))
bg=cv2.imread("img/z_bg.png"); cv2.imwrite("tx/bg.png",cv2.GaussianBlur(cv2.resize(bg,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC),(0,0),3))
g=cv2.imread("img/z_chao.png").astype(np.float32); g=cv2.resize(g,(2048,2048),interpolation=cv2.INTER_CUBIC); e=np.concatenate([g,g[::-1]],0); cv2.imwrite("tx/chao.png",e.astype(np.uint8))
c,a=chave("z_soja",True); y0=560; c=c[y0:]; a=a[y0:].copy(); hh=a.shape[0]; a*=np.clip((hh-np.arange(hh))/90,0,1)[:,None]; w=a.shape[1]; lado=np.clip(np.minimum(np.arange(w),w-np.arange(w))/70,0,1)[None]; salva("fila",c,a*lado,2.2)
c,a=chave("z_barr"); m=c[520:1400,40:150]; q=a[520:1400,40:150].copy(); h,w=q.shape; q*=(np.abs(np.arange(w)-w/2)<w*.44)[None]; q[:14]*=0; salva("mourao",m*.62,q,1.2)
