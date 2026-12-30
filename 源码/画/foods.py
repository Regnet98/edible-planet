# 十九样食材做成菜以后的样子，每样单独一张，同一个角度同一束光，怎么搭都能拼成一盘
import sys; sys.path.insert(0,'.')
from bl import *
from dish import *
Z0=.02
def rotm(P,a): c,s=math.cos(a),math.sin(a); return np.stack([P[...,0]*c-P[...,1]*s,P[...,0]*s+P[...,1]*c,P[...,2]],-1)
def tubeC(path,rad,col,n=300,nv=90,disp=None,rough=.4,coat=.3,sss=.08,flat=1.):
    p=smoothline(path,n); r=np.interp(np.linspace(0,1,n),np.linspace(0,1,len(rad)),rad); V,D,v=tube(p,r,nv); u=np.linspace(0,1,n)[:,None]*np.ones(nv); a=np.broadcast_to((v-np.pi/2+np.pi)%(2*np.pi)-np.pi,u.shape); C,d=col(V,u,a); V=V+D*d[...,None]; V[...,2]=np.where(flat!=1,p[:,None,2]+(V[...,2]-p[:,None,2])*flat,V[...,2]); return grid(V,C,closev=True,mat=mat('tc',rough=rough,coat=coat,sss=sss,sc=.08),idc=NX())
I_=[10]
def NX(): I_[0]+=1; return I_[0]
def scat(P,s,cols,seed,rough=.4): # 一把小颗粒
    r=np.random.default_rng(seed); t=np.linspace(0,np.pi,7); a=np.linspace(0,2*np.pi,9,endpoint=False); D=np.stack([np.sin(t)[:,None]*np.cos(a),np.sin(t)[:,None]*np.sin(a),np.cos(t)[:,None]*np.ones_like(a)],-1).reshape(-1,3); D=np.sign(D)*np.abs(D)**.6; k,m=np.meshgrid(np.arange(6),np.arange(9),indexing='ij'); F=np.stack([k*9+m,(k+1)*9+m,(k+1)*9+(m+1)%9,k*9+(m+1)%9],-1).reshape(-1,4); Vs=[];Fs=[];Cs=[]
    for i,p in enumerate(P): Vs.append(rotm(D*np.array(s)*r.uniform(.7,1.2),r.uniform(0,3))+p); Fs.append(F+i*63); Cs.append(np.tile(hexc(cols[r.integers(len(cols))]),(63,1)))
    mesh('sc',np.concatenate(Vs),np.concatenate(Fs),np.concatenate(Cs),mat('sc',rough=rough,coat=.3),idc=NX())
def crumb(seed,f=7,a=.05): return lambda V:a*noise(V,f,3,seed)
def bread(V,c0,c1,seed,k=.5): q=noise(V,1.3,4,seed); return mix(hexc(c0),hexc(c1),np.clip(k+q*.6,0,1)),q
def pea():
    r=np.random.default_rng(1); P=[]
    for i in range(130): a,q=r.uniform(0,6.28),1.45*math.sqrt(r.uniform(0,1)); h=.85*(1-(q/1.55)**2)**.6 if q<1.55 else 0; P.append((q*math.cos(a),q*math.sin(a)*.95,.2+h*r.uniform(.75,1.)))
    for i,p in enumerate(P): blob(p,(.235,.235,.225),['#86b83a','#74a82e','#9ac84a'][i%3],i%9,20+i,rough=.25,n=.03,col2='#5c9024',res=16,coat=.5,sss=.12)
    pool(0,0,1.6,1.5,'#5a8a2a',2,19,h=.35,z=0); [leaf((.2+.35*math.cos(a),.1+.3*math.sin(a),1.25),a,.5,.35,i,'#4f9a4a') for i,a in enumerate((.3,2.3,4.4))]
