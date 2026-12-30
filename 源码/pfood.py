# 五颗新星球的食材，一共 73 种。和土豆泥星球同一套画法：矢量形状 + 立体打光
from more import *
import sys, os
from shapely.affinity import rotate as RO, translate as TR, scale as SCL
def C(c,k=1.): # 从一个颜色长出一整条明暗
    c=np.array(hexc(c)); m=lambda a,t:'#%02x%02x%02x'%tuple(int(255*v) for v in np.clip(c*(1-t)+np.array(a)*t,0,1)); d=lambda t:'#%02x%02x%02x'%tuple(int(255*v) for v in np.clip(c*np.array([1-t*.75,1-t,1-t*.88]),0,1)); return [(0,d(.80*k)),(.24,d(.46*k)),(.48,m(c,0)),(.70,m([1,.97,.9],.34)),(.87,m([1,.98,.93],.68)),(1,m([1,1,1],.92))]
O=lambda x,y,a,b=None,r=0:RO(SCL(Point(0,0).buffer(1,quad_segs=30),a,b or a),r,origin=(0,0)).buffer(0) if 0 else TR(RO(SCL(Point(0,0).buffer(1,quad_segs=30),a,b or a,origin=(0,0)),r,origin=(0,0)),x,y)
RR=lambda x,y,w,h,r=8:box(x+r,y+r,x+w-r,y+h-r).buffer(r,quad_segs=10)
L_=lambda d,w:LineString(pts(d,30)).buffer(w,quad_segs=10)
GRN,CRM,CHO,WHT,GLD,RED2=C('#5aa83a'),C('#f6ead2'),C('#6a3420'),C('#f4efe6'),C('#e8a83a'),C('#dc2c24')
F={}
def food(name,b,seed):
    def d(fn): F[name]=(fn,b,seed); return fn
    return d
def lf(s,x,y,a,n=18,w=8,c=GRN): put(s,TR(RO(P(f'M{-n} 0 C{-n*.4} {-w*1.3} {n*.5} {-w} {n} 0 C{n*.5} {w} {-n*.4} {w*1.3} {-n} 0Z'),a,origin=(0,0)),x,y),c,.8,detail=s.n(4)*.4,gloss=.8,shadow=.6)
def dots(s,n,c,r,ok,seed=3,sh=None):
    R=np.random.default_rng(seed); k=0
    while n>0 and k<4000:
        k+=1; x,y=R.uniform(s.b[0]+6,s.b[2]-6),R.uniform(s.b[1]+6,s.b[3]-6); i,j=int((y-s.b[1])*S),int((x-s.b[0])*S); q=int(8*S/2)
        if s.a[max(0,i-q):i+q,max(0,j-q):j+q].min()<.95 or not ok(x,y): continue
        a=R.uniform(0,180); rr=R.uniform(r*.7,r*1.25); put(s,O(x,y,rr*(sh or 1),rr,a),c[R.integers(len(c))] if isinstance(c[0],list) else c,1,shadow=.5,iw=.4); n-=1
FACE_=lambda x,y:not(abs(x)<46 and -20<y<40)
B0=(-88,-88,88,88)
# ---------- 甜品 ----------
@food('cookie',(-92,-92,92,92),201)
def f(s): R=s.r; b=unary_union([O(0,2,70)]+[O(66*math.cos(a),2+66*math.sin(a),R.uniform(8,12)) for a in np.linspace(0,6.28,16)]).buffer(-4).buffer(4); put(s,b,C('#d8963e'),.8,detail=s.n(3)*.8+s.n(9)*.6,gloss=.4,tight=.3); dots(s,15,CHO,9,lambda x,y:FACE_(x,y),4,1.2)
@food('macaron',(-92,-74,92,76),202)
def f(s):
    c=C('#f28aa8'); put(s,P('M-80 14 C-84 -2 -80 -4 -74 -6 L74 -6 C82 -4 84 2 80 14 C82 24 78 26 74 28 L-74 28 C-80 26 -82 22 -80 14Z'),C('#e87898'),.8,detail=s.n(2)*1.6,gloss=.1); put(s,RR(-72,2,144,16,8),CRM,.8,gloss=.6); put(s,P('M-80 -4 C-82 -46 -46 -66 0 -66 C46 -66 82 -46 80 -4 C50 2 -50 2 -80 -4Z'),c,.95,detail=s.n(2)*.15,gloss=1.1,tight=.8); put(s,P('M-80 22 C-50 16 50 16 80 22 C80 52 50 66 0 66 C-50 66 -80 52 -80 22Z'),c,.9,detail=s.n(2)*.15,gloss=.7,tight=.6)
@food('donut',B0,203)
def f(s):
    g_=O(0,0,76,72).difference(O(0,-26,17,13)); m=ringm(s,g_); s.lay(m,s.puff(m,.85),C('#dc9a48'),1,.8,s.n(5)*.4,shadow=0); q=unary_union([O(0,-3,67,60)]+[O(62*math.cos(a),-3+58*math.sin(a),9+3*math.sin(a*5)) for a in np.linspace(0,6.28,15)]).buffer(-3).buffer(3).difference(O(0,-26,20,16)); m=ringm(s,q); s.lay(m,s.puff(m,.8),C('#f47aa6'),1,1.3,s.n(12)*.4,shadow=.6); dots(s,34,[C('#ffe14a'),C('#6ad0f0'),C('#ffffff'),C('#8ae06a')],2.6,lambda x,y:FACE_(x,y) and math.hypot(x,y)<62 and math.hypot(x,(y+26))>26,5,2.6)
