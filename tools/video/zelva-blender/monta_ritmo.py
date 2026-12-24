import sys,os,json,subprocess,math; sys.path.insert(0,"../filho"); AQ=os.path.dirname(os.path.abspath(__file__)); os.chdir("../filho" if os.path.exists("../filho") else AQ+"/../filho"); import filme as Fm; os.chdir(AQ)
import cv2,numpy as np
from concurrent.futures import ProcessPoolExecutor
from filme import ch,desl,final,particulas,cola,texto,lerp,ease,out,luz,tw,W,H
N=365; s_=math.sin
def im(p,z=1,fx=540,fy=960):
    q=cv2.imread(p).astype(np.float32); e=W/q.shape[1]; M=np.float32([[e*z,0,540-fx*z],[0,e*z,960-fy*z]]); q=cv2.warpAffine(q,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    if e>1.05: q=np.clip(q+(q-cv2.GaussianBlur(q,(0,0),1.6))*.5,0,255)
    return q
def perto(n,t,i,fx,fy,z,rot=0,pin=()):
    """câmera exata sobre a prancha: centro (fx,fy) em px da prancha e escala z (1 = prancha cobre a tela)"""
    b=1.27*z; mx=max(0,512-540/b); my=max(0,768-960/b); fx=min(512+mx,max(512-mx,fx)); fy=min(768+my,max(768-my,fy))
    return Fm.camada(Fm.F(n),x=540+(512-fx)*b,y=960+(768-fy)*b,z=b,rot=rot,ferve=1.0,quadro=i,pinos=pin)[...,:3]
def E(t,a,b): return ease((t-a)/(b-a))
def p1(t,i,d=1.42):   # da muda na terra ao sorriso de quem planta
    k=out(max(0,t-.18)/(d-.18)); q=perto("e1",t,i,lerp(440,512,k),lerp(1060,700,k),lerp(2.3,1.0,k),lerp(-2,0,k),[(320,1010,260,220,0,16*max(0,s_(min(1,t/.5)*3.14)),0,1)]); return particulas(q,t,26,3,(60,90,170),20,-60,(3,8),op=.6*(1-k))
def p2(t,i,d=.70):    # o martelo bate e engole a tela
    k=E(t,0,.30); q=perto("e2",t,i,500,lerp(620,880,k),lerp(1.02,1.12,k),lerp(2,-1,k)); f=(t-.40)/.30
    if f>0: q=desl(np.clip(perto("e2",t,i,lerp(500,470,f),lerp(880,1235,ease(f)),1.12*math.exp(1.55*f*f),-1),0,255),(540,960,1.12),f,.5); 
    if .28<t<.42: q=255-(255-q)*(1-.5*(1-(t-.28)/.14))
    return q
def p3(t,i,d=1.38):   # a única volta 3D: mostra de que lado da cerca está a obra
    k=t/d; fr=int(round(lerp(6,104,k*.55+.45*ease(k)))); q=im(f"b/{fr:04d}.png"); 
    if t<.16: x=1-t/.16; q=desl(np.clip(q,0,255),(540,960,1.5),x**2,.9*x); q=q*(1-.5*x)+np.array((170,165,165),np.float32)*.5*x
    return q
def p4(t,i,d=1.78):   # o dono: a raiva vira esperança; no fim, mergulho nos olhos
    k=E(t,0,1.4); z=lerp(1.0,1.22,k); f=max(0,(t-1.52)/(d-1.52)); z*=math.exp(.634*f*f); q=perto("e4",t,i,512,lerp(700,545,max(k*.6,ease(f))),z,0,[(512,470,420,120,0,-9*E(t,.1,.45),0,1),(512,900,300,130,0,3*s_(tw(t)*7),0,1)]); q=luz(q,540,200,1300,(120,215,255),.10+.26*E(t,.1,.7)); return q if f<=0 else desl(np.clip(q,0,255),(540,960,1.10),1,.9*f)
def p5(t,i,d=.80):    # olhos do vizinho: mesmo enquadramento, recuo
    k=out(t/.62); q=perto("e5a",t,i,512,lerp(650,700,k),lerp(2.3,1.02,k),lerp(-3,0,k),[(512,880,330,120,0,-6*k,0,1.02)]); x=max(0,1-t/.2); return q if x<=0 else desl(np.clip(q,0,255),(540,960,1.12),1,x)
def p5b(t,i,d=1.37):  # do buraco vazio até quem leva o mourão embora
    k=E(t,.12,.95); a=abs(s_(t*8.2)); q=perto("e5b",t,i,lerp(190,560,k),lerp(1080,690,k),lerp(1.75,1.0,k)*(1+.05*E(t,.95,1.4)),lerp(-3,.5,k)+.4*s_(t*8.2)); v=max(0,s_(E(t,.12,.95)*3.14)); q=cv2.blur(q.astype(np.float32),(int(1+26*v),1)) if v>.35 else q; return particulas(q,t,40,5,(90,120,200),60,-50,(3,9),op=.5)
def dr(i,t,punch=True):
    q=im(f"c/{min(186,max(0,i-178)):04d}.png"); return q
def p6(t,i): return dr(i,t)
def p7(t,i,d=1.16):   # o vizinho entra em quadro pedindo silêncio
    k=out(t/.34); q=perto("e7",t,i,lerp(250,470,k),lerp(700,690,k),lerp(1.35,1.04,k)*(1+.10*E(t,.35,1.16)),lerp(5,0,k),[(480,440,140,320,0,-10*(1-k),0,1)]); return q
def p8(t,i,d=1.88):   # mesma pose, o tempo passa: a obra cresce e ele calado
    z=lerp(1.0,1.16,E(t,0,d)); f=lambda n:perto(n,t,i,lerp(512,600,E(t,0,d)),lerp(768,640,E(t,0,d)),z); a,b=.56,1.14
    def tr(A,B,k):
        x=np.arange(W,dtype=np.float32)[None,:,None]/W; m=np.clip((k*1.3-x)/.3,0,1); bo=np.exp(-((k*1.3-.15-x)/.10)**2)*.35; q=A*(1-m)+B*m; return 255-(255-q)*(1-bo)
    if t<a-.12: return f("e8a")
    if t<a+.12: return tr(f("e8a"),f("e8b"),(t-a+.12)/.24)
    if t<b-.12: return f("e8b")
    if t<b+.14: return tr(f("e8b"),f("e8c"),(t-b+.12)/.26)
    return f("e8c")
CN=[(0,1.42,p1),(1.42,2.12,p2),(2.12,3.50,p3),(3.50,5.28,p4),(5.28,6.08,p5),(6.08,7.45,p5b),(7.45,9.72,p6),(9.72,10.88,p7),(10.88,12.76,p8),(12.76,99,p6)]
CH=[(6.08,(1,0)),(7.45,(-1,0)),(9.72,(1,0)),(10.88,(0,1)),(12.76,(0,-1))]  # chicotes entre lugares diferentes
exec(open("monta.py").read().split("def ler(i)")[0].split("def leg():")[1].join(["def leg():",""]))
NA=178
def pl(j,t,i): a,b,f=CN[j]; t=min(max(t,a),b-1e-3); return f(t-a,int(round(t*24)))
def quad(i):
    t=i/24; q=None; SP,EP=.12,.16
    for c,(dx,dy) in CH:
        if c-SP<t+1e-6<c+EP:
            n=next(j for j,x in enumerate(CN) if abs(x[1]-c)<1e-6); x=(t-c+SP)/(SP+EP); k=x**3*(x*(6*x-15)+10); v=30*x*x*(1-x)**2/(SP+EP)/24; A,B=[np.clip(pl(j,t,i),0,255).astype(np.float32) for j in(n,n+1)]; mv=lambda m,d:cv2.warpAffine(m,np.float32([[1,0,-dx*W*d],[0,1,-dy*H*d]]),(W,H)); q=cv2.blur(mv(A,k)+mv(B,k-1),(int(abs(dx)*W*v*.5)|1,int(abs(dy)*H*v*.5)|1))
    if q is None: q=pl(next(j for j,(a,b,f) in enumerate(CN) if a<=t+1e-6<b),t,i)
    q=particulas(np.clip(q,0,255).astype(np.float32),t,26,3,(150,210,250),24,-30,(2,5),op=.45); q=final(np.clip(q,0,255),i).astype(np.float32)
    for s,a,b in leg():
        if a-.03<=t<b: k=min(1,(t-a+.05)/.09); q=cola(q,texto(s,"../filho/Jost.ttf",84,800,(255,214,40),10),540,1560,lerp(.93,1,k),k)
    cv2.imwrite(f"fin/{i:04d}.jpg",np.clip(q,0,255).astype(np.uint8),[1,96])
if __name__=="__main__":
    A=[int(x) for x in sys.argv[1:]] or list(range(N))
    with ProcessPoolExecutor(4) as ex: list(ex.map(quad,A,chunksize=4))