def bacon():
    for i in range(4):
        n,m=260,40; t=np.linspace(-1.9,1.9,n)[:,None]; w=np.linspace(-.42,.42,m)[None]; y=(i-1.5)*.72+.10*np.sin(t*2+i); wv=np.sin(t*4.2+i*1.7); X=t+0*w; Y=y+w*(1+.10*np.sin(t*5+i)); Zz=.42+.30*wv+.07*np.sin(w*9+t*3)+i*.03; P=np.stack([X,Y,Zz],-1); q=noise(P,1.2,4,i); s=np.sin((w/.42+.25*np.sin(t*2.1+i)+q*.3)*6.2)+.2; C=mix(hexc('#a8301a'),hexc('#f2c89a'),np.clip(s*2.2-.4,0,1)*.92); C=mix(C,hexc('#6a1c0c'),np.clip((np.abs(w)/.42-.78)*4+q*.7,0,.8)); C=mix(C,hexc('#5a1a0a'),np.clip(wv*.5+q*.4-.35,0,.6)); o=grid(rotm(P,.18+.05*i),C,mat=mat('bc%d'%i,rough=.22,coat=.6),idc=NX()); md=o.modifiers.new('s','SOLIDIFY'); md.thickness=.07
def nur():
    for i in range(5): y=(i-2)*.56; sk=lambda x,yy,z:(x*.96-yy*.28,x*.28+yy*.96,z); sausage([sk(-1.35+.06*i,y-.1,.42),sk(-.4,y+.05,.46),sk(.6,y+.03,.46),sk(1.4-.05*i,y-.12,.42)],.27,i+3,slits=2 if i%2 else 3,char=1.05)
def thu(): sausage([(-1.75,-.75,.62),(-.9,.25,.68),(.3,.95,.68),(1.55,1.05,.60)],.56,2,slits=5,char=.9); sausage([(.65,-.80,.60),(1.2,-.55,.6),(1.75,-.1,.58),(2.05,.35,.52)],.52,4,slits=2,cut=True,char=.9)
def pretzel():
    t=np.linspace(0,1,9); P=[(-.95,-1.30,.62),(-.45,-.55,.72),(.42,.10,.86),(1.35,.62,.50),(1.55,1.25,.44),(.85,1.62,.44),(.0,1.45,.46),(-.85,1.62,.44),(-1.55,1.25,.44),(-1.35,.62,.50),(-.42,.10,.50),(.45,-.55,.74),(.95,-1.30,.62)]; P=[(x*1.08,-y*1.0+.2,z) for x,y,z in P]
    def col(V,u,a): q=noise(V,1.2,4,3); C=mix(hexc('#a04a12'),hexc('#d07a26'),np.clip(.5+q*.6-np.cos(a)*.25,0,1)); m=np.exp(-((u-.5)/.10)**2)*np.exp(-((a-.1)/.55)**2); C=mix(C,hexc('#f6dfb0'),np.clip(m*1.7-.35+q*.15,0,1)); return C,.02*q-.03*m
    tubeC(P,[.17,.20,.24,.32,.42,.46,.50,.46,.42,.32,.24,.20,.17],col,420,rough=.22,coat=.7); r=np.random.default_rng(4); p=smoothline(P,400); scat([p[i]+np.array([r.uniform(-.22,.22),r.uniform(-.22,.22),.30+.12*(120<i<280)]) for i in r.integers(20,380,75)],(.055,.045,.04),['#ffffff','#fff6e6'],1,.3)
def schnitzel():
    n,m=240,300; q=np.linspace(0,1,n)[:,None]; a=np.linspace(0,2*np.pi,m,endpoint=False)[None]; w=1+.12*np.sin(a*2+.6)+.07*np.sin(a*3+2)+.04*np.sin(a*7); X=2.05*w*q*np.cos(a); Y=1.45*w*q*np.sin(a); P=np.stack([X,Y,0*X],-1); b,f,g=noise(P,1.0,3,2),noise(P,4.2,4,3),noise(P,11,2,4); H=(.40+.13*b+.085*f+.035*g)*np.clip(1-q**9,0,1)**.5+.03; C=mix(hexc('#e08a24'),hexc('#f4b850'),np.clip(.5+f*.8,0,1)); C=mix(C,hexc('#9a4a10'),np.clip(-g*.7+b*.4+q**8*.5-.15,0,.75)); grid(np.stack([X,Y,H],-1),C,closev=True,mat=mat('sn',rough=.5,coat=.15,sss=.06,sc=.08),idc=NX())
    lemon(1.15,-.75,.62,.6); sprig(.15,-.35,.66,.2,.9)
