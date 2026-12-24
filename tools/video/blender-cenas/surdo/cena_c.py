exec(open("comum.py").read())
# BLOCO C, falas 8 a 11. Nos planos de dentro, z=0 é o tampo da mesa. Peças zc_*: python3 prep_c.py
LEAN=1
def tem(n): return os.path.exists(D+f"tx/{n}.png")
def parede(tex,x0,x1,z0,z1,y=1.5,tom=(1,1,1),u=(0,1),v=(0,1)):
    return malha([(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1)],[(0,1,2,3)],[(u[0],v[0]),(u[1],v[0]),(u[1],v[1]),(u[0],v[1])],mat(tex,1,tom))
def coz(cx=0,h=4.2,z0=-1.55,y=1.5,tom=(1,1,1)): w=h*2/3; return parede("zc_w_coz_d" if tem("zc_w_coz_d") else "w_coz",cx-w/2,cx+w/2,z0,z0+h,y,tom)
def qd(H,zc,x=0,l=45,px=0,pz=0,ro=0):
    """quadro de altura H no plano y=0, centrado em (x,zc); px/pz deslocam só a câmera (paralaxe)"""
    d=H*l/36; return cam(V(x+px,-d,zc+pz),V(x,0,zc),l,ro)
def mola(t,f=2.6,a=5.5): return 1-math.exp(-a*max(0,t))*c_(2*math.pi*f*max(0,t))   # 0 -> 1, passa do ponto e assenta
def cor(o,c):
    for n in o.data.materials[0].node_tree.nodes:
        if n.type=="MIX_RGB": n.inputs[2].default_value=(*c,1)
def movel(tex,w,x,y,fr):
    """móvel de largura w com o tampo (fração fr da altura, a partir do pé) em z=0"""
    i=bpy.data.images.load(TXP(tex),check_existing=True); a=w*i.size[1]/i.size[0]; return carta(tex,a,(x,y,-a*fr),None)
def mesa(w=1.75,x=0,y=-.32,tex="n_mesacafe"):
    malha([(x-w,y+.03,-1.6),(x+w,y+.03,-1.6),(x+w,y+.03,-.10),(x-w,y+.03,-.10)],[(0,1,2,3)],[(0,0),(1,0),(1,1),(0,1)],mat("zc_cor",1,(.105,.028,.035))); return movel(tex,w,x,y,.60)
# ---------- 8a a caminhonete entra pela porteira e freia na nossa cara
@pl(8,0,1.9)
def f():
    PANO[0]='w_pano1'; mundo(gira=.5,chao="w_chao2"); fundao(2,1)
    malha([(-1.9,-7,.006),(1.9,-7,.006),(1.9,34,.006),(-1.9,34,.006)],[(0,1,2,3)],[(0,0),(.76,0),(.76,8.2),(0,8.2)],mat("w_chao",1,(1,1,1),True))
    yg=1.6; carta("zc_porta_e",1.7,(-1.42,yg,-.03),None); carta("zc_porta_d",1.95,(1.95,yg,-.15),None); cerca(yg+.05,2.6,9); cerca(yg+.05,-8.34,-2)
    tufos([(-2.5,.6,.7,0),(2.6,.4,.7,1),(-3.3,2.4,.8,1),(3.6,2.8,.8,0),(-2.6,5,.8,0),(2.9,5.6,.8,1)])
    PT=[carta("c_poeira",1.0,(0,9,0),"z",bool(i%2),.95) for i in range(8)]; c=carta("go_carro",1.95,(0,12,0)); sb=sombra((0,12),2.7,1.3,.9); s2=[sombra((0,12),.62,.34,1.) for _ in(0,1)]; rg=np.random.default_rng(5).random((8,3))
    def Y(t): return lerp(7.5,-.55,min(1,t/1.36)**.68) if t<1.36 else -.55
    def g(k,q):
        t=q/24; y=Y(t); f=max(0,t-1.36); an=f==0; b=math.exp(-f*5)*s_(f*17) if not an else 0
        c.location=(.02*s_(q*1.7)*an,y,.045*abs(s_(q*.95))*an); c.scale=(1+.03*b,1,1-.055*b); c["rol"]=.014*s_(q*1.2) if an else .012*b; sb.location=(0,y+.42,.012); s2[0].location=(-.80,y+.02,.014); s2[1].location=(.80,y+.02,.014)
        for i,o in enumerate(PT):
            la=-1 if i%2 else 1; u=(t*1.5+rg[i,0])%1 if an else 0; e=out(f*1.7+.12)
            if an: o.location=(la*(.45+1.0*u+.2*rg[i,1]),y+.5+2.6*u,-.12); s=.7+1.6*u
            else: o.location=(la*(.75+1.0*e*(.35+.9*rg[i,1])),y+.45+.5*rg[i,2]+.12*i,-.15+(.25+.55*rg[i,2])*e); s=1.0+1.7*e
            o.scale=(s,1,s)
        tr=.05*b; return cam(vl((.42,-4.0,.30),(.0,-4.05,.36),ez(k))+V(0,0,tr),vl((.05,0,1.05),(0,0,1.13),ez(k))+V(0,0,-tr),lerp(30,33,ez(t/1.4)),lerp(.09,-.02,ez(t/1.36))+.05*b)
    return g
