exec(open("base.py").read())
s_=math.sin; c_=math.cos; TT=json.load(open("falas_t.json")); LIP={}
QUENTE=(1,.95,.92)
def back_(x): c=1.7; return 1+(c+1)*(x-1)**3+c*(x-1)**2
def chata(tex,w,pos,rot=0,op=1.,tom=(1,1,1)):
    i=bpy.data.images.load(D+f"tx/{tex}.png",check_existing=True); h=w*i.size[1]/i.size[0]; o=malha([(-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0)],[(0,1,2,3)],[(0,0),(1,0),(1,1),(0,1)],mat(tex,op,tom)); o.location=pos; o.rotation_euler=(0,0,rot); return o
class Onda:
    """terra que muda de cor a partir do pé: disco que cresce, com a textura presa ao chão"""
    def __init__(s,x=0,y=0,z=.006,lad=5.,op=1.):
        s.x,s.y,s.l=x,y,lad; N=64; s.N=N; v=[(0,0,z)]+[(0,0,z)]*(N*3); f=[(0,1+i,1+(i+1)%N) for i in range(N)]
        for k in range(2): f+=[(1+k*N+i,1+(k+1)*N+i,1+(k+1)*N+(i+1)%N,1+k*N+(i+1)%N) for i in range(N)]
        s.f=f; s.o=malha(v,f,[(0,0)]*len(v),mat("w_chao2",op,(1,1,1),True,True),[1.]*(1+2*N)+[0.]*N); s.z=z
    def poe(s,r):
        V_=[(s.x,s.y,s.z)]
        for g in(.6,.93,1.0):
            for i in range(s.N): a=2*math.pi*i/s.N; q=max(.001,r)*g*(1+.05*s_(a*5+1)+.03*s_(a*11)); V_.append((s.x+q*c_(a),s.y+q*s_(a),s.z))
        m=s.o.data; m.vertices.foreach_set("co",np.array(V_,np.float32).ravel()); m.uv_layers[0].data.foreach_set("uv",np.array([(V_[i][0]/s.l,V_[i][1]/s.l) for p in s.f for i in p],np.float32).ravel()); m.update()
class Fala:
    """personagem que fala: troca o desenho da boca pela forma que o Rhubarb leu no áudio"""
    def __init__(s,n,alt,pos,linha,t0,**k):
        s.n,s.l,s.t0=n,linha,t0; s.o=carta("b/"+n+"_X",alt,pos,**k); s.im=s.o.data.materials[0].node_tree.nodes["img"]; s.cu=json.load(open(f"lip/{linha}.json"))["mouthCues"]; s.pis=os.path.exists(f"tx/b/{n}_Xp.png")
    def poe(s,q):
        t=s.t0+q/24; f="X"
        for c in s.cu:
            if c["start"]<=t+.035: f=c["value"]
        p="p" if s.pis and (t+s.l*.7)%2.3<.125 else ""; s.im.image=bpy.data.images.load(D+f"tx/b/{s.n}_{f}{p}.png",check_existing=True); a={"D":1,"C":.7,"E":.7,"H":.7,"B":.3}.get(f,0); s.o.scale=(1,1,1+.0045*a+.003*s_(q*.25)); s.o["rol"]=.012*s_(q*.21+s.l)
def tufos(L,suf="",tom=QUENTE):
    for i,(x,y,a,e) in enumerate(L): carta(("w_flor" if i%2==0 or suf=="_dd" else "c_tufo")+suf,a*(1.0 if i%2==0 else .9),(x,y,-.05),"z",bool(e),1,tom)
def cerca(y,x0,x1,suf="",alt=1.05,tom=(1,1,1)):
    w=alt*1024/470; x=x0
    while x<x1: carta("n_cerca"+suf,alt,(x+w/2,y,-.03),None,False,1,tom); x+=w*.985
FAZ=[[("w_casa",4.0,-3.4,7.4),("w_curral",2.7,3.6,6.4),("w_varal",2.0,.9,10),("w_silo",5.4,9.5,12.5),("w_manga",5.6,-11,11),("w_poco",2.1,-7.6,5)],
[("w_paiol",5.0,3.9,8.0),("w_manga",5.8,-4.4,8.6),("w_poco",2.1,.4,9.6),("w_curral",2.6,-10,7.4),("w_banana",3.2,8.8,6.5),("w_casa",3.8,12.5,13)],
[("w_silo",5.0,-3.9,8.2),("w_banana",3.2,3.5,6.0),("w_casa",4.0,8.8,10.5),("w_varal",2.0,.6,10.4),("w_curral",2.7,-10.5,7),("w_manga",5.4,5.0,15)],
[("w_curral",2.7,-3.2,6.3),("w_casa",4.2,4.2,8.6),("w_banana",3.0,-7.2,5.2),("w_poco",2.0,.4,8.6),("w_paiol",5.0,-10,12),("w_manga",5.6,11,9)]]
def fundao(v=0,lado=1,milho=13.5,perto=True):
    for i,(t,a,x,y) in enumerate(FAZ[int(v)%4]): carta(t+("_d" if y>7 else ""),a,(x*lado,y,-.06),"z",lado<0,1,(1,.985,.99)); sombra((x*lado+.3,y-.1),a*1.3,a*.22,.5)
    if milho:
        for k in range(-5,6): carta("w_milho_d",2.5,(k*3.7,milho,-.1),"z",bool(k%2)) if abs(k)!=0 or int(v)%2 else None
    carta("w_vila_d",4.6,(-1.5*lado,24,-.1),"z")
    if perto:
        for x,y,a in((-2.5,3.0,.75),(2.7,3.6,.8),(-4.6,4.2,.9),(5.2,4.4,.9)): carta("w_flor",a,(x*lado,y,-.05),"z",x>0)
def anel():
    for i,(t,a,g,r) in enumerate([("w_casa",4.0,0,8.5),("w_curral",2.6,48,7),("w_paiol",4.8,95,9),("w_banana",3.0,138,6.5),("w_silo",5.0,182,9.5),("w_manga",5.4,228,8.5),("w_poco",2.0,268,6.5),("w_varal",2.0,315,7)]): g=math.radians(g); carta(t+"_d",a,(r*s_(g),r*c_(g),-.06))
