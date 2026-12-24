"""Colorista: leva pele e chapéu à cor da ficha (medida pelo guardião). Só essas regiões; contorno e brilho ficam."""
import cv2,numpy as np,glob,os,shutil,sys
def lab(i): return cv2.cvtColor(i[...,:3].astype(np.float32)/255,cv2.COLOR_BGR2LAB)
def masc(i):
    L=lab(i); h=cv2.cvtColor(i[...,:3],cv2.COLOR_BGR2HSV); H,S,V=h[...,0].astype(int),h[...,1],h[...,2]; a=i[...,3]>120
    pele=a&(H>=4)&(H<=15)&(S>95)&(V>95); chap=a&(H>=16)&(H<=29)&(S>95)&(V>110); return L,pele,chap
def med(n,sel=None):
    i=cv2.imread(f"tx/{n}.png",-1); L,p,c=masc(i); return [np.median(L[m],0) for m in(p,c)]
def aplica(arq,dst,alvo,f,faixa=None):
    i=cv2.imread(arq,-1); L,p,c=masc(i)
    if faixa is not None: Z=np.zeros(p.shape,bool); x0,x1,y0,y1=[int(v*s) for v,s in zip(faixa,(p.shape[1],)*2+(p.shape[0],)*2)]; Z[y0:y1,x0:x1]=1; p&=Z; c&=Z
    o=L.copy()
    for m,al in((p,alvo[0]),(c,alvo[1])):
        if al is None or m.sum()<500: continue
        d=(np.array(al)-np.median(L[m],0))*f; w=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.0)[...,None]*m[...,None]; o=o+w*d
    b=np.clip(cv2.cvtColor(o.astype(np.float32),cv2.COLOR_LAB2BGR)*255,0,255); r=i.copy(); r[...,:3]=np.where((p|c)[...,None],b,i[...,:3]).astype(np.uint8); cv2.imwrite(dst,r)
if __name__=="__main__":
    for n in "do_assina do_aflito do_rasga do_corre do_orelha do_novela dn_final".split(): print(n,[np.round(x).astype(int).tolist() for x in med(n)])
