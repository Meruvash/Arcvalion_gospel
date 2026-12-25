exec(open("comum3.py").read()); exec(open("campo.py").read())
# BLOCO B: falas 10 a 21 e 23. O interrogatório do espantalho.
tem=lambda n:os.path.exists(D+f"tx/{n}.png")
def T_(n,*sub):
    for x in (n,*sub):
        if tem(x):
            if x!=n: print("FALTA",n,flush=True)
            return x
IMG=lambda n:bpy.data.images.load(D+f"tx/{n}.png",check_existing=True)
def quadro(k,zt,mt,H0,H1,x0,x1,az0=0,az1=0,ro0=0,ro1=0,l=45,low=0,y=0,lin=.2):
    """zt = altura do topo da cabeça; mt = fração do quadro acima dela; H = metros visíveis na vertical; az>0 = câmera à direita"""
    e=ez(k)*(1-lin)+k*lin; H=lerp(H0,H1,e); d=H*l/36; zc=zt+mt*H-.5*H; a=math.radians(lerp(az0,az1,e)); x=lerp(x0,x1,e); return cam(V(x+d*s_(a),y-d*c_(a),zc+low*(1-e)),V(x,y,zc),l,lerp(ro0,ro1,e))
_sm=lambda t:(lambda u:u*u*(3-2*u))(np.clip(t,0,1))
def cab(y0,y1,x0=None,x1=None):
    """cabeça rígida: gira inteira (peso 1 até o queixo, y0) e só o pescoço cede (até y1); x0..x1 = vão livre entre a mão erguida e a nuca"""
    return lambda X,Y:_sm((y1-Y)/(y1-y0))*(1 if x0 is None else _sm((X-x0)/(x1-x0)))
def mao_dedo(X,Y): return _sm((750-Y)/100)*_sm((np.where(Y<430,314,350)-X)/np.where(Y<430,38,42))   # só mão e dedo, em volta do punho: não encosta na cabeça
class Gesto:
    """gira de leve partes do desenho em volta da junta, com passagem macia: R = [(centro, raio x, raio y, junta)] em pixels"""
    def __init__(s,o,regs,nx=80,ny=112):
        i=o.data.materials[0].node_tree.nodes["img"].image; W,H=i.size; c=np.array([v.co[:] for v in o.data.vertices]); x0,z0,x1,z1=c[:,0].min(),c[:,2].min(),c[:,0].max(),c[:,2].max(); X,Y=np.meshgrid(np.linspace(0,W,nx+1),np.linspace(0,H,ny+1)); s.X,s.Y=X.ravel(),Y.ravel(); s.e=(x1-x0)/W; s.x0,s.z1=x0,z1; m=o.data.materials[0]; me=bpy.data.meshes.new("g"); w=nx+1
        me.from_pydata([(0,0,0)]*len(s.X),[],[((j+1)*w+k,(j+1)*w+k+1,j*w+k+1,j*w+k) for j in range(ny) for k in range(nx)]); u=me.uv_layers.new(); L=np.zeros(len(me.loops),np.int32); me.loops.foreach_get("vertex_index",L); u.data.foreach_set("uv",np.stack([s.X[L]/W,1-s.Y[L]/H],1).astype(np.float32).ravel()); me.materials.append(m); o.data=me; s.me=me; s.P=[]
        for R_ in regs:
            if callable(R_[0]): s.P.append((R_[0](s.X,s.Y),R_[1])); continue
            (cx,cy),rx,ry,j=R_; d=np.sqrt(((s.X-cx)/rx)**2+((s.Y-cy)/ry)**2); t=np.clip((1.45-d)/.75,0,1); s.P.append((t*t*(3-2*t),j))
        s.poe([0]*len(regs))
    def poe(s,angs):
        """ângulo > 0 = horário na tela"""
        dx=np.zeros_like(s.X); dy=dx.copy()
        for a,(w,(jx,jy)) in zip(angs,s.P): x,y=s.X-jx,s.Y-jy; dx=dx+w*(x*c_(a)-y*s_(a)-x); dy=dy+w*(x*s_(a)+y*c_(a)-y)
        s.me.vertices.foreach_set("co",np.stack([s.x0+(s.X+dx)*s.e,0*dx,s.z1-(s.Y+dy)*s.e],1).astype(np.float32).ravel()); s.me.update()
