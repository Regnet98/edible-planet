import numpy as np, math
from PIL import Image, ImageDraw
from scipy.ndimage import uniform_filter as UF, gaussian_filter as G, zoom, distance_transform_edt as edt
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
import cast as K
from art2 import pts,path,Polygon,LineString,Point,unary_union
S=4
hexc=lambda c:np.array([int(c[i:i+2],16) for i in(1,3,5)],np.float32)/255
def ramp(v,st):
    v=np.clip(v,0,1); xs=[a for a,_ in st]; cs=np.array([hexc(c) for _,c in st]); return np.stack([np.interp(v,xs,cs[:,i]) for i in range(3)],-1).astype(np.float32)
def geo(d): return max((Polygon(pts(q+'Z',16)).buffer(0) for q in d.split('Z') if q.strip()),key=lambda a:a.area)
def paint(c,k,n=1):
    for _ in range(n):
        g=c.mean(-1); m=np.stack([UF(c[...,i],k) for i in range(3)],-1); v=UF(g*g,k)-UF(g,k)**2; o=k//2; best=None
        for dy in(-o,o):
            for dx in(-o,o):
                mm,vv=np.roll(m,(dy,dx),(0,1)),np.roll(v,(dy,dx),(0,1))
                if best is None: best,bv=mm.copy(),vv.copy()
                else: q=vv<bv; best[q]=mm[q]; bv[q]=vv[q]
        c=best
    return c