# ---------- 8b a mão na orelha
@pl(8,1.9,3.15)
def f():
    coz(.1); d=carta("mv_he_0",1.192,(0,0,-.186),None); mesa(); q0=17; im=d.data.materials[0].node_tree.nodes["img"]; IM=[bpy.data.images.load(TXP(f"mv_he_{i}"),check_existing=True) for i in range(8)]
    def g(k,q):
        t=(q-q0)/24; im.image=IM[0 if q<11 else 1 if q<13 else 2 if q<15 else 3 if q<17 else 4 if q<20 else 5]
        if q<q0: d.scale=(1,1,1+(.004*s_(q*.4) if q<11 else 0)); d.location.x=-.008
        else: m=mola(t,3.0,7); d.scale=(lerp(1.02,1,m),1,lerp(.975,1,m)); d.location.x=-.008
        w=out(t/.35) if q>=q0 else 0; return qd(lerp(lerp(1.72,1.62,q/q0),1.34,w) if q<q0 or w<1 else lerp(1.34,1.30,(k-.8)/.2),lerp(.36,.46,w),.0,45,lerp(-.35,.12,ez(k)),.10,lerp(-.03,.015,w))
    return g
# ---------- 8c, 9a, 9b e 10b dividem a MESMA mesa: golpista à esquerda, produtor no meio (mesma proporção do 8b), sócio à direita, TV ligada na ponta direita
GO,SO,GA,SA=-.55,.49,1.50,1.50   # x e altura dos dois
GZ,SZ,VZ,VA=-.15,-.155,-.16,1.16
def cena_mesa():
    st=carta("sombra",.09,(.66,-.325,-.025),None); st.scale=(8.5,1,1); tv=carta("zc_tv",.50,(.66,-.33,.018),None); me=mesa(1.75,0,-.32,"zc_mesatv"); T=[(o,o.location.z) for o in (st,tv,me)]
    def treme(dz):
        for o,z in T: o.location.z=z+dz
    return treme
@pl(8,3.15,9)
def f():
    coz(0); go=carta("go_fala",GA,(GO,.28,GZ),"tudo",True); so=carta("so_ri",SA,(SO,.34,SZ),"tudo"); ve=carta("do_novela",VA,(0,0,VZ),None); tr=cena_mesa(); si=so.data.materials[0].node_tree.nodes["img"]; S0,S1=[bpy.data.images.load(TXP(n),check_existing=True) for n in("so_ri","zc_so_ri")]
    def g(k,q):
        si.image=S1 if q>=12 else S0   # troca com os dedos escondidos atrás do produtor
        t=q/24; a=mola(t+.04,1.7,7); b=mola(t-.29,1.7,8) if t>.29 else 0; j=t-.44; w=math.exp(-j*6)*s_(j*42) if j>0 else 0; r=ez((t-.75)*4)
        go.location.x=lerp(-1.6,GO,a); so.location.x=lerp(1.75,SO,b); go["rol"]=.10*(1-a)+.02*s_(q*.28)*min(1,t); so["rol"]=0; so.scale=(1,1,1+.014*s_(q*1.24)*r); so.location.z=SZ-.02*w
        tr(.018*w); ve.location.z=VZ+.014*w; ve.scale=(1,1,1+.005*s_(q*.3)); return qd(lerp(2.42,2.34,ez(k)),lerp(.60,.61,k)+.008*w,0,42,lerp(.14,-.08,ez(k)),.08,0)
    return g
