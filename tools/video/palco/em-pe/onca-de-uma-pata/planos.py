from cena import *
VM=(214,40,34); AZ=(36,86,170); PR=(24,16,26); MU=(255,214,40)
E=lambda a,b,u:lerp(a,b,ez(u)*.7+u*.3)
fim=lambda l,p,d=.08,k=0:(lambda:w(l,p,True,k)+d)
ini=lambda l,p,d=.05,k=0:(lambda:w(l,p,False,k)-d)
dep=lambda l,d=0.:(lambda:T[l]["fala_s"]+d)
NOITE=(1.0,.78,.66)
def nome(q,t,t0):
    k=out((t-t0)/.35)
    if k>0: poe(q.q,letra("DR. PELICIONI",62,(255,255,255),.05,(92,46,24,235),800,0,(255,214,140)),W/2-(1-k)*700,H*.13)
def desl(im,cx,cy,dx,dy,rx,ry):          # empurra um pedaço do desenho (língua, bochecha)
    h,w_=im.shape[:2]; y0,y1,x0,x1=max(0,int(cy-3*ry)),min(h,int(cy+3*ry)),max(0,int(cx-3*rx)),min(w_,int(cx+3*rx)); Y,X=np.mgrid[y0:y1,x0:x1].astype(np.float32); g=np.exp(-((X-cx)/rx)**2-((Y-cy)/ry)**2); o=im.copy(); o[y0:y1,x0:x1]=cv2.remap(im,X-dx*g,Y-dy*g,cv2.INTER_LINEAR); return o
@functools.lru_cache(20)
def _lam1(k): a=k/12*2*math.pi; return desl(desl(premul("ab_1"),650,175,3*c_(a),15*s_(a),40,52),745,75,2*s_(a),-6*max(0,s_(a)),95,55)
@functools.lru_cache(20)
def _lam(k): a=k/12*2*math.pi; return desl(desl(premul("ab_0"),566,440,6*c_(a),30*s_(a),70,95),700,170,4*s_(a),-10*max(0,s_(a)),190,110)
def lambida(q,t,x,y,h,d=1.,v=2.6,n0="ab_0",**k):       # a vaca lambe a orelha do produtor
    global premul_
    i=int(t*v*12)%12; import palco,cena; n=f"_{n0}{i}"; _X[n]=(_lam if n0=="ab_0" else _lam1)(i); q.c(n,x,y,h,d,**k)
_X={}; import cena as _c
_pm=_c.premul
_c.premul=lambda n,modo="":_X[n] if n in _X else _pm(n,modo)
def galope(n,t,v=3.6): return f"{n}_{int(t*v*2)%2}",.022*abs(s_(math.pi*t*v))
def anda(q,x,y,h,t,v=1.7,**k): q.c(f"vg_{int(t*v)%2}",x,y-.006*abs(s_(math.pi*t*v)),h,1.,rol=.012*s_(math.pi*t*v),somb=.9,**k)
def po(q,x,y,t,n=7,s=1.,cor=(150,196,236)):          # poeira
    for i in range(n):
        k=(t*1.5+i/n)%1; u,v,z=q.pt(x+.18*k*(1+(i%3)*.3)*s,y-.05*k*(1+(i%2))*s); r=int((20+90*k)*s); a=.45*(1-k)
        x0,x1,y0,y1=max(0,int(u-r)),min(W,int(u+r)),max(0,int(v-r)),min(H,int(v+r))
        if x1-x0<4 or y1-y0<4: continue
        Y,X=np.mgrid[y0:y1,x0:x1].astype(np.float32); m=np.clip((1-((X-u)**2+(Y-v)**2)/r**2)*2,0,1)[...,None]*a; q.q[y0:y1,x0:x1]=q.q[y0:y1,x0:x1]*(1-m)+np.array(cor,np.float32)*m
