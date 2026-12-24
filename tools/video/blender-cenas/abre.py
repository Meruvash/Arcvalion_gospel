# Abertura (fala 1): a bota desce de verdade sobre o cenário limpo, pisa, o vizinho voa e a terra muda de cor.
import cv2,numpy as np,math,sys
W,H=1080,1920
R=lambda n:cv2.imread(f"ab/{n}.png").astype(np.float32)
A3,B0,B3,B1,B2,CR,CG=[R(n) for n in ["a3","b0","b3","b1","b2","cr","cg"]]; h,w=A3.shape[:2]; lerp=lambda a,b,t:a+(b-a)*t
def alinha(m,f,mk=None):
    g=lambda x:cv2.GaussianBlur(cv2.cvtColor(x.astype(np.uint8),cv2.COLOR_BGR2GRAY),(0,0),2); M=np.eye(2,3,dtype=np.float32)
    try: c,M=cv2.findTransformECC(g(f),g(m),M,cv2.MOTION_AFFINE,(3,120,1e-5),mk,5)
    except cv2.error as e: print("ecc",e); c=0
    print("alinhamento",round(float(c),4)); return cv2.warpAffine(m,M,(w,h),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REFLECT_101)
B2=alinha(B2,B1); CR=alinha(CR,CG); ch=np.zeros((h,w),np.uint8); ch[int(h*.70):]=255; B0=alinha(B0,B3,ch)
def recorta(im,fundo,x0,y0,x1,y1,lim,minimo):
    d=np.abs(im-fundo).max(2); m=(cv2.GaussianBlur(d,(0,0),1.2)>lim).astype(np.uint8); z=np.zeros_like(m); z[y0:y1,x0:x1]=m[y0:y1,x0:x1]; z=cv2.morphologyEx(z,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); z[:2]=z[2:4]
    n,lb,st,_=cv2.connectedComponentsWithStats(z); z=np.isin(lb,[i for i in range(1,n) if st[i,4]>minimo]).astype(np.uint8); ct,_=cv2.findContours(cv2.copyMakeBorder(z,1,0,0,0,cv2.BORDER_CONSTANT,value=0),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); q=np.zeros((h+1,w),np.uint8); cv2.drawContours(q,ct,-1,1,-1); return q[1:]
mv=recorta(B1,B2,int(w*.43),int(h*.03),int(w*.94),int(h*.40),26,2500); av=cv2.GaussianBlur(cv2.erode(mv,np.ones((3,3),np.uint8)).astype(np.float32),(0,0),.8)
mb=recorta(B0,B3,0,0,w,int(h*.69),30,60000); mb=cv2.copyMakeBorder(mb,60,0,60,60,cv2.BORDER_REPLICATE); mb=cv2.morphologyEx(mb,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(61,61)))[60:,60:-60]; lum=cv2.GaussianBlur(cv2.cvtColor(B0.astype(np.uint8),cv2.COLOR_BGR2GRAY),(0,0),1); fim=np.array([max([0,*np.where((mb[:,x]>0)&(lum[:,x]<78))[0]]) for x in range(w)],np.float32); fim=cv2.medianBlur(np.dstack([fim]*1).reshape(1,w,1).astype(np.float32),5).ravel(); fim=np.array([np.median(fim[max(0,x-24):x+25]) for x in range(w)]); mb[np.mgrid[0:h,0:w][0]>fim[None]+3]=0; mb=cv2.morphologyEx(cv2.copyMakeBorder(mb,60,60,60,60,cv2.BORDER_REPLICATE),cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(45,45)))[60:-60,60:-60].copy(); n_,lb_,st_,_=cv2.connectedComponentsWithStats(mb); mb=(lb_==1+int(np.argmax(st_[1:,4]))).astype(np.uint8); ab=cv2.GaussianBlur(cv2.erode(mb,np.ones((5,5),np.uint8)).astype(np.float32),(0,0),.9); cv2.imwrite("ab/bota_recorte.png",np.dstack([B0,ab*255]).clip(0,255).astype(np.uint8))
hz=np.clip((np.mgrid[0:h,0:w][0]-h*.51)/(h*.07),0,1)[...,None].astype(np.float32); ALTO=A3; BAIXO=A3*(1-hz)+B3*hz
def vis(im,e,fx,fy,dx=0,dy=0,r=0):
    k=max(W/w,H/h)*e; M=cv2.getRotationMatrix2D((fx*w,fy*h),r,k); cx,cy=fx*w,fy*h; px=min(max(fx*W,W-(w-cx)*k),cx*k); py=min(max(fy*H,H-(h-cy)*k),cy*k)
    M[0,2]+=px-cx+dx; M[1,2]+=py-cy+dy; return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101)