@food('marsh',(-84,-80,84,82),204)
def f(s): put(s,P('M-62 -36 C-66 40 -66 48 -58 58 C-40 72 40 72 58 58 C66 48 66 40 62 -36Z'),C('#fbd8e4'),1,detail=s.n(12)*.6,gloss=.7,tight=.4); put(s,O(0,-38,62,26),C('#fff0f4'),.7,detail=s.n(9)*.4,gloss=.8,tight=.5); 
@food('pudding',(-90,-80,90,80),205)
def f(s): put(s,P('M-50 -46 C-62 10 -76 40 -78 52 C-60 70 60 70 78 52 C76 40 62 10 50 -46Z'),C('#f8cc5a'),1,detail=s.n(14)*.5,gloss=1.3,tight=1.2); put(s,P('M-52 -48 C-40 -66 40 -66 52 -48 C58 -30 62 -20 56 -12 C50 -4 46 -20 38 -20 C28 -20 30 0 20 0 C10 0 12 -18 0 -18 C-12 -18 -8 -4 -20 -4 C-30 -4 -28 -20 -38 -20 C-46 -20 -48 -2 -56 -10 C-62 -18 -58 -30 -52 -48Z'),C('#8a3c10'),1,gloss=1.4,tight=1.3)
@food('icecream',(-74,-112,74,112),206)
def f(s): Y=s.Y; put(s,P('M-46 14 L46 14 L4 104 Q0 108 -4 104Z'),C('#dc9c4c'),.8,detail=np.sign(np.sin((s.X+Y*.6)*.42))*.7+np.sign(np.sin((s.X-Y*.6)*.42))*.7,gloss=.5); put(s,unary_union([O(0,-34,58,56)]+[O(x,16,13,11) for x in(-46,-22,2,26,48)]).buffer(-2).buffer(2),C('#f8b4c8'),1,detail=s.n(4)*.7+s.n(1.6)*.3,gloss=.7,tight=.5); put(s,O(14,-90,13),RED2,1,gloss=1.4,tight=1.4); put(s,L_('M16 -100 C18 -108 26 -110 32 -110',2),GRN,1,shadow=0)
@food('cupcake',(-84,-104,84,84),207)
def f(s):
    put(s,P('M-56 8 L-42 72 Q0 82 42 72 L56 8Z'),C('#5ab0d8'),.9,detail=np.sin(s.X*.55)*1.6,gloss=.5)
    for w,y,h in((66,4,24),(50,-26,22),(32,-54,18),(14,-76,12)): put(s,O(0,y,w,h),C('#fff0dc'),1,detail=np.sin((s.X*.5+s.Y)*.3)*1.0,gloss=.8,tight=.5,shadow=.5)
    put(s,O(4,-88,11),RED2,1,gloss=1.4,tight=1.4)
@food('tower',(-130,-172,130,150),208)
def f(s):
    for w,y,h,c in((112,60,76,'#fff2e2'),(80,-6,66,'#fbd0dc'),(48,-64,56,'#fff2e2')):
        put(s,P(f'M{-w} {y} L{-w} {y+h} Q0 {y+h+24} {w} {y+h} L{w} {y}Z'),C(c),.8,detail=s.n(8)*.3,gloss=.5); put(s,unary_union([O(0,y,w,w*.16)]+[O(x,y+8+6*abs(math.sin(x)),w*.12,11) for x in np.linspace(-w*.92,w*.92,9)]).buffer(-2).buffer(2),C('#ffffff' if c!='#ffffff' else '#fff'),.9,gloss=.9,tight=.6)
    for x,y in((-20,-84),(4,-96),(24,-82)): put(s,O(x,y,14),RED2,1,gloss=1.4,tight=1.4)
    for x in(-90,-45,45,90): put(s,O(x,122-abs(x)*.06,9),C('#f28aa8'),1,gloss=1)
@food('choco',(-96,-74,96,74),209)
def f(s):
    put(s,RR(-86,-62,172,122,9),CHO,.8,gloss=.8,tight=.7)
    for i in range(3):
        for j in range(2): put(s,RR(-79+i*54,-55+j*57,50,52,6),C('#7c4028'),1.1,gloss=1.1,tight=.9,shadow=.3)
@food('truffle',(-80,-78,80,80),210)
def f(s): put(s,O(0,2,66,63),C('#4e2616'),1,detail=s.n(2.4)*.9,gloss=.4,tight=.3,mul=1+np.clip(s.n(1.4)*.2,-.1,.4)[...,None]*np.ones(3)); put(s,P('M-62 38 L-70 66 Q0 80 70 66 L62 38 C40 60 -40 60 -62 38Z'),GLD,.8,detail=np.sin(s.X*.5)*1.5,gloss=.9)
@food('brownie',(-90,-74,90,78),211)
def f(s): put(s,P('M-78 -14 L-46 -56 L80 -50 L74 -6Z'),C('#6e3a22'),.7,detail=s.n(3)*1.1,gloss=.8); put(s,P('M-78 -14 L74 -6 L70 60 L-74 64Z'),C('#54281a'),.8,detail=s.n(2)*1.2,gloss=.2); dots(s,9,C('#d8a868'),6,lambda x,y:y<-14 or(y>38) ,6,1.4)
@food('gummy',(-76,-104,76,104),212)
def f(s): c=C('#f0302c'); put(s,unary_union([O(-34,-76,18),O(34,-76,18),O(0,-46,46,44),O(0,40,48,52),O(-50,20,17,24,30),O(50,20,17,24,-30),O(-26,86,22,16),O(26,86,22,16)]).buffer(-3).buffer(3),c,1.05,gloss=1.5,tight=1.4,detail=s.n(12)*.5); put(s,O(0,46,28,30),C('#ff6a54'),.7,gloss=1.4,tight=1.2,shadow=0,iw=.3)
@food('lolly',(-74,-84,74,116),213)
def f(s): put(s,RR(-6,40,12,72,5),WHT,1); r=np.hypot(s.X,s.Y+12); an=np.arctan2(s.Y+12,s.X); t=np.sin(an+r*.115); put(s,O(0,-12,64),C('#ff5a7e'),.9,gloss=1.5,tight=1.4,col=(np.tile(hexc('#fff6ee'),(s.h,s.w,1)),np.clip(t*4,0,1)))
@food('candy',(-112,-58,112,60),214)
def f(s):
    for q in(-1,1): put(s,P(f'M{q*52} 0 C{q*70} -34 {q*96} -44 {q*104} -36 C{q*98} -10 {q*98} 10 {q*104} 36 C{q*94} 44 {q*70} 34 {q*52} 0Z'),C('#ffd23c'),.9,detail=np.sin(np.arctan2(s.Y,s.X-q*52)*14)*1.2,gloss=1)
    put(s,O(0,0,62,46),C('#ff8a2a'),1.05,gloss=1.4,tight=1.3,mul=(1+.14*np.sign(np.sin(s.X*.22+s.Y*.1)))[...,None]*np.ones(3))
