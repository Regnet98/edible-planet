import sys; sys.path.insert(0,'.')
from bl import *
def plate():
    prof=[(0,.10),(1.6,.10),(3.2,.10),(3.45,.12),(3.62,.20),(3.80,.33),(4.0,.42),(4.6,.55),(5.2,.68),(5.62,.76),(5.72,.77),(5.78,.74),(5.76,.68),(5.4,.56),(4.2,.24),(3.7,.06),(2.4,0),(0,0)]
    P=smoothline(np.array([(a,b,0) for a,b in prof]),260)[:,:2]; r=P[:,0]; C=np.tile(hexc('#f4eee2'),(260,240,1)); top=np.arange(260)<175
    for r0,w,c,k in((5.60,.075,'#9a5a28',.95),(5.30,.030,'#9a5a28',.8),(3.92,.018,'#b08a68',.45)): m=np.exp(-((r-r0)/w)**4)*top; C=mix(C,hexc(c),(m*k)[:,None].repeat(240,1))
    lathe(P,240,C=C,mat=mat('pl',rough=.22,coat=.5,spec=.5),idc=1,name='plate',)
def sausage(P,r0,seed,slits=6,flip=1,cut=False,char=1.):
    n,nv=420,150; path=smoothline(P,n); u=np.linspace(0,1,n); L=np.linalg.norm(np.diff(path,axis=0),axis=1).sum(); d=np.minimum(u,1-u)*L if not cut else (1-u)*L; e=np.clip(d/(r0*1.05),0,1); rad=r0*np.sqrt(np.clip(1-(1-e)**2.3,0.0004,1))*(1+.05*np.sin(u*9+seed)+.03*np.sin(u*21+seed)); V,D,v=tube(path,rad,nv)
    ang=(v-np.pi/2+np.pi)%(2*np.pi)-np.pi       # 0 = 正上方
    nz=noise(V,1.1,4,seed); fine=noise(V,5,3,seed+1); wr=noise(V*np.array([1,1,1]),14,2,seed+2)
    s=np.zeros((n,nv)); lip=np.zeros((n,nv))
    for i in range(slits):
        c=(i+.8)/(slits+.7); x=(u[:,None]-c)*L*.96+ang[None,:]*r0*.85*flip; w=.115*np.sqrt(np.clip(1-(np.abs(ang[None,:]-.05)/.92)**2,0,1))+1e-4; s=np.maximum(s,np.exp(-(x/w)**2)*(np.abs(ang[None,:])<.95)); lip=np.maximum(lip,np.exp(-((np.abs(x)-w*1.55)/.06)**2)*(np.abs(ang[None,:])<.95)*(w>.03))
    # 两头扎起来的褶
    ends=np.exp(-(d/(r0*.55))**2)[:,None]; pl=np.cos(v*11)[None,:]*ends*.05
    V=V+D*(nz*.028+fine*.012+wr*.004-s*.10+lip*.035+pl)[...,None]
    base=mix(hexc('#a63c12'),hexc('#c9641f'),.5+nz*.7); base=mix(base,hexc('#d98a45'),np.clip(-np.cos(ang)[None,:]*.7+.05+nz*.25,0,1)*.75)   # 底下颜色浅
    ch=np.clip(nz*1.2+fine*.55+np.cos(ang)[None,:]*.85-.52,0,1)*char; base=mix(base,hexc('#5e1a0a'),np.clip(ch*1.5,0,.88)); base=mix(base,hexc('#250904'),np.clip((ch-.42)*2.4,0,.85)); base=mix(base,hexc('#4a1408'),lip*.65); base=mix(base,hexc('#e6a06a'),np.clip(s*1.5-.25,0,1)*.95); base=mix(base,hexc('#7a2a12'),ends*np.clip(np.cos(v*11)[None,:],0,1)*.6)
    M=mat('sa%d'%seed,rough=.26,coat=.55,sss=.10,sssr=(1,.25,.1),sc=.12); grid(V,base,closev=True,mat=M,idc=10+seed,name='saus')
    if cut: # 切面：粉色的肉、白色的脂肪粒
        T=path[0]-path[2]; T/=np.linalg.norm(T); k=60; rr=np.linspace(0,1,k); c=path[0]; ring=V[0]-c; Q=c+ring[None]*rr[:,None,None]+T*(.05*(1-rr[:,None,None]**4)); q=noise(Q,9,3,3); g=noise(Q,3.2,3,5); Q=Q+T*(q[...,None]*.03); col=mix(hexc('#d8806a'),hexc('#e8a48c'),.5+g*.8); col=mix(col,hexc('#f8dccb'),np.clip((q-.42)*5,0,1)); col=mix(col,hexc('#a83e30'),np.clip((-q-.5)*4,0,.7)); col=mix(col,hexc('#8a3018'),np.clip((rr-.93)/.05,0,1)[:,None]*np.ones((1,nv))); grid(Q,col,closev=True,mat=mat('cut',rough=.4,coat=.25,sss=.25,sc=.15),idc=30,name='cut')
