"""fala 13: o braço e o regador viram camada separada do corpo; grava tx/cb13/QQ.png (tela 1433x1537, f_es em x+420, y+138)"""
import cv2,numpy as np,os
os.makedirs("tx/cb13",exist_ok=True); PX,PY=420,138; W,H=1433,1537
def L(n):
    i=cv2.imread(f"tx/{n}.png",-1).astype(np.float32); i[...,:3]*=i[...,3:]/255; o=np.zeros((H,W,4),np.float32); y=H-i.shape[0]; o[y:,PX:PX+i.shape[1]]=i; return o   # pré-multiplicado
def pol(pts,dx=PX,dy=60,s=1.):   # pontos em pixels da tela de 1477 (rega_3); dy=PY para pontos do f_es
    m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.array([(x+dx,y+dy) for x,y in pts],np.int32)],255); return cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),s)[...,None]
over=lambda a,b:a+b*(1-a[...,3:]/255)
mis=lambda a,b,m:a*m+b*(1-m)
E0,R1,R2,R3,R4,R5,MD=[L(n) for n in("f_es","es_rega_1","es_rega_2","es_rega_3","es_rega_4","es_rega_5","es_medo")]
PL=np.zeros_like(R1); y0,y1=470+60,605+60                            # prancha limpa atrás do braço
for x in range(0,360): u=float(np.clip((x-130)/45,0,1)); u=u*u*(3-2*u); PL[y0-6:y1,PX+x]=R1[y0-6:y1,PX+min(x,205)]*(1-u)+R1[y0-6:y1,PX+20+(x-130)%180]*u
P3=pol([(-100,-50),(310,-50),(428,100),(428,212),(340,250),(228,300),(205,400),(300,478),(352,500),(345,560),(262,640),(200,640),(20,420),(-100,300)])
ST=pol([(275,505),(350,495),(380,560),(350,680),(262,690),(240,640),(245,560)],s=3)
B0=mis(PL,R3,P3); B0=mis(R1,B0,ST*P3)                                # corpo seco sem braço, cabeça da fase 3
ESQ=pol([(-100,430),(350,430),(372,520),(372,800),(425,840),(425,1140),(-100,1140)],s=1.5)
HED=pol([(150,60),(760,60),(760,520),(352,500),(300,478),(150,440)],s=1.5)
BA=mis(R2,B0,1-ESQ); BA=mis(R1,BA,HED)                               # corpo seco sem braço, cabeça da fase 2
def camada(R,B,P,th=22,fecha=17):
    d=(np.abs(R-B).max(2)>th)&(P[...,0]>.5); d=cv2.morphologyEx(d.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((fecha,fecha),np.uint8)); n,l,s,_=cv2.connectedComponentsWithStats(d); d=np.isin(l,[i for i in range(1,n) if s[i,4]>1500]).astype(np.uint8)
    c,_=cv2.findContours(d,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); m=np.zeros_like(d); cv2.drawContours(m,c,-1,1,-1); m=cv2.GaussianBlur(m.astype(np.float32),(0,0),.8)[...,None]; return R*m
A0=E0*pol([(3,428),(8,421),(46,432),(16,385),(20,374),(33,373),(62,412),(42,360),(50,349),(62,350),(79,400),(74,352),(82,344),(94,345),(100,370),(112,412),(118,418),(122,396),(135,384),(152,386),(155,396),(142,424),(150,421),(165,424),(262,424),(290,415),(315,402),(345,410),(345,520),(310,555),(285,562),(215,549),(160,553),(163,560),(150,574),(130,566),(113,578),(100,558),(82,558),(80,527),(100,510),(112,503),(105,492),(80,490),(60,475),(44,454),(5,438)],dy=PY,s=.8)
P2=pol([(0,790),(60,840),(148,705),(176,655),(210,611),(245,565),(287,530),(330,513),(350,530),(330,640),(300,740),(350,790),(400,860),(405,1125),(150,1125),(0,1000)])
A2=camada(R2,BA,P2); A3=camada(R3,B0,P3)
BX=pol([(-100,860),(330,860),(350,960),(372,1000),(372,1320),(-100,1320)],s=1.5); B5=mis(MD,R5,BX); P5=pol([(-60,1120),(0,1120),(100,1100),(140,880),(190,858),(305,858),(320,960),(375,1010),(375,1215),(225,1302),(180,1325),(-60,1325)]); A5=camada(R5,B5,P5,18,21)   # corpo molhado sem antebraço
TR=pol([(-100,440),(262,440),(300,490),(372,560),(330,700),(310,870),(-100,870)],s=2); tin=B0.copy(); tin[...,:3]*=np.array((.62,.45,.42)); BM=mis(tin,B5,TR); BM=mis(MD,BM,pol([(-20,440),(150,440),(150,680),(-20,680)],s=2)); wm=PL.copy(); BM=mis(np.where(PL[...,3:]>0,PL,BM),BM,pol([(150,466),(345,466),(325,488),(292,512),(262,552),(246,603),(150,603)]))
SH=(292+PX,560+60); CO=(238+PX,905+60)
def rot(A,p,a,s=1.):
    M=cv2.getRotationMatrix2D(p,-a*180/np.pi,s); return cv2.warpAffine(A,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT).clip(0,255)
def giro(A,p,a,s=1.,de=None,n=25):
    if de is None: return rot(A,p,a,s)
    de=a-(a-de)*.55
    return sum(rot(A,p,de+(a-de)*(k+1)/n,s) for k in range(n))/n   # rastro do movimento
