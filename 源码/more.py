# 肉丸、芝士、面包：新食材和它们的换色版、传说版
from best import *
import best as BB
CHZ=[(0,'#8a4a04'),(.25,'#cf8a10'),(.48,'#f4bc2c'),(.7,'#ffdc66'),(.88,'#fff0a8'),(1,'#fffdf0')]
MILK=[(0,'#8a8078'),(.28,'#cfc6b8'),(.5,'#f0eadc'),(.72,'#fffcf2'),(1,'#ffffff')]
BRD=[(0,'#4a1e08'),(.25,'#8e4712'),(.46,'#cf7f24'),(.66,'#f0ad48'),(.84,'#ffd68c'),(1,'#fff4d4')]
def done(s,n): s.save(n); sil(n,s); jelly(n)
def ball():
    s=Pan(-84,-80,84,80,101); X,Y=s.X,s.Y; R=s.r; b=unary_union([Point(0,0).buffer(64,quad_segs=30)]+[Point(60*math.cos(a),60*math.sin(a)).buffer(R.uniform(6,11)) for a in np.linspace(0,6.28,20)]).buffer(-3).buffer(3)
    pit=np.clip(s.n(2.2)-1.1,0,1.4); put(s,b,[(0,'#2e0e06'),(.26,'#6a2a12'),(.48,'#a04e22'),(.68,'#cf7e3e'),(.86,'#f2b474'),(1,'#ffe6c0')],1,detail=s.n(3.4)*1.1+s.n(1.3)*.4-pit*2,mul=(1-np.clip(s.n(6)*.16,0,.35)[...,None]*np.array([.6,.9,1])),gloss=.8,tight=.7)
    for _ in range(26): x,y,a=R.uniform(-52,52),R.uniform(-52,52),R.uniform(0,3.1); u=(X-x)*math.cos(a)+(Y-y)*math.sin(a); v=-(X-x)*math.sin(a)+(Y-y)*math.cos(a); k=np.clip(1.6-np.hypot(u/2.6,v/1.1),0,1)[...,None]*(s.a>.9)[...,None]*.85; s.c=s.c*(1-k)+np.array([.36,.56,.24])*k
    done(s,'f_ball')
def holes(s,ge,L): # 芝士的洞
    for x,y,a,b in L:
        q=np.hypot((s.X-x)/a,(s.Y-y)/b); m=np.clip((1-q)*min(a,b)*1.5,0,1)*(s.a>.95); d=np.clip(((s.X-x)/a+(s.Y-y)/b)*.5+.5,0,1); c=ramp(.12+.55*d,[(0,'#8e5206'),(.5,'#d8961a'),(1,'#ffe07a')]); s.c=s.c*(1-m[...,None])+c*m[...,None]; r=np.clip(1.2-np.abs(q-1.06)*min(a,b)/1.6,0,1)*np.clip((s.X-x)/a+(s.Y-y)/b,0,1)*(s.a>.95)*.7; s.c=s.c*(1-r[...,None])+np.array([1,.97,.75])*r[...,None]
def emm(n='f_emm',seed=102):
    s=Pan(-118,-84,118,84,seed)
    put(s,P('M-100 -2 L60 -70 Q74 -74 86 -64 L104 -38 L-92 8Z'),CHZ,.6,mul=np.full((s.h,s.w,1),1.06),detail=s.n(12)*.4,gloss=.7,tight=.5)
    put(s,P('M-102 0 Q-104 -4 -98 -5 L96 -40 Q104 -42 105 -34 L106 50 Q106 60 97 62 L-88 72 Q-98 72 -99 63Z'),CHZ,.62,detail=s.n(14)*.5+s.n(2)*.08,gloss=.8,tight=.6); put(s,P('M96 -41 L104 -38 Q106 -36 106 -30 L107 52 Q106 60 98 62Z'),[(0,'#7a3a08'),(.5,'#c67a1a'),(1,'#ffe0a0')],.8,shadow=.2)
    holes(s,None,[(-68,46,13,10),(70,42,17,13),(78,-14,9,7),(-76,12,8,6),(8,54,9,6),(34,-26,8,4.5),(-14,-50+30,6,4),(56,-52,9,4.4),(18,-38,6,3)]); s.save(n); return s