def lemon(x,y,z,s):
    t=np.linspace(0,1,30)[:,None]; a=np.linspace(0,2*np.pi,96,endpoint=False)[None]; P=np.stack([t*np.cos(a)*s,t*np.sin(a)*s*.96,.10+0*t*a],-1); seg=np.abs(np.sin(a*4.5)); C=mix(hexc('#ffe04a'),hexc('#fff6c0'),np.clip(1-seg*5,0,1)*(t<.86)); C=mix(C,hexc('#fff6d0'),(t>.82)*1.); C=mix(C,hexc('#f4c010'),(t>.92)*1.); C=mix(C,hexc('#fff6d0'),(t<.10)*1.); P=P+[x,y,z]; P[...,2]+=P[...,1]*.28-y*.28; grid(P,C,closev=True,mat=mat('lm',rough=.2,coat=.6,sss=.2),idc=NX()); lo=P[-1]; Q=np.stack([lo,lo-[0,0,.2]],0); grid(Q,np.tile(hexc('#f2c012'),(2,96,1)),closev=True,mat=mat('lr',rough=.4),idc=NX())
def wedge(ang,R,H,fcol,rnd=.05,ny=60,nz=60): # 一牙：两个切面加圆弧面加顶
    a0,a1=-ang/2,ang/2; z=np.linspace(0,H,nz); r=np.linspace(0,R,ny); out=[]
    for k,a in ((0,a0),(1,a1)): P=np.stack([r[:,None]*np.cos(a)+0*z,r[:,None]*np.sin(a)+0*z,0*r[:,None]+z],-1); out.append((P,'cut'))
    t=np.linspace(a0,a1,ny); out.append((np.stack([R*np.cos(t)[:,None]+0*z,R*np.sin(t)[:,None]+0*z,0*t[:,None]+z],-1),'rim')); out.append((np.stack([r[:,None]*np.cos(t),r[:,None]*np.sin(t),H+0*r[:,None]*t],-1),'top'))
    for P,k in out: P=P-[R*.55,0,0]; P=rotm(P,fcol.rot)+[0,0,Z0+.05]; P,C=fcol(P,k,np.linspace(0,1,P.shape[1])[None]*np.ones((P.shape[0],1)),np.linspace(0,1,P.shape[0])[:,None]*np.ones((1,P.shape[1]))); grid(P,C,mat=mat('wd',rough=fcol.rough,coat=fcol.coat,sss=.15,sc=.08),idc=NX())
def cake():
    def f(P,k,z,r): 
        q=noise(P,2,4,2); g=noise(P,9,3,3); ch=mix(hexc('#4a1e10'),hexc('#2c0e08'),np.clip(.5+g*.8,0,1)); cr=mix(hexc('#fff6e6'),hexc('#f2dcc0'),np.clip(.4+q*.5,0,1)); zz=z+.018*q; lay=((zz>.26)&(zz<.38))|((zz>.60)&(zz<.72))|(zz>.93); jam=((zz>.36)&(zz<.42))|((zz>.70)&(zz<.755)); 
        C=np.where(lay[...,None],cr,ch); C=np.where(jam[...,None],hexc('#a01424'),C)
        if k!='cut': C=mix(cr,hexc('#3a160c'),np.clip((noise(P,14,2,5)-.35)*3,0,1)*(1 if k=='rim' else .8))
        return P+(np.array([0,0,.05])*q[...,None] if k=='top' else 0),C
    f.rot=2.25; f.rough=.45; f.coat=.15; wedge(.80,3.0,1.75,f,ny=120,nz=120); c,s=math.cos(2.25),math.sin(2.25)
    for d,h in((.45,0),(.95,0)): 
        x,y=d*c,d*s; t=np.linspace(0,1,120)
        if d>.6: a=t*3.2*2*np.pi; p=np.stack([x+.42*(1-t)*np.cos(a),y+.42*(1-t)*np.sin(a),1.86+.50*t],-1); V,_,_=tube(p,.17*(1-t*.75)+.01,16); grid(V,np.tile(hexc('#fff8ea'),(120,16,1)),closev=True,mat=mat('wc',rough=.5,sss=.2),idc=NX()); blob((x,y,2.42),(.26,.26,.25),'#b0101c',3,NX(),rough=.10,n=.03,col2='#6a0410',res=40,coat=1); p=smoothline([(x,y,2.6),(x+.08,y,2.95),(x+.28,y,3.2)],20); V,_,_=tube(p,np.full(20,.022),8); grid(V,np.tile(hexc('#5a7a2a'),(20,8,1)),closev=True,mat=mat('sm'),idc=NX())