# ---------- 9a "O velho tá surdo!": aponta com o polegar, inclina-se para o sócio, e o sócio ri no sobe e desce
@pl(9,0,1.42)
def f():
    coz(0); fb=Fala("go_fala",GA,(GO,.28,GZ),9,0,giro="tudo",espelho=True); so=carta("zc_so_ri",SA,(SO,.34,SZ),"tudo"); ve=carta("do_novela",VA,(0,0,VZ),None); tr=cena_mesa(); go=fb.o
    def g(k,q):
        fb.poe(q); t=q/24; i=mola(t-.06,2.0,6) if t>.06 else 0; u=mola(t-.62,2.2,6) if t>.62 else 0; go.location=(GO+.02*i+.02*u,.28,GZ+.13*i-.03*u); go["rol"]=LEAN*(.05*i+.05*u)+.010*s_(q*.5)
        r=ez((t-.66)*5); h=abs(s_(q*.60)); so.location.z=SZ+.030*h*r; so["rol"]=0; so.scale=(1,1,1-.025*r*(1-h)); tr(-.006*r*(1-h)); ve.scale=(1,1,1+.006*s_(q*.35))
        return qd(lerp(2.34,2.28,ez(k)),lerp(.61,.63,ez(k*2)),0,42,lerp(-.08,.08,k),.08,0)
    return g
# ---------- 9b "Amanhã eu vendo tudo pro Osmar": mesmos lugares, câmera mais perto; em "Osmar" o foco passa do golpista para o produtor, que pisca
@pl(9,1.42,9)
def f():
    coz(0); fb=Fala("go_fala",GA,(GO,.28,GZ),9,1.42,giro=None); fb.o.hide_render=True; so=carta("so_ri",SA,(.83,.34,SZ),None)
    IG=lambda n:bpy.data.images.load(TXP(n),check_existing=True)
    def folga(n,alt,pos,esp=False):   # carta com margem para o desfoque, sem mudar o tamanho do desenho
        h=IG(n).size[1]; e=alt/(h-60); return carta(n,h*e,(pos[0],pos[1],pos[2]-30*e),None,esp)
    go=folga("zc_f_go_fala_X_0",GA,(GO,.28,GZ),True); ve=folga("zc_f_do_novela_4",VA,(0,0,VZ)); vz=ve.location.z; cena_mesa(); ig=go.data.materials[0].node_tree.nodes["img"]; iv=ve.data.materials[0].node_tree.nodes["img"]; gz=go.location.z
    def g(k,q):
        fb.poe(q); t=q/24+1.42; e=ez(k); n=max(0,min(4,q-24)); b=os.path.basename(fb.im.image.filepath)[:-4]; ig.image=IG(f"zc_f_{b}_{n}")
        pis=q>=30; iv.image=IG(f"zc_f_do_orelha_0" if pis else f"zc_f_do_novela_{4-n}"); go.scale=(1,1,1+.006*s_(q*.45)); go.location.x=GO+.10+.010*s_(q*.23); go.location.z=gz+.008*s_(q*.33); ve.scale=(1,1,1+.005*s_(q*.3)); so.scale=(1,1,1+.006*s_(q*.4))
        return qd(lerp(1.90,1.72,e),lerp(.66,.685,e),-.13,45,lerp(-.03,.03,e),.05,0)
    return g
# ---------- 10a "Novela?"
@pl(10,0,1.2)
def f():
    coz(.2,3.6,-1.2); fb=Fala("do_novela",1.16,(0,0,-.42),10,0,giro=None)
    def g(k,q): fb.poe(q); t=q/24; m=mola(t,2.2,6); fb.o.location.z=lerp(-.50,-.42,m); return qd(lerp(1.02,.90,ez(k)),lerp(.30,.32,k),0,50,lerp(.12,-.05,k),.0,lerp(.04,0,ez(k)))
    return g
# ---------- 10b "Eu gosto!": a câmera abre para a TV que já estava na mesa; a neta surge atrás dela; o golpista, na beirada, acreditou
@pl(10,1.2,9)
def f():
    coz(0); go=carta("go_fala",GA,(-.36,.28,GZ),"tudo",True); ne=carta("ne_ri",.86,(.665,.16,-.6),None); fb=Fala("do_novela",VA,(0,.0,VZ),10,1.2,giro=None); cena_mesa()
    def g(k,q):
        fb.poe(q); t=q/24; f=.5+.5*s_(q*.9)*s_(q*.37+1); f=.35+.65*f; cor(fb.o,(1-.07*f,1-.02*f,1+.05*f)); go["rol"]=.05+.02*s_(q*.42); go.location.z=GZ+.05-.02*abs(s_(q*.42))
        s=mola(t-.34,2.0,8) if t>.34 else 0; ne.location.z=lerp(-.62,.10,s); ne.location.x=.665+.006*s_(q*1.9)*(t>.7)
        return qd(lerp(2.16,2.28,out(k*1.6)),lerp(.58,.60,k),.24,42,lerp(-.06,.08,ez(k)),.08,0)
    return g