def golpe(t,W,a=1,d=.16):
    v=0
    for w in W: x=t-w+.06; v=max(v,(ez(x/.12) if x<.12 else math.exp(-(x-.12)/d/1.6)) if x>0 else 0)
    return a*v
def mola(t,f=2.2,a=6.): return 1-math.exp(-a*max(0,t))*c_(2*math.pi*f*max(0,t))
OLHA_=[(cab(198,262),(225,215))]
DEDO_=[(cab(450,590,276,314),(500,440)),(mao_dedo,(190,690))]
ABRE_=[(cab(390,530),(600,400)),((120,740),230,200,(330,930))]
FINAL_=[(cab(440,580),(510,450)),((838,1080),200,170,(980,1230))]
ES_=[((500,250),260,220,(500,410))]
# ---------- lugares fixos do contrato
EX,EY=.55,.6; DX,DY=-.60,.1; OX,OY=-1.35,.9; AX,AY=-.15,3.0
def pe(x,y,w=.9,h=.35,op=.7): return sombra((x+.10,y-.03),w,h,op)
def espantalho(n,f=None,t0=0,sub=("es_rega_5","f_es"),**k):
    """todas as poses têm a mesma largura e o mesmo pé do f_es: a altura sai da proporção da imagem"""
    n=T_(n,*sub); w,h=IMG(n).size; a=1.75*h/1399*1013/w if abs(w-1013)<40 else 1.75
    if f: o=Fala(n,a,(EX,EY,0),f,t0,**k)
    else: o=carta(n,a,(EX,EY,0),**k)
    pe(EX,EY,1.2,.42,.75); return o
def doutor(f=None,t0=0,x=DX,y=DY):
    n=T_("dr_olha","dr_fr"); pe(x,y); return Fala(n,1.80,(x,y,0),f,t0) if f else carta(n,1.80,(x,y,0))
def produtor(n="do_ue",x=OX,y=OY): pe(x,y); return carta(T_(n,"do_fr"),1.80 if n=="do_ue" else 1.75,(x,y,0))
def agronoma(mede=True,x=-.08):
    if mede: o=carta(T_("ag_mede","f_ag"),1.16 if tem("ag_mede") else 1.68,(AX,AY,0)); sombra((AX+.1,AY-.03),1.2,.3,.7)
    else: o=carta("f_ag",1.68,(x,.95,0)); sombra((x+.10,.91),.8,.3,.7)
    return o
def poca(op=.5):
    """chão molhado debaixo do espantalho"""
    a=sombra((EX-.12,EY-.22),1.5,.75,op); b=sombra((EX+.12,EY-.12),1.1,.5,op); a.location.z=.008; b.location.z=.009; return a,b
class Pingos:
    """gotas que caem do chapéu, da travessa e das mangas e batem no chão"""
    B=((-.27,1.40),(.24,1.42),(-.12,1.44),(-.50,1.06),(.52,1.02),(-.36,.72),(.30,.62),(.05,.58),(-.22,.55),(.40,1.05))
    def __init__(s,n=10,seed=2,alt=.050,x=EX,y=EY): 
        import random; r=random.Random(seed); s.x,s.y=x,y; s.L=[(carta("d_gota",alt*r.uniform(.8,1.15),(0,0,-9),"z"),*s.B[i%10],r.random(),r.uniform(20,30)) for i in range(n)]
    def poe(s,q,f=1):
        for i,(o,x,z,fa,T) in enumerate(s.L):
            t=((q/T+fa)%1)*T/24; c=.16   # primeiro incha, depois cai
            zz=z if t<c else z-4.2*(t-c)**2; o.location=(s.x+x,s.y-.04,zz-.05 if f and zz>.05 else -9); e=min(1,t/c); o.scale=(e*(1 if t<c else .85),1,e*(1 if t<c else 1.15))
