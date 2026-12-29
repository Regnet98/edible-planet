# 每种食材最好的版本，和圣诞版本（雪、圣诞帽、彩灯）
from sour import *
from special import tint,img,put_,sat,YEL
class On(Pan): # 在已经画好的图上接着画
    def __init__(s,n,seed,up=0,pad=0):
        a=img(n); H,W=a.shape[:2]; b=BOX[n]; super().__init__(b[0]-pad,b[1]-up,b[0]+b[2]+pad,b[1]+b[3],seed); s.c[up*S:up*S+H,pad*S:pad*S+W]=a[...,:3]; s.a[up*S:up*S+H,pad*S:pad*S+W]=a[...,3]; s.box=(b[0]-pad,b[1]-up,b[2]+2*pad,b[3]+up)
BOX=dict(f_sausage=(-150,-96,282,168),f_nurn=(-78,-46,156,96),f_pea=(-68,-100,136,166),f_bacon=(-142,-92,272,170),f_pretzel=(-152,-130,304,210),f_schnitzel=(-122,-82,244,162),f_cake=(-110,-184,226,268),f_knuckle=(-158,-204,316,340),f_kraut=(-96,-92,192,180),f_gurke=(-140,-70,280,142),f_brot=(-104,-88,216,176))
BOX.update({k+'_b':v for k,v in list(BOX.items())})
GF=[(0,'#8a4a04'),(.3,'#d48c10'),(.5,'#ffc62e'),(.75,'#ffe98c'),(1,'#fffef0')]
def leaf(s,n,seed,lo=5,hi=11,ok=lambda x,y:True): # 金箔：不规则的小薄片
    R=np.random.default_rng(seed); k=0
    while k<n:
        x,y=R.uniform(s.b[0],s.b[2]),R.uniform(s.b[1],s.b[3]); i,j=int((y-s.b[1])*S),int((x-s.b[0])*S); r=R.uniform(lo,hi); q=int(r*S*.8)
        if not ok(x,y) or i-q<0 or j-q<0 or i+q>=s.h or j+q>=s.w or s.a[i-q:i+q,j-q:j+q].min()<.9: 
            if R.random()<.002: break
            continue
        put(s,Polygon([(x+r*R.uniform(.45,1.1)*math.cos(t),y+r*R.uniform(.45,1.1)*math.sin(t)) for t in np.linspace(0,6.28,9)[:-1]]),GF,.5,gloss=1.4,tight=1.3,shadow=.45,iw=.5,ink='#8a4a04',detail=s.n(1.6)*.5); k+=1
