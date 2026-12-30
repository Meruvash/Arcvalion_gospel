"""Boca de desenho que já nasce aberta: a mesma boca fecha e abre, e o queixo acompanha (deformação vertical local)."""
import cv2,numpy as np,sys,json,os
G=dict(X=.34,A=.24,B=.46,C=.78,D=1.,E=.72,F=.52,G=.42,H=.86); M_=dict(X=.55,A=.35,B=.9,C=1.45,D=1.9,E=1.35,F=1.1,G=.8,H=1.6)   # G: boca bem aberta; M_: boca entreaberta
J=json.load(open("abertas.json"))      # nome: [y_labio_cima, y_labio_baixo, x0, x1, "g"|"m", [olhos]]
def boca2(im,p,f):
    y0,y1,x0,x1,m=p[:5]; k=(G if m=="g" else M_)[f]; k=1+(k-1)*.55 if m=="p" else k; h,w=im.shape[:2]; a=y1-y0; mg=max(24,.55*(x1-x0)); q=70; im=cv2.copyMakeBorder(im,0,q,0,0,cv2.BORDER_REPLICATE if im[-1,:,3].max()>200 else cv2.BORDER_CONSTANT); Y,X=np.mgrid[0:h+q,0:w].astype(np.float32)
    sm=lambda t:(lambda u:u*u*(3-2*u))(np.clip(t,0,1)); W=sm((X-x0+mg)/mg)*sm((x1+mg-X)/mg); F=max(a*2.4,60)
    kk=1+(k-1)*W; yb=y0+a*kk                                      # novo lábio de baixo
    d=np.clip((Y-yb)/F,0,1); sh=(a-a*kk)*(1-d)**2*(1+2*d)          # abaixo do lábio o deslocamento some aos poucos
    s=np.where(Y<=y0,Y,np.where(Y<=yb,y0+(Y-y0)/kk,Y+sh)); return cv2.remap(im,X,s.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT)[:h]
if __name__=="__main__":
    os.makedirs("tx/b",exist_ok=True); T=[]
    from bocas import boca
    for n in sys.argv[1:] or J:
        im=cv2.imread(f"tx/{n}.png",-1); p=J[n]
        for f in G:
            o=boca2(im,p,f); cv2.imwrite(f"tx/b/{n}_{f}.png",o)
            if f in "ABCD":
                l=max(p[3]-p[2],p[1]-p[0])*2; cx,cy=(p[2]+p[3])//2,(p[0]+p[1])//2; k=o[...,3:]/255.; r=(o[...,:3]*k+170*(1-k)).astype(np.uint8); r=r[max(0,cy-l):cy+l,max(0,cx-l):cx+l]; T.append(cv2.resize(r,(230,230)))
    while len(T)%8: T.append(T[0]*0)
    cv2.imwrite("f2.jpg",np.vstack([np.hstack(T[i:i+8]) for i in range(0,len(T),8)]))