class Jorro:
    """respingo: gotas saindo da aba do chapéu para os lados, em parábola"""
    def __init__(s,n=26,seed=5,alt=.055):
        import random; r=random.Random(seed); s.L=[(carta("d_gota",alt*r.uniform(.6,1.2),(0,0,-9),"z"),r.uniform(-.26,.26),r.uniform(.25,1.0),r.uniform(.1,.95),r.random(),r.uniform(12,17)) for _ in range(n)]
    def poe(s,q,f=1,x0=EX,z0=1.60):
        for o,x,vx,vz,fa,T in s.L:
            t=q/T-fa
            if t<0 or f<=0: o.location.z=-9; continue
            u=(t%1)*T/24; vx=vx*(1 if x>0 else -1); z=z0+vz*u-3.6*u*u; o.location=(x0+x+vx*u,EY-.05,z); o.scale=(f,1,f); o["rol"]=math.atan2(-vx,abs(vz-7.2*u)+.3)*.8
def lata():
    """o regador vazio que ele largou, caído no chão ao lado da cruz"""
    if tem("cb_regador"): sombra((EX-.46,EY-.32),.55,.2,.7); return carta("cb_regador",.26,(EX-.50,EY-.30,-.01))
# ---------- 10 "Choveu aqui?": do espantalho (fala 9) a câmera corre e revela o Dr., que já estava ali
@pl(10,0,9)
def f():
    L=campo("dia"); es=espantalho("f_es"); dr=doutor(10,0); G=Gesto(dr.o,OLHA_); do=produtor(); ag=agronoma()
    def g(k,q):
        venta(L,q); dr.poe(q); t=q/24; G.poe([-.05*golpe(t,(.12,),1,.3)+.05*golpe(t,(.50,),1,.4)]); e=ez(t/.42); es["rol"]=.02*s_(q*.8)*math.exp(-q*.1)
        H=lerp(2.15,1.62,e)-.10*k; x=lerp(.50,-.60,e); l=42; d=H*l/36; a=math.radians(lerp(-4,12,e)); y=lerp(EY,DY,e); z=1.80+lerp(.13,.20,e)*H-.5*H; return cam(V(x+d*s_(a),y-d*c_(a),z),V(x,y,z),l,.05*s_(e*3.14))
    return g
# ---------- 11 "Muito!"
@pl(11,0,9)
def f():
    L=campo("dia"); agronoma(); fb=espantalho("f_es",11,0); G=Gesto(fb.o,ES_)
    def g(k,q): venta(L,q); fb.poe(q); t=q/24; w=golpe(t,(.24,),1,.35); G.poe([.10*golpe(t,(.24,),1,.2)-.07*golpe(t,(.52,),1,.3)]); fb.o.scale=(1-.012*w,1,fb.o.scale[2]+.022*w); fb.o["rol"]=.012*s_(q*.7)*w; return quadro(out(k),1.75,.115,1.66,1.42,EX-.03,EX,-25,-23,.0,.0,45,-.12,EY)
    return g
# ---------- 12 "Quando?"
@pl(12,0,9)
def f():
    L=campo("dia"); dr=doutor(12,0); G=Gesto(dr.o,OLHA_); produtor()
    def g(k,q): venta(L,q); dr.poe(q); t=q/24; G.poe([.06*golpe(t,(.10,),1,.5)]); return quadro(k,1.80,.20,1.06,.96,DX+.02,DX+.03,10,8,0,0,50,0,DY)
    return g