def salva(q,i):
    a=i[...,3:]; o=i.copy(); o[...,:3]=np.where(a>0,i[...,:3]*255/np.maximum(a,1),30); cv2.imwrite(f"tx/cb13/{q:02d}.png",np.clip(o,0,255).astype(np.uint8))
def onda(i,q):
    """a água do jorro escorre: ondula só os pixels azuis perto do bico"""
    Y,X=np.mgrid[0:H,0:W].astype(np.float32); m=np.exp(-((X-(500+PX))/150)**4-((Y-(200+60))/110)**4); dx=7*np.sin(Y*.09-q*1.9)*m; dy=6*np.sin(X*.07+q*2.3)*m; w=cv2.remap(i,X+dx,Y+dy,cv2.INTER_CUBIC); az=lambda j:((j[...,0]>j[...,2]*1.25)&(j[...,0]>110)&(m>.15)).astype(np.float32); k=cv2.GaussianBlur(cv2.dilate(np.maximum(az(w),az(i)),np.ones((5,5))),(0,0),1.5)[...,None]; return w*k+i*(1-k)
if __name__=="__main__":
    from math import sin,exp,cos
    F={}
    # a manga desce ligada ao ombro; no fim é a própria manga da fase 1, e a mão some por trás dela
    MAO=A0*pol([(-20,380),(172,380),(172,680),(-20,680)],s=.8)
    def mao(ini,fim,n=17):
        o=0
        for k in range(n):
            u=.45+.55*(k+1)/n; x,y,a=[p+(z-p)*u for p,z in zip(ini,fim)]; M=cv2.getRotationMatrix2D((150+PX,563+60),-a*180/np.pi,1.); M[0,2]+=x-150; M[1,2]+=y-563; o=o+cv2.warpAffine(MAO,M,(W,H),flags=cv2.INTER_CUBIC).clip(0,255)
        return o/n
    F[27]=over(giro(A0,SH,-.20,1,-.05),BA); F[28]=over(giro(A0,SH,-.52,1,-.22),BA); F[29]=over(R1,mao((120,640,-.62),(182,715,-1.0))); F[30]=over(R1,mao((182,715,-1.0),(222,752,-1.30)))
    for q in range(31,41): F[q]=R1
    for q,(a,s,d) in zip(range(41,45),((.42,.84,.70),(.24,.93,.42),(.08,.99,None),(-.05,1,None))): F[q]=over(giro(A2,SH,a,s,d),BA)
    for q in range(45,50): F[q]=over(giro(A2,SH,.03*sin((q-45)*.9)*exp(-(q-45)*.3)),BA)
    for q,(a,s,d) in zip(range(50,54),((-.06,1,None),(.10,1,-.02),(.42,.95,.12),(.90,.86,.42))): F[q]=over(giro(A2,SH,a,s,d),BA)
    for q,(a,s,d) in zip(range(54,59),((-.95,.88,-1.40),(-.42,.96,-.95),(-.12,1,-.38),(.05,1,None),(.02,1,None))): F[q]=over(giro(A3,SH,a,s,d),B0)
    for q in range(59,62): F[q]=over(giro(A3,SH,(0,.02,.05)[q-59]),B0)
    # a água: sai do bico, bate no chapéu, escorre, e só então o molhado desce pelo terno
    Y,X=np.mgrid[0:H,0:W].astype(np.float32); X-=PX; Y-=60; on=12*np.sin(X*.045)+9*np.sin(X*.10+1)
    fr=lambda F_,s=16: np.clip((F_+on-Y)/s,0,1)[...,None]
    G3=over(giro(A3,SH,.05),B0); RD=np.hypot(X-405,Y-150); jx=pol([(395,120),(440,112),(560,130),(600,200),(560,262),(470,262),(430,200)],s=2)
    AZ=((R4[...,0]>R4[...,2]*1.12)&(R4[...,0]>95)).astype(np.uint8); AZ=cv2.GaussianBlur(cv2.dilate(AZ,np.ones((5,5))).astype(np.float32),(0,0),1.2)[...,None]*jx
    def jato(b,q,raio): w=onda(R4,q); m=AZ*np.clip((raio-RD)/14,0,1)[...,None]; return w*m+b*(1-m)
    BR=pol([(-100,-50),(310,-50),(428,100),(428,212),(340,250),(228,300),(205,400),(300,478),(330,500),(330,560),(262,640),(200,640),(20,420),(-100,300)],s=2)
    for q in range(62,77):
        w=onda(R4,q)
        if q==62: F[q]=jato(G3,q,58); continue
        if q==63: F[q]=jato(G3,q,125); continue
        c=mis(w,G3,fr({64:300,65:420,66:520}.get(q,2000)))          # chapéu, rosto, gola
        if q>=67: c=mis(c,G3,fr(520+(q-66)*110)) if q<70 else c      # escorridos no peito
        if q>=68: m=fr(500+(q-67)*108,22)*np.clip((Y-470)/14,0,1)[...,None]*(1-BR); c=mis(BM,c,m)   # o molhado desce pelo terno
        F[q]=c
    for q,(a,s,d) in zip(range(77,80),((-.45,.97,-.05),(-1.15,.88,-.5),(-1.85,.78,-1.2))): F[q]=over(giro(A3,SH,a,s,d),BM)
    for q in range(80,87): t=(q-80)/24; F[q]=over(giro(A5,CO,.34*exp(-t*9)*cos(t*19)),B5)
    for q,i in F.items(): salva(q,i)
