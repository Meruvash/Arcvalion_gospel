from cenas import *
AZ=(90,214,255); VM=(214,40,34); OURO=(255,214,40)
def cont(q,W,H,d,k=1.,cheio=180):
    """placar: DIA x de 180, no alto"""
    e=1. if W>H else 1.15; cx=W-250*e if W>H else W/2; cy=92*e if W>H else 215; poe(q,letra(f"DIA {d}",int(64*e),(255,255,255),.1,(14,20,44,225),800,0,AZ),cx,cy,k); Bx=300*e; x0=int(cx-Bx/2); y=int(cy+74*e)
    if k>.95: cv2.rectangle(q,(x0,y),(int(x0+Bx),y+int(16*e)),(44,20,14),-1); cv2.rectangle(q,(x0+3,y+3),(int(x0+3+(Bx-6)*min(1,d/cheio)),y+int(13*e)),AZ[::-1],-1)
def et(q,C,t,x,y,z,tam=54,cor=(255,255,255),cx=VM,e=1.):
    u,v,_=C.ponto(x,y,z); poe(q,letra(t,tam,cor,.06,cx+(255,),800,-3,(255,255,255)),u,v,e)
def doc(q,cx,cy,larg,titulo,linhas=(),sel=None,e=1.,rol=0.,es=1.):
    """folha de papel com título; sel=(texto, escala do carimbo)"""
    poe(q,_doc(titulo,tuple(linhas)),cx,cy,e*larg/800)
    if sel and sel[1]>0: poe(q,letra(sel[0],120,(200,30,40),0,None,800,9,None),cx,cy+larg*.30*e,e*larg/800*(1+1.6*(1-min(1,sel[1])))*es,min(1,sel[1]*1.6))
@functools.lru_cache(None)
def _doc(titulo,linhas):
    im=Image.new("RGBA",(860,1100)); d=ImageDraw.Draw(im); d.rounded_rectangle((46,46,846,1086),16,fill=(20,12,16,110)); d.rounded_rectangle((30,26,830,1066),16,fill=(255,247,226),outline=(20,12,16),width=9); y=90
    for l in titulo.split("\n"): d.text((430,y+40),l,font=fnt(96 if len(l)<11 else 74,800),fill=(26,34,84),anchor="mm"); y+=100
    d.line((90,y+16,770,y+16),fill=(26,34,84),width=6); y+=70
    for l in linhas: d.text((110,y+40),l,font=fnt(66,700),fill=(40,26,34),anchor="lm"); y+=112
    while y<930: d.line((110,y+20,750-((y*7)%160),y+20),fill=(196,176,160),width=9); y+=62
    o=np.array(im).astype(np.float32)[...,[2,1,0,3]]; o[...,:3]*=o[...,3:]/255; return o
def lei(q,W,H,txt,t,a,b):
    if a<=t<b: k=min(1,(t-a)/.18,(b-t)/.15); poe(q,letra(txt,38 if W>H else 42,(255,244,224),0,(24,14,20,226),700),W/2 if W<H else 430,70-(1-k)*20 if W>H else 380,1,k)
prod=lambda q,C,n,t,x=PX,**k: A(q,C,n,x,0,t=t,vida=1.,**k)
dr=lambda q,C,n,t,x=DX,**k: A(q,C,n,x,0,t=t,vida=2.,**k)
def guincho(q,C,x=4.6,z=2.7,trator=None,sobe=0.,rol=0):
    """caminhão com o trator em cima (trator = 0 na carroceria a 1 no chão, ao lado)"""
    A(q,C,"gu_lado",x,z,larg=4.6)
    if trator is not None: k=trator; A(q,C,"tr_lado",x-1.0-2.9*k,z-.05,dy=.86*(1-ez((k-.25)/.75)),rol=-.22*s_(math.pi*min(1,max(0,(k-.1)/.9))),sombra_=1 if k>.9 else 0)
