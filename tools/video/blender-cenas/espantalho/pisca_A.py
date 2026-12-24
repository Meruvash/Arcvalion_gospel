"""piscada dos olhos redondos: pálpebra cor de pele dentro do contorno do olho e risco grosso embaixo. Roda DEPOIS de bocas.py tudo.
uso: python3 pisca_A.py nome ...  (regrava tx/b/NOME_*p.png)"""
import cv2,numpy as np,sys,json
from bocas import boca,F,P
def fecha(im,olhos):
    o=im.astype(np.float32).copy(); h,w=im.shape[:2]; Y,X=np.mgrid[0:h,0:w].astype(np.float32); px=im[...,:3].astype(int)
    for cx,cy,r in olhos:
        br=(px.min(2)>165)&(px.max(2)-px.min(2)<75)&(np.hypot(X-cx,Y-cy)<r*1.25)   # branco do olho
        n,lb,st,_=cv2.connectedComponentsWithStats(br.astype(np.uint8)); k=1+np.argmax(st[1:,4]); p=np.argwhere(lb==k)[:,::-1].astype(np.int32)
        m=np.zeros((h*4,w*4),np.uint8); 
        q=cv2.convexHull(p); cv2.fillPoly(m,[q*4+2],255); m=cv2.dilate(m,cv2.getStructuringElement(2,(9,9)))
        # íris encostada no contorno: preenche o disco dela
        es=(px.max(2)<130)&(np.hypot(X-cx,Y-cy)<r*.98)
        for c in iris.get((cx,cy),[]): cv2.circle(m,(int(c[0]*4+2),int(c[1]*4+2)),int(c[2]*4),255,-1)
        m=cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)/255
        cor=np.array((82,146,240),np.float32); esc=np.array((58,104,214),np.float32)
        ys=np.where(m.max(1)>.5)[0]; xs=np.where(m.max(0)>.5)[0]; y0,y1=ys[0],ys[-1]; x0,x1=xs[0],xs[-1]
        t=np.clip((Y-y0)/(y1-y0),0,1); g=np.exp(-((X-(x0+.38*(x1-x0)))/(.18*(x1-x0)))**2-((t-.38)/.20)**2)*.28
        pele=esc*(1-np.clip(t*2.6,0,1))[...,None]+cor*np.clip(t*2.6,0,1)[...,None]; pele=pele*(1-g[...,None])+np.array((150,196,250),np.float32)*g[...,None]
        o[...,:3]=o[...,:3]*(1-m[...,None])+pele*m[...,None]
        # risco: acompanha a borda de baixo
        L=np.zeros((h*4,w*4),np.uint8); pts=[]
        for x in np.linspace(x0,x1,24):
            col=np.where(m[:,int(round(x))]>.5)[0]; u=(x-x0)/(x1-x0); yb=col[-1] if len(col) else y1; pts.append((x*4+2,(yb-1.5-(y1-y0)*.07*(4*u*(1-u)))*4))
        pts=np.array(pts,np.float32); pts[:,1]=np.convolve(np.pad(pts[:,1],2,mode='edge'),np.ones(5)/5,'valid')
        for i in range(23): u=(i+.5)/23; cv2.line(L,tuple(map(int,pts[i])),tuple(map(int,pts[i+1])),255,int(8+8*4*u*(1-u)*.8),cv2.LINE_AA)
        a=cv2.resize(L,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)[...,None]/255; o[...,:3]=o[...,:3]*(1-a)+np.array((22,18,30),np.float32)*a
    return np.clip(o,0,255).astype(np.uint8)
# íris coladas no contorno (centro x,y e raio), por olho
IR=dict(f_es={(488,250):[(475,254,6.5)],(559,250):[(548,251,6)]},es_brada={(494,252):[(509,255,6)],(560,253):[(572,255,5.5)]},es_medo={(492,261):[(508,264,6)],(560,261):[(575,264,5)]},es_chuva={(485,235):[(490,225,7)],(549,235):[(542,224,7),(563,246,3.5)]})
for k in IR:
    if k.startswith("es_"): IR[k]={(a-1,b-2):[(x-1,y-2,r) for x,y,r in v] for (a,b),v in IR[k].items()}
for n in sys.argv[1:]:
    im=cv2.imread(f"tx/{n}.png",-1); iris=IR[n]; olhos=P[n][3]; f_=fecha(im,olhos)
    for f in F: cv2.imwrite(f"tx/b/{n}_{f}p.png",boca(f_,P[n],f,False))
