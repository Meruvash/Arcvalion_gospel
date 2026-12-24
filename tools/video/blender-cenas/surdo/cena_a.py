exec(open("comum.py").read())
def px(tex): i=bpy.data.images.load(TXP(tex),check_existing=True); return i.size[0],i.size[1]
def parede(tex,y,larg_min,alt_min,z0=0.,x=0.,tom=(1,1,1)):
    """cenário interno pintado, em pé, grande o bastante para cobrir o quadro"""
    w,h=px(tex); a=max(alt_min,larg_min*h/w); b=a*w/h; o=malha([(x-b/2,y,z0),(x+b/2,y,z0),(x+b/2,y,z0+a),(x-b/2,y,z0+a)],[(0,1,2,3)],[(0,0),(1,0),(1,1),(0,1)],mat(tex,1,tom)); return o
def opac(o,v):
    for n in o.data.materials[0].node_tree.nodes:
        if n.type=="MATH": n.inputs[1].default_value=v
def tinta(o,t):
    for n in o.data.materials[0].node_tree.nodes:
        if n.type=="MIX_RGB": n.inputs[2].default_value=(*t,1)
def assenta(k,d=.45): return back_(min(1,k/d))           # entra com impulso, passa um pouco e assenta
def vivo(o,q,f=.25,r=.012,s=.006,fa=0): o.scale=(1,1,1+s*s_(q*f+fa)); o["rol"]=r*s_(q*f*.8+fa)
def bate(q,q0,a=.05): w=(q-q0)/24; return a*math.exp(-w*9)*s_((q-q0)*2.5) if w>0 else 0
def chao_(tex,y0=-7,y1=5,m=6.,lad=5.):
    malha([(-m,y0,.004),(m,y0,.004),(m,y1,.004),(-m,y1,.004)],[(0,1,2,3)],[((x+1.1)/lad+.35,(y+1.6)/lad+.33) for x,y in((-m,y0),(m,y0),(m,y1),(-m,y1))],mat(tex,1,(1,1,1),True))
def busto(k,base,H0,H1,x0=0,x1=0,az0=0,az1=0,ro0=0,ro1=0,l=42,e=None,sob=.05):
    """meio corpo: a borda de baixo do quadro fica sempre acima do corte do desenho"""
    e=ez(k) if e is None else e; H=lerp(H0,H1,e); d=H*l/36; z=base+sob+H/2; a=math.radians(lerp(az0,az1,e)); x=lerp(x0,x1,e); return cam(V(x+d*s_(a),-d*c_(a),z),V(x,0,z),l,lerp(ro0,ro1,e))