class Pan:
    def __init__(s,x0,y0,x1,y1,seed):
        s.b=(x0,y0,x1,y1); s.w,s.h=(x1-x0)*S,(y1-y0)*S; s.r=np.random.default_rng(seed); Y,X=np.mgrid[0:s.h,0:s.w].astype(np.float32); s.X=X/S+x0; s.Y=Y/S+y0
        s.c=np.zeros((s.h,s.w,3),np.float32); s.a=np.zeros((s.h,s.w),np.float32)
    def n(s,sig): a=G(s.r.standard_normal((s.h,s.w)).astype(np.float32),sig*S); return a/a.std()
    def mask(s,ge):
        im=Image.new('L',(s.w*2,s.h*2)); q=ImageDraw.Draw(im)
        for g in(ge.geoms if hasattr(ge,'geoms') else [ge]): q.polygon([((x-s.b[0])*S*2,(y-s.b[1])*S*2) for x,y in g.exterior.coords],fill=255)
        return np.asarray(im.resize((s.w,s.h),Image.LANCZOS),np.float32)/255
    def puff(s,m,k=1): # 像吹气一样鼓起来
        lo=m[S//2::S,S//2::S]>.5; h,w=lo.shape; idx=-np.ones((h+2,w+2),int); ys,xs=np.nonzero(lo); idx[ys+1,xs+1]=np.arange(len(ys)); N=len(ys); R=[np.arange(N)];Cc=[np.arange(N)];V=[np.full(N,4.)]
        for dy,dx in((0,1),(0,-1),(1,0),(-1,0)): j=idx[ys+1+dy,xs+1+dx]; q=j>=0; R.append(np.arange(N)[q]);Cc.append(j[q]);V.append(np.full(q.sum(),-1.))
        u=spsolve(coo_matrix((np.concatenate(V),(np.concatenate(R),np.concatenate(Cc)))).tocsr(),np.full(N,1.)); f=np.zeros((h,w),np.float32); f[ys,xs]=u
        f=zoom(f,S,order=1)[:s.h,:s.w]; d=edt(m>.5)/S; f=np.minimum(G(f,S*.9),1e9); return np.sqrt(np.clip(f,0,None)*2+np.clip(d,0,3)*3)*k*(m>.02)
    def lay(s,m,h,st,gloss=.6,tight=.7,detail=0,col=None,mul=None,ink='#4a1a10',iw=1.5,shadow=.5,warm='#ffcf8a',wr=.22,spec=(1,.96,.88),ao=.32,dry=None):
        z=h+detail; gy,gx=np.gradient(G(z,1.1)); nn=np.stack([-gx*S*.92,-gy*S*.92,np.ones_like(z)],-1); nn/=np.linalg.norm(nn,axis=-1,keepdims=True)
        L=np.array([-.5,-.64,.58]); L/=np.linalg.norm(L); d=nn@L; hv=L+np.array([0,0,1]); hv/=np.linalg.norm(hv); sp=np.clip(nn@hv,0,1)
        v=.23+.75*np.clip(d*.76+.24,0,1); e=edt(m>.5)/S; v=v*(1-ao*np.exp(-e/5)); c=ramp(v,st)
        if col is not None: c=c*(1-col[1][...,None])+col[0]*col[1][...,None]*(np.array([.70,.52,.42])*(1-np.clip(d*1.15,0,1))[...,None]+1.06*np.clip(d*1.15,0,1)[...,None])
        if mul is not None: c=c*mul
        fr=np.clip(nn@np.array([.62,.66,.18]),0,1)**2.2; c=c+fr[...,None]*hexc(warm)*wr                        # 盘子反上来的暖光
        c+=(np.clip((sp-.80)/.2,0,1)**2.2*.24*gloss)[...,None]*np.array(spec); c+=(np.clip((sp-.955)/.045,0,1)**1.4*tight*.72)[...,None]*np.array(spec)
        if dry is not None: c=c*(1-dry[...,None])+(col[0]*(.93+.16*np.clip(d,0,1))[...,None])*dry[...,None]
        edge=np.clip(1-(e-iw*.4)/iw,0,1)[...,None]*.88; c=c*(1-edge)+hexc(ink)*edge
        if shadow: # 压在下面那层上的影子
            q=np.roll(np.roll(G(m,S*2.6),int(S*3.4),0),int(S*2),1)*(s.a>.5)*shadow; s.c*=(1-q)[...,None]*1+q[...,None]*np.array([.18,.06,.04])
        s.c=s.c*(1-m[...,None])+np.clip(c,0,1.15)*m[...,None]; s.a=s.a+m*(1-s.a); return d
    def brush(s,k,mix=.85):
        ix=edt(s.a<.6,return_distances=False,return_indices=True); f=s.c[ix[0],ix[1]]; s.c=f*(1-mix)+paint(f,k)*mix
    def save(s,n): Image.fromarray((np.clip(np.dstack([s.c,s.a]),0,1)*255).astype(np.uint8)).save(n+'.png',optimize=True)
MEAT=[(0,'#3d0f0b'),(.28,'#7c2414'),(.5,'#bb431c'),(.7,'#e2702c'),(.88,'#f79f48'),(1,'#ffd08a')]
def sausage():
    s=Pan(-150,-96,132,72,3); _,[d,t1,t2]=K.sausage('idle'); knot=[(0,'#3a0f0a'),(.5,'#8e3a1c'),(.8,'#c9743a'),(1,'#eeb071')]
    for t in(t1,t2): m=s.mask(geo(t).buffer(1.5)); s.lay(m,s.puff(m),knot,.5,.3,s.n(1.2)*.25)
    m=s.mask(geo(d)); h=s.puff(m,1.12); X,Y=s.X,s.Y
    blot=s.n(9); skin=s.n(3.2)*.26+s.n(1.2)*.05; char=np.zeros_like(X); 
    for x,y,a in((-96,24,.5),(-76,31,.35),(-55,34,.15),(-34,27,-.1),(-15,12,-.25)):   # 烤架印
        u=(X-x)*math.cos(a)+(Y-y)*math.sin(a); v=-(X-x)*math.sin(a)+(Y-y)*math.cos(a); u=u-v*v*.006+s.n(5)*.7; char=np.maximum(char,np.clip(1.25-np.abs(u)/4.4,0,1)*np.clip((30-np.abs(v-4))/12,0,1))
    char*=np.clip(.86+.2*s.n(3),0,1); bub=np.zeros_like(X)
    for _ in range(20):
        x,y,r=s.r.uniform(-120,95),s.r.uniform(-60,55),s.r.uniform(1,2.3); bub=np.maximum(bub,np.sqrt(np.clip(r*r-(X-x)**2-(Y-y)**2,0,None))*.55)
    def split(x,y,a,l,w): # 爆开的皮
        u=(X-x)*math.cos(a)+(Y-y)*math.sin(a); v=-(X-x)*math.sin(a)+(Y-y)*math.cos(a)+.004*u*u; return np.clip(1-np.abs(v+s.n(2)*.5)/(w*np.sqrt(np.clip(1-(u/l)**2,0,1))+.01),0,1)*(np.abs(u)<l)
    sp=np.maximum(split(16,10,-.70,22,4.6),split(-45,44,.06,13,3.4)); crisp=np.clip(G(np.clip(sp*5,0,1),S*.9)*2.2,0,1)*(1-np.clip(sp*3.5,0,1)); lip=np.clip(G(np.clip(sp*4,0,1),S*1.3)-np.clip(sp*4,0,1),0,1)
    ins=np.clip(sp*3.5,0,1); fl=ramp(.60+.20*s.n(1.6)+.12*s.n(4)-.25*np.clip(1-sp*2.2,0,1),[(0,'#b8380e'),(.35,'#e8671c'),(.65,'#ff9238'),(1,'#ffc46a')])
    mul=(1-crisp[...,None]*np.array([.38,.62,.7]))*(1-char[...,None]*(1-np.array([.30,.17,.15])))*(1-np.clip(blot*.16+.04,0,.32)[...,None]*np.array([.6,1.1,1.2]))
    s.lay(m,h,MEAT,.85,.8,skin+bub-char*1.1-ins*1.6+lip*2.6,col=(fl,ins*0),mul=mul,dry=ins*.97)
    zz='M-92 16 '+' '.join(f'Q{-84+i*17} {(3 if i%2 else 31)-i*i*.75-i*1.2:.0f} {-75+i*17} {17-i*i*.95-i*1.5:.0f}' for i in range(6))
    mg=LineString(pts(zz,16)).buffer(5.6,quad_segs=10); mm=s.mask(mg); s.lay(mm,s.puff(mm,1.05),[(0,'#a85a06'),(.35,'#dc960f'),(.62,'#f7c02a'),(.85,'#ffdf62'),(1,'#fff3b8')],.8,.9,s.n(2)*.12,ink='#8a4a08',iw=1,shadow=.75)
    s.brush(9); s.save('sausage'); return s
def knuckle():
    s=Pan(-158,-204,158,136,5); _,[d,bone]=K.knuckle('idle'); X,Y=s.X,s.Y
    import re; src=open('cast.py').read(); hood=re.search(r"hood='([^']+)'",src)[1]
    m=s.mask(geo(bone)); s.lay(m,s.puff(m),[(0,'#7a4a32'),(.35,'#c79a72'),(.62,'#efd8b4'),(.85,'#fff3dc'),(1,'#fffdf6')],.5,.45,s.n(3)*.3+s.n(1)*.08,mul=1-np.clip((Y+118)/26,0,1)[...,None]*np.array([.28,.5,.62]))
    # 肉：酱色、有纤维、挂着汁
    m=s.mask(geo(d)); h=s.puff(m,.86); gl=s.n(14); und=np.clip(1-(Y-18)/34,0,1)
    wd=70+np.clip(Y+100,0,None)*.34; th=X/wd+.018*s.n(16)+.006*s.n(5); u=(th+2.4)/4.8*s.w; vv=np.clip((Y+110)*S,0,s.h-1)
    def strand(sx,sy): t=G(s.r.standard_normal((s.h,s.w)).astype(np.float32),(S*sy,S*sx)); t/=t.std(); return t[np.clip(vv,0,s.h-1).astype(int),np.clip(u,0,s.w-1).astype(int)]
    A,B=strand(1.5,30),strand(.5,16); nz=s.n(5)*.16+s.n(2)*.06
    def tear(cx,cy,rx,ry,a): 
        p,q=(X-cx)*math.cos(a)+(Y-cy)*math.sin(a),-(X-cx)*math.sin(a)+(Y-cy)*math.cos(a); return 1-np.hypot(p/rx,q/ry)+nz
    tr=np.maximum(tear(-88,92,34,19,.42),tear(84,98,40,17,-.30)); ins=np.clip(tr*7,0,1); rim=np.exp(-((tr+.07)/.085)**2)
    st=ramp(.47+.17*A+.09*B-.30*np.clip(1-tr*2.6,0,1),[(0,'#a8421c'),(.3,'#d9793f'),(.58,'#f2ab74'),(.82,'#ffd2a2'),(1,'#ffeccb')])
    s.lay(m,h,[(0,'#3f0e0a'),(.25,'#7a2012'),(.48,'#b23a1b'),(.68,'#d8622b'),(.87,'#f49d52'),(1,'#ffd9a0')],1.05,1.25,gl*1.1+s.n(6)*.45+rim*2.4-ins*2.2+(np.clip(A,-1,1.4)*1.1+B*.3)*ins,col=(st,ins*0),dry=ins*.96,
      mul=(1-rim[...,None]*np.array([.36,.55,.6]))*(1-np.clip(gl*.10+s.n(7)*.07+s.n(24)*.09,-.14,.36)[...,None]*np.array([.7,1,1.1]))*(1-und[...,None]*np.array([.42,.56,.6])),wr=.26)
    # 肉汁顺着往下挂
    dr=unary_union([Polygon(pts(f'M{x-w*2.4} {y} C{x-w} {y+4} {x-w*.7} {y+l*.5} {x-w} {y+l} C{x-w} {y+l+w*1.9} {x+w} {y+l+w*1.9} {x+w} {y+l} C{x+w*.7} {y+l*.5} {x+w} {y+4} {x+w*2.4} {y}Z',14)) for x,y,l,w in((-98,20,44,6),(-80,18,20,4.4),(1,16,10,6),(112,24,36,5.4),(94,18,58,6.6))])
    mm=s.mask(dr); s.lay(mm,s.puff(mm),[(0,'#7a2a0a'),(.4,'#c46a16'),(.68,'#eb9f35'),(1,'#ffe09a')],.9,1,ink='#7a3208',iw=.7,shadow=.55)
    # 脆皮：划成菱形，一格格鼓起来，起泡
    m=s.mask(geo(hood)); h=s.puff(m,.8); w=62+(Y+100)*.52; q=X/w*2.75; t=(Y+100)/33+.10*(X/60)**2; u1,u2=q+t+.05*s.n(12),q-t+.05*s.n(12); g1,g2=np.abs(u1-np.round(u1)),np.abs(u2-np.round(u2)); gd=np.minimum(g1,g2)*w/2.75
    groove=np.clip(1-gd/2.5,0,1); tile=np.sqrt(np.clip(1-(1-np.clip(gd/10,0,1))**2,0,1))*5.2; bub=np.zeros_like(X)
    for _ in range(250):
        x,y=s.r.uniform(-135,138),s.r.uniform(-106,48); r=s.r.choice([1.2,1.7,2.4,3.4,4.6],p=[.3,.3,.22,.12,.06]); bub=np.maximum(bub,np.sqrt(np.clip(r*r-(X-x)**2-(Y-y)**2,0,None))*.8)
    toast=np.clip(s.n(10)*.5+.25+(Y+40)/170,0,1)
    s.lay(m,h,[(0,'#4a1a08'),(.26,'#94440f'),(.48,'#cf7a1d'),(.68,'#eea336'),(.86,'#ffcd68'),(1,'#fff0be')],1.0,.95,tile+bub*(1-groove)+s.n(2)*.12,mul=(1-groove[...,None]*np.array([.42,.62,.72]))*(1-toast[...,None]*np.array([.12,.27,.42])),ink='#5a2208',shadow=.85)
    for _ in range(34): # 粗盐
        x,y=s.r.uniform(-95,95),s.r.uniform(-96,10); z=s.r.uniform(1,1.9); k=(np.abs((X-x)*.8+(Y-y)*.6)<z)&(np.abs((Y-y)*.8-(X-x)*.6)<z*.8)&(m>.9); s.c[k]=s.c[k]*.15+np.array([1,.985,.95])*.85
    s.brush(9); s.save('knuckle'); return s
def drill():
    import art2 as A2
    s=Pan(-62,-112,62,76,9); X,Y=s.X,s.Y; q,D=A2.drill()
    m=s.mask(geo(D[0]).buffer(1)); sw=(Y+22-X*.42)/17; gr=np.abs(sw-np.round(sw)); s.lay(m,s.puff(m,1.1),[(0,'#4a3a3c'),(.3,'#8f8280'),(.55,'#cabfb6'),(.8,'#f3ebe0'),(1,'#fffdf8')],.8,1.1,np.clip(gr*2,0,1)*3.4,mul=1-np.clip(1-gr/.16,0,1)[...,None]*np.array([.55,.6,.6]),warm='#ffc08a')
    m=s.mask(geo(D[1])); s.lay(m,s.puff(m,.9),[(0,'#4a0c0c'),(.28,'#961a18'),(.52,'#d03a26'),(.74,'#ee6a42'),(.9,'#ffa27a'),(1,'#ffdcc0')],1,1.2,s.n(10)*.3)
    m=s.mask(Polygon(pts('M-43 -27 L43 -27 Q47 -27 47 -21 Q47 -15 43 -15 L-43 -15 Q-47 -15 -47 -21 Q-47 -27 -43 -27Z',12))); s.lay(m,s.puff(m,1),[(0,'#7a3a08'),(.4,'#c67a1a'),(.7,'#efb446'),(1,'#ffeeb0')],.9,1,shadow=.6)
    m=s.mask(Point(0,18).buffer(27,quad_segs=24).difference(Point(0,18).buffer(.1))); s.lay(m,s.puff(m,.7),[(0,'#7a3a08'),(.4,'#c67a1a'),(.7,'#efb446'),(1,'#ffeeb0')],.9,1,shadow=.5)
    m=s.mask(Point(0,18).buffer(21,quad_segs=24)); s.lay(m,m*0,[(0,'#2a1210'),(1,'#5a2a1e')],0,0,ink='#2a1210',shadow=0)
    s.brush(7); s.save('drill')
def ice():
    s=Pan(-66,-66,66,66,4); X,Y=s.X,s.Y; m=s.mask(Polygon(pts('M-54 -40 Q-54 -54 -40 -54 L42 -52 Q54 -52 54 -40 L52 42 Q52 54 40 54 L-42 52 Q-54 52 -54 40Z',12))); h=np.minimum(s.puff(m,1.2),17+s.n(9)*.5)
    s.lay(m,G(h,S*1.4),[(0,'#4f86a8'),(.35,'#8fc3da'),(.6,'#c4e6f0'),(.85,'#ecfafd'),(1,'#ffffff')],.9,1.1,s.n(7)*.8,mul=1-np.clip(s.n(12)*.05+(X+Y)/900,-.05,.2)[...,None]*np.array([1.4,.7,.3]),ink='#3f6f90',warm='#ffe0b0'); 
    for x,y,rr in((-24,24,4),(-14,33,2.6),(26,-20,3),(30,28,5),(8,36,2)): k=np.clip(1.2-np.abs(np.hypot(X-x,Y-y)-rr)/1.1,0,1)[...,None]*.7; s.c=s.c*(1-k)+k
    s.brush(7); s.save('ice')
def sil(name,s): # 没见过：深梅子色，左上受光，边上一圈暖暖的柔光
    m=np.clip(s.a,0,1).copy(); e=edt(m>.5)/S; h=np.sqrt(np.clip(e,0,26)*26*2); h=G(h,S*2.5); gy,gx=np.gradient(h); L=np.clip((gx*.5+gy*.64)*1.5,-1,1)
    c=ramp(.42+.5*L,[(0,'#2b1428'),(.42,'#4d2b43'),(.75,'#74465c'),(1,'#a06a78')]); rim=(np.exp(-((e-1.2)/2.6)**2)*(.6+.4*np.clip(L+.4,0,1)))[...,None]; c=c*(1-rim)+hexc('#ffb98f')*rim
    Image.fromarray((np.clip(np.dstack([c,m]),0,1)*255).astype(np.uint8)).save(name+'_sil.png',optimize=True)
if __name__=='__main__':
    a=sausage(); sil('sausage',a); b=knuckle(); sil('knuckle',b); drill(); ice()
    o=Image.new('RGB',(2500,1400),'#f3dcb4')
    for n,x,y in(('sausage',0,300),('knuckle',1180,20),('drill',60,0),('ice',560,0)): i=Image.open(n+'.png'); o.paste(i,(x,y),i)
    o.resize((1500,840)).save('/tmp/c.png')
