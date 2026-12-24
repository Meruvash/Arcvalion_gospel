import re
s=open('cena_a.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
# --- fala 7: facho preso à lente
r('PA=1.30; PF','PA=1.407; LENTE=[(.489,.632),(.489,.662),(.489,.638),(.493,.708)]; PF')
a=s.index('s.f=malha([(0,0,-.45)'); b=s.index('; s.c=chata("ca_luz",1.4',a)
s=s[:a]+'s.f=malha([(0,0,0)]*4,[(0,1,2,3)],[(0,0),(1,0),(1,1),(0,1)],mat("ca_feixe",.9)); s.f.rotation_mode="QUATERNION"; s.f["g"]="z"; s.f["rol"]=0.; CARTAS.append(s.f)'+s[b:]
a=s.index('w=PA*px(PF[0]); s.sb.location.x=x;'); b=s.index('\n',a)
s=s[:a]+'s.sb.location.x=x; s.an=-.06+.10*s_(q*.13); s.j=j%4; s.f.location=s.o.location; s.f["rol"]=s.o["rol"]; s.facho(); s.c.location.x=x+PA*px(PF[0])*.49+1.35; s.c.scale=(1,.35,1)\n    def facho(s):\n        """origem do facho no centro da lente do desenho em uso, no mesmo plano e na mesma escala dele"""\n        fx,fz=LENTE[s.j]; lx,lz=(fx-.012)*PA*px(PF[0])*s.o.scale[0],fz*PA*s.o.scale[2]; P=[]\n        for u,v in((0,-.45),(2.3,-.45),(2.3,.45),(0,.45)): P+=[lx+u*c_(s.an)+v*s_(s.an),-.02,lz-u*s_(s.an)+v*c_(s.an)]\n        s.f.data.vertices.foreach_set("co",np.array(P,np.float32)); s.f.data.update()'+s[b:]
r('p.o.scale=(1.06,1,.92)  ','p.o.scale=(1.06,1,.92); p.facho()  ')
# --- cruz igual e lanterna que cai da mão que a segurava
r('carta("ca_cruz",CZ,(EX,EY+.03,0)','carta("ca_cruz",1.746,(EX,EY-.01,0)'); r('p=Pontas(EY-.04)','p=Pontas(EY-.06)')
r('c=carta("ge_congela",1.746,(EX,EY-.01,0),"z",False,1,TNO);','c=carta("ca_congela",1.746,(EX,EY-.01,0),"z",False,1,TNO); la=carta("ca_lanterna",.25,(0,0,0),"tudo",False,1,TNO,.5,.5); lsb=sombra((EX+.47,EY-.12),.30,.09,.6);')
r('        for o in(c,es,ch,cz): tinta(o,T)','''        ul=max(0,(q-QG)/24); la.hide_render=not gel; lsb.hide_render=not gel; tc=.44; z0,vz=.90,.75; zq=lambda t:z0+vz*t-.5*9*t*t
        if ul<tc: lz=max(.06,zq(ul)); lr=-1.28+5.0*ul
        else: w_=ul-tc; lz=.06+max(0,.9*w_-4.5*w_*w_); lr=lerp(-1.28+5.0*tc,1.98,ez(w_/.2))
        la.location=(EX+.40+.22*min(ul,tc+.12),EY-.12,lz); la["rol"]=lr; lsb.location.x=la.location.x; opac(lsb,.6*(1-min(1,lz/1.0)))
        for o in(c,es,ch,cz,la): tinta(o,T)''')
# --- fala 6: foto acima da legenda desde o primeiro quadro
r('d.location=(0,lerp(.16,-.04,e),lerp(.50,.64,e))','d.location=(0,lerp(.10,-.04,e),lerp(.615,.64,e))'); r('quadro(0,0,lerp(1.20,1.10,w),H,42,lerp(7,0,w)','quadro(0,0,lerp(1.13,1.08,w),H,42,lerp(7,0,w)')
# --- fala 22: dois planos, sem texto passando na faixa da legenda
a=s.index('@pl(22,0,9)'); b=s.index('# ---------- 24')
v=s[a:b].replace('@pl(22,0,9)','@pl(22,0,1.18)')
v=re.sub(r' c=chata\("p_cal_qui".*?\.6\);','',v)
i=v.index('        c.rotation_euler='); v=v[:i]+'''        e=ez(t/1.1); H=lerp(1.72,1.56,e); d=H*42/36; return cam(V(b*.6,-.50-.10*(1-e),d),V(b*.6,-.34,0),42,lerp(-.04,.01,ez(k))+b*.5)
    return g
'''
v+='''@pl(22,1.18,9)
def f():
    tampo(0,.1,4.6); c=chata("p_cal_qui",.84,(0,0,.035),0); sb=sombra((.05,-.06),1.04,1.10,.6); PO=[chata("c_poeira",.5,(0,0,.02+.001*i),i*.8,.5,(1,.95,.85)) for i in range(8)]
    def g(k,q):   # a folhinha pousa na mesa e assenta
        t=q/24; e=out(t/.26); m=1+.30*(1-e)-.03*math.exp(-max(0,t-.2)*8)*s_(max(0,t-.2)*30); c.scale=(m,m,1); c.location=(.25*(1-e),.10*(1-e),.035); c.rotation_euler=(0,0,lerp(-.35,-.04,back_(min(1,t/.34)))); sb.location=(.05+.32*(1-e),-.06+.02*(1-e),.012); opac(sb,lerp(.25,.6,e))
        for i,o in enumerate(PO): w=min(1,max(0,(t-.2)/.5)); a=i*.785+.3; o.hide_render=t<.2; o.location=((.38+.30*out(w))*c_(a),(.40+.30*out(w))*s_(a),.018+.001*i); o.scale=(.5+.8*w,)*3; opac(o,.7*(1-w))
        H=lerp(1.86,1.66,ez(k)); d=H*42/36; return cam(V(0,-.36,d),V(0,-.20,0),42,lerp(-.03,.02,ez(k)))
    return g
'''
s=s[:a]+v+s[b:]
open('cena_a.py','w').write(s)
