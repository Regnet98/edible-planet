import bpy, numpy as np, math
from scipy.ndimage import map_coordinates
R=np.random.default_rng(7)
VOL=[np.random.default_rng(i).random((32,32,32)) for i in range(6)]
def noise(P,f=1.,oct=4,seed=0): # P (...,3) → 约 -1..1
    o=0;a=1;t=0
    for k in range(oct): o=o+a*(map_coordinates(VOL[(seed+k)%6],(np.moveaxis(P,-1,0)*f*2**k+seed*7.3+k*3.1),order=1,mode='grid-wrap')-.5);t+=a;a*=.5
    return o/t*3.2
def hexc(c): c=np.array([int(c[i:i+2],16)/255 for i in(1,3,5)]); return np.where(c<.04045,c/12.92,((c+.055)/1.055)**2.4)
def mix(a,b,k): k=np.clip(np.asarray(k),0,1)[...,None]; return np.asarray(a)*(1-k)+np.asarray(b)*k
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
def mesh(name,V,F,col=None,mat=None,smooth=True,idc=None):
    m=bpy.data.meshes.new(name); V=np.asarray(V,float).reshape(-1,3); m.from_pydata(V.tolist(),[],F if isinstance(F,list) else np.asarray(F).tolist()); m.update()
    if col is not None: a=m.color_attributes.new('Col','FLOAT_COLOR','POINT'); c=np.ones((len(V),4),np.float32); c[:,:3]=np.asarray(col).reshape(-1,3); a.data.foreach_set('color',c.ravel())
    if smooth: m.polygons.foreach_set('use_smooth',np.ones(len(m.polygons),bool))
    o=bpy.data.objects.new(name,m); bpy.context.scene.collection.objects.link(o)
    if mat: m.materials.append(mat)
    o.pass_index=idc or 0; return o
def grid(P,C=None,closeu=False,closev=False,**k): # P (n,m,3)
    n,m=P.shape[:2]; i,j=np.meshgrid(np.arange(n if closeu else n-1),np.arange(m if closev else m-1),indexing='ij'); a=i*m+j; b=((i+1)%n)*m+j; c=((i+1)%n)*m+(j+1)%m; d=i*m+(j+1)%m
    return mesh(k.pop('name','g'),P.reshape(-1,3),np.stack([a,b,c,d],-1).reshape(-1,4),None if C is None else C.reshape(-1,3),**k)
def mat(name,col=None,rough=.5,coat=0,sss=0,sssr=(1,.4,.2),spec=.5,metal=0,emit=None,estr=0,trans=0,bump=0,bscale=40,sc=.1,alpha=1):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes.get('Principled BSDF')
    def S(k,v):
        if k in b.inputs: b.inputs[k].default_value=v
    if col is None: a=nt.nodes.new('ShaderNodeVertexColor'); a.layer_name='Col'; nt.links.new(a.outputs[0],b.inputs['Base Color'])
    else: S('Base Color',(*hexc(col),1))
    S('Roughness',rough); S('Coat Weight',coat); S('Coat Roughness',.12); S('Subsurface Weight',sss); S('Subsurface Radius',sssr); S('Subsurface Scale',sc); S('Specular IOR Level',spec); S('Metallic',metal); S('Transmission Weight',trans)
    if emit: S('Emission Color',(*hexc(emit),1)); S('Emission Strength',estr)
    if bump: n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=bscale; n.inputs['Detail'].default_value=6; p=nt.nodes.new('ShaderNodeBump'); p.inputs['Strength'].default_value=bump; p.inputs['Distance'].default_value=.05; t=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(t.outputs['Object'],n.inputs['Vector']); nt.links.new(n.outputs[0],p.inputs['Height']); nt.links.new(p.outputs[0],b.inputs['Normal'])
    return m
def tube(path,rad,nv=64,cap=True): # path (n,3), rad (n,) → 位置、切线框
    T=np.gradient(path,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); up=np.array([0,0,1.]); N=np.cross(T,up); l=np.linalg.norm(N,axis=1,keepdims=True); N=np.where(l>1e-3,N/np.maximum(l,1e-3),[1,0,0]); Bn=np.cross(N,T); v=np.linspace(0,2*np.pi,nv,endpoint=False); D=N[:,None]*np.cos(v)[None,:,None]+Bn[:,None]*np.sin(v)[None,:,None]; return path[:,None]+D*rad[:,None,None],D,v
def lathe(prof,n=160,**k):
    prof=np.asarray(prof,float); a=np.linspace(0,2*np.pi,n,endpoint=False); P=np.stack([prof[:,0][:,None]*np.cos(a),prof[:,0][:,None]*np.sin(a),np.repeat(prof[:,1][:,None],n,1)],-1); return grid(P,closev=True,**k)
def smoothline(P,n): # 过点的曲线
    from scipy.interpolate import CubicSpline; P=np.asarray(P,float); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; return CubicSpline(d,P)(np.linspace(0,d[-1],n))
def cam(loc,look,lens=60,ortho=None):
    from mathutils import Vector
    c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); c.lens=lens; c.clip_end=500
    if ortho: c.type='ORTHO'; c.ortho_scale=ortho
    bpy.context.scene.camera=o; return o
def light(kind,loc,look,e,col='#ffffff',size=1.,shadow=True):
    from mathutils import Vector
    l=bpy.data.lights.new('l',kind); l.energy=e; l.color=hexc(col); 
    if kind=='AREA': l.size=size
    elif kind=='SUN': l.angle=size
    else: l.shadow_soft_size=size
    o=bpy.data.objects.new('l',l); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); l.use_shadow=shadow; return o
def world(col,s=1.): w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=(*hexc(col),1); b.inputs[1].default_value=s
def render(out,w,h,spp=64,view='Standard',bounces=5): # 出一张多通道 exr，再拆成 npy
    s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.samples=spp; s.cycles.use_adaptive_sampling=True; s.cycles.adaptive_threshold=.03; s.cycles.use_denoising=True; s.cycles.max_bounces=bounces; s.cycles.caustics_reflective=False; s.cycles.caustics_refractive=False; s.render.resolution_x=w; s.render.resolution_y=h; s.render.resolution_percentage=100; s.render.threads_mode='AUTO'; s.view_settings.view_transform='Standard'
    v=s.view_layers[0]; v.use_pass_normal=True; v.use_pass_z=True; v.use_pass_object_index=True; v.use_pass_diffuse_color=True; v.cycles.denoising_store_passes=False
    s.render.image_settings.media_type='MULTI_LAYER_IMAGE' if hasattr(s.render.image_settings,'media_type') else 'IMAGE'
    s.render.image_settings.file_format='OPEN_EXR_MULTILAYER'; s.render.image_settings.color_depth='32'; s.render.image_settings.exr_codec='ZIP'; s.render.filepath=out+'.exr'; bpy.ops.render.render(write_still=True)
