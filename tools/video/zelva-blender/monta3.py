import json; import monta2 as M2; from monta2 import *
import subprocess
TP=json.load(open("v2/tempos.json")); T=TP["T"]; N=int(round(T*24)); WD=TP["w"]; TX=TP["tx"]
a_=np.frombuffer(subprocess.check_output("ffmpeg -v error -i v2/voz.wav -ar 24000 -f s16le -".split()),np.int16)/32768.
_e=np.array([np.sqrt((a_[max(0,k*1000-200):k*1000+1200]**2).mean()+1e-12) for k in range(len(a_)//1000)]); _m=np.percentile(_e[_e>.01],88)
def boca(t):   # 0 fechada, 1 meia, 2 aberta; em "dois"
    k=int(t*12)*2; v=_e[k:k+2].max()/_m if k<len(_e) else 0; return 0 if v<.16 else 1 if v<.62 else 2
def pisca(t): return (t*1.0)%2.7<.12
@Fm.functools.lru_cache(None)
def tx(n): o=cv2.imread(f"tx/{n}.png",-1).astype(np.float32); o[...,:3]*=o[...,3:]/255; return o
@Fm.functools.lru_cache(None)
def plate(): return cv2.imread("pl/0000.png").astype(np.float32)
def perto(n,t,i,fx,fy,z,rot=0,pin=()):
    L=n in("m0","m9","m11","m15"); h=1836 if L else 1536; b=(1.062 if L else 1.27)*z; fy=fy+170 if L else fy; mx=max(0,512-540/b); my=max(0,h/2-960/b); fx=min(512+mx,max(512-mx,fx)); fy=min(h/2+my,max(h/2-my,fy))
    return Fm.camada(Fm.F(n+("L" if L else "")),x=540+(512-fx)*b,y=960+(h/2-fy)*b,z=b,rot=rot,ferve=1.0,quadro=i,pinos=pin)[...,:3]
def drp(t,z,pose="2",y=430):
    """Dr. Pelicioni de frente e reto; z = tamanho; o fundo aproxima bem menos"""
    b=1+(z-1)*.35; M=np.float32([[b,0,540-540*b],[0,b,900-900*b]]); q=cv2.warpAffine(plate(),M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    if z>1.25: q=cv2.GaussianBlur(q,(0,0),4*(z-1))
    m=boca(t); L="abc"[m] if not(m==0 and pisca(t)) else "d"; e=1.02*z; r=.003*s_(t*2.6); P=np.float32([[e,0,540-700*e],[0,e*(1+r),y+z*4*s_(t*1.3)*.4-30*e]]); c=cv2.warpAffine(tx(f"dr_{L}{pose}"),P,(W,H),flags=cv2.INTER_AREA if e<1 else cv2.INTER_CUBIC); c=np.clip(c,0,255); return Fm.poe(q,c)
def mv(n,a,b,rot=(0,0),pin=None,ee=1):   # a,b = (fx,fy,z) em px da prancha
    def f(t,i,d):
        x=t/d; k=lerp(x,ease(x),.7) if ee==1 else out(min(1,x/ee)); p=pin(t) if pin else (); return perto(n,t,i,lerp(a[0],b[0],k),lerp(a[1],b[1],k),math.exp(lerp(math.log(a[2]),math.log(b[2]),k)),lerp(*rot,k),p)
    return f
def fala(n,a,b,rot=(0,0),pin=None):   # personagem que fala: duas bocas
    A,B=mv(n,a,b,rot,pin),mv(n+"b",a,b,rot,pin); return lambda t,i,d,T0=0:(B if boca(T0+t)>0 else A)(t,i,d)
esc=lambda f,do:(lambda t,i,d:f(t*do/d,i))
def m0(t,i,d):
    g=1.62; z=lerp(1.0,1.10,ease(t/g)) if t<g else lerp(1.10,1.13,(t-g)/(d-g)); q=perto("m0",t,i,512,lerp(760,700,min(1,t/g)),z)
    if t>g: im_=math.exp(-(t-g)*9); q=q*(1-.22); q=cola(q,texto("BOA-FÉ","../filho/Cinzel.ttf",188,900,(255,214,70),12,6,(24,12,10)),540+im_*14*s_(t*90),905,lerp(1.5,1,out((t-g)/.16)),min(1,(t-g)/.06))
    return q
def m3(t,i,d):
    g=.86; z=lerp(1.0,1.06,t/g) if t<g else lerp(1.42,1.52,(t-g)/(d-g)); im_=math.exp(-(t-g)*8) if t>g else 0; q=perto("m3",t,i,512,lerp(700,540,t>g),z,im_*2*s_(t*80)); q=particulas(q,t,26,8,(60,150,70),420,-60,(6,15),op=.9); return q*(1-.18*(t>g))
def m4(t,i,d):
    k=ease(t/d); q=perto("m4",t,i,512,lerp(900,760,k),lerp(1.35,1.04,k)); q=Fm.raios(q,t,540,700,.30); return cola(q,texto("CÓDIGO CIVIL, ART. 1.255","../filho/Jost.ttf",62,800,(255,240,214),8),540,1395,1,min(1,t/.15))
def m12(t,i,d):   # o martelo do juiz desce e fecha a tela
    g=d-.24; q=mv("m12",(512,560,1.0),(430,560,1.14))(min(t,g),i,g)
    if t>g: f=(t-g)/.24; q=desl(np.clip(perto("m12",t,i,lerp(430,270,f),lerp(560,330,f),1.14*math.exp(1.5*f*f)),0,255),(540,960,1.12),f,.6)*(1-.75*f**3)
    return q
def m16(t,i,d):
    z=lerp(1.0,1.10,t/d); f=lambda n:perto(n,t,i,512,760,z); a,b=d*.36,d*.68; h=.10
    def tr(A,B,k): x=np.arange(W,dtype=np.float32)[None,:,None]/W; m=np.clip((k*1.3-x)/.3,0,1); return A*(1-m)+B*m
    if abs(t-a)<h: return tr(f("m16"),f("m16b"),(t-a+h)/(2*h))
    if abs(t-b)<h: return tr(f("m16b"),f("m16c"),(t-b+h)/(2*h))
    return f("m16" if t<a else "m16b" if t<b else "m16c")
def m17(t,i,d):
    k=ease(t/d); q=perto("m17",t,i,lerp(512,600,k),lerp(800,640,k),lerp(1.0,1.16,k),.5*s_(t*9)); q=particulas(q,t,40,9,(120,150,200),0,260,(3,9),op=.6); return q*(1-ease((t-d+.16)/.16))
def m18(t,i,d): q=mv("m18",(512,560,1.50),(512,740,1.0),ee=.75)(t,i,d); return q*min(1,.15+t/.18)
def d_(T0,z0,z1,pose,y0=430,y1=430,nome=False):
    def f(t,i,d):
        q=drp(T0+t,lerp(z0,z1,t/d),pose,lerp(y0,y1,t/d))
        if nome and t>.25: k=min(1,(t-.25)/.2)*min(1,max(0,(d-t)/.12)); q=cola(q,texto("Dr. Pelicioni","../filho/Cinzel.ttf",96,800,(255,214,70),8,1,(20,10,12)),540,250,lerp(1.1,1,out((t-.25)/.3)),k)
        return q
    return f
def com(f,T0): return lambda t,i,d:f(t,i,d,T0)
CN=[(0,.94,esc(p1,1.42)),(.94,1.46,esc(p2,.70)),(1.46,2.34,esc(p3,1.38)),(2.34,3.58,esc(p4,1.78)),(3.58,4.16,esc(p5,.80)),(4.16,5.38,esc(p5b,1.37)),
(5.38,7.92,m0),(7.92,9.90,mv("m1",(520,1120,1.75),(512,640,1.0),(-3,0),ee=.6)),(9.90,11.14,mv("m2",(512,760,1.0),(512,520,1.28))),(11.14,11.76,mv("e1",(440,1010,1.9),(440,1030,2.05))),(11.76,12.50,esc(p2,.42)),(12.50,14.08,m3),
(14.08,15.32,m4),(15.32,16.0,mv("m5",(420,900,1.5),(540,640,1.12),(2,0),ee=.8)),(16.0,18.46,mv("m6",(512,430,1.5),(512,768,1.0),ee=.55)),
(18.46,20.72,com(fala("m7",(512,640,1.0),(512,600,1.05),pin=lambda t:[(180,560,170,240,0,-16*s_(min(1,t/.5)*3.14),0,1),(844,560,170,240,0,-16*s_(min(1,t/.5)*3.14),0,1)]),18.46)),
(20.72,21.84,mv("m8",(512,900,1.35),(512,640,1.04),ee=.7)),(21.84,23.42,mv("m9",(512,760,1.0),(512,700,1.20))),(23.42,25.40,mv("m10",(512,768,1.55),(512,768,1.0),(-14,4))),(25.40,26.96,mv("m11",(300,800,1.35),(600,700,1.02),(-2,1))),(26.96,28.70,m12),
(28.70,31.17,com(fala("m13",(512,700,1.0),(480,560,1.20)),28.70)),
(31.17,32.36,d_(31.17,1.0,1.04,"2")),(32.36,33.27,d_(32.36,1.42,1.48,"2",345,335)),(33.27,34.42,esc(p7,1.16)),(34.42,36.30,esc(p8,1.88)),(36.30,38.41,d_(36.30,1.26,1.40,"2",380,355)),
(38.41,41.10,com(fala("m14",(512,760,1.22),(512,640,1.0)),38.41)),
(41.10,41.72,d_(41.10,1.45,1.48,"2",340,335)),(41.72,42.84,mv("m15",(620,560,1.35),(480,768,1.0),ee=.75)),(42.84,44.02,m16),(44.02,46.55,m17),
(46.55,49.58,m18),(49.58,51.58,d_(49.58,1.0,1.10,"",430,410,True)),(51.58,54.38,mv("m19",(690,640,1.55),(480,768,1.0),ee=.8)),(54.38,99,d_(54.38,1.22,1.40,"2",385,350))]
CH=[(4.16,(1,0)),(5.38,(-1,0)),(9.90,(1,0)),(14.08,(0,1)),(16.0,(1,0)),(18.46,(-1,0)),(21.84,(1,0)),(25.40,(1,0)),(31.17,(-1,0)),(33.27,(1,0)),(34.42,(0,1)),(36.30,(0,-1)),(38.41,(1,0)),(41.72,(1,0)),(44.02,(-1,0)),(51.58,(1,0)),(54.38,(-1,0))]
LG=[];c=[]
for (p,n),(x,a,b) in zip(TX,WD):
    c.append((p,a,b,n))
    if len(c)==3 or (p[-1] in ".?!,:" and p!="Dr.") or p=="construiu" : LG.append([" ".join(q[0] for q in c),c[0][1],c[-1][2],n]); c=[]
for a,b in zip(LG,LG[1:]+[[0,T-1.0,0,0]]): a[2]=min(b[1]-.03,a[2]+.35)
COR={5:(255,150,120),7:(255,255,255),9:(255,255,255)}
def pl(j,t,i): a,b,f=CN[j]; b2=min(b,T); t=min(max(t,a),b2-1e-3); return f(t-a,int(round(t*24)),b2-a)
def quad(i):
    t=i/24; q=None; SP,EP=.12,.15
    for c,(dx,dy) in CH:
        if c-SP<t+1e-6<c+EP:
            n=next(j for j,x in enumerate(CN) if abs(x[1]-c)<1e-6); x=(t-c+SP)/(SP+EP); k=x**3*(x*(6*x-15)+10); v=30*x*x*(1-x)**2/(SP+EP)/24; A,B=[np.clip(pl(j,t,i),0,255).astype(np.float32) for j in(n,n+1)]; m_=lambda m,d:cv2.warpAffine(m,np.float32([[1,0,-dx*W*d],[0,1,-dy*H*d]]),(W,H)); q=cv2.blur(m_(A,k)+m_(B,k-1),(int(abs(dx)*W*v*.5)|1,int(abs(dy)*H*v*.5)|1))
    if q is None: q=pl(next(j for j,(a,b,f) in enumerate(CN) if a<=t+1e-6<b),t,i)
    q=particulas(np.clip(q,0,255).astype(np.float32),t,26,3,(150,210,250),24,-30,(2,5),op=.45); q=final(np.clip(q,0,255),i).astype(np.float32)
    for s,a,b,n in LG:
        if a-.03<=t<b and not s.startswith("boa-fé"): k=min(1,(t-a+.05)/.09); q=cola(q,texto(s,"../filho/Jost.ttf",84,800,COR.get(n,(255,214,40)),10),540,1560,lerp(.93,1,k),k)
    cv2.imwrite(f"v2/fr/{i:04d}.jpg",np.clip(q,0,255).astype(np.uint8),[1,96])
if __name__=="__main__":
    os.makedirs("v2/fr",exist_ok=True); A=[int(float(x)*24) for x in sys.argv[2:]] if sys.argv[1]=="t" else [i for i in range(N) if not os.path.exists(f"v2/fr/{i:04d}.jpg")]
    with ProcessPoolExecutor(4) as ex: list(ex.map(quad,A,chunksize=3))