# ---------- 中餐 ----------
DGH=C('#f4e4c4')
@food('jiaozi',(-104,-66,104,70),221)
def f(s): put(s,P('M-94 34 C-90 -20 -46 -44 0 -44 C46 -44 90 -20 94 34 C60 60 -60 60 -94 34Z'),DGH,1,detail=s.n(10)*.6,gloss=.9,tight=.7); put(s,unary_union([O(-78+i*17.4,-6-34*math.sin((i+.7)/10.2*3.14),13,17,(i-4.5)*9) for i in range(10)]).buffer(-1).buffer(1),C('#fbeed2'),1,detail=np.sin(s.X*.36)*1.1,gloss=.7,shadow=.5)
@food('baozi',(-90,-84,90,76),222)
def f(s): an=np.arctan2(s.Y+52,s.X); put(s,P('M-80 26 C-86 -22 -40 -56 0 -66 C40 -56 86 -22 80 26 C76 60 40 66 0 66 C-40 66 -76 60 -80 26Z'),C('#fff6e8'),1,detail=np.sin(an*18+np.hypot(s.X,s.Y+52)*.03)*np.clip(1.6-np.hypot(s.X,s.Y+52)/50,0,1.6)*1.6,gloss=.6,tight=.4); put(s,O(0,-58,12,8),C('#f6e2c2'),1,gloss=.5)
@food('tangyuan',(-86,-70,86,78),223)
def f(s): put(s,O(-30,16,46,44),C('#ffffff'),1.05,gloss=1.2,tight=1.2,detail=s.n(12)*.4); put(s,O(34,20,42,40),C('#fbd0da'),1.05,gloss=1.2,tight=1.2); put(s,O(0,-10,56,52),C('#fffaf2'),1.05,gloss=1.3,tight=1.2,detail=s.n(12)*.4)
@food('tofu',(-86,-80,86,82),224)
def f(s): put(s,P('M-72 -24 L-34 -64 L78 -56 L68 -14Z'),C('#fffaf0'),.6,detail=s.n(6)*.5,gloss=.5); put(s,P('M68 -14 L78 -56 L78 34 L66 68Z'),C('#e6d6b4'),.6,gloss=.3); put(s,P('M-72 -24 L68 -14 L66 68 L-70 62Z').buffer(3),C('#f8eed8'),.6,detail=s.n(6)*.6,gloss=.6); lf(s,10,-44,10,16,7); lf(s,30,-50,-30,12,6)
@food('shrimp',(-116,-102,112,96),225)
def f(s):
    an=np.arctan2(s.Y-10,s.X); d,_=K.tube('M-66 26 C-84 -30 -40 -68 10 -62 C62 -56 84 -10 62 30 C52 48 34 54 18 48',lambda t:34*(1-t)**.35+6); put(s,d,C('#f88454'),1,detail=np.sin(an*13)*1.2,gloss=1.2,tight=1,mul=(1+.16*np.sign(np.sin(an*13)))[...,None]*np.array([1,.9,.85]))
    for a in(150,190,230): put(s,TR(RO(P('M0 0 C10 -14 34 -14 40 0 C34 12 10 12 0 0Z'),a,origin=(0,0)),20,50),C('#e84a2a'),.9,gloss=1)
@food('springroll',(-112,-52,112,54),226)
def f(s): put(s,RR(-100,-30,200,62,26),C('#dc9434'),1,detail=s.n(3)*.7+s.n(9)*.5,gloss=.8,tight=.5,mul=1-np.clip(s.n(12)*.14,-.05,.3)[...,None]*np.array([.5,.9,1.1])); put(s,P('M-98 -4 C-60 -30 40 -30 98 -10 L98 0 C40 -16 -40 -16 -98 8Z'),C('#f2bc62'),.8,detail=s.n(3)*.5,gloss=.6,shadow=.5)
@food('beefroll',(-90,-80,90,80),227)
def f(s): r=np.hypot(s.X,s.Y); an=np.arctan2(s.Y,s.X); t=(r-an/6.283*20+s.n(8)*2)/20; g_=np.abs(t-np.round(t)); k=np.clip(1-g_/.20,0,1); put(s,unary_union([O(0,0,70)]+[O(66*math.cos(a),66*math.sin(a),13) for a in np.linspace(0,6.28,11)]).buffer(-3).buffer(3),C('#d8463c'),.9,detail=np.sin(t*6.28)*1.6+s.n(3)*.4,gloss=.9,col=(np.tile(hexc('#ffe6d8'),(s.h,s.w,1)),np.clip(k+np.clip(s.n(4)-1,0,1)*.6,0,1)*.92))
@food('duck',(-150,-120,150,112),228)
def f(s):
    c=C('#b8501a'); put(s,P('M88 -24 C104 -60 86 -96 108 -108 C132 -116 146 -96 132 -84 C116 -74 124 -40 110 0Z'),c,1,gloss=1.4,tight=1.2); put(s,P('M128 -98 L148 -90 L130 -84Z').buffer(2),C('#e8a030'),1); put(s,P('M-128 6 C-130 -52 -70 -78 0 -72 C76 -66 122 -30 118 20 C112 72 50 92 -20 90 C-84 88 -124 60 -128 6Z'),c,1,detail=s.n(3)*.5+s.n(14)*.8,gloss=1.6,tight=1.3); put(s,P('M-30 -34 C10 -52 70 -36 78 0 C70 24 20 30 -10 14 C-34 2 -44 -22 -30 -34Z'),C('#a8420f'),1,gloss=1.4,tight=1.2,shadow=.5); put(s,P('M-124 14 C-146 20 -150 44 -136 50 C-120 50 -106 40 -98 30Z'),c,1,gloss=1.2); [lf(s,x,86,a,30,11) for x,a in((-70,20),(-20,-8),(40,12),(84,-24))]
@food('shaomai',(-78,-84,78,84),229)
def f(s): put(s,P('M-52 -40 C-70 10 -66 60 -46 70 C-20 78 20 78 46 70 C66 60 70 10 52 -40Z'),C('#f6cf58'),1,detail=np.sin(s.X*.34+s.n(9)*.7)*1.6,gloss=.7); put(s,unary_union([O(x,-42+5*math.sin(x),13,12) for x in np.linspace(-46,46,7)]).buffer(-1).buffer(1),C('#ffe490'),1,gloss=.6); put(s,O(0,-50,40,20),C('#e89a80'),.9,detail=s.n(2)*1.2,gloss=.7); put(s,O(0,-62,13,10),C('#f07a20'),1,gloss=1.3)
@food('hargow',(-96,-68,96,68),230)
def f(s): put(s,P('M-86 30 C-88 -14 -50 -46 0 -48 C50 -46 88 -14 86 30 C60 54 -60 54 -86 30Z'),C('#f6e4dc'),1,detail=np.sin(np.arctan2(s.Y-60,s.X)*22)*np.clip(-s.Y/30,0,1)*1.6,gloss=1.5,tight=1.4,col=(np.tile(hexc('#f89a78'),(s.h,s.w,1)),np.clip(.6-np.hypot(s.X/60,(s.Y-14)/26),0,.5)))
@food('eggtart',(-86,-66,86,72),231)
def f(s): put(s,P('M-78 -14 L-56 50 Q0 66 56 50 L78 -14Z'),C('#d8903a'),.9,detail=np.sin(s.X*.4)*1.3,gloss=.5); put(s,unary_union([O(0,-14,76,30)]+[O(74*math.cos(a),-14+28*math.sin(a),8) for a in np.linspace(0,6.28,20)]).buffer(-1).buffer(1),C('#eab058'),.9,gloss=.5); put(s,O(0,-16,60,21),C('#ffcf30'),.6,gloss=1.7,tight=1.5); put(s,O(26,-22,13,5),C('#a85a14'),.4,gloss=.5,shadow=0,iw=.2)
@food('chili',(-116,-60,116,58),232)
def f(s): d,_=K.tube('M-76 -22 C-40 10 30 26 100 34',lambda t:27*(1-t)**.6+3); put(s,d,C('#e01a14'),1.05,gloss=1.6,tight=1.5,detail=s.n(20)*.8); put(s,P('M-100 -40 C-84 -52 -58 -42 -56 -24 C-62 -4 -74 2 -86 -2 C-98 -10 -106 -26 -100 -40Z'),GRN,1,gloss=1); put(s,L_('M-94 -34 C-104 -44 -110 -46 -112 -54',5),GRN,1,shadow=0)
@food('lotus',B0,233)
def f(s):
    g_=O(0,0,74).difference(unary_union([O(0,-46,11),O(44,-26,11),O(-44,-26,11),O(48,24,10),O(-48,24,10),O(-18,52,10),O(18,52,10)])); m=ringm(s,g_); s.lay(m,s.puff(m,.6),C('#f2dcc0'),.9,.8,s.n(5)*.4,shadow=0)