def metade(y0,y1): malha([(-40,y0,.004),(40,y0,.004),(40,y1,.004),(-40,y1,.004)],[(0,1,2,3)],[(-40/5,y0/5),(40/5,y0/5),(40/5,y1/5),(-40/5,y1/5)],mat("w_chao2",1,(1,1,1),True))
def bust(k,top,H0,H1,az0=0,az1=0,tx0=0,tx1=0,ro=.04,l=45,low=0):
    e=ez(k)*.8+k*.2; H=lerp(H0,H1,e); d=H*l/36; zc=top+.10*H-.5*H; a=math.radians(lerp(az0,az1,e)); x=lerp(tx0,tx1,e); return cam(V(x+d*s_(a),-d*c_(a),zc+low*(1-e)),V(x,0,zc),l,lerp(ro,0,e))
MATO=[(-3.4,3.1,.8,0),(-2.1,4.6,.7,1),(2.6,3.4,.8,1),(3.9,5.2,.8,0),(1.5,5.8,.7,0),(-4.6,6.2,.9,1),(-.8,7.4,.8,0),(5.4,7.6,.9,1)]
P={}
def pl(l,t0,t1):
    def d(f): P.setdefault(l,[]).append((t0,t1,f)); return f
    return d
R=lambda *a:(*a,V(0,0,0),8.)   # pos, alvo, lente (foco não usado)
def cam(p,t,l,ro=0): return p,t,l,V(0,0,0),8.,ro
# ---------- 1 premissa
@pl(1,0,1.18)
def f():
    PANO[0]='w_pano2'; mundo(gira=.2); fundao(1,1); d=carta("do_bx",3.0,(0,.6,-.1),"tudo"); tufos([(-1.5,.3,.55,0),(1.6,.2,.6,1)]); tufos([(-.95,-1.0,.34,0),(.98,-.95,.36,1)],"_d")
    def g(k,q): d["rol"]=.010*s_(q*.4); w=ez((k-.48)/.52)**1.4; p0=vl((.9,-2.3,.16),(.02,-1.7,.14),ez(k/.6)); a0=vl((0,.5,1.0),(0,.4,1.25),ez(k/.6)); return cam(p0.lerp(V(.30,.10,.26),w),a0.lerp(V(.44,.6,.34),w),lerp(25,27,k),lerp(.14,-.02,k))
    return g
@pl(1,1.18,9)
def f():
    PANO[0]='w_pano1'; mundo(gira=.2); fundao(2,1); o=Onda(0,0); dn=carta("do_fr",1.80,(0,0,-.01)); sombra((0,.0),1.1,.8); tufos(MATO)
    def g(k,q): e=out(k); o.poe(lerp(.2,17,e*e)); return cam(vl((.25,-2.3,.30),(-.55,-3.6,1.95),e),vl((0,0,1.0),(0,.2,1.0),e),lerp(30,34,e),lerp(-.05,.02,e))
    return g
# ---------- 2 cena zero
@pl(2,0,1.42)
def f():
    PANO[0]='w_pano2'; mundo(gira=1.0); fundao(3,-1); b=carta("n_bez",.95,(0,0,0)); sb=sombra((0,0),1.1,.5); cerca(1.5,-9,9); tufos([(x,2.6+.6*(i%3),.7,i%2) for i,x in enumerate(range(-7,8,2))])
    def g(k,q): x=lerp(-2.4,2.6,k); h=abs(s_(q*.62))*.20; b.location=(x,0,h); b["rol"]=0; sb.location.x=x; return cam(V(x*.86+.2,-3.4,.75),V(x*.92+.1,0,.62),lerp(40,46,k),.05*s_(q*.62))
    return g
@pl(2,1.42,3.62)
def f():
    PANO[0]='w_pano1'; mundo(gira=1.0); fundao(0,1); cerca(0,-7,7,"",1.12); p=carta("n_pula",1.35,(0,-.1,0)); sb=sombra((0,-.1),1.2,.6); tufos(MATO); bz=carta("n_bez",.7,(3.2,3.6,0))
    def g(k,q): e=k; x=lerp(-2.0,1.7,e); z=max(0,1.02*(1-((e-.52)/.42)**2)); p.location=(x,-.12+.3*e,z*.95+.02); p["rol"]=lerp(-.25,.2,e); sb.location.x=x; bz.location=(lerp(2.0,5.2,e),3.6,abs(s_(q*.6))*.15); return cam(V(lerp(-1.6,1.1,ez(e)),-3.5,lerp(.42,.85,e)),V(lerp(-.9,1.12,ez(e))+.75*max(0,e-.68)/.32,0,lerp(.85,1.1,s_(e*3.14))),lerp(33,38,e),lerp(-.10,.09,e))
    return g
@pl(2,3.62,4.84)
def f():
    PANO[0]='w_pano2'; mundo(gira=1.0); fundao(1,1); o=Onda(.10,0); p=carta("n_perna",1.75,(0,0,.3)); sb=sombra((0,0),.7,.35); tufos([(-1.3,1.1,.45,0),(1.25,1.4,.5,1),(.3,2.6,.7,0),(-2.3,3,.8,1)]); cerca(4.5,-7,7,"_d")
    def g(k,q): e=min(1,k/.62); e=e*e; p.location=(lerp(-.35,.05,e),0,lerp(.55,-.03,e)); p["rol"]=lerp(-.35,0,e); w=max(0,(k-.62)/.38); o.poe(9*w*w+.001); tr=.035*math.exp(-w*7)*s_(q*2.6) if w>0 else 0; return cam(vl((.55,-1.85,.16),(.05,-1.55,.24),ez(k))+V(tr,0,tr),vl((-.1,0,.55),(.05,0,.26),ez(k)),lerp(30,34,k),lerp(.08,0,k)+tr)
    return g
@pl(2,4.84,9)
def f():
    chata("b_estr",26,(0,0,-.05),0,1,(.42,.28,.26)); chata("w_mesa",8.2,(.57,0,-.02)); a=chata("esc_a",2.0,(0,0,.02),.04); b=chata("esc_b",2.0,(0,0,.03),.04); ct=[chata("c_papel",1.5,(-1.7,1.6,0),.5,1,(.8,.76,.84)),chata("c_papel",1.4,(1.8,-1.5,0),-.6,1,(.8,.76,.84))]
    def g(k,q):
        w=min(1,max(0,(k-.28)/.22)); b.hide_render=w<.5; a.hide_render=w>=.5; e=abs(c_(w*math.pi)); 
        for x in(a,b): x.scale=(1,max(.03,e),1); x.location.z=.05+.5*(1-e)
        return cam(vl((.55,-1.9,4.0),(0,-.15,2.75),ez(k)),vl((.1,-.1,0),(0,.28,0),ez(k)),lerp(35,40,k),lerp(-.22,.02,ez(k)))
    return g
