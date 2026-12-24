exec(open("comum.py").read())
# BLOCO D: falas 12 a 16. Antes de renderizar: python3 prep_d.py (giro da cadeira, papel carimbado, desfocados)
tem=lambda n:os.path.exists(D+f"tx/{n}.png")
def T_(n,sub):
    if tem(n): return n
    print("FALTA",n,flush=True); return sub
SM=[None]
SALA=dict(w_cart=dict(hor=.30,base=.462),w_banco=dict(hor=.45,base=.665))
def sala(yb=3.4,tom=(1,1,1),h=1.25,f=.74):
    """cartório em 3D de verdade: a pintura é projetada no chão e na parede do fundo, e a câmera ganha paralaxe"""
    n=T_("w_cart","w_banco"); s=SALA[n]; Dw=f*h/(s["base"]-s["hor"]); yp=yb-Dw; i=bpy.data.images.load(TXP(n),check_existing=True); asp=i.size[0]/i.size[1]; m=mat(n,1,tom,True); SM[0]=m
    def pj(x,y,z): d=max(.35,y-yp); return (.5+f*x/d/asp,1-s["hor"]+f*(z-h)/d)
    def grade(fn,a,b,nu=60,nv=40):
        v=[fn(a[0]+(a[1]-a[0])*k/nu,b[0]+(b[1]-b[0])*j/nv) for j in range(nv+1) for k in range(nu+1)]; w=nu+1
        malha(v,[(j*w+k,j*w+k+1,(j+1)*w+k+1,(j+1)*w+k) for j in range(nv) for k in range(nu)],[pj(*q) for q in v],m)
    grade(lambda x,y:(x,y,0),(-7,7),(yp+.4,yb)); grade(lambda x,z:(x,yb,z),(-7,7),(0,9)); return yp
def quadro(k,zt,mt,H0,H1,x0,x1,az0=0,az1=0,ro0=0,ro1=0,l=45,low=0,y=0):
    """zt = altura do topo da cabeça; mt = fração do quadro acima dela; H = metros visíveis na vertical"""
    e=ez(k)*.8+k*.2; H=lerp(H0,H1,e); d=H*l/36; zc=zt+mt*H-.5*H; a=math.radians(lerp(az0,az1,e)); x=lerp(x0,x1,e); return cam(V(x+d*s_(a),y-d*c_(a),zc+low*(1-e)),V(x,y,zc),l,lerp(ro0,ro1,e))
def troca(o,n):
    if tem(n): (o.data.materials[0] if hasattr(o,"data") else o).node_tree.nodes["img"].image=bpy.data.images.load(D+f"tx/{n}.png",check_existing=True)
class Gesto:
    """gira de leve partes do desenho (cabeça, braço) em volta da junta, com passagem macia: R = [(centro, raio x, raio y, junta)] em pixels"""
    def __init__(s,o,regs,nx=40,ny=56):
        i=o.data.materials[0].node_tree.nodes["img"].image; W,H=i.size; c=np.array([v.co[:] for v in o.data.vertices]); x0,z0,x1,z1=c[:,0].min(),c[:,2].min(),c[:,0].max(),c[:,2].max(); X,Y=np.meshgrid(np.linspace(0,W,nx+1),np.linspace(0,H,ny+1)); s.X,s.Y=X.ravel(),Y.ravel(); s.e=(x1-x0)/W; s.x0,s.z1=x0,z1; m=o.data.materials[0]; me=bpy.data.meshes.new("g"); w=nx+1
        me.from_pydata([(0,0,0)]*len(s.X),[],[((j+1)*w+k,(j+1)*w+k+1,j*w+k+1,j*w+k) for j in range(ny) for k in range(nx)]); u=me.uv_layers.new(); L=np.zeros(len(me.loops),np.int32); me.loops.foreach_get("vertex_index",L); u.data.foreach_set("uv",np.stack([s.X[L]/W,1-s.Y[L]/H],1).astype(np.float32).ravel()); me.materials.append(m); o.data=me; s.me=me; s.P=[]
        for (cx,cy),rx,ry,j in regs: d=np.sqrt(((s.X-cx)/rx)**2+((s.Y-cy)/ry)**2); t=np.clip((1.45-d)/.75,0,1); s.P.append((t*t*(3-2*t),j))
        s.poe([0]*len(regs))
    def poe(s,angs):
        dx=np.zeros_like(s.X); dy=dx.copy()
        for a,(w,(jx,jy)) in zip(angs,s.P): x,y=s.X-jx,s.Y-jy; dx=dx+w*(x*c_(a)-y*s_(a)-x); dy=dy+w*(x*s_(a)+y*c_(a)-y)
        s.me.vertices.foreach_set("co",np.stack([s.x0+(s.X+dx)*s.e,0*dx,s.z1-(s.Y+dy)*s.e],1).astype(np.float32).ravel()); s.me.update()
