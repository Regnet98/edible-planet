# 真的后厨台面：铁板、灶眼上的炒锅、蒸笼、炸锅摆在铁台子上。和 hall.py 的后厨同一个镜头，低头 50 度
from hall import *
from mathutils import Vector
Uk=2.6/400; T_=math.radians(50); C0,S0=math.cos(T_),math.sin(T_); YK=1.62; TOPV=YK*S0+.975
def P(sx,sy,z=0): return ((sx-200)*Uk,(TOPV-sy*Uk-z*C0)/S0)       # 画面上的点落在台面哪里
def view(name,px,sp,w=400,h=700,cx=200,cy=350,film=False):
    cam((0,-20,0),(0,0,0),ortho=max(w,h)*Uk); c=bpy.context.scene.camera; c.rotation_euler=(math.pi/2-T_,0,0); up=Vector((0,S0,C0)); c.location=Vector(((cx-200)*Uk,-20*C0,20*S0))+up*(TOPV-cy*Uk); bpy.context.scene.render.film_transparent=film; render(name,px,round(px*h/w),sp,bounces=5)
def lights(): world('#eef4f8',.85); light('AREA',(-1.6,-1.8,3.6),(0,.2,0),80,'#fbfdff',1.6); light('AREA',(.6,-2.2,3.2),(0,.4,0),18,'#fff2e2',1.8)
def M():
    mats(); MA.update(st=mat('steel','#aeb8bc',rough=.34,metal=.55,bump=.12,bscale=18),st2=mat('steel2','#8e9aa0',rough=.45,metal=.5),dk=mat('dk','#5c676d',rough=.5,metal=.4),ir=mat('irn','#3a3634',rough=.55,metal=.35,bump=.25,bscale=30),ir2=mat('irn2','#4e4844',rough=.42,metal=.4,bump=.2,bscale=22),oil=mat('oil','#e0a028',rough=.08,coat=.8),bam=mat('bam','#d8ac62',rough=.7),bam2=mat('bam2','#b8863e',rough=.75),knob=mat('knob','#c8442e',rough=.4))
def knob(x,y,z,c='knob'): at(lathe([(0,0),(.055,0),(.055,.04),(.045,.055),(0,.055)],30,mat=MA[c]),(x,y,z)); box((x,y+.02,z+.062),(.014,.05,.012),MA['st'],.003)
def griddle(sx,sy):
    x,y=P(sx,sy); box((x,y,.05),(1.10,.92,.10),MA['st2'],.03); box((x,y+.045,.115),(1.02,.74,.05),MA['ir'],.02); box((x,y+.045,.143),(.96,.68,.01),MA['ir2'],.02)
    for a,b in(((x,y+.42,.16),(1.06,.04,.14)),((x-.52,y+.06,.15),(.035,.72,.10)),((x+.52,y+.06,.15),(.035,.72,.10))): box(a,b,MA['st'],.012)
    box((x,y-.36,.108),(.96,.07,.02),MA['dk'],.01); [knob(x+q*.30,y-.42,.10) for q in(-1,1)]
def burner(sx,sy):
    x,y=P(sx,sy); box((x,y,.04),(1.10,.92,.08),MA['st2'],.03); at(lathe([(0,0),(.40,0),(.40,.02),(.36,.03),(0,.02)],60,mat=MA['ir']),(x,y+.03,.08)); at(lathe([(.10,0),(.24,0),(.24,.05),(.10,.05)],50,mat=MA['ir2']),(x,y+.03,.09))
    for k in range(4): a=k*math.pi/2+math.pi/4; box((x+math.cos(a)*.34,y+.03+math.sin(a)*.34,.15),(.22,.04,.06),MA['ir'],.008,rz=a)
    knob(x-.42,y-.36,.08); knob(x+.42,y-.36,.08)
def wok(sx,sy):
    x,y=P(sx,sy); z=.13; at(lathe([(0,0),(.16,.01),(.32,.08),(.44,.20),(.475,.26),(.49,.262),(.47,.235),(.43,.18),(.31,.075),(.15,.02),(0,.015)],100,mat=MA['ir2']),(x,y+.04,z))
    box((x+.66,y-.14,z+.27),(.36,.06,.045),MA['ir'],.02,rz=-.42); box((x+.86,y-.23,z+.28),(.22,.075,.06),wood('#8a5228',0,.6),.025,rz=-.42)
