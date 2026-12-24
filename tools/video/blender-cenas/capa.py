import sys; sys.argv=['x','longa']; exec(open('compoe.py').read().split('if __name__')[0])
I=cv2.imread("ab/cg.png").astype(np.float32)
def capa(H_,y0,corte,arq):
    e=H_/1536 if H_>1620 else 1080/1024; q=cv2.resize(I,None,fx=e,fy=e,interpolation=cv2.INTER_CUBIC); x=(q.shape[1]-1080)//2; q=q[corte:corte+H_,x:x+1080].copy(); q=(q-128)*1.06+130; y=np.clip((np.mgrid[0:q.shape[0],0:1080][0]-(y0-190))/260,0,1)[...,None]; q*=1-.70*y
    Q=np.zeros((1920,1080,3),np.float32); Q[:q.shape[0]]=q
    for t,s,c,b,d in(("E SE TODA TERRA",104,(255,255,255,255),13,0),("QUE VOCÊ PISASSE",97,(255,255,255,255),13,118),("FOSSE SUA?",158,(255,214,40,255),16,262)): Q=cola(Q,texto(t,J,s,900,c,b),540,y0+d)
    cv2.imwrite(arq,np.clip(Q[:H_],0,255).astype(np.uint8),[1,95])
capa(1920,1365,0,"capa-9x16.jpg"); capa(1350,985,0,"capa-4x5.jpg")