def rastro(q,n,t,b,x0=.30,y0=1.02,dx=.045,dy=-.125,e0=.24):     # pegadas idênticas, uma a uma
    for i in range(n):
        if t<b(i): continue
        k=1+.5*(1-out((t-b(i))/.12)); e=e0*(.86**i); s=sum(.86**j for j in range(i)); q.c("pata",x0+dx*s+(.08 if i%2 else -.02)*.86**i,y0+dy*s,e*.52*k,1.,sy=.72)
# 1 ------------------------------------------------ o ladrão oferece a vaca
@pl(1,0,.62)
def f(t,u,a): q=Q("porta",lerp(1.75,1.50,out(u)),.62,.36,bx=.5); lambida(q,t+.1,.60,1.03,.74,1.); return q
@pl(1,.62,9)
def f(t,u,a):
    k=out(a/.30); q=Q("porta",1.10-.08*k+.05*u,.5,.6,bx=.35); lambida(q,t,.625,.95,.50,1.,n0="ab_1",somb=1.); q.c("la_vende",.285-.55*(1-k),1.0,.62,1.0,fala=1,t=t,rol=.022*s_(t*9),somb=.6); return q
# 2 ------------------------------------------------ ontem ela dormiu no seu curral
@pl(2,0,ini(2,"ontem",.04))
def f(t,u,a): q=Q("porta",E(1.5,1.72,u),.62,.36,bx=.5); lambida(q,t+.3,.60,1.03,.74,1.); return q
@pl(2,ini(2,"ontem",.04),9)
def f(t,u,a):
    q=Q("curn",E(1.0,1.12,u),.5,.62,bx=.35); q.c("va_dorme",.5,.80,.42,1.,sy=1+.018*s_(a*2.4),luz=NOITE,somb=1.1); q.tag("ONTEM",.5,.14,120,mola(a/.2),AZ)
    for i in range(3):
        k=(a*.45+i/3)%1; poe(q.q,letra("z",int(70+50*k),(255,255,255),.08),W*(.72+.10*k+.02*s_(k*9)),H*(.46-.16*k),1,.9*(1-k))
    return q
# 3 ------------------------------------------------ baratinho por quê?
@pl(3,0,9)
def f(t,u,a): q=Q("porta",E(1.05,1.15,u),.5,.33,bx=.7,bz=1.35); q.c("do_brada",.5,1.05,.70,1.,fala=3,t=t,vida=1,rol=-.02*ez(a/.4)); return q
# 4 ------------------------------------------------ tem onça solta!
@pl(4,0,ini(4,"comeu",.04))
def f(t,u,a):
    k=mola(a/.22); q=Q("porta",E(1.0,1.15,u),.5,.35,bx=.1,bz=1.3,treme=1.6*max(0,1-a/.5)); q.esc(.80); q.c("la_onca",.5,1.06+.12*(1-k),.80,1.,fala=4,t=t,rol=.02*s_(t*11)); return q
