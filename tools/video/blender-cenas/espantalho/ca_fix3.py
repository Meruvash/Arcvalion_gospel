s=open('cena_a.py').read()
def r(a,b):
    global s
    assert s.count(a)>=1,a[:60]; s=s.replace(a,b)
r('carta("ca_saco",.70,(.12,-.05,1.05)','carta("ca_saco",.80,(.12,-.05,1.05)'); r('s.location=(.14+.10*u,-.06,1.06+.35*u-3.3*u*u); s["rol"]=.10+1.1*u','s.location=(.15+.10*u,-.06,1.225+.15*u-3.1*u*u); s["rol"]=1.0*u')
r('mo=Jorro(12,"ca_moeda",.05,(1,1,1),5,.9,1.9)','mo=Jorro(9,"ca_moeda",.05,(1,1,1),5,.5,1.5)'); r('mo.poe(u,(.15,-.10,1.35),6.)','mo.poe(u,(.27+.45*u,-.10,1.46-.9*min(u,.1)),6.5)')
r('l1=luz(JX,4.8,JZ,2.4,0); l2=luz(JX,4.75,JZ,.8,0)','pla=lambda q,y:malha([(JX-q,y,JZ-q),(JX+q,y,JZ-q),(JX+q,y,JZ+q),(JX-q,y,JZ+q)],[(0,1,2,3)],[(0,0),(1,0),(1,1),(0,1)],mat("ca_luz",0)); l1=pla(1.35,4.95); l2=pla(.42,4.94)')
r('opac(l1,.75*fl); opac(l2,.9*fl)','opac(l1,.60*fl); opac(l2,.75*fl)')
r('out(min(1,q/(QL-3)))); p.poe(x,min(q,QL-3)+2)','min(1,q/QL)); p.poe(x,min(q,QL)+2)'); r('pa.poe((q-QC-4)/24,(EX,EY-.10,1.45),4.)','pa.poe((q-QC-4)/24,(EX,EY-.10,1.63),4.)')
r('carta("c_poeira",.34,(0,0,0),"z",bool(i%2),.7,(1.30,1.16,1.0)),AB[i%6],.05*i) for i in range(16)]','carta("ca_po",.17+.05*(i%3),(0,0,0),"tudo",bool(i%2),1,(1,1,1),.5,.5),AB[(i*2)%5 if i%3 else (i%6)],.045*i) for i in range(15)]')
r('s=.35+1.0*u; c.scale=(s,s,s); c.location=(EX+dx*(1+.25*u),EY-.06-.004*i,z-.16-.34*u); opac(c,.95*(1-u*u)*min(1,u*7))','s=(.35+1.0*u)*min(1,(1-u)*2.4); c.scale=(s,s,s); c.location=(EX+dx*(1+.25*u),EY-.06-.004*i,z-.03-.75*u*u-.12*u); c["rol"]=.5*u*(1 if dx>0 else -1)')
r('po=Poeira(6); fo=Folhas(6); p=carta','po=Poeira(6); fo=Folhas(6,(.5,2.4)); p=carta')
open('cena_a.py','w').write(s)
