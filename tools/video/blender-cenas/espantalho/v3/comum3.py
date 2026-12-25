exec(open("base.py").read())
s_=math.sin; c_=math.cos; TT=json.load(open("tempo.json")); LIP={}
QUENTE=(1,.95,.92)
def back_(x): c=1.7; return 1+(c+1)*(x-1)**3+c*(x-1)**2
def chata(tex,w,pos,rot=0,op=1.,tom=(1,1,1)):
    i=bpy.data.images.load(TXP(tex),check_existing=True); h=w*i.size[1]/i.size[0]; o=malha([(-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0)],[(0,1,2,3)],[(0,0),(1,0),(1,1),(0,1)],mat(tex,op,tom)); o.location=pos; o.rotation_euler=(0,0,rot); return o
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
        s.n,s.l,s.t0=n,linha,t0; s.o=carta("b/"+n+"_X" if os.path.exists(D+f"tx/b/{n}_X.png") else n,alt,pos,**k); s.tem=os.path.exists(D+f"tx/b/{n}_X.png"); s.im=s.o.data.materials[0].node_tree.nodes["img"]; s.cu=json.load(open(f"v3/lip/{linha}.json"))["mouthCues"]; s.pis=os.path.exists(f"tx/b/{n}_Xp.png")
    def poe(s,q):
        t=AGORA[0]; f="X"
        for c in s.cu:
            if c["start"]<=t+.035: f=c["value"]
        p="p" if s.pis and (t+s.l*.7)%2.3<.125 else ""; s.im.image=s.im.image if not s.tem else bpy.data.images.load(TXP(f"b/{s.n}_{f}{p}"),check_existing=True); a={"D":1,"C":.7,"E":.7,"H":.7,"B":.3}.get(f,0); s.o.scale=(1,1,1+.0045*a+.003*s_(q*.25)); s.o["rol"]=.012*s_(q*.21+s.l)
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
AGORA=[0.]; MAPA=json.load(open('v3/mapa.json'))
def nq(l): return TT[str(l)]["n"]
def render(l,quais=None):
    Nl=nq(l); Mp=MAPA[str(l)]; Nn=len(Mp)
    for t0,t1,mk in P[l]:
        a=int(round(t0*24)); b=min(Nl,int(round(t1*24))) if t1<9 else Nl; Q=[x for x in range(Nn) if a<=int(round(Mp[x]))<b and (quais is None or x in quais) and not os.path.exists(f"{SAI}/{l:02d}_{x:03d}.png")]
        if not Q: continue
        CARTAS.clear(); sc,cm=novo(); sc.render.image_settings.compression=15; g=mk()
        for x in Q:
            AGORA[0]=x/24; k=min(1,max(0,(Mp[x]-a)/max(1,b-1-a))); p,al,le,fo,ab,ro=g(k,int(round(Mp[x]))-a); p=Vector(p); d=(Vector(al)-p).normalized(); up=Vector((0,1,0)) if abs(d.z)>.8 else Vector((0,0,1)); R_=d.cross(up).normalized(); U=R_.cross(d); cm.location=p; cm.rotation_quaternion=Matrix((R_,U,-d)).transposed().to_quaternion()@Matrix.Rotation(ro,3,"Z").to_quaternion(); cm.data.lens=le
            for o in CARTAS: vira(o,p)
            sc.render.filepath=f"{D}{SAI}/{l:02d}_{x:03d}.png"; bpy.ops.render.render(write_still=True)
        print("ok",l,a,b,len(Q),flush=True)
def amostras(l):
    r=[]
    for t0,t1,_ in P[l]: pass
    r=list(range(0,len(MAPA[str(l)]),6))
    return r
def principal():
    for a in ALVO:
        t=a.startswith("t"); l=int(a.strip("t")); render(l,amostras(l) if t else None)