# ---------- 13 a pausa do regador: um plano só
@pl(13,0,9)
def f():
    L=campo("dia"); ag=carta("ag_mede",1.16,(.70,AY,0),tom=(.93,.89,.88)); sombra((.80,AY-.03),1.2,.3,.7)   # a agrônoma continua lá atrás, medindo, entre os dois
    dx,dy=-.45,.12; pe(dx,dy); n=T_("dr_olha","dr_fr"); dr=carta(n,1.80,(dx,dy,0)); GD=Gesto(dr,OLHA_); idr=dr.data.materials[0].node_tree.nodes["img"]
    fb=Fala("f_es",1.75,(EX,EY,0),13,0); G0=Gesto(fb.o,ES_)
    es=carta("cb13/31",1.75*1537/1399,(EX,EY,0),ax=926.5/1433); G1=Gesto(es,[((920,388),260,220,(920,548))]); im=es.data.materials[0].node_tree.nodes["img"]   # quadros prontos do braço: prep_b13.py
    pe(EX,EY,1.2,.42,.75); a0,b0=poca(.55); J=Jorro(); pg=Pingos(10); F1,F2,F3,F4,F5=31,41,54,62,77
    def g(k,q):
        venta(L,q); fb.poe(q); t=q/24; m=q>=27; fb.o.hide_render=m; es.hide_render=not m
        cab=.09*golpe(t,(.20,),1,.2)-.07*golpe(t,(.62,),1,.25)            # fala
        if q>=F1: cab=-.04*ez((q-F1)/5)+.05*ez((q-F4-1)/3)+(.02*s_(q*1.9) if F4<=q<F5 else 0)-.05*ez((q-F5)/5)
        G0.poe([cab]); s=0
        if m: im.image=IMG(f"cb13/{min(86,q):02d}"); G1.poe([cab])
        for c in (F1,F2,F3+2,F4,F5+3): s=max(s,math.exp(-(q-c)*.5) if q>=c else 0)
        es.scale=(1+.012*s,1,1-.018*s); fb.o["rol"]=es["rol"]=.004*s_(q*.4)+(.010*s_(q*1.7) if F4<=q<F5 else 0)
        # o Dr.: baixa os olhos para a terra seca, olha para ele, acompanha o regador e pisca
        baixo=ez((q-22)/6)*(1-ez((q-40)/6)); GD.poe([.38*baixo-.07*ez((q-F3)/7)+.05*ez((q-F5)/6)]); idr.image=IMG("b/dr_olha_X"+("p" if 26<=q<42 or 70<=q<73 else "")) if tem("b/dr_olha_Xp") else idr.image; dr["rol"]=.02*baixo; dr.scale=(1,1,1+.003*s_(q*.2))
        w=ez((q-F4-9)/10)
        for o,z in((a0,.008),(b0,.009)): o.scale=(.3+.7*w,.3+.7*w,1); o.location.z=z if q>F4+9 else -3
        J.poe(q-F4-2,1 if F4+2<=q<F5+6 else 0); pg.poe(q,q>F4+12)
        return quadro(k,1.80,.20,3.06,2.88,.115,.10,-15,-14,0,0,45,0,EY-.25,1.)
    return g
# ---------- 15 "E a safra, cadê?": o Dr. na frente, o espantalho pingando atrás dele
@pl(15,0,9)
def f():
    L=campo("dia"); dr=doutor(15,0); G=Gesto(dr.o,OLHA_); es=espantalho("es_rega_5"); GE=Gesto(es,ES_); poca(); pg=Pingos()
    def g(k,q): venta(L,q); dr.poe(q); pg.poe(q+40); t=q/24; G.poe([-.06*golpe(t,(.26,),1,.3)+.07*golpe(t,(.64,),1,.4)]); GE.poe([.05*golpe(t,(.72,),1,.4)]); return quadro(k,1.80,.20,1.76,1.66,-.22,-.21,-24,-23,0,0,40,0,DY)
    return g
# ---------- 16 "A chuva levou!"
@pl(16,0,9)
def f():
    L=campo("dia"); agronoma(); fb=espantalho("es_molhado",16,0); G=Gesto(fb.o,ES_); poca(); pg=Pingos(); J=Jorro(14,8,.05)
    def g(k,q):
        venta(L,q); fb.poe(q); pg.poe(q); t=q/24; w=golpe(t,(.78,),1,.35); G.poe([-.07*golpe(t,(.34,),1,.3)+.12*w-.05*ez((t-1.35)/.2)]); fb.o.scale=(1-.015*w,1,fb.o.scale[2]+.025*w); J.poe(q-19,1 if 19<=q<34 else 0); return quadro(k,1.75,.115,1.72,1.40,EX-.04,EX-.02,10,4,0,0,45,-.08,EY)
    return g
