from cena import *
VM=(214,40,34); AZ=(36,86,170); PR=(24,16,26); MU=(255,214,40)
E=lambda a,b,u:lerp(a,b,ez(u)*.7+u*.3)
fim=lambda l,p,d=.08,k=0:(lambda:w(l,p,True,k)+d)
ini=lambda l,p,d=.05,k=0:(lambda:w(l,p,False,k)-d)
def arco(q,x,y,h,d=.8,**k): q.c("n_arco",x,y,h,d,**k)
def port(q,x,y,h,abre=0.,d=.9,luz=None):          # porteira: de frente e, aberta, em perspectiva, presa no poste da esquerda
    L=h*1.568*H/W
    if abre<.45: q.c("n_porteira",x-L*.5*abre,y,h,d,sx=1-abre,sy=1+.10*abre,luz=luz)
    else: k=(abre-.45)/.55; q.c("n_porta2",x-L*.5+L*.02,y+.030,h*1.22,d,sx=lerp(1.15,1.,k),ax=.06,luz=luz)
def _zoom(q,z,fx,fy): q.q=cv2.warpAffine(q.q,np.array([[z,0,W*fx*(1-z)],[0,z,H*fy*(1-z)]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def passo(t,v=3.2): return ("vi_a0","vi_a1","vi_a2","vi_a1")[int(t*v)%4],.010*abs(s_(math.pi*t*v/2))
def retrato(q,x,y,h,d=1.):               # so o oval da placa
    if "n_ret" not in _rt:
        im=tex("n_arco"); hh,ww=im.shape[:2]; cx,cy,r=int(ww*.505),int(hh*.195),int(ww*.195); c=cv2.resize(im[cy-r:cy+r,cx-r:cx+r],None,fx=2.4,fy=2.4,interpolation=cv2.INTER_CUBIC); R=c.shape[0]/2; Y,X=np.mgrid[0:c.shape[0],0:c.shape[1]]; c=c.copy(); c[...,3]=(255*np.clip(R*.985-np.hypot(X-R,Y-R),0,1)).astype(np.uint8); cv2.imwrite("tx/n_ret.png",c); _rt["n_ret"]=1
    return q.c("n_ret",x,y,h,d)
_rt={}
def nome(q,t,t0):                        # nome na tela, sem fala
    k=out((t-t0)/.35)
    if k>0: poe(q.q,letra("DR. PELICIONI",62,(255,255,255),.05,(92,46,24,235),800,0,(255,214,140)),W/2-(1-k)*700,H*.15)
def ondas(q,u,v,t,n=3,cor=(120,220,255)):
    for i in range(n):
        k=((t*.9+i/n)%1); r=int(60+k*330); o=q.q.copy(); cv2.circle(o,(int(u),int(v)),r,cor,int(16*(1-k))+3,cv2.LINE_AA); q.q[:]=q.q*(k*.75+.25)+o*(1-(k*.75+.25))
def salao(q,y=1.0,d=1.25,t=0,h=.24,**k): q.c("n_gente",.5,y,h,d,luz=(.62,.60,.72),rol=.004*s_(t*2),**k)
# ============ 1. Ô, caseiro! ============
@pl(1,0,9)
def f(t,u,a):
    q=Q("manha",E(1.02,1.10,u),.60,.45,treme=max(0,1-t/.25)*1.5+.25*(forma(1,t) in "CD"))
    e=out(min(1,(t+.12)/.30)); arco(q,.5,.79,.62,.8); q.c("do_pa",.20,.80,.40,.85,t=t,vida=1,somb=.6,rol=-.03*(1-e)); port(q,.5,.815,.27,0,.9)
    q.c("vi_janela2",.485+.12*(1-e),.985,.525,1.12,fala=1,t=t,rol=.012*(1-e)*s_(t*40)+.008*s_(t*9),somb=.7); return q
# ============ 2. o caseiro é o dono ============
@pl(2,0,fim(2,"caseiro",.12))
def f(t,u,a): q=Q("manha",E(1.12,1.32,u),.5,.36,bz=1.5); q.c("do_calado",.5,1.04,.80,1.,t=t,vida=2); return q
@pl(2,fim(2,"caseiro",.12),9)
def f(t,u,a):
    k=mola(a/.28); q=Q("manha",1.+.05*u,.5,.3,bz=1.3,by=.2); arco(q,.5,1.40,1.30,1.,rol=.02*(1-min(1,k))); q.c("do_pa",.5,1.10+.30*(1-out(a/.3)),.55,1.15,t=t,vida=2)
    if t>w(2,"dono")-.05: q.tag("O DONO",.5,.485,96,mola((t-w(2,"dono")+.05)/.2)); 
    return q
# ============ 3. leilão na sexta ============
@pl(3,0,ini(3,"e",.02))
def f(t,u,a):
    q=Q("manha",E(1.0,1.08,u),.6,.35); arco(q,.33,1.02,.90,.85); q.c("vi_ri",.60,1.03,.64,1.05,fala=3,t=t,vida=1)
    s=w(3,"sexta-feira")
    if t>s: q.tag("SEXTA-FEIRA",.5,.085,92,mola((t-s)/.2))
    if t>w(3,"leilão")-.05: q.tag("LEILÃO",.76,.235,92,mola((t-w(3,"leilão")+.05)/.2),AZ,2)
    return q
@pl(3,ini(3,"e",.02),9)
def f(t,u,a): q=Q("manha",E(1.0,1.10,u),.66,.35,bx=.8,bz=1.3); q.c("do_pa",.20,1.0,.60,.8,t=t,vida=3,luz=(.86,.86,.90)); q.c("vi_ri",.68,1.22,.92,1.05,fala=3,t=t,cab=0,rol=.02*golpe(t,(w(3,"bobo"),w(3,"dono")),1,.25)); return q
# ============ 4. fecha a boca, abre a porteira ============
@pl(4,0,ini(4,"e",.0))
def f(t,u,a): q=Q("manha",E(1.55,1.75,u),.5,.33,bz=1.5); q.c("do_calado",.5,1.04,.80,1.,t=t,vida=2,rol=-.02*golpe(t,(w(4,"fecha"),),1,.3)); return q
@pl(4,ini(4,"e",.0),9)
def f(t,u,a):
    q=Q("manha",E(1.,1.05,u),.5,.5); k=ez((a-.05)/.75); arco(q,.5,.80,.62,.8); x=lerp(1.95,.86,out((a-.45)/1.0)); port(q,.5,.815,.27,k,.9); q.c("ca_lado",x,.945,.31,1.,somb=.9,rol=.006*s_(t*20)*(a<1.4)); q.c("do_pa",.13,.90,.44,1.05,t=t,vida=1,somb=.6); return q
# ============ 5. a dívida do trator ============
@pl(5,0,fim(5,"trator",.10))
def f(t,u,a): q=Q("manha",E(1.0,1.07,u),.5,.33,bx=.15,bz=1.25); q.c("vi_fala",.50,1.05,.72,1.,fala=5,t=t,vida=1,rol=.012*golpe(t,(w(5,"parcela"),),1,.3)); return q
@pl(5,fim(5,"trator",.10),ini(5,"mandei",.02))
def f(t,u,a):
    q=Q("vila",E(1.0,1.06,u),.6,.5,bz=1.3); q.c("n_parede",.93,1.02,1.05,.95); b=[w(5,"pagar")-.15,w(5,"três")+.02,w(5,"vezes")+.12]; g=golpe(t,b,1,.10); q.c("do_envelope",.33,.985,.62,1.05,rol=.035*g,t=t,vida=1,somb=.6)
    for i,x in enumerate(b):
        if t>x: q.tag(("TOC!","TOC! TOC!","TOC! TOC! TOC!")[i],.52,.12+.075*i,74+10*i,mola((t-x)/.15),(PR),(-5,3,-2)[i],cor=MU)
    return q
@pl(5,ini(5,"mandei",.02),9)
def f(t,u,a): q=Q("rica",E(1.02,1.14,u),.5,.45); m=abs(s_(t*9)); q.c("vi_sofa",.5,.90,.50,1.,sy=1+.012*m,rol=.006*s_(t*9),somb=1.15); q.tag("NÃO ESTOU!",.5,.19,92,mola((t-w(5,"não")+.05)/.2),AZ) if t>w(5,"não")-.05 else 0; return q
# ============ 6. a caminhonete fiada ============
@pl(6,0,fim(6,"fiado",.12))
def f(t,u,a):
    q=Q("manha",E(1.02,1.10,u),.5,.45,bx=.75); q.c("vi_beija",.62,.95,.64,1.,rol=.008*s_(t*5),t=t,somb=.6); s=w(6,"fiado")
    if t>s-.04: q.tag("FIADO",.62,.30,150,1+1.2*(1-out((t-s+.04)/.14)),VM,-9)
    return q
@pl(6,fim(6,"fiado",.12),9)
def f(t,u,a): q=Q("manha",E(1.0,1.12,u),.45,.30,bx=.9,bz=1.4); q.c("vi_fala",.52,1.32,1.0,1.,fala=6,t=t,vida=2); return q
# ============ 7. bota suja ============
@pl(7,0,ini(7,"e",.02))
def f(t,u,a):
    q=Q("coz",1.05,.5,.8,by=1.,bz=1.25)
    x=.80-.27*t/1.0*.75; q.c("vi_botas",x,.94-.022*abs(s_(t*4.5)),1.02,1.,rol=.05*s_(t*4.5)); return q
@pl(7,ini(7,"e",.02),9)
def f(t,u,a): q=Q("coz",E(1.0,1.08,u),.35,.5); q.c("mae_senta",.33,.97,.56,1.,t=t,rol=.012*s_(t*2),somb=.7); q.c("vi_aponta",1.17+.30*(1-out(a/.4)),1.0,.82,1.12,t=t,vida=1); return q
# ============ 8. e essa velha? ============
@pl(8,0,fim(8,"velha",.10))
def f(t,u,a): q=Q("coz",E(1.0,1.08,u),.55,.33,bx=.8,bz=1.2); q.c("vi_aponta",.54,1.06,.74,1.,fala=8,t=t,vida=1); return q
@pl(8,fim(8,"velha",.10),lambda:T[8]["fala_s"]+.03)
def f(t,u,a): q=Q("coz",E(1.35,1.5,u),.40,.25); q.c("mae_senta",.42,1.05,.72,1.,t=t,vida=2,rol=.01*s_(t*3)); return q
@pl(8,lambda:T[8]["fala_s"]+.03,9)
def f(t,u,a): q=Q("coz",E(1.35,1.6,u),.5,.33,bz=1.4); q.c("do_calado",.5,1.04,.80,1.,t=t); q.q[...,:2]*=.82; return q
# ============ 9. café com sal ============
@pl(9,0,fim(9,"responde",.15))
def f(t,u,a): q=Q("coz",E(1.0,1.12,u),.6,.25,bz=1.3); q.c("mae_cafe",.48,1.18,.92,1.,t=t,vida=1); return q
@pl(9,fim(9,"responde",.15),9)
def f(t,u,a):
    s=w(9,"sal"); q=Q("coz",E(1.0,1.10,u)+.35*out((t-s+.05)/.25),.72,.42,bz=1.1); q.c("mae_sal",.47,1.03,.74,1.,t=t,vida=1,rol=.006*s_(t*7)); 
    if t>s-.03: q.tag("SAL",.80,.40,104,mola((t-s+.03)/.2),AZ,-8,.4)
    return q
# ============ 10. café horrível / emprego ============
@pl(10,0,fim(10,"horrível",.14))
def f(t,u,a): q=Q("coz",E(1.02,1.10,u),.5,.35,bx=.8,treme=1.2*max(0,1-t/.8)); q.c("vi_cospe",.52,1.04,.74,1.,rol=.02*s_(t*23)*max(0,1-t/1.2),sy=1+.02*golpe(t,(.05,),1,.2)); return q
@pl(10,fim(10,"horrível",.14),fim(10,"ficar",.12))
def f(t,u,a): q=Q("coz",E(1.0,1.06,u),.5,.35,bx=.8,bz=1.2); q.c("vi_xicara",.52,1.05,.74,1.,fala=10,t=t,vida=1); return q
@pl(10,fim(10,"ficar",.12),9)
def f(t,u,a):
    q=Q("coz",E(1.0,1.08,u),.6,.3,bx=.9,bz=1.5); q.c("vi_xicara",.56,1.40,1.10,1.,fala=10,t=t,vida=1); s=w(10,"metade")
    if t>s-.03: q.tag("METADE",.5,.13,140,mola((t-s+.03)/.2),VM,-4)
    return q
# ============ 11. corre pro leiloeiro ============
@pl(11,0,9)
def f(t,u,a): q=Q("vila",1.05,.5,.5,bx=.15+.6*u,bz=1.25); q.c(f"co_{int(t*12)%8}",.28+.42*u,.90,.60,1.,somb=.6); return q
# ============ 12 a 15. o guichê ============
def guiche(q,le,x=.80,y=.80,h=.50,fala=None,t=0,**k): q.c(le,x,y,h,.9,fala=fala,t=t,vida=2,**k); q.c("n_balcao",.62,1.02,.27,1.)
@pl(12,0,9)
def f(t,u,a): q=Q("cart",E(1.0,1.06,u),.4,.4); guiche(q,"le_carimbo",.80,.91,.52,sy=1-.03*golpe(t,(.6,1.5,2.4),1,.08)); q.c("do_brada",.33,1.06,.66,1.12,fala=12,t=t,vida=1,rol=.015*golpe(t,(w(12,"dono"),w(12,"ninguém")),1,.3)); return q
@pl(13,0,fim(13,"sim",.10))
def f(t,u,a): q=Q("cart",E(1.0,1.06,u),.5,.33,bx=.7,bz=1.2); q.c("le_papel",.54,1.05,.76,1.,fala=13,t=t,vida=2); return q
@pl(13,fim(13,"sim",.10),9)
def f(t,u,a): q=Q("cart",1.05,.5,.5,bz=1.6); q.c("n_folha",.5,1.06+.5*(1-out(a/.2)),1.10*E(1.,1.0,u),1.); _zoom(q,E(1.0,1.28,u),.5,.62); q.esc(1.); return q
@pl(14,0,9)
def f(t,u,a): q=Q("cart",E(1.0,1.08,u),.5,.35,bx=.2,bz=1.2); q.c("do_letra",.50,1.05,.76,1.,fala=14,t=t,vida=1,rol=.02*golpe(t,(w(14,"não"),),1,.3)); return q
@pl(15,0,9)
def f(t,u,a):
    fs=T[15]["fala_s"]; q=Q("cart",E(1.0,1.05,u),.5,.4,bx=.7,bz=1.2,treme=2*golpe(t,(fs+.08,),1,.08)); q.c("le_carimbo",.52,.98,.70,1.,fala=15,t=t,vida=2,sy=1-.05*golpe(t,(fs+.08,),1,.10)); q.c("n_balcao",.5,1.09,.27,1.05)
    k=out((t-fs-.22)/.22); yb=int(H*k)
    if yb>0:                            # a persiana do guiche desce
        Y=np.arange(yb); b=((Y-yb)%64)/64; c=np.array([70,104,150],np.float32)*(.72+.34*b)[:,None]; c[b<.07]=(26,30,46); q.q[:yb]=c[:,None,:]; cv2.rectangle(q.q,(0,yb-46),(W,yb),(40,60,96),-1); poe(q.q,letra('FECHADO',150,(255,255,255),.05,VM+(255,),800,-4,(255,255,255)),W/2,yb-H*.55)
    return q
# ============ 16 e 17. a pergunta estranha ============
@pl(16,0,9)
def f(t,u,a): q=Q("cozq",E(1.0,1.08,u),.55,.33); q.c("mae_cafe",.13,1.05,.60,.9,t=t,vida=1,luz=(1.,.95,.94)); q.c("dr_cafe",.56,1.05,.72,1.05,t=t,vida=3,rol=.01*s_(t*1.3)); nome(q,t,.35); return q
@pl(17,0,lambda:T[17]["fala_s"]+.10)
def f(t,u,a): q=Q("cozq",E(1.0,1.09,u),.55,.30,bx=.3,bz=1.2); q.c("dr_perg",.50,1.06,.76,1.,fala=17,t=t,vida=3); return q
@pl(17,lambda:T[17]["fala_s"]+.10,9)
def f(t,u,a): q=Q("cozq",E(1.0,1.05,u),.5,.4); q.c("mae_cafe",.24,1.05,.56,1.,t=t,vida=1,rol=.03*ez((a-.25)/.3)); q.c("do_calado",.74,1.05,.56,1.05,t=t,vida=2,esp=True,rol=-.03*ez((a-.45)/.3)); return q
# ============ 18. a mensagem ============
@functools.lru_cache(400)
def _tela(txt,aud,pr):
    """conversa do celular: balao dele a esquerda, meu a direita"""
    S=Image.new("RGB",(490,990),(232,222,210)); d=ImageDraw.Draw(S); d.rectangle((0,0,490,112),fill=(24,92,84)); d.ellipse((24,30,84,90),fill=(250,246,236)); d.ellipse((42,38,66,62),fill=(40,30,40)); d.chord((34,60,74,104),180,360,fill=(40,30,40)); d.text((104,60),"Homem de branco",font=fnt(40,700),fill=(255,255,255),anchor="lm")
    d.rounded_rectangle((16,136,420,262),24,fill=(255,255,255),outline=(170,160,150),width=3); d.text((38,172),"O emprego é seu.",font=fnt(42,600),fill=(24,24,30),anchor="lm"); d.text((38,226),"Pela metade.",font=fnt(42,600),fill=(24,24,30),anchor="lm")
    if txt:
        f_=fnt(47,600); L=[];l=""
        for p in txt.split(" "):
            if f_.getlength((l+" "+p).strip())>345: L.append(l); l=p
            else: l=(l+" "+p).strip()
        L.append(l); h=36+58*len(L); d.rounded_rectangle((84,286,474,286+h),24,fill=(206,246,196),outline=(120,170,120),width=3)
        for i,x in enumerate(L): d.text((106,316+58*i),x,font=f_,fill=(24,24,30),anchor="lm")
    if aud:
        y=520; d.rounded_rectangle((16,y,440,y+116),24,fill=(255,255,255),outline=(170,160,150),width=3); d.polygon([(42,y+34),(42,y+82),(82,y+58)],fill=(24,92,84))
        for i in range(24): h=10+32*abs(math.sin(i*1.7)*math.cos(i*.6)); d.line((104+i*13,y+58-h,104+i*13,y+58+h),fill=(24,130,120) if i<pr*24 else (180,176,170),width=7)
    return np.array(S)[...,::-1].astype(np.float32)
@functools.lru_cache(4)
def _cel(): im=tex("n_cel"); m=((im[...,:3].min(2)>225)&(im[...,3]>200)).astype(np.uint8); k,l,s,_=cv2.connectedComponentsWithStats(m); i=1+s[1:,4].argmax(); return cv2.GaussianBlur((l==i).astype(np.float32),(0,0),.8)[...,None],s[i]
def celular(q,txt,aud,pr,x,y,h,**k):
    m,s=_cel(); b=premul("n_cel"); o=b.copy(); T_=cv2.resize(_tela(txt,aud,pr),(int(s[2]),int(s[3])),interpolation=cv2.INTER_AREA); f=np.zeros_like(b[...,:3]); f[s[1]:s[1]+s[3],s[0]:s[0]+s[2]]=T_; o[...,:3]=b[...,:3]*(1-m)+f*m; ih,iw=o.shape[:2]; u,v,z=q.pt(x,y); e=h*H*z/ih; r=k.get("rol",0); c,ss=c_(r),s_(r); M=np.array([[c*e,-ss*e,0],[ss*e,c*e,0],[0,0,1.]]); p=M@np.array([iw*.5,ih,0]); M[0,2]=u-p[0]; M[1,2]=v-p[1]; cola(q.q,o,M,1)
MSG="Aceito. Mas o que eu falo pro dono?"
@pl(18,0,ini(18,"e",.05,0))
def f(t,u,a):
    q=Q("cozq",E(1.0,1.06,u),.4,.4,bz=1.5); a0,a1=w(18,"aceito")-.05,w(18,"dono",True); n=int(len(MSG)*min(1,max(0,(t-a0)/(a1-a0)))); celular(q,MSG[:n],False,0,.56,1.08,.90,rol=.01*s_(t*2))
    if t<a0+.2: q.tag("QUINTA-FEIRA",.5,.10,96,mola(t/.2)*(1-ez((t-a0)/.2)))
    return q
@pl(18,ini(18,"e",.05,0),lambda:T[18]["fala_s"]+.02)
def f(t,u,a): q=Q("cozq",E(1.06,1.22,u),.4,.42,bz=1.5); s=w(18,"áudio")-.35; celular(q,MSG,t>s,0,.56,1.08,.90,rol=.01*s_(t*2)+.02*s_(t*50)*(0<t-s<.3)); return q
@pl(18,lambda:T[18]["fala_s"]+.02,9)
def f(t,u,a): q=Q("cozq",E(1.0,1.10,u),.5,.30); q.c("dr_perg",.88,.98,.50,.85,t=t,vida=3,luz=(.80,.78,.82),esp=True); q.c("do_tel",.42,1.05,.74,1.05,t=t,vida=1,rol=-.02*ez(a/.5)); ondas(q,*q.pt(.30,.40)[:2],t); return q
# ============ 19 a 28. o leilão ============
@pl(19,0,ini(19,"o",.02))
def f(t,u,a): q=Q("leilao",E(1.0,1.05,u),.5,.4); q.c("le_martelo",.5,.78,.46,.8); q.c("n_balcao",.5,.86,.18,.8,somb=1.1); salao(q,1.0,1.2,t,.25); salao(q,1.10,1.4,t+1,.25,esp=True); q.tag("SEXTA-FEIRA",.5,.10,110,mola(t/.2)); return q
@pl(19,ini(19,"o",.02),9)
def f(t,u,a): q=Q("leilao",E(1.0,1.16,u),.62,.18,bz=1.5,by=0); q.c("le_martelo",.44,1.05,.88,1.,rol=-.03*u,t=t,vida=1); return q
@pl(20,0,9)
def f(t,u,a): q=Q("leilaox",E(1.0,1.10,u),.5,.30,bx=.1,bz=1.4); q.c("dr_dedo",.50,1.0,.66,1.,fala=20,t=t,vida=3); salao(q,1.06,1.25,t,.22); return q
@pl(21,0,9)
def f(t,u,a): q=Q("leilaox",E(1.0,1.07,u),.5,.33,bx=.9,bz=1.4); q.c("vi_peito",.48,1.05,.74,1.05,fala=21,t=t,vida=1); return q
@pl(22,0,9)
def f(t,u,a): q=Q("leilaox",E(1.0,1.14,u),.45,.42,bx=.1,bz=1.4); q.c("dr_mic",.48,1.04,.74,1.,t=t,vida=3); return q
def caixa_audio(q,t,a):
    k=mola(a/.25); X,Y=W/2,H*.13; o=letra("ÁUDIO DO HOMEM DE BRANCO",44,(255,255,255),.0,(24,92,84,240),700); poe(q.q,o,X,Y-70,k)
    for i in range(34):
        x=int(X-34*12+i*24); h=int((14+78*abs(s_(i*.9+t*13)*s_(i*.37+t*7)))*min(1,k)*(1 if t<T[23]["fala_s"] else .15)); cv2.line(q.q,(x,int(Y+30-h/2)),(x,int(Y+30+h/2)),(200,240,120),12,cv2.LINE_AA)
@pl(23,0,fim(23,"caseiro",.10))
def f(t,u,a): q=Q("leilaox",E(1.14,1.26,u),.45,.42,bx=.1,bz=1.4); q.c("dr_mic",.48,1.04,.74,1.,t=t,vida=3); ondas(q,*q.pt(.86,.585)[:2],t); caixa_audio(q,t,a); return q
@pl(23,fim(23,"caseiro",.10),fim(23,"leilão",.05))
def f(t,u,a): q=Q("leilao",E(1.0,1.12,u),.40,.30,bz=1.4,by=.2); q.c("le_olha",.52,1.05,.78,1.,t=t,vida=2,rol=-.02*ez(a/.3)); caixa_audio(q,t,9); return q
@pl(23,fim(23,"leilão",.05),9)
def f(t,u,a): q=Q("leilaox",E(1.0,1.30,u),.5,.28,bx=.9,bz=1.4,treme=.8); q.c("vi_palido",.5,1.05,.78,1.,t=t,sx=1-.03*u,rol=.006*s_(t*47)); caixa_audio(q,t,9); return q
@pl(24,0,9)
def f(t,u,a): q=Q("leilaox",E(1.0,1.08,u),.5,.33,bx=.9,bz=1.4,treme=.4*max(0,1-t)); q.c("vi_levanta",.46,1.05+.12*(1-out(t/.2)),.76,1.05,fala=24,t=t,vida=1); return q
@pl(25,0,ini(25,"mandou",.03))
def f(t,u,a): q=Q("leilao",E(1.0,1.06,u),.5,.33,bx=.2,bz=1.4,by=.3); q.c("do_firme",.52,1.05,.76,1.,fala=25,t=t,vida=1); return q
@pl(25,ini(25,"mandou",.03),lambda:T[25]["fala_s"]+.06)
def f(t,u,a): q=Q("leilao",E(1.0,1.10,u),.45,.30,bx=.2,bz=1.6,by=.3); q.c("do_firme",.60,1.44,1.18,1.,fala=25,t=t,vida=1); return q
@pl(25,lambda:T[25]["fala_s"]+.06,9)
def f(t,u,a): q=Q("leilaox",E(1.0,1.08,u),.5,.5,bx=.9,bz=1.5); retrato(q,.5,.50,.42*mola(a/.25)+1e-3); q.c("vi_palido",.5,1.12,.56,1.1,t=t,rol=.008*s_(t*47)); return q
@pl(26,0,fim(26,"dono",.08))
def f(t,u,a): q=Q("leilao",E(1.0,1.07,u),.5,.33,bz=1.3,by=.3); q.c("le_olha",.52,1.05,.76,1.,fala=26,t=t,vida=2); return q
@pl(26,fim(26,"dono",.08),ini(26,"eu",.12))
def f(t,u,a):
    q=Q("leilao",1.05,.5,.5,bz=1.7); q.c("n_folha",.5,1.06,1.10,1.); _zoom(q,E(1.0,1.16,u),.5,.55); s=w(26,"falsa")
    if t>s-.05: q.tag("FALSA",.5,.33,230,1+1.3*(1-out((t-s+.05)/.13)),VM,-12)
    return q
@pl(26,ini(26,"eu",.12),9)
def f(t,u,a): q=Q("leilao",E(1.0,1.10,u),.45,.30,bz=1.4,by=.2); q.c("le_para",.52,1.05,.80,1.,fala=26,t=t,vida=2); return q
@pl(27,0,9)
def f(t,u,a): q=Q("leilaox",E(1.08,1.0,u),.5,.4,bx=.9,bz=1.4); q.c("vi_fino",.48,1.06,.72,1.05,fala=27,t=t,vida=1,rol=.01*s_(t*11)); return q
@pl(28,0,9)
def f(t,u,a): q=Q("leilao",E(1.0,1.14,u),.45,.30,bx=.2,bz=1.5,by=.3); q.c("do_firme",.58,1.28,1.02,1.,fala=28,t=t,vida=1); return q
# ============ 29. a conta ============
@pl(29,0,ini(29,"e",.05))
def f(t,u,a): q=Q("leilao",E(1.0,1.05,u),.5,.45,bz=1.2); k=out(t/.6); q.c("vi_fino",.90,1.05,.66,.95,t=t,esp=True,vida=1); q.c("do_paga",.33+.04*k,1.07,.78,1.08,t=t,vida=2); return q
@pl(29,ini(29,"e",.05),9)
def f(t,u,a):
    q=Q("vila",1.03,.5,.6,bz=1.25,bx=.3+.2*u); x=lerp(.62,1.05,ez((a-.5)/2.4)); j=.003*s_(t*24); q.c("gu_lado",x,.93+j,.25,1.,somb=1.1); q.c("ca_lado",x-.22,.836+j,.165,1.,esp=False); q.c("vi_fino",.13,1.05,.46,1.15,t=t,vida=1); return q
# ============ 30 a 32. a volta ============
@pl(30,0,ini(30,"a",.10))
def f(t,u,a): q=Q("tarde",E(1.0,1.05,u),.5,.5); arco(q,.5,.79,.62,.8,luz=(.86,.74,.84)); n,j=passo(t); q.c(n,lerp(1.05,.62,u),.93-j,.44,1.,somb=.6); port(q,.5,.815,.27,1,.9); return q
@pl(30,ini(30,"a",.10),9)
def f(t,u,a): q=Q("tarde",1.05,.5,.7,by=1.,bz=1.35); n,j=passo(t); q.c(n,lerp(.62,.42,u),.97-2*j,1.30,1.,somb=.5); return q
@pl(31,0,9)
def f(t,u,a): q=Q("tarde",E(1.0,1.08,u),.55,.4); arco(q,.44,1.02,.90,.85,luz=(.90,.80,.88)); q.c("n_porta2",.03,.90,.42,.85,ax=.06,luz=(.88,.78,.86)); q.c("vi_humilde",.56,1.04,.60,1.05,fala=31,t=t,vida=1); return q
@pl(32,0,fim(32,"tem",.32))
def f(t,u,a): q=Q("varanda",E(1.0,1.06,u),.5,.3,bx=.7); q.c("mae_cafe",.48,1.06,.74,1.,fala=32,t=t,vida=1); return q
@pl(32,fim(32,"tem",.32),lambda:T[32]["fala_s"]+.02)
def f(t,u,a): q=Q("varanda",E(1.04,1.24,u),.55,.28,bx=.7,bz=1.2); q.c("mae_grita",.48,1.06,.80,1.,fala=32,t=t,vida=1,rol=-.02*golpe(t,(w(32,"caseiro"),w(32,"fecha")),1,.3)); return q
FQ=lambda:T[32]["fala_s"]+1.15
@pl(32,lambda:T[32]["fala_s"]+.02,FQ)
def f(t,u,a): q=Q("tarde",E(1.0,1.10,u),.5,.33); q.c("n_porta2",.04,.86,.44,.8,ax=.06,luz=(.88,.78,.86)); q.c("vi_quem2",.54,1.05,.74,1.05,t=t,rol=.02*golpe(t,(T[32]["fala_s"]+.30,),1,.4)); return q
@pl(32,FQ,9)
def f(t,u,a):
    q=Q("tarde",E(1.0,1.04,u),.5,.5,treme=1.2*golpe(a,(.62,),1,.06)); arco(q,.5,.79,.62,.8,luz=(.86,.74,.84)); q.c("vi_a1",.52,.80,.42,.85,t=t,vida=1,somb=.6); port(q,.5,.815,.27,1-min(1,max(0,(a-.10)/.50))**1.6,.9,luz=(.92,.84,.90)); return q
