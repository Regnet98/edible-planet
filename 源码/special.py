# 特殊食材的身体：换颜色 + 加长
from menu import *
import menu as M
def img(n): return np.asarray(Image.open(n+'.png').convert('RGBA'),np.float32)/255
def put_(n,c,a): Image.fromarray((np.clip(np.dstack([c,a]),0,1)*255).astype(np.uint8)).save(n+'.png',optimize=True)
def tint(src,dst,st,keep=None,gain=1,lift=0): # 按明暗换一套颜色，火候、焦痕、高光都留着
    a=img(src); c=a[...,:3]; l=c@np.array([.3,.55,.15]); l=np.clip(l*gain+lift,0,1); n=ramp(l,st); hi=np.clip((c.min(-1)-.72)/.2,0,1)[...,None]; n=n*(1-hi)+np.maximum(n,c)*hi
    if keep is not None: k=keep(c)[...,None]; n=n*(1-k)+c*k
    put_(dst,n,a[...,3])
sat=lambda c:(c.max(-1)-c.min(-1))/(c.max(-1)+1e-4)
YEL=lambda c:np.clip(np.minimum((c[...,0]-c[...,2]-.38)/.12,(c[...,1]/(c[...,0]+1e-4)-.60)/.08),0,1)
def colours():
    tint('f_pea','f_pea_c',[(0,'#5a3206'),(.3,'#b8780e'),(.5,'#eab01e'),(.7,'#ffd544'),(.88,'#fff09a'),(1,'#fffdf0')])                 # 黄豌豆
    tint('f_bacon','f_bacon_c',[(0,'#4a0a24'),(.25,'#a82a54'),(.42,'#e0628a'),(.6,'#f79cb4'),(.78,'#ffd6dc'),(1,'#fff8f4')])            # 粉火腿
    tint('f_nurn','f_nurn_c',[(0,'#5a3a28'),(.25,'#a88a6e'),(.42,'#d9c6ac'),(.6,'#f3e8d6'),(.8,'#fffaf0'),(1,'#ffffff')],lambda c:np.clip((c[...,1]-c[...,0]+.02)/.08,0,1)*.9)   # 慕尼黑白香肠
    mu=lambda c:G(np.clip(YEL(c),0,1),1); tint('f_sausage','f_sausage_c',[(0,'#16040a'),(.2,'#3c0c18'),(.4,'#74182a'),(.6,'#b23a44'),(.82,'#f09a90'),(1,'#fff0e6')],lambda c:np.clip(np.minimum((c[...,0]-.78)/.1,(c[...,1]-c[...,2]-.42)/.12),0,1))   # 血肠
    salt=lambda c:np.clip((.30-sat(c))/.1,0,1)*np.clip((c.min(-1)-.55)/.1,0,1); tint('f_pretzel','f_pretzel_c',[(0,'#160604'),(.25,'#3a160e'),(.45,'#5e2818'),(.62,'#8a4528'),(.82,'#cf8a5e'),(1,'#ffe6cc')])   # 巧克力扭结
    a=img('f_pretzel_c'); o=img('f_pretzel'); k=salt(o[...,:3]); H,W=k.shape; Y,X=np.mgrid[0:H,0:W]; pal=[hexc(x) for x in('#ff7fa0','#ffd34a','#8fd6e8','#fff4e4')]; from scipy.ndimage import label; lb,n=label(k>.4)
    for i in range(1,n+1):
        w_=lb==i; yy,xx=np.nonzero(w_); ar=len(yy)
        if 280<ar<1900 and ar>.42*(np.ptp(yy)+1)*(np.ptp(xx)+1) and max(np.ptp(yy),np.ptp(xx))<1.9*min(np.ptp(yy),np.ptp(xx)): q=G((lb==i).astype(np.float32),1)[...,None]; a[...,:3]=a[...,:3]*(1-q)+o[...,:3]*pal[i%4]*q
    put_('f_pretzel_c',a[...,:3],a[...,3])                                                                                                  # 糖针
    tint('f_schnitzel','f_schnitzel_c',[(0,'#3a0604'),(.25,'#8e1c0c'),(.45,'#d43c14'),(.62,'#f46a24'),(.8,'#ffae5a'),(1,'#fff0c0')])     # 辣味肉排
    a=img('f_knuckle'); bone=lambda c:np.clip((.34-sat(c))/.1,0,1)*np.clip((c.mean(-1)-.5)/.1,0,1); tint('f_knuckle','f_knuckle_c',[(0,'#4a2404'),(.18,'#9a5a08'),(.36,'#dc9a14'),(.55,'#ffcf3a'),(.78,'#fff0a0'),(1,'#fffdf0')],bone)   # 黄金猪肘
    a=img('f_cake'); c=a[...,:3]; H=c.shape[0]; w=np.clip((.42-sat(c))/.1,0,1)*np.clip((c.mean(-1)-.55)/.12,0,1); w=G(w,1); y=np.arange(H)[:,None]; l=c@np.array([.3,.55,.15]); n=ramp(l,[(0,'#7a2038'),(.45,'#d8567c'),(.68,'#f78fae'),(.85,'#ffc3d2'),(1,'#fff4f4')]); put_('f_cake_c',c*(1-w[...,None])+n*w[...,None],a[...,3])   # 草莓奶油
