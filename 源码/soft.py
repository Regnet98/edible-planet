# 柔光小渲染器：一层层叠高度和颜色，最后统一打光（左上方窗光、软影子、缝里的暗）
import numpy as np, math, cv2
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import distance_transform_edt as edt
hexc=lambda c:np.array([int(c[i:i+2],16) for i in(1,3,5)],np.float32)/255
B=lambda a,s:cv2.GaussianBlur(a.astype(np.float32),(0,0),s) if s>0 else a
class Scene:
    def __init__(s,w,h,seed=1,q=2): s.q=q; s.w,s.h=round(w*q),round(h*q); s.r=np.random.default_rng(seed); s.C=np.zeros((s.h,s.w,3),np.float32); s.H=np.zeros((s.h,s.w),np.float32); s.A=np.zeros((s.h,s.w),np.float32); s.G=np.zeros((s.h,s.w),np.float32); s.E=np.zeros((s.h,s.w,3),np.float32); Y,X=np.mgrid[0:s.h,0:s.w].astype(np.float32); s.X,s.Y=X/q,Y/q
    def n(s,sig,sy=None): a=s.r.standard_normal((s.h,s.w)).astype(np.float32); a=cv2.GaussianBlur(a,(0,0),sigmaX=sig*s.q,sigmaY=(sy or sig)*s.q); return a/a.std()
    def poly(s,P,holes=()):
        k=3; im=Image.new('L',(s.w*k,s.h*k)); d=ImageDraw.Draw(im)
        for p in (P if isinstance(P[0][0],(list,tuple)) else [P]): d.polygon([(x*s.q*k,y*s.q*k) for x,y in p],fill=255)
        for p in holes: d.polygon([(x*s.q*k,y*s.q*k) for x,y in p],fill=0)
        return np.asarray(im.resize((s.w,s.h),Image.LANCZOS),np.float32)/255
    def rr(s,x,y,w,h,r=4):
        q=[]; 
        for cx,cy,a in((x+w-r,y+r,-90),(x+w-r,y+h-r,0),(x+r,y+h-r,90),(x+r,y+r,180)): q+=[(cx+r*math.cos(math.radians(a+t)),cy+r*math.sin(math.radians(a+t))) for t in range(0,91,10)]
        return s.poly(q)
    def ell(s,x,y,a,b): return np.clip((1-np.hypot((s.X-x)/a,(s.Y-y)/b))*min(a,b)*s.q+.5,0,1)
    def add(s,m,col,h=2,bev=2,tex=0,mul=1,gloss=0,base=None): # base：放在哪个高度上；不给就叠在原来的高度上
        e=edt(m>.5)/s.q; p=np.sqrt(np.clip(1-(1-np.clip(e/max(bev,.01),0,1))**2,0,1)); g=s.H if base is None else np.full_like(s.H,base); z=g+h*p+tex; c=(hexc(col) if isinstance(col,str) else col)*(mul if np.ndim(mul)!=2 else mul[...,None]); M=m[...,None]
        s.C=s.C*(1-M)+c*M; s.H=np.where(m>.5,z,s.H); s.A=s.A+m*(1-s.A); s.G=s.G*(1-m)+gloss*m; s.E=s.E*(1-M); return m
    def glow(s,m,col): s.E=s.E*(1-m[...,None])+hexc(col)*m[...,None]
    def light(s,amb=(.64,.60,.62),sun=(1.0,.93,.80),k=1.0,reach=26,ao=.10,soft=1.6,soften=.7):
        H=B(s.H,soften); gy,gx=np.gradient(H); N=np.stack([-gx*s.q*k,-gy*s.q*k,np.ones_like(H)],-1); N/=np.linalg.norm(N,axis=-1,keepdims=True); L=np.array([-.52,-.60,.61]); L/=np.linalg.norm(L); d=np.clip(N@L,0,1)
        sh=np.zeros_like(H)                               # 影子：沿着光往回找有没有更高的东西
        for t in np.linspace(1,reach,18): o=t*s.q; M=np.float32([[1,0,o*.655],[0,1,o*.755]]); z=cv2.warpAffine(H,M,(s.w,s.h),borderValue=0); sh=np.maximum(sh,np.clip((z-H-t*.62)/(1.2+t*.10),0,1)*(1-t/reach*.35))
        sh=B(sh,soft*s.q*.8); a=sum(np.clip(B(H,r*s.q)-H,0,14)*w for r,w in((2.5,.5),(7,.35),(16,.2)))*ao; occ=np.exp(-a)
        v=d*(1-sh*.80); hv=L+np.array([0,0,1]); hv/=np.linalg.norm(hv); sp=np.clip(N@hv,0,1); I=np.array(amb)*(.80+.20*N[...,1:2]*-1)*occ[...,None]+np.array(sun)*(v*.72)[...,None]
        c=s.C*I+(s.G*(1-sh)*np.clip((sp-.9)/.1,0,1)**3)[...,None]*np.array([1,.97,.88])+s.E; s.sh=sh; return np.clip(c,0,1.2)
    def out(s,c,n,a=None): c=1-np.exp(-np.clip(c,0,None)*1.55); c=c/(1-math.exp(-1.55)); Image.fromarray((np.clip(np.dstack([c,s.A if a is None else a]),0,1)*255).astype(np.uint8)).save(n+'.png',optimize=True)
def fibre(s,n,ln=(4,16),seed=5): # 纸和卡纸里的细纤维，返回高低
    R=np.random.default_rng(seed); a=np.zeros((s.h,s.w),np.float32); b=a.copy()
    for i in range(n):
        x,y,t,l=R.uniform(0,s.w),R.uniform(0,s.h),R.uniform(0,6.3),R.uniform(*ln)*s.q*.6; k=(R.random()-.5)*l*.7; P=np.array([(x+math.cos(t)*l*u-math.sin(t)*k*4*u*(1-u),y+math.sin(t)*l*u+math.cos(t)*k*4*u*(1-u)) for u in np.linspace(0,1,7)],np.float32); cv2.polylines(a if i%2 else b,[(P*8).astype(np.int32)],False,float(R.uniform(.25,1)),1,cv2.LINE_AA,3)
    return a-b