@food('fishball',(-80,-78,80,78),234)
def f(s): put(s,O(0,0,68,66),C('#f8ecd4'),1.05,detail=s.n(4)*.4,gloss=1,tight=.9); put(s,O(-20,-46,24,10,-20),C('#e0a860'),.4,gloss=.3,shadow=0,iw=.3)
@food('corn',(-70,-116,70,104),235)
def f(s):
    q=np.cos(s.X*.42)*np.cos(s.Y*.36+np.floor(s.X*.42/3.14)*1.57); put(s,P('M-40 40 C-50 -40 -26 -106 0 -106 C26 -106 50 -40 40 40Z'),C('#ffc928'),1,detail=q*2.4,gloss=1.1,tight=1); put(s,P('M-58 -10 C-60 60 -30 96 0 98 C-10 70 -24 40 -58 -10Z'),GRN,.9,detail=np.sin(s.X*.7)*.7,gloss=.6); put(s,P('M58 -10 C60 60 30 96 0 98 C10 70 24 40 58 -10Z'),GRN,.9,detail=np.sin(s.X*.7)*.7,gloss=.6)
@food('carrot',(-134,-66,116,60),236)
def f(s): 
    for a in(150,180,212): lf(s,-84-14*abs(math.cos(math.radians(a))),-6+18*math.sin(math.radians(a)),a,26,8)
    put(s,P('M-78 -28 C-60 -38 40 -20 106 10 C110 14 106 20 100 18 C40 26 -50 44 -74 30 C-88 14 -88 -16 -78 -28Z'),C('#f47c1c'),1,detail=np.clip(np.sin(s.X*.16+s.n(6))-.8,0,1)*-6,gloss=1,tight=.8)
@food('broccoli',(-88,-86,88,84),237)
def f(s): put(s,P('M-20 10 L-26 72 Q0 82 26 72 L20 10 L52 -10 L-52 -10Z'),C('#a8cc6a'),.9,gloss=.6); R=s.r; put(s,unary_union([O(x,y,r) for x,y,r in((-50,-14,30),(50,-14,30),(-26,-44,32),(26,-44,32),(0,-20,40),(0,-60,22))]),C('#3f8a30'),1,detail=s.n(1.6)*1.5+s.n(4)*1,gloss=.4,tight=.3)
# ---------- 饮料 ----------
GLS=C('#d8ecf4')
def cup(s,c,top=-58,bot=74,a=54,b=42,foam=None,ice=0,lid=0):
    put(s,P(f'M{-a} {top} L{-b} {bot} Q0 {bot+12} {b} {bot} L{a} {top}Z'),c,.9,gloss=1.5,tight=1.5,detail=s.n(16)*.4)
    if ice: [put(s,RO(RR(x-13,y-13,26,26,5),q),C('#e8f8ff'),.9,gloss=1.4,tight=1.3,shadow=.2,iw=.4) for x,y,q in((-26,top+14,14),(8,top+8,-18),(32,top+20,8))]
    put(s,O(0,top,a,11),foam or C('#ffffff'),.6,gloss=.8,shadow=.2)
def straw(s,x0,y0,x1,y1,c='#e8403a'): put(s,LineString([(x0,y0),(x1,y1)]).buffer(5.5),C(c),1,gloss=1,mul=(1+.4*np.sign(np.sin((s.Y+s.X*.4)*.45)))[...,None]*np.array([.3,1,1])+.0 if 0 else None)
@food('soda',(-62,-92,62,92),241)
def f(s): put(s,P('M-44 -70 C-54 -62 -54 -52 -54 -46 L-54 62 C-52 74 -46 78 -42 82 L42 82 C46 78 52 74 54 62 L54 -46 C54 -52 54 -62 44 -70Z'),C('#e0302a'),.9,gloss=1.4,tight=1.2,detail=s.n(20)*.4,col=(np.tile(hexc('#fff6ee'),(s.h,s.w,1)),np.clip(6-np.abs(s.Y-54-8*np.sin(s.X*.06))*1.1,0,1))); put(s,O(0,-72,45,11),STL,.8,gloss=1.2); put(s,O(6,-74,16,5),STL,1,shadow=.4); put(s,RR(-42,74,84,10,5),STL,.8)
@food('oj',(-70,-108,78,92),242)
def f(s): straw(s,18,-40,44,-102); cup(s,C('#ffa01e'),ice=1); put(s,O(46,-56,26),C('#ff8a10'),.6,gloss=.7); put(s,O(46,-56,20),C('#ffc04a'),.4,shadow=0,detail=np.cos(np.arctan2(s.Y+56,s.X-46)*8)*1.4,iw=.2)
@food('boba',(-68,-112,68,96),243)
def f(s): put(s,LineString([(10,-40),(22,-106)]).buffer(8),C('#8a5ad0'),1,gloss=1); cup(s,C('#c88a54'),a=52,b=40); [put(s,O(x,y,8.5),C('#2a1410'),1.1,gloss=1.6,tight=1.5,shadow=.1) for x,y in((-30,62),(-12,70),(8,66),(27,60),(-22,46),(-2,52),(18,48),(34,44),(-34,30))]; put(s,P('M-58 -58 C-54 -84 54 -84 58 -58 C40 -50 -40 -50 -58 -58Z'),GLS,.8,gloss=1.6,tight=1.4)
@food('coffee',(-84,-86,96,80),244)
def f(s):
    rin(s,62,2,26,28,WHT); put(s,P('M-66 -36 C-66 30 -44 66 -2 66 C40 66 62 30 62 -36Z'),C('#f6f0e6'),1,gloss=1.2,tight=1); put(s,O(-2,-36,64,18),C('#fffaf0'),.7); put(s,O(-2,-35,56,14),C('#6a3a1e'),.4,gloss=1.1,shadow=0); put(s,P('M-2 -26 C-24 -34 -22 -46 -2 -40 C18 -46 20 -34 -2 -26Z'),C('#f2dcb8'),.4,shadow=0,iw=.2)