def nur_long():
    s=Pan(-162,-52,78,50,21); X,Y=s.X,s.Y
    put(s,LineString([(-138,-8),(-153,-15)]).buffer(5),[(0,'#3a0f0a'),(.5,'#9a4a22'),(1,'#f0ba7a')],1); put(s,LineString([(56,-8),(70,-14)]).buffer(5),[(0,'#3a0f0a'),(.5,'#9a4a22'),(1,'#f0ba7a')],1)
    cl='M-122 -6 C-92 12 -62 16 -34 15 C-6 15 20 10 40 -4'; d,_=K.tube(cl,lambda t:20+5*t); q=np.array(pts(cl,60)); ch=np.zeros_like(X)
    for x in(-112,-93,-74,-55,-36,-17,2): y0=np.interp(x,q[:,0],q[:,1]); u=(X-x)+.42*(Y-y0)+s.n(5)*.6; ch=np.maximum(ch,np.clip(1.25-np.abs(u)/3.6,0,1)*np.clip((21-np.abs(Y-y0))/9,0,1))
    m=s.mask(d); mul=(1-np.clip(ch,0,1)[...,None]*np.array([.62,.76,.78]))*(1-np.clip(s.n(8)*.14+.02,0,.3)[...,None]*np.array([.6,1.1,1.2]))
    for _ in range(84): x,y,a=s.r.uniform(-140,60),s.r.uniform(-28,38),s.r.uniform(0,3.1); u=(X-x)*math.cos(a)+(Y-y)*math.sin(a); v=-(X-x)*math.sin(a)+(Y-y)*math.cos(a); k=np.clip(1.6-np.hypot(u/1.7,v/.7),0,1)[...,None]*.75; mul=mul*(1-k)+np.array([.42,.62,.34])*k
    put(s,d,[(0,'#4a1a0c'),(.28,'#93461c'),(.5,'#cf7c34'),(.7,'#eda654'),(.88,'#ffd08a'),(1,'#fff0c8')],1.1,detail=s.n(3)*.22,mul=mul); s.save('f_nurn_l'); sil('f_nurn_l',s)
