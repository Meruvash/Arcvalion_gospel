import cv2,numpy as np,json,subprocess,shutil,os
cv2.setNumThreads(1); D="mov/corrida/"
def chave(n):   # de ag3/recorte2.py: não come o contorno
    I=cv2.imread(f'img/{n}.png').astype(np.float32); b,g,r=cv2.split(I); k=g-np.maximum(b,r)
    al=np.clip(1-(k-12)/200,0,1); al[al<.06]=0; fr=cv2.dilate((al<.97).astype(np.uint8),np.ones((5,5)))>0
    bg=cv2.blur(np.dstack([I*(al==0)[...,None],(al==0).astype(np.float32)]),(41,41)); bg=bg[...,:3]/np.maximum(bg[...,3:],1e-3); bg[bg.sum(2)<1]=(3,249,3)
    A=al[...,None]; F=np.clip((I-(1-A)*bg)/np.maximum(A,.25),0,255); F[...,1]=np.minimum(F[...,1],np.maximum(F[...,0],F[...,2])); o=np.where(fr[...,None],F,I)
    s=(al>.6).astype(np.float32)[...,None]; q=cv2.GaussianBlur(np.dstack([o*s,s]),(0,0),1.5); viz=q[...,:3]/np.maximum(q[...,3:],1e-4); o=np.where((al<.35)[...,None],np.where(q[...,3:]>1e-3,viz,20),o)
    n_,l,st,_=cv2.connectedComponentsWithStats((al>.1).astype('u1')); al=al*(l==1+np.argmax(st[1:,4]))
    return np.dstack([o,al*255]).astype(np.float32)
S=[chave(f"mc_{i}") for i in range(8)]
# tom do jeans igual ao das fases 0 a 3 (perna de perto = metade clara)
def jeans(o):
    h=cv2.cvtColor(o[...,:3].clip(0,255).astype('u1'),cv2.COLOR_BGR2HSV); m=(h[...,0]>98)&(h[...,0]<122)&(h[...,1]>50)&(h[...,2]>85)&(o[...,3]>250); m[:700]=0; return m
ref=np.median(np.vstack([S[i][...,:3][jeans(S[i])] for i in(0,1,3)]),0); print("jeans ref",ref)
for i,o in enumerate(S):
    m=jeans(o); med=np.median(o[...,:3][m],0); g=np.clip(ref/med,.7,1.3); w=cv2.GaussianBlur(cv2.dilate(m.astype(np.float32),np.ones((3,3))),(0,0),1.5)[...,None]; o[...,:3]=np.clip(o[...,:3]*(1-w)+o[...,:3]*g*w,0,255); print(i,"jeans",med.round(),"ganho",g.round(2))
# escala da cabeça contra a fase 0
sf=cv2.SIFT_create(5000); G=[cv2.cvtColor(np.clip(o[...,:3],0,255).astype('u1'),6) for o in S]; ma=np.zeros(G[0].shape,'u1'); ma[250:600,470:960]=255; k0,d0=sf.detectAndCompute(G[0],ma); H=[]
for i in range(8):
    k,d=sf.detectAndCompute(G[i],None); mm=[p for p,q in cv2.BFMatcher().knnMatch(d0,d,k=2) if p.distance<.8*q.distance]
    M,inl=cv2.estimateAffinePartial2D(np.float32([k0[p.queryIdx].pt for p in mm]),np.float32([k[p.trainIdx].pt for p in mm]),ransacReprojThreshold=5); H.append((np.hypot(M[0,0],M[1,0]),M)); print(i,"cabeça: escala %.3f giro %.1f pares %d"%(H[-1][0],np.degrees(np.arctan2(M[1,0],M[0,0])),inl.sum()))