def rin(s,x,y,a,b,c): m=ringm(s,O(x,y,a,b).difference(O(x,y,a-11,b-11))); s.lay(m,s.puff(m,1),c,1,1,shadow=0)
@food('milk',(-62,-104,62,92),245)
def f(s): put(s,P('M-50 -34 L-26 -76 L26 -76 L50 -34 L50 78 Q0 88 -50 78Z').buffer(2),C('#f4f8fc'),.7,gloss=.8,col=(np.tile(hexc('#4a9ad8'),(s.h,s.w,1)),np.clip((s.Y-42)*.5,0,1)*(s.Y<72))); put(s,RR(-30,-92,60,18,5),C('#4a9ad8'),.9,gloss=1); put(s,P('M-50 -34 L50 -34 L26 -74 L-26 -74Z'),C('#dce8f2'),.4,shadow=0,iw=.4)
@food('tea',(-100,-72,100,72),246)
def f(s):
    put(s,P('M54 -8 C70 -10 78 -30 92 -34 L96 -24 C86 -14 84 12 60 22Z'),C('#5a9a7a'),1,gloss=1.2); rin(s,-66,2,28,30,C('#5a9a7a')); put(s,P('M-60 -20 C-70 30 -44 62 0 62 C44 62 70 30 60 -20Z'),C('#68ac88'),1,gloss=1.4,tight=1.2,detail=s.n(12)*.4); put(s,O(0,-22,58,16),C('#7cc09c'),.9,gloss=1.1); put(s,P('M-34 -28 C-30 -48 30 -48 34 -28Z'),C('#68ac88'),1,gloss=1.1); put(s,O(0,-52,10),GLD,1,gloss=1.2)
@food('coconut',(-84,-100,84,84),247)
def f(s): put(s,O(0,8,74,70),C('#7a4a26'),1,detail=np.sin(s.X*1.1+s.n(4)*2)*.8+s.n(1.4)*.8,gloss=.4,tight=.3); put(s,O(6,-42,44,16),C('#fffdf4'),.7,gloss=.9); put(s,O(6,-42,33,10),C('#d8f0ee'),.4,gloss=1.4,shadow=.2); put(s,LineString([(14,-44),(38,-94)]).buffer(5.5),C('#e8403a'),1,gloss=1)
@food('punch',(-140,-118,140,120),248)
def f(s):
    put(s,P('M-34 82 L-50 108 Q0 118 50 108 L34 82Z'),GLS,.9,gloss=1.3); put(s,P('M-122 -34 C-120 50 -70 94 0 94 C70 94 120 50 122 -34Z'),C('#e8385a'),1,gloss=1.7,tight=1.6,detail=np.sin(np.arctan2(s.Y+34,s.X)*20)*.8); put(s,O(0,-36,124,26),C('#ffd0d8'),.7,gloss=1.4)
    for x,y,c in((-70,-42,'#ff9a1e'),(-20,-50,'#ffe04a'),(34,-44,'#ff9a1e'),(82,-40,'#8ad04a')): put(s,O(x,y,25,14),C(c),.7,detail=np.cos(np.arctan2((s.Y-y)*1.8,s.X-x)*8)*1.1,gloss=1)
    put(s,L_('M66 -40 C80 -80 96 -100 118 -108',6),STL,1,gloss=1.2); lf(s,4,-66,-30,18,8); lf(s,18,-70,-60,16,7)