FIM_=[((516,250),190,290,(516,500)),((830,1060),190,190,(1000,1260))]   # dr_fim: cabeça; mão aberta com antebraço
SEN_=[((534,190),80,125,(534,345))]                                    # cad_5 e dr_sentac: cabeça
def golpe(t,W,a=1,d=.16):   # empurrão em cada palavra forte: sobe rápido, volta devagar
    v=0
    for w in W: x=t-w+.06; v=max(v,(ez(x/.12) if x<.12 else math.exp(-(x-.12)/d/1.6)) if x>0 else 0)
    return a*v
def balcao(x,y,alt=1.02,tom=(1,1,1),esp=False): o=carta(T_("n_balcao","w_horta"),alt,(x,y,0),None,esp,1,tom); sombra((x,y-.05),alt*2.4,.5,.5); return o
# ---------- 12 a virada
class Andar:
    """golpista de frente: o corpo avança sem parar; a sola do pé de apoio fica presa a UM ponto do piso o passo inteiro (as pernas se ajustam)"""
    FASE=(0,0,1,1,1,2,2,3,3,3); N=10       # quadros de cada fase dentro do passo
    def __init__(s,alt,s_passo,y0,xf):
        s.J=json.load(open("tmp/d/pernas.json")); s.alt=alt; s.W,s.H=s.J[0]["W"],s.J[0]["H"]; s.e=alt/s.H; s.P=s_passo; s.y0=y0; s.xf=xf; nx,ny=28,109; s.nx,s.ny=nx,ny; X,Y=np.meshgrid(np.linspace(0,s.W,nx+1),np.linspace(0,s.H,ny+1)); s.X,s.Y=X.ravel(),Y.ravel(); s.A=s.novo("mv_goA_0",0); s.B=s.novo("mv_goB_0",.004); s.so=sombra((0,0),1.05,.42,.55); s.sp=sombra((0,0),.36,.17,.95); s.loc=V(0,0,0)
    def novo(s,t,_):
        w=s.nx+1; f=[((j+1)*w+k,(j+1)*w+k+1,j*w+k+1,j*w+k) for j in range(s.ny) for k in range(s.nx)]; o=malha([(0,0,0)]*len(s.X),f,[(a/s.W,1-b/s.H) for a,b in zip(s.X,s.Y)],mat(t)); o.rotation_mode="QUATERNION"; o["g"]="z"; o["rol"]=0.; CARTAS.append(o); return o
    def chao(s,n): y=s.y0-s.P*(n+.5); return V(s.xf(y)+(-.030 if n%2==0 else .030),y+.02,0)      # onde pousa o pé do passo n
    def px(s,F,p):   # em que pixel do desenho cai o ponto F do piso, visto da câmera p
        d=p-s.loc; n=V(d.x,d.y,0).normalized(); rx=V(-n.y,n.x,0); t=(s.loc-p).dot(n)/(F-p).dot(n); X=p+(F-p)*t; return (X-s.loc).dot(rx)/s.e+300,s.base-(X.z-s.loc.z)/s.e
    base=1025
    def poe(s,q,p):
        n=q//s.N; j=q%s.N; fa=s.FASE[j]; i=fa+4*(n%2); y=s.y0-s.P*q/s.N; s.loc=V(s.xf(y),y,0); J=s.J[i]; F=s.chao(n); ax,ay=J["ap"]; tx,ty=s.px(F,p); da=(tx-ax,ty-ay)
        bx,by=J["ar"]; db=(0,0)
        if fa==0: u=(.62,.30)[j]; gx,gy=s.px(s.chao(n-1),p); db=((gx-bx)*u,(gy-by)*u)                 # pé que acabou de sair do chão
        if fa==3: u=(.30,.58,.84)[j-7]; gx,gy=s.px(s.chao(n+1),p); db=((gx-bx)*u,(gy-by)*u)            # pé que vai pousar
        for o,t,(dx,dy),yt in((s.A,f"mv_goA_{i}",da,930),(s.B,f"mv_goB_{i}",db,by-95)):
            troca(o,t); g=np.clip((s.Y-566)/(yt-566),0,1); lado=np.clip((s.X-236)/6,0,1)*np.clip((386-s.X)/6,0,1) if o is s.A else 1.; g=g*lado
            zz=(s.base-(s.Y+dy*g))*s.e; xx=(s.X-300+dx*g)*s.e; o.data.vertices.foreach_set("co",np.stack([xx,0*xx+(.004 if o is s.B else 0),zz],1).astype(np.float32).ravel()); o.data.update(); o.location=p+(s.loc-p)*.84; o.scale=(.84,)*3   # chega para perto da câmera (mesmo tamanho na tela): o piso não corta a ponta do sapato
        s.so.location=(s.loc.x,y+.02,.010); s.sp.location=(F.x,F.y+.05,.014); s.reg=(F,s.loc.copy())