def brie():
    s=Pan(-112,-76,112,76,103); X,Y=s.X,s.Y; put(s,P('M-98 6 L46 -62 Q60 -66 70 -58 L100 -24 L-90 14Z'),MILK,.7,detail=s.n(1.6)*.3+s.n(8)*.6,gloss=.3,tight=.1)
    f=np.clip(1-np.abs(Y-X*-.19-4)/40,0,1); put(s,P('M-100 8 Q-101 4 -95 3 L94 -27 Q102 -28 102 -20 L102 38 Q102 48 93 49 L-86 58 Q-96 58 -97 49Z'),MILK,.55,detail=s.n(1.6)*.25,gloss=.3,tight=.1); q=P('M-91 13 L93 -17 L93 38 L-88 48Z').buffer(2).buffer(-1); put(s,q,[(0,'#b88a3a'),(.3,'#e6c878'),(.55,'#fbe9ae'),(.8,'#fff8da'),(1,'#ffffff')],.6,gloss=1,tight=.9,shadow=.2,detail=s.n(9)*.8)
    d=unary_union([P('M-60 44 C-58 60 -62 66 -54 68 C-44 68 -46 58 -44 44Z'),P('M-20 42 C-18 54 -20 58 -12 59 C-4 59 -6 50 -4 40Z')]); put(s,d,[(0,'#c89a4a'),(.5,'#fbe9ae'),(1,'#ffffff')],.9,gloss=1.1,tight=1); done(s,'f_brie')
def mozz():
    s=Pan(-86,-82,86,84,104); put(s,P('M-66 8 C-72 -36 -40 -58 -14 -58 C-12 -66 12 -68 14 -58 C44 -58 72 -34 68 10 C64 52 32 68 0 68 C-34 68 -62 50 -66 8Z'),MILK,1,detail=s.n(14)*1.2,gloss=1.1,tight=1.2)
    for x,y,r in((-54,40,4),(50,46,5),(-36,58,3.4),(60,-6,3)): put(s,Point(x,y).buffer(r),[(0,'#7a98a8'),(.5,'#dff2f8'),(1,'#ffffff')],1.1,gloss=1.3,tight=1.5,shadow=.4,iw=.5,ink='#7a98a8')
    for a,x,y in((-.5,24,-58),(.5,38,-50)): L=Polygon([(x+22*math.cos(a)*u-9*math.sin(a)*v,y+22*math.sin(a)*u+9*math.cos(a)*v) for u,v in((-1,0),(-.4,.8),(.4,.8),(1,0),(.4,-.8),(-.4,-.8))]).buffer(3); put(s,L,[(0,'#0e3a10'),(.4,'#2f7a28'),(.7,'#6ab84a'),(1,'#d0f0a0')],.8,gloss=.9,shadow=.6); 
    done(s,'f_mozz')
