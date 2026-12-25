"""Bocas do Rhubarb (A a H e X) e piscada feitas sobre o próprio desenho: a linha do lábio se abre, o queixo desce e o vão recebe dentes e língua."""
import cv2,numpy as np,sys
# forma: abertura (em meias-larguras), largura, dentes de cima, dentes de baixo, língua
F=dict(X=(0,1,0,0,0),A=(0,.95,0,0,0),B=(.17,1,.75,.0,0),C=(.40,.97,.30,0,.35),D=(.64,.93,.24,0,.42),E=(.44,.76,.16,0,.35),F=(.27,.74,0,0,0),G=(.13,.95,1,0,0),H=(.42,.96,.28,0,.75))
# base: canto esquerdo, canto direito, meio do lábio, olhos (cx,cy,meia largura)
P=dict(dr_p_close=((395,905),(670,912),(533,891),[(365,575,66),(682,572,66)]),dr_p_papel=((400,303),(514,301),(460,296),[(384,193,32),(496,194,25)]),
dr_p_bracos=((430,390),(569,389),(500,383),[(427,258,33),(566,257,33)]),dr_p_aponta=((452,420),(572,421),(510,412),[(443,272,33),(585,272,33)]),
n_cafe=((421,401),(586,398),(503,410),[]),n_vcorre=((496,281),(598,281),(549,271),[]),n_fabraco=((467,160),(530,160),(501,164),[]),dr_p_tq_fecha=((576,576),(741,554),(662,565),[(539,366,45),(711,351,32)]))
import json,glob
for _p in glob.glob('pontos_*.json'):
    for _n,_v in json.load(open(_p)).items(): P[_n]=(tuple(_v[0]),tuple(_v[1]),tuple(_v[2]),[tuple(o) for o in _v[3]])
