exec(open("comum.py").read())
# BLOCO B: falas 5 a 7, o plano do advogado
def parede(tex,y,w,x=0,z=0,esp=False,tom=(1,1,1)):
    """parede pintada atrás da ação (x,z = centro)"""
    i=bpy.data.images.load(TXP(tex),check_existing=True); h=w*i.size[1]/i.size[0]; u=[(0,0),(1,0),(1,1),(0,1)]; u=[(1-a,b) for a,b in u] if esp else u
    return malha([(x-w/2,y,z-h/2),(x+w/2,y,z-h/2),(x+w/2,y,z+h/2),(x-w/2,y,z+h/2)],[(0,1,2,3)],u,mat(tex,1,tom))
def olha(topo,H,x=0,az=0,l=45,ro=0,fo=.17,sobe=0,y=0):
    """câmera de busto: H = metros visíveis na altura do personagem; fo = folga acima da cabeça (fração da tela)"""
    d=H*l/36; zc=topo+(fo-.5)*H; a=math.radians(az); return cam(V(x+d*s_(a),y-d*c_(a),zc+sobe),V(x,y,zc),l,ro)
def salta(t,d=.30):
    """0→1 com ressalto e assentamento"""
    t=t/d; return 0. if t<=0 else (1. if t>=1 else max(.02,back_(t)))
def tem(a,b): return a if os.path.exists(D+f"tx/{a}.png") else b
ESC=lambda:tem("cb_escr_d","w_escr")
MESA=lambda x=.02,z=0.,y=-.42: carta("n_mesaesc",1.15,(x,y,z),None)
class Viva(Fala):
    """personagem que fala com o corpo vivo: a malha vira grade e partes do desenho (papel, mão, dedo) se deslocam com borda suave.
    regiões: (u0,u1,v0,v1,folga) em fração do desenho, v de baixo para cima"""
    def __init__(s,n,alt,pos,fala,t0,reg):
        super().__init__(n,alt,pos,fala,t0); m0=s.o.data; i=m0.materials[0].node_tree.nodes["img"].image; w=alt*i.size[0]/i.size[1]; s.w,s.h=w,alt; A,B=44,60; U=np.array([(a/A,b/B) for b in range(B+1) for a in range(A+1)]); s.uv=U
        t=malha([((u-.5)*w,0,v*alt) for u,v in U],[(b*(A+1)+a,b*(A+1)+a+1,(b+1)*(A+1)+a+1,(b+1)*(A+1)+a) for b in range(B) for a in range(A)],[tuple(q) for q in U],m0.materials[0]); me=t.data; bpy.data.objects.remove(t); s.o.data=me; sm=lambda x:np.clip(x,0,1)**2*(3-2*np.clip(x,0,1)); s.W=[sm(1-np.maximum(np.maximum(u0-U[:,0],U[:,0]-u1),0)/f)*sm(1-np.maximum(np.maximum(v0-U[:,1],U[:,1]-v1),0)/f) for u0,u1,v0,v1,f in reg]
    def vive(s,q,mov,lean=0,peso=0):
        """mov: deslocamento (du,dv) de cada região; lean: inclina o tronco; peso: baixa e assenta o corpo"""
        s.poe(q); u=s.uv.copy()
        for w,(a,b) in zip(s.W,mov): u[:,0]+=w*a; u[:,1]+=w*b
        x=(u[:,0]-.5)*s.w+lean*u[:,1]**1.4*s.h; z=u[:,1]*s.h*(1-peso); s.o.data.vertices.foreach_set("co",np.stack([x,x*0,z],1).astype(np.float32).ravel()); s.o.data.update()
def bate(t,L,sobe=.10,desce=.30):
    """pulso em cada palavra forte: sobe rápido e assenta"""
    r=0
    for a in L: d=t-a+sobe; r=max(r,ez(d/sobe) if d<sobe else 1-ez((d-sobe)/desce)) if d>0 else r
    return r
PAPEL=(.10,.50,.15,.575,.085); PALMA=(.70,1.,.13,.35,.12)
# ---------- 5a "Cancelar, a gente cancela hoje."
@pl(5,0,1.6)
def f():
    parede(ESC(),2.4,3.3,.12,.95); fb=Viva("dr_mesa",1.25,(0,0,.55),5,0,(PAPEL,PALMA)); MESA()
    def g(k,q): t=q/24; d=back_(min(1,max(0,(t-.76)/.30))) if t>.76 else 0; b=bate(t,(.12,1.18)); fb.vive(q,((.0,.026-.10*d),(.008*b,.045*b-.01)),lerp(-.030,.028,ez((t-.55)/.5))+.008*s_(t*5),.012*bate(t,(1.02,),.12,.35)); e=out(k); return olha(1.80,lerp(1.90,1.52,e),lerp(.05,0,e),lerp(-9,-2,e),45,lerp(.03,0,e))
    return g
