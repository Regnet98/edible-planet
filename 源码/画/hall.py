# 新前台：往后退的大厅。正交镜头，往下看一点点，没有透视；近大远小靠摆放。后厨：白瓷砖和铁台面
import sys; sys.path.insert(0,'.')
from flat import *
from dish import blob, leaf
import bpy, math
TH=math.radians(24); CO,SI=math.cos(TH),math.sin(TH); U=4.9/400  # 一个画面单位多少米
def tcam(w,h,vc,px,name,sp,y0=0,film=False): # 画面中心在 v=vc 的地方
    cam((0,-30*CO+0,30*SI),(0,0,0),ortho=max(w,h)); c=bpy.context.scene.camera; c.location=(0,-30*CO+SI*vc,30*SI+CO*vc); bpy.context.scene.render.film_transparent=film; render(name,px,round(px*h/w),sp,bounces=5)
def hall(): # v: 地面 y*SI + z*CO。上边 700 单位处；地面从 v=0（y=500 单位）往上
    mats(); Y=(500-236)*U/SI; Wd=lambda c,a=0:wood(c,a,.75,.0)
    box((0,Y/2-1,-.07),(6,Y+3,.05),mat('sub','#6a4020',rough=1),.001)
    for k in range(22): box((-2.6+k*.25,Y/2-1,-.03),(.243,Y+2.4,.05),Wd(['#b98752','#ad7b47','#c4935c','#b38049'][k*7%4],1),.008,idc=20+k%5)
    for k in range(22):
        for j in range(3): yy=(.6+j*2.7+(k*1.7)%2.3); box((-2.6+k*.25,yy,.001),(.243,.018,.004),mat('gap','#6a4020',rough=1),.001)
    P=MA['plaster']; x0,x1,z0,z1=-1.02,2.32,.82,2.28; zt=12
    for a,b,c,d in((-2.7,x0,0,zt),(x1,2.9,0,zt),(x0,x1,0,z0),(x0,x1,z1,zt)): box(((a+b)/2,Y+.1,(c+d)/2),(b-a,.2,d-c),P,.002)
    # 护墙板
    for k in range(27): 
        x=-2.6+k*.2
        if -2.22<x<-1.20: continue
        box((x,Y-.02,.40),(.19,.05,.80),Wd('#8a5630',2),.012)
    for a,b in((-2.7,-2.24),(-1.18,2.7)): box(((a+b)/2,Y-.05,.83),(b-a,.12,.07),Wd(TOP),.012); box(((a+b)/2,Y-.05,.05),(b-a,.10,.10),Wd('#6b3f20'),.012)
    # 横着的大长窗
    F=lambda c,s:box(c,s,Wd('#7a4a28',0 if s[0]>s[2] else 2),.014)
    F(((x0+x1)/2,Y-.03,z1+.05),(x1-x0+.24,.16,.11)); F(((x0+x1)/2,Y-.08,z0-.04),(x1-x0+.30,.30,.08)); [F((x,Y-.03,(z0+z1)/2),(.11,.16,z1-z0+.1)) for x in(x0-.05,x1+.05)]
    for k in range(1,4): F((x0+(x1-x0)*k/4,Y+.02,(z0+z1)/2),(.055,.08,z1-z0))
    F(((x0+x1)/2,Y+.02,z0+(z1-z0)*.70),(x1-x0,.07,.045))
    for i,x in enumerate((-.75,-.2,1.15,1.95)): # 窗台上的花盆
        at(lathe([(0,0),(.07,0),(.09,.13),(.10,.14),(.08,.14),(0,.13)],28,mat=mat('pot','#b8603a',rough=.8)),(x,Y-.13,z0)); 
        r=np.random.default_rng(i); [leaf((x+r.uniform(-.10,.10),Y-.13+r.uniform(-.05,.05),z0+.17+r.uniform(0,.13)),r.uniform(0,6),r.uniform(.06,.10),r.uniform(-.5,.8),j,['#5f8f3a','#4b7a30'][j%2]) for j in range(16)]; [blob((x+r.uniform(-.09,.09),Y-.16,z0+.22+r.uniform(0,.10)),(.028,.028,.026),['#d8442e','#e8a0a8','#f2c14a','#d8442e'][i],j,1,rough=.6,res=10,coat=0,sss=0) for j in range(6)]
    # 门
    F((-2.24,Y-.03,1.05),(.12,.16,2.14)); F((-1.18,Y-.03,1.05),(.12,.16,2.14)); F((-1.71,Y-.03,2.12),(1.18,.16,.13)); box((-1.71,Y+.02,1.02),(.95,.08,2.04),Wd('#a0522e',2),.01)
    for z,h in((.45,.62),(1.0,.30)): box((-1.71,Y-.035,z),(.70,.03,h),Wd('#b4633a',2),.03)
    box((-1.71,Y-.03,1.62),(.66,.05,.62),mat('gls','#bfe0ea',emit='#d8eef0',estr=.65),.01); F((-1.71,Y-.05,1.62),(.04,.05,.62)); F((-1.71,Y-.05,1.62),(.66,.05,.04)); at(blob((0,0,0),(.045,.045,.045),'#d8a840',1,1,rough=.3,res=20),(-1.34,Y-.09,1.02)); box((-1.71,Y-.62,.012),(1.0,.62,.02),mat('mt','#7a4a3a',rough=1,bump=.8,bscale=60),.01)
    # 外面：天、远山、小镇
    box((.6,Y+7,0),(16,.05,14),mat('sky','#a8d4ea',emit='#b4dcee',estr=.75),.001); gr=mat('gr','#9cbf68',rough=1); box((.6,Y+3.6,-2.2),(16,.8,3.3),gr,.01); g_=lambda dy,z:z-.445*dy
    for i,(x,s,c) in enumerate(((-1.2,1.5,'#b4ccc0'),(.7,1.9,'#a4c0b4'),(2.7,1.6,'#b8d0c4'))): blob((x,Y+6.6,g_(6.6,.95)),(s,.3,.36*s),c,i,1,rough=1,n=.2,res=40,coat=0,sss=0)
    hs=[(-.78,3.0,.46,.50,'#f2e2bc','#b04a30'),(-.30,2.6,.40,.72,'#e8c89a','#9a4228'),(.16,3.0,.48,.46,'#f4ead0','#c05a38'),(.98,2.7,.42,.66,'#dcb48c','#8e3e28'),(1.46,3.0,.50,.48,'#f2dcae','#b04a30'),(1.98,2.6,.42,.70,'#ecd0a4','#9a4228')]
    for i,(x,dy,w,h,c,rf) in enumerate(hs):
        y=Y+dy; b=g_(dy,.98); box((x,y,b+h/2-.3),(w,.5,h+.6),mat('hw%d'%i,c,rough=.95),.004); m=mat('rf%d'%i,rf,rough=.9,bump=.6,bscale=50); hh=w*.72; H=b+h; mesh('roof',[(x-w*.60,y-.31,H-.02),(x+w*.60,y-.31,H-.02),(x,y-.31,H+hh),(x-w*.60,y+.31,H-.02),(x+w*.60,y+.31,H-.02),(x,y+.31,H+hh)],[[0,1,2],[3,5,4],[0,2,5,3],[1,4,5,2]],mat=m,smooth=False); mesh('gab',[(x-w*.46,y-.32,H),(x+w*.46,y-.32,H),(x,y-.32,H+hh*.80)],[[0,1,2]],mat=mat('gb%d'%i,c,rough=.95),smooth=False)
        t=mat('tm','#6a3a20',rough=.9); [box((x+q*w*.47,y-.27,b+h/2),(.035,.04,h),t,.003) for q in(-1,0,1)]; [box((x,y-.27,b+z),(w,.04,.035),t,.003) for z in(h*.5,h-.01)]; [box((x+q*w*.24,y-.26,b+h*.75),(.09,.04,.11),mat('wn','#8a6a4a',rough=.4),.003) for q in(-1,1)]; box((x,y-.33,H+hh*.32),(.08,.03,.09),mat('wn2','#8a6a4a'),.003)
    at(lathe([(0,0),(.10,0),(.10,.62),(.13,.63),(.0,1.02)],24,mat=mat('tw','#e8d8b4',rough=.95)),(.60,Y+3.3,g_(3.3,1.1))); at(lathe([(.14,0),(0,.42)],24,mat=mat('tr','#a8452e',rough=.9)),(.60,Y+3.28,g_(3.3,1.70)))
    for i,x in enumerate((-1.35,-.5,.26,1.05,1.82,2.7)): blob((x,Y+1.5,g_(1.5,1.0)),(.17,.15,.15),['#6f9c4a','#82ad56'][i%2],i,1,rough=.95,n=.3,res=30,coat=0,sss=0)
    # 梁、啤酒花、灯
    box((0,Y-.20,2.66),(5.4,.42,.24),Wd('#6a3d1e'),.02); [box((x,Y-.42,2.86),(.16,.5,.18),Wd('#5a3419',1),.02) for x in np.linspace(-2.3,2.3,7)]; box((0,Y-.1,3.0),(5.4,.2,.36),Wd('#54311b'),.01)
    for x in(-2.36,-1.09,2.46): box((x,Y-.10,1.3),(.18,.2,2.6),Wd('#80502c',2),.02)
    garland([(-2.6,Y-.46,2.62),(-1.8,Y-.46,2.50),(-.9,Y-.46,2.62),(0,Y-.46,2.49),(.9,Y-.46,2.62),(1.8,Y-.46,2.50),(2.6,Y-.46,2.62)],420,4)
    # 墙上的画和小架子
    world('#ffeedd',.70); light('AREA',(-2.5,-1.5,6),(0,4,0),300,'#fff0da',3.); light('AREA',(2.2,2,5),(.4,6,1),90,'#ffe6c4',2.5)
    from mathutils import Vector
    light('SUN',(3.,Y+6,8.),(.0,Y-6.,0),3.6,'#ffe2a4',.02)
