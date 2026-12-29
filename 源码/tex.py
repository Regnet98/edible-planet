# 用高度图加光照来"画"地层：先堆出起伏，再打光、上油光
import numpy as np, math
from scipy.ndimage import gaussian_filter as G, distance_transform_edt as edt
from PIL import Image
W,H=800,1400
Y,X=np.mgrid[0:H,0:W].astype(np.float32)
hexc=lambda c:np.array([int(c[i:i+2],16) for i in(1,3,5)],np.float32)/255
def noise(r,s): n=G(r.standard_normal((H,W)).astype(np.float32),s); return n/n.std()
def ramp(v,st):
    v=np.clip(v,0,1); xs=[a for a,_ in st]; cs=np.array([hexc(c) for _,c in st]); return np.stack([np.interp(v,xs,cs[:,i]) for i in range(3)],-1).astype(np.float32)
def light(h,k=1):
    gy,gx=np.gradient(h); n=np.stack([-gx*k,-gy*k,np.ones_like(h)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True)
    L=np.array([-.52,-.62,.59]); L/=np.linalg.norm(L); hv=L+np.array([0,0,1]); hv/=np.linalg.norm(hv)
    return n@L,np.clip(n@hv,0,1)
def occl(h,s,a): # 低处更暗，加一点右下投影
    b=G(h,s); sh=np.roll(np.roll(G(h,s*.4),int(s*.7),0),int(s*.5),1); return np.clip(1-a*np.clip(b-h,0,None)-a*.8*np.clip(sh-h,0,None),.35,1)
P=[(2*(196+46*math.sin((196+i*7-180)/105)+12*math.sin((196+i*7)/29)),2*(196+i*7),2*(33+2.2*math.sin(i*.42))) for i in range(84)]
inside=np.zeros((H,W),bool)
for x,y,r in P: inside|=(X-x)**2+(Y-y)**2<r*r
D=edt(~inside)-edt(inside)          # 外正内负
def lip(h,a,w=16): # 挖开时挤出来的边
    return h+a*np.exp(-((D-w*.9)/(w*.62))**2)
inside=G(inside.astype(np.float32),5)>.5; D=G((edt(~inside)-edt(inside)).astype(np.float32),2.5)
def sauce(rgb,dark,mid,hi,seed,tint=(.86,.72,.6),fill=.0):
    """挖开的凹槽：槽壁还是这道菜本身，底下积着一汪汪酱汁"""
    r=np.random.default_rng(seed); q=np.clip(-D,0,None); t=np.clip(q/34,0,1); hh=-34*t*t*(3-2*t); d,_=light(G(hh,2),.8)
    base=G(rgb,(3,3,0))*.6+rgb*.4; dd=np.clip(d/.75,0,1)[...,None]; inn=base*(np.array([.60,.36,.27])*(1-dd)+np.array(tint)*1.12*dd)
    m=np.clip(q/2.2,0,1)[...,None]; out=rgb*(1-m)+inn*m
    # 酱汁
    lv=np.where(q>9,q-(34-fill)-noise(r,24)*7-noise(r,52)*15,-9); lv=G(lv,2.2); pm=np.clip(lv/2.4,0,1); pm=pm*pm*(3-2*pm); e=np.clip(lv,0,None)
    ph=9*(1-np.exp(-e/6))+noise(r,34)*4.2+noise(r,12)*.5; pd,ps=light(G(ph,2),1.1)
    c=ramp(.22+.62*np.clip(pd,0,1)+.2*np.exp(-e/7),[(0,dark),(.55,mid),(1,hi)])+(np.clip((ps-.975)/.025,0,1)**1.6*.8)[...,None]*np.array([1,.95,.88])
    sh=np.clip(G((lv>0).astype(np.float32),6),0,1)[...,None]; out=out*(1-.3*sh*m)
    return out*(1-pm[...,None]*.94)+c*pm[...,None]*.94
from scipy.ndimage import uniform_filter as UF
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
def save(rgb,n):
    if 'mash' in n: rgb=rgb*.6+paint(np.pad(rgb,((12,12),(12,12),(0,0)),'edge'),5)[12:-12,12:-12]*.4
    Image.fromarray((np.clip(rgb,0,1)*255).astype(np.uint8)).save(n,quality=88)
def mash():
    r=np.random.default_rng(8); h=noise(r,30)*6
    for i in range(130):
        cx,cy=r.uniform(-60,W+60),r.uniform(-60,H+60); R=r.uniform(50,150); a0=r.uniform(0,6.28); sp=r.uniform(.7,1.5); w=r.uniform(17,30)
        dx,dy=X-cx,Y-cy; rr=np.hypot(dx,dy); an=np.abs((np.arctan2(dy,dx)-a0+np.pi)%(2*np.pi)-np.pi); t=np.clip((sp-an)/.45,0,1); t=t*t*(3-2*t); d=(rr-R)/w
        prof=-13*np.exp(-d**2*1.3)+13*np.exp(-((d-1.45)/.55)**2)+7*np.exp(-((d+1.4)/.5)**2)+.8*np.sin(d*9)*np.exp(-d**2)
        m=t*np.clip(2.3-np.abs(d),0,1); h=h*(1-m*.86)+(prof+h*.2)*m
    h=G(h,2.6)+noise(r,8)*.55; h=lip(h,11,20)
    d,s=light(h,.62); o=occl(h,16,.028)
    c=ramp(.12+.95*np.clip(d,0,1)*o,[(0,'#b9805a'),(.36,'#dfb58a'),(.6,'#f3dcb4'),(.82,'#fdf1d8'),(1,'#fffcf2')]); c+=(np.clip((s-.955)/.045,0,1)**2*.22)[...,None]
    # 融化的黄油，积在凹槽里
    z=noise(r,75); lev=np.percentile(h,20)+z*5-2.2; q=G(np.clip(lev-h,0,None)*(D>18),1.6); m=np.clip(q/1.6,0,1); m=m*m*(3-2*m)
    bh=G(lev,3)+noise(r,20)*1.2-6*np.exp(-q/1.2); bd,bs=light(np.where(q>.05,bh,h),.8)
    b=ramp(.35+np.clip(q/11,0,1)*.6,[(0,'#ffe08a'),(.5,'#f7b93a'),(1,'#dd8a1c')]); b*=(.86+.2*bd)[...,None]; b+=(np.clip((bs-.965)/.035,0,1)**2*.9)[...,None]
    c=c*(1-m[...,None]*.88)+b*m[...,None]*.88
    c=bits(c,r,70,[('#6fa548',),('#86b856',),('#a3cc6c',)],5,(8,15)); 
    for _ in range(80):
        x,y,q_=r.uniform(0,W),r.uniform(0,H),r.uniform(1.1,2.6); a=np.clip(q_+.6-np.hypot(X[int(max(0,y-5)):int(y+6),int(max(0,x-5)):int(x+6)]-x,Y[int(max(0,y-5)):int(y+6),int(max(0,x-5)):int(x+6)]-y),0,1)[...,None]*.75
        sl=np.s_[int(max(0,y-5)):int(y+6),int(max(0,x-5)):int(x+6)]; c[sl]=c[sl]*(1-a)+hexc('#4a2c22')*a
    return sauce(c,'#6a2c14','#a5521f','#dd8a3c',3,(.93,.76,.58))
def bits(c,r,n,cols,w,ln): # 小葱花：一小段圆柱
    for _ in range(n):
        x,y,a,l=r.uniform(0,W),r.uniform(0,H),r.uniform(0,3.14),r.uniform(*ln)
        x0,x1,y0,y1=[int(v) for v in(max(0,x-28),min(W,x+28),max(0,y-28),min(H,y+28))]; xx,yy=X[y0:y1,x0:x1]-x,Y[y0:y1,x0:x1]-y
        for sx,sy,sd in((4,6,1),(0,0,0)):
            u=(xx-sx)*math.cos(a)+(yy-sy)*math.sin(a); v=-(xx-sx)*math.sin(a)+(yy-sy)*math.cos(a); d=np.hypot(np.clip(np.abs(u)-l,0,None),v)
            m=np.clip((w-d)/(3 if sd else 1.2),0,1)[...,None]
            if sd: c[y0:y1,x0:x1]*=1-m*.4
            else:
                nx,ny=-v/w*math.sin(a),v/w*math.cos(a); L=np.clip(.62-.55*nx-.6*ny,.25,1.15)[...,None]; k=hexc(cols[r.integers(len(cols))][0]); c[y0:y1,x0:x1]=c[y0:y1,x0:x1]*(1-m)+(k*L+np.clip(L-1.02,0,1)*2)*m
    return c
def cabbage():
    r=np.random.default_rng(5); h=np.full((H,W),-14,np.float32)+noise(r,30)*2; c=np.tile(hexc('#6b1638'),(H,W,1)).astype(np.float32)
    pal=['#9c2355','#b23566','#841c50','#c4517f','#a42a4c','#751a4c']; flow=noise(r,130)
    for i in range(760):
        x,y=r.uniform(-40,W+40),r.uniform(-40,H+40); a=flow[int(np.clip(y,0,H-1)),int(np.clip(x,0,W-1))]*.8+r.normal(0,.3); l=r.uniform(70,170); w=r.uniform(9,19); k=r.uniform(-.0045,.0045); wav=r.uniform(0,6); wa=r.uniform(0,4)
        q=l+20; x0,x1,y0,y1=int(max(0,x-q)),int(min(W,x+q)),int(max(0,y-q)),int(min(H,y+q))
        if x1<=x0 or y1<=y0: continue
        xx,yy=X[y0:y1,x0:x1]-x,Y[y0:y1,x0:x1]-y; u=xx*math.cos(a)+yy*math.sin(a); v=-xx*math.sin(a)+yy*math.cos(a)-k*u*u-wa*np.sin(u/22+wav); ww=w*np.sqrt(np.clip(1-(u/l)**4,0,1))+.01
        t=v/ww; ins=(np.abs(t)<1)&(np.abs(u)<l); z=i*.022+w*.5*np.sqrt(np.clip(1-t*t,0,1))+r.uniform(-1,2); b=ins&(z>h[y0:y1,x0:x1])
        col=hexc(pal[r.integers(6)])*r.uniform(.85,1.12); e=np.clip((np.abs(t+.15)-.62)/.3,0,1)[...,None]*.3; cc=col*(1-e)+hexc('#efb3c6')*e; cc=cc*(1+.07*np.sin(u/5+t*2))[...,None]
        h[y0:y1,x0:x1]=np.where(b,z,h[y0:y1,x0:x1]); c[y0:y1,x0:x1]=np.where(b[...,None],cc,c[y0:y1,x0:x1])
    h2=lip(G(h,2.2),9); d,s=light(h2,.6); o=occl(h2,10,.035); lo=.5+.8*np.clip(d,0,1)
    c=G(c,(1.6,1.6,0))*(lo*o)[...,None]*np.array([1.12,1.02,1.0]); c=c*.8+hexc('#9a2c57')*.2; c+=(np.clip((s-.95)/.05,0,1)**2*.38*o)[...,None]*np.array([1,.84,.86])
    c=(c*.6+G(c,(5,5,0))*.4)*.62+hexc('#7d2148')*.33
    return sauce(c,'#3a0618','#7d1230','#c2405a',4,(.72,.55,.62))
def cake():
    r=np.random.default_rng(6); n1,n2,n3=noise(r,5),noise(r,2.4),noise(r,13); h=n1*1.5+noise(r,8)*2.2+n3*2.6; pit=np.clip(noise(r,4.5)-1.7,0,1.2); pit+=np.clip(noise(r,8)-1.75,0,1.3); h-=pit*8; h=G(h,1.3)
    ycs=[(330,60),(1010,66)]; wob=lambda k:14*np.sin(X/95+k)+8*np.sin(X/41+k*2); cr=np.full((H,W),-1e3,np.float32); sa=cr.copy()
    for i,(yc,hw) in enumerate(ycs):
        cr=np.maximum(cr,hw-np.abs(Y-yc-wob(i))); sa=np.maximum(sa,26-np.abs(Y-yc-hw-20-wob(i)-5*np.sin(X/23)))
    h=lip(h,12); d,s=light(h,.6); o=occl(h,9,.03); c=ramp((.12+.88*np.clip(d,0,1))*o-pit*.12,[(0,'#2c100e'),(.35,'#52271d'),(.62,'#74402c'),(.85,'#94583b'),(1,'#b67b52')])
    # 樱桃酱
    m=np.clip(sa/4+.5,0,1); sh=np.sqrt(np.clip(sa,0,26))*3.2+noise(r,12)*1.2; ch=[]
    for i,(yc,hw) in enumerate(ycs):
        for x in range(30,W+40,92): 
            xx=x+r.uniform(-20,20); ch.append((xx,yc+hw+16+14*math.sin(xx/95+i)+8*math.sin(xx/41+i*2)+r.uniform(-4,6),r.uniform(19,25)))
    d,s=light(G(sh,2),.6); a=ramp(.2+.7*d,[(0,'#3a0411'),(.6,'#8f1029'),(1,'#d2304a')])+(np.clip((s-.95)/.05,0,1)**2*.7)[...,None]; c=c*(1-m[...,None])+a*m[...,None]
    # 奶油
    m=np.clip(cr/4+.5,0,1); hh=np.sqrt(np.clip(cr,0,30))*4.2+noise(r,24)*3+noise(r,9)*.8+3*np.sin(Y/9+X/60+noise(r,50)*2); hh=lip(G(hh,2.5),12); d,s=light(hh,.5)
    a=ramp(.1+.98*np.clip(d,0,1),[(0,'#b98a86'),(.4,'#e6c6b8'),(.7,'#fbeddd'),(1,'#fffdf8')])+(np.clip((s-.96)/.04,0,1)**2*.2)[...,None]; under=np.clip(1-np.clip(G((cr>0).astype(np.float32),9)-(cr>0),0,1)*.9,0,1)
    c*=under[...,None]; c=c*(1-m[...,None])+a*m[...,None]
    for x,y,R in ch: # 半埋的樱桃
        q=int(R+12); x0,x1,y0,y1=int(max(0,x-q)),int(min(W,x+q)),int(max(0,y-q)),int(min(H,y+q))
        if x1<=x0: continue
        nx,ny=(X[y0:y1,x0:x1]-x)/R,(Y[y0:y1,x0:x1]-y)/R; rr=np.hypot(nx,ny); c[y0:y1,x0:x1]*=1-.45*np.clip(1.28-np.hypot(nx-.1,ny-.16),0,.4)[...,None]/.4
        nz=np.sqrt(np.clip(1-rr**2,0,1)); L=np.clip(-.52*nx-.62*ny+.59*nz,0,1); col=ramp(.08+.85*L+.22*np.clip(ny,0,1)*rr,[(0,'#2b020d'),(.5,'#7d0a24'),(.85,'#c5203c'),(1,'#ee6170')])+(np.clip(1-np.hypot(nx+.34,(ny+.42)*1.3)/.2,0,1)**.8*.95)[...,None]; mm=np.clip((1-rr)*R/1.4,0,1)[...,None]; c[y0:y1,x0:x1]=c[y0:y1,x0:x1]*(1-mm)+col*mm
    return sauce(c,'#4a0615','#9c1430','#e04a5c',7,(.66,.52,.52))
if __name__=='__main__':
    for n,f in(('mash',mash),('cabbage',cabbage),('cake',cake)): save(f(),n+'.jpg')
    o=Image.new('RGB',(2400,1400)); [o.paste(Image.open(n+'.jpg'),(i*800,0)) for i,n in enumerate(('mash','cabbage','cake'))]; o.resize((1800,1050)).save('/tmp/t.png')