# ================= 1. a pausa =================
def abre_pe(q,C,t,W,H,tp):
    g=t>=tp; r=min(t,tp)
    for i,(n,x,y,l) in enumerate((("ad_cobra",.68,.15,.60),("di_cobra",.08,.215,.66),("ge_para",.90,.285,.58))):
        z=1+.10*out(r/.5)+.05*r; s=0 if g else 1; k=premul(n,"gelo" if g else ""); k=k[:,::-1].copy() if n=="di_cobra" else k; h,w=k.shape[:2]; e=l*H*z/h*1.0; a=s*.045*s_(r*30+i*2); cx=W*x+s*9*s_(r*41+i); cy=H*y+s*8*s_(r*37+i*3)
        M=np.array([[e*np.cos(a),-e*np.sin(a),cx-e*(w/2)],[e*np.sin(a),e*np.cos(a),cy-.05*H*(z-1)],[0,0,1.]]); cola(q,k,M,1.)
    if g: pausado(q,C,t); flash(q,t-tp)
    n=("do_cafe"); k=premul(n); h,w=k.shape[:2]; e=.56*H/h; g0=.010*s_(t*2.2); M=np.array([[e,0,W*.47-e*w/2],[0,e*(1+g0*.4),H*.515-e*h*g0*.4],[0,0,1.]]); cola(q,k,M,1.)
    pw=globals()["w"]; a1,a2=pw(1,"e")-.04,pw(1,"porque")-.03
    if a1<=t<a2:                                     # corta para o rosto calmo dele; volta aberto na explicação
        z=1.75+.12*(t-a1)/(a2-a1); M=np.array([[z,0,W*.5-z*W*.47],[0,z,H*.40-z*H*.615]]); q[:]=cv2.warpAffine(q,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); return
    if g: poe(q,icone(330),W/2,H*.115,mola((t-tp)/.22)*1.05)
    else: poe(q,letra("3 COBRADORES",104,(255,255,255),.05,VM+(255,),900,-3,(255,255,255)),W/2,H*.105,1+.03*s_(t*9))
import json as _j
_SV={l:n for l,_,n in _j.load(open("seq_V.json"))}
def dur(l,W,H): return (T[l]["n"] if W>H else _SV.get(l,T[l]["n"]))/24
@pl(1,0,9,(1.25,.95,1.72,1.72,3.1,2.35),(1.35,1.3,1.75,1.75,4.3,3.9))
def f(q,C,t,W,H):
    if H>W: q*=.72; return abre_pe(q,C,t,W,H,w(1,"pausa")+.05)
    tp=w(1,"pausa")+.12; g=t>=tp; x=(1.5 if W>H else .8)*(1-out(min(t,tp)/tp)); chao_trator(q,C,3.6); cobradores(q,C,min(t,tp),g,x)
    if g: pausado(q,C,t); poe(q,icone(300),W/2 if W>H else W/2,H*.24 if W>H else 420,mola((t-tp)/.22)*(1 if W>H else 1.1)); flash(q,t-tp)
# ================= 2. duas safras ruins / os três chegam =================
@pl(2,0,1.55,(.1,.0,1.75,1.75,2.7,2.45),None,"seca")
def f(q,C,t,W,H):
    for i,(x,z,a) in enumerate(((-1.9,1.2,1.5),(1.9,1.0,1.55),(-1.15,2.6,1.4),(1.3,2.8,1.45),(2.7,2.2,1.5),(-2.8,2.4,1.5))): ator(q,C,"n_milhoseco",x,z,a,rol=.03*s_(t*1.6+i*1.7))
    prod(q,C,"do_aflito",t,.0,cab=0)
@pl(2,1.55,9,(1.1,1.2,1.72,1.72,2.7,2.55))
def f(q,C,t,W,H):
    chao_trator(q,C,4.0); te=[w(2,"adubo"),w(2,"posto"),w(2,"banco")]; ent=[1.7*(1-out((t-a+.55)/.5)) for a in te]
    cobradores(q,C,t,False,0,"ge_fr",dx=(ent[1],ent[0],ent[2]))
    for n,a,x,y in(("ADUBO",te[0],AX,1.95),("POSTO",te[1],IX+.02,2.03),("BANCO",te[2],GX+.05,1.86)): et(q,C,n,x,y,0,50,e=mola((t-a)/.2)) if t>a else None
# ================= 3. eu só vim buscar o trator =================
@pl(3,0,9,(2.25,2.2,1.64,1.64,1.75,1.6),(2.12,2.1,1.64,1.64,2.3,2.15))
def f(q,C,t,W,H): guincho(q,C,3.9,2.6); A(q,C,"ge_fr",GX,0,fala=3,t=t,cab=.05*golpe(t,(w(3,"trator"),),1,.3)-.03)
# ================= 4. o controle =================
def _ap(): return w(4,"apertou")+.10
@pl(4,0,_ap,(-1.35,-1.25,1.80,1.80,1.6,1.4))
def f(q,C,t,W,H): prod(q,C,"do_controle",t,-1.5)
@pl(4,_ap,9,(1.2,.9,1.75,1.75,2.6,2.75),(1.3,1.3,1.75,1.75,3.9,4.0))
def f(q,C,t,W,H):
    t0=t-_ap(); g=t0>.12; chao_trator(q,C,3.8); cobradores(q,C,t if not g else 2.0,g)
    if g: pausado(q,C,t); poe(q,icone(260),W*.5,H*.2,mola((t0-.12)/.22)); flash(q,t0-.12)