def seat(kind): # 桌子和椅子分开出：客人坐在中间
    mats(); Wd=lambda c,a=0:wood(c,a,.75,.0)
    if kind=='chair':
        for q in(-1,1): box((q*.24,.30,.52),(.06,.06,1.04),Wd('#7a4a28',2),.012)
        for z in(.66,.82,.98): box((0,.30,z),(.50,.05,.075),Wd('#8e5830'),.012)
        box((0,.08,.45),(.56,.50,.06),Wd('#9a6236',1),.02); [box((q*.24,-.14,.22),(.055,.055,.44),Wd('#7a4a28',2),.01) for q in(-1,1)]
    if kind=='table':
        [box((q*.40,yy,.36),(.075,.075,.72),Wd('#6e4224',2),.012) for q in(-1,1) for yy in(-.22,.22)]; box((0,0,.70),(1.02,.66,.05),Wd('#8a5630'),.02); box((0,0,.735),(1.14,.78,.05),Wd('#b5793f'),.02)
        n=14; [box((-.52+(i+.5)*1.04/n,-.345+(j+.5)*.69/9,.763),(1.04/n,.69/9,.006),mat('ck%d'%((i+j)%2),['#f6ead2','#c8503a'][(i+j)%2],rough=.95),.0005) for i in range(n) for j in range(9)]
        [box((-.52+(i+.5)*1.04/n,-.352,.70),(1.04/n,.006,.12),mat('cl%d'%(i%2),['#efe0c4','#b84632'][i%2],rough=.95),.0005) for i in range(n)]
    world('#ffeedd',.80); light('AREA',(-2.5,-3,5),(0,0,.5),190,'#fff0da',2.); light('AREA',(2.4,-2,2.4),(0,0,.5),30,'#ffdcb0',2.)