@food('pearls',(-86,-74,86,74),249)
def f(s): [put(s,O(x,y,r),C('#3a1c14'),1.1,gloss=1.8,tight=1.6) for x,y,r in((-50,24,30),(50,26,30),(-28,-34,30),(32,-32,30),(0,12,42))]
@food('taroball',(-88,-70,88,74),250)
def f(s): put(s,RR(-76,-6,74,62,22),C('#f29a3c'),1,gloss=1,detail=s.n(8)*.5); put(s,RR(10,-10,70,62,22),C('#f6d25a'),1,gloss=1); put(s,RR(-46,-58,92,84,28),C('#a878d0'),1,gloss=1.1,tight=.9,detail=s.n(8)*.6)
@food('cheesetea',(-66,-100,66,94),251)
def f(s): cup(s,C('#7ab050'),top=-40,a=52,b=42); put(s,P('M-56 -62 L-52 -26 C-40 -14 -34 -30 -20 -20 C-8 -8 4 -28 18 -18 C30 -10 40 -28 52 -26 L56 -62Z'),C('#fff4d8'),1,gloss=.9); put(s,O(0,-62,56,13),C('#fffaf0'),.7,gloss=.8); dots(s,9,C('#8a5a2a'),1.8,lambda x,y:y<-56,4)
@food('shake',(-70,-116,70,96),252)
def f(s): straw(s,20,-60,34,-110,'#ffd23c'); put(s,P('M-52 -46 C-46 20 -30 50 -14 62 L-14 76 L-34 86 Q0 94 34 86 L14 76 L14 62 C30 50 46 20 52 -46Z'),C('#f88aa4'),1,gloss=1.5,tight=1.4); [put(s,O(0,y,w,h),C('#fffaf2'),1,gloss=.8,detail=np.sin((s.X*.4+s.Y)*.3)) for w,y,h in((56,-50,17),(40,-70,15),(20,-86,11))]; put(s,O(-6,-98,11),RED2,1,gloss=1.5)
@food('lemonade',(-72,-108,72,92),253)
def f(s): straw(s,-14,-40,-34,-102,'#6ac04a'); cup(s,C('#ffe34a'),ice=1); put(s,O(40,-60,27),C('#f8d020'),.6,gloss=.7); put(s,O(40,-60,20),C('#fff29a'),.4,shadow=0,detail=np.cos(np.arctan2(s.Y+60,s.X-40)*8)*1.4,iw=.2); lf(s,6,-72,-50,18,8)
@food('popsicle',(-56,-104,56,112),254)
def f(s): put(s,RR(-10,50,20,56,8),C('#e2b878'),1); put(s,P('M-44 -46 C-44 -84 -24 -96 0 -96 C24 -96 44 -84 44 -46 L44 54 Q44 64 34 64 L-34 64 Q-44 64 -44 54Z'),C('#ff6a8a'),1,gloss=1.3,tight=1.1,detail=s.n(5)*.5,col=(np.tile(hexc('#ffd04a'),(s.h,s.w,1)),np.clip((s.Y-22)*.3,0,1)))
# ---------- 水果 ----------
@food('grape',(-84,-104,84,114),261)
def f(s): put(s,L_('M0 -60 C2 -80 10 -90 22 -94',5),C('#8a6034'),1); [put(s,O(x,y,23),C('#7a3ab0'),1.1,gloss=1.4,tight=1.3) for x,y in((-20,70),(18,72),(0,86),(-52,-34),(52,-34),(-42,8),(44,8),(-30,42),(30,42),(-20,-50),(22,-50),(0,-12),(0,22))]; put(s,P('M-4 -62 C-34 -92 -66 -80 -70 -60 C-50 -44 -20 -46 -4 -62Z'),GRN,.8,gloss=.7)
@food('strawberry',(-84,-92,84,94),262)
def f(s): put(s,P('M-68 -30 C-72 20 -34 84 0 86 C34 84 72 20 68 -30 C60 -60 30 -58 0 -54 C-30 -58 -60 -60 -68 -30Z'),C('#ec2230'),1.05,gloss=1.3,tight=1.1); dots(s,30,C('#ffe07a'),2.6,lambda x,y:FACE_(x,y) and y>-40,7,1.5); [lf(s,24*math.cos(math.radians(a)),-56+10*math.sin(math.radians(a)),a,25,9) for a in(10,50,90,130,170,-60,-120)]
@food('banana',(-122,-74,122,74),263)
def f(s): d,_=K.tube('M-96 -34 C-70 40 50 60 100 -26',lambda t:10+24*math.sin(math.pi*min(1,max(0,t*.9+.05)))**.7); put(s,d,C('#ffd42a'),1,gloss=.9,tight=.7,detail=np.clip(1-np.abs(s.Y-20-24*np.cos(s.X*.012))/6,0,1)*1.4); put(s,O(-98,-42,10,13,-20),C('#7a5a1e'),1); put(s,O(102,-32,7,8),C('#5a4418'),1); dots(s,7,C('#a87a20'),2.6,lambda x,y:abs(x)>44,8,1.6)
@food('orange',(-82,-90,82,82),264)
def f(s): put(s,O(0,4,72,70),C('#ff9014'),1.05,detail=s.n(1.3)*.5,gloss=1,tight=.8); put(s,O(2,-60,10,6),GRN,1); lf(s,24,-70,-24,26,11)
@food('apple',(-84,-104,84,86),265)
def f(s): put(s,P('M0 -48 C-26 -68 -74 -56 -74 -4 C-74 48 -38 78 -14 76 C-6 74 6 74 14 76 C38 78 74 48 74 -4 C74 -56 26 -68 0 -48Z'),C('#e02a2a'),1.05,gloss=1.4,tight=1.2,detail=np.sin(s.X*.4+s.n(20)*2)*.3,col=(np.tile(hexc('#ffd04a'),(s.h,s.w,1)),np.clip(-(s.Y+30)/60+s.n(14)*.12,0,.5))); put(s,L_('M0 -50 C0 -70 6 -84 14 -94',5),C('#7a4a24'),1); lf(s,30,-76,-20,24,10)
@food('kiwi',B0,266)
def f(s): r=np.hypot(s.X/1.04,s.Y); an=np.arctan2(s.Y,s.X); put(s,O(0,0,78,74),C('#8a6234'),.9,detail=s.n(1.4)*.9,gloss=.2); put(s,O(0,0,69,65),C('#8ccc34'),.5,gloss=1.3,tight=1.2,detail=np.cos(an*26)*.9,col=(np.tile(hexc('#f6ffd8'),(s.h,s.w,1)),np.clip((24-r)/8+np.clip(np.cos(an*26)-.4,0,1)*(r<58)*.5,0,1))); [put(s,O(46*math.cos(a),44*math.sin(a),2.8,5.4,math.degrees(a)+90),C('#1c1a14'),1,shadow=.2,iw=.3) for a in np.linspace(0,6.28,23) if abs(math.cos(a)*46)>40 or abs(math.sin(a)*44)>36]
@food('pineapple',(-82,-152,82,98),267)
def f(s): [lf(s,28*math.sin(math.radians(a)),-86-20*math.cos(math.radians(a)),a-90,38,10) for a in(-62,62,-36,36,-14,14,0)]; q=np.abs(np.sin((s.X+s.Y)*.115))*np.abs(np.sin((s.X-s.Y)*.115)); put(s,P('M-56 -10 C-58 -56 -30 -66 0 -66 C30 -66 58 -56 56 -10 C58 50 40 90 0 90 C-40 90 -58 50 -56 -10Z'),C('#f2ac28'),1,detail=q*3.2,gloss=.7,mul=1-np.clip(.25-q,0,.25)[...,None]*np.array([.9,1.5,1.6]))
@food('melon',(-136,-124,136,124),268)
def f(s): t=np.sin((s.X/ (np.sqrt(np.clip(1-(s.Y/118)**2,.05,1))*128))*8.4+s.n(9)*.9); put(s,O(0,2,126,114),C('#3f9a3a'),1,gloss=1.3,tight=1.1,mul=1-np.clip(t*2,0,1)[...,None]*np.array([.62,.48,.6])); put(s,L_('M4 -108 C6 -120 20 -120 26 -114',5),GRN,1)
@food('mango',(-90,-76,90,76),269)
def f(s): put(s,P('M-78 10 C-80 -36 -34 -64 14 -60 C60 -56 86 -20 78 16 C70 52 30 66 -10 64 C-50 62 -76 46 -78 10Z'),C('#ffac1e'),1.05,gloss=1.2,tight=1,col=(np.tile(hexc('#f0483a'),(s.h,s.w,1)),np.clip((s.X-s.Y-24)/80,0,.75))); put(s,O(20,-60,7,5),C('#7a5a24'),1); lf(s,40,-66,-14,22,9)
@food('dragon',(-106,-120,106,92),270)
def f(s): put(s,O(0,4,66,74),C('#ec2a7e'),1,gloss=1,detail=s.n(10)*.4); [put(s,TR(RO(P('M-4 -11 C16 -16 34 -8 40 0 C28 6 12 14 -4 11Z'),a,origin=(0,0)),x,y),C('#7ac04a' if i%2 else '#f468a4'),.9,gloss=.8) for i,(x,y,a) in enumerate(((-46,-34,215),(46,-34,-35),(-58,14,190),(58,14,-10),(-40,54,160),(40,54,20),(-16,-62,250),(16,-62,-70),(0,-72,-90)))]
@food('durian',(-100,-102,108,92),271)
def f(s):
    c=C('#b8a83a'); put(s,L_('M0 -66 L2 -92',7),C('#7a5a2a'),1); T=[]; R=s.r
    for y in np.arange(-62,70,18):
        w=math.sqrt(max(0,1-(y-2)**2/5000))*76
        for x in np.arange(-w,w+1,20)+(9 if int(y/18)%2 else 0): T.append((x,y))
    put(s,O(0,2,72,68),C('#8a7a24'),1); [put(s,P(f'M{x-13} {y+9} L{x+x*.12} {y-15} L{x+13} {y+9} Q{x} {y+15} {x-13} {y+9}Z').buffer(1),c,1.2,gloss=.7,shadow=.5,iw=.6) for x,y in T]