# ---------- 3 várzea e morro
@pl(3,0,1.12)
def f():
    PANO[0]='w_pano1'; mundo(gira=2.0); fundao(2,-1); o=Onda(0,0); d=carta("do_anda",1.80,(0,0,0)); d2=carta("do_pe",1.80,(0,0,0)); sb=sombra((0,0),1.0,.5); tufos([(x*1.6,1.6+1.2*(abs(x)%3),.75,x%2) for x in range(-6,8)])
    def g(k,q): x=lerp(-1.6,1.5,k); d.location=(x,0,abs(s_(q*.42))*.05); d["rol"]=.02*s_(q*.42); d2.location=d.location; w=(q//5)%2; d.hide_render=bool(w); d2.hide_render=not w; sb.location.x=x; o.x=x; o.poe(lerp(.8,7,k*k)); return cam(V(x*.55-.5,-3.7,1.0),V(x*.8,0,.95),lerp(36,40,k),0)
    return g
@pl(3,1.12,9)
def f():
    PANO[0]='w_pano1'; mundo(gira=-.75,H0=.6,chao=None); o=Onda(0,6,-2.6,5.)
    for i,(t,a,x,y) in enumerate([("w_casa",3.4,-4.2,13),("w_silo",4.2,5.5,15),("w_curral",2.2,1.4,11),("w_manga",4.4,-9.5,16),("w_paiol",4,11,18),("w_vila",4,0,27)]): carta(t+"_d",a,(x,y,-2.7),"z")
    malha([(-60,2,-2.68),(60,2,-2.68),(60,41,-2.68),(-60,41,-2.68)],[(0,1,2,3)],[(0,0),(24,0),(24,8),(0,8)],mat("w_chao",1,(1,1,1),True)); v=[];uv=[];n=28
    for i in range(n): x=-6+12*i/(n-1); v+=[(x,.05,-3.4),(x,.05,.03-.05*x*x)]; uv+=[(x/5,0),(x/5,.7)]
    malha(v,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n-1)],uv,mat("w_chao2",1,(1,1,1),True)); d=carta("do_co",1.8,(0,0,-.02)); carta("w_flor",.7,(-1.35,-.02,-.12)); carta("w_flor",.55,(1.45,-.02,-.14),"z",True)
    def g(k,q): e=ez(k)*.7+k*.3; o.poe(lerp(1,22,e)); return cam(vl((.9,-2.7,.35),(-.35,-4.2,2.25),e),vl((.05,0,1.25),(0,1,.95),e),lerp(34,33,e),lerp(.12,-.03,e))
    return g
# ---------- 4 bota nova
@pl(4,0,9)
def f():
    chata("b_estr",24,(0,0,-.05),1.57,1,(.42,.28,.26)); chata("w_mesa",8.2,(.57,0,-.02)); b=chata("n_caixa",1.9,(0,0,.02)); fo=[chata("c_papel",.9,(-1.35,1.1,.0),.4,1,(.85,.8,.86)),chata("c_papel",.9,(1.45,-1.2,0),-.5,1,(.85,.8,.86))]; so=sombra((.18,-.16),2.6,3.1,.6)
    def g(k,q): e=out(k*1.25); j=back_(min(1,(q+3)/11)); b.scale=(j,j,1); return cam(vl((1.5,-1.9,4.3),(0,-.25,2.95),e),vl((.2,0,0),(0,.02,0),e),lerp(32,38,k),lerp(.75,-.04,e))
    return g
# ---------- 5 vizinho
@pl(5,0,1.2)
def f():
    PANO[0]='w_pano2'; mundo(gira=1.4); fundao(3,1); v=carta("n_vcorre",1.9,(0,0,0)); fb=Fala("n_vcorre",1.9,(0,0,0),5,0); v.hide_render=True; sb=sombra((0,0),1.0,.5); cerca(4.6,-8,8,"_d"); tufos([(-2.2,1.2,.8,0),(2.3,.4,.8,1),(-1.9,-1.6,.8,1),(1.9,-2.2,.75,0)])
    def g(k,q): y=lerp(3.4,.2,k); h=abs(s_(q*.55))*.12; fb.poe(q); fb.o.location=(.12*s_(q*.55)+.15,y,h); sb.location=(.15,y,.012); return cam(V(lerp(-.1,.1,k),-6.7,1.42),V(.05,0,lerp(1.05,1.12,k)),lerp(46,54,k),.035*s_(q*.55))
    return g
@pl(5,1.2,9)
def f():
    PANO[0]='w_pano1'; mundo(gira=1.4); fundao(0,1); fb=Fala("n_vcorre",1.9,(0,0,0),5,1.2); cerca(3.2,-8,8,"_dd")
    def g(k,q): fb.poe(q); e=ez(k); fb.o.location=(.10,0,.03*abs(s_(q*.4))); return cam(vl((.62,-2.75,1.18),(.30,-2.25,1.50),e),vl((.05,0,1.38),(.06,0,1.50),e),lerp(46,53,e),lerp(.05,-.03,e))
    return g
# ---------- 6 município e estado
@pl(6,0,1.75)
def f():
    W_=42.; chata("w_topo",W_,(0,0,0)); H_=W_*1024/1536; x,y=5.4,-2.2; N=120; me=malha([(0,0,.02)]*(1+2*N),[(0,1+i,1+(i+1)%N) for i in range(N)]+[(1+i,1+N+i,1+N+(i+1)%N,1+(i+1)%N) for i in range(N)],[(0,0)]*(1+2*N),mat("w_topo_v",1,(1,1,1),False,True),[1.]*(1+N)+[0.]*N); f_=[(0,1+i,1+(i+1)%N) for i in range(N)]+[(1+i,1+N+i,1+N+(i+1)%N,1+(i+1)%N) for i in range(N)]; d=chata("do_tp",1.5,(x,y,.06),0); so=sombra((x+.25,y-.2),1.9,1.2,.5,.5)
    def g(k,q):
        e=ez(k)*.7+k*.3; r=lerp(1.0,22,e**1.7); yd=y+lerp(-.8,.8,k); d.location.y=yd; so.location.y=yd-.2; vs=[(x,yd,.02)]
        for u in (.9,1.0):
            for i in range(N): a=2*math.pi*i/N; z=r*u*(1+.05*s_(a*7)+.03*s_(a*13+2)); vs.append((min(W_/2,max(-W_/2,x+z*c_(a))),min(H_/2,max(-H_/2,yd+z*s_(a))),.02))
        m=me.data; m.vertices.foreach_set("co",np.array(vs,np.float32).ravel()); m.uv_layers[0].data.foreach_set("uv",np.array([(vs[i][0]/W_+.5,vs[i][1]/H_+.5) for p in f_ for i in p],np.float32).ravel()); m.update()
        return cam(vl((x+.9,y-3.2,5.2),(4.4,-2.8,18.5),e),vl((x,y+.2,0),(4.4,-1.4,0),e),lerp(34,31,e),lerp(.5,-.10,e))
    return g