def ribbons(cx,cy,rx,ry,H,N,seed=3):
    r=np.random.default_rng(seed); Vs=[];Fs=[];Cs=[];o=0; h=lambda x,y:H*np.clip(1-((x-cx)/rx)**2-((y-cy)/ry)**2,0,1)**.62*(1+.16*np.sin(x*2.3+1)*np.cos(y*2.1))+.14
    for i in range(N):
        a,q=r.uniform(0,6.283),np.sqrt(r.uniform(0,1))*r.uniform(.9,1.10); x,y=cx+rx*q*math.cos(a),cy+ry*q*math.sin(a); th=r.uniform(0,6.283); n=16; ln=r.uniform(1.0,2.5)*(1-.35*q); cur=r.normal(0,1.5); w=r.uniform(.075,.155); lift=r.uniform(-.10,.22); t=np.linspace(-.5,.5,n); ph=th+cur*t+.5*np.sin(t*r.uniform(4,10)+r.uniform(0,6)); X=x+np.cumsum(np.cos(ph))*ln/n; Y=y+np.cumsum(np.sin(ph))*ln/n; X-=X.mean()-x; Y-=Y.mean()-y; Z=h(X,Y)+lift+.07*np.sin(t*r.uniform(5,14)+r.uniform(0,6)); Z=np.maximum(Z,.16+r.uniform(0,.05)); tw=r.normal(0,.7)+r.normal(0,1.6)*t; nx,ny=-np.sin(ph),np.cos(ph); ww=w*(1-np.abs(t*2)**4*.75)
        P=np.stack([X,Y,Z],-1); S=np.stack([nx*np.cos(tw),ny*np.cos(tw),np.sin(tw)],-1); up=np.cross(np.gradient(P,axis=0),S); up/=np.linalg.norm(up,axis=1,keepdims=True)+1e-6
        rows=np.stack([P-S*ww[:,None],P+up*.022,P+S*ww[:,None],P-up*.012],1); Vs.append(rows.reshape(-1,3)); c=mix(hexc('#f3dc92'),hexc('#fff8d8'),r.uniform(0,1)); c=mix(c,hexc('#dba84a'),r.uniform(0,.6)**2*1.5); Cs.append(np.tile(c,(n*4,1))*(.88+.12*np.sin(t*9+i))[:,None].repeat(4,0).reshape(-1,1))
        k,m=np.meshgrid(np.arange(n-1),np.arange(4),indexing='ij'); Fs.append((o+np.stack([k*4+m,(k+1)*4+m,(k+1)*4+(m+1)%4,k*4+(m+1)%4],-1)).reshape(-1,4)); o+=n*4
    mesh('kraut',np.concatenate(Vs),np.concatenate(Fs),np.concatenate(Cs),mat('kr',rough=.42,coat=.25,emit='#f0cc70',estr=.24),idc=40)
    a=np.linspace(0,2*np.pi,60,endpoint=False); q=np.linspace(0,1,24); X=cx+rx*.93*q[:,None]*np.cos(a); Y=cy+ry*.93*q[:,None]*np.sin(a); grid(np.stack([X,Y,h(X,Y)-.16],-1),np.tile(hexc('#a8752a'),(24,60,1)),closev=True,mat=mat('kb',rough=.6),idc=40)
    for i in range(16): a,q=r.uniform(0,6.28),r.uniform(0,.85); x,y=cx+rx*q*math.cos(a),cy+ry*q*math.sin(a); blob((x,y,h(x,y)+.09),(.045,.10,.04),'#4a2a14',i,41,rough=.5,rot=r.uniform(0,3))        # 葛缕子
    for i in range(7): a,q=r.uniform(0,6.28),r.uniform(.1,.85); x,y=cx+rx*q*math.cos(a),cy+ry*q*math.sin(a); blob((x,y,h(x,y)+.12),(.17,.13,.09),'#b8452a',i+20,42,rough=.3,rot=r.uniform(0,3),n=.35)   # 培根丁
