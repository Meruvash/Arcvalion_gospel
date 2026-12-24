"""peças do bloco B: laudo colado na prancheta e na pasta; pernas do produtor para o plano de dois"""
import cv2,json,numpy as np
J=json.load(open("papeis_B.json"))
def cola(n,papel="p_laudo"):
    im=cv2.imread(f"tx/{n}.png",-1).astype(np.float32); p=cv2.imread(f"tx/{papel}.png",-1).astype(np.float32); h,w=p.shape[:2]; m=14
    if p.shape[2]==3: p=np.dstack([p,np.full((h,w),255,np.float32)])
    p=p[m:h-m,m:w-m]; h,w=p.shape[:2]; q=np.array(J[n],np.float32); S=3; H,W=im.shape[:2]
    M=cv2.getPerspectiveTransform(np.array([(0,0),(w,0),(w,h),(0,h)],np.float32),q*S); g=cv2.warpPerspective(p[...,:3],M,(W*S,H*S),borderMode=cv2.BORDER_REPLICATE); g=cv2.resize(g,(W,H),interpolation=cv2.INTER_AREA)
    # só onde a folha é branca (dedos e contorno ficam por cima)
    k=np.zeros((H,W),np.uint8); cv2.fillConvexPoly(k,(q).astype(np.int32),255); k=cv2.dilate(k,np.ones((9,9))); mn=im[...,:3].min(2); a=np.clip((mn-120)/90,0,1)*(k>0)*(im[...,3]/255); im[...,:3]=im[...,:3]*(1-a[...,None])+g*(mn[...,None]/255)*a[...,None]; return im
def tira_verde(im):
    """tira o contorno amarelo-esverdeado (sobra do fundo) da borda"""
    b,g,r=[im[...,i] for i in range(3)]; d=cv2.erode((im[...,3]>128).astype(np.uint8),np.ones((41,41)),borderValue=1); k=(d==0)&(g>r*.80)&(b<g*.6)&(r>120); k=cv2.GaussianBlur(k.astype(np.float32),(0,0),1.2); im[...,1]=g*(1-k)+np.minimum(g,r*.70)*k; return im
a=tira_verde(cola("ag_laudo")); cv2.imwrite("tx/cb_ag_laudo.png",np.clip(a,0,255).astype(np.uint8))
t=cola("do_entrega"); f=cv2.imread("tx/do_fr.png",-1).astype(np.float32); W=t.shape[1]
b0=1425; sx=2.35; sy=1.48; f[:950,:100]=0; f[:950,408:]=0; f=f[640:1507]; f=cv2.resize(f,None,fx=sx,fy=sy,interpolation=cv2.INTER_CUBIC); H=b0+f.shape[0]-int(36*sy); o=np.zeros((H,W,4),np.float32); y0=H-f.shape[0]; x0=int(204-140*sx)
xa=max(0,x0); o[y0:,xa:x0+f.shape[1]]=f[:,xa-x0:][:, :W-xa]; o[:y0+20,:,3]=0
tt=np.zeros_like(o); tt[:min(H,b0+8)]=t[:b0+8]; al=tt[...,3:]/255; o[...,:3]=np.where(o[...,3:]>0,o[...,:3],tt[...,:3])*(1-al)+tt[...,:3]*al; o[...,3]=np.maximum(o[...,3],tt[...,3])
cv2.imwrite("tx/cb_do_entrega.png",np.clip(o,0,255).astype(np.uint8)); print(o.shape)
