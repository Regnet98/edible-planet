# 酸菜层的三种食材：酸菜球、酸黄瓜、黑麦酸面包
from tools import *
import cast as K
CAB=[(0,'#5a5a1c'),(.25,'#a3a03c'),(.48,'#d6cf72'),(.7,'#efeaa8'),(.88,'#fbf9d8'),(1,'#ffffff')]
GUR=[(0,'#142408'),(.25,'#33501a'),(.48,'#5f8428'),(.7,'#93b542'),(.88,'#cfe07c'),(1,'#faffe0')]
RYE=[(0,'#120805'),(.28,'#2e170f'),(.52,'#54301f'),(.75,'#865539'),(.9,'#bf8c66'),(1,'#ecccaa')]
def kraut(): # 一团酸菜丝
    s=Pan(-96,-92,96,88,61); X,Y=s.X,s.Y; R=s.r; m=s.mask(Point(0,0).buffer(70,quad_segs=30)); s.lay(m,s.puff(m,1),CAB,.5,.3,s.n(4)*.6,mul=np.full((s.h,s.w,1),.78),shadow=0)
    for i in range(150): # 顺着球绕的短丝，边上不乱翘
        a=R.uniform(0,6.3); d=68*math.sqrt(R.uniform(.55,1)) if i<82 else 58*math.sqrt(R.uniform(0,1)); L=R.uniform(18,34); e=R.uniform(-.9,.9); n=[]
        for u in np.linspace(-1,1,9): t=a+u*L/max(d,30); r=d+u*e*16+4*math.sin(u*3+i); n.append((r*math.cos(t),r*math.sin(t)))
        k=R.uniform(.88,1.07); put(s,LineString(n).buffer(R.uniform(2.4,4.3),quad_segs=6),CAB,.9,gloss=.9,tight=.6,shadow=.42,iw=.55,ink='#77752e',mul=np.full((s.h,s.w,1),k)*np.array([1,1,R.uniform(.84,1.1)]))
    for x,y in((-48,-34),(44,40),(50,-26)): put(s,Point(x,y).buffer(8),[(0,'#0e0a24'),(.4,'#2e2654'),(.7,'#625a94'),(1,'#d8d2ff')],1.1,shadow=.7)   # 杜松子
    s.save('f_kraut'); sil('f_kraut',s)
def gurke():
    s=Pan(-140,-70,140,72,62); X,Y=s.X,s.Y; R=s.r; bump=np.zeros_like(X); tip=np.zeros_like(X)
    for _ in range(56): x,y,r=R.uniform(-122,122),R.uniform(-50,50),R.uniform(3,5.5); d=np.hypot(X-x,Y-y); bump=np.maximum(bump,np.sqrt(np.clip(r*r-d*d,0,None))*.8); tip=np.maximum(tip,np.clip(1.4-d/2,0,1))
    d,_=K.tube('M-96 12 C-50 34 40 28 98 -14',lambda t:31+9*math.sin(math.pi*t)); st=np.clip(np.sin((Y-X*.05)*.32+s.n(16)*1.2),0,1)
    put(s,LineString([(118,-24),(131,-34)]).buffer(5),[(0,'#2a3a10'),(.5,'#6d8a30'),(1,'#d2e08c')],1)
    put(s,d,GUR,1.05,gloss=1.1,tight=1.2,detail=bump+s.n(9)*.3,mul=1+(st*.16)[...,None]*np.array([1,.8,.5])-(np.clip(s.n(12),0,1.5)*.08)[...,None],col=(np.tile(hexc('#e6eca0'),(s.h,s.w,1)),tip*.55))
    for x,y in((-84,-6),(-62,40),(70,30),(92,-2),(-104,24)): put(s,Point(x,y).buffer(5),[(0,'#8a5a0a'),(.5,'#e0ae34'),(1,'#fff0b0')],1,shadow=.6)   # 芥末籽
    for a,l in((-2.5,34),(-2.1,40),(-1.7,36),(-2.9,26)): put(s,LineString([(-78,14),(-78+l*math.cos(a),14+l*math.sin(a))]).buffer(1.6),[(0,'#1e3a0c'),(.5,'#4d7a20'),(1,'#a8cc60')],1,shadow=.4,iw=.5)
    s.save('f_gurke'); sil('f_gurke',s)
def brot(): # 一片厚厚的黑面包
    s=Pan(-104,-88,112,88,63); X,Y=s.X,s.Y; R=s.r; sh='M-78 -30 C-96 -66 -52 -78 -10 -76 C40 -80 92 -66 82 -28 C76 -12 80 10 82 46 Q82 72 58 72 L-56 74 Q-80 74 -80 48 C-80 12 -72 -12 -78 -30Z'; g_=P(sh)
    from shapely.affinity import translate
    put(s,unary_union([translate(g_,i*2,-i*1) for i in range(8)]),[(0,'#0c0503'),(.3,'#22100a'),(.55,'#402115'),(.8,'#774a30'),(1,'#d09c74')],.7,detail=s.n(3)*.5)
    hol=np.zeros_like(X); 
    for _ in range(60): x,y,r=R.uniform(-70,72),R.uniform(-64,64),R.uniform(1.4,4.2); hol=np.maximum(hol,np.clip(1.3-np.hypot((X-x)/r,(Y-y)/(r*.7)),0,1))
    m=s.mask(g_.buffer(-1)); s.lay(m,s.puff(m,.5),RYE,.35,.15,s.n(1.4)*.45+s.n(4)*.5-hol*3,mul=(1-hol[...,None]*.45)*(1-np.clip(1-edt(m>.5)/S/9,0,1)[...,None]*.45),shadow=.6)
    for _ in range(30): # 葵花籽、燕麦
        x,y,a=R.uniform(-66,68),R.uniform(-62,60),R.uniform(0,3.1); c,z=math.cos(a),math.sin(a); put(s,Polygon([(x+u*c-v*z,y+u*z+v*c) for u,v in((-6,0),(-1,-2.6),(6,0),(-1,2.6))]).buffer(.7),[(0,'#6a4a2a'),(.45,'#cfae7e'),(1,'#fff2d2')],1,shadow=.5,iw=.6)
    fl=np.clip(s.n(5)*.6+.2-(Y+52)/22,0,1)*np.clip(edt(m<.5)*0+m,0,1)*np.clip(s.n(1)*.6+.6,0,1); s.c=s.c*(1-fl[...,None]*.75)+np.array([1,.97,.9])*fl[...,None]*.75
    s.save('f_brot'); sil('f_brot',s)
if __name__=='__main__':
    kraut(); gurke(); brot(); [jelly(n) for n in('f_kraut','f_gurke','f_brot')]
