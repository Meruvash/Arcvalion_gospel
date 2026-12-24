import bpy,math,sys,os,time,numpy as np
from mathutils import Vector,Matrix
A=sys.argv[sys.argv.index("--")+1:]; esc=float(A[0]); spp=int(A[1]); TH=int(A[2]); SAI=A[3]; ALVO=A[4:]; D=os.getcwd()+"/"; os.makedirs(SAI,exist_ok=True); import json
def TXP(n):
    """caminho do desenho; se ainda não chegou, usa um substituto para o ensaio"""
    p=D+f"tx/{n}.png"
    if os.path.exists(p): return p
    base=n.split("/")[-1]; FB=dict(go="co_tq",so="co_fr",ne="do_tq",do="do_fr",dr="dr_fr",cad="dr_co",p="esc_a",b="b_sala",w="w_salao",n="n_caixa",c="c_papel")
    print("FALTA",n,flush=True); return D+f"tx/{FB.get(base.split('_')[0],'n_caixa')}.png"
lerp=lambda a,b,k:a+(b-a)*k; V=lambda *a:Vector(a); vl=lambda a,b,k:Vector(a).lerp(Vector(b),k)
def ez(x): x=min(1,max(0,x)); return x*x*(3-2*x)
def out(x): x=min(1,max(0,x)); return 1-(1-x)**3
def novo():
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; r=sc.render; r.engine="CYCLES"; c=sc.cycles; c.samples=spp; c.use_adaptive_sampling=False; c.use_denoising=False; c.max_bounces=0; c.transparent_max_bounces=40; c.pixel_filter_type="BLACKMAN_HARRIS"; c.filter_width=1.2
    r.resolution_x=1080; r.resolution_y=1920; r.resolution_percentage=int(esc*100); r.fps=24; r.threads_mode="FIXED"; r.threads=TH; r.use_persistent_data=True; sc.view_settings.view_transform="Standard"; r.use_motion_blur=False; r.motion_blur_shutter=.35
    cam=bpy.data.objects.new("cam",bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera=cam; cam.data.sensor_fit="VERTICAL"; cam.data.sensor_height=36; cam.data.clip_end=400; cam.data.dof.use_dof=False; cam.rotation_mode="QUATERNION"; return sc,cam
def mat(tex,op=1.,tom=(1,1,1),rep=False,vc=False,nome=None):
    m=bpy.data.materials.new("m"); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; n.clear(); o=n.new("ShaderNodeOutputMaterial"); t=n.new("ShaderNodeTexImage"); t.name="img"; t.image=bpy.data.images.load(TXP(tex),check_existing=True); t.extension="MIRROR" if rep else "CLIP"; t.interpolation="Linear" if tex[:2] in ("w_","c_","b_") else "Cubic"; e=n.new("ShaderNodeEmission"); x=n.new("ShaderNodeMixRGB"); x.blend_type="MULTIPLY"; x.inputs[0].default_value=1; x.inputs[2].default_value=(*tom,1); tr=n.new("ShaderNodeBsdfTransparent"); mx=n.new("ShaderNodeMixShader"); k=n.new("ShaderNodeMath"); k.operation="MULTIPLY"; k.inputs[1].default_value=op
    l.new(t.outputs[0],x.inputs[1]); l.new(x.outputs[0],e.inputs[0]); l.new(t.outputs[1],k.inputs[0]); 
    if vc: v=n.new("ShaderNodeVertexColor"); v.layer_name="a"; l.new(v.outputs[0],k.inputs[1])
    l.new(k.outputs[0],mx.inputs[0]); l.new(tr.outputs[0],mx.inputs[1]); l.new(e.outputs[0],mx.inputs[2]); l.new(mx.outputs[0],o.inputs[0]); return m
def malha(v,f,uv,m,al=None):
    me=bpy.data.meshes.new("x"); me.from_pydata(v,[],f); u=me.uv_layers.new(); u.data.foreach_set("uv",np.array([uv[i] for p in f for i in p],np.float32).ravel())
    if al is not None: c=me.color_attributes.new("a","FLOAT_COLOR","POINT"); c.data.foreach_set("color",np.array([(q,q,q,1) for q in al],np.float32).ravel())
    o=bpy.data.objects.new("x",me); bpy.context.scene.collection.objects.link(o); me.materials.append(m); return o
CARTAS=[]; PANO=['w_pano1',0]; HOR={'w_pano1':.455,'w_pano2':.50}
def carta(tex,alt,pos,giro="z",espelho=False,op=1.,tom=(1,1,1),ax=.5,ay=0.,rol=0.):
    """desenho recortado; giro: 'z' vira só no eixo vertical para a câmera, 'tudo' fica de frente para a câmera, None fixo"""
    i=bpy.data.images.load(TXP(tex),check_existing=True); w=alt*i.size[0]/i.size[1]; a,b=(-w*ax,-alt*ay); u=[(0,0),(1,0),(1,1),(0,1)]
    if espelho: u=[(1-x,y) for x,y in u]
    o=malha([(a,0,b),(a+w,0,b),(a+w,0,b+alt),(a,0,b+alt)],[(0,1,2,3)],u,mat(tex,op,tom)); o.location=pos; o.rotation_mode="QUATERNION"; o["g"]=giro or ""; o["rol"]=rol; CARTAS.append(o); return o
def mundo(pano=True,teto=True,H0=1.25,gira=0,chao="w_chao",cor=(1,1,1),lad=5.):
    if pano:
        R=42; N=96; C=2*math.pi*R; h=C/4/1.5; z0=H0-h*HOR.get(PANO[0],.5)
        for quad in range(4):
            v=[];uv=[];nn=N//4; q=quad if PANO[1]==0 else quad+1
            al=[]
            for i in range(nn+1):
                a=2*math.pi*(quad*nn+i)/N+gira; u=i/nn; u=u if quad%2==0 else 1-u
                for g,o in((.002,1),(.78,1),(.96,0)): v.append((R*math.sin(a),R*math.cos(a),z0+h*g)); uv.append((u,g)); al.append(o)
            malha(v,[(3*i+j,3*i+3+j,3*i+4+j,3*i+1+j) for i in range(nn) for j in(0,1)],uv,mat(PANO[0],1,cor,True,True),al)
        # abóbada: nuvens largas acima do panorama, sem emenda
        R2=60; v=[];uv=[];M2=8
        for j in range(M2+1):
            e=math.radians(-6+96*j/M2)
            for i in range(N+1): a=2*math.pi*i/N; v.append((R2*math.cos(e)*math.sin(a),R2*math.cos(e)*math.cos(a),R2*math.sin(e))); uv.append((4*i/N,.12+.86*j/M2))
        malha(v,[(j*(N+1)+i,j*(N+1)+i+1,(j+1)*(N+1)+i+1,(j+1)*(N+1)+i) for j in range(M2) for i in range(N)],uv,mat("b_ceu",1,(cor[0]*.97,cor[1]*1.0,cor[2]*1.03),True))
    if not chao: return
    v=[(0,0,0)];uv=[(0,0)];al=[1.]; f=[]; RR=(3,6,10,14,18,23,28); N=48
    for r in RR:
        for i in range(N): a=2*math.pi*i/N; x,y=r*math.cos(a),r*math.sin(a); v.append((x,y,0)); uv.append((x/lad,y/lad)); al.append(float(np.clip((26-r)/16,0,1)))
    for i in range(N): f.append((0,1+i,1+(i+1)%N))
    for k in range(len(RR)-1):
        for i in range(N): j=(i+1)%N; f.append((1+k*N+i,1+(k+1)*N+i,1+(k+1)*N+j,1+k*N+j))
    malha(v,f,uv,mat(chao,1,cor,True,True),al)
def sombra(pos,w,h,op=.55,rot=0):
    o=malha([(-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0)],[(0,1,2,3)],[(0,0),(1,0),(1,1),(0,1)],mat("sombra",op)); o.location=(pos[0],pos[1],.012); o.rotation_euler=(0,0,rot); return o
def papel(alt=.9,n=14):
    """folha de verdade em 3D: curva-se enquanto cai"""
    i=bpy.data.images.load(D+"tx/c_papel.png",check_existing=True); w=alt*i.size[0]/i.size[1]; v=[];uv=[]
    for j in range(n):
        for k in range(n): a,b=k/(n-1),j/(n-1); v.append(((a-.5)*w,(b-.5)*alt,.10*alt*math.sin(a*3.0+b*1.6)*(1+.5*b))); uv.append((a,b))
    o=malha(v,[(j*n+k,j*n+k+1,(j+1)*n+k+1,(j+1)*n+k) for j in range(n-1) for k in range(n-1)],uv,mat("c_papel")); return o
def capim(L,tom=(1,1,1)):
    for x,y,a,e in L: carta("c_tufo",a*.95,(x,y,-.05),"z",e,1,tom)
def vira(o,p):
    g=o["g"]; d=p-o.location
    if g=="z": o.rotation_quaternion=Matrix.Rotation(math.atan2(d.y,d.x)+math.pi/2+o["rol"],3,"Z").to_quaternion()
    elif g=="tudo": o.rotation_quaternion=(o.location-(p-Vector((0,0,1.25)))-Vector((0,0,1.25))).to_track_quat("Y","Z")@Matrix.Rotation(o["rol"],3,"Y").to_quaternion()
def poe(f,a,b,fr,cam,chave):
    k=(fr-a)/(b-a); p,t,l,fo,ab,ro=f(k,fr-a); p=Vector(p); d=(Vector(t)-p).normalized(); up=Vector((0,1,0)) if abs(d.z)>.9 else Vector((0,0,1)); R=d.cross(up).normalized(); U=R.cross(d); eixo=lambda q:(Vector(q)-p).dot(d); fo=eixo(fo[0])*(1-fo[2])+eixo(fo[1])*fo[2] if type(fo) is tuple else eixo(fo); cam.location=p; cam.rotation_quaternion=Matrix((R,U,-d)).transposed().to_quaternion()@Matrix.Rotation(ro,3,"Z").to_quaternion(); cam.data.lens=l; cam.data.dof.focus_distance=fo; cam.data.dof.aperture_fstop=ab
    for o in CARTAS: vira(o,Vector(p))
    if chave: cam.keyframe_insert("location",frame=chave); cam.keyframe_insert("rotation_quaternion",frame=chave)