def knuckle():
    pool(.1,-.2,2.15,1.6,'#6a2a0a',3,18,z=0); n,m=300,360; t=np.linspace(0,np.pi,n)[:,None]; a=np.linspace(0,2*np.pi,m,endpoint=False)[None]; D=np.stack([np.sin(t)*np.cos(a),np.sin(t)*np.sin(a),np.cos(t)+0*a],-1); q,f=noise(D,1.3,3,2),noise(D,5,3,3); sc=np.array([1.62,1.18,1.12]); P=D*sc*(1+.09*q)[...,None]; P[...,0]*=1+.16*np.clip(-D[...,0],0,1); u,v=P[...,0]*2.5+P[...,1]*2.5,P[...,0]*2.5-P[...,1]*2.5+P[...,2]*.4; g=np.minimum(np.abs(u-np.round(u)),np.abs(v-np.round(v))); skin=np.clip((D[...,2]+.12+q*.12)*6,0,1); cr=np.clip(1-g/.13,0,1)*skin; P=P*(1+.035*skin+.02*f-.075*cr)[...,None]; C=mix(hexc('#c05a14'),hexc('#ec9430'),np.clip(.5+f*.7-cr*.4+(.5-g)*.3,0,1)); C=mix(C,hexc('#5a1e08'),cr*.85); C=mix(C,hexc('#7a2c10'),np.clip(q*.9-.25,0,.7)*skin); mt=mix(hexc('#8a3a1c'),hexc('#c4714a'),np.clip(.5+noise(D*[1,1,4],4,3,6),0,1)); C=C*skin[...,None]+mt*(1-skin[...,None]); P=rotm(P,.35)+[0,.1,1.02]; grid(P,C,closev=True,mat=mat('kn',rough=.22,coat=.7,sss=.06,sc=.08),idc=NX())
    def bone(V,u,a): q=noise(V,3,3,1); return mix(hexc('#f6e6c8'),hexc('#d8b88a'),np.clip(.4+q*.6+(u<.3)*.4,0,1)),.02*q
    d=np.array([math.cos(.35),math.sin(.35)]); tubeC([(1.35*d[0],.1+1.35*d[1],1.25),(1.9*d[0],.1+1.9*d[1],1.52),(2.35*d[0],.1+2.35*d[1],1.72)],[.22,.19,.21],bone,90,40,rough=.45); [blob((2.45*d[0]+x,.12+2.45*d[1]+y,1.78+z),(.22,.20,.20),'#f8ead0',i,NX(),rough=.4,res=24,col2='#e0c498') for i,(x,y,z) in enumerate(((0,.14,.06),(.06,-.12,-.04)))]; sprig(-1.0,-1.25,.3,2.9,.75)
def kraut(): ribbons(0,0,1.85,1.65,1.15,950)
def gurke():
    for i in range(8):
        a=i/7; x,y=-1.65+a*2.5,-.35+.75*math.sin(a*2.6); t=np.linspace(0,1,26)[:,None]; p=np.linspace(0,2*np.pi,72,endpoint=False)[None]; r=.56*(1+.03*np.sin(p*5)); P=np.stack([t*r*np.cos(p),t*r*np.sin(p),.09+0*t*p],-1); q=noise(P+i,5,3,i); se=np.clip(np.cos(p*3)*1.4-.5,0,1)*np.exp(-((t-.52)/.16)**2); C=mix(hexc('#c6cf6a'),hexc('#e6e8a4'),np.clip(1-t*1.1+q*.3,0,1)); C=mix(C,hexc('#f4f0c0'),np.clip(se*(.6+q),0,1)*.8); C=mix(C,hexc('#4f7a1e'),(t>.93)*1.); side=np.stack([P[-1],P[-1]*[1.02,1.02,0]+[0,0,-.02]],0); T=np.array([x,y,.18+i*.045]); tl=lambda Q:np.stack([Q[...,0],Q[...,1],Q[...,2]+Q[...,0]*-.42],-1)+T+[0,0,.22]; grid(tl(P),C,closev=True,mat=mat('gk',rough=.16,coat=.7,sss=.2),idc=NX()); grid(tl(side),np.tile(hexc('#4f7a1e'),(2,72,1)),closev=True,mat=mat('gs',rough=.3),idc=NX())
    def col(V,u,a): q=noise(V,2.2,3,2); f=noise(V,6,2,3); return mix(hexc('#5c8a22'),hexc('#8fb43a'),np.clip(.5+q*.6+.25*np.sin(a*7),0,1)),.03*q+.05*np.clip(f-.55,0,1)
    tubeC([(-1.2,1.15,.42),(-.3,1.35,.46),(.7,1.25,.46),(1.5,.85,.42)],[.12,.36,.42,.42,.36,.10],col,200,70,rough=.18,coat=.7)
    sprig(-1.25,-.75,.1,3.6,.55)
