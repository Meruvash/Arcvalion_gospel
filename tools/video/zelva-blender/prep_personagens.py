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
# Dr. Pelicioni: duas poses, quatro bocas cada. Tudo alinhado pelos óculos e na mesma escala de cabeça.
def verde(n):
    im=cv2.imread(f"img/{n}.png").astype(np.float32); b,g,r=cv2.split(im); k=g-np.maximum(b,r); al=np.clip(1-(k-18)/90,0,1); al=cv2.GaussianBlur(cv2.erode(al,np.ones((3,3))),(0,0),.7); g=np.minimum(g,np.maximum(b,r)*1.02); return np.dstack([b,g,r,al*255])
def cabeca(o):   # topo e eixo da cabeça, largura na altura das orelhas
    a=o[...,3]>128; y0=int(np.where(a.any(1))[0][0]); L=[(np.where(a[y])[0]) for y in range(y0+60,y0+260)]; w=[l[-1]-l[0] for l in L]; k=int(np.argmax(w[:170])); return y0,(L[k][0]+L[k][-1])/2,w[k]
ref=cabeca(verde("dr_a2"))
for suf in("","2"):
    y0,x0,w0=cabeca(verde("dr_a"+suf)); e=ref[2]/w0; M=np.float32([[e,0,700-x0*e],[0,e,30-y0*e]]); print(suf,y0,x0,w0,round(e,3))
    for n in "abcd":
        o=verde(f"dr_{n}{suf}"); o[...,:3]*=o[...,3:]/255; o=cv2.warpAffine(o,M,(1400,1500),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT); a=o[...,3:]/255; o[...,:3]=np.where(a>.004,o[...,:3]/np.maximum(a,.004),0); cv2.imwrite(f"tx/dr_{n}{suf}.png",np.clip(o,0,255).astype(np.uint8))
    al=(np.pad(o[...,3],((0,300),(0,0)),mode="edge")>128).astype(np.uint8); d=cv2.distanceTransform(al,cv2.DIST_L2,5)[:1500]; z=cv2.GaussianBlur(np.sqrt(np.clip(d/150,0,1)),(0,0),15); z=(z+z[:,::-1])/2; np.save(f"tx/dr{suf}_z.npy",z)
corta("k_do2")
