"""python3 capa.py -> capa-9x16.jpg, capa-4x5.jpg e capa_mini.jpg"""
import cv2,numpy as np,compoe
from compoe import cola,texto,J
def rec(n,e):
    t=cv2.imread(f"tx/{n}.png",-1).astype(np.float32); t[...,:3]*=t[...,3:]/255; return cv2.resize(t,None,fx=e,fy=e,interpolation=cv2.INTER_CUBIC if e>1 else cv2.INTER_AREA).clip(0,255)
def poe(q,t,x,y,f=8):
    p=80; T=cv2.copyMakeBorder(t,p,p,p,p,cv2.BORDER_CONSTANT); a=T[...,3]; cx,cy=x+t.shape[1]/2,y+t.shape[0]/2; compoe.H=q.shape[0]
    z=np.zeros_like(T); z[...,3]=cv2.GaussianBlur(a,(0,0),34)*.6; cola(q,z,cx+16,cy+22); k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*f+1,)*2); g=cv2.GaussianBlur(cv2.dilate(a,k),(0,0),1.2); cola(q,np.dstack([g*.86,g*.97,g,g]),cx,cy); cola(q,t,cx,cy)
def capa(H,es,do,tit,arq,by):
    b=cv2.imread("img/w_seca.png"); e=1.25; b=cv2.resize(b,None,fx=e,fy=e,interpolation=cv2.INTER_CUBIC)[by:by+H,100:1180]; q=cv2.GaussianBlur(b,(0,0),4).astype(np.float32); assert q.shape[:2]==(H,1080),q.shape
    poe(q,rec("es_rega_4",es[0]),es[1],es[2]); poe(q,rec("do_onde",do[0]),do[1],do[2],7)
    yy=np.mgrid[0:H,0:1080][0].astype(np.float32); y=np.clip((yy-(tit-230))/260,0,1)[...,None]; q[:]=q*(1-.94*y)+np.array((26,10,18),np.float32)*.94*y; compoe.H=H
    cola(q,texto("CHOVEU?",J,192,900,(255,214,40,255),22),540,tit); cola(q,texto("o gerente do banco jura que sim",J,64,800,(255,255,255,255),12),540,tit+165)
    cv2.imwrite(arq,np.clip((q-128)*1.05+130,0,255).astype(np.uint8),[1,95])
capa(1920,(.96,75,230),(.62,-40,870),1420,"capa-9x16.jpg",0); capa(1350,(.80,250,10),(.50,-40,520),1060,"capa-4x5.jpg",300)
a,b=[cv2.resize(cv2.imread(f"capa-{n}.jpg"),(500,h),interpolation=cv2.INTER_AREA) for n,h in(("9x16",889),("4x5",625))]; m=np.full((889,1020,3),90,np.uint8); m[:,:500]=a; m[:625,520:]=b; cv2.imwrite("capa_mini.jpg",m)
