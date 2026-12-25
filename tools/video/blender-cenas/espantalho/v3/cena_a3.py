exec(open("comum3.py").read()); exec(open("campo.py").read())
import random
# ---------- ferramentas ----------
def tem(n): return os.path.exists(D+f"tx/{n}.png")
def px(n): i=bpy.data.images.load(TXP(n),check_existing=True); return i.size[0]/i.size[1]
def opac(o,v):
    for n in o.data.materials[0].node_tree.nodes:
        if n.type=="MATH": n.inputs[1].default_value=v
def tinta(o,t):
    for n in o.data.materials[0].node_tree.nodes:
        if n.type=="MIX_RGB": n.inputs[2].default_value=(*t,1)
def tint(q,a,b): return ez((q/24-a)/max(1e-3,b-a))
def vivo(o,q,f=.22,r=.010,s=.007,fa=0): o.scale=(1,1,1+s*s_(q*f+fa)); o["rol"]=r*s_(q*f*.8+fa)
def soco(w,a=.05,f=2.6,d=9): return a*math.exp(-w*d)*s_(w*24*f) if w>0 else 0     # tremor de impacto, w em segundos
def mola(q,q0,am=.10):
    """antecipa 2 quadros (amassa), estica 2 e assenta; devolve (sx,sz)"""
    u=q-q0
    if u<-3 or u>14: return 1,1
    if u<0: a=-am*(u+3)/3
    else: a=am*1.15*math.exp(-u*.30)*math.cos(u*.95)
    return 1-a*.75,1+a
def quadro(x,y,z,H,l=40,az=0,el=0,ro=0):
    """câmera de frente para (x,y,z); H = altura visível, em metros, no plano do personagem"""
    d=H*l/36; a,e=math.radians(az),math.radians(el); return cam(V(x+d*s_(a)*c_(e),y-d*c_(a)*c_(e),z+d*s_(e)),V(x,y,z),l,ro)
def mist(a,b,k): return tuple(lerp(i,j,k) for i,j in zip(a,b))
def parede(tex,y,alt,z0=0.,x=0.,tom=(1,1,1)): b=alt*px(tex); return malha([(x-b/2,y,z0),(x+b/2,y,z0),(x+b/2,y,z0+alt),(x-b/2,y,z0+alt)],[(0,1,2,3)],[(0,0),(1,0),(1,1),(0,1)],mat(tex,1,tom))
class Poeira:
    """poeira rasteira ao vento, sempre viva; não passa na frente do rosto"""
    def __init__(s,n=5,x0=-2.6,x1=2.6,ys=(1.6,3.8),op=.34,tom=(1,.86,.74),a=.55,v=.0045,seed=2):
        r=random.Random(seed); s.op,s.x0,s.x1=op,x0,x1; s.L=[(carta("c_poeira",a*r.uniform(.7,1.3),(0,0,0),"z",bool(i%2),op,tom),r.random(),r.uniform(*ys),v*r.uniform(.7,1.4)) for i in range(n)]
    def poe(s,q):
        for o,f,y,v in s.L: t=(f+q*v)%1; o.location=(lerp(s.x0,s.x1,t),y,-.12+.10*t); opac(o,s.op*math.sin(math.pi*t)**.7)
class Folhas:
    """palhas secas levadas pelo vento, da esquerda para a direita"""
    def __init__(s,n=5,ys=(-.2,2.),zs=(.2,1.9),a=.045,tom=(1,1,1),seed=7,v=.012,tex="ca_palha"):
        r=random.Random(seed); s.L=[(carta(tex,a*r.uniform(.6,1.2),(0,0,0),"tudo",False,1,tom,.5,.5),r.random(),r.uniform(*ys),r.uniform(*zs),v*r.uniform(.7,1.5),r.uniform(.1,.3)) for _ in range(n)]
    def poe(s,q,xc=0,w=1.8):
        for i,(o,f,y,z,v,g) in enumerate(s.L): t=(f+q*v)%1; o.location=(xc+lerp(-w,w,t),y,z+.12*s_(t*9+i)-.25*t); o["rol"]=q*g+i
class Jorro:
    """punhado de grãos soltos de uma vez a partir de um ponto"""
    def __init__(s,n,tex,a,tom=(1,1,1),seed=1,vx=1.0,vz=1.6,ys=(-.05,.05)):
        r=random.Random(seed); s.L=[(carta(tex,a*r.uniform(.5,1.3),(0,0,0),"tudo",False,1,tom,.5,.5),r.uniform(-vx,vx),r.uniform(.3,1)*vz,r.uniform(*ys),r.uniform(-.4,.4)) for _ in range(n)]
    def poe(s,u,p,g=5.,larg=0.):
        for i,(o,vx,vz,y,w) in enumerate(s.L): o.hide_render=u<=0; uu=max(u,0); o.location=(p[0]+vx*uu+larg*vx,p[1]+y,max(.01,p[2]+vz*uu-.5*g*uu*uu)); o["rol"]=i+uu*24*w
def luz(x,y,z,a,op=.6): o=carta("ca_luz",a,(x,y,z),"tudo",False,op,(1,1,1),.5,.5); return o
def sol(op=.5): return luz(-1.93,4.9,3.66,3.2,op)
class Respingo:
    """anéis de gota no chão molhado"""
    def __init__(s,n=22,seed=4,x=(-1.7,1.9),y=(-1.6,2.6)):
        r=random.Random(seed); s.L=[(chata("ca_anel",.24*r.uniform(.6,1.2),(r.uniform(*x),r.uniform(*y),.02)),r.random(),r.uniform(.07,.12)) for _ in range(n)]
    def poe(s,q):
        for o,f,v in s.L: t=(f+q*v)%1; o.scale=(.15+t,.15+t*.75,1); opac(o,.9*(1-t))
