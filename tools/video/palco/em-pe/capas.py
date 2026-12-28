from planos import *
from planos import _cel
def raios(q,c1,c2,cx=.5,cy=.42,n=22,k=.55):
    Y,X=np.mgrid[0:H,0:W].astype(np.float32); a=np.arctan2(Y-H*cy,X-W*cx); m=(np.sin(a*n)>0).astype(np.float32); m=cv2.GaussianBlur(m,(0,0),2)[...,None]; r=np.clip(np.hypot(X-W*cx,Y-H*cy)/(H*.62),0,1)[...,None]
    c=np.array(c1,np.float32)*m+np.array(c2,np.float32)*(1-m); q.q[:]=(q.q*(1-k)+c*k)*(1.12-.45*r)
def contorno(n,g=16,cor=(255,255,255)):
    o=f"{n}_ct"; im=tex(n); im=cv2.copyMakeBorder(im,g+4,0,g+4,g+4,cv2.BORDER_CONSTANT); a=im[...,3]; m=cv2.GaussianBlur(cv2.dilate(a,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*g+1,2*g+1))),(0,0),1.5).astype(np.float32)/255; al=a[...,None]/255.; c=im[...,:3]*al+np.array(cor,np.float32)*(1-al); cv2.imwrite(f"tx/{o}.png",np.dstack([c,m*255]).astype(np.uint8)); return o
def txt(q,t,y,tam,cor=(255,255,255),caixa=None,g=-4,x=.5):
    o=letra(t,tam,cor,.13,caixa,900,g,(255,255,255) if caixa else None); s=o.copy(); s[...,:3]=0; s[...,3]*=.55; e=min(1,W*.95/o.shape[1]); poe(q.q,cv2.GaussianBlur(s,(0,0),9),W*x+10,H*y+16,e); poe(q.q,o,W*x,H*y,e)
def seta(q,p0,p1,p2,cor=(40,40,235),l=34):
    P=np.array([[(1-t)**2*p0[i]+2*(1-t)*t*p1[i]+t*t*p2[i] for i in(0,1)] for t in np.linspace(0,1,40)])*[W,H]; a=P[-1]-P[-4]; a/=np.hypot(*a); n=np.array([-a[1],a[0]]); B=P[-1]; pt=np.array([B+a*80,B+n*78-a*30,B-n*78-a*30])
    im=np.clip(q.q,0,255).astype(np.uint8).copy()
    for c,e in(((255,255,255),24),(cor,0)): cv2.polylines(im,[P.astype(np.int32)],False,c,l+e,cv2.LINE_AA); z=pt.mean(0); cv2.fillPoly(im,[(z+(pt-z)*(1+e/52)).astype(np.int32)],c,cv2.LINE_AA)
    q.q[:]=im
def salva(q,n): im=np.clip((q.q-128)*1.10+132,0,255); cv2.imwrite(f"capas/{n}.jpg",im,[1,92])
# 1. ele chama o dono de caseiro, embaixo do retrato dele
q=Q("manha",1.1,.5,.4); raios(q,(120,220,255),(60,170,250),.5,.35,k=.45); arco(q,.5,.68,.64,1.); q.c(contorno("vi_aponta"),.755,1.05,.66); q.c(contorno("do_calado"),.27,.97,.52); txt(q,"DONO",.415,140,(255,255,255),(36,86,170),-3,.29); txt(q,"CASEIRO?",.91,250,(255,226,40),(200,28,28),-3); salva(q,"capa-1-caseiro")
# 2. a velha sai com os moveis
q=Q("coz",1.1,.5,.4); raios(q,(60,60,210),(40,34,120),.4,.40,k=.62); q.c(contorno("mae_senta"),.29,.86,.68); q.c(contorno("vi_aponta"),.79,1.04,.76); txt(q,"E ESSA",.805,200,(255,255,255),None,-3,.42); txt(q,"VELHA?",.91,310,(255,226,40),None,-3); salva(q,"capa-2-velha")
# 3. o audio
q=Q("leilaox",1.1,.5,.4); raios(q,(150,110,20),(90,50,10),.5,.45,k=.60); q.c(contorno("vi_palido"),.66,1.04,.78); q.c(contorno("n_cel"),.25,1.08,.50,rol=-.12); m,s=_cel(); 
celular(q,"",True,.55,.25,1.08,.485,rol=-.12); txt(q,"O ÁUDIO",.10,240,(255,255,255),None,-3); txt(q,"VAZOU",.215,310,(255,226,40),None,-3); salva(q,"capa-3-audio")
