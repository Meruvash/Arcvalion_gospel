s=open('cena_a.py').read()
def r(a,b):
    global s
    assert s.count(a)>=1,a[:60]; s=s.replace(a,b)
r('R.uniform(.012,.030)','R.uniform(.018,.045)'); r('carta("c_poeira",.26,(0,0,0),"z",bool(i%2),.7,(1,.86,.72)),AB[i%6],.06*i) for i in range(12)]','carta("c_poeira",.34,(0,0,0),"z",bool(i%2),.7,(1.30,1.16,1.0)),AB[i%6],.05*i) for i in range(16)]')
r('opac(c,.85*(1-u)*min(1,u*7))','opac(c,.95*(1-u*u)*min(1,u*7))')
r('cam(vl((.05,-4.1,1.10),(-.03,-3.55,1.22),e),vl((.0,.5,1.22),(-.02,.5,1.20),e),35,','cam(vl((.05,-3.75,1.10),(-.03,-3.35,1.22),e),vl((.0,.5,1.18),(-.02,.5,1.20),e),36,')
r('x=lerp(-.78,-.32,w)','x=lerp(-.60,-.32,w)')
r('cai(ch,q); rs.poe(q); es.poe(q)','cai(ch,q); perto(ch); rs.poe(q); es.poe(q)')
r('def raio(y=4.93):','def perto(ch,y0=-.05):\n    """tira os fios colados na lente"""\n    for o,*_ in ch: o.hide_render=o.location.y<y0\ndef raio(y=4.93):')
open('cena_a.py','w').write(s)