# ---------- 5b "Mas ele pode vender em OUTRO cartório"
MW=7.2; VILAS=[((x/333-.5)*MW*d,(.5-y/500)*MW*1.5-.75) for x,y,d in ((170,225,1),(252,380,.86),(288,222,.63),(245,75,1),(95,75,1),(50,222,.65),(98,382,1))]
from mathutils import Quaternion
@pl(5,1.6,3.1)
def f():
    chata("b_mapa2",MW,(0,0,0),0,1,(.93,.93,.97)); C=[]
    for i,(x,y) in enumerate(VILAS): h=chata("cb_halo",1.85,(x,y+.70,.02),0,.9) if i else None; so=sombra((x+.16,y+.02),1.7,.8,.7); C.append((carta("n_cartorio",1.35,(x,y,.05),None,False,1,(1,1,1) if i else (.62,.56,.66)),so,h))
    ca=carta("cb_carimbo",.56,(0,0,0),None,ay=.5); t0=1.6; T_=[-9]+[2.46+.085*i for i in range(6)]
    def g(k,q):
        t=t0+q/24; e=ez((t-1.98)/.62); P=math.radians(lerp(66,78,e)); d=lerp(4.6,8.85,e); al=vl((VILAS[0][0],VILAS[0][1]+.35,0),(0,-.1,0),e); p=al+V(0,-d*c_(P),d*s_(P)); pit=math.atan2(p.z-al.z,al.y-p.y)*.92; Q0=Quaternion((1,0,0),-pit)
        for (o,s,h),ti in zip(C,T_):
            j=1. if ti<0 else salta(t-ti,.26); o.hide_render=s.hide_render=j<=0; z=max(.02,j); o.rotation_quaternion=Q0; o.scale=(z*(1+.25*(1-min(1,z))),1,z); s.scale=(z,z,1)
            if h: h.hide_render=j<=0; r=max(.02,min(1,(t-ti)/.12))*(1+.35*math.exp(-max(0,t-ti)*9)); h.scale=(r,r,1)
        b=min(1,(q+1)/5); ca.scale=(lerp(1.4,1,b*b)+.18*e,)*3; ca.rotation_quaternion=Q0@Quaternion((0,1,0),-.13); ca.location=V(VILAS[0][0],VILAS[0][1],.05)+Q0@V(0,-.12,.62); tr=.06*math.exp(-(q-4)/2.2)*s_(q*2.4) if q>=4 else 0; C[0][0].scale=(1+.8*abs(tr),1,1-abs(tr)*1.5)
        return cam(p+V(tr,0,tr),al,lerp(36,34,e),lerp(-.04,.0,e))
    return g
# ---------- 5c a caminhonete, mais perto
@pl(5,3.1,3.95)
def f():
    PANO[0]='w_pano1'; mundo(chao="w_chao2",gira=.2); [carta(t+"_d",a,p,"z",m) for t,a,p,m in (("w_casa",4.0,(6.8,10,-.06),True),("w_curral",2.7,(-5.6,8.0,-.06),True),("w_manga",5.4,(-9.5,13,-.06),False),("w_silo",5.0,(-7.0,17,-.06),False),("w_vila",4.6,(6.5,26,-.1),False))]
    malha([(-1.75,-9,.006),(1.75,-9,.006),(1.75,34,.006),(-1.75,34,.006)],[(0,1,2,3)],[(0,0),(.7,0),(.7,8.6),(0,8.6)],mat("w_chao",1,(1,1,1),True)); PO=[carta("c_poeira",1.6,(0,0,0),"z",bool(i%2),.8) for i in range(6)] if os.path.exists(D+"tx/c_poeira.png") else []
    c=carta("go_carro",1.95,(0,6,0)); sb=sombra((0,6),2.7,1.0,.7); tufos([(-2.5,1,.7,0),(2.6,.3,.7,1),(-2.6,4.4,.8,1),(2.7,4,.8,0),(-2.6,8,.8,0),(2.8,7.6,.8,1)]); tufos([(-1.75,-2.3,.55,0),(1.8,-2.0,.55,1)],"_d")
    def g(k,q):
        y=lerp(3.3,-.75,k**.85); c.location=(.03*s_(q*1.7),y,-.05+.025*abs(s_(q*1.1))); c["rol"]=.0; sb.location=(0,y-.05,.012)
        for i,o in enumerate(PO): u=(q*.09+i/6)%1; m=(-1,1)[i%2]; o.location=(m*(.9+.9*u),y+.3+1.6*u,-.1); o.scale=(.6+.9*u,)*3
        return cam(vl((-.75,-4.3,.55),(-.35,-4.0,.80),k)+V(0,0,.015*s_(q*2.3)),vl((0,y,1.0),(0,y,1.0),k),lerp(36,34,k),lerp(.06,-.03,k))
    return g
