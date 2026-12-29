from menu import *
GOLD=[(0,'#5a2a04'),(.22,'#a85c08'),(.45,'#e89a16'),(.66,'#ffc83a'),(.85,'#ffe98c'),(1,'#fffbe2')]
CHOC=[(0,'#1c0805'),(.3,'#3a140c'),(.55,'#5e2616'),(.8,'#94482c'),(1,'#d99a74')]
ROPE=[(0,'#4a2a14'),(.28,'#8f6238'),(.52,'#cda068'),(.75,'#f0d4a2'),(1,'#fff8e4')]
WOOD=[(0,'#2c1007'),(.28,'#6a3013'),(.52,'#a85a25'),(.75,'#d98f46'),(1,'#ffd898')]
class Flat(Pan): # 直接按像素开画布
    def __init__(s,w,h,seed): s.w,s.h=w,h; s.b=(0,0,w/S,h/S); s.r=np.random.default_rng(seed); Y,X=np.mgrid[0:h,0:w].astype(np.float32); s.X=X/S; s.Y=Y/S; s.c=np.zeros((h,w,3),np.float32); s.a=np.zeros((h,w),np.float32)
def dil(m,r): return np.clip((r-edt(m<.5))/1.5+.5,0,1) if 1 else m
def letters(k,out=4.2,scale=.5):
    im=Image.open(f'masks/{k}.png').convert('L'); im=im.resize((int(im.width*scale)//4*4,int(im.height*scale)//4*4),Image.LANCZOS); m=np.pad(np.asarray(im,np.float32)/255,20); s=Flat(m.shape[1],m.shape[0],7)
    big=dil(m,out*S); low=np.maximum(big,np.roll(big,int(2.2*S),0)); s.lay(low,s.puff(low,.55),CHOC,.8,.7,ink='#1a0704',iw=.8,shadow=0)          # 巧克力底座，往下多厚一层
    e=edt(m>.5)/S; h=np.sqrt(np.clip(np.minimum(e,4.2)*(8.4-np.minimum(e,4.2)),0,None))*.95; v=(s.Y-s.Y[m>.5].min())/np.ptp(s.Y[m>.5])
    s.lay(m,G(h,1.4),GOLD,.75,1.15,s.n(9)*.25,ink='#7a3a04',iw=.55,shadow=.55,mul=1.06-.30*np.clip(v,0,1)[...,None]*np.array([.25,.75,1.1]),warm='#ff9a3a',wr=.25)
    g=np.clip((e-1.1)/.6,0,1)*np.clip((.44-v)/.03,0,1); s.c=s.c+(g*.20)[...,None]*np.array([1,.97,.8]); s.save('u_'+k)
def coin():
    N=12; Q=240; Y,X=np.mgrid[0:Q,0:Q].astype(np.float32); X=(X-Q/2+.5)/(Q*.40); Y=(Y-Q/2+.5)/(Q*.40)   # 正面高度图，半径 = 1
    M=320; y,x=np.mgrid[0:M,0:M].astype(np.float32); x=(x-M/2+.5)/(M/2); y=(y-M/2+.5)/(M/2); r=np.hypot(x,y); h=np.where(r>.86,.075*np.sqrt(np.clip(1-((r-.93)/.07)**2,0,1)),0); an=np.arctan2(y,x)
    h+=np.clip(1-np.hypot((((an/(2*np.pi)*40)%1)-.5)*.115,r-.79)/.03,0,1)**.5*.022
    f=lambda d:[(a/150,-b/150-.02) for a,b in pts(d,24)]; lp=f('M-30 -25 C-50 -65 -105 -70 -108 -15 C-110 45 -55 84 0 84 C55 84 110 45 108 -15 C105 -70 50 -65 30 -25'); sh=np.full_like(x,9.)
    for a in (lp,[(a_/150,b_/150-.02) for a_,b_ in pts('M-36 34 C-20 10 14 -6 44 -34',18)],[(a_/150,b_/150-.02) for a_,b_ in pts('M36 34 C20 10 -14 -6 -44 -34',18)]):
        for (x0,y0),(x1,y1) in zip(a,a[1:]): dx,dy=x1-x0,y1-y0; t=np.clip(((x-x0)*dx+(y-y0)*dy)/(dx*dx+dy*dy+1e-9),0,1); sh=np.minimum(sh,np.hypot(x-x0-t*dx,y-y0-t*dy))
    h+=np.sqrt(np.clip(1-(sh/.115)**2,0,1))*.085; h=G(h,1.0); gy,gx=np.gradient(h,2/M); nn=np.stack([-gx,-gy,np.ones_like(h)],-1); nn/=np.linalg.norm(nn,axis=-1,keepdims=True); ao=np.clip(1-7*np.clip(G(h,7)-h,0,None),.45,1)
    L=np.array([-.45,-.62,.64]); L/=np.linalg.norm(L); hv=L+np.array([0,0,1]); hv/=np.linalg.norm(hv); fr=[]
    from scipy.ndimage import map_coordinates as mc
    for i in range(N):
        th=math.pi*i/N; c,sn=math.cos(th),math.sin(th); T=.20; rgb=np.zeros((Q,Q,3),np.float32); al=np.zeros((Q,Q),np.float32); s0=1 if c>=0 else -1; ac=max(abs(c),.02)
        def disc(off): return np.clip((1-np.hypot((X-off)/ac,Y))*Q*.40*max(ac,.12)+.5,0,1)
        off=-T/2*sn; o2=T/2*sn                    # 边：两个圆片之间那一圈，刻着细齿
        x_in=np.clip((np.sqrt(np.clip(1-Y*Y,0,1))*ac+T/2*abs(sn)-np.abs(X))*Q*.4+.5,0,1)*(np.abs(Y)<1); reed=.5+.5*np.sin(np.arcsin(np.clip(Y,-1,1))*46); v=np.clip(.62-.42*Y-.1,0,1)*(.62+.38*reed)
        e=ramp(v,GOLD); rgb=e; al=x_in
        fo=(T/2*sn)*(-1 if c>=0 else 1)*-1; X2=(X-fo*(1 if c>=0 else 1))/(ac*s0); d=disc(fo); 
        px,py=(X2+1)/2*M-.5,(Y+1)/2*M-.5; n=np.stack([mc(nn[...,k],[py,px],order=1,mode='nearest') for k in range(3)],-1); a_=mc(ao,[py,px],order=1,mode='nearest'); 
        n2=np.stack([n[...,0]*c+n[...,2]*sn*0+0,n[...,1],n[...,2]],-1); n2[...,0]=n[...,0]*abs(c)*s0+n[...,2]*sn*(-1 if c>=0 else 1)*.75; n2/=np.linalg.norm(n2,axis=-1,keepdims=True)
        df=n2@L; sp=np.clip(n2@hv,0,1); face=ramp((.14+.86*np.clip(df*.95+.05,0,1))*a_+.10*np.exp(-((X2*.7+Y*.7+1.1-2.4*i/N)/.20)**2),GOLD)+(np.clip((sp-.90)/.10,0,1)**2*.75)[...,None]*np.array([1,.96,.78]); face+=(.42*np.exp(-((X2*.7+Y*.7+1.25-2.6*i/N)/.11)**2))[...,None]
        rgb=rgb*(1-d[...,None])+face*d[...,None]; al=np.maximum(al,d); 
        p=np.zeros((Q,Q,4),np.float32); ed=np.clip((3.4-edt(al<.5))/1.4,0,1); p[...,:3]=hexc('#4a1f04'); p[...,3]=ed; a=al[...,None]; p[...,:3]=p[...,:3]*(1-a)+np.clip(rgb,0,1)*a; p[...,3]=np.maximum(p[...,3],al); fr.append(p)
    st=np.concatenate(fr,1); Image.fromarray((np.clip(st,0,1)*255).astype(np.uint8)).save('u_coin.png')
RX,RY,DP=132,21,232
def netpt(phi,v): r=RX*math.sqrt(max(0,1-v*v)); return (r*math.cos(phi),DP*v+RY*(r/RX)*math.sin(phi))
def rope(s,lines,w,rp,sh,**kw):
    k=3; im=Image.new('L',(s.w*k//2,s.h*k//2)); q=ImageDraw.Draw(im); z=S*k/2
    for l in lines: q.line([((x-s.b[0])*z,(y-s.b[1])*z) for x,y in l],fill=255,width=max(1,round(w*z)),joint='curve')
    m=np.asarray(im.resize((s.w,s.h),Image.LANCZOS),np.float32)/255; e=edt(m>.5)/S; h=np.sqrt(np.clip(e*(w-e),0,None))*1.1; s.lay(m,G(h,1.2),rp,.35,.2,ink='#3a1a0c',iw=.35,shadow=sh,ao=.1,**kw)
def net():
    kn=[]; 
    def mesh(front):
        L=[]; n=15; tw=1.15; sg=1 if front else -1
        for i in range(-10,n+11):
            for d in(-1,1):
                l=[]; 
                for j in range(61):
                    v=j/60*.985; phi=math.pi*(i/n)+d*tw*v; 
                    if 0<=phi<=math.pi: l.append(netpt(sg*phi,v))
                    elif l: L.append(l); l=[]
                if len(l)>1: L.append(l)
        return L
    # 网的背面（沿着网口的后沿挂着）
    s=Pan(-150,-36,150,248,31); sil_=Polygon([netpt(math.pi+math.pi*i/60,0) for i in range(61)]+[netpt(0,i/60) for i in range(1,61)]+[netpt(math.pi,i/60) for i in range(60,0,-1)]); m=s.mask(sil_)
    s.c[:]=ramp(np.clip(.25+(s.Y+20)/420+(s.X)/900,0,1),[(0,'#3a1c0e'),(1,'#7a4a2a')]); s.a=m*.50; bk=s.c.copy(),s.a.copy(); rope(s,mesh(False),1.7,[(a,c) for a,c in zip((0,.3,.6,.85,1),('#2c160a','#5c3a20','#8a6038','#b48a58','#d8b684'))],0); s.save('u_netback')
    s=Pan(-150,-36,150,248,32); rope(s,mesh(True),2.3,ROPE,.35); edge=[[netpt(0,i/60) for i in range(61)]+[netpt(math.pi,i/60) for i in range(60,-1,-1)]]; rope(s,edge,4.2,ROPE,.4); s.save('u_netfront')
    # 黄铜网圈，分前后两半，绳子就缠在圈上
    for nm,a0,a1 in(('u_rimback',math.pi,2*math.pi),('u_rimfront',0,math.pi)):
        s=Pan(-150,-36,150,40,33); arc=[(RX*math.cos(a0+(a1-a0)*i/80),RY*math.sin(a0+(a1-a0)*i/80)) for i in range(81)]; g=LineString(arc).buffer(6.2,quad_segs=12); m=s.mask(g); e=edt(m>.5)/S; h=np.sqrt(np.clip(e*(12.4-e),0,None))*1.05
        s.lay(m,G(h,1.4),BRASS,1.0,1.3,s.n(6)*.15,ink='#4a1f06',iw=.8,shadow=0)
        for i in range(1,16):
            t=a0+(a1-a0)*i/16; x,y=RX*math.cos(t),RY*math.sin(t); put(s,Polygon([(x-3,y-7.4),(x+3,y-7.4),(x+3,y+7.4),(x-3,y+7.4)]).buffer(1),ROPE,1,gloss=.3,tight=.1,iw=.5,shadow=.4)
        s.save(nm)
    s=Pan(-16,-150,190,18,34); gr=G(s.r.standard_normal(s.X.shape).astype(np.float32),(S*1,S*1)); u=(s.X*.79-s.Y*.62); v=(s.X*.62+s.Y*.79); t=np.sin(v*2.2+s.n(20)*1.5)
    put(s,LineString([(6,-4),(196,-154)]).buffer(9.5),WOOD,1,mul=1-np.clip(t*.10,-.05,.12)[...,None]*np.array([.7,1,1.1])); put(s,LineString([(-2,2),(30,-23)]).buffer(11.5,cap_style='flat'),BRASS,1); s.save('u_handle')
def hoop():
    s=Pan(-42,-42,42,42,35); L=[]
    for i in range(-3,4):
        q=i*9.2; w=math.sqrt(max(0,31**2-q*q)); 
        for a in(math.pi/4,-math.pi/4): c,z=math.cos(a),math.sin(a); L.append([(q*c-t*z,q*z+t*c) for t in(-w,w)])
    d=np.hypot(s.X,s.Y); s.c[:]=hexc('#fff4dc'); s.a=np.clip((31-d)*S,0,1)*.28; rope(s,L,2.2,ROPE,.3); m=np.clip((5.6-np.abs(d-33))*S/1.5,0,1); h=np.sqrt(np.clip(5.6**2-(d-33)**2,0,None))*1.05; s.lay(m,h,BRASS,1,1.3,s.n(5)*.15,ink='#4a1f06',iw=.8,shadow=.5); s.save('u_hoop')
def button():
    s=Pan(-128,-42,128,46,36); g=P('M-92 -34 C-40 -38 40 -38 92 -34 C116 -32 122 -16 121 2 C120 22 112 34 92 36 C40 40 -40 40 -92 36 C-112 34 -120 22 -121 2 C-122 -16 -116 -32 -92 -34Z')
    put(s,g,BREAD,.85,detail=s.n(4)*.22+s.n(14)*.7,mul=1-np.clip(s.n(18)*.10+(np.abs(s.X)/121)**4*.5,-.05,.5)[...,None]*np.array([.45,.85,1.05]),shadow=0,gloss=1.05,iw=2)
    for _ in range(34):
        sd=s.r.choice([-1,1]); x=sd*s.r.uniform(84,112); y=s.r.uniform(-26,26)
        if abs(x)>108 and abs(y)>16: continue
        a=s.r.uniform(0,3); c,z=math.cos(a),math.sin(a); w,h=s.r.uniform(2.2,3.8),s.r.uniform(1.8,2.8); put(s,Polygon([(x+u*c-v*z,y+u*z+v*c) for u,v in((-w,-h),(w,-h),(w,h),(-w,h))]).buffer(.6),[(0,'#b9a89a'),(.4,'#eadfd2'),(.7,'#fffaf2'),(1,'#ffffff')],1.3,ink='#6a3418',iw=.6,shadow=.7)
    s.save('u_button')
if __name__=='__main__':
    for k in list('0123456789'): letters('d'+k,3.2)
    letters('dplus',3.2)
    for k in('t_new','t_boss','t_perfect','t_record','t_title'): letters(k,4.6,.62)
    coin(); net(); hoop(); button()
    o=Image.new('RGB',(1900,1500),'#a9d6df'); x=10
    for k in '1605+938247'.replace('+','P'): a=Image.open('u_d'+('plus' if k=='P' else k)+'.png'); o.paste(a,(x,0),a); x+=a.width-66
    for i,k in enumerate(('t_new','t_boss','t_perfect')): a=Image.open(f'u_{k}.png'); a=a.resize((a.width*2//3,a.height*2//3)); o.paste(a,(10+i*560,180),a)
    a=Image.open('u_coin.png').resize((1890,158)); o.paste(a,(5,340),a)
    for n,X,Y in(('u_handle',660,-90+560),('u_netback',40,600),('u_rimback',40,600),('u_netfront',40,600),('u_rimfront',40,600)):
        a=Image.open(n+'.png'); a=a.resize((int(a.width*.62),int(a.height*.62))); o.paste(a,(X if n!='u_handle' else 40+int((150+132-16)*2.48),Y if n!='u_handle' else 600+int((36-150)*2.48)),a)
    for n,X,Y,z in(('u_hoop',1250,560,1),('u_button',900,1000,.9),('u_t_title',900,1330,.6)): a=Image.open(n+'.png'); a=a.resize((int(a.width*z),int(a.height*z))); o.paste(a,(X,Y),a)
    o.save('/tmp/u.png')