def slice_(x,y,z,rot,rx,ry,h,crust,cr0,cr1,seed,holes=.4,tilt=0,seeds=None):
    t=np.linspace(0,1,70)[:,None]; a=np.linspace(0,2*np.pi,140,endpoint=False)[None]; w=1+.05*np.sin(a*2+seed)+.03*np.sin(a*3); e=np.sign(np.cos(a))*np.abs(np.cos(a))**.8; f=np.sign(np.sin(a))*np.abs(np.sin(a))**.8; P=np.stack([t*w*e*rx,t*w*f*ry,h+0*t*a],-1); q=noise(P+seed,3.2,3,seed); g=noise(P+seed,9,2,seed+1); ho=np.clip((q*.7+g*.5-holes)*4,0,1)*(t<.9); P[...,2]+=-.09*ho+.015*g-.05*np.clip((t-.9)/.1,0,1)**2; C=mix(hexc(cr0),hexc(cr1),np.clip(.5+g*.5,0,1)); C=mix(C,hexc(cr1)*.62,ho*.7); C=mix(C,hexc(crust),np.clip((t-.90)*14,0,1)); lo=np.stack([P[-1],P[-1]*[1.03,1.03,.5],P[-1]*[1,1,0]],0); T=lambda Q:rotm(np.stack([Q[...,0],Q[...,1],Q[...,2]+Q[...,1]*tilt],-1),rot)+[x,y,z]; k=NX(); grid(T(P),C,closev=True,mat=mat('sl',rough=.65,sss=.08),idc=k); grid(T(lo),np.tile(hexc(crust),(3,140,1)),closev=True,mat=mat('cr',rough=.5),idc=k)
def brot(): [slice_(-.75+i*.72,.55-i*.52,.05+i*.27,.25+i*.12,1.35,.92,.30,'#3a1c0c','#8a5a34','#a87444',i+1,.45,.10) for i in range(3)]
def bagu():
    [slice_(-.95+i*.62,.80-i*.62,.05+i*.12,.5,.72,.62,.26,'#b86a1e','#fbeec8','#f0d8a0',i+4,.30,.45) for i in range(4)]
    def col(V,u,a): C,q=bread(V,'#c87a24','#e8b05a',4); s=np.zeros_like(u); 
    
    def col(V,u,a):
        C,q=bread(V,'#b8661a','#dc9a40',4); k=u*4.2+a*.28; s=np.exp(-(((k-np.floor(k))-.5)/.17)**2)*(np.abs(a-.1)<.75); return mix(mix(C,hexc('#fae6b8'),np.clip(s*1.3-.1,0,1)),hexc('#8a4210'),np.clip(q*.5-.2,0,.5)),-.05*s+.03*q
    tubeC([(-1.35,-1.3,.42),(-.4,-1.0,.5),(.7,-.3,.5),(1.55,.75,.44)],[.44,.52,.52,.46,.12],col,260,rough=.42,coat=.2)
def ball():
    pool(0,0,1.75,1.45,'#a8743a',4,18,z=0,h=.16); [blob((x,y,z),(.62,.60,.56),'#8a4a20',i+2,NX(),rough=.32,n=.09,col2='#5a2a10',res=70,coat=.5) for i,(x,y,z) in enumerate(((-.72,-.45,.55),(.62,-.50,.55),(-.05,.62,.55),(1.05,.62,.50),(-1.1,.65,.5),(.0,.05,1.25)))]; sprig(.05,.0,1.78,.6,.7)
