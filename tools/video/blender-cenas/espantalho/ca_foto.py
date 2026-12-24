from PIL import Image,ImageDraw,ImageFont
W,H=1402,868; w=Image.open('tx/w_seca.png').convert('RGB'); im=Image.new('RGB',(W,H),(252,243,226)); iw,ih=1322,690
c=w.crop((0,410,1024,410+int(1024*ih/iw))).resize((iw,ih),3).convert('RGBA'); m=Image.open('tx/n_milhoseco.png').convert('RGBA')
for x,h,y in((900,560,120),(560,440,240),(1130,430,250)): q=m.resize((int(m.size[0]*h/m.size[1]),h),3); c.alpha_composite(q,(x-q.size[0]//2,y))
im.paste(c.convert('RGB'),(40,40)); d=ImageDraw.Draw(im); d.rectangle((40,40,40+iw,40+ih),outline=(34,24,28),width=7); f=ImageFont.truetype('../filho/Jost.ttf',120); f.set_variation_by_axes([900]); d.text((W/2,798),'MINHA ROÇA',font=f,fill=(34,24,28),anchor='mm'); d.rectangle((0,0,W-1,H-1),outline=(34,24,28),width=9); im.convert('RGBA').save('tx/ca_foto.png')
o=Image.open('tx/do_foto.png').convert('RGBA'); o.paste(im.resize((703,436),1),(161,682)); o.alpha_composite(Image.open('tx/do_foto_dedos.png').convert('RGBA')); o.save('tx/ca_do_foto.png')
b=Image.new('RGB',o.size,(120,120,120)); b.paste(o,(0,0),o); b.save('folha_ca_n2.jpg')