# ================= 5. que silêncio bom (e o café) =================
FIM5=lambda: FT[5][-1][2]+.25
@pl(5,0,FIM5,(.15,.1,1.80,1.80,1.36,1.3))
def f(q,C,t,W,H): cobradores(q,C,2.,True,ordem=("ad","di"),x=.15); pausado(q,C,t,.6); A(q,C,"do_cafe",-.35,0,fala=5,t=t)
@pl(5,FIM5,9,(1.62,1.75,1.95,1.95,2.3,2.0))
def f(q,C,t,W,H):
    t0=t-FIM5(); chao_trator(q,C,3.9); cobradores(q,C,2.,True); pausado(q,C,t,.6)
    # a galinha sobe na cabeça do gerente e ninguém reclama
    k=min(1,max(0,(t0-.25)/.65)); x=lerp(GX+1.9,GX-.17,k); y=1.56*ez(k*1.05)+.55*s_(math.pi*k)*(k<1); A(q,C,"gal_0" if 0<k<1 else "gal_1",x,-.02,dy=y,sombra_=0,espelho=True,rol=.05*s_(t*9)*(k>=1)); 
    C.x0=C.cx-.60; A(q,C,"do_cafe",C.x0,-2.7,t=t,rol=-.02*golpe(t0,(1.5,),1,.5)) # _livre
# ================= 6. a pilha acabou =================
@pl(6,0,9,(-1.2,-1.25,1.80,1.80,1.5,1.35),(-1.3,-1.3,1.80,1.80,2.0,1.85))
def f(q,C,t,W,H):
    tp=w(6,"acabou"); prod(q,C,"do_controle",t,-1.5,rol=.012*s_(t*46)*(t>tp)); pisca=(int(t*9)%2 if t<tp+.25 else 0); pausado(q,C,t,.5 if pisca else 0); poe(q,icone(230),W*.72 if W>H else W*.72,H*.26,1-.06*(1-pisca),.25+.75*pisca if t<tp+.25 else max(0,1-(t-tp-.25)/.15)*.3)
    if t>tp: poe(q,letra("SEM PILHA",70 if W>H else 84,(255,255,255),.06,VM+(255,),800,-4,(255,255,255)),W*.70 if W>H else W/2,H*.52 if W>H else H*.18,mola((t-tp)/.2))
# ================= 7. agora, com juros =================
@pl(7,0,9,(1.72,1.8,1.75,1.75,2.1,1.85),(1.95,2.0,1.72,1.72,2.7,2.4))
def f(q,C,t,W,H):
    cobradores(q,C,t,False,ordem=("di","ad"),x=-.05); A(q,C,"ge_aponta",GX+.1,-.25,fala=7,t=t,rol=.02*s_(t*17)*golpe(t,(w(7,"juros"),),1,.4),cab=-.05*golpe(t,(w(7,"trator"),w(7,"juros")),1,.3))
    a=w(7,"juros"); 
    if t>a: et(q,C,"+ JUROS",GX+.75 if W>H else GX-.1,1.55 if W>H else 1.98,-.2,64,e=mola((t-a)/.2))
# ================= 8. três vacas =================
def _s1(): return w(8,"só")-.05
def _s2(): return w(8,"sem")-.10
@pl(8,0,_s1,(.1,.3,1.75,1.75,2.7,2.6))
def f(q,C,t,W,H):
    prod(q,C,"do_fr",t,-1.6)
    for i in range(3): x=-1.1+i*1.25+t*.75; A(q,C,"va_anda",x,1.5+.5*(i%2),dy=.02*abs(s_(t*6+i*1.3)),rol=.012*s_(t*6+i*1.3),t=t)
    for i in range(3):
        a=w(8,"três")+i*.16
        if t>a: poe(q,letra("−1",110,(255,120,96),.13),W*(.40+.15*i),H*.17-26*out((t-a)/.6),mola((t-a)/.2))