yy,xx=np.mgrid[0:h,0:w].astype(np.float32); rng=np.random.RandomState(3); ru=cv2.resize(rng.rand(40,28).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC); dist=np.minimum(np.hypot(xx-.14*w,(yy-.62*h)*1.5),np.hypot(xx-.84*w,(yy-.62*h)*1.5))+ru*70
ez=lambda t:(lambda t:t*t*(3-2*t))(min(1,max(0,t))); P2,P3=23,34
gr=rng.rand(46,5)
def quadro(i):
    if i<P2:
        t=i/(P2-1); y=lerp(-.235,-.03,t**1.5) if t<.84 else lerp(lerp(-.235,-.03,.84**1.5),.16,((t-.84)/.16)**1.6); e=1.0+.10*t; som=ez((t-.05)/.8)
        fu=(ALTO if t<.42 else BAIXO).copy(); 
        if t<.42: fu*=1-hz*.42*som      # a sombra da bota escurece o chão antes de chegar
        else: fu=fu*(1-0)+0
        M=cv2.getRotationMatrix2D((.45*w,0),lerp(3.5,-1.5,t)+.5*math.sin(i*1.9),e); M[1,2]+=y*h
        a=cv2.warpAffine(ab,M,(w,h),borderMode=cv2.BORDER_REPLICATE); b=cv2.warpAffine(B0,M,(w,h),borderMode=cv2.BORDER_REFLECT_101)
        if t>.84: n=int(20+150*(t-.84)/.16)|1; a=cv2.blur(a,(1,n)); b=cv2.blur(b,(1,n))
        q=fu*(1-a[...,None])+b*a[...,None]; q=vis(q,1.0+.05*t,.12,.72,(2+5*t)*math.sin(i*2.6),(2+5*t)*math.cos(i*3.1))
    elif i<P3:
        k=i-P2; s=math.exp(-k*.38); t=k/(P3-P2); u=1-(1-min(1,(k+1)/10))**2
        im=B2.copy()
        M=cv2.getRotationMatrix2D((.67*w,.22*h),lerp(-26,9,u),lerp(.78,1.0,u)); M[1,2]+=lerp(350,6,u); M[0,2]+=lerp(-30,-14,u)
        a=cv2.warpAffine(av,M,(w,h))[...,None]; f=cv2.warpAffine(B1,M,(w,h),borderMode=cv2.BORDER_REPLICATE); im=im*(1-a)+f*a
        q=vis(im,1.04+.12*s+.02*t,.45,.62,26*s*math.sin(k*2.4),34*s*math.cos(k*2.9))
        if k==0: q=q*.78+np.float32([170,215,255])*.24
    else:
        k=i-P3; r=ez((k-3)/14)*1500-60; m=np.clip((r-dist)/60,0,1)[...,None]; im=CR*(1-m)+CG*m; an=np.exp(-((r-dist)/34)**2)[...,None]*(np.abs(CR-CG).max(2,keepdims=True)>14); im=im+an*np.float32([40,150,150])*.45
        t=k/25; q=vis(im,1.16-.14*(1-(1-min(1,t))**2),.5,.02)
    return np.clip(q,0,255).astype(np.uint8)
if __name__=="__main__":
    for i in range(59): cv2.imwrite(f"{sys.argv[1]}/01_{i:03d}.png",quadro(i))
