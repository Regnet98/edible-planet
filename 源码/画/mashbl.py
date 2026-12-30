# 地层：真的堆出来的土豆泥，上下能接着铺。0 松软带黄油 1 大土豆石头 2 肉汁洞 3 粗的，洋葱圈和旧勺子 4 烤焦的硬壳
import sys; sys.path.insert(0,'.')
from bl import *
from dish import blob, leaf
from scipy.ndimage import gaussian_filter
TW,TH=4.08,6.96
def field(nx,ny,sig,seed): # 四边都能接上的随机起伏
    r=np.random.default_rng(seed); a=np.fft.fft2(r.standard_normal((ny,nx))); fy=np.fft.fftfreq(ny)[:,None]*ny/TH; fx=np.fft.fftfreq(nx)[None]*nx/TW; b=np.fft.ifft2(a*np.exp(-2*(np.pi*sig)**2*(fx*fx+fy*fy))).real; return b/b.std()
def build(z):
    nx,ny=620,1058; F=lambda s,k:field(nx,ny,s,k+z*50); X,Y=np.meshgrid(np.arange(nx)/nx*TW-TW/2,np.arange(ny)/ny*TH-TH/2); w1,w2,w3=F(.55,1),F(.30,2),F(.16,3)
    ph=2*np.pi*(2*X/TW+3*Y/TH)+w1*1.9+w2*.7; ph2=2*np.pi*(-3*X/TW+4*Y/TH)+F(.5,4)*2.0+w3*.4; fold=np.abs(np.sin(ph/1.0))**.55; fold2=np.abs(np.sin(ph2))**.6; m=np.clip(.5+.6*F(.6,5),0,1); fo=fold*m+fold2*(1-m); q_=np.clip(.52+.42*F(.42,20),.10,1)*(.8 if z<4 else 1); fo=1-(1-fo)*q_
    A={0:.20,1:.17,2:.19,3:.15,4:.10}[z]; H=A*fo+.085*w1*.6+.065*w2+.034*w3+.013*F(.07,6)+.0045*F(.032,7)*(1.6 if z>2 else 1)
    lumps=np.clip(F(.10,8)-1.15,0,1)*(.05+.05*z)*(z<4); H+=lumps
    base={0:'#f7e3b4',1:'#f2d9a4',2:'#ecca90',3:'#e2b877',4:'#6a3a1c'}[z]; dk={0:'#e0b472',1:'#d5a35f',2:'#c08648',3:'#b27a3c',4:'#2a130a'}[z]
    C=mix(hexc(base),hexc(dk),np.clip(.62-fo*.72+w1*.07,0,1)); C=mix(C,hexc('#fff3d2'),np.clip(w2*.25-.05,0,.4)*(z<3)); G=np.zeros_like(H)
    rn=np.random.default_rng(90+z); side=lambda:rn.choice([-1,1])*TW*.5*rn.uniform(.62,1.0)
    if z in(0,1): # 化开的黄油：低处一条条的
        b=np.clip((.30-fo-np.abs(w1-.3)*.75)*5,0,1); H=H*(1-b*.4)+b*.05; C=mix(C,hexc('#ffcf58'),b*.62); G=b   # 只留一点点
    if z==2: # 肉汁湖：两边有洞
        hole=np.zeros_like(H)
        for i,(x,y,rx,ry) in enumerate(((-1.75,1.9,.85,1.0),(1.8,-.6,.95,1.2),(-1.9,-2.4,.8,.75),(1.9,2.9,.7,.6))):
            for d in(-TH,0,TH): e=np.hypot((X-x)/rx,(Y-y-d)/ry)+.13*w2+.07*w3; hole=np.maximum(hole,np.clip((1.05-e)/.22,0,1))
        s=hole*hole*(3-2*hole); H=H*(1-s)+s*(-.33)+.10*np.exp(-((hole-.12)/.12)**2); lake=(s>.93); C=mix(C,hexc('#7a3c12'),np.clip(s*1.3-.1,0,1)*.9); C[lake]=mix(hexc('#6a2c0a'),hexc('#8a4212'),np.clip(.5+.4*w1,0,1))[lake]; H=np.where(lake,-.30+.012*w1,H)
    if z==3: gr=np.clip(F(.045,9)-.6,0,1); H+=gr*.035; C=mix(C,hexc('#8a5a26'),gr*.35)
    if z==4: # 硬壳裂开，缝里有火光
        P=rn.uniform(-.5,.5,(64,2))*[TW,TH]; Q=np.concatenate([P+[a*TW,b*TH] for a in(-1,0,1) for b in(-1,0,1)]); from scipy.spatial import cKDTree; q=np.stack([X+w2*.05+w3*.03,Y+F(.25,11)*.05],-1).reshape(-1,2); d,ix=cKDTree(Q).query(q,k=2); e=(d[:,1]-d[:,0]).reshape(X.shape); idv=(ix[:,0]%64).reshape(X.shape); lift=rn.uniform(-.05,.10,64)[idv]; c=np.clip(1-e/.060,0,1); H=.06*F(.12,12)*.35+.03*w3+lift*np.clip(e/.10,0,1)+.12*np.clip(e/.14,0,1)**.5+.014*F(.04,13); C=mix(hexc('#7a4420'),hexc('#2c140a'),np.clip(.45+.35*w2+.3*F(.09,14),0,1)); C=mix(C,hexc('#c07a34'),np.clip(F(.2,15)-1.0,0,1)*.6)
        fire=c**1.2*np.clip(.30+.42*F(.6,16)+.35*np.clip(np.abs(X)/2-.35,0,1),.03,.8); C=mix(C,hexc('#ff7a1a'),fire)
    # 往上下多铺一截，边上才不会断
    k=60; pad=lambda a:np.concatenate([a[-k:],a,a[:k+1]],0); Yp=(np.arange(-k,ny+k+1)/ny*TH-TH/2); XX=np.broadcast_to(X[0],(len(Yp),nx)); V=np.stack([XX,np.broadcast_to(Yp[:,None],XX.shape),pad(H)],-1); M=mat('mash',rough={0:.42,4:.75}.get(z,.48),coat=.22 if z<4 else .05,sss=.12 if z<4 else 0,sssr=(1,.7,.4),sc=.05); o=grid(V,pad(C),mat=M,name='mash')
    if z==4: # 裂缝发光
        me=o.data; a=me.color_attributes.new('Em','FLOAT_COLOR','POINT'); f=pad(fire).reshape(-1); c=np.ones((len(f),4),np.float32); c[:,:3]=f[:,None]*hexc('#ff6a10')+np.clip(f-.6,0,1)[:,None]*np.array([.5,.5,.1]); a.data.foreach_set('color',c.ravel()); nt=M.node_tree; n=nt.nodes.new('ShaderNodeVertexColor'); n.layer_name='Em'; b=nt.nodes['Principled BSDF']; nt.links.new(n.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=.85
    hz=lambda x,y:H[int(np.clip((y+TH/2)/TH*ny,0,ny-1)),int(np.clip((x+TW/2)/TW*nx,0,nx-1))]
    def rep(fn,y,r): 
        for d in(-TH,0,TH):
            if -TH/2-r<y+d<TH/2+r: fn(y+d)
    from tavern_bits import spoon
    if 0: # 土豆块去掉了，太像能抓的
        for i in range(11):
            x,y=side(),rn.uniform(-.5,.5)*TH; s=rn.uniform(.30,.62) if abs(x)>1.5 else rn.uniform(.16,.26); a=rn.uniform(0,3); rep(lambda Y_:rock(x,Y_,hz(x,y)+s*.10,s,a,i),y,1)
    if z in(0,1,2,3):
        for i in range({0:16,1:12,2:10,3:9}[z]): x,y=rn.uniform(-.5,.5)*TW,rn.uniform(-.5,.5)*TH; a,s=rn.uniform(0,6),rn.uniform(.05,.085); rep(lambda Y_:leaf((x,Y_,hz(x,y)+.035),a,s,.2,i,'#5a8f34'),y,.2)
        for i in range(46): x,y=rn.uniform(-.5,.5)*TW,rn.uniform(-.5,.5)*TH; s=rn.uniform(.010,.020); rep(lambda Y_:blob((x,Y_,hz(x,y)+s*.5),(s,s*.8,s*.7),'#2c1a10',i,1,rough=.7,n=.3,res=8,coat=0,sss=0),y,.1)
    if 0: # 黄油块也去掉
        for i in range(5): x,y=side(),rn.uniform(-.5,.5)*TH; s=rn.uniform(.15,.24); a=rn.uniform(0,3); rep(lambda Y_:blob((x,Y_,hz(x,y)+s*.25),(s,s*.75,s*.42),'#ffd23e',i,1,rough=.25,n=.04,col2='#ffbe22',pw=.42,rot=a,res=40,coat=.5,sss=.25),y,.5)
    if 0: # 洋葱圈和勺子也去掉
        for i in range(8):
            x,y=side(),rn.uniform(-.5,.5)*TH; R_=rn.uniform(.20,.36); a=rn.uniform(-.35,.35); c0=['#e8d3b0','#c98ab0','#dcb87a'][i%3]
            def ring(Y_): t=np.linspace(0,2*np.pi,97); P=np.stack([x+R_*np.cos(t),Y_+R_*np.sin(t)*.92,hz(x,y)+.03+a*R_*np.cos(t)],-1); V,_,_=tube(P,np.full(97,.042),14); grid(V,np.tile(hexc(c0),(97,14,1))*(.8+.3*np.sin(np.arange(14)))[None,:,None],closev=True,mat=mat('on',rough=.25,coat=.5,sss=.2,sc=.05),idc=1)
            rep(ring,y,.5)
        rep(lambda Y_:spoon(-1.45,Y_,.16,2.0,1.15),-1.1,1.6)
    if z==4:
        for i in range(7): x,y=side(),rn.uniform(-.5,.5)*TH; s=rn.uniform(.18,.34); a=rn.uniform(0,3); rep(lambda Y_:blob((x,Y_,hz(x,y)+.02),(s,s*.8,s*.45),'#3a1c0e',i,1,rough=.8,n=.35,col2='#180a05',res=40,coat=.05,sss=0,rot=a,pw=.8),y,.6)
def rock(x,y,z,s,a,i): # 带皮的土豆块
    t=np.linspace(0,np.pi,60); p=np.linspace(0,2*np.pi,120,endpoint=False); D=np.stack([np.sin(t)[:,None]*np.cos(p),np.sin(t)[:,None]*np.sin(p),np.cos(t)[:,None]*np.ones_like(p)],-1); q=noise(D+i,1.2,3,i); f=noise(D+i,5,3,i+1); r=1+.16*q+.03*f; n=np.random.default_rng(i); 
    for k in range(3): v=n.normal(size=3); v[2]=abs(v[2])*.6; v/=np.linalg.norm(v); h=(D*r[...,None])@v; cut=np.clip(h-.72,0,1); r=r-cut*.9        # 切面
    P=D*r[...,None]*np.array([s,s*.78,s*.60]); c,s_=math.cos(a),math.sin(a); P=np.stack([P[...,0]*c-P[...,1]*s_,P[...,0]*s_+P[...,1]*c,P[...,2]],-1)+[x,y,z]; sk=np.clip((q*.8+D[...,0]*.7+.05)*4,0,1); C=mix(mix(hexc('#f0c566'),hexc('#e0a848'),.5+f*.5),mix(hexc('#a8703a'),hexc('#7a4a22'),.5+f*.8),sk); grid(P,C,closev=True,mat=mat('rk',rough=.5,coat=.12,sss=.1,sc=.05),idc=1)
if __name__=='__main__':
    z=int(sys.argv[1]); W=int(sys.argv[2]); reset(); build(z); cam((0,0,20),(0,0,0),ortho=TH); bpy.context.scene.camera.rotation_euler=(0,0,0); world('#ffeedd',.62 if z<4 else .5); light('AREA',(-3,5,6),(0,0,0),260 if z<4 else 90,'#fff6e6',2.); light('SUN',(-6,6.5,8.5),(0,0,0),2.0 if z<4 else 2.4,'#fff0d8',.10); render(f'mash{z}',W,round(W*TH/TW),int(sys.argv[3]),bounces=4)