@pl(6,1.75,9)
def f():
    W_=18; chata("mapa_cru",W_,(0,0,0)); H_=W_*1024/1536; r0=(-2.6,.9)
    N=90; me=malha([(0,0,.02)]*(1+N),[(0,1+i,1+(i+1)%N) for i in range(N)],[(0,0)]*(1+N),mat("b_mapa")); f_=[(0,1+i,1+(i+1)%N) for i in range(N)]
    def g(k,q):
        e=ez(k)*.6+k*.4; r=lerp(1.0,15,e**1.6); vs=[(r0[0],r0[1],.02)]
        for i in range(N): a=2*math.pi*i/N; z=r*(1+.10*s_(a*7)+.06*s_(a*13+2)); x=min(W_/2,max(-W_/2,r0[0]+z*c_(a))); y=min(H_/2,max(-H_/2,r0[1]+z*s_(a))); vs.append((x,y,.02))
        m=me.data; m.vertices.foreach_set("co",np.array(vs,np.float32).ravel()); m.uv_layers[0].data.foreach_set("uv",np.array([(vs[i][0]/W_+.5,vs[i][1]/H_+.5) for p in f_ for i in p],np.float32).ravel()); m.update()
        return cam(vl((-2.6,-1.4,4.7),(-.2,-.5,9.4),e),vl((-2.4,.7,0),(-.2,.1,0),e),lerp(35,34,e),lerp(-.30,.05,e))
    return g
# ---------- 7 gerente e prefeito
@pl(7,0,1.76)
def f():
    malha([(-3.3,1.5,-2.1),(3.3,1.5,-2.1),(3.3,1.5,7.8),(-3.3,1.5,7.8)],[(0,1,2,3)],[(0,0),(1,0),(1,1),(0,1)],mat("w_banco_d")); g_=carta("n_gerente",1.75,(0,0,0)); sombra((.1,0),2.2,.7,.7)
    def g(k,q): e=ez(k); g_["rol"]=.02*s_(q*.3); g_.scale=(1,1,1-.035*max(0,s_(k*6.0))); return cam(vl((1.2,-3.3,.80),(-.45,-3.3,1.10),e),vl((.02,0,.84),(.0,0,.96),e),lerp(34,38,e),lerp(-.09,.03,e))
    return g
@pl(7,1.76,3.36)
def f():
    PANO[0]='w_pano2'; mundo(gira=.3); fundao(1,-1); pf=carta("n_prefeito",1.42,(.15,0,0)); sombra((.15,0),1.0,.5); tufos(MATO); carta('w_poco',1.7,(-2.7,4.2,-.05)); bo=carta("do_bx",4.6,(-1.15,-1.7,-.2),"z",True)
    bo.hide_render=True
    def g(k,q): e=ez(k); pf["rol"]=.022*s_(q*.9); pf.location.x=.15+.008*s_(q*1.7); return cam(vl((-.8,-3.3,1.9),(-.05,-2.9,1.25),e),vl((.1,.3,.80),(.14,.1,.86),e),lerp(33,37,e),lerp(.12,-.03,e))
    return g
@pl(7,3.36,9)
def f():
    PANO[0]='w_pano1'; mundo(True,False,gira=.3); fundao(2,1); malha([(-45,29,-9),(45,29,-9),(45,29,51),(-45,29,51)],[(0,1,2,3)],[(0,0),(1,0),(1,1),(0,1)],mat("b_ceu")); d=carta("do_bx",3.1,(.25,1.0,-.1),"tudo"); pf=carta("n_prefeito",.80,(-.80,-.55,-.02),"z",True); sombra((-.80,-.55),.6,.3); sombra((.25,1.0),2.6,1.0,.6)
    def g(k,q): e=out(k)*.6+k*.4; pf["rol"]=.02*s_(q*.8); return cam(vl((-.22,-3.5,.26),(-.12,-3.75,.22),e),vl((-.05,.4,1.12),(.0,.4,1.36),e),lerp(29,28,e),lerp(-.03,.0,e))
    return g
# ---------- 8 mapa do filho
@pl(8,0,9)
def f():
    chata("b_estr",22,(0,0,-.05),1.57,1,(.42,.30,.36)); W_=9.; chata("b_mapa",W_,(0,0,0)); l=chata("n_lapis",3.0,(1.5,-1.4,.5)); px=((765/1536-.5)*W_,(.5-510/1024)*W_*1024/1536); so=sombra((1.2,-1.8),2.6,3,.45)
    def g(k,q):
        e=ez(k); a=.42*s_(q*.95)*(1-ez((k-.72)/.2)); x=lerp(1.7,px[0]+2.05,e)+a; y=lerp(.3,px[1]-.35,e)+a*.45; l.location=(x,y-1.05,.35+.25*ez((k-.78)/.2)); so.location=(x+.25,y-1.35,.03)
        return cam(vl((1.0,-2.3,4.5),(px[0]+.35,-1.0,3.3),e),vl((.8,-.45,0),(px[0]+.35,px[1]-.15,0),e),lerp(38,40,e),lerp(.18,-.04,e))
    return g
# ---------- 9 e 10 cartas
@pl(9,0,9)
def f():
    PANO[0]='w_pano2'; mundo(chao="w_chao2",gira=.2); fundao(3,1); d=carta("do_fr",1.8,(.05,0,0)); dd=carta("do_fr_d",1.8,(.05,0,0)); sombra((0,0),1.1,.6); tufos(MATO); en=carta("n_envelope",.33,(0,-2.4,1.2),"tudo"); ed=carta("n_envelope_d",.33,(0,-2.4,1.2),"tudo")
    def g(k,q):
        w=k>.45; e=out(k/.55); 
        for x in(en,ed): x.location=(lerp(.9,.02,e),-2.35,lerp(1.9,1.30,e)+.012*s_(q*.4)-.25); x["rol"]=0
        en.hide_render=not w; ed.hide_render=w; d.hide_render=w; dd.hide_render=not w; return cam(vl((.2,-4.6,1.25),(.0,-3.45,1.30),ez(k)),V(0,0,lerp(1.15,1.16,k)),lerp(40,42,k),lerp(-.04,.02,k))
    return g