# ---------- 17a "Então a safra se perdeu."
@pl(17,0,1.25)
def f():
    L=campo("dia"); dr=doutor(17,0); G=Gesto(dr.o,OLHA_); produtor()
    def g(k,q): venta(L,q); dr.poe(q); t=q/24; G.poe([.05*golpe(t,(.27,),1,.3)+.10*golpe(t,(.72,),1,.6)]); return quadro(k,1.80,.20,1.22,1.08,DX,DX+.02,14,9,0,0,48,0,DY)
    return g
# ---------- 17b "E a agrônoma já mediu": ela mostra o laudo
@pl(17,1.25,2.12)
def f():
    L=campo("dia"); ag=carta(T_("cb_ag_laudo","ag_laudo","f_ag"),1.02,(AX,.6,.67)); G=Gesto(ag,[((500,240),260,260,(510,460))])
    def g(k,q):
        venta(L,q+30); u=out((q+1)/7); ag.location.z=lerp(.44,.67,u); ag["rol"]=.03*(1-u); G.poe([.03*golpe(q/24,(.40,),1,.4)]); return quadro(k,1.69,.135,1.09,1.03,AX+.005,AX+.005,-10,-6,0,0,46,0,.6)
    return g
MEDO_=ES_+[((400,455),105,130,(255,570))]
BRADA_=ES_+[((360,522),115,100,(195,590))]
MOLH_=ES_+[((160,1080),240,330,(270,520))]
# ---------- 17c ele percebe o que falou
@pl(17,2.12,9)
def f():
    L=campo("dia"); es=espantalho("es_molhado"); em=espantalho("es_medo"); G1=Gesto(es,MOLH_); G2=Gesto(em,MEDO_); poca(); pg=Pingos(); q1=6
    def g(k,q):
        venta(L,q+51); pg.poe(q+20); es.hide_render=q>=q1; em.hide_render=q<q1; a=ez((q-2)/4); G1.poe([.05*a,-.25*a]); es.scale=(1+.012*a,1,1-.02*a); v=max(0,q-q1); s=math.exp(-v*.32)*c_(v*.95); em.scale=(1-.025*s,1,1+.035*s) if q>=q1 else (1,1,1); em.location.x=EX+.005*s_(q*2.3); G2.poe([.05*s,-.12*(1-ez((q-q1+1)/6))])
        return quadro(out(k*1.5),1.75,.115,1.34,1.10,EX-.02,EX-.01,-12,-8,0,0,45,0,EY,.0)
    return g
# ---------- 18a "Mas quem decide"
@pl(18,0,1.36)
def f():
    L=campo("dia"); fb=espantalho("es_brada",18,0,("es_molhado","es_rega_5","f_es")); G=Gesto(fb.o,BRADA_); poca(); lata(); pg=Pingos(); J=Jorro(16,11,.05)
    def g(k,q): venta(L,q); fb.poe(q); pg.poe(q+9); t=q/24; w=golpe(t,(.12,.72),1,.3); G.poe([.09*golpe(t,(.14,.46,.74),1,.2)-.03,.12*golpe(t,(.46,.74),1,.2)-.28*(1-ez((q+1)/5))]); fb.o.scale=(1+.02*w,1,fb.o.scale[2]+.02*w); J.poe(q-1,1 if q<13 else 0); return quadro(out(k),1.75,.12,1.52,1.30,EX-.02,EX,-9,-5,.035,.02,42,-.16,EY)
    return g