class Passo:
    """alterna os desenhos da corrida (mesma tela) a cada n quadros"""
    def __init__(s,nomes,alt,pos,n,**k):
        nn=[x for x in nomes if os.path.exists(D+f"tx/{x}.png")] or [nomes[-1][:-1]]; s.n=n; s.o=carta(nn[0],alt,pos,**k); s.im=[bpy.data.images.load(D+f"tx/{x}.png",check_existing=True) for x in nn]; s.t=s.o.data.materials[0].node_tree.nodes["img"]
    def poe(s,q): s.t.image=s.im[int(q//s.n)%len(s.im)]
    def salto(s,q,h): return h*s_(math.pi*(q%s.n+.5)/s.n)     # sobe e pousa uma vez por passada
# ---------- 1 gancho: o cartório
GZ,SZ=.05,-.10
def cartorio():
    parede("w_cart",4.6,5.2,8.8,-3.3); c=carta("cad_1",1.18,(-.02,2.7,1.50)); s=carta("so_ri",2.38,(-.55,1.10,SZ)); g=carta("mv_gof_X",2.32,(.47,1.0,GZ)); d=carta("do_orelha",1.46,(-.02,0,.42)); b=carta("n_balcao",1.20,(0,-.40,-.12),None)
    return c,g,s,d,b
def ri(g,s,q):
    b="mv_gof_"+"DCDB"[int(q//3)%4]
    if os.path.exists(D+f"tx/{b}.png"): g.data.materials[0].node_tree.nodes["img"].image=bpy.data.images.load(D+f"tx/{b}.png",check_existing=True)   # gargalhada
    g.location.z=GZ+.020*abs(s_(q*.75)); g["rol"]=.03*s_(q*.38); s.location.z=SZ+.026*abs(s_(q*.82+1)); s["rol"]=.035*s_(q*.41+1)
@pl(1,0,9)
def f():
    c,g_,s,d,b=cartorio()
    def g(k,q):   # um plano só: chega devagar até 1,0 s e decide depois
        t=q/24; ri(g_,s,q); vivo(d,q,.3,.014,.008); e=.10*t+.767*ez((t-.9)/1.35); return cam(vl((.24,-2.85,1.66),(-.02,-2.0,1.64),e),vl((.03,0,1.42),(-.01,0,1.50),e),lerp(35,40,e),lerp(-.03,.02,e))
    return g
TEMG=all(os.path.exists(D+f"tx/mv_g{c}_{j}.png") for c in 'mb' for j in(0,1)); GH=.46   # galinhas correndo de asa aberta
TEMN=os.path.exists(D+"tx/mv_ne_7.png"); NALT,NZ=1.25*1580/1409,-.0586     # neta em 8 fases: altura da tela do desenho e chão
# ---------- 2 o golpe
@pl(2,0,1.4)
def f():
    PANO[0]='w_pano1'; mundo(gira=.3); fundao(0,1); chao_('w_chao'); g_=carta("go_caneta",1.55,(0,0,.35)); m=carta("ag5_mesa",.72,(0,-.34,-.12),None); tufos(MATO)
    def g(k,q): e=assenta(k,.36); w=ez((k-.40)/.60); g_.location=(lerp(.10,.03,e),lerp(.50,0,e)-.18*w,lerp(.29,.41,e)); g_["rol"]=lerp(-.10,0,e)+.012*s_(q*.3)+.02*w; g_.scale=(1,1,1+.006*s_(q*.3)); return busto(k,.35,2.05,1.86,.0,-.03,9,-3,.04,-.015,42,k*.35+w*.65,-.04)
    return g
@pl(2,1.4,2.6)
def f():
    PANO[0]='w_pano2'; mundo(gira=1.2); carta("w_casa",3.9,(-.5,2.9,-.25),"z"); carta("w_manga_d",5.2,(5.4,8,-.1)); pa=Passo([f"mv_assina_{i}" for i in range(12)],1.552,(0,0,.45),2); d=pa.o; tufos([(-2.0,1.3,.7,0),(2.1,1.4,.7,1)])
    def g(k,q): e=out(k); pa.poe(q); return busto(k,.45,1.92,1.74,0,.02,-16,2,-.05,.01,42,e)
    return g
VX,VY=.5,.50   # centro da palavra VENDER no papel (fração da largura, fração da altura a partir de baixo)
@pl(2,2.6,4.15)
def f():
    chata("b_estr",26,(0,0,-.05),0,1,(.42,.28,.26)); chata("w_mesa",8.2,(.57,0,-.02)); p=chata("p_proc",1.9,(0,0,.05)); sb=sombra((.1,-.1),2.4,3.2,.5); w_,h_=px("p_proc"); H=1.9*h_/w_; tx,ty=(VX-.5)*1.9,(VY-.5)*H
    def g(k,q):
        e=out(k/.34); p.location=(lerp(1.7,0,e),lerp(-2.0,0,e),lerp(.5,.05,e)); r=lerp(.9,-.03,assenta(k,.34)); p.rotation_euler=(0,0,r); sb.location=(p.location.x+.12,p.location.y-.14,.012); sb.rotation_euler=(0,0,r); w=ez((k-.30)/.52); w=w*.97+.03*k
        return cam(vl((-.4,-1.05,4.7),(tx+.05,ty-.12,3.30),w),vl((0,.1,0),(tx+.05,ty,0),w),lerp(35,36,k),lerp(.16,.03,w))
    return g
@pl(2,4.15,5.5)
def f():
    PANO[0]='w_pano2'; mundo(gira=1.0); n0=len(CARTAS); fundao(3,1); FU=[(o,o.location.copy()) for o in CARTAS[n0:]]; carta("w_vila_d",4,(7,22,-.1)); GA=[(carta(n_,a,(x,y,-.02),"z",e),sombra((x,y),a*1.1,a*.4,.55),x,y,v) for n_,a,x,y,v,e in (("ag5_gal1",.36,-.36,-.70,-1,True),("ag5_gal3",.34,.30,-.55,1,True),("ag5_gal1" if TEMG else "ag5_gal2",.40,.72,.9,1,not TEMG))]; GR=[[carta(f"mv_g{c}_{j}",GH,(x,y,-.02),"z",v<0) for j in(0,1)] for c,x,y,v in (("m",-.36,-.70,-1),("b",.30,-.55,1),("m",.72,.9,1))] if TEMG else []; FO=[carta("ag5_folha",.11+.03*(i%3),(0,-.4,0),"tudo") for i in range(12)]; P2=[carta("c_poeira",1.1,(0,2.6,0),"z",bool(i%2)) for i in range(4)]; n=carta("n_vendida",1.95,(0,0,3)); sb=sombra((0,0),1.6,.6,.6); chao_('w_chao'); tufos(MATO); tufos([(-.50,-.07,.20,0),(.50,-.07,.20,1),(-.40,-.10,.20,0),(.60,-.10,.17,1)]); P_=[carta("c_poeira",.75,(0,-.1+.05*i,-.05),"z",bool(i%2)) for i in range(6)]
    def g(k,q):
        q0=7; e=min(1,q/q0); e=e*e; n.location.z=lerp(1.9,-.10,e); w=max(0,q-q0)/24; n["rol"]=lerp(-.22,.0,e)+(.10*math.exp(-w*5)*s_(w*26) if w else 0); sb.scale=(.4+.6*e,.4+.6*e,1)
        for i,o in enumerate(P_): u=out(w/.75); s=(-1 if i%2 else 1); o.hide_render=w<=0; o.location=(s*(.15+u*(.55+.28*(i//2))),-.15-.08*i,-.06+.16*u*(i//2)); z=.5+1.0*u; o.scale=(z,z,z); opac(o,max(0,.95*(1-w/.85)))
        for o,l in FU:   # o tranco corre pelo chão e chega ao fundo um pouco depois
            u=w-l.y*.012; o.location=l+V(.05*math.copysign(1,l.x)*out(u/.3) if u>0 else 0,0,.13*math.exp(-u*7)*abs(s_(u*22)) if u>0 else 0)
        for i,(o,so,x,y,v) in enumerate(GA):   # galinhas: susto, salto e fuga para fora
            u=max(0,w-.03*i); j=min(1,u/.10); xx=x+v*(1.75*u+.7*u*u); h=.30*abs(s_(min(u,.26)*12.1))+.05*abs(s_(u*26))*(u>.26); o.location=(xx,y,h-.02); o["rol"]=-v*.45*j*(1 if u<.26 else .35)+.12*s_(q*1.7)*j; so.location=(xx,y,.02); so.scale=(1-.8*h,1-.8*h,1)
            if GR:
                cor=q>q0; o.hide_render=cor; h2=.16*s_(math.pi*min(1,u/.22)) if u<.22 else 0.
                for j2,p in enumerate(GR[i]): p.hide_render=not(cor and (q//2)%2==j2); p.location=(xx,y,h2-.02); p["rol"]=0.
                if cor: so.scale=(1.2-h2,1.2-h2,1)
        for i,o in enumerate(FO):
            a=i*2.399; u=max(0,w); o.hide_render=w<=0; o.location=(1.25*c_(a)*out(u/.6)+.06*s_(q*.5+i),-.30+.5*s_(a),max(.03,.05+(1.5+.5*(i%4)/3)*u*2.1-(3.0+.25*(i%3))*u*u)); o["rol"]=a+q*.28*(-1 if i%2 else 1)
        for i,o in enumerate(P2): u=max(0,w-.12); s=(-1 if i%2 else 1); z=.6+.9*u; o.hide_render=u<=0; o.location=(s*(.9+1.3*(i//2)+.9*u),2.6+.3*i,-.1); o.scale=(z,z,z); opac(o,.6*(1-u/1.0))
        t=bate(q,q0,.07); return cam(vl((.75,-3.7,.55),(-.12,-3.45,1.0),ez(k))+V(t*.6,0,t),vl((0,0,1.35),(0,0,1.18),ez(k))+V(0,0,t),lerp(33,37,k),lerp(.09,-.01,ez(k))+t*.35)
    return g
@pl(2,5.5,9)
def f():
    PANO[0]='w_pano1'; mundo(chao="w_chao2",gira=1.0); fundao(2,1); chao_("w_chao2"); pn=Passo([f"mv_ne_{i}" for i in range(8)],NALT,(0,0,0),2) if TEMN else Passo(("ne_corre1","ne_corre2"),1.25,(0,0,0),5); n=pn.o; sn=sombra((0,0),.9,.4); tufos([(-1.9,1.6,.7,0),(2.0,2.0,.7,1),(-3.6,3.2,.8,1),(3.8,3.4,.8,0)]); tufos([(-1.15,-1.5,.42,0),(1.25,-1.4,.42,1)],"_d"); pl_=chata("mv_placa_s",3.75,(0,0,.02),0,.0,(.03,.02,.07)); im=[x for x in pl_.data.vertices]
    def g(k,q):
        pn.poe(q); h=0. if TEMN else pn.salto(q,.13); y=lerp(1.5,-.15,out(k)); x=lerp(-.55,.05,out(k)); n.location=(x,y,h+(NZ if TEMN else 0)); n["rol"]=0. if TEMN else .04*s_(math.pi*q/5); hs=(.18 if (q//2)%4==3 else 0.) if TEMN else .8*h; sn.location=(x,y,.03); sn.scale=(1-hs,1-hs,1)
        w=ez((k-.34)/.42); pl_.location=(lerp(1.9,.05,w),lerp(-3.2,-.35,w),.02); pl_.rotation_euler=(0,0,lerp(.5,.08,w)); pl_.scale=(1,1.35,1); opac(pl_,.62*min(1,w*3)); t=ez((k-.5)/.28); tinta(n,(lerp(1,.50,t),lerp(1,.42,t),lerp(1,.66,t)))
        e=ez(k); return cam(vl((.45,-3.0,.95),(-.12,-3.0,1.75),e),vl((-.1,.2,.72),(0,0,.50),e),lerp(40,42,e),lerp(-.05,.02,e))
    return g
# ---------- 3 rasgou a cópia
@pl(3,0,1.35)
def f():
    PANO[0]='w_pano2'; mundo(gira=1.85); carta("w_casa",3.9,(-.6,3.4,-.25),"z"); carta("w_manga_d",5.2,(5.4,8,-.1)); pr=Passo([f"mv_ra_{i}" for i in range(4)],1.552,(0,0,.42),1); d=pr.o; tufos([(-2.0,1.5,.8,0),(2.1,1.6,.8,1)])
    PI=[carta(f"mv_pic_{i%4}",.045+.014*(i%3),(0,-.16,1),"tudo",ax=.5,ay=.5) for i in range(14)]
    def g(k,q):
        t=q/24; t0=.50; a=ez(t/.42); u=max(0,t-t0); rs=u>0; tr=s_(q*2.6)*.012*a*(not rs)                       # força, treme
        y=math.exp(-u*7)*math.cos(u*17) if rs else 0; ch=ez((u-.22)/.40)                                          # tranco; depois o queixo sobe
        d.scale=((1-.07*a if not rs else 1+.10*y+.015*ch),1,(1-.045*a if not rs else 1+.03*(1-y)*min(1,u*8)-.03+.035*ch)+.004*s_(q*.3)); d["rol"]=.035*a*(not rs)+tr+(-.03*y-.035*ch if rs else 0); d.location.z=.42-.03*a*(not rs)
        pr.poe(0 if not rs else 1 if u<.07 else 2 if u<.15 else 3)          # um papel só: inteiro, abre no topo, abre mais, uma metade em cada mão
        for i,o in enumerate(PI): b=i*2.399; o.hide_render=not rs; o.location=((-1 if i%2 else 1)*(.04+(.27+.23*abs(c_(b)))*out(u/.30))+.02*s_(q*.6+i),-.20-.2*abs(s_(b)),1.12+(.6+.8*abs(s_(b*1.7)))*u*2.0-3.6*u*u); o["rol"]=b+q*.35*(-1 if i%2 else 1)
        w=.45*ez(t/.5)+.55*out(u/.35); im=.035*math.exp(-u*9)*s_(u*50) if rs else 0; return busto(k,.42,2.06,1.86,.02,0,12,-2,.05,-.01+im,42,w)
    return g
@pl(3,1.35,2.4)
def f():
    PANO[0]='w_pano1'; mundo(gira=1.2); fundao(1,1); chao_('w_chao'); tufos([(-1.5,2.0,.6,0),(1.6,2.3,.6,1),(-2.9,3.4,.8,1),(3.0,3.6,.8,0)]); a=chata("p_proc_e",.62,(0,0,1)); b=chata("p_proc_d",.62,(0,0,1)); sa=sombra((0,0),.60,1.12,.5); sb=sombra((0,0),.60,1.12,.5)
    def g(k,q):
        for o,so,s,d in((a,sa,-1,0.),(b,sb,1,.10)):
            alto=.02*(s>0)
            u=min(1,max(0,(k-d)/.72)); f_=1-u; x=s*(.13+.20*s_(u*3.14)); y=-.15*s+.25*s_(u*3.14*1.4)*f_; z=.03+alto+1.75*(f_**1.25); o.location=(x,y,z); o.rotation_euler=(.95*f_*(.7+.3*c_(u*7)),s*.6*f_*s_(u*7+.6),s*(-.16+1.1*f_*c_(u*3))); h_=min(1,(z-.03-alto)/1.2); ro=o.rotation_euler.z; so.location=(x+s*.13*c_(ro)+.035,y+s*.13*s_(ro)-.035,.012); so.rotation_euler=(0,0,ro); so.scale=(1+.9*h_,1+.6*h_,1); opac(so,.80*(1-h_)**1.5+.04)   # embaixo da metade: larga e fraca no alto, firme no pouso
        e=ez(k); return cam(vl((.35,-2.5,2.0),(.0,-1.45,1.95),e),vl((0,.1,.85),(0,.0,0),ez(k/.75)),lerp(33,35,k),lerp(-.08,.03,e))
    return g
@pl(3,2.4,9)
def f():
    PANO[0]='w_pano1'; mundo(chao="w_chao2",gira=.2); [carta(t+"_d",a,p,"z",m) for t,a,p,m in (("w_casa",4.0,(6.6,9.5,-.06),True),("w_curral",2.7,(-5.6,8.0,-.06),True),("w_manga",5.4,(-9.5,13,-.06),False),("w_silo",5.0,(-8.0,17,-.06),False),("w_paiol",4.8,(11.5,15,-.06),False),("w_vila",4.6,(6.5,26,-.1),False),("w_vila",4.6,(-9,27,-.1),True))]
    malha([(-1.9,-7,.006),(1.9,-7,.006),(1.9,34,.006),(-1.9,34,.006)],[(0,1,2,3)],[(0,0),(.7,0),(.7,8.2),(0,8.2)],mat("w_chao",1,(1,1,1),True)); sb=sombra((0,8),2.9,1.1,.7); D_=[carta("c_poeira",1.3,(0,9,0),"z",bool(i%2)) for i in range(8)]; c=carta("go_carro",1.95,(0,8,0)); tufos([(-3.0,1,.7,0),(3.1,.5,.7,1),(-3.2,4.4,.8,1),(3.3,4,.8,0),(-3.2,8,.8,0),(3.4,7.6,.8,1)])
    def g(k,q):
        y=lerp(17,-.4,1-(1-k)**1.7); c.location=(.03*s_(q*1.1),y,.04*abs(s_(q*.9))); c["rol"]=.012*s_(q*1.1); sb.location=(0,y+.30,.013)
        for i,o in enumerate(D_): t=(q/14+i/8)%1; s=(-1 if i%2 else 1); o.location=(s*(.55+1.0*t),y+.35+2.6*t,-.05+.25*t); z=.55+.9*t; o.scale=(z,z,z); opac(o,.85*(1-t)*min(1,t*6))
        return cam(vl((.55,-4.6,.75),(-.18,-4.3,1.10),ez(k)),vl((0,0,1.05),(0,0,.95),k),lerp(33,34,k),lerp(-.04,.02,k)+.006*s_(q*2.2)*k)
    return g
# ---------- 4 corre pro escritório
@pl(4,0,9)
def f():
    PANO[0]='w_pano2'; mundo(gira=.6); carta("w_vila",4.3,(-6.4,3.4,-.05),None); carta("w_vila",4.3,(16.5,3.6,-.05),None,True); carta("w_vila_d",6.0,(-2,11,-.05),None); carta("w_vila_d",6.0,(14,11.5,-.05),None,True); carta("w_manga_d",4.2,(1.0,7.5,-.1)); 
    F=carta("w_fachada" if os.path.exists(D+"tx/w_fachada.png") else "w_casa",3.5,(4.7,2.2,-.05),None); sombra((4.7,2.0),5,.8,.5); pd=Passo([f"mv_co_{i}" for i in range(8)],1.97,(0,0,0),2,giro=None); d=pd.o; sb=sombra((0,0),1.2,.45); tufos([(-3.4,1.5,.6,0),(-.6,1.7,.55,1)]); fr=[carta("w_flor_dd",.62,(x,-1.75,-.12),"z",bool(i%2)) for i,x in enumerate((-3.2,-.6,1.6))]; P_=[carta("c_poeira",.5,(0,0,-.05),"z",bool(i%2)) for i in range(5)]
    def g(k,q):
        X=lambda k:lerp(-3.4,3.75,1-(1-k)**1.45); x=X(k); pd.poe(q); h=.16 if (q//2)%4==3 else 0.   # o voo já está no desenho; aqui só encolhe a sombra
        d.location=(x,0,-.049); d["rol"]=0; d.rotation_quaternion=Matrix.Rotation(.05*(1-k),3,"Y").to_quaternion(); sb.location.x=x; sb.scale=(1-h,1-h,1)
        for i,o in enumerate(P_): t=(q/10+i/5)%1; o.location=(X(max(0,k-t*10/37))-.45,.08,-.05+.1*t); z=.35+.8*t; o.scale=(z,z,z); opac(o,.8*(1-t)*min(1,t*6)*min(1,q/4))
        cx=x*.93+lerp(.30,.18,k); return cam(V(cx-.1,-4.0,lerp(1.0,1.25,k)),V(cx,0,lerp(1.02,1.12,k)),lerp(37,38,k),.006*s_(math.pi*q/8))
    return g
principal()