@pl(10,0,9)
def f():
    PANO[0]='w_pano1'; mundo(chao="w_chao2",gira=.2); [carta(t+"_d",a,p,"z",m) for t,a,p,m in (("w_casa",4.0,(6.6,9.5,-.06),True),("w_curral",2.7,(-5.6,8.0,-.06),True),("w_manga",5.4,(-9.5,13,-.06),False),("w_silo",5.0,(-8.0,17,-.06),False),("w_paiol",4.8,(11.5,15,-.06),False),("w_vila",4.6,(6.5,26,-.1),False),("w_vila",4.6,(-9,27,-.1),True))]; malha([(-1.75,-7,.006),(1.75,-7,.006),(1.75,34,.006),(-1.75,34,.006)],[(0,1,2,3)],[(0,0),(.7,0),(.7,8.2),(0,8.2)],mat("w_chao",1,(1,1,1),True)); c=carta("n_caminhao",3.4,(0,8,0)); sb=sombra((0,8),3,1); en=carta("n_envelope_d",.42,(0,-2.4,1.1),"tudo"); E=[carta("n_envelope",.30,(0,0,0),"tudo") for _ in range(9)]; rg=np.random.default_rng(3).random((9,5)); tufos([(-2.9,1,.7,0),(3.0,.5,.7,1),(-3.1,4.4,.8,1),(3.2,4,.8,0),(-3.1,8,.8,0),(3.3,7.6,.8,1)])
    def g(k,q):
        a=max(0,(k-.12)/.88); y=lerp(20,-.6,a**.72); c.location=(.03*s_(q*1.6),y,.05*abs(s_(q*.9))); c["rol"]=.012*s_(q*1.1); sb.location=(0,y,.012); en.location=(lerp(0,-1.6,out(k/.3)),-2.3,lerp(1.1,1.9,out(k/.3)))
        for i,x in enumerate(E): t=(k*1.1+rg[i,0])%1; x.location=(lerp(-1.6,1.6,rg[i,1])+.3*s_(q*.2+i),lerp(y-.4,y-2.6,t),lerp(3.0,.2,t)); x["rol"]=0; x.hide_render=k<.45
        return cam(vl((.5,-4.4,.62),(-.25,-4.2,.95),k),vl((0,0,1.1),(0,0,1.45),k),lerp(33,29,k),lerp(-.05,.05,k)+.012*s_(q*2.2)*a)
    return g