# ---------- 18b "sou eu!": o plano abre e mostra o chefe pendurado num pau, com todo mundo olhando
@pl(18,1.36,9)
def f():
    L=campo("dia"); produtor("do_fr"); agronoma(False,-.42); dr=doutor(); GD=Gesto(dr,OLHA_); fb=espantalho("es_brada",18,1.36,("es_molhado","es_rega_5","f_es")); G=Gesto(fb.o,BRADA_); poca(); lata(); pg=Pingos()
    def g(k,q): venta(L,q); fb.poe(q); pg.poe(q+42); t=1.36+q/24; w=golpe(t,(1.88,),1,.3); G.poe([.07*golpe(t,(1.48,1.88),1,.2),.20*golpe(t,(1.48,1.88),1,.2)]); fb.o["rol"]=.035*w*c_((t-1.88)*22); fb.o.scale=(1,1,1+.03*w); GD.poe([.05]); return quadro(out(k),1.75,.235,3.26,3.52,.01,.01,10,11,0,0,42,0,EY-.2)
    return g
# ---------- 19a "Não é, não. O STJ já decidiu:"
def busto(n,alt,f,t0,R,x=DX,y=DY): n=T_(n,"dr_olha"); fb=Fala(n,alt,(x,y,1.80-alt),f,t0); return fb,Gesto(fb.o,R)
@pl(19,0,2.0)
def f():
    L=campo("dia"); produtor("do_fr"); fb,G=busto("dr_dedo",.86,19,0,DEDO_)   # o dedo diz "não" a partir do punho
    def g(k,q): venta(L,q); fb.poe(q); t=q/24; n=.05*s_((t-.02)*21)*ez(t/.08)*(1-ez((t-.42)/.15)); G.poe([.035*golpe(t,(.82,1.52),1,.3)+n*.7,-.05+.065*s_((t-.02)*15)*ez(t/.08)*(1-ez((t-.62)/.2))+.08*golpe(t,(.82,1.52),1,.25)]); return quadro(k,1.80,.215,1.08,1.0,DX+.02,DX+.02,12,8,0,0,48,0,DY)
    return g
# ---------- 19b "alongar a dívida rural é direito do produtor": o produtor, atrás do Dr., ergue a cabeça
@pl(19,2.0,4.2)
def f():
    L=campo("dia"); pe(-1.10,.62); do=carta(T_("do_fr","do_ue"),1.75,(-1.10,.62,0));   # a agrônoma fica toda escondida atrás do Dr. neste ângulo
    fb=doutor(19,2.0); G=Gesto(fb.o,OLHA_)
    def g(k,q): venta(L,q); fb.poe(q); t=2+q/24; G.poe([.05*golpe(t,(2.14,2.60,3.34),1,.3)]); p=ez((t-3.60)/.22); do.scale=(1+.012*p,1,1+.028*p+.003*s_(q*.25)); return quadro(k,1.80,.215,1.66,1.58,-.79,-.78,-10,-11,0,0,42,0,.3)
    return g
# ---------- 19c + 20: "não favor do banco" murcha o espantalho; "Qualquer produtor?" sai do mesmo plano
def medo(l,t0,q0):
    def f():
        L=campo("dia"); agronoma(False); eb=None
        if l==19: eb=espantalho("es_brada",sub=("es_molhado","es_rega_5","f_es")); GB=Gesto(eb,BRADA_)
        fb=espantalho("es_medo",20,0) if l==20 else None; em=fb.o if fb else espantalho("es_medo"); G=Gesto(em,MEDO_); poca(); lata(); pg=Pingos(); N=60.
        def g(k,q):
            Q=q+q0; t=q/24; venta(L,q+100); pg.poe(Q); tr=.004*s_(Q*2.2)
            if fb: fb.poe(q)
            if eb: tr_=8; eb.hide_render=q>=tr_; em.hide_render=q<tr_; u=ez((q-2)/6); GB.poe([.05*u,.25*u]); eb.scale=(1+.01*u,1,1-.03*u)
            v=max(0,Q-8); s=math.exp(-v*.22)*c_(v*.7); em.scale=(1+.03*s,1,(em.scale[2] if fb else 1)-.03*s); em.location.x=EX+tr
            G.poe([(-.07*golpe(t,(.08,),1,.4)+.09*golpe(t,(.74,),1,.5)) if fb else .03*s,.02*s_(Q*2.6)-(0 if fb else .14*(1-ez((Q-7)/6)))]); return quadro(Q/N,1.75,.125,1.56,1.26,EX-.02,EX-.01,-25,-24,0,0,45,.10,EY,.5)
        return g
    return f