def fryer(sx,sy):
    x,y=P(sx,sy); box((x,y,.05),(1.10,.92,.10),MA['st2'],.03)
    for a,b in(((x,y+.40,.13),(1.06,.10,.10)),((x,y-.33,.13),(1.06,.10,.10)),((x-.49,y+.03,.13),(.08,.72,.10)),((x+.49,y+.03,.13),(.08,.72,.10))): box(a,b,MA['st'],.018)
    box((x,y+.035,.105),(.92,.66,.02),MA['oil'],.004)
    w=mat('wire','#c4ccd0',rough=.3,metal=.7); X,Y=x,y+.035; 
    for k in range(-5,6): tubeat([(X+k*.078,Y-.29,.135),(X+k*.078,Y,.135),(X+k*.078,Y+.29,.135)],.006,w,60,8,6)
    for k in range(-3,4): tubeat([(X-.41,Y+k*.088,.135),(X,Y+k*.088,.135),(X+.41,Y+k*.088,.135)],.006,w,60,8,6)
    for q in(-1,1): tubeat([(X-.42,Y+q*.30,.19),(X,Y+q*.30,.19),(X+.42,Y+q*.30,.19)],.013,w,60); tubeat([(X+q*.42,Y-.30,.19),(X+q*.42,Y,.19),(X+q*.42,Y+.30,.19)],.013,w,60)
    tubeat([(X-.08,Y-.30,.20),(X-.07,Y-.46,.27),(X,Y-.52,.29),(X+.07,Y-.46,.27),(X+.08,Y-.30,.20)],.016,w,60); box((X,Y-.50,.295),(.17,.09,.05),MA['ir'],.02); knob(x+.40,y-.41,.10)
def steamer(sx,sy):
    x,y=P(sx,sy); box((x,y,.04),(1.10,.92,.08),MA['st2'],.03); at(lathe([(0,0),(.46,0),(.48,.03),(.48,.07),(0,.07)],80,mat=MA['st']),(x,y+.03,.08))
    at(lathe([(.40,0),(.47,0),(.47,.16),(.40,.16),(.40,0)],100,mat=MA['bam']),(x,y+.03,.15)); [at(lathe([(.468,0),(.482,.005),(.482,.03),(.468,.035)],100,mat=MA['bam2']),(x,y+.03,.15+z)) for z in(.01,.115)]
    at(lathe([(0,0),(.41,0),(.41,.01),(0,.01)],80,mat=mat('bamd','#8a6430',rough=.8)),(x,y+.03,.20))
    for k in range(-6,7): 
        a=k*.062; L=math.sqrt(max(.01,.40**2-a*a)); box((x+a,y+.03,.222),(.046,2*L,.014),MA['bam'],.004,idc=20+k%4)
    for q in(-1,1): L=math.sqrt(.40**2-.2**2); box((x,y+.03+q*.2,.236),(2*L,.04,.014),MA['bam2'],.004)
def kitchen():
    M(); r=np.random.default_rng(3); st,st2=MA['st'],MA['st2']; Yk=YK
    T=[mat('tl%d'%i,c,rough=.22,coat=.5) for i,c in enumerate(('#eef0ea','#e6ebe6','#f4f3ea','#dfe8e6','#c9dcdc'))]; x0,x1,z0,z1=-1.24,-.52,.36,.98
    box((0,Yk+.05,.8),(3.2,.04,3.4),mat('gt','#b6bdb8',rough=1),.001)
    for j in range(14):
        for i in range(19):
            x=-1.5+i*.168+(j%2)*.084; z=.075+j*.118
            if x0-.08<x<x1+.08 and z0-.05<z<z1+.05: continue
            box((x,Yk,z),(.160,.05,.110),T[int(r.choice(5,p=(.4,.25,.2,.1,.05)))],.008)
    box(((x0+x1)/2,Yk+.02,(z0+z1)/2),(x1-x0,.03,z1-z0),mat('hole','#e8c890',emit='#f0cc90',estr=.4),.001)
    for c,s in((((x0+x1)/2,Yk-.05,z1+.03),(x1-x0+.14,.16,.07)),(((x0+x1)/2,Yk-.10,z0-.03),(x1-x0+.18,.28,.05)),((x0-.03,Yk-.05,(z0+z1)/2),(.07,.16,z1-z0)),((x1+.03,Yk-.05,(z0+z1)/2),(.07,.16,z1-z0))): box(c,s,st2,.012)
    tubeat([(-.34,Yk-.12,.94),(.5,Yk-.12,.94),(1.28,Yk-.12,.94)],.014,st2,60)
    yf=P(0,486)[1]; box((0,(Yk+yf)/2,-.04),(3.2,Yk-yf,.08),st,.012); box((0,1.58,.03),(3.2,.05,.10),st2,.01); box((0,yf,-.06),(3.2,.05,.10),st2,.012); box((0,yf+.05,-2.4),(3.2,.05,4.6),mat('cab','#6f7d84',rough=.55,metal=.4),.005)
    a=P(0,424)[1]; box((0,a,.004),(2.56,.02,.01),st2,.003)
    griddle(102,226); burner(298,226); wok(298,226); steamer(102,360); fryer(298,360); lights()
