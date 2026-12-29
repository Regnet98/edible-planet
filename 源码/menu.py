# 剩下的食材、障碍物、小厨师定稿
from heroes import *
from scipy.spatial import cKDTree
import cast as K, re
SRC=open('cast.py').read()
def grab(fn,var): b=SRC[SRC.index(f'def {fn}('):]; return re.search(r"\b"+var+r"='([^']+)'",b)[1]
BREAD=[(0,'#3a1208'),(.28,'#7a3213'),(.52,'#b8601f'),(.75,'#e3963e'),(.9,'#ffc67c'),(1,'#ffeac0')]
def nurn():
    s=Pan(-78,-46,78,50,11); X,Y=s.X,s.Y
    for q in(-1,1): put(s,LineString([(q*56,2 if q<0 else -8),(q*70,-2 if q<0 else -14)]).buffer(5),[(0,'#3a0f0a'),(.5,'#9a4a22'),(1,'#f0ba7a')],1)
    d,_=K.tube('M-42 8 C-20 18 20 14 40 -4',lambda t:20+5*t); ch=np.zeros_like(X)
    for x in(-34,-16,2): u=(X-x)+.42*(Y-6)+s.n(5)*.6; ch=np.maximum(ch,np.clip(1.25-np.abs(u)/3.6,0,1)*np.clip((21-np.abs(Y-9))/9,0,1))
    m=s.mask(d); mul=(1-np.clip(ch,0,1)[...,None]*np.array([.62,.76,.78]))*(1-np.clip(s.n(8)*.14+.02,0,.3)[...,None]*np.array([.6,1.1,1.2]))
    for _ in range(46): # 马郁兰碎
        x,y,a=s.r.uniform(-60,60),s.r.uniform(-24,34),s.r.uniform(0,3.1); u=(X-x)*math.cos(a)+(Y-y)*math.sin(a); v=-(X-x)*math.sin(a)+(Y-y)*math.cos(a); k=np.clip(1.6-np.hypot(u/1.7,v/.7),0,1)[...,None]*.75; mul=mul*(1-k)+np.array([.42,.62,.34])*k
    put(s,d,[(0,'#4a1a0c'),(.28,'#93461c'),(.5,'#cf7c34'),(.7,'#eda654'),(.88,'#ffd08a'),(1,'#fff0c8')],1.1,detail=s.n(3)*.22,mul=mul); s.save('f_nurn'); sil('f_nurn',s)
def pea():
    s=Pan(-68,-100,68,66,12); g_=[(0,'#143a18'),(.28,'#3a7a24'),(.52,'#74b035'),(.75,'#aedb58'),(.9,'#dcf49a'),(1,'#fbffe0')]
    sp,_=K.tube('M6 -50 C4 -74 14 -92 34 -90 C50 -88 50 -70 38 -70 C31 -70 31 -78 36 -79',lambda t:6-2.6*t); put(s,sp,g_,1); put(s,P(grab('pea','d')),g_,.95,detail=s.n(12)*.4); s.save('f_pea'); sil('f_pea',s)