@pl(8,_s1,_s2,(1.9,1.95,1.64,1.64,1.75,1.65))
def f(q,C,t,W,H): 
    A(q,C,"ge_fr",GX,0,t=t,vida=3.); k=(t-_s1())
    for i in range(3): a=.08+i*.12; poe(q,letra("JUROS",70,(255,255,255),.08,VM+(255,),800,-6+5*i,(255,255,255)),W*(.24+.02*i),H*(.28+.17*i),mola((k-a)/.18)) if k>a else None
@pl(8,_s2,9,(2.6,2.3,1.9,1.8,3.0,2.7))
def f(q,C,t,W,H):
    guincho(q,C,3.4,2.4,0.); prod(q,C,"do_fr",t,1.25)
    for a,n,x in((w(8,"colheita"),"SEM COLHEITA",.30),(w(8,"ninguém"),"SEM PAGAMENTO",.70)):
        if t>a: poe(q,letra(n,62,(255,255,255),.06,(120,26,30,240),800,0,(255,255,255)),W*x,H*.13,mola((t-a)/.2))
# ================= 9. procurou o doutor =================
@pl(9,0,9,(-.65,-.75,1.82,1.82,2.4,2.1))
def f(q,C,t,W,H):
    k=out(t/ max(.1,T[9]["n"]/24-.35)); x=lerp(1.6,DX+.1,k); an=k<.985; prod(q,C,"do_ue",t)
    A(q,C,"dr_p_anda",x,0,espelho=True,dy=.02*abs(s_(t*7.5))*(an),rol=.012*s_(t*7.5)*an,t=t)
# ================= 10-12. este papel, sim =================
@pl(10,0,9,(-.85,-.8,1.82,1.82,1.95,1.8),(-.33,-.33,1.82,1.82,2.3,2.1))
def f(q,C,t,W,H):
    prod(q,C,"do_controle",t,-1.62,e=1.); dr(q,C,"dr_papel",t,DX+.12,fala=10,cab=.04*golpe(t,(w(10,"não"),w(10,"sim")),1,.3))
    if W>H: a=w(10,"controle"); b=w(10,"este"); poe(q,letra("×",190,(255,90,80),.12),W*.40,H*.44,mola((t-a)/.2) if t>a else 0)
@pl(11,0,9,(-1.35,-1.35,1.82,1.82,1.2,1.12))
def f(q,C,t,W,H): prod(q,C,"do_ue",t,fala=11)
@pl(12,0,9,(-.62,-.58,1.82,1.82,1.75,1.6),(-.40,-.40,1.82,1.82,2.4,2.25))
def f(q,C,t,W,H):
    dr(q,C,"dr_papel",t,DX+.45 if W>H else DX+.05,fala=12,cab=.04*golpe(t,(w(12,"judicial"),w(12,"aceitou")),1,.3)); a=w(12,"recuperação"); b=w(12,"aceitou")
    e=mola((t-a+.05)/.25); doc(q,W*.24 if W>H else W/2,H*.46 if W>H else H*.80,430 if W>H else 520,"RECUPERAÇÃO\nJUDICIAL",(),("ACEITO",max(0,(t-b)/.16)),e) if W>H else (poe(q,letra("ACEITO",104,(200,30,40),0,(255,247,226,235),800,9,(200,30,40)),W*.36,H*.62,1+1.4*(1-min(1,(t-b)/.16)),min(1,(t-b)/.1)) if t>b else None)
# ================= 13. 180 dias =================
def _s3(): return w(13,"lei")-.18
@pl(13,0,_s3,(1.05,.95,1.75,1.75,2.7,2.5),(.95,.95,1.75,1.75,3.0,2.8))
def f(q,C,t,W,H):
    tp=w(13,"pararam"); g=t>=tp; chao_trator(q,C,3.9); cobradores(q,C,t,g,ordem=("ad","di"))
    if g: pausado(q,C,t); poe(q,icone(280),W*.5,H*.22,mola((t-tp)/.22)); flash(q,t-tp)
@pl(13,_s3,9,(-.2,.5,1.85,1.85,3.0,2.7),(.1,.1,1.85,1.85,5.2,5.0))
def f(q,C,t,W,H):
    t0=t-_s3(); L_=dur(13,W,H)-_s3(); x=-3.2+5.2*t0/L_ if W>H else -2.9+3.0*out(min(1,t0/L_)); A(q,C,"tr_dirige",x,1.2,larg=3.2,dy=.012*abs(s_(t*14))); cobradores(q,C,2.,True,ordem=("ad","di"),x=.9) if W>H else None
    a=w(13,"cento"); k=(t-a)/.9
    if t>a: poe(q,letra(f"{int(180*out(k))} DIAS",150 if W>H else 170,(255,255,255),.1,None,800),W*.5,H*.16 if W>H else H*.17,1+.12*math.exp(-max(0,t-a-.9)*8)*(k>1)); poe(q,icone(150),W*.5-(430 if W>H else 0),H*.16 if W>H else H*.10,mola((t-a)/.2))
    lei(q,W,H,"Lei 11.101/2005, art. 6º, § 4º",t,a+.3,a+3.6) if W>H else None