@pl(4,ini(4,"comeu",.04),9)
def f(t,u,a):
    s=T[4]["fala_s"]; q=Q("porta",E(1.0,1.05,u),.5,.35,bx=.1,bz=1.3); q.esc(.80); q.c("la_onca",.42,1.14,.72,1.,fala=4,t=t,rol=.015*s_(t*9))
    k=mola(a/.25); x,y=W*.67,H*.205; r=int(265*k); fecha=ez((t-w(4,"sogra",True)-.02)/.12)
    if r>4:
        for dx,dy,rr in((-250,262,20),(-205,205,34)): cv2.circle(q.q,(int(x+dx),int(y+dy)),int(rr*k),(20,12,16),-1,cv2.LINE_AA); cv2.circle(q.q,(int(x+dx),int(y+dy)),max(1,int(rr*k)-7),(255,255,255),-1,cv2.LINE_AA)
        cv2.ellipse(q.q,(int(x),int(y)),(int(r*1.12),r),0,0,360,(20,12,16),-1,cv2.LINE_AA); cv2.ellipse(q.q,(int(x),int(y)),(int(r*1.12)-9,r-9),0,0,360,(236,246,250),-1,cv2.LINE_AA)
        if fecha<1: q.c("vg_0",x/W,(y+175)/H,.185*k,1.,rol=.03*s_(a*7)); 
        for s2 in(-1,1):          # dentes de onça fecham
            yy=y+s2*(r+20)*(1-fecha)
            if fecha>0:
                for j in range(5): cx=x-200+100*j; P_=np.array([[cx-52,yy+s2*150],[cx+52,yy+s2*150],[cx,yy-s2*12]],np.int32); cv2.fillPoly(q.q,[P_],(255,255,255),cv2.LINE_AA); cv2.polylines(q.q,[P_],True,(20,12,16),8,cv2.LINE_AA)
        if fecha>=1: poe(q.q,letra("NHAC!",120,(255,255,255),.08,VM+(255,),800,-8,(255,255,255)),x,y,mola((t-w(4,"sogra",True)-.14)/.15))
    return q
# 5 ------------------------------------------------ essa vaca é minha!
@pl(5,0,9)
def f(t,u,a): q=Q("porta",E(1.0,1.13,u),.5,.33,bx=.7,bz=1.35,treme=.6*golpe(t,(w(5,"minha"),),1,.3)); q.c("do_brada",.44,1.28,1.02,1.,fala=5,t=t,vida=1,esp=True,rol=.03*golpe(t,(w(5,"minha"),),1,.3)); return q
# 6 ------------------------------------------------ a sua, a onça comeu!
@pl(6,0,9)
def f(t,u,a): m=abs(s_(t*8)); q=Q("porta",E(1.0,1.10,u),.4,.3,bx=.2,bz=1.15); q.c("la_ri",.46,1.10,.86,1.,fala=6,t=t,sy=1+.012*m,rol=.014*s_(t*8)); return q
# 7 ------------------------------------------------ o caminhão vai embora
@pl(7,0,fim(7,"caminhão",.10))
def f(t,u,a): x=.55-.25*ez(u); q=Q("estr",1.05,.5,.6,bx=.75-.25*u,bz=1.1); po(q,x+.40,.80,t); q.c("va_cami",x,.82-.006*abs(s_(t*17)),.50,1.,rol=.008*s_(t*23)-.02*golpe(t,(.12,),1,.3),somb=1.1); return q
@pl(7,fim(7,"caminhão",.10),fim(7,"corre",.14))
def f(t,u,a): q=Q("estr",1.05,.5,.6,bx=.6-.45*u,bz=1.2); po(q,.30,.70,t,s=.6); q.c("va_cami",.20-.10*u,.715-.004*abs(s_(t*17)),.26-.03*u,.8,rol=.008*s_(t*23),somb=1.); q.c(f"dc_{int(t*13)%8}",.70-.10*u,.93,.52,1.1,esp=True,somb=.6,base=.90); po(q,.80,.92,t+.3,s=.7); return q
@pl(7,fim(7,"corre",.14),9)
def f(t,u,a): q=Q("estr",E(1.0,1.10,u),.5,.4,bx=.5-.35*u,bz=1.5); q.c("va_cami",.02,1.16-.006*abs(s_(t*15)),1.02,1.,rol=.010*s_(t*13)); return q
# 8 ------------------------------------------------ some o bezerro
@pl(8,0,ini(8,"no",.02))
def f(t,u,a):
    s=w(8,"bezerro")+.16; q=Q("curn",E(1.0,1.10,u),.5,.6,bx=.6,bz=1.05); k=ez((t-s)/.26); g=ez((t-s+.62)/.55)      # o braço do ladrão entra e puxa
    q.c("bz_so",.40+1.1*k,.82,.36,1.,rol=.012*s_(t*3)+.12*k,luz=NOITE,somb=.9*(1-k)); q.c("braco",lerp(1.75,1.06,g)+1.1*k,.73,.165,1.,rol=.02*s_(t*17)*(1-k),luz=(.95,.92,.95))
    return q