def best(only=''):
    tint('f_pea','f_pea_b',[(0,'#02281c'),(.25,'#046a44'),(.45,'#0fb06a'),(.64,'#4fe29a'),(.84,'#c4ffd8'),(1,'#ffffff')]); s=On('f_pea_b',71); X,Y=s.X,s.Y
    s.c+=(np.exp(-(((X-14)/34)**2+((Y-34)/18)**2))*.42*s.a)[...,None]*np.array([.75,1,.6]); 
    for x,y,r in((-44,26,7),(38,-34,6),(46,18,4.5),(-14,-42,5)): put(s,Point(x,y).buffer(r),[(0,'#0a6a4a'),(.4,'#8af0c0'),(.7,'#e8fff4'),(1,'#ffffff')],1.2,gloss=1.4,tight=1.5,shadow=.5,iw=.5,ink='#0a5a3a')
    s.save('f_pea_b')
    # 伊比利亚火腿：一整条腿，黑蹄子，切面上全是油花
    s=Pan(-142,-92,130,78,72); X,Y=s.X,s.Y
    put(s,P('M96 -66 L112 -84 Q124 -88 126 -74 Q128 -60 112 -52 L104 -50Z'),[(0,'#060405'),(.4,'#1e1a1e'),(.7,'#4c464e'),(1,'#c4bcc8')],1)
    leg='M-122 14 C-126 -40 -72 -70 -18 -58 C24 -50 50 -58 92 -74 Q104 -74 108 -62 Q110 -52 102 -46 C72 -26 58 0 38 34 C18 72 -58 82 -96 58 C-114 48 -121 34 -122 14Z'
    put(s,P(leg),[(0,'#2e0f06'),(.28,'#7a3a12'),(.5,'#c07a2c'),(.72,'#e8b25e'),(.9,'#ffe0a0'),(1,'#fff6da')],1,detail=s.n(8)*.7+s.n(2)*.15,mul=1-np.clip(s.n(10)*.16,0,.35)[...,None]*np.array([.6,.9,1]))
    cutf=P('M-108 14 C-110 -30 -66 -52 -24 -42 C10 -34 26 -8 18 20 C8 56 -50 66 -84 48 C-100 40 -107 30 -108 14Z'); put(s,cutf,[(0,'#b9895a'),(.4,'#ecd2a4'),(.7,'#fff3dc'),(1,'#ffffff')],.5,gloss=.5,tight=.3,shadow=.4)
    v=np.abs(s.n(7)+.5*s.n(3)); vein=np.clip(1-v/.17,0,1); v2=np.abs(s.n(4)); vein=np.maximum(vein,np.clip(1-v2/.12,0,1)*.7); m=cutf.buffer(-9)
    put(s,m,[(0,'#3c0210'),(.28,'#7a0618'),(.5,'#ae1426'),(.72,'#d83c42'),(.9,'#f68a80'),(1,'#ffe0d8')],.55,gloss=1,tight=.9,shadow=.25,col=(np.tile(hexc('#ffe6d4'),(s.h,s.w,1)),G(vein,1)*.88),detail=s.n(3)*.25)
    put(s,LineString([(66,-66),(78,-32)]).buffer(4),GF,1,shadow=.5); put(s,LineString([(72,-65),(84,-34)]).buffer(2),[(0,'#6a0a0a'),(.5,'#d8281c'),(1,'#ff9a80')],1,shadow=.2); s.save('f_bacon_b')
    # 松露香肠：深一点，贴着松露片和金箔
    tint('f_nurn','f_nurn_b',[(0,'#1c0c08'),(.28,'#4e2616'),(.5,'#8a4a24'),(.7,'#c47e3e'),(.88,'#f2c07a'),(1,'#fff2d0')]); s=On('f_nurn_b',73); R=s.r
    for x,y,r in((-44,2,8.5),(-26,24,7),(-2,29,7.5),(-15,-3,6),(56,14,6)):
        put(s,Point(x,y).buffer(r),[(0,'#050304'),(.4,'#1c1416'),(.7,'#4a3c3c'),(1,'#b8a8a0')],.6,shadow=.6,iw=.8,ink='#050203',col=(np.tile(hexc('#d8c4a4'),(s.h,s.w,1)),np.clip(1-np.abs(s.n(1.1))/.22,0,1)*.6*np.clip((r-1.6-np.hypot(s.X-x,s.Y-y)),0,1)))
    leaf(s,6,3,2.5,4,lambda x,y:not(2<x<58 and -26<y<22)); s.save('f_nurn_b')
    # 和牛香肠：粉红色，雪花一样的油花
    mu=lambda c:np.clip(np.minimum((c[...,0]-.78)/.1,(c[...,1]-c[...,2]-.42)/.12),0,1); tint('f_sausage','f_sausage_b',[(0,'#4a0414'),(.2,'#8e1428'),(.4,'#d23a48'),(.6,'#f4787c'),(.82,'#ffc8c0'),(1,'#fffaf4')],mu); s=On('f_sausage_b',74); k=np.clip(1-np.abs(s.n(5)+.4*s.n(2))/.2,0,1); k=np.maximum(k,np.clip(1-np.abs(s.n(3))/.12,0,1)*.8)
    o=img('f_sausage')[...,:3]; e=np.clip(edt(s.a>.5)/S/6,0,1); lum=s.c.mean(-1); k=G(k,1.2)*e*(1-mu(o))*np.clip(lum*2.4,0,1); s.c=s.c*(1-k[...,None]*.82)+np.array([1,.94,.88])*k[...,None]*.82; leaf(s,7,5,4,7,lambda x,y:not(30<x<104 and -62<y<18)); s.save('f_sausage_b')
    # 鱼子酱扭结：盐换成一堆堆鱼子酱
    tint('f_pretzel','f_pretzel_b',[(0,'#4a1c04'),(.25,'#a85a0a'),(.45,'#e89a1e'),(.62,'#ffc648'),(.82,'#ffe89a'),(1,'#fffbe0')]); s=On('f_pretzel_b',75); R=s.r; B=[(0,'#020308'),(.35,'#0e121c'),(.6,'#2c3546'),(.8,'#7a88a0'),(1,'#ffffff')]
    P_=[]; 
    for t in np.linspace(math.pi*1.02,math.pi*1.98,19):
        for j in range(5): P_.append((116*math.cos(t)*R.uniform(.90,1.03),-6+96*math.sin(t)*R.uniform(.90,1.05)-6,R.uniform(5.2,7)))
    for x,y,r in P_:
        if abs(x)<52 and y>-98: continue
        put(s,Point(x,y).buffer(r,quad_segs=8),B,1.2,gloss=1.3,tight=1.7,shadow=.4,iw=.5,ink='#020205')
    leaf(s,8,6,4,8,lambda x,y:y>-40); s.save('f_pretzel_b')
    # 维也纳小牛排：炸得又金又蓬，撒欧芹、配蔓越莓
    tint('f_schnitzel','f_schnitzel_b',[(0,'#6a3204'),(.25,'#c87e14'),(.45,'#f4b52e'),(.62,'#ffd760'),(.8,'#fff0a8'),(1,'#fffdf0')]); s=On('f_schnitzel_b',76); R=s.r
    for x,y in((-78,-24),(-70,28),(74,38),(84,-16),(-12,-46),(-88,2),(60,-42)):
        for _ in range(4): a=R.uniform(0,6.3); put(s,Point(x+5*math.cos(a),y+5*math.sin(a)).buffer(4.2),[(0,'#0e3a10'),(.5,'#3c8a2c'),(1,'#b4e680')],.8,shadow=.4,iw=.6,ink='#0e2a08')
    for x,y in((-84,26),(-74,38),(-90,38)): put(s,Point(x+8,y-4).buffer(8),[(0,'#3a020c'),(.28,'#7e0a20'),(.52,'#cf1c34'),(.75,'#f4606a'),(1,'#ffd0cc')],1.1,gloss=1.2,tight=1.4,shadow=.6)
    leaf(s,6,7,4,7,lambda x,y:abs(x)>50); s.save('f_schnitzel_b')
    # 萨赫蛋糕：奶油全换成亮亮的黑巧克力
    a=img('f_cake'); c=a[...,:3]; w=np.clip((.42-sat(c))/.1,0,1)*np.clip((c.mean(-1)-.45)/.12,0,1); w=G(w,1); l=c@np.array([.3,.55,.15]); n=ramp(np.clip((l-.45)/.55,0,1),[(0,'#100302'),(.35,'#2e0f08'),(.6,'#562212'),(.82,'#9a5230'),(.95,'#f0c8a4'),(1,'#fffaf0')]); c=c*(1-w[...,None])+n*w[...,None]; put_('f_cake_b',c,a[...,3]); s=On('f_cake_b',77); leaf(s,12,8,4,8,lambda x,y:y<-24 or (y<8 and x>-60)); s.save('f_cake_b')
    s_=img('f_knuckle_c'); put_('f_knuckle_b',s_[...,:3],s_[...,3]); s=On('f_knuckle_b',78); leaf(s,20,9,7,14,lambda x,y:-95<y<10 or (y>10 and abs(x)>74)); s.save('f_knuckle_b')
    # 香槟酸菜：金色的，挂着气泡
    tint('f_kraut','f_kraut_b',[(0,'#5a3204'),(.25,'#b07a10'),(.45,'#eab832'),(.62,'#ffdc6a'),(.82,'#fff4b8'),(1,'#ffffff')],lambda c:np.clip((c[...,2]-c[...,1]+.02)/.06,0,1)); s=On('f_kraut_b',79); R=s.r
    for _ in range(30):
        a,d,r=R.uniform(0,6.3),R.uniform(44,76),R.uniform(2.5,6.5); x,y=d*math.cos(a),d*math.sin(a); q=np.hypot(s.X-x,s.Y-y); k=np.clip(1.3-np.abs(q-r)/1,0,1)*.9*(s.a>.5); s.c=s.c*(1-k[...,None])+k[...,None]; k=np.clip(1.4-np.hypot(s.X-x+r*.35,s.Y-y+r*.35)/1.3,0,1)*(s.a>.5); s.c=s.c*(1-k[...,None])+k[...,None]
    leaf(s,9,10,4,7,lambda x,y:math.hypot(x,y)>40); s.save('f_kraut_b')
    tint('f_gurke','f_gurke_b',[(0,'#022018'),(.22,'#055a3c'),(.42,'#0f9a5e'),(.62,'#56d68e'),(.82,'#c8ffd6'),(1,'#ffffff')],lambda c:np.clip((c[...,0]-c[...,1]-.02)/.06,0,1)); s=On('f_gurke_b',80); leaf(s,12,11,4,8,lambda x,y:abs(x-6)>46); s.save('f_gurke_b')
    tint('f_brot','f_brot_b',[(0,'#040203'),(.25,'#120a0c'),(.45,'#2a1a1c'),(.65,'#5a3e3a'),(.85,'#c8a088'),(1,'#fff4e4')],lambda c:np.clip((c.mean(-1)-.55)/.1,0,1)*.7); s=On('f_brot_b',81); leaf(s,16,12,5,10,lambda x,y:abs(x)>50 or y<-42 or y>44); s.save('f_brot_b')