@food('blueberry',(-80,-80,80,80),272)
def f(s): put(s,O(0,4,68,66),C('#4458b8'),1.05,detail=s.n(3)*.25,gloss=.7,tight=.4,mul=1+np.clip(s.n(6)*.12,-.1,.25)[...,None]*np.ones(3)); put(s,Polygon([(q*math.cos(a),-44+q*.5*math.sin(a)) for a,q in((i*math.pi/5,24 if i%2 else 12) for i in range(10))]).buffer(2),C('#2a3478'),1,gloss=.5)
@food('raspberry',(-78,-92,78,88),273)
def f(s): [put(s,O(x+(8 if i%2 else 0)-4,y,15,14),C('#e02a56'),1.15,gloss=1.4,tight=1.3,shadow=.5,iw=.5) for i,y in enumerate(range(68,-46,-19)) for x in np.arange(-1,1.01,.5)*(math.sin((y+66)/150*3.0)*52+8)]; [lf(s,20*math.cos(math.radians(a)),-56+8*math.sin(math.radians(a)),a,22,7) for a in(10,60,120,170,-90)]
@food('cherry',(-90,-100,90,84),274)
def f(s): put(s,L_('M-38 0 C-30 -50 -10 -80 26 -90',4),GRN,1); put(s,L_('M42 6 C44 -40 40 -70 26 -90',4),GRN,1); lf(s,46,-88,8,26,11); put(s,O(46,34,38,37),C('#c0102a'),1.05,gloss=1.7,tight=1.6); put(s,O(-30,30,48,46),C('#d8142c'),1.05,gloss=1.7,tight=1.6)
# ---------- 快餐 ----------
@food('fries',(-76,-104,76,88),281)
def f(s): [put(s,RO(RR(x-8,y,16,96,4),a),C('#ffc638'),1,detail=s.n(3)*.4,gloss=.6) for x,y,a in((-44,-70,-9),(-22,-92,-4),(2,-84,2),(24,-96,5),(44,-68,10),(-34,-56,-5),(12,-62,-2),(34,-58,4))]; put(s,P('M-60 -16 C-30 6 30 6 60 -16 L46 74 Q0 86 -46 74Z'),C('#e0302a'),.8,gloss=.9,tight=.6,col=(np.tile(hexc('#fff0d8'),(s.h,s.w,1)),np.clip(np.sin(s.X*.24)*5,0,1)*.9*(s.Y>44)))
@food('nugget',(-86,-72,86,74),282)
def f(s): put(s,P('M-74 -6 C-78 -44 -44 -62 -16 -56 C6 -68 44 -64 58 -42 C82 -28 80 14 66 34 C50 64 10 60 -10 62 C-44 68 -72 40 -74 -6Z'),C('#e09a34'),1,detail=s.n(2.2)*1.2+s.n(6)*.8,gloss=.6,tight=.4)
@food('onionring',B0,283)
def f(s): g_=O(0,0,76,74).difference(O(0,-34,30,17)); m=ringm(s,g_); s.lay(m,s.puff(m,.8),C('#e8a43c'),1.1,.6,s.n(2)*1.3+s.n(6)*.7,shadow=0)
@food('hotdog',(-122,-58,122,62),284)
def f(s): put(s,RR(-104,-34,208,60,29),BRD,1,detail=s.n(4)*.3,gloss=.8); put(s,RR(-114,-24,228,44,22),C('#c8442a'),1.05,gloss=1.4,tight=1.1); put(s,RR(-104,4,208,48,24),BRD,1,detail=s.n(4)*.3,gloss=.9); put(s,L_('M-96 -8 C-84 -26 -72 8 -58 -10 C-46 -28 -34 8 -20 -10 C-8 -28 6 8 20 -10 C32 -28 46 8 60 -10 C74 -28 84 6 96 -8',4.6),C('#ffc81e'),1.1,gloss=1.4,tight=1.2,shadow=.5)
@food('pizza',(-92,-92,92,98),285)
def f(s): put(s,P('M-76 -48 L0 90 L76 -48 C40 -66 -40 -66 -76 -48Z').buffer(3),C('#ffc23a'),.7,detail=s.n(6)*.8,gloss=1.2,tight=.9); put(s,L_('M-78 -50 C-40 -78 40 -78 78 -50',14),BRD,1,detail=s.n(4)*.5,gloss=.8); [put(s,O(x,y,r),C('#c8301e'),.8,detail=s.n(3)*.5,gloss=.9) for x,y,r in((-50,-22,15),(50,-26,15),(0,62,12))]; lf(s,-24,48,40,11,5); lf(s,30,34,-50,11,5)
@food('drumstick',(-106,-72,106,74),286)
def f(s): put(s,unary_union([LineString([(20,8),(82,34)]).buffer(10),O(88,28,12),O(84,44,12)]),C('#fff0dc'),1,gloss=.8); put(s,P('M-92 -10 C-90 -52 -40 -64 0 -46 C34 -32 44 -4 56 12 C54 26 40 30 26 28 C0 48 -40 58 -66 46 C-86 36 -94 14 -92 -10Z'),C('#d88028'),1,detail=s.n(2.2)*1.3+s.n(6)*.8,gloss=.8,tight=.5)
@food('taco',(-100,-76,100,68),287)
def f(s): put(s,unary_union([O(x,-24-28*math.cos(x*.017),17,14) for x in range(-70,71,20)]).buffer(-1).buffer(1),C('#6abf3a'),1,detail=s.n(3)*1.2,gloss=.6); [put(s,O(x,-34-24*math.cos(x*.017),12,10),C(c),1,gloss=1) for x,c in((-46,'#e0342a'),(-8,'#ffc83a'),(32,'#e0342a'),(58,'#ffc83a'))]; put(s,P('M-90 44 C-88 -20 -46 -46 0 -46 C46 -46 88 -20 90 44 Q0 62 -90 44Z'),C('#f0b03a'),.8,detail=s.n(3)*.8+s.n(9)*.5,gloss=.6)
@food('burger',(-140,-136,140,130),288)
def f(s):
    put(s,P('M-112 84 L112 84 C114 108 92 118 0 118 C-92 118 -114 108 -112 84Z'),BRD,1,gloss=.7)
    def layer(y,h,c,w=118,wob=0,**k): put(s,unary_union([RR(-w,y,2*w,h,h*.45)]+([O(x,y+h*.6+4*math.sin(x),13,h*.5) for x in np.linspace(-w,w,15)] if wob else [])).buffer(-1).buffer(1),C(c),1,**k)
    layer(62,30,'#6a3418',116,detail=s.n(2.4)*1.2,gloss=.6); layer(46,18,'#ffc42e',120,gloss=1); put(s,P('M-60 60 L-36 84 L-12 60Z'),C('#ffc42e'),.7); layer(28,20,'#e0382a',108,gloss=1.2); layer(12,20,'#74c23e',122,1,detail=s.n(3),gloss=.7); layer(-12,28,'#6a3418',116,detail=s.n(2.4)*1.2,gloss=.6); layer(-26,18,'#ffc42e',120,gloss=1)
    put(s,P('M-118 -20 C-122 -90 -66 -124 0 -124 C66 -124 122 -90 118 -20 C80 -10 -80 -10 -118 -20Z'),BRD,1,detail=s.n(5)*.3,gloss=1.1,tight=.8); dots(s,26,C('#fff0cc'),4,lambda x,y:y<-62,5,1.7)