@pl(8,ini(8,"no",.02),9)
def f(t,u,a):
    q=Q("chao",E(1.0,1.07,u),.5,.7,by=1.,bz=1.75); q.esc(.86); s=T[8]["fala_s"]-1.55; s=min(s,a-0*t+0) if False else w(8,"no")-.10; rastro(q,6,t,lambda i:s+.17*i); return q
# 9 ------------------------------------------------ foi a onça!
@pl(9,0,9)
def f(t,u,a):
    q=Q("curm",E(1.0,1.10,u),.5,.35,bx=.6,bz=1.25,treme=1.2*max(0,1-t/.5)); q.c("vz_grita",.48,1.06+.10*(1-out(t/.2)),.74,1.,fala=9,t=t,rol=.014*s_(t*13)); s=w(9,"vinte")
    if t>s-.05: q.tag("20 VACAS",.5,.105,120,mola((t-s+.05)/.2))
    return q
# 10 ----------------------------------------------- eu vi a minha vaca viva
@pl(10,0,9)
def f(t,u,a): q=Q("curm",E(1.05,1.18,u),.5,.33,bx=.2,bz=1.4); q.c("do_brada",.5,1.05,.76,1.,fala=10,t=t,vida=2,rol=.025*golpe(t,(w(10,"onça"),w(10,"viva")),1,.3)); return q
# 11 ----------------------------------------------- a alma dela (riem)
@pl(11,0,dep(11,.05))
def f(t,u,a): m=abs(s_(t*8)); q=Q("curm",E(1.0,1.06,u),.5,.4,bx=.6,bz=1.2); q.c("vz_ri",.50,1.22,.98,1.,fala=11,t=t,sy=1+.01*m,rol=.012*s_(t*8)); return q
@pl(11,dep(11,.05),9)
def f(t,u,a): m=abs(s_(t*9)); q=Q("curm",E(1.0,1.07,u),.5,.45,bx=.6); q.c("va_ri",.80,.90,.50,.9,sy=1+.02*abs(s_(t*9+1)),rol=.02*s_(t*9+1),somb=.8); q.c("vz_ri",.20,.93,.54,.95,sy=1+.018*m,rol=.018*s_(t*9),somb=.8); q.c("do_calado",.5,1.10,.52,1.1,t=t,vida=1); return q
# 12 ----------------------------------------------- só o Dr. não ri
@pl(12,0,9)
def f(t,u,a):
    q=Q("curm",E(1.0,1.16,u),.52,.72,bx=.6); q.c("va_ri",.93,.71,.34,.75,sy=1+.02*abs(s_(t*9+1)),rol=.02*s_(t*9+1),somb=.8,luz=(.93,.92,.9)); q.c("vz_ri",.07,.72,.36,.75,sy=1+.018*abs(s_(t*9)),rol=.018*s_(t*9),somb=.8,luz=(.93,.92,.9))
    for i in range(3): q.c("pata",.50+.21*i,.955-.012*i,.075,1.,sy=.55)
    q.c("dr_agacha",.46,.955,.60,1.,t=t,vida=2,somb=.6); nome(q,t,w(12,"dr")-.15); return q
# 13 ----------------------------------------------- pegadas iguais
@pl(13,0,ini(13,"essa",.04))
def f(t,u,a):
    q=Q("chao",E(1.0,1.05,u),.5,.5,by=1.,bz=1.75); q.esc(.86); B=[w(13,"todas")-.12,w(13,"iguais")-.10]; X=(.19,.5,.81)
    for i,x in enumerate(X):
        k=0 if i==1 else ez((t-B[1])/.30); q.c("pata",lerp(x,.5,k),.60,.115*(1+.7*k),1.)          # as pegadas deslizam e encaixam
    if t>B[1]+.28: g=mola((t-B[1]-.28)/.2); q.tag("IGUAIS",.5,.30,130,g,AZ)
    return q