# ---------- 11 mata
@pl(11,0,1.84)
def f():
    PANO[0]='w_pano2'; mundo(gira=1.1,cor=(.92,.88,.98),chao="w_chao2"); anel(); C={n:carta("dr_"+n,1.84,(0,0,0)) for n in("co","tc","pe","tq","fr")}; sombra((0,0),1.1,.8); 
    for x,y,a,e in[(R_*s_(math.radians(g_)),R_*c_(math.radians(g_)),a_,i%2) for i,(g_,R_,a_) in enumerate([(j*24+(j%3)*5,4.3+(j%3)*.9,1.15+(j%2)*.25) for j in range(15)])]: carta("n_tocos",a,(x,y,-.04),"z",bool(e))
    def g(k,q):
        e=ez((k-.1)/.9); az=lerp(196,2,e); n=("fr","tq","pe","tc","co")[min(4,int((abs(az if az<=180 else 360-az)+22.5)//45))]
        for a,o in C.items(): o.hide_render=(a!=n)
        r=lerp(3.3,2.5,e)+.6*s_(e*3.14)*0; a=math.radians(az); return cam(V(-r*s_(a),-r*c_(a),lerp(.55,1.45,e)),V(0,0,lerp(.95,1.28,e)),lerp(33,38,e),lerp(.09,-.02,e))
    return g
def dr_cena(linha,t0,base,alt,x,z,cama,fundo=None):
    fb=Fala(base,alt,(x,0,z),linha,t0); 
    if fundo: fundo()
    def g(k,q): fb.poe(q); return cama(k,q)
    return g
@pl(11,1.84,9)
def f():
    PANO[0]='w_pano1'; mundo(gira=1.1,cor=(.92,.88,.98),chao="w_chao2"); fundao(2,1); 
    for x,y,a,e in((-1.7,1.6,1.3,0),(1.7,1.9,1.4,1),(-3.4,3.2,1.4,1),(3.4,3.4,1.4,0),(.2,3.8,1.5,0)): carta("n_tocos_d",a,(x,y,-.05),"z",bool(e))
    return dr_cena(11,1.84,"dr_p_bracos",1.24,.04,.52,lambda k,q:bust(k,1.76,1.34,1.02,-26,4,.02,.04,-.05,45,-.25))
# ---------- 12 hipoteca
@pl(12,0,1.38)
def f():
    PANO[0]='w_pano2'; mundo(True,True,gira=2.4); fundao(3,-1); l=carta("n_lote",3.1,(0,0,.28),"z"); sombra((0,.3),2.4,1.2,.6); tufos(MATO)
    def g(k,q): e=ez(k)*.6+k*.4; l.location.z=.28+.04*s_(q*.22); l["rol"]=.10*s_(q*.13); return cam(vl((1.9,-3.3,.8),(-.7,-3.7,1.75),e),vl((.05,0,1.45),(0,0,1.55),e),lerp(43,49,e),lerp(.10,-.05,e))
    return g
@pl(12,1.38,9)
def f():
    PANO[0]='w_pano1'; mundo(gira=2.4); fundao(0,1); l=carta("n_lote_d",2.7,(1.15,1.9,.6),"z"); tufos(MATO)
    def cm(k,q): e=ez(k); w=ez((k-.55)/.35); l.location=(lerp(1.15,.95,w),1.9,lerp(.42,.95,w)); return bust(k,1.74,1.22,1.02,-20,5,.13,.10,-.04)
    return dr_cena(12,1.38,"dr_p_tq_fecha",1.12,.0,.62,cm)
# ---------- 13 imposto
@pl(13,0,1.72)
def f():
    chata("b_estr",26,(0,0,-.05),1.57,1,(.42,.28,.26)); chata("w_mesa",8.2,(.57,0,-.02)); chata("esc_b",1.7,(-.55,.45,0),.12,1,(.80,.76,.82)); p=chata("p_itr",1.75,(0,0,1)); sb=sombra((.1,-.1),2.2,2.7,.5)
    def g(k,q): e=min(1,k/.34); z=1-(1-e)**1 ; p.location=(lerp(.9,.18,out(e)),lerp(1.4,-.22,out(e)),lerp(3.0,.04,e*e)); p.rotation_euler=((1-e)*.9,(1-e)*-.7,lerp(1.0,-.07,out(e))); tr=.04*math.exp(-(k-.34)*24)*s_(q*2.5) if k>.34 else 0; return cam(vl((-.7,-2.2,4.1),(.15,-.7,3.0),ez(k))+V(tr,tr,0),vl((0,0,0),(.17,.0,0),ez(k)),lerp(34,39,k),lerp(.20,-.03,ez(k)))
    return g
@pl(13,1.72,9)
def f():
    PANO[0]='w_pano2'; mundo(gira=2.9); fundao(1,1); tufos(MATO); None
    return dr_cena(13,1.72,"dr_p_close",.86,0,1.05,lambda k,q:bust(k,1.91,.93,.76,16,-3,0,0,.03,50))
# ---------- 14 porteiras
@pl(14,0,1.32)
def f():
    PANO[0]='w_pano1'; mundo(gira=.8); fundao(2,-1); ca=carta("n_cadeado",1.55,(0,0,.15),"z"); 
    def g(k,q): b=math.exp(-k*9)*s_(q*1.9); ca["rol"]=.03*b; e=ez(k); return cam(vl((-.22,-1.24,.88),(.03,-1.08,.96),e)+V(.015*b,0,0),vl((-.05,0,.85),(0,0,.95),e),lerp(34,37,e),lerp(-.05,.0,e)+.02*b)
    return g
@pl(14,1.32,9)
def f():
    PANO[0]='w_pano2'; mundo(gira=.8); fundao(3,1); o=Onda(0,1.2); d=carta("do_anda",1.80,(0,1.2,0)); d2=carta("do_pe",1.80,(0,1.2,0)); sb=sombra((0,1.2),1.0,.5); cerca(3.3,-9,9)
    def g(k,q): x=lerp(-1.25,.75,k); d.location=(x,1.2,abs(s_(q*.42))*.05); d["rol"]=.02*s_(q*.42); d2.location=d.location; w=(q//6)%2; d.hide_render=bool(w); d2.hide_render=not w; sb.location.x=x; o.x=x; o.poe(1.15); return cam(V(x*.5,-3.1,1.12),V(x*.8,1.2,.98),lerp(37,40,k),0)
    return g
@pl(15,0,9)
def f():
    malha([(-6,.35,-3),(6,.35,-3),(6,.35,6),(-6,.35,6)],[(0,1,2,3)],[(0,0),(1.2,0),(1.2,.9),(0,.9)],mat("b_estr",1,(1.0,1.05,1.15),True)); j=carta("n_irmao2",1.75,(0,0,.2),None)
    def g(k,q): e=out(k); j.scale=(1+.012*math.exp(-k*8)*s_(q*2),1,1); return cam(vl((.25,-2.35,1.12),(.03,-1.85,1.25),e),vl((.02,0,1.12),(0,0,1.30),e),lerp(36,38,e),lerp(.03,-.01,e))
    return g
# ---------- 16 cavalo
@pl(16,0,1.58)
def f():
    PANO[0]='w_pano1'; mundo(gira=2.2); fundao(0,1); c=carta("n_cavalo",1.75,(0,0,0)); sb=sombra((0,0),2.4,.6); cerca(2.4,-14,14,"_d"); tufos([(x*1.5,1.3+(abs(x)%3)*.35,.7,x%2) for x in range(-9,10)],"_d");
    def g(k,q): x=lerp(-7.5,6.5,k); h=.16*abs(s_(q*.52)); c.location=(x,0,h); c["rol"]=0; sb.location.x=x; return cam(V(x+lerp(.8,-.1,k),-5.2,lerp(.7,1.0,k)),V(x+lerp(.12,.16,k),0,1.0),lerp(35,37,k),.05*s_(q*.52))
    return g
@pl(16,1.58,9)
def f():
    malha([(-14,-9.3,0),(14,-9.3,0),(14,9.3,0),(-14,9.3,0)],[(0,1,2,3)],[(0,0),(1,0),(1,1),(0,1)],mat("w_chao",1,(1,1,1),True)); o=Onda(-1.5,0,.01,6.); d=chata("n_queda",1.75,(-1.5,0,.3)); so=sombra((-1.3,-.1),2.1,2.6,.55); 
    def g(k,q): e=min(1,k/.22); d.location.z=lerp(3.1,.3,e*e); d.location.y=lerp(-.55,0,e); d.rotation_euler=(0,0,lerp(1.3,0,e)); so.scale=(e,e,1); w=max(0,(k-.22)/.78); o.poe(5*out(w)+.001); tr=.12*math.exp(-w*9)*s_(q*2.4) if w>0 else 0; return cam(vl((-1.2,-2.6,7.2),(-1.45,-1.7,4.3),ez(k))+V(tr,tr,0),V(-1.45,.05,0),lerp(33,37,k),lerp(-.45,.03,ez(k)))
    return g
@pl(17,0,9)
def f():
    PANO[0]='w_pano2'; mundo(gira=.5); fundao(1,-1); carta('w_casa',3.9,(.3,3.3,-.12),'z'); tufos([(-2.3,1.6,.8,0),(2.4,1.7,.8,1)]); fb=Fala("n_cafe",1.18,(.05,0,.35),17,0)
    def g(k,q): fb.poe(q); e=ez(k); return bust(k,1.53,1.28,.95,-20,6,0,.03,-.06,42,-.42)
    return g
# ---------- 18 favor
@pl(18,0,1.62)
def f():
    PANO[0]='w_pano1'; mundo(gira=.5); fundao(2,1); None; co=carta("co_fr",1.5,(.85,1.7,-.02)); sombra((.85,1.7),1.1,.5); tufos(MATO)
    return dr_cena(18,0,"dr_p_aponta",1.24,-.12,.50,lambda k,q:bust(k,1.74,1.34,1.16,14,-8,.06,.04,.05,42,-.2))
@pl(18,1.62,3.12)
def f():
    PANO[0]='w_pano1'; mundo(gira=3.4); fundao(0,1,None,False); co=carta("co_tq",1.6,(-.25,.3,0)); sombra((-.2,.3),1.1,.6); F_=[]; M=[]
    for y in(-1.25,1.2):
        for x in range(-2,3): F_.append(carta("w_horta",.50,(x*2.3+(y%1),y,-.03),None))
    for y in(2.1,3.0):
        for x in range(-3,4): M.append(carta("w_milho",1.9,(x*2.8+y*.4,y,-.03),None))
    def g(k,q): e=k; c5=min(4.999,k*5); n=int(c5); fr=c5-n; h=.22+.78*min(1,fr*1.6); [setattr(o,"scale",(1,1,h)) for o in F_+M]; return cam(vl((-1.7,-3.2,1.55),(1.3,-3.1,1.25),e),vl((-.45,.3,.85),(-.1,.3,.95),e),38,lerp(-.04,.04,e))
    return g
@pl(18,3.12,9)
def f():
    PANO[0]='w_pano1'; mundo(gira=.5); fundao(0,-1); tufos(MATO); None
    return dr_cena(18,3.12,"dr_p_close",.86,0,1.05,lambda k,q:bust(k,1.91,.90,.78,-12,2,0,0,-.03,50))
# ---------- 19 matrícula e embargo
@pl(19,0,1.80)
def f():
    PANO[0]='w_pano2'; mundo(gira=1.7); fundao(1,1); tufos(MATO)
    return dr_cena(19,0,"dr_p_papel",1.24,0,.52,lambda k,q:bust(k,1.76,1.34,1.14,-16,5,.10,.12,-.05,45,-.15))
@pl(19,1.80,9)
def f():
    PANO[0]='w_pano1'; mundo(gira=1.7); fundao(2,1); tufos(MATO)
    return dr_cena(19,1.80,"dr_p_embargo",1.24,0,.52,lambda k,q:bust(k,1.76,1.18,1.06,10,-3,.12,.14,.03,45))
# ---------- 20 jantar
@pl(20,0,9)
def f():
    malha([(-3.9,2.5,-2.6),(3.9,2.5,-2.6),(3.9,2.5,9.1),(-3.9,2.5,9.1)],[(0,1,2,3)],[(0,0),(1,0),(1,1),(0,1)],mat("w_salao_d",1,(.86,.82,.9))); m=carta("n_jantar",3.3,(0,0,0),"z")
    def g(k,q): e=ez(k)*.7+k*.3; return cam(vl((.0,-2.0,3.0),(.0,-5.6,2.05),e),vl((0,0,2.98),(0,0,1.72),e),lerp(48,36,e),0)
    return g
# ---------- 21 sitiozinho
@pl(21,0,1.42)
def f():
    W_=14.; chata('b_estr',50,(0,0,-.05),0,1,(.4,.3,.36)); chata("b_mapa",W_,(0,0,0)); px=((765/1536-.5)*W_,(.5-510/1024)*W_*1024/1536); br=chata("sombra",3.0,(px[0],px[1],.02),0,0)
    def g(k,q): e=k*k*(1.6-.6*k); return cam(vl((.6,-1.0,7.0),(px[0],px[1]-.05,.95),e),vl((0,0,0),(px[0],px[1],0),min(1,e*1.15)),lerp(34,36,k),lerp(-.6,0,ez(k)))
    return g
@pl(21,1.42,9)
def f():
    PANO[0]='w_pano2'; mundo(gira=3.6); fundao(3,-1); fi=carta("n_fplaca",2.35,(.0,0,-.06)); sombra((-.1,0),1.3,.6); None; tufos(MATO);
    def g(k,q): e=ez(k); fi["rol"]=.01*s_(q*1.2); return cam(vl((1.2,-3.0,1.15),(-.25,-3.1,1.60),e),vl((.05,0,1.75),(0,0,1.64),e),lerp(38,41,e),lerp(.06,-.01,e))
    return g
# ---------- 22 porteira
def quintal(g=3.6): PANO[0]='w_pano1'; mundo(gira=g); [carta(t,a,q,'z') for t,a,q in (('w_casa_d',4.6,(-2.4,7.0,-.12)),('w_manga_d',5.2,(5.6,8.5,-.1)),('w_varal_d',2.0,(2.2,8.2,-.05)),('w_poco',1.9,(-5.6,4.6,-.05)),('w_curral_d',2.6,(9.5,6.4,-.05)),('w_paiol_d',5,(-10.5,10,-.1)),('w_vila_d',4.4,(6,24,-.1)))]; [carta('w_milho_d',2.5,(k*3.7,14,-.1),'z',bool(k%2)) for k in range(-5,6)]; [carta('w_flor',.8,q,'z',q[0]>0) for q in ((-3.4,3.0,-.05),(3.6,3.3,-.05))]
@pl(22,0,9)
def f():
    quintal(); metade(-20,.12); carta("n_familia",2.0,(.35,3.4,0)); sombra((.35,3.4),2.0,.8); carta("n_porta",1.9,(.25,.2,-.02),None); cerca(.25,1.55,7); cerca(.25,-7.1,-.68); do=carta("do_co",1.8,(-.62,-1.0,-.02),"z"); sombra((-.62,-1.0),1.1,.5)
    def g(k,q): e=ez(k); do["rol"]=.008*s_(q*.3); return cam(vl((-.10,-4.6,1.60),(-.22,-4.3,1.62),e),vl((.05,2.0,1.02),(.05,2.5,1.08),e),lerp(38,42,e),lerp(-.05,.01,e))
    return g
@pl(23,0,9)
def f():
    quintal(); carta("n_familia_d",2.0,(1.5,3.6,0)); sombra((0,0),1.3,.6); fb=Fala("n_fabraco",1.82,(0,0,0),23,0)
    def g(k,q): fb.poe(q); e=out(k); return cam(vl((-.3,-3.0,1.45),(0,-2.25,1.52),e),vl((0,0,1.22),(0,0,1.40),e),lerp(38,43,e),lerp(-.05,.0,e))
    return g
@pl(24,0,9)
def f():
    quintal(.4); metade(1.3,24); d=carta("do_fr",1.8,(.17,2.6,0)); sombra((.17,2.6),1.1,.6); carta("n_porta",1.9,(.35,1.2,-.02),None); cerca(1.25,1.65,8); cerca(1.25,-7.0,-.58); p=carta("n_panela",.92,(-.42,-1.55,.12),"z"); pd=carta("n_panela_d",.92,(-.42,-1.55,.12),"z")
    def g(k,q): e=ez(k); w=k>.42; p.hide_render=w; pd.hide_render=not w or k>.80; pd.location.x=-.42-1.1*max(0,k-.42)**1.4*2; pd.scale=p.scale=(1,1,1+.01*s_(q*.7)); return cam(vl((-.75,-3.1,1.05),(.02,-2.9,1.35),e),vl((-.35,-1,.86),(.16,2,1.10),e),lerp(37,44,e),lerp(-.05,.02,e))
    return g
@pl(25,0,9)
def f():
    malha([(-14,-9.3,0),(14,-9.3,0),(14,0,0),(-14,0,0)],[(0,1,2,3)],[(0,0),(8,0),(8,2.66),(0,2.66)],mat("w_chao2",1,(1,1,1),True)); malha([(-14,0,0),(14,0,0),(14,9.3,0),(-14,9.3,0)],[(0,1,2,3)],[(0,0),(8,0),(8,2.66),(0,2.66)],mat("w_chao",1,(1.02,1,1),True)); chata("divisa",3.4,(0,.02,.02)); chata("divisa",3.4,(-3.4,.02,.02)); chata("divisa",3.4,(3.4,.02,.02)); d=chata("n_petopo",1.5,(0,-1.18,.3)); so=sombra((.2,-1.3),2,2,.5)
    def g(k,q): e=ez(k); d.location.y=lerp(-1.32,-1.08,ez(k/.55)); return cam(vl((.9,-2.4,5.2),(0,-.62,3.0),e),vl((0,-.6,0),(0,-.28,0),e),lerp(35,38,e),lerp(.4,0,e))
    return g
@pl(26,0,9)
def f():
    quintal(2.2); fb=carta("n_dbaixo",.95,(0,0,.95),"z")
    def g(k,q): e=ez(k); fb.scale=(1,1,1+.004*s_(q*.25));  return bust(k,1.90,1.02,.80,14,0,0,0,.04,48,-.12)
    return g
@pl(27,0,9)
def f():
    quintal(); metade(-20,1.25); carta("n_porta",2.9,(.62,1.3,-.02),None); cerca(1.35,2.75,8); cerca(1.35,-7.2,-.95); m=carta("n_fmesa",1.9,(0,0,0)); sb=sombra((0,0),1.6,.7)
    def g(k,q): y=lerp(2.6,-.9,ez(k)*.5+k*.5); m.location=(lerp(-.05,-.12,k),y,.05*abs(s_(q*.4))); m["rol"]=.02*s_(q*.4); sb.location=(0,y,.012); return cam(vl((.9,-3.6,.65),(.35,-4.1,1.35),ez(k)),vl((.1,.5,1.0),(.1,-.3,1.02),ez(k)),lerp(38,36,k),lerp(.08,-.02,k))
    return g
def almoco(suf=""): quintal(); metade(-20,2.55); cerca(2.65,2.1,9); cerca(2.65,-9.2,-2.1); t=carta("n_estrada"+suf,2.15,(0,0,0)); sombra((0,0),2.3,.9); return t
@pl(28,0,9)
def f():
    t=almoco()
    def g(k,q): e=ez(k)*.7+k*.3; t.scale=(1,1,1+.004*s_(q*.5)); return cam(vl((.15,-2.3,1.75),(-.7,-5.6,2.7),e),vl((.05,0,1.65),(0,.4,1.05),e),lerp(40,37,e),lerp(.04,-.03,e))
    return g
@pl(29,0,9)
def f():
    t=almoco(); b=carta("n_bez",.95,(0,-1.7,0)); sb=sombra((0,-1.7),1.1,.4)
    def g(k,q): x=lerp(-3.4,3.6,k); b.location=(x,-1.7,.2*abs(s_(q*.6))); b["rol"]=0; sb.location.x=x; e=ez(k); return cam(vl((-.7,-5.0,.95),(.5,-4.7,1.20),e),vl((-.35,0,.92),(.15,0,1.12),e),lerp(38,41,e),lerp(-.03,.03,e))
    return g
@pl(30,0,9)
def f():
    quintal(2.2); tufos(MATO); fb=carta("n_dfim",.95,(0,0,.95),"z")
    def g(k,q): fb.scale=(1,1,1+.004*s_(q*.3)); return bust(k,1.90,1.02,.80,-12,0,0,0,-.03,48)
    return g
# ---------- assinatura
@pl(31,0,9)
def f():
    t=almoco("_d"); t.location=(1.2,1.4,0)
    return dr_cena(31,0,"dr_p_bracos",1.24,-.08,.52,lambda k,q:bust(k,1.76,1.36,1.18,-16,0,.03,0,-.03))
@pl(32,0,9)
def f():
    t=almoco("_d"); t.location=(1.5,1.8,0)
    return dr_cena(32,0,"dr_p_tq_fecha",1.12,-.05,.62,lambda k,q:bust(k,1.74,1.20,1.06,14,0,.02,0,.03))
@pl(33,0,9)
def f():
    t=almoco("_d"); t.location=(1.4,1.8,0)
    return dr_cena(33,0,"dr_p_aponta",1.24,0,.50,lambda k,q:bust(out(k),1.74,1.34,1.08,10,0,0,0,.03))
G=.17
def nq(l): return int(round((TT[str(l)]["dur"]+(1.0 if l==33 else G))*24))
def render(l,quais=None):
    Nl=nq(l)
    for t0,t1,mk in P[l]:
        a=int(round(t0*24)); b=min(Nl,int(round(t1*24))) if t1<9 else Nl; Q=[x for x in range(a,b) if (quais is None or x in quais) and not os.path.exists(f"{SAI}/{l:02d}_{x:03d}.png")]
        if not Q: continue
        CARTAS.clear(); sc,cm=novo(); sc.render.image_settings.compression=15; g=mk()
        for x in Q:
            t=time.time(); k=(x-a)/max(1,b-1-a); p,al,le,fo,ab,ro=g(k,x-a); p=Vector(p); d=(Vector(al)-p).normalized(); up=Vector((0,1,0)) if abs(d.z)>.8 else Vector((0,0,1)); R_=d.cross(up).normalized(); U=R_.cross(d); cm.location=p; cm.rotation_quaternion=Matrix((R_,U,-d)).transposed().to_quaternion()@Matrix.Rotation(ro,3,"Z").to_quaternion(); cm.data.lens=le
            for o in CARTAS: vira(o,p)
            sc.render.filepath=f"{D}{SAI}/{l:02d}_{x:03d}.png"; bpy.ops.render.render(write_still=True)
        print("ok",l,a,b,round((time.time()-t),1),flush=True)
def amostras(l):
    r=[]
    for t0,t1,_ in P[l]: a=int(round(t0*24)); b=min(nq(l),int(round(t1*24))) if t1<9 else nq(l); r+=sorted({a+int((b-1-a)*f) for f in (0,.25,.5,.75,1)})
    return r
if __name__=="__main__":
    for a in ALVO:
        t=a.startswith("t"); l=int(a.strip("t")); render(l,amostras(l) if t else None)