TCH=(.74,.78,.92); TNO=(.58,.60,.95)
def perto(ch,y0=-.05):
    """tira os fios colados na lente"""
    for o,*_ in ch: o.hide_render=o.location.y<y0
def raio(y=4.93):
    """clarão atrás do milho"""
    o=malha([(-9,y,-1),(9,y,-1),(9,y,9),(-9,y,9)],[(0,1,2,3)],[(.45,.45),(.55,.45),(.55,.55),(.45,.55)],mat("ca_branco",0)); malha([(-9,-7,.009),(9,-7,.009),(9,y,.009),(-9,y,.009)],[(0,1,2,3)],[(.45,.45),(.55,.45),(.55,.55),(.45,.55)],o.data.materials[0]); return o
def clarao(q,qs): return max([0]+[(1 if q-a<2 else .15 if q-a==2 else .8*math.exp(-(q-a-3)*.42)) for a in qs if q>=a])
EX,EY=.55,.60; GA=2.09                                   # espantalho; altura do desenho ge_guarda (com guarda-chuva)
C9=(EX,EY,1.33,1.30)                                    # quadro final da 9 = quadro inicial da 24
GX,GY=.62,.10
# ---------- 1 gancho ----------
@pl(1,0,9)
def f():
    L=campo("dia"); po=Poeira(6); fo=Folhas(6,(.5,2.4)); p=carta("do_pe",1.75,(-.42,2.35,0)); sombra((-.32,2.3),1.0,.30,.7); m=carta("n_milhoseco",1.15,(-1.05,2.2,-.03),"z",True,1,(1,.96,.92)); L.append(m); sombra((-.95,2.17),.5,.14,.45)
    g_=Fala("ge_guarda",GA,(GX,GY,0),3,0); g_.cu=[]; sb=sombra((GX+.10,GY-.03),1.35,.42,.8); sol(.55)
    def g(k,q):
        t=q/24; venta(L,q,1.5); po.poe(q); fo.poe(q,.1); vivo(p,q,.2,.012,.006); g_.poe(q); o=g_.o
        o["rol"]=.030*s_(q*.16)-.05*math.exp(-max(0,t-1.0)*4)*c_((t-1.0)*11)*ez((t-.7)/.3); a,b=mola(q,47,.045); o.scale=(a,1,b*(1+.005*s_(q*.25)))   # balança o guarda-chuva; infla em "o gerente"
        e=ez((t-.10)/.95); u=ez((t-1.05)/2.3); P0=((-.52,-2.05,1.05),(-.36,2.3,1.40)); P1=((.50,-2.45,.92),(.56,.1,1.16)); P2=((.54,-1.80,1.44),(.56,.1,1.42))
        a_=vl(vl(P0[0],P1[0],e),P2[0],u); b_=vl(vl(P0[1],P1[1],e),P2[1],u); return cam(a_,b_,lerp(lerp(33,34,e),36,u),lerp(-.05,.025,e)*(1-u*.6))
    return g
# ---------- 2 o produtor ----------
def prod(n,l,t0,alt=1.0,z=.78,x=0,y=0): return Fala(n,alt,(x,y,z),l,t0)
@pl(2,0,1.62)
def f():
    L=campo("dia"); po=Poeira(5); fo=Folhas(5,(.3,2.)); d=prod("do_seca",2,0); sol()
    def g(k,q):
        venta(L,q,1.4); po.poe(q); fo.poe(q); d.poe(q); a,b=mola(q,25,.035); d.o.scale=(a,1,b*d.o.scale[2]); e=ez(k); z=.80+lerp(1.44,1.30,e)/2; return quadro(lerp(.06,.03,e),0,z,lerp(1.44,1.30,e),40,lerp(-9,3,e),lerp(-2,2,e),lerp(-.04,.01,e))
    return g
@pl(2,1.62,9)
def f():
    L=campo("dia"); po=Poeira(5,seed=9); fo=Folhas(4,(.4,2.),seed=3); d=prod("do_seca",2,1.62); sol(); s=carta("ca_palha",.05,(.30,-.06,1.55),"tudo",False,1,(.80,.62,.5),.5,.5)
    def g(k,q):
        venta(L,q,1.4); po.poe(q); fo.poe(q); d.poe(q); t=q/24; a,b=mola(q,41,.035); d.o.scale=(a,1,b*d.o.scale[2])
        u=max(0,t-1.0); s.location=(.27+.10*s_(u*5),-.06,1.52-.34*u); s["rol"]=.5+.8*s_(u*5+1); s.hide_render=u<=0 or s.location.z<.7     # a folha seca se solta do pé
        e=ez(t/2.6); H=lerp(1.36,1.18,e); return quadro(lerp(.09,-.03,e),0,lerp(1.47,1.49,e),H,46,lerp(13,-6,e*.8+.2*k),lerp(5,-1,e),lerp(.035,-.01,e))
    return g