def blob(c,s,col,seed,idc,rough=.4,rot=0,n=.12,res=26,col2=None,flat=False,coat=.3,sss=.1,pw=1.):
    t=np.linspace(0,np.pi,res); a=np.linspace(0,2*np.pi,res*2,endpoint=False); D=np.stack([np.sin(t)[:,None]*np.cos(a),np.sin(t)[:,None]*np.sin(a),np.cos(t)[:,None]*np.ones_like(a)],-1); D=np.sign(D)*np.abs(D)**pw if pw!=1 else D; q=noise(D*1.0+seed,1.4,3,seed); f=noise(D*1.0+seed,6,3,seed+1); P=D*(1+n*q+n*.25*f)[...,None]*np.array(s); cr,sr=math.cos(rot),math.sin(rot); P=np.stack([P[...,0]*cr-P[...,1]*sr,P[...,0]*sr+P[...,1]*cr,P[...,2]],-1)+np.array(c); C=mix(hexc(col),hexc(col2 or col)*(1 if col2 else .55),np.clip(.35+q*.8+f*.4,0,1)); return grid(P,C,closev=True,mat=mat('b',rough=rough,coat=coat,sss=sss,sc=.1),idc=idc,name='blob')
def pool(cx,cy,rx,ry,col,seed,idc,h=.09,wob=.16,z=.10):
    a=np.linspace(0,2*np.pi,200,endpoint=False); q=np.linspace(0,1,50); w=1+wob*np.sin(a*3+seed)+wob*.6*np.sin(a*5+seed*2)+wob*.3*np.sin(a*9+seed); X=cx+rx*w*q[:,None]*np.cos(a); Y=cy+ry*w*q[:,None]*np.sin(a); H=h*np.clip(1-q**7,0,1)[:,None]**.5*np.ones_like(a); P=np.stack([X,Y,z+H],-1); n=noise(P,1.3,3,seed); P[...,2]+=n*.02*(1-q[:,None]**6); C=mix(hexc(col),hexc(col)*.45,np.clip(.4+n+.5*q[:,None]**8,0,1)); grid(P,C,closev=True,mat=mat('po',rough=.10,coat=.8,sss=.05),idc=idc,name='pool')
def mustard(x,y,z,seed=9):
    blob((x,y,z),(.78,.66,.42),'#c98a1e',seed,50,rough=.35,n=.22,col2='#a8650e',res=60,coat=.6)
    r=np.random.default_rng(2); Vs=[];Fs=[];Cs=[];o=0; t=np.linspace(0,np.pi,7); a=np.linspace(0,2*np.pi,9,endpoint=False); D=np.stack([np.sin(t)[:,None]*np.cos(a),np.sin(t)[:,None]*np.sin(a),np.cos(t)[:,None]*np.ones_like(a)],-1).reshape(-1,3); k,m=np.meshgrid(np.arange(6),np.arange(9),indexing='ij'); F=np.stack([k*9+m,(k+1)*9+m,(k+1)*9+(m+1)%9,k*9+(m+1)%9],-1).reshape(-1,4)
    for i in range(330): ph,ct=r.uniform(0,6.28),r.uniform(-.1,1); st=math.sqrt(max(0,1-ct*ct)); p=np.array([x+.80*st*math.cos(ph),y+.69*st*math.sin(ph),z+.45*ct])*1.0; s=r.uniform(.045,.07); Vs.append(D*s+p); Fs.append(F+o); o+=63; Cs.append(np.tile(mix(hexc('#e0a83a'),hexc('#6a3a10'),r.uniform(0,1)**1.6),(63,1)))
    mesh('grain',np.concatenate(Vs),np.concatenate(Fs),np.concatenate(Cs),mat('gr',rough=.25,coat=.5),idc=50)