def cheese(col0,col1,rind,holes,H,seed):
    r=np.random.default_rng(seed); hs=[(r.uniform(-1.5,1.5),r.uniform(-1.2,1.2),r.uniform(0,H),r.uniform(.14,.30)) for _ in range(34 if holes else 0)]
    def f(P,k,z,r_):
        q=noise(P,1.6,3,seed); C=mix(hexc(col0),hexc(col1),np.clip(.5+q*.5,0,1)); d=np.zeros(P.shape[:2])
        for h in hs: d=np.maximum(d,np.sqrt(np.clip(1-((P-np.array([h[0],h[1],h[2]+.07]))**2).sum(-1)/h[3]**2,0,1))*h[3])
        nrm={'top':np.array([0,0,1.])}.get(k); 
        if nrm is None: v=np.cross(P[-1,0]-P[0,0],[0,0,1.]); nrm=v/np.linalg.norm(v); nrm=nrm*(1 if nrm[1]<0 else -1)
        if k!='rim': P=P-nrm*(d*.75)[...,None]; C=mix(C,hexc(col1)*.55,np.clip(d*3.2,0,.75))
        if k=='rim' or rind and not holes: 
            e=np.clip((np.maximum(np.abs(z-.5)*2-.86,0) if k=='cut' else np.ones_like(z))*9,0,1); C=mix(C,hexc(rind),e)
        return P+[0,0,0]+nrm*(q*.02)[...,None],C
    f.rot=2.25; f.rough=.38; f.coat=.25; wedge(.85,3.1,H,f,ny=150,nz=90)
def emm(): cheese('#f8d25a','#f2be3a','#d89a2a',True,1.25,3)
def brie(): cheese('#fdf0c4','#f6dd98','#fffaf0',False,.95,5); blob((.55,-1.35,.10),(.55,.26,.10),'#f8e2a0',2,NX(),rough=.2,n=.12,col2='#f2d488',coat=.6)
def mozz():
    blob((-.55,.45,.78),(1.0,.96,.80),'#fffdf6',3,NX(),rough=.14,n=.035,col2='#f2ecdc',res=90,coat=.9,sss=.3); [slice_(.55+i*.42,-.55-i*.10+.1*i,.05+i*.16,.2*i,.72,.66,.22,'#f6f0e0','#fffdf6','#f6efe0',i+7,.9,.25) for i in range(3)]; [leaf((-.35+.3*math.cos(a),.2+.3*math.sin(a),1.62),a,.62,.25,i,'#3f8a34') for i,a in enumerate((.2,2.6,4.6))]
def crois():
    def col(V,u,a): k=u*9; s=np.abs((k-np.floor(k))); q=noise(V,2,4,3); st=np.sin(a*3+u*120)*.5; g=np.exp(-((s-.02)/.07)**2)+np.exp(-((s-1)/.05)**2); return mix(mix(hexc('#c8701c'),hexc('#efae50'),np.clip(.35+s*.6+q*.45+st*.2,0,1)),hexc('#7a360c'),np.clip(g*.9+(s>.82)*.25+q*.2-.1,0,.8)),.15*np.sin(np.clip(s,0,1)*np.pi)**.7-.02+.012*st
    tubeC([(-1.75,-1.05,.30),(-1.45,.05,.46),(-.65,.85,.62),(.25,1.0,.66),(1.15,.70,.58),(1.75,-.1,.42),(1.85,-1.05,.28)],[.10,.36,.62,.74,.62,.36,.10],col,520,120,rough=.22,coat=.6)
def bagel():
    a=np.linspace(0,2*np.pi,60); 
    def col(V,u,a_): C,q=bread(V,'#c07024','#e6a24a',5); return mix(C,hexc('#f6dfae'),np.clip(-np.cos(a_)*1.2-.35,0,1)),.03*q
    for cx,cy,z,sd in((-.55,.35,.45,1),(.75,-.55,.78,2)): P=np.stack([cx+.80*np.cos(a),cy+.76*np.sin(a),z+(.10*np.cos(a) if sd==2 else 0*a)],-1); V,D,v=tube(P,np.full(60,.44),60); C,d=col(V,a[:,None]*np.ones(60),np.broadcast_to((v-np.pi/2+np.pi)%(2*np.pi)-np.pi,(60,60))); grid(V+D*d[...,None],C,closev=True,mat=mat('bg',rough=.25,coat=.55),idc=NX()); r=np.random.default_rng(sd); scat([(cx+.80*math.cos(t)+.42*math.cos(p)*math.cos(t),cy+.76*math.sin(t)+.42*math.cos(p)*math.sin(t),z+(.10*math.cos(t) if sd==2 else 0)+.44*math.sin(p)) for t,p in zip(r.uniform(0,6.28,85),r.uniform(.6,2.5,85))],(.075,.04,.028),['#fff2d0','#fff2d0','#2a1c14'],sd)