P.setdefault(19,[]).append((4.2,9,medo(19,4.2,0))); P[20]=[(0,9,medo(20,0,24))]
# ---------- 21a "O que prova a perda"
@pl(21,0,1.0)
def f():
    L=campo("dia"); produtor("do_fr"); fb,G=busto("dr_abre",.86,21,0,ABRE_)
    def g(k,q): venta(L,q); fb.poe(q); t=q/24; G.poe([.04*golpe(t,(.30,.70),1,.3),.10-.20*ez((t-.05)/.35)+.06*golpe(t,(.70,),1,.3)]); return quadro(k,1.80,.215,1.09,1.05,DX-.05,DX-.05,9,12,0,0,46,0,DY)
    return g
# ---------- 21b o Dr. passa a palavra: o produtor sai de trás dele, sempre à frente da cruz, e estende a pasta; o espantalho recua
@pl(21,1.0,9)
def f():
    L=campo("dia"); em=espantalho("es_medo"); GE=Gesto(em,MEDO_); poca(); lata(); pg=Pingos(); pe(-.50,.0); dr=Fala("dr_olha",1.80,(-.50,.0,0),21,1.0); GD=Gesto(dr.o,OLHA_); a=.95*IMG("cb_do_entrega").size[1]/1453; do=carta("cb_do_entrega",a,(0,.3,0)); sb=sombra((0,.3),.9,.35,.7)
    def g(k,q):
        venta(L,q+24); pg.poe(q+30); dr.poe(q); t=q/24; e=ez(t/.70)*.6+out(t/.70)*.4; p=ez((t-.72)/.28); y=.22-.06*p; x=lerp(-.66,.0,e); do.location=(x,y,1.75-a+.016*abs(s_(q*.42))*(1-e)); sb.location=(x+.05,y-.03,.012); do["rol"]=.03*s_(q*.42)*(1-e)+.02*p; do.scale=(1+.03*p,1,1+.03*p+.004*s_(q*.2))
        GD.poe([.05*golpe(1+t,(1.10,1.90,2.50),1,.3)]); r=ez((t-.76)/.25); em.location.x=EX+.02*r+.004*s_(q*2.1); em["rol"]=.03*r; GE.poe([.09*r,.03*s_(q*2.4)]); return quadro(k,1.80,.235,1.93,1.86,-.025,-.025,-20,-19,0,0,42,0,.25)
    return g
# ---------- 23 para a câmera, com o espantalho ainda preso ao fundo
def fim(t0,H0,H1,x0,x1,a0,a1,mt=.215):
    def f():
        L=campo("dia"); em=espantalho("es_medo"); GE=Gesto(em,MEDO_); lata(); poca(); pg=Pingos(); n=T_("dr_final","dr_fr"); fb=Fala(n,.90 if n=="dr_final" else 1.8,(-.30,-.9,.90 if n=="dr_final" else 0),23,t0); G=Gesto(fb.o,FINAL_)
        def g(k,q):
            venta(L,q+int(t0*24)); fb.poe(q); pg.poe(q+int(t0*24)); t=t0+q/24; G.poe([.03*golpe(t,(.05,1.28,2.52,4.16),1,.3)-.03*golpe(t,(.44,1.64,3.76),1,.3),.16*golpe(t,(.45,1.0,1.66,2.55,3.20,3.78,4.2),1,.3)-.06]); u=golpe(t,(4.30,),1,.5); em["rol"]=.02*s_(q*.23); em.scale=(1-.02*u,1,1+.03*u); GE.poe([.04*s_(q*.23+1),.03*s_(q*1.9)]); return quadro(k,1.80,mt,H0,H1,x0,x1,a0,a1,0,0,42,0,-.9)
        return g
    return f
P[23]=[(0,9,fim(0,1.145,1.03,-.13,-.155,-8,-15))]
principal()
