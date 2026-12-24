"""texturas pequenas da CENAS A (papéis com margem certa, luz, feixe, poeira, gota, anel). python3 ca_tex.py"""
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,random
J="../filho/Jost.ttf"; INK=(34,24,28); PAP=(252,243,226)
def fo(s,w=900): f=ImageFont.truetype(J,s); f.set_variation_by_axes([w]); return f
def cabe(d,t,larg,s):
    while d.textlength(t,font=fo(s))>larg: s-=4
    return fo(s)
def cal(n,topo,dia,cor):
    im=Image.new("RGBA",(1000,1050),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((8,8,992,1042),18,fill=PAP,outline=INK,width=12); d.rounded_rectangle((8,8,992,250),18,fill=(192,28,32),outline=INK,width=12); d.rectangle((14,200,986,244),fill=(192,28,32)); d.line((8,248,992,248),fill=INK,width=12)
    for x in(230,770): d.ellipse((x-30,58,x+30,118),fill=(62,30,34),outline=INK,width=8)
    d.text((500,158),topo,font=fo(140),fill=PAP,anchor="mm"); d.text((500,640),dia,font=cabe(d,dia,820,300),fill=cor,anchor="mm"); im.save(f"tx/{n}.png")
cal("ca_cal_qua","HOJE","QUARTA",INK); cal("ca_cal_qui","HOJE","QUINTA",INK); cal("ca_cal_sex","VENCE","SEXTA",(196,26,34))
def carimbo(n,L,cor,W,H,s,ang):
    im=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((20,20,W-20,H-20),34,fill=(255,246,232,215),outline=cor,width=20)
    for i,t in enumerate(L): d.text((W/2,H*(i+.5)/len(L)*.86+H*.07),t,font=cabe(d,t,W-130,s),fill=cor,anchor="mm")
    a=np.array(im).astype(float); r=np.random.default_rng(4); no=np.array(Image.fromarray((r.random((H//5,W//5))*255).astype(np.uint8)).resize((W,H),3)); a[...,3]*=np.where(no>232,.55,1); Image.fromarray(a.astype(np.uint8)).rotate(ang,3,True).save(f"tx/{n}.png")
carimbo("ca_negado",["NEGADO"],(196,26,34),1000,320,230,12)
carimbo("ca_novo",["NOVO","PRAZO"],(24,122,66),860,560,250,9)
im=Image.new("RGBA",(1000,1300),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((8,8,992,1292),16,fill=PAP,outline=INK,width=12); d.text((500,130),"PEDIDO",font=fo(170),fill=INK,anchor="mm"); d.text((500,270),"DE ALONGAMENTO",font=cabe(d,"DE ALONGAMENTO",820,120),fill=INK,anchor="mm"); d.line((110,360,890,360),fill=INK,width=8)
for i,y in enumerate(range(450,1080,84)): d.line((110,y,890-(i%3)*110,y),fill=(150,128,112),width=14)
d.line([(150+k*8,1180+np.sin(k*.55)*(44-k*.45)) for k in range(56)],fill=(40,50,130),width=11,joint="curve"); im.save("tx/ca_pedido.png")
def rad(n,cor,p,W=512,H=512):
    y,x=np.mgrid[0:H,0:W]; r=np.hypot((x-W/2)/(W/2),(y-H/2)/(H/2)); a=np.clip(1-r,0,1)**p*255; o=np.zeros((H,W,4)); o[...,:3]=cor; o[...,3]=a; Image.fromarray(o.astype(np.uint8)).save(f"tx/{n}.png")
rad("ca_luz",(255,206,110),1.7); rad("ca_branco",(238,236,255),1.0); rad("ca_escuro",(20,12,40),.8)
# feixe da lanterna: cone para a direita, ponta em x=0
H,W=400,1000; y,x=np.mgrid[0:H,0:W]; u=x/W; la=(.05+.42*u)*H; v=np.abs(y-H/2)/la; a=np.clip(1-v,0,1)**.7*(1-u)**1.1*190*np.clip(u*30,0,1); o=np.zeros((H,W,4)); o[...,:3]=(255,232,150); o[...,3]=a; Image.fromarray(o.astype(np.uint8)).save("tx/ca_feixe.png")
# escuridão do vidro da janela
im=Image.new("RGBA",(60,80),(44,40,92,255)); d=ImageDraw.Draw(im); d.rectangle((0,0,59,79),outline=(26,20,52),width=6); d.line((30,0,30,80),fill=(26,20,52),width=5); d.line((0,40,60,40),fill=(26,20,52),width=5); im.save("tx/ca_vidro.png")
# grão de poeira, palha, gota, anel de respingo, folha seca
r=random.Random(5)
def blob(n,cor,ink):
    im=Image.new("RGBA",(240,240),(0,0,0,0)); d=ImageDraw.Draw(im); P=[(120+ (78+r.uniform(-16,16))*np.cos(a),120+(66+r.uniform(-16,16))*np.sin(a)) for a in np.linspace(0,6.28,9)[:-1]]; d.polygon(P,fill=cor); d.line(P+P[:2],fill=ink,width=12,joint="curve"); im.save(f"tx/{n}.png")
blob("ca_grao",(206,150,92),(70,38,24))
im=Image.new("RGBA",(400,90),(0,0,0,0)); d=ImageDraw.Draw(im); P=[(10,60),(140,38),(270,34),(390,16),(280,56),(150,64)]; d.polygon(P,fill=(238,190,72)); d.line(P+[P[0]],fill=(66,38,16),width=9,joint="curve"); im.save("tx/ca_palha.png")
im=Image.new("RGBA",(480,720),(0,0,0,0)); d=ImageDraw.Draw(im); T=np.linspace(0,1,40); P=[(240-205*np.sin(np.pi*t)**1.0*t**1.1*1.25,20+660*t) for t in T]; P=P+[(480-x,y) for x,y in P[::-1]]; d.polygon(P,fill=(120,196,240)); d.line(P+P[:2],fill=(24,30,60),width=22,joint="curve"); d.ellipse((130,420,190,540),fill=(235,248,255)); im.save("tx/ca_gota.png")
im=Image.new("RGBA",(512,512),(0,0,0,0)); d=ImageDraw.Draw(im); d.ellipse((30,30,482,482),outline=(214,228,255,230),width=20); d.ellipse((130,130,382,382),outline=(214,228,255,140),width=12); im.save("tx/ca_anel.png")
S=Image.new("RGB",(1500,900),(100,100,110)); 
for i,n in enumerate("ca_cal_qua ca_cal_qui ca_cal_sex ca_negado ca_novo ca_pedido ca_luz ca_feixe ca_vidro ca_grao ca_palha ca_gota ca_anel".split()): m=Image.open(f"tx/{n}.png"); m.thumbnail((200,290)); S.paste(m,((i%7)*212,(i//7)*300),m)
S.save("folha_ca_tex.jpg")
im=Image.new("RGBA",(300,300),(0,0,0,0)); d=ImageDraw.Draw(im); d.ellipse((14,14,286,286),fill=(246,190,40),outline=(60,34,12),width=20); d.ellipse((62,62,238,238),outline=(170,108,16),width=12); d.arc((80,80,200,200),180,260,fill=(255,240,170),width=16); im.save("tx/ca_moeda.png")
im=Image.new("RGBA",(60,64),(40,44,92,255)); d=ImageDraw.Draw(im); d.rectangle((0,0,59,63),outline=(22,18,44),width=4); d.line((30,0,30,64),fill=(22,18,44),width=4); d.line((0,32,60,32),fill=(22,18,44),width=4); im.save("tx/ca_vidro.png")
# lufada de poeira a nanquim
m=Image.new("L",(600,460),0); d=ImageDraw.Draw(m)
for x,y,q in((150,270,110),(270,190,140),(400,200,125),(470,290,100),(330,310,125),(210,320,100)): d.ellipse((x-q,y-q,x+q,y+q),fill=255)
e=m.filter(ImageFilter.MinFilter(17)); im=Image.new("RGBA",(600,460),(0,0,0,0)); im.paste((74,42,26,255),(0,0),m); im.paste((226,176,122,255),(0,0),e); l=Image.new("L",(600,460),0); d=ImageDraw.Draw(l)
for x,y,q in((250,170,110),(385,180,92),(150,250,80)): d.ellipse((x-q,y-q,x+q,y+q),fill=255)
from PIL import ImageChops
im.paste((246,208,158,255),(0,0),ImageChops.multiply(l,e)); d=ImageDraw.Draw(im)
for b in((200,250,330,360),(360,200,470,310)): d.arc(b,20,150,fill=(74,42,26,255),width=11)
im=im.crop(im.getbbox()); im.save("tx/ca_po.png")