@pl(13,ini(13,"essa",.04),9)
def f(t,u,a): q=Q("curm",E(1.0,1.10,u),.5,.35,bx=.4,bz=1.5); q.c("dr_ct",.52,1.05,.80,1.,fala=13,t=t,vida=2); return q
# 14 ----------------------------------------------- onde alguém vende 20 vacas?
@pl(14,0,9)
def f(t,u,a): q=Q("curm",E(1.0,1.09,u),.4,.3,bx=.35,bz=1.2); q.c("do_calado",.86,1.12,.56,.9,t=t,vida=1,esp=True); q.c("dr_anda",.36,1.38,1.12,1.,fala=14,t=t,vida=1); return q
# 15 ----------------------------------------------- na feira
@pl(15,0,9)
def f(t,u,a):
    q=Q("curm",E(1.0,1.08,u),.5,.33,bx=.2,bz=1.35); q.c("va_fala",.52,1.04+.10*(1-out(t/.2)),.74,1.,fala=15,t=t,rol=.012*s_(t*7)); s=w(15,"sábado")
    if t>s-.05: q.tag("SÁBADO",.5,.105,130,mola((t-s+.05)/.2))
    return q
# 16 ----------------------------------------------- ele chega; a vila já está lá
@pl(16,0,ini(16,"só",.03))
def f(t,u,a): x=lerp(1.25,.52,out(u*1.05)); q=Q("feira",1.04,.5,.6,bx=.55,bz=1.05); q.c("rebanho",x+.66,.80,.36,.9,rol=.01*s_(t*9),somb=.9); po(q,x+.35,.84,t); q.c("va_cami",x,.85-.006*abs(s_(t*17)),.48,1.,rol=.008*s_(t*23),somb=1.1); q.c("bz_corre",x+.10,.93-.02*abs(s_(t*8)),.17,1.1,esp=True,somb=.7); return q
@pl(16,ini(16,"só",.03),9)
def f(t,u,a):
    q=Q("feira",E(1.0,1.10,u),.5,.4,bx=.3,bz=1.15); q.c("vz_par",.17,1.02,.66,.9,t=t,vida=1,somb=.4); q.c("va_par",.85,1.02,.66,.9,t=t,vida=2,somb=.4); q.c("do_bracos",.51,1.10,.60,1.05,t=t,vida=3); return q