def boca(im,p,f,pisca=False):
    ab,la,dt,db,li=F[f]; (x0,y0),(x1,y1),(xm,ym),olhos=p; h,w=im.shape[:2]; hw=np.hypot(x1-x0,y1-y0)/2; cx,cy=(x0+x1)/2,(y0+y1)/2; an=np.arctan2(y1-y0,x1-x0); sag=((ym-cy)*np.cos(an)-(xm-cx)*np.sin(an))
    o=im.astype(np.float32); Y,X=np.mgrid[0:h,0:w].astype(np.float32); c,s=np.cos(an),np.sin(an); u=((X-cx)*c+(Y-cy)*s)/hw; v=(-(X-cx)*s+(Y-cy)*c)/hw
    L=lambda q:sag/hw*np.maximum(0,1-q*q)   # linha do lábio
    if ab>0 or la!=1:
        # 1) bico: puxa os cantos para o meio
        pu=(1/la-1)*np.exp(-(u/1.25)**4-((v-.05)/.75)**4); us=u*(1+pu)
        # 2) queixo: abaixo do lábio, a fonte sobe
        W=np.sqrt(np.clip(1-us*us,0,1)); jaw=.62*ab*np.exp(-(us/1.35)**4); D=np.maximum(ab*W,0); l=L(us); 
        fora=np.clip((np.abs(us)-.85)/.5,0,1); base=np.where(np.abs(us)<1,D,0); q=v-l; fall=np.clip(1-(q-ab)/1.75,0,1); fall=fall*fall*(3-2*fall)
        drop=np.where(q>0,np.maximum(base,jaw*np.clip(q/.5,0,1))*np.where(q>base,fall,1),0); vs=v-drop; dentro=(q>0)&(q<base)&(np.abs(us)<1)
        mx=(cx+(us*c-vs*s)*hw).astype(np.float32); my=(cy+(us*s+vs*c)*hw).astype(np.float32); o=cv2.remap(o,mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
        if ab>0:
            k=np.where(base>1e-3,q/np.maximum(base,1e-3),9); esc=np.array((26,16,48),np.float32); t=np.array((226,236,246),np.float32); lg=np.array((84,74,196),np.float32); m=np.broadcast_to(esc,(h,w,3)).copy()
            lx=us/.62; ly=(q-(ab*(1.02-li*.55)))/max(ab*.62,.01)
            if li: g=np.clip((1-(lx*lx+np.minimum(ly,0)**2))*6,0,1)*(1 if li else 0); m=m*(1-g[...,None])+lg*g[...,None]
            if dt:
                e=dt*ab if dt<1 else ab*.86; bord=np.clip((e*(1-.35*us*us)-q)*hw*.9,0,1)*np.clip((.93-np.abs(us))*12,0,1); m=m*(1-bord[...,None])+t*bord[...,None]; som=np.clip(1-q/(.06),0,1)*.55*bord; m=m*(1-som[...,None])
            a=np.clip(np.minimum(q,base-q)*hw*1.1,0,1)*(np.abs(us)<1); a=cv2.GaussianBlur(a.astype(np.float32),(0,0),.6)[...,None]; o[...,:3]=o[...,:3]*(1-a)+m*a
            tr=max(1.6,hw*.030); d=np.abs(base-q)*hw; li_=np.clip(tr-d,0,1)*(np.abs(us)<.985)*(q>-.02)*.9; li_=np.maximum(li_,np.clip(tr*1.15-np.abs(q)*hw,0,1)*(np.abs(us)<1)); o[...,:3]=o[...,:3]*(1-li_[...,None])+np.array((22,18,30),np.float32)*li_[...,None]
    if pisca:
        for ex,ey,r in olhos:
            uu=(X-ex)/r; vv=(Y-ey)/r; am=o[int(ey-.62*r):int(ey-.50*r),int(ex-.3*r):int(ex+.3*r),:3].reshape(-1,3); cor=np.percentile(am,60,axis=0); g=np.clip((1-(uu/1.08)**2-(vv/.50)**2)*5,0,1)[...,None]; o[...,:3]=o[...,:3]*(1-g)+cor*g
            arc=.20*(1-uu*uu)+.04; ln=np.clip(max(2,r*.085)*(1.15-.5*np.abs(uu))-np.abs(vv-arc)*r,0,1)*(np.abs(uu)<1.0); o[...,:3]=o[...,:3]*(1-ln[...,None])+np.array((20,16,26),np.float32)*ln[...,None]
    return np.clip(o,0,255).astype(np.uint8)
if __name__=="__main__":
    if sys.argv[1]=="tudo":
        import os; os.makedirs("tx/b",exist_ok=True)
        from concurrent.futures import ProcessPoolExecutor
        global g
        def g(a): n,f,p=a; cv2.imwrite(f"tx/b/{n}_{f}{'p' if p else ''}.png",boca(cv2.imread(f"tx/{n}.png",-1),P[n],f,p))
        with ProcessPoolExecutor(4) as ex: list(ex.map(g,[(n,f,p) for n in (sys.argv[2:] or P) for f in F for p in((0,1) if P[n][3] else (0,))]))
        sys.exit()
    T=[]
    for n in sys.argv[1:]:
        im=cv2.imread(f"tx/{n}.png",-1); (x0,y0),(x1,_),_,e=P[n]; hw=(x1-x0)/2; cx=(x0+x1)//2; bx=[max(0,int(cx-2.6*hw)),max(0,int(y0-3.0*hw)),int(cx+2.6*hw),int(y0+2.3*hw)]
        for k,f in enumerate("AXBDFG"): q=boca(im,P[n],f,k==0); a=q[...,3:]/255; q=(q[...,:3]*a+200*(1-a))[bx[1]:bx[3],bx[0]:bx[2]]; q=cv2.resize(q.astype(np.uint8),(330,330)); cv2.putText(q,f,(8,34),0,1.1,(0,0,255),3); T.append(q)
    cv2.imwrite("f.jpg",np.vstack([np.hstack(T[i:i+6]) for i in range(0,len(T),6)]))
