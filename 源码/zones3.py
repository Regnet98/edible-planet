# 芝士层、面包层
from zones2 import *
def lit(h,k): gx=(np.roll(h,-1,1)-np.roll(h,1,1))*k; gy=(np.roll(h,-1,0)-np.roll(h,1,0))*k; n=np.sqrt(gx*gx+gy*gy+1); return np.clip((gx*.52+gy*.60+.61)/n,0,1.2)
def cheese():
    r=np.random.default_rng(3); Y,X=np.mgrid[0:H,0:W].astype(np.float32); h=noise(r,60)*7+noise(r,14)*1.1; col=ramp(.62+.06*noise(r,50),[(0,'#c98a14'),(.4,'#eeb93a'),(.65,'#fbd56a'),(1,'#fff0ae')]); P=[]
    while len(P)<30:
        x,y,a=r.uniform(-20,W+20),r.uniform(0,H),r.choice([18,28,42,64,84],p=[.25,.28,.24,.15,.08])
        if all(math.hypot(x-u,min(abs(y-v),H-abs(y-v)))>(a+b)*1.12+10 for u,v,b in P): P.append((x,y,a))
    sh=np.zeros((H,W),np.float32)
    for x,y,a in P:
        for o in(-H,0,H):
            q=np.hypot((X-x)/a,(Y-y-o)/(a*.86)); 
            if q.min()>1.3: continue
            m=np.clip((1-q)*a/2,0,1); d=np.sqrt(np.clip(1-q*q,0,1)); h-=d*a*.42*m; col=col*(1-m[...,None]*np.array([.12,.26,.52])*(.55+.45*d)[...,None]); rim=np.clip(1-np.abs(q-1.04)*a/5,0,1); h+=rim*2.0
            c=np.clip((-(X-x)/a-(Y-y-o)/a)*.75+.25,0,1)*m; sh=np.maximum(sh,c)
    l=lit(h,.20); c=col*(.56+.72*l)[...,None]*(1-sh*.30)[...,None]; q=G(c,(24,24,0),mode='wrap'); save('mash_c.jpg',(c*.74+q*.26)*.93+.07*np.array([1,.96,.78]))
def bread():
    r=np.random.default_rng(6); Y,X=np.mgrid[0:H,0:W].astype(np.float32); h=noise(r,30)*4+noise(r,5)*1.0+noise(r,2)*.35; n1=noise(r,13); n2=noise(r,6); n3=noise(r,24); hole=np.clip(np.maximum.reduce([n3*1.0-1.35,n1*.9-1.45,n2*.7-1.4])*2.6,0,1); hole=G(hole,1.2,mode='wrap'); h-=hole*11
    c=ramp(.60+.10*noise(r,40)+.05*noise(r,3)-hole*.42,[(0,'#7a4818'),(.3,'#c08a48'),(.55,'#ecc890'),(.78,'#fbe6be'),(1,'#fff8e4')])
    l=lit(G(h,.8,mode='wrap'),.20); c=c*(.54+.76*l)[...,None]; q=G(c,(24,24,0),mode='wrap'); save('mash_r.jpg',(c*.60+q*.40)*.90+.10*np.array([1,.96,.86]))
if __name__=='__main__':
    cheese(); bread(); cv2.imwrite('/tmp/z.png',np.hstack([cv2.resize(cv2.imread(n),(400,696)) for n in('mash_c.jpg','mash_r.jpg')]))