def thu_long():
    from cook import MEAT
    s=Pan(-290,-96,132,80,23); X,Y=s.X,s.Y; knot=[(0,'#3a0f0a'),(.5,'#8e3a1c'),(.8,'#c9743a'),(1,'#eeb071')]; _,[_,t1,t2]=K.sausage('idle')
    cl='M-248 10 C-222 -26 -176 -20 -142 8 C-112 34 -78 42 -48 34 C-10 22 24 -34 66 -28'; w=lambda t:19+22*max(0,(t-.42)/.58)**1.3; d,_=K.tube(cl,w); q=np.array(pts(cl,90)); L=len(q)-1; T=np.gradient(q,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True)
    for e in((-268,18),(-262,34)): put(s,LineString([(-252,14),e]).buffer(5.4),knot,.5)
    m=s.mask(geo(t2).buffer(1.5)); s.lay(m,s.puff(m),knot,.5,.3,s.n(1.2)*.25)
    ch=np.zeros_like(X); at=lambda t:(q[int(t*L)],T[int(t*L)])
    for t in np.linspace(.06,.60,9): (x,y),(a,b)=at(t); u=(X-x)*a+(Y-y)*b+s.n(5)*.7; v=-(X-x)*b+(Y-y)*a; u=u+.35*v; ch=np.maximum(ch,np.clip(1.25-np.abs(u)/4.4,0,1)*np.clip((w(t)-2-np.abs(v-3))/8,0,1))
    ch*=np.clip(.86+.2*s.n(3),0,1); bub=np.zeros_like(X)
    for _ in range(30): x,y,r=s.r.uniform(-240,95),s.r.uniform(-60,55),s.r.uniform(1,2.3); bub=np.maximum(bub,np.sqrt(np.clip(r*r-(X-x)**2-(Y-y)**2,0,None))*.55)
    m=s.mask(d); mul=(1-ch[...,None]*(1-np.array([.30,.17,.15])))*(1-np.clip(s.n(9)*.16+.04,0,.32)[...,None]*np.array([.6,1.1,1.2])); s.lay(m,s.puff(m,1.12),MEAT,.85,.8,s.n(3.2)*.26+s.n(1.2)*.05+bub-ch*1.1,mul=mul)
    z=[]
    for i in range(240): t=.07+.55*i/239; (x,y),(a,b)=at(t); o=math.sin(i/239*math.pi*2*7)*(8+3*t)-3; z.append((x-b*o,y+a*o))
    mm=s.mask(LineString(z).buffer(5.4,quad_segs=10)); s.lay(mm,s.puff(mm,1.05),[(0,'#a85a06'),(.35,'#dc960f'),(.62,'#f7c02a'),(.85,'#ffdf62'),(1,'#fff3b8')],.8,.9,s.n(2)*.12,ink='#8a4a08',iw=1,shadow=.75); s.save('f_sausage_l'); sil('f_sausage_l',s)
def variant(fn,subs,ns=None): # 用原来的画法，只改几个数
    src=open('menu.py').read(); a=src.index(f'def {fn}():'); b=src.index('\ndef ',a+5) if '\ndef ' in src[a+5:] else len(src); t=src[a:b]
    for x,y in subs: assert t.count(x)>=1,(fn,x); t=t.replace(x,y)
    e=dict(vars(M)); exec(t,e); e[fn]()
def longs():
    nur_long(); thu_long()
    variant('bacon',[("Pan(-142,-92,130,78,13)","Pan(-262,-92,130,78,24)"),("cl=grab('bacon','cl')","cl='M-228 -30 C-206 -74 -184 -28 -174 6 C-166 44 -132 40 -108 -20 C-92 -62 -64 -34 -52 6 '+grab('bacon','cl').split('-52 6 ',1)[1]"),("(t-.5)/.5","(t-.68)/.32"),("al*46","al*74"),("'f_bacon'","'f_bacon_l'")])
    variant('cake',[("Pan(-110,-184,116,84,17)","Pan(-110,-184,116,144,25)"),("+s.n(9)*.8; cr=","+s.n(9)*.8; t=np.where(t>60,t-60,t); cr="),("L92 36 Q92 42 86 46 L62 64Z","L92 96 Q92 102 86 106 L62 124Z"),("L64 58 Q64 66 56 67 L-74 72 Q-86 72 -87 62Z","L64 118 Q64 126 56 127 L-74 132 Q-86 132 -87 122Z"),("'f_cake'","'f_cake_l'")])
if __name__=='__main__':
    colours(); longs()
    o=Image.new('RGB',(1900,1050),'#ecd9ba'); 
    for i,n in enumerate(['f_pea_c','f_bacon_c','f_nurn_c','f_sausage_c','f_pretzel_c','f_schnitzel_c','f_cake_c','f_nurn_l','f_sausage_l','f_bacon_l','f_cake_l','u_coin']):
        a=Image.open(n+'.png').convert('RGBA'); a.thumbnail((455,330)); o.paste(a,(i%4*475+8,i//4*345+8),a)
    o.save('/tmp/sp.png')