# ================= 14-15 =================
@pl(14,0,9,(-1.3,-1.35,1.82,1.82,1.5,1.4))
def f(q,C,t,W,H): prod(q,C,"do_onde",t,fala=14,cab=0)
@pl(15,0,9,(-.95,-.98,1.82,1.82,1.7,1.55))
def f(q,C,t,W,H):
    A(q,C,"dr_final",-.42,0,fala=15,t=t,cab=.035*golpe(t,(w(15,"não"),w(15,"dois"),w(15,"junta")),1,.3))
    for i,(a,n) in enumerate(((w(15,"dois"),"MAIS DE 2 ANOS NA ROÇA"),(w(15,"papéis"),"PROVA NOS PAPÉIS"),(w(15,"junta"),"JUNTA COMERCIAL"))):
        if t>a: poe(q,letra(n,54,(255,255,255),.05,(14,20,44,235),800,0,AZ),W*.27,H*(.26+.165*i),mola((t-a)/.22))
    lei(q,W,H,"Lei 11.101/2005, art. 48 · STJ, Tema 1.145",t,.5,T[15]["n"]/24-.1)
# ================= 16-17. menos um =================
@pl(16,0,9,(.55,2.05,1.75,1.70,1.9,1.75))
def f(q,C,t,W,H): guincho(q,C,4.3,2.8,0.); cobradores(q,C,2.,True,ordem=("ad","di")); A(q,C,"ge_fr",GX+.15,0,t=t,vida=3.,rol=.02*s_(t*8)); cont(q,W,H,1)
@pl(17,0,9,(2.0,1.95,1.66,1.66,1.75,1.55),(2.0,1.98,1.66,1.66,2.4,2.2))
def f(q,C,t,W,H): guincho(q,C,4.0,2.6,0.); A(q,C,"ge_aponta",GX+.15,0,fala=17,t=t,cab=-.05*golpe(t,(w(17,"financiado"),w(17,"não"),w(17,"pausa")),1,.3)); cont(q,W,H,1)
@pl(18,0,9,(-.2,-.2,1.82,1.82,1.2,1.12),(-.35,-.35,1.82,1.82,1.9,1.85))
def f(q,C,t,W,H): dr(q,C,"dr_olha",t,fala=18,cab=.05*golpe(t,(w(18,"certo"),),1,.4)); cont(q,W,H,1)
@pl(19,0,9,(-1.4,-1.4,1.82,1.82,1.3,1.2))
def f(q,C,t,W,H): prod(q,C,"do_onde",t,fala=19); cont(q,W,H,1)
# ================= 20-22. o trator desce =================
def _s4(): return w(20,"mas")-.08
@pl(20,0,_s4,(-.15,-.1,1.82,1.82,1.7,1.6),(-.42,-.42,1.82,1.82,2.1,2.0))
def f(q,C,t,W,H): dr(q,C,"dr_dedo",t,fala=20,cab=.035*golpe(t,(w(20,"continua"),),1,.3)); cont(q,W,H,1)
@pl(20,_s4,9,(1.9,1.6,1.9,1.9,3.2,3.0),(2.3,1.9,1.9,1.9,4.3,4.1))
def f(q,C,t,W,H):
    a=w(20,"não")-.25; k=min(1,max(0,(t-a)/.75)); guincho(q,C,4.0,2.0,k); A(q,C,"ge_para" if k>0 else "ge_fr",GX+.2,0,t=t); dr(q,C,"dr_olha",t,DX+.35,fala=20); cont(q,W,H,1)
