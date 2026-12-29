# 两种新地层：烤焦层（800 米以下）、酸菜层（神秘层）。上下能接起来
import numpy as np, cv2, math
from scipy.ndimage import gaussian_filter as G
from zones import hexc, ramp
W,H=cv2.imread('mash3.jpg').shape[1::-1]
def noise(r,sg): n=G(r.standard_normal((H,W)).astype(np.float32),sg,mode='wrap'); return n/n.std()
def save(n,b): cv2.imwrite(n,(np.clip(b,0,1)*255).astype(np.uint8)[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,84])
def sour():
    r=np.random.default_rng(5); v=.42+.10*noise(r,40)+.05*noise(r,8); PAL=[(0,'#8d8136'),(.3,'#b9ad58'),(.55,'#d9cf86'),(.8,'#efe8b4'),(1,'#fbf8dc')]; b=ramp(v,PAL)*.86
    for i in range(620):
        x,y=r.uniform(-40,W+40),r.uniform(0,H); t=r.uniform(0,6.3); L=r.uniform(90,230); k=r.uniform(-.011,.011); w=int(r.uniform(9,19)); P=[]
        for q in range(26): P.append((x,y)); x+=math.cos(t)*L/25; y+=math.sin(t)*L/25; t+=k*L/25
        m=np.zeros((H,W),np.uint8); lo=np.zeros_like(m); hi=np.zeros_like(m); P=np.array(P)
        for o in(-H,0,H):
            z=(P+[0,o]).astype(np.int32)
            if z[:,1].max()<-30 or z[:,1].min()>H+30: continue
            cv2.polylines(lo,[z+[5,8]],0,255,w+4,cv2.LINE_AA); cv2.polylines(m,[z],0,255,w,cv2.LINE_AA); cv2.polylines(hi,[z-[max(1,w//6),max(1,w//5)]],0,255,max(2,w//3),cv2.LINE_AA)
        ys=np.nonzero(lo.any(1)|m.any(1))[0]; 
        if not len(ys): continue
        f=lambda a:(cv2.GaussianBlur(a,(0,0),2.2).astype(np.float32)/255)[...,None]; tone=ramp(np.float32([r.uniform(.42,.72)]),PAL)[0]; a=.62+.38*i/620
        b=b*(1-f(lo)*.30*a); q=(cv2.GaussianBlur(m,(0,0),.9).astype(np.float32)/255)[...,None]*.88; b=b*(1-q)+tone*q; b=b+(np.array([1,.99,.86])-b)*f(hi)*.42
    for _ in range(26): # 杜松子和香菜籽
        x,y,R=r.uniform(20,W-20),r.uniform(20,H-20),r.uniform(8,13); c=np.array([.27,.22,.42]) if r.random()<.55 else np.array([.55,.36,.16]); yy,xx=np.mgrid[0:H,0:W][:, max(0,int(y-30)):int(y+30), max(0,int(x-30)):int(x+30)]; d=np.hypot(xx-x,yy-y); q=np.clip(R-d,0,1)[...,None]; l=np.clip(1-np.hypot(xx-x+R*.35,yy-y+R*.4)/R,0,1)[...,None]; z=b[yy[0,0]:yy[-1,0]+1,xx[0,0]:xx[0,-1]+1]; z[:]=z*(1-q)+(c+l*.55)*q
    b=b*(1-.0)+.0; q=G(b,(26,26,0),mode='wrap'); save('mash_s.jpg',(b*.52+q*.48)*.80+.20*np.array([1,.97,.78]))
def burnt():
    r=np.random.default_rng(9); b=cv2.imread('mash3.jpg')[...,::-1].astype(np.float32)/255; l=b@np.array([.3,.55,.15],np.float32); l=(l-l.min())/np.ptp(l); n=noise(r,26); f=noise(r,3)
    v=np.clip(l*.60+.05+.06*n+.035*f,0,1); c=ramp(v,[(0,'#120604'),(.25,'#2a120b'),(.45,'#4a2415'),(.62,'#6e3a20'),(.8,'#9a5a30'),(1,'#d08a4c')])
    k=np.abs(noise(r,30)+.35*noise(r,9)); hot=np.clip(1-k/.055,0,1)*np.clip(noise(r,60)*.9+.35,0,1); hot=G(hot,1.2,mode='wrap'); gl=G(hot,13,mode='wrap')*2.0
    c=c+gl[...,None]*np.array([.55,.15,.03]); c=c*(1-np.clip(hot*1.3,0,1)[...,None])+ramp(np.clip(hot*1.2,0,1),[(0,'#7a1a06'),(.5,'#f05a14'),(1,'#ffc25a')])*np.clip(hot*1.3,0,1)[...,None]; save('mash_b.jpg',c)
if __name__=='__main__':
    sour(); burnt(); a=[cv2.resize(cv2.imread(n),(400,696)) for n in('mash_s.jpg','mash_b.jpg')]; cv2.imwrite('/tmp/z.png',np.hstack(a))