def roll():
    for cx,cy,s in((-.55,.35,1.),(1.05,-.55,.80)):
        t=np.linspace(0,1,420); a=t*2.6*2*np.pi; R_=(1.05-.95*t)*s; P=np.stack([cx+R_*np.cos(a),cy+R_*np.sin(a),.42*s+.16*t*s],-1); V,D,v=tube(P,np.full(420,.205*s),40); V[...,2]=P[:,None,2]+(V[...,2]-P[:,None,2])*2.0; q=noise(V,2.4,3,2); an=np.broadcast_to((v-np.pi/2+np.pi)%(2*np.pi)-np.pi,q.shape); C=mix(hexc('#c47422'),hexc('#eeb05a'),np.clip(.5+q*.5+np.cos(an)*.2,0,1)); C=mix(C,hexc('#5a2408'),np.clip((np.abs(an)-.85)*2.2,0,1)*.9*(np.abs(an)<2.2)); grid(V,C,closev=True,mat=mat('ro',rough=.28,coat=.5),idc=NX())
        r=np.random.default_rng(int(s*10)); 
        for k in range(5): h=[(cx+r.uniform(-.2,.2)*s+(k-2)*.36*s+d*.12,cy+d*.95*s*math.sqrt(max(.05,1-((k-2)*.36)**2)),(.93+.05*math.sin(d*9+k))*s) for d in np.linspace(-1,1,9)]; V,_,_=tube(smoothline(h,90),np.full(90,.075*s)*(1+.25*np.sin(np.arange(90)*.25+k)),14); grid(V,np.tile(hexc('#fffaf2'),(90,14,1)),closev=True,mat=mat('ic',rough=.12,coat=.8,sss=.1),idc=NX())
def herb(): sprig(-.7,-.3,.1,.35,1.7)
def ketchup(): pool(0,0,1.05,.85,'#c8281a',2,18,z=0,h=.28)
def must(): mustard(0,0,.35)
def cream_(): pool(0,0,1.1,.9,'#fff4e0',5,18,z=0,h=.30); [leaf((.3*math.cos(a),.25*math.sin(a),.36),a,.12,.2,i,'#4f8a2c') for i,a in enumerate((.5,2.5,4.4))]
def plate_(): plate()
ALL=dict(pea=pea,bacon=bacon,nur=nur,thu=thu,pretzel=pretzel,schnitzel=schnitzel,cake=cake,knuckle=knuckle,kraut=kraut,gurke=gurke,brot=brot,ball=ball,emm=emm,brie=brie,mozz=mozz,crois=crois,bagu=bagu,bagel=bagel,roll=roll,herb=herb,ketchup=ketchup,mustard=must,cream=cream_,plate=plate_)
def set_(big=False): world('#dfe6f4',.62); light('SUN',(-7,5,9.5),(0,0,0),3.2,'#fff0d6',.12); light('AREA',(-6,8,8),(0,0,.5),420,'#fff6e8',3.5); cam((0,-17.5,19.5),(0,.05,.55),ortho=5.4) if not big else cam((0,-17.5,19.5),(0,0,.3),ortho=12.4)
if __name__=='__main__':
    W,sp=int(sys.argv[2]),int(sys.argv[3]); L=ALL if sys.argv[1]=='all' else sys.argv[1].split(',')
    for n in L:
        try:
            reset(); I_[0]=10; ALL[n](); set_(n=='plate'); bpy.context.scene.render.film_transparent=True
            if n!='plate': o=mesh('fl',[(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0)],[[0,1,2,3]],mat=mat('w','#f4eee2'),smooth=False); o.visible_camera=False
            render('f_'+n,W,W,sp); print('OK',n,flush=True)
        except Exception as e: import traceback; print('FAIL',n,traceback.format_exc()[-300:],flush=True)