# ---------- 3 "Que seca? Choveu." ----------
@pl(3,0,9)
def f():
    L=campo("dia"); po=Poeira(6,seed=5,op=.42); fo=Folhas(6,(.8,2.4),seed=11,v=.018); g_=Fala("ge_guarda",GA,(EX,EY,0),3,0)
    def g(k,q):
        venta(L,q,1.8); po.poe(q); fo.poe(q,EX); g_.poe(q); t=q/24; a,b=mola(q,24,.05); g_.o.scale=(a,1,b*g_.o.scale[2]); g_.o["rol"]+=.018*s_(q*.17)+.035*ez((t-1.0)/.2)*(1-ez((t-1.35)/.3))
        e=ez(t/.9)*.6; w=back_(min(1,max(0,(t-.98)/.28))) if t>.98 else 0; H=lerp(1.50,1.34,e)-.16*w; return quadro(EX+.02,EY,1.50+.02*w,H,44,lerp(8,1,e),lerp(-6,-3,e),lerp(.035,0,k))
    return g
# ---------- 4 "Choveu onde?" ----------
@pl(4,0,9)
def f():
    L=campo("dia"); po=Poeira(4,seed=6); fo=Folhas(4,(.5,2.),seed=13); d=prod("do_onde",4,0); lz=sol(.75)
    def g(k,q):
        venta(L,q,1.4); po.poe(q); fo.poe(q); d.poe(q); lz.scale=(1+.05*s_(q*.3),)*3; e=out(k); a,b=mola(q,12,.03); d.o.scale=(a,1,b*d.o.scale[2]); d.o["rol"]-=.03*e; H=lerp(1.30,1.24,k); return quadro(lerp(-.05,.0,e),0,lerp(1.45,1.52,e),H,36,lerp(6,1,e),lerp(-3,-9,e),lerp(.05,-.01,e))
    return g
# ---------- 5 "Foi uma chuva discreta": o guarda-chuva solta poeira ----------
@pl(5,0,9)
def f():
    L=campo("dia"); po=Poeira(6,seed=8,op=.42); fo=Folhas(5,(.9,2.4),seed=17); g_=Fala("ge_guarda",GA,(EX,EY,0),5,0); sombra((EX+.1,EY-.03),1.35,.42,.8); R=random.Random(3)
    AB=[(-.60,1.63),(-.52,1.58),(-.28,1.55),(.31,1.56),(.55,1.68),(-.40,1.56)]      # pontas do guarda-chuva (dx,z)
    GR=[(carta("ca_grao",R.uniform(.018,.045),(0,0,0),"tudo",False,1,(1,1,1),.5,.5),AB[i%5],R.uniform(0,.75),R.uniform(-.07,.07),R.uniform(-.3,.3)) for i in range(70)]
    NU=[(carta("ca_po",.10+.035*(i%3),(0,0,0),"tudo",bool(i%2),1,(.82,.66,.50),.5,.5),AB[(i*2)%5 if i%3 else (i%6)],.032*i) for i in range(20)]; mt=carta("ca_palha",.05,(0,0,0),"tudo",False,1,(.8,.6,.45),.5,.5)
    def g(k,q):
        t=q/24; venta(L,q,1.6); po.poe(q); fo.poe(q,EX); g_.poe(q); o=g_.o; w=t-.98; tr=(.030*s_(q*2.3)*max(0,1-abs(w-.16)/.24) if -.08<w<.40 else 0); a,b=mola(q,23,.05); o.scale=(a,1,b*o.scale[2]); o["rol"]+=.016*s_(q*.17)+tr
        for c,(dx,z),at,vx,rr in GR: u=w-at; c.hide_render=u<=0; u=max(0,u); c.location=(EX+dx+vx*u,EY-.05,max(.02,z-.03-.25*u-1.7*u*u)); c["rol"]=rr*q
        for i,(c,(dx,z),at) in enumerate(NU): u=(w-at)/.72; c.hide_render=u<=0 or u>=1; u=min(1,max(0,u)); s=(.35+1.0*u)*min(1,(1-u)*2.4); c.scale=(s,s,s); c.location=(EX+dx*(1+.12*u),EY-.06-.004*i,z-.03-1.0*u*u-.15*u); c["rol"]=.5*u*(1 if dx>0 else -1)
        u=max(0,t-1.05); mt.location=(EX+.42+.12*s_(u*4.2),EY-.12,2.35-.62*u); mt["rol"]=.6*s_(u*4.2+1)
        e=ez(t/2.1); H=lerp(1.62,2.32,e); return quadro(EX+.01,EY,lerp(1.52,1.18,e),H,38,lerp(-7,2,e),lerp(-2,1,e),lerp(-.03,.012,e)+tr*.2)
    return g
# ---------- 6 bônus, foto negada, sexta ----------
def agencia(x=0,alt=3.6,z0=-.62,y=1.7,tom=(1,1,1)): parede("w_agencia",y,alt,z0,x,tom)
@pl(6,0,2.36)
def f():
    agencia(.12); po=Poeira(4,-1,1,(.9,1.3),.16,(1,.95,.8),.35); a_=carta("ge_cofre",1.12,(0,0,.62)); b_=carta("ca_perde",1.12,(0,0,.62)); s=carta("ca_saco",.68,(.12,-.05,1.05),"tudo",False,1,(1,1,1),.5,.5); mo=Jorro(9,"ca_moeda",.05,(1,1,1),5,.5,1.5)
    Q=31
    def g(k,q):
        t=q/24; po.poe(q); u=max(0,(q-Q)/24); solto=q>=Q; a_.hide_render=solto; b_.hide_render=not solto; s.hide_render=not solto
        ap=.022*s_(q*.42)*(1-tint(q,1.0,1.2)); a,b=mola(q,Q,.07); a_.scale=(a*(1-ap),1,b*(1+ap)); a_["rol"]=.030*s_(q*.21); b_.scale=(a,1,b); b_["rol"]=.02*math.exp(-u*3)*s_(u*20)-.02*ez(u/.5)
        s.location=(.155+.10*u,-.06,1.21+.15*u-3.1*u*u); s["rol"]=1.0*u; st=min(.18,.5*u); s.scale=(1-st*.5,1,1+st); mo.poe(u,(.27+.45*u,-.10,1.46-.9*min(u,.1)),6.5)
        e=ez(t/1.25); w=ez((t-1.36)/.5); H=lerp(1.26,1.12,e)+.02*w; return quadro(lerp(-.04,.02,e),0,lerp(1.24,1.33,e)-.05*w,H,42,lerp(-6,2,e),0,lerp(.03,0,e)+soco(u-.30,.012))
    return g