def crois(n='f_crois'):
    s=Pan(-140,-90,140,92,105); X,Y=s.X,s.Y; cl='M-116 46 C-92 -34 -42 -52 0 -52 C42 -52 92 -34 116 46'; q=np.array(pts(cl,120)); L=len(q)-1; seg=[(0,.17,15,24),(.83,1,24,15),(.13,.33,26,37),(.67,.87,37,26),(.29,.46,38,46),(.54,.71,46,38),(.40,.60,50,50)]
    for a,b,r0,r1 in seg:
        p=q[int(a*L):int(b*L)+1]; ge=unary_union([Point(x,y+18).buffer(r0+(r1-r0)*i/len(p)) for i,(x,y) in enumerate(p) if i%4==0]); c=p[len(p)//2]; an=np.arctan2(Y-c[1]-70,X-c[0]*.55); st=np.sin(an*26+s.n(9)*.5)
        put(s,ge,BRD,.95,detail=st*.9+s.n(2)*.25,mul=(1+st*.07)[...,None]*np.ones(3),gloss=.9,tight=.8,shadow=.75)
    s.save(n); return s
def bag(n='f_bagu'):
    s=Pan(-142,-56,142,60,106); X,Y=s.X,s.Y; d,_=K.tube('M-108 26 C-40 14 40 -4 110 -22',lambda t:25+11*math.sin(math.pi*t)**.5); put(s,d,BRD,1,detail=s.n(3)*.3+s.n(10)*.5,mul=1-np.clip(s.n(14)*.12,-.05,.25)[...,None]*np.array([.5,.9,1.1]))
    for x in(-78,-36,6,48,86):
        y=22-(x+108)*.215-7; c=P(f'M{x-20} {y+18} C{x-10} {y+2} {x+6} {y-14} {x+22} {y-20} C{x+18} {y-6} {x+2} {y+10} {x-20} {y+18}Z'); put(s,c,[(0,'#b87a34'),(.4,'#f0cf94'),(.7,'#fff0cc'),(1,'#ffffff')],.6,gloss=.2,tight=.1,detail=s.n(1.6)*.4,ink='#8a4a14')
    fl=np.clip(s.n(7)*.5-.1,0,1)*np.clip(s.n(1)*.5+.6,0,1)*(s.a>.9)*np.clip((-Y+20)/40,0,1)*.6; s.c=s.c*(1-fl[...,None])+np.array([1,.98,.93])*fl[...,None]; s.save(n); return s
def ringm(s,ge): # 带洞的遮罩
    im=Image.new('L',(s.w*2,s.h*2)); q=ImageDraw.Draw(im); t=lambda c:[((x-s.b[0])*S*2,(y-s.b[1])*S*2) for x,y in c]; q.polygon(t(ge.exterior.coords),fill=255); [q.polygon(t(i.coords),fill=0) for i in ge.interiors]; return np.asarray(im.resize((s.w,s.h),Image.LANCZOS),np.float32)/255
def bagel(n='f_bagel',seeds=0):
    s=Pan(-90,-84,90,84,107); g_=Point(0,0).buffer(74,quad_segs=40).difference(Point(0,-30).buffer(17,quad_segs=20)); m=ringm(s,g_); s.lay(m,s.puff(m,.85),BRD,1.1,1.2,s.n(4)*.25+s.n(14)*.5,mul=1-np.clip(s.n(16)*.12,-.05,.28)[...,None]*np.array([.5,.9,1.1]),shadow=0)
    if seeds:
        R=np.random.default_rng(5); k=0
        while k<120:
            a,d=R.uniform(0,6.3),R.uniform(20,70); x,y=d*math.cos(a),d*math.sin(a)
            if math.hypot(x,y+30)<25 or (abs(x)<44 and -2<y<48): k+=1; continue
            c=[['#fff6e0','#c8b89a'],['#2a2422','#6a5e58'],['#fff0c8','#d0a860'],['#8a3a14','#d88a4a']][R.integers(4)]; t=R.uniform(0,3.1); z,q=math.cos(t),math.sin(t); put(s,Polygon([(x+u*z-v*q,y+u*q+v*z) for u,v in((-4,0),(0,-2),(4,0),(0,2))]).buffer(.8),[(0,c[1]),(.6,c[0]),(1,'#ffffff')],1,shadow=.5,iw=.4); k+=1
    s.save(n); return s
def roll(n='f_roll',spice='#6a2c0c'):
    s=Pan(-90,-82,90,84,108); X,Y=s.X,s.Y; put(s,Point(0,4).buffer(74,quad_segs=36),BRD,.9,detail=s.n(4)*.3,shadow=0); r=np.hypot(X,(Y-4)); an=np.arctan2(Y-4,X); t=(r-an/6.283*18.5+s.n(10)*1.2)/18.5; g_=np.abs(t-np.round(t)); k=np.clip(1-g_/.13,0,1)*(r<70)*(r>5); 
    h=np.sqrt(np.clip(g_*2,0,1)); m=s.mask(Point(0,4).buffer(70,quad_segs=36)); s.lay(m,h*7+np.clip(74-r,0,20)*.5,BRD,1,.9,s.n(3)*.3,col=(np.tile(hexc(spice),(s.h,s.w,1)),k*.92),shadow=0,ink='#8a4714',iw=.6)
    R=s.r
    for _ in range(38): # 珍珠糖
        a,d=R.uniform(0,6.3),66*math.sqrt(R.uniform(0,1)); x,y=d*math.cos(a),4+d*math.sin(a)
        if abs(x)<42 and -18<y<44: continue
        w=R.uniform(2.6,4.6); put(s,Point(x,y).buffer(w,quad_segs=2),[(0,'#b0a898'),(.4,'#f0ebe2'),(1,'#ffffff')],1.1,shadow=.6,iw=.5,ink='#8a5a34')
    s.save(n); return s
NB=dict(f_ball=(-84,-80,168,160),f_emm=(-118,-84,236,168),f_brie=(-112,-76,224,152),f_mozz=(-86,-82,172,166),f_crois=(-140,-90,280,182),f_bagu=(-142,-56,284,116),f_bagel=(-90,-84,180,168),f_roll=(-90,-82,180,166))
BOX.update(NB); BOX.update({k+'_b':v for k,v in NB.items()}); BOX.update({k+'_c':v for k,v in NB.items()}); BOX['f_gurke_c']=BOX['f_gurke']
HATS=dict(f_ball=(2,-56,1.05,6,68,0),f_emm=(66,-62,.95,8,62,16),f_brie=(48,-56,.9,8,60,0),f_mozz=(-4,-60,1.05,-6,70,0),f_crois=(4,-60,1.0,6,64,0),f_bagu=(66,-34,.85,-4,62,0),f_bagel=(6,-68,1.0,8,68,0),f_roll=(2,-64,1.05,-6,70,0))
def base():
    ball(); s=emm(); sil('f_emm',s); jelly('f_emm'); brie(); mozz(); [done(s,n) for s,n in((crois(),'f_crois'),(bag(),'f_bagu'),(bagel(),'f_bagel'),(roll(),'f_roll'))]
def colour():
    gr=lambda c:np.clip((c[...,1]-c[...,0]+.02)/.08,0,1); dark=lambda c:np.clip((c[...,2]-c[...,1]+.02)/.06,0,1)
    tint('f_ball','f_ball_c',[(0,'#3a0402'),(.25,'#9a1608'),(.45,'#d83a14'),(.64,'#f56a34'),(.84,'#ffb08a'),(1,'#fff0e4')],gr); s=On('f_ball_c',120); leafs=[(-40,-34,.4),(34,-46,-.6)]
    for x,y,a in leafs: put(s,Polygon([(x+15*math.cos(a)*u-7*math.sin(a)*v,y+15*math.sin(a)*u+7*math.cos(a)*v) for u,v in((-1,0),(-.3,.9),(.5,.7),(1,0),(.5,-.7),(-.3,-.9))]).buffer(2),[(0,'#0e3a10'),(.4,'#2f7a28'),(.7,'#6ab84a'),(1,'#d0f0a0')],.8,gloss=.9,shadow=.6)
    s.save('f_ball_c'); tint('f_emm','f_emm_c',[(0,'#6a1c02'),(.25,'#b84a08'),(.46,'#f0801a'),(.66,'#ffa844'),(.86,'#ffd8a0'),(1,'#fff6e8')])
    s=On('f_brie',121); k=np.clip(1-np.abs(s.n(5)+.5*s.n(2))/.24,0,1)*np.clip(s.n(9)*.8+.5,0,1); k=G(k,1.5)*(s.a>.9)*np.clip(edt(s.a>.5)/S/8,0,1); s.c=s.c*(1-k[...,None]*.8)+np.array([.26,.40,.52])*k[...,None]*.8; s.save('f_brie_c')
    tint('f_mozz','f_mozz_c',[(0,'#4a2408'),(.25,'#9a5a1e'),(.45,'#d8983e'),(.64,'#f6cc80'),(.84,'#fff0cc'),(1,'#ffffff')],gr); a=img('f_mozz'); c=a[...,:3]; k=(1-gr(c))[...,None]; H=a.shape[0]; y=np.linspace(0,1,H)[:,None,None]; put_('f_mozz_c',c*(1-k)+c*np.array([.93,.66,.34])*(1.06-.26*y)*k,a[...,3])
    tint('f_crois','f_crois_c',[(0,'#1a0805'),(.25,'#40180e'),(.45,'#6a3020'),(.62,'#9a5638'),(.82,'#dba27c'),(1,'#ffecd8')])
    s=On('f_bagu',122); R=s.r; k=0
    while k<150:
        x,y=R.uniform(-112,112),R.uniform(-46,46); i,j=int((y+56)*S),int((x+142)*S); k+=1
        if s.a[i-12:i+12,j-12:j+12].min()<.95 or (18<x<80 and -26<y<26): continue
        t=R.uniform(0,3.1); z,q=math.cos(t),math.sin(t); put(s,Polygon([(x+u*z-v*q,y+u*q+v*z) for u,v in((-4,0),(0,-2),(4,0),(0,2))]).buffer(.7),[(0,'#a88a5a'),(.5,'#fff0cc'),(1,'#ffffff')],1,shadow=.5,iw=.4)
    s.save('f_bagu_c'); bagel('f_bagel_c',1); tint('f_roll','f_roll_c',[(0,'#0e2a08'),(.25,'#3a6a18'),(.45,'#7aa83a'),(.64,'#b4d670'),(.84,'#e8f8bc'),(1,'#ffffff')],lambda c:np.clip((.20-sat(c))/.08,0,1)*np.clip((c.mean(-1)-.7)/.1,0,1))
    tint('f_kraut','f_kraut_c',[(0,'#2a0426'),(.25,'#6a1858'),(.45,'#a83a88'),(.64,'#dc78b8'),(.84,'#ffc8e8'),(1,'#ffffff')],dark); red=lambda c:np.clip((c[...,0]-c[...,1]-.02)/.06,0,1); tint('f_gurke','f_gurke_c',[(0,'#3a0c02'),(.22,'#8e2a08'),(.42,'#d85a14'),(.62,'#f79238'),(.82,'#ffd89a'),(1,'#fffaf0')],red); s=On('f_gurke_c',123); R=s.r
    for _ in range(60):
        x,y=R.uniform(-112,112),R.uniform(-44,50); i,j=int((y+70)*S),int((x+140)*S)
        if s.a[i-10:i+10,j-10:j+10].min()<.95 or (8<x<76 and -14<y<44): continue
        put(s,Point(x,y).buffer(R.uniform(1.4,2.6),quad_segs=3),[(0,'#6a0804'),(.5,'#d8200c'),(1,'#ff9a7a')],1,shadow=.4,iw=.3)
    s.save('f_gurke_c'); s=On('f_brot',124)
    for x,y,a in((-62,-52,.3),(62,-54,-.4),(-64,8,.9),(66,20,2),(-50,60,-.2),(40,60,.5),(70,-20,1.2)):
        for q in(-1,1): z,w=math.cos(a),math.sin(a); put(s,Polygon([(x+u*z-(v+q*5)*w,y+u*w+(v+q*5)*z) for u,v in((-10,0),(-6,-4),(0,-2),(6,-5),(10,0),(6,4),(0,2),(-6,4))]).buffer(1.6),[(0,'#5a3010'),(.4,'#b07838'),(.7,'#e8b878'),(1,'#fff0d0')],1,shadow=.6)
    s.save('f_brot_c'); bone=lambda c:np.clip((.34-sat(c))/.1,0,1)*np.clip((c.mean(-1)-.5)/.1,0,1); tint('f_knuckle','f_knuckle_c',[(0,'#1e0404'),(.22,'#5c0e0a'),(.42,'#a02412'),(.6,'#d44a20'),(.8,'#ff9a5a'),(1,'#ffe8c8')],bone)
def legend():
    gr=lambda c:np.clip((c[...,1]-c[...,0]+.02)/.08,0,1)
    # 驼鹿肉丸：长着一对鹿角
    s0=img('f_ball'); up=0; tint('f_ball','f_ball_b',[(0,'#1e0a06'),(.25,'#4e2214'),(.46,'#844426'),(.66,'#bc7a48'),(.86,'#f0c08a'),(1,'#fff0d8')],gr); BOX['f_ball_b']=NB['f_ball']; a=On('f_ball_b',130,30,24); s=Pan(*[a.b[0],a.b[1],a.b[2],a.b[3]],131)
    for q in(-1,1):
        AN=[(0,'#4a2a10'),(.3,'#9a6a34'),(.55,'#d6a868'),(.8,'#f8dca8'),(1,'#fffbe8')]; put(s,unary_union([LineString(pts(f'M{q*30} -44 C{q*46} -66 {q*60} -62 {q*74} -72',14)).buffer(6.5),P(f'M{q*52} -66 C{q*60} -82 {q*56} -92 {q*62} -104 L{q*70} -88 L{q*78} -106 L{q*84} -86 L{q*98} -96 L{q*95} -74 L{q*104} -68 C{q*96} -50 {q*70} -48 {q*52} -66Z').buffer(2)]).buffer(1),AN,1,detail=s.n(3)*.3,shadow=0)
    al=a.a[...,None]; s.c=s.c*(1-al)+a.c*al; s.a=np.maximum(s.a,a.a); leaf(s,8,21,4,8,lambda x,y:math.hypot(x,y)<60 and (abs(x)>36 or y<-32)); s.save('f_ball_b'); BOX['f_ball_b']=a.box
    tint('f_emm','f_emm_b',[(0,'#4a2404'),(.25,'#a8660e'),(.46,'#e2a62a'),(.66,'#ffd668'),(.86,'#fff4b8'),(1,'#ffffff')]); s=On('f_emm_b',132); cr=np.clip(s.n(4)*.8-.9,0,1)*(s.a>.95); s.c=s.c*(1-cr[...,None]*.6)+np.array([1,1,.92])*cr[...,None]*.6; leaf(s,16,22,5,10,lambda x,y:abs(x+2)>46 or y>44); s.save('f_emm_b')
    s=On('f_brie',133); q=P('M-91 13 L93 -17 L93 38 L-88 48Z'); m=s.mask(LineString([(-92,30),(94,9)]).buffer(6)); s.lay(m,s.puff(m,.6),[(0,'#040203'),(.4,'#1e1416'),(.7,'#4c3c3c'),(1,'#b8a8a0')],.5,.3,s.n(1.4)*.8,ink='#050203',iw=.6,shadow=.3)
    for x,y in((-46,-8),(66,-44),(20,-42),(84,-34),(-70,6)): put(s,Point(x,y).buffer(7.5),[(0,'#050304'),(.4,'#1c1416'),(.7,'#4a3c3c'),(1,'#b8a8a0')],.6,shadow=.6,col=(np.tile(hexc('#d8c4a4'),(s.h,s.w,1)),np.clip(1-np.abs(s.n(1.1))/.22,0,1)*.55*np.clip(6-np.hypot(s.X-x,s.Y-y),0,1)))
    leaf(s,9,23,4,8,lambda x,y:abs(x)>50); s.save('f_brie_b')
    # 布拉塔：上面扎个揪，奶油流出来
    s=Pan(-86,-82,86,84,134); put(s,P('M-12 -46 C-26 -64 -30 -78 -16 -76 C-10 -82 8 -82 14 -76 C30 -78 26 -62 12 -46Z'),MILK,1,detail=np.sin(s.X*.7)*1.2,gloss=.9); put(s,P('M-66 14 C-72 -30 -36 -48 -8 -52 L8 -52 C40 -48 72 -28 68 14 C64 54 32 68 0 68 C-34 68 -62 54 -66 14Z'),MILK,1,detail=s.n(14)*1.1+np.clip(1-np.hypot(s.X,s.Y+52)/46,0,1)*np.sin(np.arctan2(s.Y+52,s.X)*16)*1.4,gloss=1.2,tight=1.3); put(s,LineString([(-13,-50),(13,-50)]).buffer(4),[(0,'#1e5a1c'),(.5,'#4f9a34'),(1,'#c8f0a0')],1)
    put(s,P('M-58 30 C-52 20 -40 26 -38 36 C-34 54 -40 60 -44 72 C-50 80 -60 74 -58 64 C-58 52 -66 42 -58 30Z'),[(0,'#c8b88a'),(.5,'#fff6da'),(1,'#ffffff')],1.1,gloss=1.4,tight=1.5); leaf(s,11,24,5,9,lambda x,y:abs(x)>42 or y<-26); s.save('f_mozz_b')
    tint('f_crois','f_crois_b',[(0,'#6a2c02'),(.22,'#b8640a'),(.42,'#f0a01e'),(.6,'#ffcc50'),(.8,'#fff0a4'),(1,'#fffef0')]); s=On('f_crois_b',135); leaf(s,16,25,5,11,lambda x,y:abs(x)>44); b=P('M-52 -46 L-28 -58 L-8 -48 L-10 -30 L-32 -20 L-50 -30Z').buffer(2); put(s,b,[(0,'#d89a10'),(.4,'#ffd84e'),(.7,'#fff090'),(1,'#ffffff')],.7,gloss=1.2,tight=1.2,shadow=.7); s.save('f_crois_b')
    tint('f_bagu','f_bagu_b',[(0,'#5a2402'),(.24,'#a85a0a'),(.44,'#e89420'),(.62,'#ffc04a'),(.82,'#ffeaa4'),(1,'#fffef4')]); s=On('f_bagu_b',136)
    for i,c in enumerate(('#2448a8','#ffffff','#d8241c')): x=-66+i*9; y=22-(x+108)*.215; m=s.mask(LineString([(x-3,y-40),(x+4,y+40)]).buffer(4.6,cap_style='flat'))*(s.a>.9); s.lay(m,np.sqrt(np.clip(1-((s.Y-y)/38)**2,0,1))*30,[(0,'#20141c'),(.35,c),(.75,c),(1,'#ffffff')],.8,.6,shadow=.4,iw=.3)
    leaf(s,13,26,4,9,lambda x,y:x<-80 or x>84 or -34<x<6); s.save('f_bagu_b')
    s=bagel('f_bagel_b'); s=On('f_bagel_b',137); SAL=[(0,'#8a2a14'),(.3,'#e0603a'),(.55,'#ff8c64'),(.8,'#ffc0a0'),(1,'#fff0e8')]
    put(s,P('M-78 22 C-92 34 -80 52 -62 48 C-48 60 -34 54 -26 62 C-8 72 10 62 22 66 C40 64 52 56 62 50 C82 48 90 32 78 20 C60 34 30 46 0 46 C-32 46 -60 36 -78 22Z'),SAL,.9,detail=np.sin((s.X+s.Y*2.2)*.42+s.n(8))*1.3,gloss=1.2,tight=1.2,mul=(1+.12*np.sin((s.X+s.Y*2.2)*.42))[...,None]*np.ones(3)); put(s,P('M-66 16 C-48 34 -20 40 4 40 C32 40 56 28 68 14 C62 32 40 44 4 46 C-30 46 -56 34 -66 16Z'),MILK,.9,gloss=.8)
    for x,y in((-60,38),(-30,54),(44,54),(70,34),(-52,-34),(52,-30)): put(s,Point(x,y).buffer(4.4),[(0,'#1e3a10'),(.5,'#5a8a30'),(1,'#d0ec9a')],1.1,shadow=.6)
    leaf(s,8,27,4,8,lambda x,y:y<-6 and abs(x)>30); s.save('f_bagel_b')
    roll('f_roll_b','#a81c08'); tint('f_roll_b','f_roll_b',[(0,'#7a3000'),(.22,'#d07a04'),(.42,'#ffb414'),(.6,'#ffd648'),(.8,'#fff2a0'),(1,'#fffff4')],lambda c:np.maximum(np.clip((.20-sat(c))/.08,0,1)*np.clip((c.mean(-1)-.7)/.1,0,1),np.clip((c[...,0]-c[...,1]*2.2)/.15,0,1)*.7)); s=On('f_roll_b',138); R=s.r
    for _ in range(46): a,d=R.uniform(0,6.3),68*math.sqrt(R.uniform(0,1)); x,y,t=d*math.cos(a),4+d*math.sin(a),R.uniform(0,3.1); (abs(x)<40 and -18<y<44) or put(s,LineString([(x-5*math.cos(t),y-5*math.sin(t)),(x+5*math.cos(t),y+5*math.sin(t))]).buffer(.9),[(0,'#5a0402'),(.5,'#c81c08'),(1,'#ff8a5a')],1,shadow=.4,iw=.3)
    leaf(s,8,28,4,8,lambda x,y:y<-24 or y>46); s.save('f_roll_b')
if __name__=='__main__':
    import sys; w=sys.argv[1]
    if 'n' in w: base()
    if 'c' in w: colour()
    if 'b' in w: legend()
    if 'x' in w: BB.HAT.clear(); BB.HAT.update({k:v for k,v in HATS.items() if k in sys.argv[2:] or len(sys.argv)<3}); old=json.load(open('boxes.json')); keep={k:v for k,v in BOX.items()}; xmas(); new=json.load(open('boxes.json')); old.update(new); json.dump({k:v for k,v in old.items()},open('boxes.json','w'))
    N=list(NB); o=Image.new('RGB',(1840,1130),'#ead7b6')
    for j,k in enumerate(('','_c','_b','_x')):
        for i,n in enumerate(N):
            try: a=Image.open(n+k+'.png').convert('RGBA')
            except Exception: continue
            a.thumbnail((222,220)); o.paste(a,(i*230+4,j*226+4),a)
    for i,n in enumerate(('f_kraut_c','f_gurke_c','f_brot_c','f_knuckle_c')): 
        try: a=Image.open(n+'.png').convert('RGBA'); a.thumbnail((222,220)); o.paste(a,(i*230+4,4*226+4),a)
        except Exception: pass
    o.save('/tmp/mo.png')