# ---------- 5d "então tem que avisar o COMPRADOR": a cadeira vazia inteira
@pl(5,3.95,9)
def f():
    parede(ESC(),2.4,3.9,.40,.95); fb=Viva("dr_mesa",1.25,(0,0,.55),5,3.95,(PAPEL,PALMA)); MESA(); cd=carta("cad_1",1.06,(.46,-.62,.06),"z"); sombra((.46,-.62),.8,.35,.6); it=carta("cb_int",.36,(.46,-.64,1.11),"tudo")
    def g(k,q):
        t=(95+q)/24; b=bate(t,(4.30,4.86)); fb.vive(q,((0,-.05),(.012*b,.04*b)),lerp(-.01,.045,ez((t-4.2)/.45)),.010*bate(t,(4.5,))); e=ez((t-4.12)/.56); j=salta(t-4.79,.30); it.hide_render=j<=0; it.scale=(max(.02,j),)*3; it["rol"]=.12*math.exp(-max(0,t-4.85)*5)*s_(q*1.1); r=math.exp(-max(0,t-4.79)*7)*s_((t-4.79)*30)*.03 if t>4.79 else 0; cd.scale=(1,1,1+r)
        return olha(1.80,lerp(1.32,2.34,e)-.04*ez((t-4.8)/.5),lerp(0,.30,e),lerp(-2,1,e),45,lerp(-.02,0,e),lerp(.17,.15,e))
    return g
# ---------- 6 "Mas quem é o comprador?" contracampo
@pl(6,0,9)
def f():
    parede(ESC(),2.2,3.9,.45,1.0,True,(.95,.93,1.0)); fb=Fala("do_aflito",1.25,(0,0,.52),6,0); MESA(-.12)
    def g(k,q): fb.poe(q); e=ez(k)*.6+out(k)*.4; fb.o.location.z=.52-.018*ez(k*1.6); return olha(1.77,lerp(1.72,1.38,e),lerp(.02,.03,e),lerp(9,3,e),45,lerp(-.035,0,e))
    return g
# ---------- 7a "Só o golpista sabe." | "Ele já te acha velho e bobo?"
@pl(7,0,1.12)
def f():
    parede(ESC(),2.4,3.6,-.25,1.0,False,(.95,.92,.95)); fb=Viva("dr_plano",1.05,(0,0,.78),7,0,((.35,.54,.18,.525,.06),)); MESA(.02,.17,-.36)
    def g(k,q): t=q/24; b=bate(t,(.36,.82),.09,.22); fb.vive(q,((-.006*b,.010-.034*b),),lerp(.02,-.030,ez(t/.5))-.010*b,.010*b); i=out(q/9); fb.o.location.y=lerp(.16,0,i); e=ez(k)*.6+k*.4; return olha(1.83,lerp(1.45,1.20,e),lerp(.04,0,e),lerp(-8,-3,e),45,lerp(-.03,-.01,e))
    return g
@pl(7,1.12,2.4)
def f():
    parede(ESC(),2.4,3.6,-.25,1.0,False,(.95,.92,.95)); fb=Viva("dr_plano_g",.91,(0,0,.92),7,1.125,((.10,.36,.17,.54,.075),))
    def g(k,q): t=1.125+q/24; b=bate(t,(1.56,1.76,2.08),.08,.16); fb.vive(q,((-.004*b,.012-.040*b),),lerp(.012,-.022,ez((t-1.2)/.8))-.008*b,.008*b); e=ez(k)*.6+k*.4; return olha(1.83,lerp(.95,.83,e),0,lerp(-3,1,e),45,lerp(-.015,.005,e))
    return g
# ---------- 7b "então deixa ele achar que você é SURDO"
@pl(7,2.4,9)
def f():
    parede(ESC(),2.4,4.0,.3,1.0,True); a=carta("do_aflito",1.25,(-.05,0,.52)); o=carta("do_orelha",1.38,(-.05,0,.46)); MESA(-.12); dr=carta("cb_drplano_d",1.15,(.53,1.4,.53),"z"); carta("cb_cad_d",1.12,(.62,1.2,-.12),"z"); T=3.58
    def g(k,q):
        t=(58+q)/24; w=t>=T; a.hide_render=w; o.hide_render=not w; ant=ez((t-3.41)/.15)*(0 if w else 1); u=(t-T)/.36; j=(math.exp(-4.5*u)*c_(u*7.5)) if w else 0
        a.scale=(1+.03*ant,1,1-.055*ant); a["rol"]=.012*s_(q*.2); o.scale=(1-.035*j,1,1+.05*j); o.location.z=.46+(.055*s_(min(1,u)*math.pi) if w else 0); dr["rol"]=.01*s_(q*.2)
        e=out(q/11); z=ez((t-3.46)/.20); return olha(lerp(1.77,1.84,z),lerp(1.60,1.50,e)-.03*z,lerp(.50,.03,e),lerp(6,1,e)-z,45,lerp(-.05,.0,e)-.012*j)
    return g
principal()