@food('friedegg',(-96,-84,96,84),289)
def f(s): put(s,P('M-82 10 C-92 -30 -60 -44 -40 -62 C-10 -80 30 -70 50 -52 C80 -44 92 -6 78 20 C74 50 40 70 6 64 C-20 78 -76 60 -82 10Z'),C('#fffaf0'),.7,detail=s.n(8)*.5,gloss=.9,tight=.6); put(s,O(2,0,44,42),C('#ffb81e'),1.1,gloss=1.7,tight=1.5)
@food('pancake',(-96,-78,96,76),290)
def f(s): [put(s,O(0,y,82,25),C('#dc9a44'),1,detail=s.n(6)*.4,gloss=.6) for y in(42,20,-2,-22)]; put(s,P('M-60 -28 C-50 -46 50 -46 62 -26 C66 -10 54 -4 50 10 C46 24 36 20 36 4 C30 -8 -10 -10 -20 2 C-24 20 -36 20 -38 2 C-46 -8 -62 -14 -60 -28Z'),C('#b8600e'),.9,gloss=1.7,tight=1.5); put(s,RO(RR(-18,-54,38,26,5),-8),C('#ffe88a'),.8,gloss=1)
@food('waffle',B0,291)
def f(s): q=np.maximum(np.cos(s.X*.19),np.cos(s.Y*.19)); put(s,RR(-74,-72,148,146,34),C('#e0a044'),.9,detail=np.clip(q*3,-1.5,1.5)*1.5,gloss=.7,tight=.5,mul=1-np.clip(-q,0,.5)[...,None]*np.array([.25,.5,.7])); put(s,RO(RR(28,-60,30,24,5),12),C('#ffe88a'),.8,gloss=1)
@food('sushi',(-100,-66,100,70),292)
def f(s): put(s,RR(-82,-8,164,66,28),C('#fffdf6'),.9,detail=s.n(1.8)*1.7,gloss=.4); put(s,P('M-92 0 C-90 -44 -50 -54 0 -54 C56 -54 92 -36 92 4 C88 18 60 10 0 10 C-56 10 -86 20 -92 0Z'),C('#ff7a4a'),1,gloss=1.3,tight=1.1,col=(np.tile(hexc('#ffe0cc'),(s.h,s.w,1)),np.clip(np.sin((s.X+s.Y*1.6)*.2)*5-3.4,0,1)))
@food('onigiri',(-84,-80,84,80),293)
def f(s): put(s,P('M-12 -66 Q0 -74 12 -66 L72 40 Q76 64 52 66 L-52 66 Q-76 64 -72 40Z'),C('#fffdf6'),1,detail=s.n(1.8)*1.6,gloss=.4); put(s,RR(-26,42,52,30,4),C('#1e3a26'),.7,gloss=.6,detail=s.n(2)*.5)
@food('maki',B0,294)
def f(s): put(s,O(0,0,74),C('#1e3626'),.9,gloss=.8,detail=s.n(2)*.4); put(s,O(0,0,64),C('#fffdf6'),.7,detail=s.n(1.8)*1.7,gloss=.4,shadow=0); [put(s,O(x,y,13),C(c),.8,gloss=1) for x,y,c in((0,-40,'#ff7a4a'),(-42,38,'#7cc83e'),(42,38,'#ffc83a'))]
GROUP=dict(sweet='cookie macaron donut marsh pudding icecream cupcake tower choco truffle brownie gummy lolly candy',pot='jiaozi baozi tangyuan tofu shrimp springroll beefroll duck shaomai hargow eggtart chili lotus fishball corn carrot broccoli',soda='soda oj boba coffee milk tea coconut punch pearls taroball cheesetea shake lemonade popsicle',fruit='grape strawberry banana orange apple kiwi pineapple melon mango dragon durian blueberry raspberry cherry',burger='fries nugget onionring hotdog pizza drumstick taco burger friedegg pancake waffle sushi onigiri maki')
def make(n):
    fn,b,seed=F[n]; s=Pan(*b,seed); fn(s); s.save('pf/'+n)
if __name__=='__main__':
    os.makedirs('pf',exist_ok=True); L=sys.argv[1:] or list(F); from multiprocessing import Pool
    def t(n):
        try: make(n); return ''
        except Exception as e: return f'{n}: {type(e).__name__} {e}'
    with Pool(2) as p: print([x for x in p.map(t,L) if x])
    for g_,v in GROUP.items():
        v=v.split(); o=Image.new('RGB',(9*200,2*200),'#e8d8b0')
        for i,n in enumerate(v):
            if not os.path.exists(f'pf/{n}.png'): continue
            a=Image.open(f'pf/{n}.png').convert('RGBA'); a.thumbnail((190,190)); o.paste(a,(i%9*200+5,i//9*200+5),a)
        o.save(f'/tmp/g_{g_}.png')