# 17 ----------------------------------------------- tudo meu!
@pl(17,0,9)
def f(t,u,a): q=Q("feira",E(1.0,1.07,u),.5,.4,bx=.6); q.c("rebanho",.18,.80,.42,.85,rol=.006*s_(t*3),somb=.9); q.c("rebanho",.82,.80,.42,.85,rol=.006*s_(t*3+1),esp=True,somb=.9); q.c("bo_par",.84,.90,.30,.95,esp=True,somb=.9,sy=1+.006*s_(t*3)); q.c("bz_so",.16,.92,.19,.98,esp=True,somb=.9); q.c("la_dono",.5,1.0,.76,1.05,fala=17,t=t,rol=.018*s_(t*5),somb=.6); return q
# 18 ----------------------------------------------- então chama uma pelo nome
@pl(18,0,9)
def f(t,u,a): q=Q("feiraq",E(1.0,1.12,u),.5,.35,bx=.8,bz=1.4); q.c("dr_ct",.52,1.05,.80,1.,fala=18,t=t,vida=2,luz=(1.03,1.03,1.0)); return q
# 19 ----------------------------------------------- Mimosa?
@pl(19,0,dep(19,.25))
def f(t,u,a): q=Q("feiraq",E(1.0,1.15,u),.5,.4,bx=.4,bz=1.4); q.c("la_suor",.5,1.05,.80,1.,fala=19,t=t,rol=.006*s_(t*21)); return q
@pl(19,dep(19,.25),9)
def f(t,u,a): q=Q("feira",E(1.0,1.18,u),.5,.62,bx=.5,bz=1.1); q.c("va_encara",.5,.86,.44,1.,sy=1+.006*s_(t*3),somb=1.); return q
# 20 ----------------------------------------------- Estrela!
@pl(20,0,dep(20,-.05))
def f(t,u,a): q=Q("feiraq",E(1.0,1.08,u),.5,.4,bx=.2,bz=1.4); q.c("vz_chama",.48,1.05,.78,1.,fala=20,t=t,esp=True,rol=.02*golpe(t,(.1,),1,.3)); return q
@pl(20,dep(20,-.05),9)
def f(t,u,a): n,b=galope("es",t); x=lerp(1.20,.64,out(u*1.1)); q=Q("feira",1.05,.5,.6,bx=.8-.4*u,bz=1.1); po(q,x+.30,.84,t,s=1.); q.c(n,x,.86-b,.37 if n[-1]=="0" else .235,1.,somb=.7); q.c("vz_par",.13,.96,.60,1.,somb=.5,rol=.03*s_(t*6)); return q
# 21 ----------------------------------------------- Pretinha!
@pl(21,0,dep(21,-.05))
def f(t,u,a): q=Q("feiraq",E(1.0,1.08,u),.5,.4,bx=.8,bz=1.4); q.c("va_chama",.5,1.05,.78,1.,fala=21,t=t,esp=True,rol=-.02*golpe(t,(.1,),1,.3)); return q
@pl(21,dep(21,-.05),9)
def f(t,u,a): n,b=galope("pr",t+.1); x=lerp(-.20,.40,out(u*1.1)); q=Q("feira",1.05,.5,.6,bx=.3+.4*u,bz=1.1); po(q,x-.45,.84,t,s=1.); q.c(n,x,.86-b,.40 if n[-1]=="0" else .255,1.,somb=.7); q.c("va_par",.90,.96,.58,1.,somb=.5,esp=True,rol=.03*s_(t*6)); return q
# 22 ----------------------------------------------- Boneca! abraço, carimbo, polícia
@pl(22,0,dep(22,-.02))
def f(t,u,a): q=Q("feiraq",E(1.0,1.10,u),.5,.35,bx=.5,bz=1.4); q.c("do_chama",.5,1.04,.72,1.,fala=22,t=t,rol=.015*s_(t*5)); return q
@pl(22,dep(22,-.02),dep(22,.80))
def f(t,u,a): n,b=galope("bo",t); x=-.12+.75*u; q=Q("feira",1.05+.1*u,.5,.6,bx=.3+.4*u,bz=1.1); po(q,x-.45,.86,t,s=1.); q.c(n,x,.84-b,.44 if n[-1]=="0" else .37,1.,somb=.7); q.c("bz_corre",x-.12,.95-.03*abs(s_(t*11)),.24,1.1,somb=.7); return q
@pl(22,dep(22,.80),dep(22,1.95))
def f(t,u,a): q=Q("feira",E(1.0,1.12,u),.5,.45,bx=.5,bz=1.2); q.c("abraco",.5,1.03,.76,1.,rol=.014*s_(t*4),sy=1+.02*(1-out(a/.2)),somb=.4); return q
@pl(22,dep(22,1.95),dep(22,2.65))
def f(t,u,a): q=Q("feira",E(1.0,1.15,u),.6,.5,bx=.6,bz=1.1,treme=.8*max(0,1-a/.3)); q.c("la_cai",.45,1.0,.80,1.,rol=.012*s_(t*30),somb=.5); return q
@pl(22,dep(22,2.65),dep(22,3.65))
def f(t,u,a):
    q=Q("chao",E(1.0,1.06,u),.5,.6,by=1.,bz=1.75); q.q*=np.array([.72,.92,1.10],np.float32); k=min(1,a/.22); y=lerp(.05,.66,k*k)-.05*abs(s_(max(0,a-.22)*13))*max(0,1-(a-.22)/.3)
    q.c("pata",.72,.74,.15,1.,sy=.9) if a>.22 else 0; q.c("carimbo",.36,y,.34,1.,rol=-.6+1.25*k,somb=.9 if a>.22 else 0); return q
