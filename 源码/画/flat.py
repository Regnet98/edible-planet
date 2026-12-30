# 前台：正面平视的酒馆，没有透视。后厨：料理台。都是正交镜头
import sys; sys.path.insert(0,'.')
from tavern import *
import tavern as T
def mats():
    MA.update(copper=mat('cu','#b0602a',rough=.38,metal=.75,bump=.5,bscale=60),iron=mat('ir','#241a15',rough=.6,metal=.3),brass=mat('br','#c08a34',rough=.35,metal=.8),flame=mat('fl','#ffe08a',emit='#ffd35a',estr=4.),beer=mat('be','#d88a1a'),glass=mat('gl','#ffffff',rough=.02,trans=1),foam=mat('fo','#fff6e2',rough=.9),plaster=mat('ps','#e6c98e',rough=.95,bump=.25,bscale=7),brick=mat('bk','#8a4630',rough=.85,bump=.8,bscale=30),ceil=mat('ce','#5e2f22',rough=.9))
    T.WM.clear()
def W_(c,ax): return wood(c,ax,.7,.0)
def front(): # 宽 2.9 米；墙 y=0，朝 -y
    mats(); HT=4.2; quad([(-1.6,0,-.2),(1.6,0,-.2),(1.6,0,HT),(-1.6,0,HT)],[(0,0)]*4,MA['plaster'],5)
    for k in range(17): box((-1.52+k*.19,-.03,.80),(.18,.05,1.45),W_('#84502a',2),.012)
    box((0,-.07,1.50),(3.2,.13,.08),W_(TOP,0)); box((0,-.05,1.585),(3.2,.07,.05),W_('#74421f',0))
    for x in(-.62,.70): box((x,-.09,1.7),(.17,.18,3.4),W_('#8c5630',2)); box((x,-.11,2.52),(.23,.22,.09),W_('#5e3518',0)); box((x,-.11,1.62),(.23,.22,.08),W_('#5e3518',0))
    box((0,-.14,2.93),(3.3,.26,.24),W_('#6a3d1e',0)); [box((0,-.05,3.17+k*.17),(3.3,.08,.165),W_(['#5e3820','#54311b'][k%2],0),.01) for k in range(5)]
    for x in(-1.25,-.2,.25,1.25): box((x,-.20,3.10),(.13,.34,.14),W_('#5a3419',1))
    # 左边：圆窗
    import bmesh; cx,cz,r=-1.10,2.16,.36; an=np.linspace(0,2*np.pi,64,endpoint=False); o=mesh('gw',[(cx+r*math.cos(t),-.02,cz+r*math.sin(t)) for t in an],[list(range(64))],mat=imgmat('win.png',.4,.95),smooth=False,idc=8); l=o.data.uv_layers.new(name='UV'); [setattr(l.data[k],'uv',(.5+.5*math.cos(t),.5+.5*math.sin(t))) for k,t in enumerate(an)]
    t=np.linspace(0,2*np.pi,97); V,_,_=tube(np.stack([cx+(r+.035)*np.cos(t),np.full(97,-.05),cz+(r+.035)*np.sin(t)],-1),np.full(97,.055),12); grid(V,closev=True,mat=W_('#8a5028',0),idc=9)
    # 中间：砖拱酒柜
    x0,w,zt=.04,.50,2.14; quad([(x0-w,-.015,1.5),(x0+w,-.015,1.5),(x0+w,-.015,zt+w),(x0-w,-.015,zt+w)],[(0,0)]*4,mat('bd','#4a2612',rough=.9),11)
    for i in range(11): t=np.pi*(i+.5)/11; box((x0+(w+.02)*math.cos(t),-.06,zt+(w+.02)*math.sin(t)),(.15,.10,.145),MA['brick'],.02,idc=130+i,ry=-(t-np.pi/2))
    for q in(-1,1): [box((x0+q*(w+.02),-.06,1.60+k*.145),(.15,.10,.135),MA['brick'],.018,idc=150+k+10*q) for k in range(4)]
    for z in(1.86,2.20): box((x0,-.09,z),(.92,.16,.03),W_(TOP,0),idc=24)
    for i in range(7): s=1.+.25*np.random.default_rng(i).random(); at(lathe([(0,0),(.045*s,0),(.052*s,.05*s),(.043*s,.14*s),(.047*s,.15*s),(0,.155*s)],28,mat=mat('jug',['#9aa0a8','#d2bb92','#6a7f9a','#b8623a'][i%4],rough=.6),idc=160+i),(x0-.39+i*.13,-.11,2.215)); at(lathe([(0,0),(.044,0),(.044,.13),(.018,.18),(.018,.23),(0,.23)],24,mat=mat('bo',['#4a6e36','#7a4418','#5a7e40'][i%3],rough=.4),idc=170+i),(x0-.39+i*.13,-.11,1.875))
    for i in range(5): at(lathe([(0,0),(.05,0),(.055,.10),(.05,.18),(0,.185)],28,mat=mat('st',['#c8a878','#8a94a4'][i%2],rough=.6),idc=185+i),(x0-.32+i*.16,-.12,1.60))
    # 右边：老版画
    et=imgmat('etch.png',.85,.42); quad([(.86,-.02,1.76),(1.42,-.02,1.76),(1.42,-.02,2.56),(.86,-.02,2.56)],[(.30,.06),(.70,.06),(.70,.94),(.30,.94)],et,7)
    for z in(1.73,2.59): box((1.14,-.05,z),(.68,.07,.07),W_(OAK,0))
    for x in(.83,1.45): box((x,-.05,2.16),(.07,.07,.93),W_(OAK,2))
    # 灯挂在两根柱子前面；铁钩和帽子
    box((-1.10,-.05,1.70),(.62,.05,.06),W_(OAK,0))
    for i in range(4): tubeat([(-1.34+i*.16,-.06,1.70),(-1.34+i*.16,-.13,1.67),(-1.34+i*.16,-.15,1.72)],.012,MA['iron'],71,20,8)
    for x in(-.62,.70): 
        lamp(x,-.42,2.06,.92,2.86,9)
        for q in(-1,1): scroll((x+q*.13,-.30,2.72),.10,MA['iron'],1.5,'x',q,-np.pi/2)
    garland([(-1.6,-.32,2.92),(-1.0,-.33,2.80),(-.35,-.33,2.90),(.04,-.33,2.82),(.42,-.33,2.90),(1.05,-.33,2.80),(1.6,-.32,2.92)],300,4)
    # 柜台：台面的边和正面
    box((0,-.62,.55),(3.2,.42,.10),W_('#c08244',0),.02,idc=25); box((0,-.80,.44),(3.2,.05,.13),W_('#6a3b1c',0),.01,idc=26)
    box((0,-.70,-.55),(3.2,.05,1.9),W_('#6f411f',2),.01)
    for x in(-1.0,0,1.0): box((x,-.76,-.50),(.86,.05,1.50),W_('#7d4b27',2),.03); box((x,-.79,-.50),(.62,.05,1.26),W_('#8a552d',2),.05)
    world('#ffe9cc',.62); light('AREA',(-1.6,-3.2,3.6),(0,0,1.8),62,'#fff0da',1.2); light('AREA',(1.4,-3.5,1.9),(0,0,1.8),18,'#ffdcb0',2.)
    cam((0,-12,2.0),(0,0,2.0),ortho=1)