def hat(s,x,y,z,r): # 圣诞帽。(x,y) 是帽檐中间，z 大小，r 歪多少度
    from shapely.affinity import scale,rotate,translate
    f=lambda ge:translate(rotate(scale(ge,z,z,origin=(0,0)),r,origin=(0,0)),x,y); RD=[(0,'#4a0408'),(.28,'#960c14'),(.52,'#dc2020'),(.75,'#f8604e'),(.92,'#ffb09c'),(1,'#ffe6dc')]; WH=[(0,'#a8a0b8'),(.3,'#dcd8e6'),(.55,'#f8f6fa'),(1,'#ffffff')]
    put(s,f(P('M-34 0 C-32 -34 -16 -62 14 -66 C36 -68 52 -52 58 -32 C44 -42 34 -40 34 -26 C34 -16 34 -8 34 0Z')),RD,.9,detail=s.n(5)*.4,gloss=.5,tight=.3)
    put(s,f(Point(59,-26).buffer(11)),WH,.9,gloss=.3,tight=.1,detail=s.n(1.4)*.8,ink='#8a80a0'); put(s,f(LineString([(-34,2),(34,2)]).buffer(10.5)),WH,.9,gloss=.3,tight=.1,detail=s.n(1.4)*.8,shadow=.6,ink='#8a80a0')
