# prévia lado a lado: hoje (2 desenhos ou 1) x novo (8 fases). 240 quadros, 1080x1920
import cv2,json,math,os,subprocess,sys,numpy as np
from PIL import Image,ImageDraw,ImageFont
import glob
FT=[f for f in glob.glob("/usr/share/fonts/**/*.ttf",recursive=True)+glob.glob("/root/.fonts/**/*.ttf",recursive=True)+glob.glob("../**/*.ttf",recursive=True)[:200] if "ExtraBold" in f or "Bold" in f]
FT=sorted(FT,key=lambda f:("Outfit" not in f,"Poppins" not in f,"Oblique" in f or "Italic" in f,f))[0]
W,H=540,1920
def R(f): return cv2.imread(f,-1)
def pre(i):
    i=i.astype(np.float32); i[...,:3]*=i[...,3:]/255; return i
def alt(i):   # altura e base do desenho
    a=np.where(i[...,3].max(1)>40)[0]; return a.min(),a.max()
def poe(c,i,s,ax,ay,x,y,rot=0):   # ponto (ax,ay) do desenho cai em (x,y)
    k=math.cos(rot)*s; n=math.sin(rot)*s; M=np.float32([[k,-n,x-k*ax+n*ay],[n,k,y-n*ax-k*ay]]); 
    if s<.75: i=cv2.GaussianBlur(i,(0,0),.42/s)
    o=cv2.warpAffine(i,M,(W,H),flags=cv2.INTER_LINEAR); return c*(1-o[...,3:]/255)+o[...,:3]
def fundo(n,x,bl=5,z=1.0):
    i=cv2.imread(f"tx/{n}.png")[...,:3]; h,w=i.shape[:2]; s=H/h*z; i=cv2.resize(i,(int(w*s),int(h*s)),interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC); x0=int((i.shape[1]-W)*x); y0=(i.shape[0]-H)//2; return cv2.GaussianBlur(i[y0:y0+H,x0:x0+W],(0,0),bl).astype(np.float32),x0
def sombra(c,x,y,rx,f=.45):
    Y,X=np.ogrid[:H,:W]; d=((X-x)/rx)**2+((Y-y)/(rx*.17))**2; return c*(1-f*np.clip(1-d,0,1)**.7)[...,None]
def fases(p):
    j=json.load(open(p+"/info.json")); F=[pre(R(p+f"/{k:02d}.png")) for k in range(len(j["q_por_fase"]))]; q=[k for k,n in enumerate(j["q_por_fase"]) for _ in range(n)]; return F,q,j["ciclo"]
def rot(t1,t2):
    i=Image.new("RGBA",(1080,1920)); d=ImageDraw.Draw(i); f=ImageFont.truetype(FT,46); g=ImageFont.truetype(FT,34)
    for x,a,b,co in((270,"HOJE",t1,(20,24,34)),(810,"NOVO",t2,(150,25,30))):
        d.rounded_rectangle((x-215,150,x+215,290),24,fill=co+(235,)); d.text((x,192),a,font=f,fill=(255,214,60),anchor="mm"); d.text((x,250),b,font=g,fill="white",anchor="mm")
    d.rectangle((537,0,543,1920),fill=(255,214,60,255)); return cv2.cvtColor(np.array(i),cv2.COLOR_RGBA2BGRA).astype(np.float32)