@pl(21,0,9,(1.95,1.95,1.66,1.66,1.3,1.2))
def f(q,C,t,W,H): chao_trator(q,C,3.7,2.); A(q,C,"ge_fr",GX,0,fala=21,t=t); cont(q,W,H,1)
@pl(22,0,9,(.0,.05,1.82,1.82,1.75,1.6),(-.15,-.15,1.82,1.82,2.4,2.2))
def f(q,C,t,W,H): A(q,C,"tr_lado",1.75 if W>H else .95,1.9,larg=2.6); dr(q,C,"dr_abre",t,DX if W>H else DX+.1,fala=22,cab=.03*golpe(t,(w(22,"lei"),w(22,"ninguém"),w(22,"essencial")),1,.3)); lei(q,W,H,"Lei 11.101/2005, art. 49, § 3º",t,.35,T[22]["n"]/24-.1); cont(q,W,H,1)
# ================= 23-26. o mecânico =================
def _s5(): return w(23,"voltou")-.12
@pl(23,0,_s5,(1.7,2.0,1.75,1.75,2.6,2.5),None,"manha")
def f(q,C,t,W,H): chao_trator(q,C,.2,2.); A(q,C,"ge_fr",GX+t*1.3,0,espelho=True,t=t,dy=.03*abs(s_(t*8)),rol=.03*s_(t*8)); cont(q,W,H,1+int(9*min(1,t/_s5())))
@pl(23,_s5,9,(1.7,1.62,1.75,1.75,2.5,2.3),None,"manha")
def f(q,C,t,W,H): t0=t-_s5(); x=lerp(4.2,GX-.1,out(t0/.9)); chao_trator(q,C,.2,2.); an=t0<.8; A(q,C,"ge_mec",x,0,t=t,dy=.03*abs(s_(t*8))*an,rol=.03*s_(t*8)*an); cont(q,W,H,10)
@pl(24,0,9,(1.85,1.85,1.68,1.68,1.6,1.4),None,"manha")
def f(q,C,t,W,H): chao_trator(q,C,.1,2.2); A(q,C,"ge_mec",GX-.1,0,fala=24,t=t,cab=.03*golpe(t,(w(24,"mecânico"),w(24,"trator")),1,.3)); cont(q,W,H,10)
@pl(25,0,9,(-.2,-.2,1.82,1.82,1.2,1.12),None,"manha")
def f(q,C,t,W,H): dr(q,C,"dr_olha",t,fala=25); cont(q,W,H,10)
@pl(26,0,9,(1.75,1.75,1.70,1.70,1.5,1.3),None,"manha")
def f(q,C,t,W,H): chao_trator(q,C,.1,2.2); A(q,C,"ge_mec2",GX-.1,0,fala=26,t=t,rol=.012*s_(t*15)*(t>w(26,"aqui",True))); cont(q,W,H,10)
# ================= 27-31. o sofá =================
@pl(27,0,9,(.4,1.0,1.95,1.95,2.9,2.7),(.1,.1,1.95,1.95,4.7,4.5),"tarde")
def f(q,C,t,W,H):
    L_=dur(27,W,H); k=max(0,t-.5)/(L_-.5); passo=(int(t*2.6)+ez((t*2.6)%1*1.6)); x=-2.9+k*3.9; X0=-2.9 if W>H else -2.1; DX=3.9 if W>H else 2.4
    A(q,C,"tr_lencol",X0+(passo/2.6-.5)/(L_-.5)*DX if t>.5 else X0,1.0,larg=2.5,dy=.05*abs(s_(t*2.6*math.pi)),rol=.018*s_(t*2.6*math.pi)); cont(q,W,H,40)
@pl(28,0,9,(-1.35,-1.35,1.82,1.82,1.2,1.12),(-1.45,-1.45,1.82,1.82,1.95,1.9),"tarde")
def f(q,C,t,W,H): prod(q,C,"do_ue",t,fala=28,cab=0); cont(q,W,H,40)
def sofa(l):
    def f(q,C,t,W,H): A(q,C,"tr_lencol",1.75,1.1,larg=2.5); A(q,C,"ge_sofa",GX-.35 if W>H else GX-.25,-.1,fala=l,t=t,rol=.01*s_(t*21)); cont(q,W,H,40)
    return f
pl(29,0,9,(1.6,1.6,1.70,1.70,1.75,1.65),(1.75,1.75,1.70,1.70,2.2,2.1),"tarde")(sofa(29))
@pl(30,0,9,(-1.3,-1.3,1.82,1.82,1.5,1.45),(-1.45,-1.45,1.82,1.82,1.95,1.9),"tarde")
def f(q,C,t,W,H): prod(q,C,"do_bracos",t,fala=30); cont(q,W,H,40)
pl(31,0,9,(1.6,1.62,1.70,1.70,1.6,1.3),(1.75,1.75,1.70,1.70,2.1,1.9),"tarde")(sofa(31))
# ================= 32-33. o plano =================
@pl(32,0,9,(-.75,-.7,1.66,1.66,2.1,1.95))
def f(q,C,t,W,H):
    A(q,C,"do_entrega",-1.45,0,t=t,vida=1.); a=w(32,"plano"); L_=[(w(32,"colhe"),"✓ colhe"),(w(32,"paga"),"✓ paga"),(w(32,"quando",k=-1),"✓ quando")]
    if t>a: doc(q,W*.70,H*.46,520,"PLANO",[n.replace("✓ ","• ").upper() for b,n in L_ if t>b],None,mola((t-a)/.25))
    cont(q,W,H,55)