@pl(12,0,2.55)
def f():
    sala(3.4); ve=carta(T_("do_novela","do_fr"),1.12,(-.80,2.45,.70)); balcao(-1.02,2.3,1.0); xg=lambda y:lerp(.36,.10,(2.1-y)/3.12); go=Andar(1.988,.51,2.1,xg)
    if tem("so_entra"): so=carta("so_entra",1.62,(1,2.9,0)); ss=sombra((1,2.9),1.0,.34,.75)
    def g(k,q):
        ve["rol"]=.01*s_(q*.13); e=k**1.15; C=cam(vl((-.35,-3.75,1.62),(-.12,-3.75,1.30),e),vl((-.02,2,.98),(.12,0,1.04),e),lerp(42,38,e),lerp(-.03,.045,e)); go.poe(q,V(*C[0]))
        if tem("so_entra"):
            m=(q+5)/10; n=int(m); u=m-n; y=3.0-.24*m; so.location=(1.16-.055*m+.02*(1 if n%2 else -1)*s_(u*math.pi),y,.035*s_(u*math.pi)); so["rol"]=.035*(1 if n%2 else -1)*s_(u*math.pi); so.scale=(-1 if n%2 else 1,1,1); ss.location=(so.location.x,y-.01,.011)
        return C
    return g
ALT_C=1.62; CX=.0; CY=.6
def pe(): sombra((CX,CY+.06),1.25,.55,.9); sombra((CX+.35,CY+.20),1.9,.6,.45)
def poltrona(tex,**k):
    G=json.load(open("tmp/d/giro.json")); o=carta(tex,ALT_C,(CX,CY,.004),"z",**k); pe(); return o
def fundo12():   # a ponta do balcão e o velho continuam lá atrás, à esquerda, fora de foco
    v=carta("d_do_novela",1.12*1.02,(-1.02,2.45,.56),tom=(.93,.90,.93)); carta("d_n_balcao",1.02,(-1.42,2.3,-.02),None,False,1,(.93,.90,.93)); sombra((-1.42,2.25),2.4,.5,.4); return v
def cam12(k):   # câmera única de 12b e 12c: o corte some, só a cadeira gira
    return vl((-.16,-3.05,1.30),(0,-2.20,1.16),k),vl((-.06,.6,.98),(0,.6,1.02),k)
@pl(12,2.55,4.76)
def f():
    sala(3.4); fundo12(); poltrona("giro/g00"); go=carta("d_go_co",1.86,(.80,-1.05,-.02),"z",tom=(.62,.56,.66))
    def g(k,q): e=ez(k)*.6+k*.4; p,a=cam12(e); go.location.x=lerp(.40,.66,e**1.6)+.006*s_(q*.2); go["rol"]=.012*s_(q*.11); return cam(p,a,lerp(37,40,e),lerp(.03,0,e))
    return g
@pl(12,4.76,9)
def f():
    sala(3.4); fundo12(); o=poltrona("giro/g00"); im=o.data.materials[0].node_tree.nodes["img"]
    def g(k,q):
        im.image=bpy.data.images.load(D+f"tx/giro/g{min(38,q):02d}.png",check_existing=True); w=max(0,q-27); o["rol"]=.014*math.exp(-w*.35)*s_(w*.9) if w else 0
        p,a=cam12(1); return cam(p+V(0,.16*k,0),a+V(0,0,.01*k),40,0)
    return g