# ---------- 11a o carimbo desce
@pl(11,0,1.55)
def f():
    w=4.2*2/3; parede("zc_w_escr_d" if tem("zc_w_escr_d") else "w_escr",-w/2,w/2,-1.5,2.7); d=carta("dr_carimbo",1.18,(0,0,-.16),None); movel("n_mesaesc",1.75,0,-.32,.62)
    def g(k,q): e=ez((q-6)/14); z=max(0,(q-28)/9); d.location.z=lerp(-.16,-.11,e)-.10*z*z; d["rol"]=0; d.scale=(1,1,lerp(1,1.03,e)-.04*z*z); return qd(lerp(2.14,1.98,ez(k)),lerp(.47,.52,ez(k)),0,42,lerp(.30,-.05,ez(k)),.10,lerp(.03,0,ez(k)))
    return g
# ---------- 11b CANCELADA, de cima
@pl(11,1.55,2.7)
def f():
    chata("b_estr",26,(0,0,-.05),1.57,1,(.42,.28,.26)); chata("w_mesa",8.2,(.57,0,-.02)); a=chata("p_proc",1.9,(0,0,.02),.03); b=chata("p_proc_c",1.9,(0,0,.02),.03); so=sombra((.12,-.12),2.5,3.1,.55); so.location.z=.005; m=chata("zc_mao",2.5,(0,0,.3)); sm=sombra((.2,-.3),2.0,2.0,.5)
    def g(k,q):
        l=ez((q-3)/4); u=max(0,q-5)/9; u=min(1,u); u=u*u*(3-2*u); a.hide_render=q>=4; b.hide_render=q<4   # aperta 3 quadros, sobe, só então sai de lado
        m.location=(.28+2.9*u,-.90-2.9*u,.06+.55*l+.5*u); m.rotation_euler=(0,0,.24-.5*u); sm.location=(.45+.25*l+3.1*u,-1.1-.25*l-3.1*u,.03); sm.scale=(1+.5*u,1+.5*u,1)
        tr=.05*math.exp(-q*.32)*s_(q*2.5); e=out(k); return cam(vl((.25,-1.6,3.9),(0,-.35,3.85),e)+V(tr,tr+.17,0),V(0,.05,0),lerp(35,41,e),lerp(-.10,-.02,e)+tr*.4)
    return g
# ---------- 11c tela dividida na diagonal
@pl(11,2.7,9)
def f():
    # plano da frente (y=0) com H=2: x de -.5625 a .5625, z de -1 a 1
    w=3.2*2/3; parede("zc_w_escr_d" if tem("zc_w_escr_d") else "w_escr",-w/2-.1,w/2-.1,-1.5,1.7,.6); d=carta("dr_tel",1.25,(-.16,.3,-.60),None); mv=movel("n_mesaesc",1.75,-.1,.2,.62); mv.location.z-=.50
    za,zb=-.24,.24; X=1.6; L=lambda x:lerp(za,zb,(x+.5625)/1.125); T="zc_zc_mercado_d" if tem("zc_zc_mercado_d") else ("zc_mercado" if tem("zc_mercado") else "w_salao")
    uv=lambda x,z:((x+.8)/1.6,(z+1.55)/2.4); pt=[(-X,-1.4),(X,-1.4),(X,L(X)),(-X,L(-X))]; pn=malha([(x,.1,z) for x,z in pt],[(0,1,2,3)],[uv(*p) for p in pt],mat(T,1,(1,1,1),True)); h=.016; fx=malha([(-X,.09,L(-X)-h),(X,.09,L(X)-h),(X,.09,L(X)+h),(-X,.09,L(-X)+h)],[(0,1,2,3)],[(0,0),(1,0),(1,1),(0,1)],mat("zc_cor",1,(1,.80,.12)))
    o=carta("n_osmar",1.10,(.17,0,-1.08),None)
    def g(k,q):
        t=q/24+2.7; j=t-3.14; s=mola((q+.6)/24,1.7,12); D_=(1-s)*.86; dx,dz=.393*D_,-.920*D_; pn.location=(dx,0,dz); fx.location=pn.location; o.location.x=.17+dx; p=mola(j,3.2,7) if j>=0 else 0; o.scale=(lerp(1,1.06,p),1,lerp(1,1.07,p)) if j>=0 else (1,1,1); o["rol"]=0; o.location.z=-1.08+dz; d.location.z=-.60+.006*s_(q*.4); tr=.018*math.exp(-j*8)*s_(j*60) if j>=0 else 0
        return qd(lerp(2.03,1.95,k),0,tr,60,0,0,0)
    return g
principal()
