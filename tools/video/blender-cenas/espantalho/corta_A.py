"""recorte do DESENHO A: separa a cor do verde de verdade (fio de cabelo e palha inteiros, sem borda verde).
uso: python3 corta_A.py nome ...   es_*: mesma janela do f_es (topo só cresce se precisar), alinhado pelo pau e pelos sapatos"""
import cv2,numpy as np,sys,os
def chave(im):
    im=im.astype(np.float32); bd=np.vstack([im[:6].reshape(-1,3),im[-6:].reshape(-1,3)]); bg=np.median(bd,0); k=im[...,1]-np.maximum(im[...,0],im[...,2]); K=bg[1]-max(bg[0],bg[2])
    al=np.clip(1-(k-10)/(K*.90-10),0,1); al[al<.06]=0; al[al>.95]=1
    c=(im-(1-al[...,None])*bg)/np.maximum(al,.15)[...,None]; c=np.clip(c,0,255); c[...,1]=np.minimum(c[...,1],np.maximum(c[...,0],c[...,2])*.97+1)
    # o que é pouco opaco pega a cor do vizinho opaco
    m=(al>.85).astype(np.uint8); d=cv2.inpaint(c.astype(np.uint8),((al<.6)&(cv2.dilate(m,np.ones((9,9)))>0)).astype(np.uint8),3,cv2.INPAINT_TELEA).astype(np.float32); c=np.where((al<.6)[...,None],np.minimum(c,d),c)
    # poeira solta
    n,lb,st,_=cv2.connectedComponentsWithStats((al>.1).astype(np.uint8)); 
    for i in range(1,n):
        if st[i,4]<30: al[lb==i]=0
    c[al==0]=40; return np.dstack([c,al*255]).astype(np.uint8)
def janela(o):
    ys,xs=np.where(o[...,3]>127); return max(0,xs.min()-4),max(0,ys.min()-4),xs.max()+5,ys.max()+5
def cinza(im): return cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
if __name__=="__main__":
    B=cv2.imread("img/f_es.png"); jx0,jy0,jx1,jy1=5,88,1018,1487   # origem real do recorte tx/f_es.png
    t=cv2.imread("tx/f_es.png",-1).shape; 
    k=(B[...,1].astype(int)-np.maximum(B[...,0],B[...,2])); 
    for n in sys.argv[1:]:
        im=cv2.imread(f"img/{n}.png")
        if n=="f_es": o=chave(im)[jy0:jy0+t[0],jx0:jx0+t[1]]
        elif n.startswith("es_"):
            msk=np.zeros(B.shape[:2],np.uint8); msk[1000:1480,440:780]=255; msk[90:150,460:560]=255; msk[480:610,840:1010]=255
            sf=cv2.SIFT_create(4000); k1,d1=sf.detectAndCompute(cinza(B),msk); k2,d2=sf.detectAndCompute(cinza(im),cv2.dilate(msk,np.ones((41,41))))
            g=[a for a,b in cv2.BFMatcher().knnMatch(d2,d1,k=2) if a.distance<.75*b.distance]
            M,inl=cv2.estimateAffinePartial2D(np.float32([k2[a.queryIdx].pt for a in g]),np.float32([k1[a.trainIdx].pt for a in g]),ransacReprojThreshold=2.5)
            e=float(np.hypot(M[0,0],M[1,0])); L=f"{n}: {int(inl.sum())}/{len(g)} pontos, escala {e:.4f}, desvio x {M[0,2]+(e-1)*512:.1f} y {M[1,2]+(e-1)*768:.1f}"
            pad=0; im=cv2.warpAffine(im,M,(1024,1536),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
            # a ponta esquerda da travessa cabe na janela
            Y,X=np.mgrid[0:1536,0:1024].astype(np.float32); xs=np.where((Y>465)&(Y<625)&(X<70),X+(-1-(jx0+2))*np.clip((70-X)/(70-jx0-2),0,1.2),X); im=cv2.remap(im,xs.astype(np.float32),Y,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
            o=chave(im); x0,y0,x1,y1=janela(o); extra=(x0-jx0,y0-jy0,x1-jx1,y1-jy1); top=jy0-78 if n in("es_rega_3","es_rega_4") else jy0; H=jy0-top; o=o[top:top+H+t[0],jx0:jx0+t[1]]
            L+=f", tela {o.shape[1]}x{o.shape[0]}, topo +{H}px (altura = altura do f_es x {o.shape[0]/t[0]:.4f}), folga {tuple(map(int,extra))}"
            A={l.split(':')[0]:l for l in open("alinha_A.txt").read().splitlines()} if os.path.exists("alinha_A.txt") else {}; A[n]=L; open("alinha_A.txt","w").write("\n".join(A.values())+"\n"); print(L)
        else: o=chave(im); x0,y0,x1,y1=janela(o); o=o[y0:y1,x0:x1]; print(n,o.shape)
        cv2.imwrite(f"tx/{n}.png",o)