# ---------- 13 a sentença
def dr13(n,t0,alt,z,**k): return Fala(n,alt,(CX,CY,z),13,t0,**k)
@pl(13,0,1.0)
def f():
    sala(3.4); fundo12(); pe(); fb=Fala(T_("cad_5","dr_fr"),ALT_C,(CX,CY,.004),13,0); G=Gesto(fb.o,SEN_)
    def g(k,q): fb.poe(q); fb.o["rol"]=0; fb.o.scale=(1,1,1); G.poe([.020*golpe(q/24,(.10,.40),1,.2)]); e=out(k); return cam(V(0,-1.45,1.19),V(0,.6,1.11),lerp(41,46,e),0)
    return g
@pl(13,1.0,9)
def f():
    sala(3.4); fundo12(); pe(); fb=Fala(T_("dr_sentac","dr_senta_papel"),ALT_C,(CX,CY,.004),13,1.0); G=Gesto(fb.o,SEN_)
    def g(k,q): fb.poe(q); fb.o["rol"]=0; fb.o.scale=(1,1,1); t=1+q/24; G.poe([.018*golpe(t,(1.42,2.8))-.016*golpe(t,(2.2,),1,.3)]); H=lerp(1.90,1.76,ez(k)*.7+k*.3); return cam(V(0,CY-2.25,1.55+.19*1.83-.5*1.83),V(0,CY,1.55+.19*1.83-.5*1.83),36*2.25/H,0)
    return g
# ---------- 14 o golpista cai em si
def gotas(n,xs): return [(carta("d_gota",.085,(0,0,0),"z"),x) for x in xs[:n]]
def pinga(L,q,x,y,z):
    for i,(o,(dx,vz)) in enumerate(L): t=((q+i*5)%13)/13; o.location=(x+dx*(1+1.5*t),y-.03,z+vz*t-.62*t*t); o["rol"]=math.atan2(dx,.12)*-.8; o.scale=(1-.4*t,)*3
@pl(14,0,1.3)
def f():
    sala(3.4,(.92,.86,.96)); sg=T_("go_susto","co_fr"); a=1.30 if sg=="go_susto" else 1.75; z=1.78-a; so=carta(T_("so_susto","co_tq"),1.22,(-.47,.3,.44)); fb=Fala(sg,a,(0,0,z),14,0); L=gotas(4,[(-.20,.30),(.21,.33),(-.24,.16),(.25,.12)])
    def g(k,q): fb.poe(q); tr=.008*s_(q*2.4); so.location.x=-.47+.006*s_(q*2.1); fb.o.location.x=tr; pinga(L,q,0,-.02,1.62); return quadro(out(k),1.78,.20,1.58,1.16,-.09,-.08,-4,2,.08,.045,40,-.10)
    return g
@pl(14,1.3,9)
def f():
    sala(3.4); sg=T_("go_susto","co_fr"); a=1.30 if sg=="go_susto" else 1.75; ss=T_("so_susto","co_tq"); b=1.22 if ss=="so_susto" else 1.75
    fb=Fala(sg,a,(.20,.9,1.74-a),14,1.3); so=carta(ss,b,(-.28,1.2,1.66-b)); L=gotas(3,[(-.20,.30),(.21,.33),(-.24,.14)]); ve=carta(T_("do_novela","do_fr"),1.27 if tem("do_novela") else 1.75,(1.14,1.05,.42 if tem("do_novela") else 0)); b_=balcao(.62,.62,1.15); sm=SM[0]; b_.location.z=-.13
    def g(k,q):
        fb.poe(q); w=(0,0,0,0,.14,.48,.84,1)[min(7,q)]; bl=4<=q<=6; troca(sm,"r_w_cart" if bl else "w_cart"); troca(ve,"r_do_novela" if bl else "do_novela"); troca(so,"r_so_susto" if bl else "so_susto"); troca(b_,"r_n_balcao" if bl else "n_balcao"); (troca(fb.o,"r_go_susto") if bl else None); so.location.x=-.28+.006*s_(q*2.1); pinga(L,q,.20,.87,1.58); [setattr(o,"hide_render",q>3) for o,_ in L]; fb.o.hide_render=so.hide_render=q>6; s=max(0,q-7); ve["rol"]=.012*s_(q*.16); r=ez(s/20)
        p=vl((.02,-1.15,1.36),(1.00,-1.22+.16*r,1.34),w); t=vl((.02,.9,1.27),(1.06,1.05,1.28),w); return cam(p,t,lerp(42,43,w),.05*s_(w*3.14)+.03*(1-w))
    return g
