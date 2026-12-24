"""consertos da auditoria: mecha opaca, crachá branco, cruz igual à do ge_congela, lanterna solta. Parte sempre de tmp/ca_bk"""
import cv2,numpy as np,glob,os
K='tmp/ca_bk/'; HAIR=np.array((66,142,208),np.float32)
G=[(399,358),(404,343),(411,331),(427,318),(446,308.6),(468.6,304),(488.6,306),(503,312),(514,321),(524,331),(536,338),(546,339),(556,335),(562,326),(561,331),(551,340),(538.6,344),(526,341),(513,331),(497,322),(481,317),(468.6,317),(454,318.6),(441,323.6),(427,334),(418.6,343),(414,348.6)]
B=[(481,41),(494,27),(514,13.6),(540,6),(561,4),(583,7),(604,13),(628.6,25.7),(645.7,40),(660,57),(672,80),(684,94),(700,104),(720,111),(738,105),(748,96),(752,86),(751,96),(742,107),(725,115),(712,117),(695,112),(680,102),(668,92),(660,83),(640,61),(618.6,47),(594,37),(568.6,34.6),(551,36),(540,41)]
C=[(349,82),(364,60),(388,36),(418,21),(438,12),(466,6),(486,4),(514,8),(542,18),(564,33),(580,52),(592,73),(608,86),(626,91),(644,86),(658,72),(660,74),(648,88),(630,94),(618,96),(638,107),(618,103),(598,92),(570,66),(546,47),(520,35),(486,29.6),(454,31),(430,37),(408,49),(388,64),(380,70)]
E=[(377,74),(390,55),(408,35),(418,23),(442,16),(466,7),(498,5),(522,8.6),(546,16),(568,28),(582,43),(592,61),(599,77),(612,88),(630,93.4),(648,89),(630,95),(618,96),(630,105),(610,97),(588,78),(560,53),(530,38),(500,32),(470,31),(442,38),(416,52),(396,66)]
P=[(549.5,163.7),(562.5,145),(582.5,131),(602.5,118.7),(627.5,111),(647.5,109.5),(670,112.5),(695,121),(712.5,135),(723.7,151),(732.5,165),(745,175),(760,180),(775,176),(783.7,165),(780,175),(770,181),(755,184.5),(737.5,181),(722.5,170),(705,152.5),(685,139),(662.5,131),(642.5,130.5),(617.5,135),(595,143.7),(573.7,156)]
def mecha(i,p,dy=0):
    h,w=i.shape[:2]; m=np.zeros((h*4,w*4),np.uint8); q=(np.array(p,np.float32)+(0,dy))*4; cv2.fillPoly(m,[q.astype(np.int32)],255); m=cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    f=i.astype(np.float32); a=f[...,3]/255; L=np.clip(f[...,:3].max(2)/228,0,1)*a+(1-a); L=np.clip((L-.12)/.78,0,1)*.88+.12
    cor=np.clip(HAIR*L[...,None]*np.array((1,1,1.0)),0,255); k=m[...,None]; o=f.copy(); A=np.maximum(a,m); o[...,:3]=np.where(k>0,(cor*k+f[...,:3]*a[...,None]*(1-k))/np.maximum(k+a[...,None]*(1-k),1e-3),f[...,:3]); o[...,3]=A*255; return o.clip(0,255).astype(np.uint8)
def le(n): return cv2.imread(K+n+'.png',-1)
def gr(n,i,d='tx/'): cv2.imwrite(d+n+'.png',i)
for f in glob.glob(K+'ge_guarda*.png'): n=os.path.basename(f)[:-4]; gr(n,mecha(cv2.imread(f,-1),G),'tx/' if n=='ge_guarda' else 'tx/b/')
gr('ge_carimbo',mecha(le('ge_carimbo'),B)); gr('ge_cofre',mecha(le('ge_cofre'),C))
i=le('ca_perde'); cor=np.median(i[726:732,468:520,:3].reshape(-1,3),0); i[730:810,459:526,:3]=np.where((np.abs(i[730:810,459:526,:3].astype(int)-cor).max(2)>6)[...,None],cor,i[730:810,459:526,:3]); i[20:88,345:374,3]=np.where(i[20:88,345:374,3]<200,0,i[20:88,345:374,3]); i[20:52,374:392,3]=0; gr('ca_perde',mecha(i,E))
for k,dy in enumerate((0,-39.5,-9,-104.3)):
    i=le(f'ge_ponta_{k}')
    if k==0: c=np.median(i[748:754,585:612,:3].reshape(-1,3),0); i[739:749,577:622,:3]=c
    gr(f'ge_ponta_{k}',mecha(i,P,dy))