@pl(6,2.36,3.60)
def f():
    agencia(-.15); d=carta("ca_do_foto",1.05,(0,0,.62)); m=carta("n_mesabanco",.84,(.02,-.30,.31),None); p2=Poeira(3,-1,1,(.9,1.3),.14,(1,.95,.8),.35)
    def g(k,q):
        t=q/24; p2.poe(q); e=back_(min(1,q/9)); a,b=mola(q,9,.05); d.location=(0,lerp(.10,-.04,e),lerp(.615,.64,e)); d.scale=(a,1,b); d["rol"]=lerp(-.05,0,e)+.008*s_(q*.25); w=ez((t-.35)/.85); H=lerp(1.46,1.05,w); return quadro(0,0,lerp(1.13,1.08,w),H,42,lerp(7,0,w),lerp(2,0,w),lerp(-.03,.0,w))
    return g
@pl(6,3.60,3.84)
def f():
    agencia(-.1); d=carta("ge_carimbo",1.12,(0,0,.62),ay=0.); carta("n_mesabanco",.84,(-.02,-.36,.17),None)
    def g(k,q):   # sobe um palmo e desce de uma vez: 6 quadros
        j=min(q,5); d.location=(0,[0,.03,.05,-.05,-.18,-.30][j],.62+[.01,.04,.06,.03,-.02,-.05][j]); st=[1.02,1.06,1.08,1.0,1.10,.93][j]; d.scale=(2-st,1,st); d["rol"]=[-.02,-.05,-.07,0,.05,.07][j]; return quadro(.03,0,1.20,lerp(1.26,1.14,k),36,4,lerp(4,8,k),lerp(-.03,.03,k))
    return g
def tampo(x=0,y=0,a=4.6): chata("w_mesa",a,(x,y,-.02))
@pl(6,3.84,4.52)
def f():
    tampo(); f_=chata("ca_foto",1.10,(0,0,.03),.05); sombra((.05,-.05),1.3,.92,.6); n=chata("p_negado",1.02,(.02,.02,.06),.0); PO=[chata("c_poeira",.55,(0,0,.02+.001*i),i*.8,.7,(1,.95,.85)) for i in range(8)]
    def g(k,q):
        t=q/24; z=[1.45,1.12,.97,1.02,1.0][min(q,4)]; n.scale=(z,z,1); b=soco(t+.01,.035,2.4,8); f_.location=(b,.6*b,.03); f_.rotation_euler=(0,0,.05+b*.6)
        for i,o in enumerate(PO): w=min(1,t/.5); a=i*.785+.3; o.location=((.50+.42*out(w))*c_(a),(.24+.42*out(w))*s_(a),.018+.001*i); o.scale=(.5+.8*w,)*3; opac(o,.75*(1-w))
        e=out(k); H=lerp(1.95,2.12,e); d=H*40/36; return cam(V(b*.8,-.17-.25*(1-e),d),V(b*.8,-.12,0),40,lerp(.05,-.015,e)+b*.6)
    return g
class Pagina:
    """folhinha que se solta e enrola para cima, presa pelo topo"""
    def __init__(s,tex,w,h,p,n=22):
        s.w,s.h,s.p,s.n=w,h,p,n; uv=[(i,1-j/n) for j in range(n+1) for i in(0,1)]; s.o=malha([(0,0,0)]*len(uv),[(2*j,2*j+1,2*j+3,2*j+2) for j in range(n)],uv,mat(tex)); s.poe(0,0)
    def poe(s,cur,base,dz=0,dx=0,ro=0):
        x,y,z=s.p; P=[]; a=base; yy,zz=0.,0.
        for j in range(s.n+1):
            P+=[(-s.w/2,yy,zz),(s.w/2,yy,zz)]; a=base+cur*(j/s.n)**1.3; yy-=s_(a)*s.h/s.n; zz-=c_(a)*s.h/s.n
        s.o.data.vertices.foreach_set("co",np.array(P,np.float32).ravel()); s.o.data.update(); s.o.location=(x+dx,y,z+dz); s.o.rotation_euler=(0,ro,0)
def folhinha(tex,w,x,y,ztopo): h=w/px(tex); return malha([(x-w/2,y,ztopo-h),(x+w/2,y,ztopo-h),(x+w/2,y,ztopo),(x-w/2,y,ztopo)],[(0,1,2,3)],[(0,0),(1,0),(1,1),(0,1)],mat(tex)),h
def muro(z=1.5,w=5.,tom=(1,.93,.88)):
    """parede do banco bem de perto (só a parte lisa da pintura)"""
    malha([(-w/2,.12,z-w*.7),(w/2,.12,z-w*.7),(w/2,.12,z+w*.7),(-w/2,.12,z+w*.7)],[(0,1,2,3)],[(.50,.60),(.70,.60),(.70,.79),(.50,.79)],mat("w_agencia",1,tom))
