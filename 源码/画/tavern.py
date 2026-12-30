import sys; sys.path.insert(0,'.')
from bl import *
from PIL import Image, ImageDraw
import cv2
SRC='/home/claude/edible-planet/源码/'
def etch(): # 墙上的老版画：用我们自己小镇的房子，变成一条条刻线
    W,H=1500,1000; im=Image.new('RGB',(W,H),'#d8d8d8'); near=Image.open(SRC+'tr_near.png').convert('RGBA'); home=Image.open(SRC+'tr_home.png').convert('RGBA')
    for x,k,f,b in((200,.50,0,700),(1330,.56,1,700),(560,.62,1,740),(1010,.60,0,740),(60,.78,1,860),(1480,.80,0,860)): n=(home if k==.62 else near); n=n.resize((round(360*2*k),round(n.height*(720/n.width)*k)),Image.LANCZOS); n=n.transpose(Image.FLIP_LEFT_RIGHT) if f else n; im.paste(n,(x-n.width//2,b-n.height),n)
    d=ImageDraw.Draw(im); d.polygon([(0,850),(W,850),(W,H),(0,H)],fill='#b8b8b8')
    d.rectangle((715,420,785,760),fill='#777'); d.polygon([(700,420),(750,330),(800,420)],fill='#555'); d.ellipse((560,730,940,830),fill='#999'); d.ellipse((590,738,910,806),fill='#cfcfcf')   # 广场上的喷泉
    R=np.random.default_rng(3)
    for i in range(15): # 来来往往的人，只是剪影
        x=int(R.uniform(20,W-20)); s=R.uniform(.9,1.7); y=int(810+120*(s-.9)/.8); g=int(R.uniform(25,95)); c=(g,g,g); h=100*s; w=17*s; lady=i%3==0
        d.polygon([(x-w*(1.5 if lady else .75),y),(x-w*.62,y-h*.45),(x-w*.95,y-h*.74),(x-w*.45,y-h*.82),(x+w*.45,y-h*.82),(x+w*.95,y-h*.74),(x+w*.62,y-h*.45),(x+w*(1.5 if lady else .75),y)],fill=c); d.polygon([(x-w*.1,y),(x,y-h*.34),(x+w*.1,y)],fill='#c0c0c0') if not lady else None; d.ellipse((x-7.5*s,y-h*1.0,x+7.5*s,y-h*.81),fill='#8a8a8a')
        d.pieslice((x-10*s,y-h*1.10,x+10*s,y-h*.88),180,360,fill=c); d.rectangle((x-12*s,y-h*.995,x+12*s,y-h*.97),fill=c); d.line((x+w*.9,y-h*.72,x+w*1.5,y-h*.42),fill=c,width=int(7*s))
    for x in(330,1190): # 酒桶
        d.ellipse((x-70,770,x+70,900),fill='#666'); d.ellipse((x-52,786,x+52,884),fill='#9a9a9a')
    a=np.asarray(im.convert('L'),np.float32)/255; a=cv2.GaussianBlur(a,(0,0),1.5); Y,X=np.mgrid[0:H,0:W].astype(np.float32); wob=6*cv2.GaussianBlur(R.standard_normal((H,W)).astype(np.float32),(0,0),14)*14
    ln=np.ones_like(a)
    for an,th in((25,.80),(-38,.60),(80,.42),(5,.28)): t=math.radians(an); u=(X*math.sin(t)+Y*math.cos(t)+wob)/8.5; s=np.abs(u-np.round(u))*2; w=np.clip((th-a)/th*1.5,0,.85); ln=np.minimum(ln,1-np.clip((w-s)*7,0,1))
    e=cv2.Canny((a*255).astype(np.uint8),40,110); e=cv2.GaussianBlur(cv2.dilate(e,np.ones((3,3))).astype(np.float32)/255,(0,0),.8); ln=np.minimum(ln,1-np.clip(e*1.2,0,1)); pa=np.array([.93,.80,.55])*(1+.05*cv2.GaussianBlur(R.standard_normal((H,W)).astype(np.float32),(0,0),40)[...,None]*40); o=np.array([.20,.12,.07])*(1-ln[...,None])+pa*ln[...,None]; Image.fromarray((np.clip(o,0,1)*255).astype(np.uint8)).save('etch.png')
def glasswin(): # 圆窗：铅条和一格格旧玻璃
    N=700; Y,X=np.mgrid[0:N,0:N].astype(np.float32); x,y=(X-N/2)/(N/2),(Y-N/2)/(N/2); r=np.hypot(x,y); u,v=(x+y)*4.2,(x-y)*4.2; c=np.random.default_rng(5).random((40,40)); q=c[(np.floor(u).astype(int)+20)%40,(np.floor(v).astype(int)+20)%40]; col=np.stack([.95-.35*q,.82-.18*q,.42+.10*np.sin(q*20)],-1); m=q>.80; col[m]=[.45,.62,.42]; m=(q<.10); col[m]=[.86,.44,.20]; s=np.minimum(np.abs(u-np.round(u)),np.abs(v-np.round(v))); lead=(s<.055)|(np.abs(r-.80)<.018); a=np.arctan2(y,x)*12/np.pi; ring=r>.80; q2=c[np.floor(a+12).astype(int)%40,7]; col[ring]=np.stack([.92-.2*q2,.70-.3*q2,.28+.1*q2],-1)[ring]; lead=np.where(ring,(np.abs(a-np.round(a))<.05)|(np.abs(r-.80)<.018),lead); col=col*(1-.22*np.hypot(x*.7+.2,y*.8+.2))[...,None]; col[lead]=[.05,.045,.04]; Image.fromarray((np.clip(col,0,1)*255).astype(np.uint8)).save('win.png')
def tiles(): # 红砖地：两块横两块竖
    N=1024; o=np.zeros((N,N,3),np.float32); c=np.random.default_rng(8); S=N//4
    for i in range(4):
        for j in range(4):
            for k in range(2): col=np.array([.62,.30,.17])*c.uniform(.72,1.18)*np.array([1,c.uniform(.88,1.12),c.uniform(.85,1.1)]); x,y=j*S,i*S; a=(slice(y+k*S//2+5,y+(k+1)*S//2-5),slice(x+5,x+S-5)) if (i+j)%2 else (slice(y+5,y+S-5),slice(x+k*S//2+5,x+(k+1)*S//2-5)); o[a]=col
    o=np.where(o.sum(-1,keepdims=True)==0,np.array([.16,.10,.07],np.float32),o); o*=1+.05*cv2.GaussianBlur(c.standard_normal((N,N)).astype(np.float32),(0,0),5)[...,None]*10; Image.fromarray((np.clip(o,0,1)*255).astype(np.uint8)).save('tile.png')
def imgmat(f,rough=.6,emit=0,rep=False,coat=0):
    m=bpy.data.materials.new(f); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(__import__('os').path.abspath(f)); nt.links.new(t.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough; b.inputs['Coat Weight'].default_value=coat
    if emit: nt.links.new(t.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=emit
    return m
def quad(P,uv,mat,idc): # 四个角和贴图坐标
    o=mesh('q',P,[[0,1,2,3]],mat=mat,smooth=False,idc=idc); l=o.data.uv_layers.new(name='UV'); 
    for i,q in enumerate(uv): l.data[i].uv=q
    return o
WM={}
def wood(col='#6b3516',ax=0,rough=.38,coat=.25): # 橡木：木纹顺着 ax 方向
    k=(col,ax,rough)
    if k in WM: return WM[k]
    m=bpy.data.materials.new('w'); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); s=[22,22,22]; s[ax]=1.1; mp.inputs['Scale'].default_value=s; oi=nt.nodes.new('ShaderNodeObjectInfo'); ad=nt.nodes.new('ShaderNodeVectorMath'); ad.operation='ADD'; nt.links.new(tc.outputs['Object'],ad.inputs[0]); mu=nt.nodes.new('ShaderNodeVectorMath'); mu.operation='SCALE'; mu.inputs[0].default_value=(7,13,19); nt.links.new(oi.outputs['Random'],mu.inputs['Scale']); nt.links.new(mu.outputs[0],ad.inputs[1]); nt.links.new(ad.outputs[0],mp.inputs['Vector']); n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Detail'].default_value=5; n.inputs['Scale'].default_value=1; n.inputs['Distortion'].default_value=.6; nt.links.new(mp.outputs[0],n.inputs['Vector']); r=nt.nodes.new('ShaderNodeValToRGB'); c=hexc(col); r.color_ramp.elements[0].position=.30; r.color_ramp.elements[0].color=(*(c*.42),1); r.color_ramp.elements[1].position=.72; r.color_ramp.elements[1].color=(*(np.minimum(c*1.45,1)),1); nt.links.new(n.outputs[0],r.inputs[0]); nt.links.new(r.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough; b.inputs['Coat Weight'].default_value=coat; bu=nt.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.18; bu.inputs['Distance'].default_value=.01; nt.links.new(n.outputs[0],bu.inputs['Height']); nt.links.new(bu.outputs[0],b.inputs['Normal']); WM[k]=m; return m
ID=[100]
def box(c,s,mat,bev=.012,idc=None,rz=0,rx=0,ry=0): # 中心、尺寸
    x,y,z=np.array(s)/2; V=[(-x,-y,-z),(x,-y,-z),(x,y,-z),(-x,y,-z),(-x,-y,z),(x,-y,z),(x,y,z),(-x,y,z)]; F=[[0,3,2,1],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]]; ID[0]+=1; o=mesh('b',V,F,mat=mat,smooth=False,idc=idc or ID[0]); o.location=c; o.rotation_euler=(rx,ry,rz)
    if bev: m=o.modifiers.new('b','BEVEL'); m.width=min(bev,min(s)*.3); m.segments=2
    return o
OAK,DARK,TOP='#87522a','#573319','#b87838'
def at(o,c): o.location=c; return o
def tubeat(P,r,mat,idc,n=60,nv=10): p=smoothline(P,n); V,_,_=tube(p,np.full(n,r) if np.ndim(r)==0 else np.interp(np.linspace(0,1,n),np.linspace(0,1,len(r)),r),nv); return grid(V,closev=True,mat=mat,idc=idc)
def scroll(c,r,mat,turns=1.6,axis='y',flip=1,start=0,idc=70): # 铁卷花
    t=np.linspace(0,1,70); a=start+flip*t*turns*2*np.pi; q=r*(1-t)**.8+.012; u,v=q*np.cos(a),q*np.sin(a); c=np.array(c); P=np.stack([np.zeros_like(u)+c[0],c[1]+u,c[2]+v],-1) if axis=='y' else np.stack([c[0]+u,np.zeros_like(u)+c[1],c[2]+v],-1); V,_,_=tube(P+1e-4*t[:,None],np.full(70,.011),8); grid(V,closev=True,mat=mat,idc=idc)
def lamp(x,y,z,s=1.,top=2.62,e=26): # 铜罩油灯
    cu=MA['copper']; ir=MA['iron']; br=MA['brass']; a=np.linspace(0,2*np.pi,96,endpoint=False); prof=np.array([(.045,.40),(.07,.395),(.13,.36),(.24,.315),(.325,.275),(.345,.262)])*s; P=np.stack([prof[:,0][:,None]*np.cos(a),prof[:,0][:,None]*np.sin(a),np.repeat(prof[:,1][:,None],96,1)],-1); P[-1,:,2]-=.016*s*np.abs(np.sin(a*8)); P[-2,:,2]-=.004*s*np.abs(np.sin(a*8)); at(grid(P,closev=True,mat=cu,idc=80),(x,y,z)); g=smoothline(np.array([(.050,.04,0),(.078,.10,0),(.070,.17,0),(.046,.25,0),(.040,.30,0)])*s,30)[:,:2]; at(lathe(g,40,mat=MA['flame'],idc=81),(x,y,z)); at(lathe(smoothline(np.array([(.004,-.13,0),(.03,-.125,0),(.05,-.09,0),(.095,-.055,0),(.10,-.02,0),(.06,.01,0),(.058,.045,0),(.05,.05,0)])*s,50)[:,:2],40,mat=br,idc=82),(x,y,z))
    for q in(-1,1): tubeat([(x+q*.30*s,y,z+.30*s),(x+q*.27*s,y,z+.18*s),(x+q*.19*s,y,z+.07*s),(x+q*.21*s,y,z-.02*s),(x+q*.10*s,y,z-.05*s)],.009*s,ir,83,40,8)
    n=int((top-z-.4*s)/.05)
    for i in range(max(0,n)): t=np.linspace(0,2*np.pi,16); u=.018*np.cos(t); v=.032*np.sin(t); P_=np.stack([x+(u if i%2 else 0*u),y+(0*u if i%2 else u),z+.42*s+i*.05+v],-1); V,_,_=tube(P_+1e-5,np.full(16,.006),6); grid(V,closev=True,mat=ir,idc=84)
    l=light('POINT',(x,y,z+.16*s),(x,y,0),e*s*s,'#ffb866',.07); l.data.use_shadow=True; light('POINT',(x,y,z-.22*s),(x,y,0),e*.8*s*s,'#ffb866',.10); [setattr(o,'visible_shadow',False) for o in bpy.data.objects if o.pass_index in(81,)]
def mug(x,y,z,s=1.,rot=0): # 有凹坑的玻璃扎啤杯
    from dish import blob
    a=np.linspace(0,2*np.pi,120,endpoint=False); h=np.linspace(0,.205,70)*s; q=h/s; dm=np.exp(-((q-.052)/.019)**2)[:,None]+np.exp(-((q-.108)/.019)**2)[:,None]; dm=dm*np.clip(np.cos(a*8)[None,:]*.5+.5,0,1)**1.3; R_=(.062-.006*np.exp(-((q-.012)/.012)**2)+.002*np.sin(q*40))[:,None]*(1-.10*dm)*s; P=np.stack([R_*np.cos(a),R_*np.sin(a),h[:,None]*np.ones_like(a)],-1); at(grid(P,closev=True,mat=MA['glass'],idc=90),(x,y,z))
    k=(q<.166)&(q>.008); q2=q[k]; c=mix(hexc('#b8560a'),hexc('#f6a81e'),np.clip(q2/.14,0,1)[:,None]*.8+.35*np.clip(np.cos(a-2.4),0,1)[None,:]+.25*dm[k]); at(grid(P[k]*np.array([.93,.93,1]),c,closev=True,mat=MA['beer'],idc=89),(x,y,z))
    for i in range(16): a_,d=i*2.4,.046*math.sqrt(i/16)*s; blob((x+d*math.cos(a_),y+d*math.sin(a_),z+(.196-.25*d/s*.25)*s),(.030*s,.030*s,.022*s),'#fff8e8',i+3,91,rough=.9,n=.10,col2='#f6e6c6',coat=0,sss=0)
    at(lathe([(.0575*s,.160*s),(.0580*s,.188*s),(.0*s,.19*s)],40,mat=MA['foam'],idc=91),(x,y,z)); c_,s_=math.cos(rot),math.sin(rot); tubeat([(x+c_*u*s,y+s_*u*s,z+v*s) for u,v in((.056,.168),(.098,.172),(.122,.135),(.118,.080),(.092,.040),(.056,.040))],.0115*s,MA['glass'],92,50,14)
def garland(P,n,seed): # 梁上绕着的啤酒花藤
    from dish import leaf,blob
    r=np.random.default_rng(seed); p=smoothline(P,400)
    for i in range(n): q=p[r.integers(400)]+r.normal(0,1,3)*np.array([.03,.03,.045]); leaf(tuple(q),r.uniform(0,6.28),r.uniform(.055,.10),r.uniform(-1.5,1.5),i,['#5d8a34','#47752a','#7da044'][i%3])
    for i in range(n//5): q=p[r.integers(400)]+np.array([r.normal(0,.03),r.normal(-.03,.03),r.uniform(-.13,-.02)]); blob(tuple(q),(.020,.020,.032),'#b7c767',i,62,n=.25,col2='#8ba044',coat=0,sss=0)
def panel(x0,x1,y,z0,z1,axis,idc=None): # 一块木墙板：框加里面凹下去的一块。axis: 墙朝哪
    w=x1-x0; c=(x0+x1)/2; h=z1-z0; t=.05
    def B_(u,z,su,sz,d,off,ax,col=OAK): 
        if axis=='x+': box((y+off,u,z),(d,su,sz),wood(col,{0:1,2:2}[ax]))
        elif axis=='x-': box((y-off,u,z),(d,su,sz),wood(col,{0:1,2:2}[ax]))
        else: box((u,y-off,z),(su,d,sz),wood(col,ax))
    B_(c,(z0+z1)/2,w-.10,h-.10,.02,.0,2,'#764520'); B_(c,(z0+z1)/2,w-.30,h-.30,.03,.012,2,'#83502a'); B_(c,z1-t,w,.10,.05,.02,0); B_(c,z0+t,w,.10,.05,.02,0); B_(x0+t,(z0+z1)/2,.10,h-.2,.05,.02,2); B_(x1-t,(z0+z1)/2,.10,h-.2,.05,.02,2)
MA={}
def glow(m,k): # 自己带一点光，灯光穿不进玻璃
    nt=m.node_tree; b=nt.nodes['Principled BSDF']; nt.links.new(b.inputs['Base Color'].links[0].from_socket,b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=k; return m
if __name__=='__main__':
    etch(); glasswin(); tiles(); reset()
    MA.update(copper=mat('cu','#b0602a',rough=.30,metal=.9,bump=.5,bscale=60),iron=mat('ir','#17120f',rough=.45,metal=.55),brass=mat('br','#b98430',rough=.28,metal=.9),flame=mat('fl','#ffe08a',emit='#ffd35a',estr=5.5),beer=glow(mat('be',rough=.15,coat=.4),.62),foam=mat('fo','#fff6e2',rough=.9),glass=mat('gl','#ffffff',rough=.02,trans=1,spec=.6),plaster=mat('ps','#e0c088',rough=.9,bump=.3,bscale=8),brick=mat('bk','#7a3a26',rough=.8,bump=.8,bscale=30),ceil=mat('ce','#7a4030',rough=.8))
    X0,X1,Y1,HT=-2.3,2.3,7.2,2.72
    U=.62; quad([(X0,-2,0),(X1,-2,0),(X1,Y1,0),(X0,Y1,0)],[(X0/U,-2/U),(X1/U,-2/U),(X1/U,Y1/U),(X0/U,Y1/U)],imgmat('tile.png',.42,coat=.25),3); quad([(X0,-2,HT),(X0,Y1,HT),(X1,Y1,HT),(X1,-2,HT)],[(0,0)]*4,MA['ceil'],4)
    for y in(1.0,2.55,4.1,5.65): box((0,y,HT-.10),(4.6,.20,.22),wood(DARK,0),idc=20)
    for x in(-1.05,1.05): box((x,2.7,HT-.05),(.12,9,.10),wood(DARK,1),idc=21)
    # 右墙：木板、立柱、版画
    quad([(X1,-2,0),(X1,-2,HT),(X1,Y1,HT),(X1,Y1,0)],[(0,0)]*4,MA['plaster'],5); quad([(X0,-2,0),(X0,Y1,0),(X0,Y1,HT),(X0,-2,HT)],[(0,0)]*4,MA['plaster'],6); et=imgmat('etch.png',.7,.30)
    for i in range(5):
        a,b=-.55+i*1.55,1.0+i*1.55; panel(a,b,X1-.02,.0,1.04,'x-'); panel(a,b,X0+.02,.0,1.04,'x+'); box((X1-.06,a,1.36),(.13,.15,2.72),wood(OAK,2)); box((X0+.06,a,1.36),(.13,.15,2.72),wood(OAK,2)); u0,u1=(.02,.70) if i%2 else (.30,.98)
        quad([(X1-.03,b-.14,1.20),(X1-.03,b-.14,2.24),(X1-.03,a+.14,2.24),(X1-.03,a+.14,1.20)],[(u1,.05),(u1,.95),(u0,.95),(u0,.05)],et,7)
        for z in(1.15,2.29): box((X1-.05,(a+b)/2,z),(.07,1.30,.09),wood(OAK,1))
        for y in(a+.12,b-.12): box((X1-.05,y,1.72),(.07,.07,1.10),wood(OAK,2))
        # 左墙：圆形铅格窗
        c=((a+b)/2,1.72); n=64; an=np.linspace(0,2*np.pi,n,endpoint=False); r=.44; V=[(X0+.05,c[0]+r*math.cos(t),c[1]+r*math.sin(t)) for t in an]; o=mesh('gw',V,[list(range(n))],mat=GW if i else (GW:=imgmat('win.png',.25,1.15,coat=.6)),smooth=False,idc=8); l=o.data.uv_layers.new(name='UV'); [setattr(l.data[k],'uv',(.5+.5*math.cos(t),.5+.5*math.sin(t))) for k,t in enumerate(an)]
        t=np.linspace(0,2*np.pi,97); P=np.stack([np.full(97,X0+.06),c[0]+(r+.035)*np.cos(t),c[1]+(r+.035)*np.sin(t)],-1); V,_,_=tube(P,np.full(97,.052),12); grid(V,closev=True,mat=wood('#7a4420',1),idc=9)
    for x,s_ in((X1,-1),(X0,1)): box((x+s_*.07,2.6,1.08),(.16,9.4,.07),wood(TOP,1),idc=22); box((x+s_*.06,2.6,2.42),(.13,9.4,.14),wood(DARK,1),idc=23)
    # 尽头：砖拱、酒柜和酒桶
    quad([(X0,Y1,0),(X1,Y1,0),(X1,Y1,HT),(X0,Y1,HT)],[(0,0)]*4,MA['plaster'],10)
    for i in range(13): t=np.pi*(i+.5)/13; box((.0+1.02*math.cos(t),Y1-.10,1.30+.98*math.sin(t)),(.26,.25,.24),MA['brick'],.02,idc=130+i,ry=-(t-np.pi/2)+0)
    for x in(-1.02,1.02):
        for k in range(5): box((x,Y1-.10,.13+k*.26),(.27,.25,.245),MA['brick'],.02,idc=150+k)
    quad([(-.92,Y1-.03,0),(.92,Y1-.03,0),(.92,Y1-.03,2.2),(-.92,Y1-.03,2.2)],[(0,0)]*4,mat('bd','#3a1a0c',rough=.8),11)
    for z in(.98,1.36,1.74): box((0,Y1-.14,z),(1.7,.22,.04),wood(TOP,0),idc=24)
    for i in range(9): r_=np.random.default_rng(i); s=.9+.3*r_.random(); at(lathe([(0,0),(.055*s,0),(.06*s,.06*s),(.052*s,.17*s),(.055*s,.18*s),(0,.185*s)],24,mat=mat('jug',['#8a8f98','#c9b28a','#5a6f8a','#a8562a'][i%4],rough=.3,coat=.5),idc=160+i),(-.74+i*.185,Y1-.18,1.38)); at(lathe([(0,0),(.05,0),(.05,.13),(.02,.19),(.02,.26),(0,.26)],20,mat=mat('bo',['#3a5a2a','#6a3a14','#3a5a2a'][i%3],rough=.1,coat=.8),idc=170+i),(-.72+i*.18,Y1-.18,1.0))
    for x in(-.45,.40):
        o=lathe([(0,-.29),(.235,-.29),(.240,-.291),(.245,-.33),(.262,-.335),(.268,-.33),(.30,-.16),(.315,0),(.30,.16),(.26,.32),(0,.32)],48,mat=wood('#a2662e',2),idc=180); o.location=(x,Y1-.44,.44); o.rotation_euler=(np.pi/2,0,0); box((x,Y1-.44-.0,.05),(.5,.4,.10),wood(DARK,0))
        for y,rr in((.318,.268),(.20,.292),(-.2,.292)): V,_,_=tube(np.stack([x+rr*np.cos(np.linspace(0,6.2832,65)),np.full(65,Y1-.44-y),.44+rr*np.sin(np.linspace(0,6.2832,65))],-1),np.full(65,.013),8); grid(V,closev=True,mat=MA['iron'],idc=181)
        box((x,Y1-.80,.34),(.035,.12,.035),MA['brass'],.006,idc=182); box((x,Y1-.84,.385),(.02,.02,.08),MA['brass'],.004,idc=182)
    for x in(-1.66,1.66):
        n=64; an=np.linspace(0,2*np.pi,n,endpoint=False); V=[(x+.36*math.cos(t),Y1-.04,1.86+.36*math.sin(t)) for t in an]; o=mesh('gw',V,[list(range(n))],mat=GW,smooth=False,idc=8); l=o.data.uv_layers.new(name='UV'); [setattr(l.data[k],'uv',(.5+.5*math.cos(t),.5+.5*math.sin(t))) for k,t in enumerate(an)]
        t=np.linspace(0,2*np.pi,97); V,_,_=tube(np.stack([x+.39*np.cos(t),np.full(97,Y1-.05),1.86+.39*np.sin(t)],-1),np.full(97,.05),12); grid(V,closev=True,mat=wood('#925a2e',0),idc=9)
    light('POINT',(0,Y1-.9,2.0),(0,0,0),30,'#ffb060',.15)
    # 卡座：高背长椅、桌子
    def bench(y,sx,face): # 靠墙，背板朝 face
        cx=sx*1.52
        for k in range(4): box((cx,y,.50+k*.150),(1.42,.045,.135),wood(OAK,0))
        ex=sx*.80; box((ex,y,.55),(.09,.13,1.10),wood(OAK,2)); mesh('pt',[(-.045,-.065,0),(.045,-.065,0),(.045,.065,0),(-.045,.065,0),(0,0,.10)],[[0,1,4],[1,2,4],[2,3,4],[3,0,4]],mat=wood(OAK,2),smooth=False,idc=190).location=(ex,y,1.10)
        box((cx,y+face*.22,.45),(1.42,.42,.05),wood(TOP,0)); box((ex,y+face*.22,.22),(.06,.36,.44),wood(OAK,2))
    def table(y,sx): cx=sx*1.50; box((cx,y,.75),(1.36,.74,.055),wood(TOP,0,.28,.5)); box((cx,y,.37),(.12,.12,.70),wood(DARK,2)); box((cx,y,.04),(.7,.5,.07),wood(DARK,0))
    for sx in(1,-1):
        for y0 in(1.75,3.75,5.6): bench(y0,sx,1); bench(y0+1.62,sx,-1) if y0<5 else None; table(y0+.81,sx)
    mug(1.12,2.42,.78,1.25); mug(1.62,2.66,.78,1.2); mug(-1.15,2.55,.78,1.25); mug(-1.3,4.5,.78,1.2); mug(1.2,4.45,.78,1.2)
    # 立柱和铁钩
    for sx in(-1,1): 
        x=sx*.80; y=3.56; box((x,y,1.36),(.19,.19,2.72),wood('#925a2e',2)); box((x,y,.62),(.24,.24,1.0),wood(OAK,2)); box((x,y,2.18),(.25,.25,.10),wood(DARK,0)); box((x,y,1.16),(.25,.25,.06),wood(DARK,0))
        for q in(-1,1): tubeat([(x,y-.10,2.05),(x+q*.16,y-.14,1.98),(x+q*.25,y-.15,2.06),(x+q*.23,y-.15,2.16)],.013,MA['iron'],71,40,8)
    # 吊灯的铁杆和卷花
    for sx in(-1,1):
        x=sx*.98; tubeat([(x,.2,2.36),(x,3,2.36),(x,6.6,2.36)],.018,MA['iron'],72,60,10)
        for y in(1.15,2.55,3.05,4.4,5.4):
            for q in(-1,1): scroll((x,y+q*.115,2.45),.10,MA['iron'],1.5,'y',q,-np.pi/2 if q>0 else -np.pi/2); scroll((x,y+q*.10,2.275),.085,MA['iron'],1.4,'y',-q,np.pi/2)
    lamp(1.02,2.05,1.66,1.12,2.36,30); lamp(-1.02,2.75,1.64,1.05,2.36,28); lamp(1.02,4.6,1.70,1.0,2.36,24); lamp(-1.02,5.0,1.70,1.0,2.36,24)
    # 前面：我们的柜台
    [box((0,.13-k*.245,.98),(4.6,.24,.07),wood(TOP,0,.30,.4),.006) for k in range(7)]; box((0,.27,.90),(4.6,.05,.12),wood(DARK,0),idc=26)
    import dish
    old=set(bpy.data.objects); dish.serve(); e=bpy.data.objects.new('e',None); bpy.context.scene.collection.objects.link(e)
    for o in set(bpy.data.objects)-old: 
        if o is not e: o.parent=e; o.pass_index=300+o.pass_index
    e.scale=(.034,)*3; e.location=(.02,-.38,1.018); e.rotation_euler=(0,0,.12)
    mug(-.38,-.22,1.016,1.2,-.5); mug(.47,.04,1.016,1.15,-.6); garland([(-2.2,.86,2.50),(-1.4,.85,2.40),(-.6,.85,2.50),(.2,.85,2.40),(1.0,.85,2.50),(2.2,.85,2.42)],330,4)
    cam((-.40,-1.66,1.86),(.30,3.0,1.00),lens=25); c=bpy.context.scene.camera.data; c.sensor_fit='VERTICAL'; c.sensor_height=36
    world('#ffe2bf',.30); light('AREA',(-.3,-1.3,2.6),(0,1.2,.9),34,'#ffe8c8',1.6); light('AREA',(0,2.2,2.55),(0,2.2,0),55,'#ffdcae',2.2); light('AREA',(0,5.2,2.55),(0,5.2,0),45,'#ffd29a',2.2); light('AREA',(-1.6,1.4,1.9),(2.3,2.4,1.5),22,'#ffe6c4',.8)
    W=int(sys.argv[1]); render('tavern',W,int(W*16/9*1.0),int(sys.argv[2]),bounces=6)