CIN=[(217,372),(162,413),(228,353),(207,319),(210,368),(162,413),(226,351),(205,317)]
E0=.85; W_,H_,CH=1240,1200,1170; XQ=560; VOO=.65
DX=[30,20,4,10,0,24,-4,14]
LONGE={2:[(322,287),(330,250),(420,250),(420,330),(385,480),(285,440),(280,400),(300,380),(262,368),(296,325)],3:[(312,303),(345,290),(420,340),(450,420),(530,415),(530,480),(455,540),(410,500),(360,405),(264,350),(290,322)]}
LAG=[-9,-15,11,13,-9,-15,11,13]; P=[]
for i,o in enumerate(S):
    # aba do chapéu atrasa em relação ao sobe e desce
    Y,X=np.mgrid[0:1536,0:1024].astype(np.float32); Mi=cv2.invertAffineTransform(H[i][1]); x0=Mi[0,0]*X+Mi[0,1]*Y+Mi[0,2]; y0=Mi[1,0]*X+Mi[1,1]*Y+Mi[1,2]
    ss=lambda t:(lambda t:t*t*(3-2*t))(np.clip(t,0,1)); w=ss((640-x0)/170)*ss((y0-250)/50)*ss((478-y0)/35)
    a=o[...,3:]/255; pm=np.dstack([o[...,:3]*a,o[...,3]]).astype(np.float32); pm=cv2.remap(pm,X,(Y-LAG[i]*w).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT)
    s=E0/H[i][0]; cx,cy=[c*1024/480 for c in CIN[i]]
    r=o[int(cy)-70:int(cy)+70,int(cx)-130:int(cx)+130]; hs=cv2.cvtColor(r[...,:3].clip(0,255).astype('u1'),cv2.COLOR_BGR2HSV); bm=(hs[...,0]<14)&(hs[...,1]>140)&(hs[...,2]>60)&(hs[...,2]<175)&(r[...,3]>200)
    qx=cx+np.median(np.where(bm)[1])-130 if bm.sum()>1500 else cx
    pe=np.where(o[...,3]>128)[0].max(); ch=CH if i%4!=3 else CH-(1466-pe)*E0*VOO
    ty=ch-pe*s; tx=XQ-qx*s+DX[i]; r=cv2.warpAffine(pm,np.float32([[s,0,tx],[0,s,ty]]),(W_,H_),flags=cv2.INTER_AREA if 0 else cv2.INTER_CUBIC)
    A=np.clip(r[...,3:],0,255); c=np.where(A>4,r[...,:3]/np.maximum(A/255,.02),20); f=np.clip(np.dstack([c,A])+.5,0,255).astype('u1'); 
    if i in LONGE:
        z=np.zeros((H_,W_),np.float32); cv2.fillPoly(z,[(np.array(LONGE[i])*2+(DX[i],0)).astype(int)],1.,16); z=cv2.GaussianBlur(z,(0,0),1.2)[...,None]; f[...,:3]=(f[...,:3]*(1-z*(1-np.array((.80,.72,.72))))).astype('u1')
    P.append(f); cv2.imwrite(f"{D}{i:02d}.png",f)
    ys,xs=np.where(A[...,0]>128); print(i,"cinto x",round(qx),"caixa",xs.min(),xs.max(),ys.min(),ys.max(),"toca borda",bool(A[0].max()or A[-1].max()or A[:,0].max()or A[:,-1].max()),"verde",int(((c[...,1]>np.maximum(c[...,0],c[...,2])+12)&(A[...,0]>40)).sum()))
json.dump({"q_por_fase":[2]*8,"ciclo":True},open(D+"info.json","w"))
BG=np.array((216,226,236)); f=lambda p:(p[...,:3]*(p[...,3:]/255.)+BG*(1-p[...,3:]/255.)).astype('u1')
Q=[f(p) for p in P]; L=[]
for i,q in enumerate(Q):
    z=q.copy(); cv2.line(z,(0,CH+2),(W_,CH+2),(150,140,130),3); cv2.putText(z,str(i),(30,90),0,2.5,(60,50,40),6); L.append(cv2.resize(z,(620,600),interpolation=3))
cv2.imwrite(D+"folha.jpg",np.vstack([np.hstack(L[:4]),np.hstack(L[4:])]))
shutil.rmtree(D+"t/f",ignore_errors=True); os.makedirs(D+"t/f")
for k in range(72):   # chão corre para mostrar se o pé escorrega
    z=Q[(k//2)%8].copy(); z[CH+2:]=(170,190,205)
    for x in range(-(k*157)%930-930,W_,930): cv2.rectangle(z,(x,CH+8),(x+120,CH+16),(120,135,150),-1)
    cv2.imwrite(f"{D}t/f/{k:03d}.png",z)
subprocess.run(f"ffmpeg -v error -y -framerate 24 -i {D}t/f/%03d.png -pix_fmt yuv420p -c:v libx264 -threads 1 -crf 16 {D}teste.mp4",shell=True,check=True)