def sombrapar(x,y,z,w,h,op): return malha([(x-w/2,y,z-h/2),(x+w/2,y,z-h/2),(x+w/2,y,z+h/2),(x-w/2,y,z+h/2)],[(0,1,2,3)],[(0,0),(1,0),(1,1),(0,1)],mat("sombra",op))
@pl(6,4.52,9)
def f():
    muro(); W_=.74; sombrapar(.05,.10,1.46,1.05,1.12,.8); FX,h=folhinha("p_cal_sex",W_,0,.06,1.90); pg=Pagina("p_cal_qua",W_,h,(0,.045,1.90))
    def g(k,q):
        t=q/24; c=ez((t-.22)/.62); v=max(0,(t-.70)/.45); pg.poe(2.4*c,.02+1.0*ez((t-.45)/.45),1.5*v*v,.35*v,.5*v); pg.o.hide_render=v>1.6
        w=t-1.12; b=soco(w,.05,2.7,5); z=1+.10*(back_(min(1,max(0,w/.16))) if w>0 else 0); FX.scale=(z,1,z); FX.location.z=1.5*(1-z); FX.rotation_euler=(0,b*.9,0)
        e=ez(t/.9); p=back_(min(1,max(0,w/.22))) if w>0 else 0; H=lerp(1.80,1.62,e)-.17*p-.05*max(0,w); return quadro(b*.5,0,lerp(1.42,1.44,e)-.02*p,H,42,lerp(-10,-2,e)+2*p,lerp(-4,0,e),lerp(.04,.0,e)-.03*p+b*.4)
    return g
# ---------- 7 de noite ----------
JX,JZ=-1.942,2.61          # janela da pintura
def noite():
    L=campo("noite"); a,b=.088,.098; j=malha([(JX-a,4.97,JZ-b),(JX+a,4.97,JZ-b),(JX+a,4.97,JZ+b),(JX-a,4.97,JZ+b)],[(0,1,2,3)],[(0,0),(1,0),(1,1),(0,1)],mat("ca_vidro")); pla=lambda q,y:malha([(JX-q,y,JZ-q),(JX+q,y,JZ-q),(JX+q,y,JZ+q),(JX-q,y,JZ+q)],[(0,1,2,3)],[(0,0),(1,0),(1,1),(0,1)],mat("ca_luz",0)); l1=pla(1.35,4.95); l2=pla(.42,4.94); return L,j,l1,l2
