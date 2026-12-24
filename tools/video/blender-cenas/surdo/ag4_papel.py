import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
rng=np.random.default_rng(7)
def F(t,p="Jost",w=700):
    f=ImageFont.truetype(f"../filho/{p}.ttf",t); f.set_variation_by_axes([w]); return f
W,H=1000,1300; K=(36,24,30); V=(158,18,26)
def ruido(w,h,s):
    n=cv2.GaussianBlur(rng.normal(0,1,(h,w)).astype(np.float32),(0,0),s); return (n-n.min())/(n.max()-n.min())
im=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
d.rounded_rectangle((8,8,W-8,H-8),14,fill=(250,238,212,255),outline=(26,18,24,255),width=9)
# textura do papel
a=np.array(im).astype(np.float32); t=(ruido(W,H,40)-.5)*26+(ruido(W,H,1.2)-.5)*14; m=(a[...,0]>200)[...,None]; a[...,:3]+=m*t[...,None]; a[...,:3]-=m*np.linspace(0,12,H)[:,None,None]
im=Image.fromarray(np.clip(a,0,255).astype(np.uint8)); d=ImageDraw.Draw(im)
d.rectangle((44,44,W-44,H-44),outline=(120,86,70,255),width=5); d.rectangle((58,58,W-58,H-58),outline=(120,86,70,255),width=2)
tx=lambda y,s,t,c,p="Jost",w=700: d.text((W/2,y),t,font=F(s,p,w),fill=c+(255,),anchor="mm")
s=120
while F(s,"Cinzel",800).getlength("PROCURAÇÃO")>820: s-=2
tx(180,s,"PROCURAÇÃO",K,"Cinzel",800); d.line((150,268,W-150,268),fill=(120,86,70,255),width=5)
def lin(y,x1): d.rounded_rectangle((110,y-5,x1,y+5),5,fill=(158,146,138,255))
for y,x in((330,890),(384,890),(438,620)): lin(y,x)
tx(530,92,"pode",K,"Jost",600); tx(672,178,"VENDER",V,"Jost",900); tx(812,98,"a fazenda",K,"Jost",700)
for y,x in((910,890),(964,890),(1018,560)): lin(y,x)
d.line((230,1180,770,1180),fill=K+(255,),width=6)
# rubrica
u=np.linspace(0,1,260); xs=300+400*u+26*np.sin(u*38); ys=1140-50*np.sin(u*33)*(1-.65*u)-10*np.sin(u*9)
d.line(list(zip(xs,ys)),fill=(28,44,120,255),width=7,joint="curve")
tx(1212,34,"assinatura",(120,86,70),"Jost",600)
im.save("tx/p_proc.png")
# carimbo cheio: vermelho com letra creme
c=Image.new("L",(1100,330),0); e=ImageDraw.Draw(c); e.rounded_rectangle((10,10,1090,320),36,outline=255,width=16); e.rounded_rectangle((40,40,1060,290),20,fill=255)
s=220
while F(s,"Jost",900).getlength("CANCELADA")>950: s-=2
e.text((550,165),"CANCELADA",font=F(s,"Jost",900),fill=0,anchor="mm")
A=np.array(c).astype(np.float32)/255; A*=np.clip((ruido(1100,330,1.8)-.26)*10,.15,1)*(.86+.14*ruido(1100,330,30))
L=Image.new("L",(1100,330),0); ImageDraw.Draw(L).rounded_rectangle((10,10,1090,320),36,fill=255)
def gira(z):
    r=z.rotate(13,expand=True,resample=Image.BICUBIC); r=r.resize((int(r.width*.84),int(r.height*.84)),Image.LANCZOS); f=Image.new("L",(W,H),0); f.paste(r,((W-r.width)//2,690-r.height//2)); return np.array(f).astype(np.float32)[...,None]/255
b=np.array(im).astype(np.float32); pa=b[...,3:]/255; M=gira(L)*.98*pa; b[...,:3]=b[...,:3]*(1-M)+np.array((250,238,212),np.float32)*M
M=gira(Image.fromarray((A*250).astype(np.uint8)))*pa; b[...,:3]=b[...,:3]*(1-M)+np.array((200,14,26),np.float32)*M
Image.fromarray(b.astype(np.uint8)).save("tx/p_proc_c.png")
# metades (rasgo quase vertical; mesma tela, encaixam na mesma posição)
o=np.array(im).astype(np.float32); y=np.arange(H); f=lambda s:(lambda n:(n-n.mean())/n.std())(cv2.GaussianBlur(rng.normal(0,1,(H,1)).astype(np.float32),(1,0+0) if 0 else (0,0),s)[:,0])
cut=500+34*f(60)+13*f(14)+4*f(3); f2=np.abs(8+5*f(9)+3*f(2.5))+5
X=np.arange(W)[None,:].repeat(H,0); C=cut[:,None]; B=f2[:,None]
fib=np.array((255,252,244),np.float32)
def meia(lado,n):
    z=(C-X) if lado=="e" else (X-C); al=np.clip(z+.5,0,1); q=o.copy(); 
    w=(np.clip((B-z)/1.5+.5,0,1)*(al>0))[...,None]; q[...,:3]=q[...,:3]*(1-w)+(fib-ruido(W,H,1.5)[...,None]*22)*w
    k=np.clip(1-np.abs(z-1.5)/2.6,0,1)[...,None]; q[...,:3]=q[...,:3]*(1-k)+np.array(K,np.float32)*k   # contorno a nanquim no rasgo
    q[...,3]*=al; Image.fromarray(q.astype(np.uint8)).save(f"tx/{n}.png")
meia("e","p_proc_e"); meia("d","p_proc_d")
# poeira
w,h=1400,900; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); al=np.zeros((h,w),np.float32); lu=np.zeros((h,w),np.float32)
for i in range(95):
    px=rng.normal(w/2,w*.17); r=rng.uniform(60,150)*(1-.45*abs(px-w/2)/(w/2)); py=h*.74-abs(rng.normal(0,1))*h*.27*(1-abs(px-w/2)/(w/2))
    b=np.exp(-(((xx-px)/(r*1.15))**2+((yy-py)/r)**2)**2.2); k=.55*b; sh=.5+.5*np.clip(((px-xx)*.6+(py-yy))/r,-1,1)
    lu=lu*(1-k)+sh*k; al=al*(1-k)+k
g=ruido(w,h,30)*.6+ruido(w,h,9)*.4; al*=.72+.5*g
bd=np.clip(np.minimum.reduce([xx,w-xx,yy,h-yy])/130,0,1); al*=bd*bd*(3-2*bd); l=(lu/np.maximum(al,.05)).clip(0,1)[...,None]
col=np.array((172,112,62),np.float32)*(1-l)+np.array((248,212,150),np.float32)*l
Image.fromarray(np.dstack([col,np.clip(al,0,1)*225]).clip(0,255).astype(np.uint8)).save("tx/c_poeira.png")
fo=Image.new("RGB",(2700,1300),(96,140,90)); x=0
for n in("p_proc","p_proc_c"): i=Image.open(f"tx/{n}.png"); fo.paste(i.resize((700,910)),(x,20),i.resize((700,910))); x+=720
for n,dx in(("p_proc_e",0),("p_proc_d",60)): i=Image.open(f"tx/{n}.png").resize((700,910)); fo.paste(i,(x+dx,20),i)
i=Image.open("tx/c_poeira.png").resize((520,334)); fo.paste(i,(2200,300),i); fo.paste(Image.open('tx/c_poeira.png').resize((700,450)),(1980,820),Image.open('tx/c_poeira.png').resize((700,450))); fo.save("ag4_papeis.jpg")