# lanterna solta
g=le('ge_congela'); n,l,s,c=cv2.connectedComponentsWithStats((g[...,3]>40).astype(np.uint8)); j=l[int(630),int(95)]; assert j; x,y,w,h=s[j][:4]; print('lanterna',s[j]); m=cv2.dilate((l==j).astype(np.uint8),np.ones((5,5))); L=g.copy(); L[...,3]=L[...,3]*m; L=L[y-3:y+h+3,x-3:x+w+3].astype(np.float32)
yy,xx=np.mgrid[0:L.shape[0],0:L.shape[1]]; dx,dy=xx+x-3-131,yy+y-3-683; t=np.radians(-24); u,v=dx*np.cos(t)+dy*np.sin(t),-dx*np.sin(t)+dy*np.cos(t); fora=np.clip((np.hypot(u/25,v/15)-1)*6,0,1)[...,None]; mx,mn=L[...,:3].max(2),L[...,:3].min(2); neu=((mx-mn)<60)[...,None]; L[...,:3]*=np.where(neu,1-.55*fora,1); gr('ca_lanterna',L.astype(np.uint8)); g[...,3]=g[...,3]*(1-m); gr('ca_congela',g)
# cruz: pedaços da cruz solta levados às medidas da cruz do ge_congela
z=cv2.imread(K+'ca_cruz.png',-1); H,W=1399,1016; o=np.zeros((H,W,4),np.float32); q=lambda a:int(round(a/.7))
def pega(x0,y0,x1,y1,X0,Y0,X1,Y1):
    r=cv2.resize(z[q(y0):q(y1),q(x0):q(x1)],(q(X1)-q(X0),q(Y1)-q(Y0)),interpolation=cv2.INTER_CUBIC).astype(np.float32).clip(0,255); d=o[q(Y0):q(Y1),q(X0):q(X1)]; r=r[:d.shape[0],:d.shape[1]]; d=o[q(Y0):q(Y0)+r.shape[0],q(X0):q(X0)+r.shape[1]]; a=r[...,3:]/255; d[...,:3]=np.where(a>0,r[...,:3]*a+d[...,:3]*(1-a),d[...,:3]); d[...,3:]=np.maximum(d[...,3:],r[...,3:])
post=z.copy(); pre=z
def poste():
    global z
    r=z[:, q(312):q(384)].copy(); r[q(283):q(367)]=cv2.resize(r[q(375):q(459)],(r.shape[1],q(367)-q(283))); hh=int(962/.7); r=cv2.resize(r,(r.shape[1],hh)); X=np.zeros((H,W,4),np.uint8); X[:hh,q(312):q(312)+r.shape[1]]=r; yy,xx=np.mgrid[0:H,0:W].astype(np.float32); des=(6-4*yy/H)/.7; return cv2.remap(X,xx-des,yy,cv2.INTER_LINEAR)
o[:]=poste(); pega(540,246,585,288,546,246,591,278); pega(3,286,702,326.5,5,274,709,322.5); pega(3,326.5,702,365,5,322.5,709,365); gr('ca_cruz',o.clip(0,255).astype(np.uint8))
def ch(i): a=i[...,3:]/255.; return (i[...,:3]*a+np.array((255,120,255))*(1-a)).astype(np.uint8)
r=lambda n:ch(cv2.imread(f'tx/{n}.png',-1)); T=[]
for n,x,y in(('ge_guarda',360,280),('ge_carimbo',440,0),('ge_cofre',330,0),('ca_perde',330,0)): T.append(cv2.resize(r(n)[y:y+160,x:x+340],(1020//2*1,240)))
T+= [cv2.resize(r(f'ge_ponta_{k}')[d:d+160,500:840],(510,240)) for k,d in enumerate((60,20,50,0))]
cv2.imwrite('folha_s1.jpg',np.vstack([np.hstack(T[:4]),np.hstack(T[4:])]))
a,b=r('ca_congela'),r('ca_cruz'); l=r('ca_lanterna'); l=cv2.resize(l,None,fx=3,fy=3); mm=cv2.addWeighted(a,.5,b,.5,0); l=cv2.copyMakeBorder(l,0,1399-l.shape[0],0,0,0); pb=cv2.resize(r('ca_perde')[700:840,430:560],(390,420)); l[700:1120,:min(390,l.shape[1])]=pb[:,:l.shape[1]]
cv2.imwrite('folha_s2.jpg',cv2.resize(np.hstack([a,b,mm,l]),None,fx=.55,fy=.55))