#              帽子 x, y, 大小, 歪 ; 往上、往旁边多留多少
HAT=dict(f_pea=(-14,-46,1.05,-10,20,0),f_bacon=(-80,-66,.72,-16,46,0),f_nurn=(34,-32,.62,10,34,14),f_sausage=(68,-62,.86,12,46,34),f_pretzel=(0,-112,1.0,4,64,0),f_schnitzel=(-30,-58,1.1,-10,72,0),f_cake=(-34,-96,.0,0,0,0),f_knuckle=(0,-192,.8,6,56,0),f_kraut=(4,-62,1.15,8,72,0),f_gurke=(52,-42,.95,10,60,0),f_brot=(-6,-72,1.1,-8,68,0))
def xmas(only=''):
    import cv2
    WH=[(0,'#8ea6c8'),(.3,'#c8d8ec'),(.55,'#f2f7fd'),(.8,'#ffffff'),(1,'#ffffff')]; BU=['#e8261c','#ffc62e','#2ea84a','#3a7ee0','#f060a0']
    for i,(n,(x,y,z,r,up,pad)) in enumerate(HAT.items()):
        if only and n!=only: BOX[n+'_x']=(BOX[n][0]-pad,BOX[n][1]-up,BOX[n][2]+2*pad,BOX[n][3]+up); continue
        s=On(n,90+i,up,pad); m0=(s.a>.5); solid=m0.astype(np.float32); X,Y=s.X,s.Y
        # 雪：积在朝上的边上，下沿有波浪
        th=(7+4*np.sin(X*.13+i)+2.5*np.sin(X*.31))*S*(.7 if n=='f_nurn' else 1); H=s.h; yy=np.arange(H)[:,None]*np.ones((1,s.w)); top=np.where(m0,yy,np.inf); 
        run=np.zeros_like(yy); c=np.zeros(s.w)
        for q in range(H): c=np.where(m0[q],c+1,0); run[q]=c
        sn=((run>0)&(run<th)).astype(np.float32); sn=np.maximum(sn,((np.roll(sn,-int(2.2*S),0)>0)&(~m0)).astype(np.float32)); sn=np.clip(G(sn,S*.9)*2.4-.7,0,1)
        if n=='f_pea': sn*=(Y>-60)
        s.lay(sn,s.puff(sn,1),WH,.4,.3,s.n(2)*.25,ink='#7a92b8',iw=.7,shadow=.4,warm='#cfe4ff')
        # 彩灯：沿着下边绕一圈
        k=cv2.erode(m0.astype(np.uint8),np.ones((3,3),np.uint8),iterations=int((8 if n!='f_nurn' else 6)*S)); cs,_=cv2.findContours(k,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
        if cs:
            q=max(cs,key=len)[:,0].astype(float)/S+np.array([s.b[0],s.b[1]]); mid=BOX[n][1]+BOX[n][3]*(.62 if n not in('f_cake','f_knuckle') else .66); q=q[q[:,1]>mid]; q=q[np.argsort(q[:,0])]
            if len(q)>40:
                gx=np.arange(q[:,0].min()+2,q[:,0].max()-2,2.); lo=np.array([q[np.abs(q[:,0]-a)<2.5][:,1].max() if (np.abs(q[:,0]-a)<2.5).any() else np.nan for a in gx]); ok=~np.isnan(lo); L=list(zip(gx[ok],lo[ok]))
                sg=[[L[0]]]; [sg[-1].append(p) if abs(p[1]-q[1])<9 and p[0]-q[0]<7 else sg.append([p]) for q,p in zip(L,L[1:])]; put(s,unary_union([LineString(z).buffer(1.5) for z in sg if len(z)>1]),[(0,'#0a2a10'),(.5,'#1e6a2c'),(1,'#8acc80')],1,shadow=.4,iw=.4); step=(20 if n!='f_nurn' else 14); u=0; last=L[0]; j=0
                for p_ in L[2:]:
                    u+=math.hypot(p_[0]-last[0],p_[1]-last[1]); last=p_
                    if u>step: u=0; c_=BU[j%5]; j+=1; put(s,Point(p_[0],p_[1]+2).buffer(5.6 if n!='f_nurn' else 4),[(0,c_),(.3,c_),(.6,c_),(.85,'#fff0d0'),(1,'#ffffff')],1.1,gloss=1.3,tight=1.6,shadow=.5,iw=.7,ink='#3a1018')
        if z: hat(s,x,y,z,r)
        else: # 蛋糕：樱桃换成小圣诞帽
            hat(s,42,-120,.82,8)
        s.save(n+'_x'); BOX[n+'_x']=s.box
    json.dump({k:v for k,v in BOX.items()},open('boxes.json','w'))
import json
if __name__=='__main__':
    import sys
    if 'b' in sys.argv[1]: best()
    if 'x' in sys.argv[1]: xmas(''.join(sys.argv[2:]))
    N=[k for k in HAT]; o=Image.new('RGB',(1760,1290),'#ead7b6'); it=[]
    for k in('','_b','_x'):
        for i,n in enumerate(N): 
            try: a=Image.open(n+k+'.png').convert('RGBA')
            except Exception: continue
            a.thumbnail((285,205)); j=['','_b','_x'].index(k); o.paste(a,((i%6)*292+4,(j*2+i//6)*214+4),a)
    o.save('/tmp/b.png')