def bottle(k): # 四个调味：番茄酱、芥末、奶油、欧芹。正着看，低头 25 度
    M()
    if k in(0,1):
        c=('#c8342a','#e0a824')[k]; m=mat('bt%d'%k,c,rough=.35,coat=.4); lathe([(0,0),(.20,0),(.225,.03),(.225,.42),(.20,.52),(.13,.58),(0,.60)],80,mat=m); at(lathe([(.135,0),(.135,.05),(.10,.07),(.045,.26),(.02,.27),(0,.27)],60,mat=mat('cp%d'%k,('#a02820','#b98412')[k],rough=.4)),(0,0,.56)); lathe([(.228,.14),(.230,.15),(.230,.34),(.228,.35)],80,mat=mat('lb','#fbf0d8',rough=.9))
    if k==2:
        m=mat('jug','#f2f0ea',rough=.25,coat=.6); lathe([(0,0),(.20,0),(.25,.10),(.25,.28),(.18,.46),(.19,.60),(.17,.60),(.16,.48),(.10,.46),(0,.46)],80,mat=m); at(lathe([(0,0),(.165,0),(0,.02)],50,mat=mat('crm','#fffaf0',rough=.4)),(0,0,.53)); tubeat([(.18,0,.50),(.36,0,.44),(.36,0,.22),(.23,0,.16)],.028,m,60); lathe([(.252,.18),(.256,.19),(.256,.23),(.252,.24)],80,mat=mat('bl','#4a7ab0',rough=.4))
    if k==3:
        lathe([(0,0),(.17,0),(.22,.26),(.25,.27),(.25,.34),(.21,.34),(.20,.30),(0,.30)],60,mat=mat('pot','#b8603a',rough=.8)); r=np.random.default_rng(4); [leaf((r.uniform(-.17,.17),r.uniform(-.12,.12),.38+r.uniform(0,.36)),r.uniform(0,6),r.uniform(.12,.18),r.uniform(-.5,.8),j,['#5f9a3a','#4b8430'][j%2]) for j in range(34)]
    world('#eef4f8',.85); light('AREA',(-1.6,-2.4,2.6),(0,0,.4),60,'#fff8ee',1.4)
def drawer(w,h,kind): # 单位：画面单位。正对着看。kind: glass 透明抽屉正面；tray 拉出来的抽屉，从上面看
    M(); k=.01; W,H=w*k,h*k; st,st2,dk=MA['st'],MA['st2'],MA['dk']; b=.05 if kind=='glass' else .06
    F=lambda x,z,a,c,d=.10,m=st,y=0: box((x,y,z),(a,d,c),m,.018)
    if kind=='tray':
        box((0,.10,.02),(W-.06,.04,H-.10),mat('in','#d3dcdd',rough=.6),.02); F(0,H/2-.05,W-.02,.08); F(0,-H/2+.12,W-.02,.22,.16); [F(q*(W/2-.05),.03,.08,H-.10) for q in(-1,1)]; tubeat([(-.42,-.10,-H/2+.12),(-.38,-.20,-H/2+.12),(0,-.21,-H/2+.12),(.38,-.20,-H/2+.12),(.42,-.10,-H/2+.12)],.035,st2,60)
    else:
        box((0,.12,0),(W-.04,.04,H-.04),mat('in2','#c2d2d6',rough=.5),.02); box((0,.06,-H/2+.20),(W-.12,.10,.03),st2,.01)
        F(0,H/2-.045,W-.03,.07); F(0,-H/2+.085,W-.03,.15,.14); [F(q*(W/2-.045),0,.07,H-.06) for q in(-1,1)]; hw=min(.24,W*.3); tubeat([(-hw,-.09,-H/2+.09),(-hw*.9,-.16,-H/2+.09),(hw*.9,-.16,-H/2+.09),(hw,-.09,-H/2+.09)],.026,dk,60)
    world('#eef4f8',.9); light('AREA',(-2.4,-3.4,3.2),(0,0,0),150,'#fbfdff',1.6)
if __name__=='__main__':
    n=sys.argv[1]; px,sp=int(sys.argv[2]),int(sys.argv[3]); reset()
    if n=='kit2': kitchen(); view('kit2',px,sp)
    if n=='grid': M(); griddle(200,300); lights(); view('grid',px,sp,190,150,200,296,film=True)
    if n[:3]=='bot': bottle(int(n[3])); th=math.radians(22); cam((0,-20*math.cos(th),20*math.sin(th)),(0,0,0),ortho=.98); c=bpy.context.scene.camera; c.location+=Vector((0,math.sin(th),math.cos(th)))*.42; bpy.context.scene.render.film_transparent=True; render(n,px,px,sp,bounces=4)
    if n in('glass','mini','tray'): w,h={'glass':(129,102),'mini':(64,72),'tray':(394,132)}[n]; drawer(w,h,'tray' if n=='tray' else 'glass'); cam((0,-20,0),(0,0,0),ortho=max(w,h)*.01); bpy.context.scene.render.film_transparent=True; render('dr_'+n,px,round(px*h/w),sp,bounces=3)
