# cenário único: chão rachado até yb, pintura em pé no fundo (yb), e pés de milho seco soltos dão paralaxe
def campo(hora="dia",soltos=True,yb=5.0,h=1.25,f=1.05,tom=None):
    """hora: 'dia' (w_seca), 'noite' (w_secanoite), 'chuva' (w_seca escurecida). Devolve a lista de cartas de milho solto."""
    n={"noite":"w_secanoite","chuva":"w_secachuva"}.get(hora,"w_seca"); base=.605; tom=tom or (1,1,1); i=bpy.data.images.load(TXP(n),check_existing=True); asp=i.size[0]/i.size[1]; A_=10.; W_=A_*asp; z0=-A_*(1-base)
    malha([(-W_*1.5,yb,z0),(W_*1.5,yb,z0),(W_*1.5,yb,z0+A_),(-W_*1.5,yb,z0+A_)],[(0,1,2,3)],[(-1,0),(2,0),(2,1),(-1,1)],mat(n,1,tom,True))
    ct=(1,1,1)
    malha([(-9,-7,0),(9,-7,0),(9,yb,0),(-9,yb,0)],[(0,1,2,3)],[(x/2.3+.2,y/2.3*.67+.1) for x,y in((-9,-7),(9,-7),(9,yb),(-9,yb))],mat("w_chaos_"+hora,1,ct,True))
    tm={"dia":(1,.96,.92),"noite":(.42,.40,.80),"chuva":(.62,.62,.76)}[hora]; L=[]
    if soltos:
        for k,(x,y,a) in enumerate([(-2.15,2.2,1.35),(2.2,2.4,1.5),(-1.7,3.7,1.45),(1.55,3.9,1.4),(-3.1,3.1,1.5),(3.2,3.3,1.45),(-.75,4.5,1.3),(.7,4.6,1.35),(-2.7,4.6,1.4),(2.6,4.7,1.4)]):
            L.append(carta("n_milhoseco",a,(x,y,-.03),"z",bool(k%2),1,tm)); sombra((x+.12,y-.03),a*.45,.14,.45)
    return L
def venta(L,q,forca=1.):
    """balanço leve do milho seco"""
    for i,o in enumerate(L): o["rol"]=.018*forca*s_(q*.13+i*1.7)
_CH=[]
def chuva(n=120,seed=3):
    """fios de chuva na frente da câmera; chame cai(L,q,pos_camera) a cada quadro"""
    import random; r=random.Random(seed); L=[]
    for i in range(n): L.append((carta("c_fio",r.uniform(.30,.55),(0,0,0),"z",False,r.uniform(.7,1.)),r.uniform(-1.6,1.6),r.uniform(-.9,2.6),r.random(),r.uniform(.10,.16)))
    return L
def cai(L,q,p=None):
    for o,x,y,fa,v in L: t=(fa+q*v)%1; o.location=(x-.12*t,y,3.0-3.2*t); o["rol"]=.05