@pl(22,dep(22,3.65),9)
def f(t,u,a): k=out(a/.3); q=Q("feira",E(1.0,1.06,u),.5,.4,bx=.5); q.c("la_cai" if False else "la_palido",.5,.86,.52,.8,rol=.012*s_(t*31),somb=.5); q.c("gu_dois",.5,1.30+.5*(1-k),.92,1.1); return q
# 23 ----------------------------------------------- sobra uma
@pl(23,0,ini(23,"ninguém",.03))
def f(t,u,a): q=Q("feira",E(1.0,1.10,u),.5,.72,bx=.5); q.c("vg_0",.5,.80,.24,1.,sy=1+.008*s_(t*3),somb=1.); return q
@pl(23,ini(23,"ninguém",.03),ini(23,"ela",.03))
def f(t,u,a): q=Q("feira",E(1.0,1.06,u),.5,.4,bx=.3,bz=1.15); q.c("vz_par",.17,1.02,.66,.9,vida=1,t=t,somb=.4,rol=.02*ez(a/.3)); q.c("va_par",.85,1.02,.66,.9,vida=2,t=t,somb=.4,esp=True,rol=-.02*ez(a/.3)); q.c("do_bracos",.51,1.10,.60,1.05,t=t,vida=3,esp=True); return q
@pl(23,ini(23,"ela",.03),dep(23,.10))
def f(t,u,a): q=Q("feira",1.05,.5,.6,bx=.15+.6*u,bz=1.25); anda(q,.20+.42*u,.86,.46,t); return q
@pl(23,dep(23,.10),9)
def f(t,u,a): k=ez((a-.25)/1.05); q=Q("feira",1.03+.05*u,.5,.3,by=1-.8*k,bz=1.35); q.c("vg_0",.10,1.02+.62*k,.44,1.,sy=1+.006*s_(t*3)); q.c("sg_corpo",.60,lerp(1.02,1.72,k),1.62,1.,sy=1+.006*s_(t*3.2)); return q
# 24 ----------------------------------------------- Sogra?
@pl(24,0,9)
def f(t,u,a): q=Q("feira",E(1.0,1.05,u),.3,.6,bx=.4,bz=1.1); q.c("vg_0",.98,.90,.30,.9,esp=True,somb=.8); q.c("sg_corpo",.79,1.06,.98,1.); q.c("la_palido",.20,.98,.52,1.05,fala=24,t=t,rol=.012*s_(t*33),somb=.6); return q
# 25 ----------------------------------------------- Onça, né, meu genro?
@pl(25,0,dep(25,.35))
def f(t,u,a): q=Q("feiraq",E(1.0,1.14,u),.45,.42,bx=.6,bz=1.4); q.q*=.86; q.c("sg_ct",.5,1.05,.82,1.,fala=25,t=t,vida=1); return q
@pl(25,dep(25,.35),9)
def f(t,u,a): p=a*2.4; q=Q("feira",1.03,.5,.6,bx=.8-.35*u,bz=1.08); q.c("gu_dois",.10,.84,.40,.8,somb=.4); x=.66-.22*u; q.c("vg_%d"%(int(a*2)%2),x+.50,.88,.26,.9,esp=True,somb=.8); q.c("sg_orelha",x,.93-.012*abs(s_(math.pi*p)),.62,1.,rol=.018*s_(math.pi*p),somb=.7); return q
