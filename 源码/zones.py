# 越往下土豆越没捣碎：细粒 → 大粒 → 土豆块。上下能无缝接起来
import numpy as np, math
from PIL import Image
from scipy.ndimage import gaussian_filter as G
hexc=lambda c:np.array([int(c[i:i+2],16) for i in(1,3,5)],np.float32)/255
def ramp(v,st): v=np.clip(v,0,1); xs=[a for a,_ in st]; cs=np.array([hexc(c) for _,c in st]); return np.stack([np.interp(v,xs,cs[:,i]) for i in range(3)],-1)
def zone(k,n,rad,tone,pal,box,gap,soft,seed,veil=.35):
    b=np.asarray(Image.open('mash_soft.jpg').convert('RGB'),np.float32)/255; H,W=b.shape[:2]; b=b*np.array(tone); r=np.random.default_rng(seed); P=[]
    L=np.array([-.5,-.62,.60]); L/=np.linalg.norm(L); tries=0
    while len(P)<n and tries<n*60:
        tries+=1; a=r.uniform(*rad); x,y=r.uniform(-a*.4,W+a*.4),r.uniform(0,H)
        if all((x-q)**2+min(abs(y-w),H-abs(y-w))**2>((a+e)*gap)**2 for q,w,e in P): P.append((x,y,a))
    for x,y,a in sorted(P,key=lambda p:p[1]):
        R=int(a*1.75)+8; yy,xx=np.mgrid[-R:R+1,-R:R+1].astype(np.float32); t=r.uniform(0,3.14); q=r.uniform(.68,.98); u=xx*math.cos(t)+yy*math.sin(t); v=(-xx*math.sin(t)+yy*math.cos(t))/q; an=np.arctan2(v,u); p=box
        j=1 if box<3 else .42; wob=1+j*(.07*np.sin(an*3+r.uniform(0,6))+.045*np.sin(an*5+r.uniform(0,6))); d=((np.abs(u)/a)**p+(np.abs(v)/a)**p)**(1/p)/wob; h=np.clip(1-d**(2.2 if box<3 else 3.4),0,1)**.5*a*(.62 if box<3 else .42)
        tex=G(r.standard_normal(h.shape),max(1.4,a*.16)); tex/=tex.std(); h=h+tex*a*.010; gy,gx=np.gradient(G(h,1)); N=np.stack([-gx,-gy,np.ones_like(h)],-1); N/=np.linalg.norm(N,axis=-1,keepdims=True); l=np.clip(N@L,0,1); rgb=ramp(.10+.86*l+tex*.022,pal)
        ve=G(r.standard_normal(h.shape),max(2,a*.22)); ve/=ve.std(); m=np.clip((1-d)*a/(1.6 if box<3 else 5),0,1)*soft; vv=(np.clip(ve*.5-.1,0,1)*veil)[...,None]; rgb=rgb*(1-vv)+np.array(tone)*np.array([.97,.90,.76])*vv; sh=np.roll(G(np.clip((1-d)*a/2,0,1),max(2,a*.12)),(int(a*.16)+2,int(a*.10)+1),(0,1))*.42
        Y=(int(y)+np.arange(-R,R+1))%H; X=int(x)+np.arange(-R,R+1); ok=(X>=0)&(X<W); I=np.ix_(Y,X[ok]); w=b[I]; w=w*(1-sh[:,ok,None]*np.array([.55,.72,.85])); b[I]=w*(1-m[:,ok,None])+rgb[:,ok]*m[:,ok,None]
    Image.fromarray((np.clip(b,0,1)*255).astype(np.uint8)).save(f'mash{k}.jpg',quality=84); return len(P)
Z1=[(0,'#a97f48'),(.35,'#d3ac6c'),(.6,'#ebcf96'),(.82,'#f8e6bd'),(1,'#fff6dc')]; Z2=[(0,'#8a6230'),(.35,'#bd9150'),(.6,'#dcb876'),(.82,'#f0d69e'),(1,'#fbedc8')]; Z3=[(0,'#8a6430'),(.35,'#b98f4c'),(.6,'#d8b566'),(.82,'#ecd18a'),(1,'#f8e8b4')]
if __name__=='__main__':
    print(zone(1,520,(6,13),(.955,.925,.87),Z1,2.2,1.25,.86,1),zone(2,210,(17,34),(.90,.84,.75),Z2,2.5,1.10,.84,2),zone(3,120,(44,82),(.83,.75,.62),Z3,4.4,.94,.80,3,.55))
    o=Image.new('RGB',(1640,720)); 
    for i,n in enumerate(('mash_soft','mash1','mash2','mash3')): o.paste(Image.open(n+'.jpg').crop((0,0,800,1400)).resize((400,696)),(i*410,0))
    o.save('/tmp/z.png')