def bar(): # 柜台：台面和我们这一边的木板
    mats(); Wd=lambda c,a=0:wood(c,a,.7,.0)
    box((0,.36,0),(5.4,.80,.10),Wd('#c78a4a'),.03); box((0,-.02,-.12),(5.4,.08,.14),Wd('#6a3b1c'),.015); box((0,.06,-1.5),(5.4,.05,2.7),Wd('#6f411f',2),.01)
    for x in np.arange(-2.2,2.3,1.1): box((x,.01,-1.52),(.98,.06,2.5),Wd('#7d4b27',2),.03); box((x,-.03,-1.52),(.74,.05,2.2),Wd('#8a552d',2),.05)
    world('#ffe9cc',.70); light('AREA',(-2,-3.2,3.),(0,0,-.5),120,'#fff0da',1.6)
def kit(): # 后厨：上面白瓷砖和铁架，中间铁台面，下面铁柜子。宽 2.6 米
    mats(); st=mat('steel','#aeb8bc',rough=.34,metal=.55,bump=.12,bscale=18); st2=mat('steel2','#8e9a a0'.replace(' ',''),rough=.45,metal=.5); Yk=1.62; r=np.random.default_rng(3)
    T=[mat('tl%d'%i,c,rough=.22,coat=.5) for i,c in enumerate(('#eef0ea','#e6ebe6','#f4f3ea','#dfe8e6','#c9dcdc'))]; x0,x1,z0,z1=-1.24,-.52,.36,.98
    box((0,Yk+.05,.8),(3.2,.04,3.4),mat('gt','#b6bdb8',rough=1),.001)
    for j in range(14):
        for i in range(19):
            x=-1.5+i*.168+(j%2)*.084; z=.075+j*.118
            if x0-.08<x<x1+.08 and z0-.05<z<z1+.05: continue
            box((x,Yk,z),(.160,.05,.110),T[int(r.choice(5,p=(.4,.25,.2,.1,.05)))],.008)
    box(((x0+x1)/2,Yk+.02,(z0+z1)/2),(x1-x0,.03,z1-z0),mat('hole','#e8c890',emit='#f0cc90',estr=.4),.001)
    for c,s in((((x0+x1)/2,Yk-.05,z1+.03),(x1-x0+.14,.16,.07)),(((x0+x1)/2,Yk-.10,z0-.03),(x1-x0+.18,.28,.05)),((x0-.03,Yk-.05,(z0+z1)/2),(.07,.16,z1-z0)),((x1+.03,Yk-.05,(z0+z1)/2),(.07,.16,z1-z0))): box(c,s,st2,.012)
    tubeat([(-.34,Yk-.12,.94),(.5,Yk-.12,.94),(1.28,Yk-.12,.94)],.014,st2,60); 
    # 台面
    box((0,.51,-.04),(3.2,2.24,.08),st,.012); box((0,1.58,.03),(3.2,.05,.10),st2,.01); box((0,-.61,-.09),(3.2,.05,.12),st2,.012); box((0,-.56,-2.4),(3.2,.05,4.6),mat('cab','#6f7d84',rough=.55,metal=.4),.005)
    world('#eef4f8',.85); light('AREA',(-1.6,-1.6,3.6),(0,.6,0),70,'#fbfdff',1.6); light('AREA',(1.5,-.6,2.2),(0,1.,0),16,'#ffe8cc',1.5)
if __name__=='__main__':
    import os; n=sys.argv[1]; px,sp=int(sys.argv[2]),int(sys.argv[3]); os.path.exists('etch.png') or (etch(),glasswin(),tiles()); reset()
    if n=='hall': hall(); H=560; tcam(4.9,H*U,(500-H/2)*U,px,'hall',sp)
    if n in('chair','table'): seat(n); tcam(1.5,1.5,.45,px,'t_'+n,sp,film=True)
    if n=='bar': bar(); h=225*U; tcam(4.9,h,.30-h/2,px,'t_bar',sp,film=True)
    if n=='kit':
        kit(); global_=0; t=math.radians(50); w,h=2.6,2.6*700/400; vc=.0; c0,s0=math.cos(t),math.sin(t); cam((0,-20,0),(0,0,0),ortho=h); c=bpy.context.scene.camera; top=1.62*s0+.975; v=top-h/2; c.rotation_euler=(math.pi/2-t,0,0); c.location=(0,-20*c0-s0*v*-0+0,20*s0); from mathutils import Vector; up=Vector((0,s0,c0)); c.location=Vector((0,-20*c0,20*s0))+up*v; render('kit',px,round(px*h/w),sp,bounces=5)