@pl(33,0,9,(-.95,-.98,1.82,1.82,1.65,1.5),(-.42,-.42,1.82,1.82,2.3,2.15))
def f(q,C,t,W,H):
    A(q,C,"dr_final",-.42,0,fala=33,t=t,cab=.035*golpe(t,(w(33,"não"),w(33,"sessenta"),w(33,"falência")),1,.3)); a=w(33,"pausa"); b=w(33,"sessenta"); X=W*.27 if W>H else W/2
    if t>a: poe(q,letra("PAUSA ≠ PERDÃO",66 if W>H else 84,(255,255,255),.05,(14,20,44,235),800,0,AZ),X,H*.30 if W>H else H*.115,mola((t-a)/.22))
    if t>b: poe(q,letra("60 DIAS PRO PLANO",60 if W>H else 72,(255,255,255),.05,VM+(255,),800,0,(255,255,255)),X,H*.48 if W>H else H*.18,mola((t-b)/.22))
    lei(q,W,H,"Lei 11.101/2005, art. 53",t,b,T[33]["n"]/24-.1) if W>H else None
# ================= 34-35. o voto =================
def _s6(): return w(34,"adubo")-.45
@pl(34,0,_s6,(1.25,1.35,1.75,1.75,2.5,2.4))
def f(q,C,t,W,H): cobradores(q,C,2.,False,ordem=()); A(q,C,"di_voto",IX+.10,.2,t=t,vida=5.); A(q,C,"ad_pensa",AX+.1,0,t=t,vida=4.); A(q,C,"ge_bico",GX+.02,.3,t=t,vida=3.); cont(q,W,H,90)
@pl(34,_s6,9,(.25,.3,1.74,1.74,1.6,1.45))
def f(q,C,t,W,H):
    A(q,C,"ad_pensa",AX+.15,0,t=t,vida=4.,cab=0)
    for a,n,s,cor,y in((w(34,"quebrada"),"QUEBRADA","PAGA 1 VEZ",(120,26,30,240),.30),(w(34,"colhendo"),"COLHENDO","COMPRA TODO ANO",(24,96,62,240),.60)):
        if t>a: poe(q,letra("FAZENDA "+n,50,OURO,.05,(14,20,44,235)),W*.24,H*(y-.082),mola((t-a)/.2)); poe(q,letra(s,62,(255,255,255),.05,cor,800,0,(255,255,255)),W*.24,H*(y+.03),mola((t-a-.15)/.2))
    cont(q,W,H,90)
def _s7(): return w(35,"trator")-.30
@pl(35,0,_s7,(1.25,1.25,1.95,1.95,2.5,2.35))
def f(q,C,t,W,H):
    A(q,C,"di_voto",IX+.05,.1,t=t,vida=5.); A(q,C,"ad_voto",AX,0,t=t,vida=4.); A(q,C,"ge_bico",GX,.3,t=t,vida=3.); b=w(35,"aprovado"); k=(t-b)/.15
    if t>b: poe(q,letra("PLANO APROVADO",120,(255,255,255),.05,(24,96,62,245),800,-4,(255,255,255)),W*.40,H*.80,1+.9*(1-min(1,k)),min(1,k*1.5))
    cont(q,W,H,90)
