# 地面：远山（土豆泥山、黄油雪顶、肉汁瀑布）、中景（烤土豆巨石、欧芹树林）、近景土豆泥坡。三层分开，走得快慢不一样
import sys; sys.path.insert(0,'.')
from bl import *
from dish import blob,leaf
from mashbl import rock
def mount(cx,y,w,h,seed,dep): # 一座土豆泥山：软塌塌的，顶上化着黄油，肉汁往下流
    n,m=260,200; U,V=np.meshgrid(np.linspace(-1.25,1.25,n),np.linspace(-1.1,1.1,m),indexing='ij'); r=np.hypot(U,V); P0=np.stack([U*2+seed,V*2,np.zeros_like(U)],-1); q=noise(P0,.8,4,seed); f=noise(P0,3.2,3,seed+1); a=np.arctan2(V,U); r2=r*(1+.16*np.sin(a*3+seed)+.10*np.sin(a*5+seed*2))+q*.10; H=.86*np.exp(-(r2/.52)**2.1)+.20*np.exp(-(r2/.92)**3)+.08*np.exp(-((r2-.42)/.10)**2)*np.clip(np.sin(a*4+seed),0,1); rid=np.abs(np.sin(a*7+q*2.2+r*3+seed)); H=H*(1+.17*(rid-.5)*np.clip(r2*2.6,.25,1))+(.050*f+.045*q)*np.clip(H*5,0,1); H=np.maximum(H,0)
    P=np.stack([cx+U*w,y+V*dep,H*h-.05-.9*np.clip(r-.8,0,1)],-1); C=mix(hexc('#f6dfae'),hexc('#c98f4a'),np.clip(.55-rid*.55+q*.35,0,1)*np.clip(r2*2.2,0,1)); 
    cap=np.clip((H-.70-.10*np.sin(a*6+seed)-.05*q)*9,0,1); drip=np.zeros_like(H)
    for k in range(5): a0=-np.pi/2+(k-2)*.42+seed*.1; drip=np.maximum(drip,np.exp(-(np.angle(np.exp(1j*(a-a0-.12*np.sin(r*9+k))))*r/.045)**2)*(r2<.30+.10*((k*7+seed)%4)))
    cap=np.maximum(cap,drip*(H>.30)); C=mix(C,hexc('#ffc41f'),cap); P[...,2]+=cap*.03*h; o=grid(P,C,mat=mat('mt%d'%seed,rough=.45,coat=.15,sss=.08,sc=.2),idc=1)
    # 肉汁瀑布
    a0=-np.pi/2+.40*(1 if seed%2 else -1); t=np.linspace(.16,1.0,60); wd=np.linspace(-1,1,14); R_=t; A=a0+.10*np.sin(t*7+seed); from scipy.interpolate import RegularGridInterpolator as RG; I=RG((np.linspace(-1.25,1.25,n),np.linspace(-1.1,1.1,m)),P[...,2],bounds_error=False,fill_value=0); W_=((.020+.034*t)*(1+.25*np.sin(t*19+seed)))[:,None]*wd; uu=np.cos(A)[:,None]*t[:,None]-np.sin(A)[:,None]*W_; vv=np.sin(A)[:,None]*t[:,None]+np.cos(A)[:,None]*W_; Q=np.stack([cx+uu*w,y+vv*dep,I(np.stack([uu,vv],-1))+.05*np.sqrt(1-wd**2)[None,:]*h*.6+.015],-1); grid(Q,np.tile(hexc('#7a320a'),(60,14,1)),mat=mat('gv',rough=.10,coat=.8),idc=2)
def tree(x,y,z,s,seed): # 一棵欧芹
    r=np.random.default_rng(seed); p=smoothline([(x,y,z),(x+.03*s,y,z+.5*s),(x-.02*s,y,z+1.0*s)],20); V,_,_=tube(p,np.linspace(.055,.03,20)*s,10); grid(V,np.tile(hexc('#7aa03c'),(20,10,1)),closev=True,mat=mat('tr',rough=.5),idc=3)
    for i in range(16): a,q,h=r.uniform(0,6.28),r.uniform(.1,.42)*s,r.uniform(.70,1.35)*s; leaf((x+q*math.cos(a),y+q*math.sin(a)*.6-.05,z+h),r.uniform(0,6.28),r.uniform(.24,.36)*s,1.1+r.uniform(-.5,.3),i,['#5f9a34','#4c8428','#77ad42'][i%3])
