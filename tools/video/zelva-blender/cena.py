import bpy,math,sys,numpy as np,os,json
from mathutils import Vector
A=sys.argv; M=A[A.index("--")+1:]; CENA=M[0]; esc=float(M[1]); TH=int(M[2]); F=[int(x) for x in M[3:]]; D=os.getcwd()+"/"; SAI={"A":"b","P":"pl"}.get(CENA,"c"); os.makedirs(SAI,exist_ok=True); FPS=24
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; col=sc.collection
sc.render.engine="CYCLES"; sc.cycles.samples=16 if CENA=='P' else 8; sc.cycles.use_denoising=False; sc.cycles.max_bounces=0; sc.cycles.transparent_max_bounces=32; sc.cycles.pixel_filter_type="BLACKMAN_HARRIS"
sc.render.resolution_x=1080; sc.render.resolution_y=1920; sc.render.resolution_percentage=int(esc*100); sc.render.fps=FPS; sc.render.threads_mode="FIXED"; sc.render.threads=TH; sc.render.use_persistent_data=True; sc.view_settings.view_transform="Standard"; sc.render.use_motion_blur=(CENA=='A'); sc.render.motion_blur_shutter=.45
def mat(nome,tex,op=1.0,vert=False):
    m=bpy.data.materials.new(nome); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; n.clear(); o=n.new("ShaderNodeOutputMaterial"); t=n.new("ShaderNodeTexImage"); t.image=bpy.data.images.load(D+tex,check_existing=True); t.extension="EXTEND" if tex in("tx/bg.png","tx/chao.png") else "CLIP"; e=n.new("ShaderNodeEmission"); tr=n.new("ShaderNodeBsdfTransparent"); mx=n.new("ShaderNodeMixShader"); k=n.new("ShaderNodeMath"); k.operation="MULTIPLY"; k.inputs[1].default_value=op; l.new(t.outputs[0],e.inputs[0]); l.new(t.outputs[1],k.inputs[0])
    if vert: v=n.new("ShaderNodeVertexColor"); v.layer_name="a"; l.new(v.outputs[0],k.inputs[1])
    l.new(k.outputs[0],mx.inputs[0]); l.new(tr.outputs[0],mx.inputs[1]); l.new(e.outputs[0],mx.inputs[2]); l.new(mx.outputs[0],o.inputs[0]); return m
def malha(nome,v,f,m,uv,alfa=None):
    me=bpy.data.meshes.new(nome); me.from_pydata(v,[],f); me.update(); u=me.uv_layers.new(); u.data.foreach_set("uv",np.array([uv[i] for p in f for i in p],np.float32).ravel())
    if alfa is not None: c=me.color_attributes.new("a","FLOAT_COLOR","POINT"); c.data.foreach_set("color",np.array([(q,q,q,1) for q in alfa],np.float32).ravel())
    ob=bpy.data.objects.new(nome,me); col.objects.link(ob); me.materials.append(m); return ob
def carta(nome,tex,alt,pos,op=1.0,ancx=.5):
    i=bpy.data.images.load(D+tex,check_existing=True); w=alt*i.size[0]/i.size[1]; x,y,z=pos; a=-w*ancx; return malha(nome,[(x+a,y,z),(x+a+w,y,z),(x+a+w,y,z+alt),(x+a,y,z+alt)],[(0,1,2,3)],mat(nome,tex,op),[(0,0),(1,0),(1,1),(0,1)])
# fundo pintado: céu quase vazio, mata lilás, cerca e campo
HB=44; YB=36; carta("bg","tx/bg.png",HB,(9 if CENA=="A" else -6,YB,1.5-HB*.325))
# chão pintado, que se dissolve no campo do fundo
n=60; v=[];uv=[];al=[]
for j in range(n):
    y=-5+j*26/(n-1)
    for i in range(2): x=-12+i*24; v.append((x,y,0)); uv.append(((x+12)/24*1.0,(y+5)/24)); al.append(float(np.clip((15-y)/8,0,1)))
g=malha("chao",v,[(2*j,2*j+1,2*j+3,2*j+2) for j in range(n-1)],mat("chao","tx/chao.png",1,True),uv,al)
def sombra(tex,alt,pos,dx=2.6,dy=.9):
    i=bpy.data.images.load(D+tex,check_existing=True); w=alt*.40; x,y=pos; return malha("s",[(x-w/2,y,.012),(x+w/2,y,.012),(x+w/2+dx,y+dy,.012),(x-w/2+dx,y+dy,.012)],[(0,1,2,3)],mat("s"+tex,tex),[(0,0),(1,0),(1,1),(0,1)])
def gente(nome,arq,alt,pos,rel,vira,zf=None):
    z=np.load(f"tx/{(zf or arq)}_z.npy"); im=bpy.data.images.load(D+f"tx/{arq}.png",check_existing=True); H,Wd=im.size[1],im.size[0]; nx,ny=(110,190) if rel else (2,2); e=alt/H; v=[];uv=[]; hz,wz=z.shape
    for j in range(ny):
        for i in range(nx): a,b=i/(nx-1),j/(ny-1); v.append(((a-.5)*Wd*e,-float(z[min(hz-1,int(b*(hz-1))),min(wz-1,int(a*(wz-1)))])*rel,(1-b)*alt)); uv.append((a,1-b))
    ob=malha(nome,v,[(j*nx+i,(j+1)*nx+i,(j+1)*nx+i+1,j*nx+i+1) for j in range(ny-1) for i in range(nx-1)],mat(nome,f"tx/{arq}.png"),uv); ob.location=pos; ob["vira"]=vira; return ob