@pl(35,_s7,9,(.0,.35,1.95,1.95,3.2,2.9),None,"col")
def f(q,C,t,W,H): t0=t-_s7(); A(q,C,"tr_colhe_b",-1.6+t0*1.0,.9,larg=4.2,dy=.012*abs(s_(t*13))); cont(q,W,H,175)
# ================= 36-38. a parcela =================
@pl(36,0,9,(.75,.8,1.80,1.80,1.95,1.85),None,"col")
def f(q,C,t,W,H): A(q,C,"ge_fr",1.75,.1,t=t,vida=3.); A(q,C,"do_paga",.15,0,fala=36,t=t); cont(q,W,H,180)
@pl(37,0,9,(1.6,1.62,1.66,1.66,1.5,1.35),None,"col")
def f(q,C,t,W,H): A(q,C,"ge_bico",1.75,.1,fala=37,t=t,rol=.02*s_(t*12)*golpe(t,(w(37,"trator"),),1,.4)); cont(q,W,H,180)
@pl(38,0,9,(.25,.3,1.82,1.82,1.9,1.85),None,"col")
def f(q,C,t,W,H): A(q,C,"tr_colhe3",-1.2+t*1.1,2.8,larg=4.2,dy=.012*abs(s_(t*13))); A(q,C,"do_bracos",-.35,-.1,fala=38,t=t); cont(q,W,H,180)
# ================= 39. para a câmera =================
@pl(39,0,9,(-.42,-.42,1.82,1.82,1.75,1.45),(-.42,-.42,1.82,1.82,2.3,2.05),"col")
def f(q,C,t,W,H):
    A(q,C,"dr_final",-.42,0,fala=39,t=t,cab=.035*golpe(t,(w(39,"apertou"),w(39,"advogado"),w(39,"toda")),1,.3)); k=min(1,t/.25,(2.4-t)/.2); X,Y=(W*.23,H*.70) if W>H else (W/2,230)
    if W<H and t>w(39,"nem")-.2: j=mola((t-w(39,"nem")+.2)/.2); poe(q,letra("PAUSA ≠ PERDÃO",84,(255,255,255),.05,(14,20,44,235),800,0,AZ),W/2,215,j); poe(q,letra("SEM PLANO EM 60 DIAS:\nRISCO DE FALÊNCIA",66,(255,255,255),.05,VM+(255,),800,0,(255,255,255)),W/2,385,j)
    if 0<k: poe(q,letra("Dr. Pelicioni",84 if W>H else 104,OURO,.1,None,800,0,None,"Cinzel.ttf"),X,Y,1,k); poe(q,letra("advogado",46 if W>H else 54,(255,250,238),.12,None,700),X,Y+82,1,k)
# ================= 40-42. o chefe =================
def _s8(): return w(40,"só")-.10
@pl(40,0,_s8,(1.0,1.6,1.75,1.75,2.5,2.4),(1.1,1.5,1.75,1.75,3.2,3.1),"col")
def f(q,C,t,W,H): A(q,C,"ge_fr",.9+t*.55,0,espelho=True,t=t,dy=.03*abs(s_(t*7)),rol=.03*s_(t*7))
@pl(40,_s8,9,(1.75,2.1,2.0,2.0,2.5,2.2),(2.0,2.1,2.0,2.0,3.7,3.5),"col")
def f(q,C,t,W,H): A(q,C,"ch_fr",2.75,.2,t=t); A(q,C,"ge_para" if t>w(40,"esperando") else "ge_fr",1.45,0,espelho=True,t=t)
@pl(41,0,9,(1.72,1.75,1.95,1.95,1.8,1.7),(1.6,1.6,1.72,1.72,2.3,2.1),"col")
def f(q,C,t,W,H):
    if W>H: A(q,C,"ch_fr",2.42,.35,t=t)
    A(q,C,"ge_controle",1.35 if W>H else 1.45,0,fala=41,t=t,rol=.016*s_(t*33)); 
    for a in(w(41,"pausa"),w(41,"pausa",k=1)): poe(q,icone(170),W*.60 if W>H else W*.72,H*.30 if W>H else H*.2,mola((t-a-.05)/.15),max(0,1-(t-a)/.45)) if t>a else None
@pl(42,0,9,(.0,.05,1.82,1.82,1.7,1.5),(-.3,-.3,1.82,1.82,2.1,1.9),"col")
def f(q,C,t,W,H): A(q,C,"do_bracos",-.35 if W>H else -.3,0,fala=42,t=t,cab=0)

# ================= 43. tela final do YouTube: 9 s com espaço para o próximo vídeo e o botão de inscrição =================
@pl(43,0,9.5,(.2,.9,2.1,2.1,3.3,3.0),None,"col")
def f(q,C,t,W,H):
    A(q,C,"tr_colhe_b",-3.4+t*.62,1.6,larg=4.2,dy=.012*abs(s_(t*13))); k=ez((t-.3)/.5)
    poe(q,letra("Dr. Pelicioni",96,OURO,.1,None,800,0,None,"Cinzel.ttf"),W/2,120-30*(1-k),1,k); poe(q,letra("Me segue pra proteger a sua terra",58,(255,255,255),.12),W/2,225-30*(1-k),1,k)
