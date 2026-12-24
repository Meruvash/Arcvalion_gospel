import cv2,numpy as np
rng=np.random.default_rng(4)
def corta(n):
    im=cv2.imread(f"img/{n}.png").astype(np.float32); b,g,r=cv2.split(im); k=g-np.maximum(b,r); al=np.clip(1-(k-18)/90,0,1); al=cv2.GaussianBlur(cv2.erode(al,np.ones((3,3))),(0,0),.7); g=np.minimum(g,np.maximum(b,r)*1.02)
    ys,xs=np.where(al>.5); x0,x1,y0,y1=xs.min()-6,xs.max()+7,ys.min()-6,ys.max()+3; o=np.dstack([b,g,r,al*255])[max(0,y0):y1,max(0,x0):x1]
    cor=o[...,:3].astype(np.uint8); m=(o[...,3]<250).astype(np.uint8); cor=cv2.inpaint(cor,m,3,cv2.INPAINT_TELEA) if False else cor
    cv2.imwrite(f"tx/{n}.png",np.dstack([cor,o[...,3]]).astype(np.uint8))
    a=(o[...,3]>128).astype(np.uint8); d=cv2.distanceTransform(a,cv2.DIST_L2,5); h=o.shape[0]; p=np.sqrt(np.clip(d/(h*.075),0,1)); np.save(f"tx/{n}_z.npy",cv2.GaussianBlur(p,(0,0),h*.008)); print(n,o.shape)
for n in("k_do","k_vi"): corta(n)
def risco(im,x,y,L,a,e,c): cv2.line(im,(int(x),int(y)),(int(x+L*np.cos(a)),int(y+L*np.sin(a))),c,e,cv2.LINE_AA)
# tijolo
W,H=1024,1024; t=np.zeros((H,W,3),np.uint8)+np.array((42,28,40),np.uint8)
for j in range(16):
    for i in range(-1,9):
        x=i*128+(j%2)*64; y=j*64; c=np.array((58,74,190))+rng.integers(-16,17); cv2.rectangle(t,(x+4,y+4),(x+124,y+60),tuple(int(v) for v in np.clip(c,0,255)),-1)
        for _ in range(2): risco(t,x+rng.integers(12,90),y+rng.integers(12,52),rng.integers(8,26),0.05,2,(40,40,120))
cv2.imwrite("tx/tijolo.png",t)
# madeira
t=np.zeros((1024,256,3),np.uint8)+np.array((60,138,214),np.uint8)
for _ in range(60): x=rng.integers(0,256); y=rng.integers(0,1024); risco(t,x,y,rng.integers(30,170),np.pi/2,int(rng.integers(1,4)),(34,78,140))
cv2.imwrite("tx/madeira.png",t)
# terra vermelha pintada: manchas largas, sulcos e pedrinhas a tinta
N=2048; n=sum(cv2.resize(rng.random((k,k)).astype(np.float32),(N,N),interpolation=cv2.INTER_CUBIC)*w for k,w in((6,.5),(18,.3),(60,.2))); n=(n-n.min())/(n.max()-n.min())
A=np.array((44,58,132),np.float32); B=np.array((62,96,196),np.float32); C=np.array((84,130,226),np.float32); q=np.digitize(n,[.42,.62]); t=np.where((q==0)[...,None],A,np.where((q==1)[...,None],B,C)); t=cv2.GaussianBlur(t,(0,0),3).astype(np.uint8).copy()
for _ in range(1500): risco(t,rng.integers(0,N),rng.integers(0,N),rng.integers(6,30),rng.normal(0,.3),int(rng.integers(1,3)),(30,34,78))
for _ in range(500):
    x,y,r=rng.integers(0,N),rng.integers(0,N),rng.integers(3,8); cv2.ellipse(t,(int(x),int(y)),(int(r),int(r*.7)),0,0,360,(96,130,206),-1,cv2.LINE_AA); cv2.ellipse(t,(int(x),int(y)),(int(r),int(r*.7)),0,0,360,(26,26,58),1,cv2.LINE_AA)
cv2.imwrite("tx/terra.png",t)
# Dr. Pelicioni falando: as quatro bocas com o mesmo recorte
caixa=None
for n in("dr_a","dr_b","dr_c","dr_d"):
    im=cv2.imread(f"img/{n}.png").astype(np.float32); b,g,r=cv2.split(im); k=g-np.maximum(b,r); al=np.clip(1-(k-18)/90,0,1); al=cv2.GaussianBlur(cv2.erode(al,np.ones((3,3))),(0,0),.7); g=np.minimum(g,np.maximum(b,r)*1.02); o=np.dstack([b,g,r,al*255])
    if caixa is None: ys,xs=np.where(al>.5); caixa=(ys.min()-6,1530,max(0,xs.min()-6),xs.max()+7)
    o=o[caixa[0]:caixa[1],caixa[2]:caixa[3]]; cv2.imwrite(f"tx/{n}.png",o.astype(np.uint8))
    if n=="dr_a":
        a=(np.pad(o[...,3],((0,300),(0,0)),mode="edge")>128).astype(np.uint8); d=cv2.distanceTransform(a,cv2.DIST_L2,5)[:o.shape[0]]; h=o.shape[0]; z=np.sqrt(np.clip(d/(h*.10),0,1)); z=cv2.GaussianBlur(z,(0,0),h*.010)
    np.save(f"tx/{n}_z.npy",z); print(n,o.shape)
corta("k_do2")