if CENA=="A":
    carta("barr","tx/barr.png",4.7,(1.62,6.0,-.05),1,.0); sombra("tx/k_vi_s.png",1.86,(1.50,5.68)); sombra("tx/k_do_s.png",1.8,(-1.02,.55))
    E_=[gente("dono","k_do",1.80,(-1.02,.55,0),.18,.55),gente("viz","k_vi",1.86,(1.42,5.70,0),.22,.75)]
    carta("barr2","tx/barr_b.png",4.5,(2.0,9.6,-.05),.95,.0); carta("barr3","tx/barr_b.png",4.3,(4.6,8.2,-.05),.9,.0)
    for k,(y,x) in enumerate(((2.1,-2.2),(2.1,-4.1),(2.9,-1.7),(2.9,-3.8),(3.8,-1.5),(3.8,-3.9),(4.8,-1.3),(4.8,-3.9),(5.9,-1.2),(5.9,-4.2),(7.4,-1.4),(7.4,-4.8))): carta("fila","tx/fila.png",.62+.03*(k%3),(x+.12*(k%2),y,-.10))
    mo=carta("mourao","tx/mourao.png",1.0,(.345,.03,-.03)); mo.parent=E_[0]; carta("sj","tx/soja.png",.95,(-2.95,-.75,-.12))
    KF=[(0,(-1.55,-2.55,1.40),(.35,5.0,1.45),38),(40,(-1.25,-2.05,1.62),(.62,5.4,1.40),39),(92,(-1.75,-1.75,2.75),(1.15,6.0,1.15),32),(108,(-1.25,-.85,2.60),(1.35,5.9,1.25),33),(122,(.45,3.05,1.62),(1.50,5.7,1.46),40),(178,(.95,3.42,1.50),(1.48,5.72,1.52),50)]
else:
    BOCA=json.load(open("boca.json")); N=len(BOCA)
    carta("barr","tx/barr_b.png",5.0,(1.02,6.4,-.05),1,.0); E_=[gente("viz","k_vi_b",2.02,(.86,5.9,-.02),0,0,"k_vi"),gente("dono","k_do2_b",1.96,(-.80,4.9,.02),0,0,"k_do2")]
    # o personagem olha sempre para a câmera, com pouco relevo: quem gira é o cenário (senão o rosto entorta)
    NM=[f"dr_{b}{p}" for p in("2","") for b in "abcd"]; D4=[gente(n,n,1.22,(0,2.3,.66),.0,0,"dr2" if n.endswith("2") else "dr") for n in NM]; E_+=D4
    for fr,b in enumerate(BOCA):
        q=b+(4 if 56<=fr<128 else 0)
        for k,o in enumerate(D4): o.hide_render=(k!=q); o.keyframe_insert("hide_render",frame=fr)
    if CENA=="P":
        for o in D4: o.location=(0,0,-90); o.animation_data_clear(); o.hide_render=True
    KF=[(0,(0,.50,1.60),(0,2.4,1.50),47),(N,(0,.64,1.60),(0,2.4,1.51),47)]   # de frente e reto; o corte aproxima, não a câmera girando
    PLANO=lambda fr:(1.50,47+fr*.05) if fr<34 else (1.60,68+(fr-34)*.12) if fr<100 else (1.585,58+(fr-128)*.16)
FIM=KF[-1][0]; cam=bpy.data.objects.new("cam",bpy.data.cameras.new("cam")); col.objects.link(cam); sc.camera=cam; cam.data.sensor_fit="VERTICAL"; cam.data.sensor_height=36
def pega(fr):
    T=[k[0] for k in KF]; V=[np.array([*k[1],*k[2],k[3]],float) for k in KF]; i=max(0,min(len(KF)-2,sum(1 for t in T if t<=fr)-1)); h=T[i+1]-T[i]; t=(fr-T[i])/h; L=len(V)
    tan=lambda j:(V[min(j+1,L-1)]-V[max(j-1,0)])/(T[min(j+1,L-1)]-T[max(j-1,0)])*(.55 if 0<j<L-1 else .8); a,b,c,d=2*t**3-3*t*t+1,3*t*t-2*t**3,t**3-2*t*t+t,t**3-t*t; return V[i]*a+V[i+1]*b+tan(i)*h*c+tan(i+1)*h*d
for fr in range(-1,FIM+2):
    q=pega(max(0,min(FIM,fr))); s=fr/FPS; tr=1 if CENA=="A" else 0; q[5]=q[5] if CENA=="A" else PLANO(max(0,min(FIM,fr)))[0]; p=Vector(q[:3])+Vector((.012*math.sin(s*2.1),0,.010*math.sin(s*2.9+1)))*tr; cam.location=p; cam.rotation_mode="QUATERNION"; cam.rotation_quaternion=(Vector(q[3:6])-p).to_track_quat("-Z","Y"); cam.data.lens=q[6] if CENA=='A' else PLANO(max(0,min(FIM,fr)))[1]; cam.keyframe_insert("location",frame=fr); cam.keyframe_insert("rotation_quaternion",frame=fr); cam.data.keyframe_insert("lens",frame=fr)
    for ob in E_: d=p-ob.location; ob.rotation_euler=(0,0,(math.atan2(d.y,d.x)+math.pi/2)*ob["vira"]); r=.004*math.sin(s*2.4+ob.location.x*3); ob.scale=(1-r*.4,1,1+r); ob.keyframe_insert("rotation_euler",frame=fr); ob.keyframe_insert("scale",frame=fr)
import time
for fr in F:
    p=f"{D}{SAI}/{fr:04d}.png"
    if os.path.exists(p) and len(F)>12: continue
    t=time.time(); sc.frame_set(fr); sc.render.filepath=p; bpy.ops.render.render(write_still=True); print("Q",fr,round(time.time()-t,1),flush=True)