# ---------- 15 Hein?
@pl(15,0,9)
def f():   # mesmo quadro do fim da fala 1 (cena_a.py, cartorio()), agora com a cadeira virada e os dois apavorados
    i=bpy.data.images.load(TXP("w_cart"),check_existing=True); a=8.8; b=a*i.size[0]/i.size[1]; malha([(-b/2,4.6,-3.3),(b/2,4.6,-3.3),(b/2,4.6,-3.3+a),(-b/2,4.6,-3.3+a)],[(0,1,2,3)],[(0,0),(1,0),(1,1),(0,1)],mat("w_cart"))
    go=carta(T_("go_susto","co_fr"),2.46,(.53,1.0,-.12)); so=carta(T_("so_susto","co_tq"),2.32,(-.60,1.10,-.09)); fb=Fala(T_("do_orelha","do_fr"),1.46,(-.02,0,.42),15,0); he=carta("mv_he_4",1.51,(-.033,-.002,.387)); ne=carta(T_("ne_pisca","do_tq"),.60,(.27,-.22,.40),"z"); carta(T_("n_balcao","w_horta"),1.20,(0,-.40,-.12),None)
    def g(k,q):
        fb.poe(q); he.hide_render=q>2; fb.o.hide_render=q<=2; q_=max(0,q-3); j=.6*math.exp(-q_*.42)*c_(q_*1.25); fb.o.scale=(1-.035*j,1,1+.06*j); fb.o["rol"]=.02*math.exp(-q*.25)*s_(q*.9); go.location.x=.53+.006*s_(q*2.2); so.location.x=-.60+.006*s_(q*2.5); u=back_(min(1,max(0,(q-6)/8))) if q>6 else 0; ne.location.z=lerp(-.10,.60,u); e=ez(k)
        return cam(vl((-.02,-2.0,1.64),(-.02,-1.90,1.64),e),V(-.01,0,1.50),40,lerp(.02,.0,e))
    return g
# ---------- 16 assinatura
def dr16(t0,alt,x,y,z): return Fala(T_("dr_fim","dr_p_fala"),alt,(x,y,z),16,t0)
@pl(16,0,1.65)
def f():
    sala(3.4); fb=dr16(0,1.30,.02,0,.48); G=Gesto(fb.o,FIM_)
    def g(k,q): fb.poe(q); t=q/24; G.poe([.055*golpe(t,(.26,))-.05*golpe(t,(.96,),1,.4),.30*golpe(t,(.0,.96),1,.45)-.06]); return quadro(k,1.78,.222,1.62,1.36,.02,.02,9,3,-.03,0,45,-.15)
    return g
@pl(16,1.65,4.1)
def f():
    sala(3.4); fb=dr16(1.65,1.30,-.02,-.2,.48); G=Gesto(fb.o,FIM_)
    def g(k,q): fb.poe(q); t=1.65+q/24; G.poe([-.06*golpe(t,(1.70,2.22),1,.25)+.06*golpe(t,(2.62,3.48),1,.35),.26*golpe(t,(1.70,2.62,3.48),1,.35)-.05]); return quadro(k,1.78,.205,1.30,1.16,-.10,-.06,-21,-11,.045,.0,46,.10,-.2)
    return g
@pl(16,4.1,9)
def f():
    PANO[0]='w_pano1'; mundo(gira=.2); fundao(0,1); tufos([(-2.6,1.7,.7,0),(2.7,1.9,.7,1),(-3.3,3.2,.8,1),(3.6,3.4,.8,0)]); fam=carta(T_("dn_final","n_familia"),1.70,(.80,2.5,0)); sombra((.80,2.5),1.5,.6,.65); carta("n_porta",1.8,(1.02,3.0,-.02),None); cerca(3.05,1.95,8); cerca(3.05,-7.6,.12); fb=dr16(4.1,1.30,-.24,-.4,.48); G=Gesto(fb.o,FIM_)
    def g(k,q): fb.poe(q); t=4.1+q/24; G.poe([.05*golpe(t,(4.24,))+.05*golpe(t,(4.58,5.22),1,.3),.30*golpe(t,(4.24,4.58,5.22),1,.4)-.05]); fam["rol"]=.012*s_(q*.3); e=.72*out(k/.33)+.28*ez(k); H=lerp(1.22,1.50,e); l=lerp(44,33,e); d=H*l/36; z=1.78+.22*H-.5*H; x=lerp(-.20,-.03,e); return cam(V(x-.10*e,-.4-d,z+.25*e),V(x,-.4,z),l,lerp(-.02,0,e))
    return g
principal()