def golpista(N):
    b,_=fundo("w_cart",.5,3); A=[pre(R(f"tx/go_entra{k}.png")) for k in(1,2)]; F,q,_=fases("mov/golpista"); y0,y1=alt(A[0]); f0,f1=1025-985,1025
    for t in range(N):
        e=t/N; h=1050+230*e; y=1500+130*e; L=sombra(b.copy(),270,y,170); f=(t%7)/7; L=poe(L,A[(t//7)%2],h/(y1-y0),A[0].shape[1]/2+10,y1-20,270,y-18*(1-f)**2)
        Rr=sombra(b.copy(),270,y,170); i=F[q[t%len(q)]]; Rr=poe(Rr,i,h/985,300,1025,270,y); yield L,Rr,"2 desenhos","8 desenhos"
def corrida(N):
    A=[pre(R(f"tx/do_corre{k}.png")) for k in(1,2)]; F,q,_=fases("mov/corrida"); j=json.load(open("mov/corrida/info.json")); P0=cv2.imread("tx/w_pano1.png",-1); print("pano",P0.shape); P0=P0[...,:3]; s=1330/P0.shape[0]; g=cv2.GaussianBlur(cv2.resize(P0,None,fx=s,fy=s),(0,0),2.5); g=np.hstack([g,g[:,::-1]]); c0=cv2.imread("tx/w_chao.png")[...,:3]; c0=cv2.resize(c0,(1600,900))[:H-1330]; c0=cv2.blur(np.hstack([c0,c0[:,::-1]]*4),(33,1)); a=[i[...,3] for i in F]; y1=max(np.where(x.max(1)>40)[0].max() for x in a); y0=min(np.where(x.max(1)>40)[0].min() for x in a); xs=[np.where(x[:int(y1*.6)].max(0)>40)[0].mean() for x in a]; cx=j.get("quadril_x",float(np.mean(xs)))
    for t in range(N):
        x=int(80+t*13)%(g.shape[1]-W); xc=int(80+t*84)%(c0.shape[1]-W); b=np.vstack([g[:,x:x+W],c0[:,xc:xc+W]]).astype(np.float32); L=sombra(b.copy(),270,1520,165); f=(t%4)/4; L=poe(L,A[(t//4)%2],.50,A[0].shape[1]/2,1255,270,1520-40*math.sin(f*3.14),.02)
        Rr=sombra(b.copy(),270,1520,165); Rr=poe(Rr,F[q[t%len(q)]],660/(y1-y0),cx,y1,270,1520); yield L,Rr,"2 desenhos",f"{len(F)} desenhos"
def hein(N):
    b,_=fundo("w_coz",.45,7); A=[pre(R(f"tx/{n}.png")) for n in("do_fr","do_orelha")]; F,q,_=fases("mov/hein"); K=F[0].shape; a=[np.where(i[...,3].max(1)>40)[0] for i in F]; bot=max(x.max() for x in a); top=min(x.min() for x in a); cx=K[1]/2
    q=q+[q[-1]]*N
    M=pre(R("tx/n_mesacafe.png")); my=np.where(M[...,3].max(1)>40)[0].min(); Kf=1000/(bot-top); Y1=1790
    def mesa(c): return poe(c,M,1190/M.shape[1],M.shape[1]*.42,my,270,1545)
    h0=A[0].shape[0]*.56; h1=A[1].shape[0]
    for t in range(N):
        L=b.copy()
        if t<18: L=poe(L,A[0],1.19,A[0].shape[1]/2,0,270,Y1-1000)
        else: u=t-18; k=1+.06*math.exp(-u*.3)*math.cos(u*.9); L=poe(L,A[1],1000/h1*k,A[1].shape[1]*.52,h1,270,Y1)
        Rr=poe(b.copy(),F[q[t]],Kf,cx,bot,270,Y1); yield mesa(L),mesa(Rr),"1 troca",f"{len(F)} desenhos"
if __name__=="__main__":
    P=[(golpista,80),(corrida,72),(hein,88)]; so=sys.argv[1:] ; p=subprocess.Popen("ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 24 -i - -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p -movflags +faststart mov/previa.mp4".split(),stdin=subprocess.PIPE); fo=[]
    for f,N in P:
        if so and f.__name__ not in so: continue
        if "curto" in so: N=30
        ro=None
        for t,(L,Rr,a,b) in enumerate(f(N)):
            if ro is None: ro=rot(a,b)
            o=np.hstack([L,Rr]); al=ro[...,3:]/255; o=np.clip(o*(1-al)+ro[...,:3]*al,0,255).astype(np.uint8); p.stdin.write(o.tobytes())
            if t%(4 if f is hein else 3)==0 and t<72: fo.append(cv2.resize(o,(214,380),interpolation=cv2.INTER_AREA))
    p.stdin.close(); p.wait()
    while len(fo)%12: fo.append(np.zeros_like(fo[0]))
    cv2.imwrite("mov/previa_folha.jpg",np.vstack([np.hstack(fo[k:k+12]) for k in range(0,len(fo),12)]))