def shot(n,w,z0,z1,px,sp): # 画面：宽 w，高从 z0 到 z1
    h=z1-z0; c=bpy.context.scene.camera; c.location=(0,-12,(z0+z1)/2); c.rotation_euler=(np.pi/2,0,0); c.data.type='ORTHO'; c.data.ortho_scale=max(w,h); render(n,px,round(px*h/w),sp,bounces=5)
def desk(): # 后厨的台面：从上往下看，横着的旧木板
    mats(); [box((0,-1.6+k*.29,0),(3.2,.285,.05),W_(['#b67a42','#a86c38','#bd8248'][k%3],0),.008) for k in range(12)]; world('#ffeedd',.75); light('AREA',(-2,2.4,3.2),(0,0,0),60,'#fff0da',1.4); cam((0,0,10),(0,0,0),ortho=2.9); bpy.context.scene.camera.rotation_euler=(0,0,0)
if __name__=='__main__':
    import os; n=sys.argv[1]; px,sp=int(sys.argv[2]),int(sys.argv[3]); os.path.exists('etch.png') or (etch(),glasswin(),tiles()); reset()
    if n=='front': front(); shot('front',2.9,-1.355,3.72,px,sp)
    if n=='desk': desk(); s=bpy.context.scene; render('desk',px,round(px*.95),sp,bounces=3)
