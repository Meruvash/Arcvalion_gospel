"""quanto a cabeça estica/encolhe (%, pior ponto) em cada desenho do Dr., antes e depois"""
import numpy as np, math
from PIL import Image
sm=lambda t:(lambda u:u*u*(3-2*u))(np.clip(t,0,1))
def el(c,rx,ry): return lambda X,Y: sm((1.45-np.sqrt(((X-c[0])/rx)**2+((Y-c[1])/ry)**2))/.75)
cab=lambda y0,y1,x0=None,x1=None: (lambda X,Y: sm((y1-Y)/(y1-y0))*(1 if x0 is None else sm((X-x0)/(x1-x0))))
mao=lambda X,Y: sm((750-Y)/100)*sm((np.where(Y<430,314,350)-X)/(np.where(Y<430,38,42)))
def campo(X,Y,regs,angs):
    dx=0*X;dy=0*X
    for (w,(jx,jy)),a in zip(regs,angs):
        W=w(X,Y);x,y=X-jx,Y-jy;c,s=math.cos(a),math.sin(a); dx=dx+W*(x*c-y*s-x);dy=dy+W*(x*s+y*c-y)
    return X+dx,Y+dy
def mede(n,regs,angs,corte):
    A=np.array(Image.open(f"tx/{n}.png").convert("RGBA"))[...,3]>128; H,W=A.shape; X,Y=np.meshgrid(np.arange(0,W,4.),np.arange(0,H,4.)); M=A[::4,::4]&corte(X,Y); U,V=campo(X,Y,regs,angs)
    Ux,Uy=np.gradient(U,4,axis=1),np.gradient(U,4,axis=0);Vx,Vy=np.gradient(V,4,axis=1),np.gradient(V,4,axis=0)
    J=np.stack([np.stack([Ux,Uy],-1),np.stack([Vx,Vy],-1)],-2)[M]; s=np.linalg.svd(J,compute_uv=False); return round(100*(s.max()-1),1),round(100*(s.min()-1),1)
if __name__=="__main__":
    hd=lambda X,Y:(X>314)&(Y<np.where(X<480,420,450))
    for a in([.035,-.09],[.035,.03],[.07,-.05]): print("dedo antes",a,mede("dr_dedo",[(el((525,230),240,280),(500,440)),(el((220,520),170,300),(180,1050))],a,hd))
    N=[(cab(450,590,276,314),(500,440)),(mao,(190,690))]
    for a in([.035,-.12],[.035,.05],[.04,0]): print("dedo depois",a,mede("dr_dedo",N,a,hd))
    for n,c,rx,ry,j,y0,y1 in(("dr_olha",(265,110),105,130,(225,215),198,262),("dr_abre",(611,200),230,270,(600,400),390,530),("dr_final",(502,230),210,280,(510,450),440,580)):
        h=lambda X,Y:Y<y0-8
        print(n,"antes",mede(n,[(el(c,rx,ry),j)],[.05],h),"depois",mede(n,[(cab(y0,y1),j)],[.05],h))