PA=1.407; LENTE=[(.489,.632),(.489,.662),(.489,.638),(.493,.708)]; PF=["ge_ponta_0","ge_ponta_1","ge_ponta_2","ge_ponta_3"]
class Pontas:
    """ponta dos pés: quatro fases do passo, com sobe e desce, e o feixe da lanterna junto"""
    def __init__(s,y,n=5):
        s.n=n; nn=[x for x in PF if tem(x)] or ["f_ge"]; s.o=carta(nn[0],PA,(0,y,0),"z",False,1,TNO); s.im=[bpy.data.images.load(D+f"tx/{x}.png",check_existing=True) for x in nn]; s.t=s.o.data.materials[0].node_tree.nodes["img"]; s.y=y; s.sb=sombra((0,y),1.2,.34,.75); s.f=malha([(0,0,0)]*4,[(0,1,2,3)],[(0,0),(1,0),(1,1),(0,1)],mat("ca_feixe",.9)); s.f.rotation_mode="QUATERNION"; s.f["g"]="z"; s.f["rol"]=0.; CARTAS.append(s.f); s.c=chata("ca_luz",1.4,(0,0,.03),0,.6)
    def poe(s,x,q):
        j=int(q//s.n); u=(q%s.n)/s.n; s.t.image=s.im[j%len(s.im)]; a=.035*math.exp(-u*5)*(1 if j else 0); h=.03*s_(math.pi*u); s.o.location=(x,s.y,h); s.o.scale=(1+a,1,1-a); s.o["rol"]=.025*s_(q*.31); s.sb.location.x=x; s.an=-.06+.10*s_(q*.13); s.j=j%4; s.f.location=s.o.location; s.f["rol"]=s.o["rol"]; s.facho(); s.c.location.x=x+PA*px(PF[0])*.49+1.35; s.c.scale=(1,.35,1)
    def facho(s):
        """origem do facho no centro da lente do desenho em uso, no mesmo plano e na mesma escala dele"""
        fx,fz=LENTE[s.j]; lx,lz=(fx-.045)*PA*px(PF[0])*s.o.scale[0],fz*PA*s.o.scale[2]; P=[]
        for u,v in((0,-.45),(2.3,-.45),(2.3,.45),(0,.45)): P+=[lx+u*c_(s.an)+v*s_(s.an),-.02,lz-u*s_(s.an)+v*c_(s.an)]
        s.f.data.vertices.foreach_set("co",np.array(P,np.float32)); s.f.data.update()
    def some(s,v):
        for o in(s.o,s.f,s.c): o.hide_render=v
@pl(7,0,1.58)
def f():
    L,j,l1,l2=noite(); po=Poeira(5,tom=(.55,.52,.95),op=.35); p=Pontas(.35); fr=[carta("n_milhoseco",1.0,(x,-.55,-.35),"z",bool(i%2),1,(.20,.18,.42)) for i,x in enumerate((-2.1,.95))]
    def g(k,q):
        venta(L,q,1.2); venta(fr,q,1.6); po.poe(q); x=lerp(-1.75,-.42,k*.94+.06*ez(k)); p.poe(x,q+2); e=ez(k); cx=lerp(-1.25,-.25,k); return cam(V(cx-.15,-3.0+.35*e,lerp(1.05,1.15,e)),V(cx,.35,lerp(1.10,1.02,e)),36,lerp(-.035,.015,e))
    return g
QL,QG,QC=18,21,25    # luz acende, ele congela, o chapéu cai (quadros do plano)
CZ=1.75*1385/1399
@pl(7,1.58,9)
def f():
    L,j,l1,l2=noite(); po=Poeira(4,tom=(.55,.52,.95),op=.35); cz=carta("ca_cruz",1.746,(EX,EY-.01,0),"z",False,1,TNO); sombra((EX+.05,EY),1.0,.3,.7); ch=carta("ca_chapeu",.40,(EX,EY-.05,1.56),"tudo",False,1,TNO,.5,.5); p=Pontas(EY-.06); c=carta("ca_congela",1.746,(EX,EY-.01,0),"z",False,1,TNO); la=carta("ca_lanterna",.25,(0,0,0),"tudo",False,1,TNO,.5,.5); lsb=sombra((EX+.47,EY-.12),.30,.09,.6); es=carta("f_es",1.75,(EX,EY-.01,0),"z",False,1,TNO); pa=Jorro(16,"ca_palha",.035,TNO,8,.9,1.2)
    def g(k,q):
        venta(L,q); po.poe(q); t=q/24; on=q>=QL; fl=0 if not on else [1,.35,1][min(2,q-QL)]; j.hide_render=on and fl>.5; opac(l1,.60*fl); opac(l2,.75*fl); lum=ez((q-QL)/4) if on else 0; T=mist(TNO,(.92,.80,.86),lum)
        gel=q>=QG; dis=q>=QC+4; p.some(gel); p.sb.hide_render=gel; c.hide_render=not gel or dis; es.hide_render=not dis; cz.hide_render=gel; ch.hide_render=dis
        x=lerp(-.55,EX-.02,min(1,q/QL)); p.poe(x,min(q,QL)+2)
        if q>=QL-1: p.o.scale=(1.06,1,.92); p.facho()             # leva o susto: encolhe antes de abrir os braços
        a,b=mola(q,QG,.13) if gel else (1,1); u=(q-QG)/24; tr=.010*s_(q*2.4)*(gel and not dis)*math.exp(-u*1.5); c.scale=(a,1,b); c["rol"]=tr; alt=1.62+.42*s_(math.pi*min(1,max(0,(q-QG)/(QC+4-QG)))) if gel else 1.70
        ch.location=(EX,EY-.05,alt); ch["rol"]=.10+(.5*s_(u*9) if gel else .02*s_(q*.2)); a,b=mola(q,QC+4,.08) if dis else (1,1); es.scale=(a,1,b); es["rol"]=.006*s_(q*.3)
        pa.poe((q-QC-4)/24,(EX,EY-.10,1.63),4.)
        ul=max(0,(q-QG)/24); la.hide_render=not gel; lsb.hide_render=not gel; tc=.44; z0,vz=.90,.75; zq=lambda t:z0+vz*t-.5*9*t*t
        if ul<tc: lz=max(.06,zq(ul)); lr=-1.28+5.0*ul
        else: w_=ul-tc; lz=.06+max(0,.9*w_-4.5*w_*w_); lr=lerp(-1.28+5.0*tc,1.98,ez(w_/.2))
        la.location=(EX+.40+.22*min(ul,tc+.12),EY-.12,lz); la["rol"]=lr; lsb.location.x=la.location.x; opac(lsb,.6*(1-min(1,lz/1.0)))
        for o in(c,es,ch,cz,la): tinta(o,T)
        e=ez(t/.75); w=ez((q-QG-1)/7) if q>=QG+1 else 0; A,B=vl((-.20,-3.5,1.25),(-.08,-3.4,1.25),e),vl((-.16,.6,1.36),(-.04,.6,1.34),e); A=vl(A,(.42,-1.70,1.36),w); B=vl(B,(EX-.02,EY,1.28),w); return cam(A,B,lerp(34.5,37,w),lerp(.012,-.02,w)+tr*.3)
    return g
# ---------- 8 de manhã ----------
PX8,PY8=-.62,.50
@pl(8,0,.80)
def f():
    L=campo("dia"); po=Poeira(5); fo=Folhas(3,(1,2.4)); es=carta("f_es",1.75,(EX,EY,0)); sombra((EX+.05,EY-.05),1.2,.4,.75); d=Fala("do_ue",1.75,(PX8,PY8,0),8,0); sombra((PX8+.08,PY8-.04),.95,.34,.75); sol(.7)
    def g(k,q):
        venta(L,q); po.poe(q); fo.poe(q); d.poe(q); a,b=mola(q,4,.035); d.o.scale=(a,1,b*d.o.scale[2]); es["rol"]=.006*s_(q*.4); e=ez(k); return cam(vl((.05,-3.75,1.10),(-.03,-3.35,1.22),e),vl((.0,.5,1.18),(-.02,.5,1.20),e),36,lerp(-.03,0,e))
    return g
@pl(8,.80,9)
def f():
    L=campo("dia"); po=Poeira(5,seed=4); fo=Folhas(3,(1.4,2.6),seed=8); es=carta("f_es",1.75,(EX,EY,0)); d=Fala("do_ue",1.75,(-.42,-.10,0),8,.80); sombra((EX+.05,EY-.05),1.2,.4,.75); sol(.6)
    def g(k,q):
        venta(L,q); po.poe(q); fo.poe(q); d.poe(q); t=q/24; e=ez(t/1.35); a,b=mola(q,10,.02); d.o.scale=(a,1,b*d.o.scale[2]); d.o["rol"]+=.03*ez((t-.35)/.3); es.scale=(1,1,1+.004*s_(q*.3)); es["rol"]=.02*(ez((t-.55)/.12)-ez((t-.95)/.25)); return cam(vl((-.10,-2.95,1.30),(.02,-2.72,1.38),e),vl((.0,.2,1.34),(.04,.2,1.37),e),lerp(37,38,e),lerp(.025,-.005,e))
    return g
# ---------- 9 "Tem, sim." ----------
@pl(9,0,9)
def f():
    L=campo("dia"); po=Poeira(5,seed=4); fo=Folhas(3,(1.4,2.6),seed=8); es=Fala("f_es",1.75,(EX,EY,0),9,0); sw=carta("ca_gota",.055,(0,0,0),"tudo",False,1,(1,1,1),.5,.5); pa=Jorro(7,"ca_palha",.03,(1,1,1),3,.35,.35)
    def g(k,q):
        venta(L,q); po.poe(q); fo.poe(q,EX); es.poe(q); t=q/24; a,b=mola(q,4,.03); es.o.scale=(a,1,b*es.o.scale[2]); u=max(0,t-.62); sw.hide_render=u<=0; sw.location=(EX-.155-.02*u,EY-.05,1.485-.28*u*(.3+u)); pa.poe(t-.18,(EX,EY-.06,1.24),2.2)
        e=ez(k*1.12); X,Y,Z,H=C9; return quadro(X-.03*(1-e),Y,Z+.03*(1-e),H+.14*(1-e),42,lerp(-5,0,e),0,lerp(-.02,0,e))
    return g
# ---------- 22 novo prazo antes de sexta ----------
@pl(22,0,1.18)
def f():
    tampo(0,.4,5.6); p=chata("ca_pedido",.86,(-.04,-.16,.03),.03); sombra((.0,-.22),1.05,1.32,.6); n=chata("p_novo",.72,(.03,-.20,.07),0); ns=sombra((.05,-.24),.8,.5,.0); PO=[chata("c_poeira",.5,(0,0,.05+.001*i),i*.8,.7,(1,.95,.85)) for i in range(8)]
    def g(k,q):
        q0=20; u=(q-q0)/24; t=q/24; n.hide_render=q<q0-3; z=1.0 if q>q0+3 else {-3:2.4,-2:1.9,-1:1.4,0:.94,1:.98,2:1.03,3:1.01}.get(q-q0,1); n.scale=(z,z,1); opac(n,1 if q>=q0-1 else .75); b=soco(u+.01,.030,2.4,8) if u>=0 else 0; p.location=(-.04+b,-.16+b*.6,.03); p.rotation_euler=(0,0,.03+b*.5+(1-out(t/.35))*.25); opac(ns,.6*ez((q-q0+8)/8)*(q<q0))
        for i,o in enumerate(PO): w=min(1,max(0,u/.5)); a=i*.785+.3; o.hide_render=u<0; o.location=(.03+(.34+.36*out(w))*c_(a),-.2+(.20+.36*out(w))*s_(a),.018+.001*i); o.scale=(.5+.8*w,)*3; opac(o,.75*(1-w))
        e=ez(t/1.1); H=lerp(1.72,1.56,e); d=H*42/36; return cam(V(b*.6,-.38-.10*(1-e),d),V(b*.6,-.22,0),42,lerp(-.04,.01,ez(k))+b*.5)
    return g
@pl(22,1.18,9)
def f():
    tampo(0,.1,4.6); c=chata("p_cal_qui",.84,(0,0,.035),0); sb=sombra((.05,-.06),1.04,1.10,.6); PO=[chata("c_poeira",.5,(0,0,.02+.001*i),i*.8,.5,(1,.95,.85)) for i in range(8)]
    def g(k,q):   # a folhinha pousa na mesa e assenta
        t=q/24; e=out(t/.26); m=1+.30*(1-e)-.03*math.exp(-max(0,t-.2)*8)*s_(max(0,t-.2)*30); c.scale=(m,m,1); c.location=(.25*(1-e),.10*(1-e),.035); c.rotation_euler=(0,0,lerp(-.35,-.04,back_(min(1,t/.34)))); sb.location=(.05+.32*(1-e),-.06+.02*(1-e),.012); opac(sb,lerp(.25,.6,e))
        for i,o in enumerate(PO): w=min(1,max(0,(t-.2)/.5)); a=i*.785+.3; o.hide_render=t<.2; o.location=((.38+.30*out(w))*c_(a),(.40+.30*out(w))*s_(a),.018+.001*i); o.scale=(.5+.8*w,)*3; opac(o,.7*(1-w))
        H=lerp(1.86,1.66,ez(k)); d=H*42/36; return cam(V(0,-.36,d),V(0,-.20,0),42,lerp(-.03,.02,ez(k)))
    return g
# ---------- 24 chove de verdade ----------
@pl(24,0,1.02)
def f():
    L=campo("chuva"); r=raio(); ch=chuva(150,5); rs=Respingo(); es=Fala("es_chuva",1.75,(EX,EY,0),24,0,tom=TCH); g1=[carta("ca_gota",.05,(0,0,0),"tudo",False,1,(1,1,1),.5,.5) for _ in range(7)]
    def g(k,q):
        venta(L,q,2.2); cai(ch,q); perto(ch); rs.poe(q); es.poe(q); c=clarao(q,(1,)); opac(r,.26*c); tinta(es.o,mist(TCH,(1.25,1.25,1.35),c)); a,b=mola(q,3,.05); es.o.scale=(a,1,b*es.o.scale[2]); es.o["rol"]+=.012*s_(q*1.9)
        for i,o in enumerate(g1): t=(q*.07+i*.37)%1; o.location=(EX+(-.26+.087*i),EY-.06,1.60-.02*abs(i-3)-.9*t*t); opac(o,1-t)
        e=ez(k); X,Y,Z,H=C9; return quadro(X,Y,Z+.05*e,H-.10*e+soco(q/24-.05,.03),42,0,0,.02*e)
    return g
@pl(24,1.02,9)
def f():
    L=campo("chuva"); r=raio(); ch=chuva(170,9); rs=Respingo(26); es=Fala("es_chuva",1.75,(EX,EY,0),24,1.02,tom=TCH); sombra((EX+.05,EY-.05),1.2,.4,.7)
    def g(k,q):
        venta(L,q,2.4); cai(ch,q); perto(ch); rs.poe(q); es.poe(q); t=q/24; c=clarao(q,(17,)); opac(r,.26*c); tinta(es.o,mist(TCH,(1.25,1.25,1.35),c)); a,b=mola(q,6,.045); es.o.scale=(a,1,b*es.o.scale[2]); es.o["rol"]+=.035*s_(q*.75)*math.exp(-t*.8); e=out(k); H=lerp(1.62,2.45,e); return cam(V(lerp(.40,.20,e),EY-H*36/36,lerp(1.05,.95,e)),V(lerp(EX,EX-.06,e),EY,lerp(1.32,1.16,e)),36,lerp(-.05,.01,e))
    return g
# ---------- 25 "É uma chuva discreta." ----------
DA=2.18
class Seco:
    """chuva que não cai debaixo do guarda-chuva: some dentro do círculo e respinga na lona"""
    def __init__(s,n=150,seed=6): s.L=chuva(n,seed)
    def poe(s,q,x,y,topo,r=.62):
        cai(s.L,q)
        for o,*_ in s.L: p=o.location; o.hide_render=(p.y<y+.25 and abs(p.x-x)<r and p.z<topo+.05)
def lona(n=9): return [carta("ca_gota",.035,(0,0,0),"tudo",False,1,(.95,.97,1.1),.5,.5) for _ in range(n)]
def bateu(G,q,x,y,topo,r=.55):
    for i,o in enumerate(G): t=(q*.11+i*.31)%1; s=-1 if i%2 else 1; dx=s*r*((i*.37)%1); o.location=(x+dx+s*.16*t,y-.05,topo-.42*(dx/r)**2*.9+.16*t-.32*t*t); opac(o,1-t); o["rol"]=-s*(.6+1.6*t)
@pl(25,0,1.12)
def f():
    L=campo("chuva"); r=raio(); d=Fala("do_gchuva",DA,(0,-.3,0),25,0,tom=(.90,.90,.98)); ch=Seco(); G=lona(); rs=Respingo(20)
    def g(k,q):
        venta(L,q,2.2); rs.poe(q); x=lerp(-1.75,-.75,k); j=abs(s_(q*.30)); d.poe(q); d.o.location=(x,-.3,.030*j); d.o["rol"]+=.018*s_(q*.30); ch.poe(q,x,-.3,DA); bateu(G,q,x,-.3,DA*.985); cx=x+lerp(.10,.04,k); return quadro(cx,-.3,lerp(1.60,1.58,ez(k)),lerp(1.42,1.32,ez(k)),40,lerp(5,-3,ez(k)),0,lerp(.02,0,k))
    return g
@pl(25,1.12,9)
def f():
    L=campo("chuva"); r=raio(); es=carta("es_chuva",1.75,(EX,EY,0),"z",False,1,TCH); sombra((EX+.05,EY-.05),1.2,.4,.7); d=Fala("do_gchuva",DA,(0,-1.35,0),25,1.12,tom=(.92,.92,1.0)); ch=Seco(170,8); G=lona(); rs=Respingo(28); go=[carta("ca_gota",.05,(0,0,0),"tudo",False,1,(1,1,1),.5,.5) for _ in range(7)]
    def g(k,q):
        venta(L,q,2.4); rs.poe(q); t=q/24; w=1-(1-min(1,t/1.5))**1.8; x=lerp(-.52,-.27,w); j=abs(s_(q*.30))*(1-w); d.poe(q); d.o.location=(x,-1.35,.03*j); d.o["rol"]+=.018*s_(q*.30)*(1-w*.7); ch.poe(q,x,-1.35,DA); bateu(G,q,x,-1.35,DA*.985); c=clarao(q,(33,)); opac(r,.26*c); tinta(es,mist(TCH,(1.25,1.25,1.35),c)); es["rol"]=.020*s_(q*.9)*(1+c); es.scale=(1,1,1+.01*s_(q*.5)-.04*c)
        for i,o in enumerate(go): u=(q*.07+i*.37)%1; o.location=(EX+(-.26+.087*i),EY-.06,1.60-.02*abs(i-3)-.9*u*u); opac(o,1-u)
        e=ez(t/1.6); return cam(vl((-.13,-3.12,1.42),(.10,-3.28,1.42),e),vl((-.15,0,1.42),(.11,0,1.40),e),lerp(35.5,35,e)-.5*k,lerp(.02,0,e))
    return g
principal()