def leaf(c,rot,size,tilt,seed,col='#4f8a2c'):
    # 欧芹的一片小叶：三裂，边上有齿
    n=90; a=np.linspace(-np.pi,np.pi,n,endpoint=False); r=.42+.36*np.abs(np.cos(1.5*a))**.8+.09*np.abs(np.sin(9*a)); r*=np.where(np.abs(a)>2.5,.6,1); q=np.linspace(0,1,10); X=q[:,None]*r*np.cos(a); Y=q[:,None]*r*np.sin(a); Z=.16*np.sin(X*5+seed)*q[:,None]+.12*np.cos(Y*7+seed)*q[:,None]-.16*q[:,None]**2; P=np.stack([X,Y,Z],-1)*size; ct,st=math.cos(tilt),math.sin(tilt); P=np.stack([P[...,0]*ct+P[...,2]*st,P[...,1],-P[...,0]*st+P[...,2]*ct],-1); cr,sr=math.cos(rot),math.sin(rot); P=np.stack([P[...,0]*cr-P[...,1]*sr,P[...,0]*sr+P[...,1]*cr,P[...,2]],-1)+np.array(c); vein=np.exp(-(np.sin(1.5*a+np.pi/2)/.10)**2); C=mix(hexc(col),hexc('#a8c860'),(vein[None,:]*(1-q[:,None])*.8)); C=mix(C,hexc('#234f16'),np.clip(.25+.6*np.sin(a*5+seed)[None,:]*q[:,None],0,1)*.7); grid(P,C,closev=True,mat=mat('lf',rough=.4,sss=.15,sssr=(.4,1,.2),sc=.1),idc=60,name='leaf')
def sprig(x,y,z,rot,k=1.):
    d=np.array([math.cos(rot),math.sin(rot)]); p=smoothline([(x,y,z),(x+d[0]*.5*k,y+d[1]*.5*k,z+.16),(x+d[0]*1.0*k,y+d[1]*1.0*k,z+.24)],30); V,_,_=tube(p,np.full(30,.035),10); grid(V,np.tile(hexc('#6a9a3a'),(30,10,1)),closev=True,mat=mat('st',rough=.5),idc=61)
    for t,o,s,ti in((29,0,.62,.15),(24,.95,.50,.3),(24,-.95,.52,.3),(14,1.2,.40,.35),(15,-1.2,.42,.3)): q=p[t]; a=rot+o; leaf((q[0]+math.cos(a)*.34*k,q[1]+math.sin(a)*.34*k,q[2]+.06),a,s*k,ti,t+o*3)
def potato(x,y,z,s,rot,seed): blob((x,y,z),(s,s*.72,s*.6),'#e6b348',seed,70+seed%5,rough=.35,rot=rot,n=.10,col2='#a8621a',res=50,coat=.4,pw=.72,sss=.2)
def serve():
    plate()
    pool(-2.2,-.45,1.75,2.0,'#7a3a10',2,80)
    for x,y,s_,r_,q in((-3.15,.85,.72,.4,1),(-3.2,-.75,.74,1.4,2),(-2.25,-1.95,.72,2.2,3),(-2.25,1.85,.62,.9,4)): potato(x,y,.52,s_,r_,q)
    ribbons(1.95,.35,2.3,2.35,1.15,900)
    sausage([(-1.75,-1.2,.72),(-1.55,.1,.78),(-.95,1.4,.80),(.0,2.45,.72)],.64,2,slits=3,cut=True,char=.9)
    sausage([(1.35,-3.05,.70),(.1,-2.25,1.12),(-.55,-.7,1.36),(-.45,.95,1.38),(.4,2.45,1.22),(1.6,3.3,.86)],.72,1,slits=5)
    mustard(3.35,2.0,.74); sprig(1.15,1.2,1.72,.45,1.3)
    r=np.random.default_rng(5)
    for i in range(26): a,q=r.uniform(0,6.28),r.uniform(3.2,5.1); leaf((q*math.cos(a),q*math.sin(a),.22+max(0,(q-3.6))*.32),r.uniform(0,6),r.uniform(.07,.14),.1,i)
if __name__=='__main__':
    reset(); serve()
    m=mat('tb','#efd59a',rough=.95); mesh('table',[(-60,-60,-.02),(60,-60,-.02),(60,60,-.02),(-60,60,-.02)],[[0,1,2,3]],mat=m,smooth=False,idc=2)
    cam((0,-17.5,19.5),(0,-.25,.2),lens=74); world('#dfe6f4',.62); light('SUN',(-7,5,9.5),(0,0,0),3.4,'#fff0d6',.12); light('AREA',(-6,8,8),(0,0,.5),420,'#fff6e8',3.5)
    W=int(sys.argv[1]) if len(sys.argv)>1 else 700; render('dish',W,int(W*.86),int(sys.argv[2]) if len(sys.argv)>2 else 40)