def bacon():
    s=Pan(-142,-92,130,78,13); X,Y=s.X,s.Y; cl=grab('bacon','cl'); rf=lambda t:27-13*max(0,(t-.5)/.5)**1.2; d,q=K.tube(cl,rf); q=np.array(pts(cl,220)); L=len(q)-1
    _,ix=cKDTree(q).query(np.stack([X.ravel(),Y.ravel()],1)); ix=ix.reshape(X.shape); T=np.gradient(q,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-6; R=np.array([rf(i/L) for i in range(L+1)]); o=(-(X-q[ix,0])*T[ix,1]+(Y-q[ix,1])*T[ix,0])/R[ix]; al=G(ix/L,S*1.6); o=G(o,S*.8)
    o=o+s.n(6)*.07; fat=np.maximum(np.clip(1.5-np.abs(o-.46)/.15,0,1),np.clip(1.5-np.abs(o+.42)/.13,0,1)); fat=np.maximum(fat,np.clip(1.3-np.abs(o+.02)/.05,0,1)*.6)
    fc=ramp(.55+.16*s.n(5)+.1*s.n(2),[(0,'#d9923e'),(.5,'#f7cd8a'),(1,'#ffedc8')]); rip=np.sin(al*46)*1.1
    m=s.mask(d); mul=1-np.clip((np.abs(o)-.62)*1.6,0,.55)[...,None]*np.array([.6,.85,.9]); mul=mul*(1-np.clip(s.n(9)*.13,0,.3)[...,None]*np.array([.7,1,1]))
    put(s,d,[(0,'#3d0a08'),(.28,'#7e1c12'),(.5,'#b93a20'),(.72,'#dc6436'),(.9,'#f7a068'),(1,'#ffdcb0')],.75,detail=rip+s.n(3)*.35+fat*.9,col=(fc,np.clip(fat,0,1)*.93),mul=mul); s.save('f_bacon'); sil('f_bacon',s)
def pretzel():
    s=Pan(-152,-130,152,80,14); f=lambda d:[(x,-y) for x,y in pts(d,24)]; lp=f('M-30 -25 C-50 -65 -105 -70 -108 -15 C-110 45 -55 84 0 84 C55 84 110 45 108 -15 C105 -70 50 -65 30 -25'); L=len(lp)-1; r=lambda t:17+21*math.sin(math.pi*t)**1.5
    G_=unary_union([LineString([lp[i],lp[i+1]]).buffer(r(i/L),quad_segs=10) for i in range(L)]).buffer(3).buffer(-3)
    X=s.X; kw=dict(detail=s.n(4)*.3+s.n(14)*.5,mul=1-np.clip(s.n(18)*.13,-.05,.3)[...,None]*np.array([.5,.9,1.1]),gloss=1.05)
    # 中间有洞，用带洞的遮罩
    im=Image.new('L',(s.w*2,s.h*2)); q=ImageDraw.Draw(im); t=lambda c:[((x-s.b[0])*S*2,(y-s.b[1])*S*2) for x,y in c]; q.polygon(t(G_.exterior.coords),fill=255); [q.polygon(t(i.coords),fill=0) for i in G_.interiors]
    m=np.asarray(im.resize((s.w,s.h),Image.LANCZOS),np.float32)/255; s.lay(m,s.puff(m,.95),BREAD,1.05,1.1,kw['detail'],mul=kw['mul'],shadow=0)
    for d in('M-36 34 C-20 10 14 -6 44 -34','M36 34 C20 10 -14 -6 -44 -34'): put(s,LineString(pts(d,20)).buffer(15.5,quad_segs=12),BREAD,.95,**{**kw,'shadow':.75})
    for x,y,a in((-66,-98,20),(-46,-106,60),(-30,-113,-15),(12,-115,10),(32,-110,40),(54,-104,35),(74,-90,10),(92,-74,-20),(-86,-80,30),(-100,-56,50),(-112,-34,15),(-116,8,10),(-104,30,40),(118,-14,30),(112,8,70),(108,26,60),(114,-42,20)):
        c,z=math.cos(a),math.sin(a); w,h=s.r.uniform(4.2,6),s.r.uniform(3.2,4.4); put(s,Polygon([(x+u*c-v*z,y+u*z+v*c) for u,v in((-w,-h),(w,-h),(w,h),(-w,h))]).buffer(.8),[(0,'#b9a89a'),(.4,'#eadfd2'),(.7,'#fffaf2'),(1,'#ffffff')],1.3,ink='#6a3418',iw=.7,shadow=.75)
    s.save('f_pretzel'); sil('f_pretzel',s)
def schnitzel():
    s=Pan(-122,-82,122,80,15); X,Y=s.X,s.Y; b=pts('M-104 -14 C-104 -48 -66 -62 -30 -54 C0 -70 54 -66 78 -44 C108 -36 116 0 98 22 C96 44 82 66 66 62 C52 58 50 44 30 46 C-4 54 -40 44 -62 50 C-92 52 -114 18 -104 -14Z',16); R=s.r; q=Polygon(b); N=70; d=unary_union([q]+[Point(q.exterior.interpolate(i*q.exterior.length/N)).buffer(R.uniform(2,5.4)) for i in range(N)]).buffer(-.6).buffer(.6)
    c1,c2,c3=s.n(1.5),s.n(3),s.n(9); fl=np.clip(c1-.5,0,1.6); wav=s.n(20)
    put(s,d,[(0,'#5a2408'),(.25,'#a85714'),(.48,'#dc8f28'),(.68,'#f7b845'),(.86,'#ffd980'),(1,'#fff4c8')],.62,detail=c1*.55+c2*.75+fl*1.1+wav*1.7,mul=(1-np.clip(-c2*.12+c3*.07,-.08,.32)[...,None]*np.array([.55,.95,1.1]))*(1+fl[...,None]*np.array([.06,.09,.12])),gloss=.6,tight=.55); s.save('f_schnitzel'); sil('f_schnitzel',s)
    s=Pan(-38,-38,38,38,16); X,Y=s.X,s.Y; rr=np.hypot(X,Y); an=np.arctan2(Y,X); sg=np.abs(((an/(2*math.pi)*8)%1)-.5)*2; flesh=np.clip((25-rr)/1.5,0,1)*np.clip((sg*rr*.42-1.3)/1.2,0,1)*np.clip((rr-3)/2,0,1)
    fc=ramp(.55+.2*s.n(2)+.1*np.sin(an*40),[(0,'#eab01c'),(.5,'#ffd83c'),(1,'#fff29a')]); put(s,Point(0,0).buffer(33,quad_segs=30),[(0,'#a87a10'),(.3,'#e6bc3a'),(.6,'#fbeeb8'),(1,'#fffef0')],.45,col=(fc,flesh),detail=flesh*1.2,ink='#8a5a08'); s.save('f_lemon')
def cake():
    s=Pan(-110,-184,116,84,17); X,Y=s.X,s.Y; CH=[(0,'#1c0806'),(.28,'#46201a'),(.52,'#6f3727'),(.75,'#97573a'),(1,'#d59a6c')]; CR=[(0,'#b08474'),(.3,'#dcb9a4'),(.55,'#f6e4d2'),(.8,'#fffaf2'),(1,'#ffffff')]
    def layers(sl,y0): 
        t=Y+sl*X-y0+s.n(9)*.8; cr=np.clip(1.2-np.abs(t-24)/17+.0,0,1); cr=np.clip((18-np.abs(t-24))/1.6,0,1); ch=np.clip((4.6-np.abs(t-46.5))/1.4,0,1); c=np.tile(hexc('#fbe9d6'),(s.h,s.w,1))*(1-ch[...,None])+hexc('#b3162f')*ch[...,None]; return c,np.maximum(cr,ch)
    crumb=s.n(1.6)*.5+s.n(4)*.5-np.clip(s.n(2.4)-1.3,0,1)*2.5
    c,a=layers(-.5,-14-48+20); put(s,P(grab('cake',"back")if False else 'M62 -34 L92 -52 L92 36 Q92 42 86 46 L62 64Z'),CH,.5,detail=crumb*.8,col=(c*.8,a),shadow=0,gloss=.2,tight=0)
    c,a=layers(.12,-2); put(s,P('M-88 -8 C-40 -14 20 -26 64 -34 L64 58 Q64 66 56 67 L-74 72 Q-86 72 -87 62Z'),CH,.5,detail=crumb*(1-a)+a*1.2,col=(c,a),gloss=.35,tight=.2)
    put(s,P(re.search(r"ic='([^']+)'",SRC)[1]),CR,.9,gloss=.6,tight=.5,shadow=.8,detail=s.n(12)*.4); sw=(Y+.28*X+2*np.sin(X/14))/13; gr=np.abs(sw-np.round(sw))
    put(s,P(re.search(r"hair='([^']+)'",SRC)[1]),CR,.95,gloss=.6,tight=.5,shadow=.45,detail=np.clip(gr*2.4,0,1)*3.6)
    for _ in range(26): # 巧克力屑
        x,y,an=s.r.uniform(-84,88),s.r.uniform(-50,-22),s.r.uniform(0,3.1); u=(X-x)*math.cos(an)+(Y-y)*math.sin(an); v=-(X-x)*math.sin(an)+(Y-y)*math.cos(an); k=np.clip(1.5-np.hypot(u/5,v/1.5),0,1)[...,None]*(s.a>.9)[...,None]*((Y+.22*X)<-28)[...,None]; s.c=s.c*(1-k)+(hexc('#5a2a1c')*(1.1-.35*np.clip(v,-1,1))[...,None])*k
    put(s,LineString(pts('M44 -150 C48 -166 60 -174 74 -171',14)).buffer(2.4),[(0,'#2a140a'),(.6,'#7a4a24'),(1,'#c98f56')],1); put(s,Point(42,-134).buffer(19,quad_segs=24),[(0,'#3a020c'),(.28,'#7e0a20'),(.52,'#bf1c34'),(.75,'#ec5560'),(1,'#ffc4c0')],1.1,shadow=.6); s.save('f_cake'); sil('f_cake',s)
STONE=[(0,'#2c3038'),(.28,'#66707e'),(.52,'#a3adb8'),(.75,'#dce1e3'),(1,'#ffffff')]
def stein():
    s=Pan(-112,-66,112,70,18); X,Y=s.X,s.Y
    put(s,LineString(pts('M-44 -34 C-46 -66 22 -66 18 -34',20)).buffer(8),STONE,1); put(s,P('M36 -36 L62 -60 Q68 -65 73 -59 Q76 -54 71 -49 L52 -28Z'),[(0,'#3a3a40'),(.5,'#92949a'),(1,'#f4f4f2')],1)
    # 啤酒沫流出来
    foam=unary_union([Point(x,y).buffer(q) for x,y,q in((56,0,26),(74,14,20),(92,26,13),(66,30,18),(84,40,12),(60,-18,16),(78,-4,14),(100,40,7))]); put(s,LineString([(48,30),(92,48)]).buffer(11),[(0,'#a05a08'),(.4,'#e09a1c'),(.7,'#ffc84a'),(1,'#fff2b0')],.9,shadow=.3); put(s,foam,[(0,'#b9925c'),(.3,'#e8cfa2'),(.6,'#fff4dc'),(1,'#ffffff')],.9,gloss=.4,tight=.3,detail=np.clip(s.n(3),-1,1.5)*.6,shadow=.4)
    b=P('M-66 -36 Q-76 -36 -76 -26 L-76 26 Q-76 36 -66 36 L46 33 Q54 33 54 24 L54 -24 Q54 -33 46 -33Z'); t=X; bl=np.zeros_like(X)
    for x in(-62,-54,38): bl=np.maximum(bl,np.clip(2.1-np.abs(t-x),0,1))
    for cx in(-30,-8,14):
        for i in range(6): a=i*math.pi/3; bl=np.maximum(bl,np.clip(1.4-np.hypot((X-cx-8*math.cos(a))/5,(Y-1-8*math.sin(a))/5),0,1))
        bl=np.maximum(bl,np.clip(3.4-np.hypot(X-cx,Y-1),0,1)); 
    for sy in(-22,24): bl=np.maximum(bl,np.clip(2-np.abs(Y-sy-3*np.sin(X/6)),0,1)*((X>-50)&(X<34)))
    put(s,b,STONE,.95,col=(np.tile(hexc('#2f4f9c'),(s.h,s.w,1)),bl*.9),detail=s.n(3)*.18,mul=1-np.clip(s.n(1.2)*.03,-.04,.1)[...,None]); put(s,P('M46 -36 Q56 -36 56 -26 L56 26 Q56 36 46 36 Q40 36 40 26 L40 -26 Q40 -36 46 -36Z'),STONE,.9,shadow=.3); s.save('o_stein')
def spud():
    s=Pan(-84,-60,84,60,19); X,Y=s.X,s.Y; ey=np.zeros_like(X)
    for x,y in((-36,-14),(22,-22),(-8,20),(44,8),(-54,14),(8,-2)): ey=np.maximum(ey,np.exp(-(((X-x)/6)**2+((Y-y)/3.2)**2)))
    put(s,P('M-70 4 C-74 -30 -40 -46 -8 -40 C26 -50 72 -30 70 6 C68 40 30 46 2 42 C-34 50 -66 36 -70 4Z'),[(0,'#3a2412'),(.28,'#7a5228'),(.52,'#b08244'),(.75,'#d8b06e'),(1,'#f7e2b0')],.8,gloss=.25,tight=.05,detail=s.n(3)*.4+s.n(9)*1.2-ey*5,mul=(1-ey[...,None]*.5)*(1-np.clip(s.n(2.5)*.05+s.n(14)*.05,-.05,.16)[...,None]*np.array([.7,1,1.2]))); s.save('o_spud')
def pot2():
    s=Pan(-96,-56,96,60,20); ir=[(0,'#0e0f12'),(.28,'#26282e'),(.52,'#474a52'),(.75,'#80848c'),(1,'#d2d4d4')]
    for q in(-1,1): put(s,LineString([(q*58,-14),(q*80,-16),(q*82,4),(q*60,6)]).buffer(6.5),ir,1)
    put(s,P('M-62 -24 L62 -24 C64 14 52 50 26 52 L-26 52 C-52 50 -64 14 -62 -24Z'),ir,.85,gloss=.8,tight=.5,detail=s.n(1.6)*.22); put(s,band(-26,60,7),ir,1); put(s,P('M-52 -32 C-44 -50 44 -50 52 -32Z'),ir,.8); put(s,Point(0,-48).buffer(7),BRASS,1.1); s.save('o_pot')
def chef2(): # 帽子加一圈红边，帽尖换成钢的，在土豆泥里更好找
    s=new(2); src=open('heroes.py').read(); a=src.index("def chef():"); b=src.index("def spoon():"); body=src[a:b].replace("s=new(2)","").replace("s.save('h2')","")
    ns=dict(globals()); ns['s']=s; exec("def go(s):\n"+body.split('\n',1)[1],ns); ns['go'](s)
    put(s,band(-28,37,8.5),RED,.9,gloss=.6,tight=.5,shadow=.4); spiral(s,P('M-13 -88 C-7 -98 -4 -108 -2 -120 Q0 -124 2 -120 C4 -108 7 -98 13 -88 Q0 -82 -13 -88Z'),STEEL,11,.5,shadow=.3); s.save('chef')
def paper():
    s=Pan(-80,-62,80,62,21); put(s,P('M-62 -34 L-50 -44 L-38 -34 L-25 -44 L-12 -34 L0 -44 L12 -34 L25 -44 L38 -34 L50 -44 L62 -34 L56 50 L-56 50Z',2),[(0,'#5a3414'),(.28,'#99652e'),(.52,'#cf9a56'),(.75,'#ecc384'),(1,'#fff0cc')],.55,gloss=.2,tight=.05,detail=s.n(7)*1.1+np.abs(s.n(10))*1.4); s.save('bag')
if __name__=='__main__':
    for f in(nurn,pea,bacon,pretzel,schnitzel,cake,stein,spud,pot2,chef2,paper): f()
    # 图林根香肠和猪肘用之前那版的原图
    for n in('sausage','knuckle'):
        q=Pan(0,0,1,1,1); a=np.asarray(Image.open(n+'_v6.webp').convert('RGBA'),np.float32)/255; q.a=a[...,3]; sil('f_'+n,q); Image.open(n+'_v6.webp').save('f_'+n+'.png')
    L=['f_nurn','f_pea','f_bacon','f_pretzel','f_schnitzel','f_lemon','f_cake','o_stein','o_spud','o_pot','chef','bag']; o=Image.new('RGB',(1840,1000),'#f3dcb4')
    for i,n in enumerate(L): a=Image.open(n+'.png'); k=min(440/a.width,320/a.height); a=a.resize((int(a.width*k),int(a.height*k))); o.paste(a,(i%4*460+10,i//4*330+8),a)
    o.save('/tmp/m.png')