def lights(k=1): world('#dcecf6',0.50*k); light('SUN',(-8,-5,6.5),(0,0,0),2.5*k,'#fff0d4',.05)
W=int(sys.argv[2]) if len(sys.argv)>2 else 500
def shot(n,h): # 宽 5.2 米，正面
    s=bpy.context.scene; s.render.film_transparent=True; cam((0,-30,h/2+3.2),(0,0,h/2),ortho=5.2 if h<5.2 else h); render(n,W,round(W*h/5.2),int(sys.argv[3]) if len(sys.argv)>3 else 24,bounces=4)
if __name__=='__main__':
    n=sys.argv[1]; reset(); lights()
    if n=='far':
        for cx,y,w,h,sd,dp in((-1.55,3.,1.45,2.55,1,1.5),(1.45,2.2,1.6,3.05,2,1.6),(.05,4.5,1.2,1.9,3,1.4),(-2.75,1.2,1.1,1.45,4,1.2),(2.85,.6,.95,1.25,5,1.0)): mount(cx,y,w,h,sd,dp)
        shot('lfar',3.7)
    if n=='mid':
        for x,y,s,a,i in((-2.05,0,.72,.4,3),(-1.35,-.5,.36,1.2,4),(2.15,.2,.86,2.6,5),(1.42,-.4,.34,.8,6),(-2.7,-.6,.5,2,7)): rock(x,y,s*.38,s,a,i)
        for x,y,s,i in((-1.72,.8,.95,1),(-2.45,.9,1.2,2),(1.25,.7,.85,3),(1.62,.9,1.15,4),(2.62,.6,.95,5),(-1.0,.9,.62,6),(.92,.9,.55,7)): tree(x,y,-.05,s,i)
        shot('lmid',2.1)
    if n=='near': # 脚下这道坡：一坨坨的土豆泥，往下接到地里
        nx,ny=700,260; X,Y=np.meshgrid(np.linspace(-2.8,2.8,nx),np.linspace(-.9,2.2,ny),indexing='ij'); P0=np.stack([X,Y,0*X],-1); a=noise(P0,.75,3,4); b=noise(P0,2.1,3,5); f=noise(P0,6,3,6); rid=np.abs(np.sin(X*4.3+a*3.2+Y*1.4))**.6; H=.30+.17*a+.14*(rid-.4)+.05*b+.014*f; H=np.where(Y<-.45,H-(-.45-Y)**1.3*4.5,H); C=mix(hexc('#f9e7ba'),hexc('#dcaa62'),np.clip(.6-rid*.7+a*.25,0,1)); C=mix(C,hexc('#ffc62e'),np.clip((.35-rid+b*.2)*3,0,1)*.7); grid(np.stack([X,Y,H],-1),C,mat=mat('nr',rough=.42,coat=.2,sss=.1,sc=.06),idc=1)
        r=np.random.default_rng(3)
        for i in range(26): x=r.uniform(-2.6,2.6); y=r.uniform(-.4,.7); k=(int((x+2.8)/5.6*(nx-1)),int((y+.9)/3.1*(ny-1))); leaf((x,y,H[k]+.05),r.uniform(0,6),r.uniform(.05,.10),.7,i,'#5a8f34')
        for x,y,s_ in((-1.1,-.1,.15),(.75,.1,.12),(1.9,-.2,.17)): k=(int((x+2.8)/5.6*(nx-1)),int((y+.9)/3.1*(ny-1))); blob((x,y,H[k]+s_*.4),(s_,s_*.8,s_*.6),'#ffd23e',1,1,rough=.25,n=.04,col2='#ffbe22',pw=.42,rot=x,res=40,coat=.5,sss=.25)
        shot('lnear',1.3)
