# 透明玻璃杯装的冰啤酒、锅底烧红的铁锅
from hot_art import *
GLS=[(0,'#7fa9b8'),(.3,'#b4d3dc'),(.55,'#dceef2'),(.8,'#f6fdff'),(1,'#ffffff')]
def soft(m,k): return np.clip(G(m.astype(np.float32),k*S),0,1)
def over(s,c,a): a=np.clip(a,0,1); na=a+s.a*(1-a); s.c=np.where(na[...,None]>1e-4,(np.asarray(c)*a[...,None]+s.c*(s.a*(1-a))[...,None])/np.maximum(na,1e-4)[...,None],s.c); s.a=na
def beer():
    s=Pan(-66,-84,90,80,31); X,Y=s.X,s.Y
    # 把手：空心的厚玻璃
    hl=LineString(pts('M40 -22 C92 -34 92 48 38 42',24)); m=s.mask(hl.buffer(9.5)); t=Pan(-66,-84,90,80,32); t.lay(m,t.puff(m,1),GLS,1.2,1.3,ink='#4d7f92',iw=1.6,shadow=0); over(s,t.c,m*.86)
    # 杯身
    body=P('M-54 -44 L48 -44 L43 60 Q42 72 30 72 L-36 72 Q-48 72 -49 60Z'); m=s.mask(body); t=Pan(-66,-84,90,80,33); t.lay(m,t.puff(m,.8),GLS,.8,.8,ink='#4d7f92',iw=1.8,shadow=0); over(s,t.c,m*.80)
    # 金黄的酒，越往下越深，中间透亮
    lq=P('M-46 -40 L40 -40 L36 50 Q35 58 27 58 L-33 58 Q-41 58 -42 50Z'); m=s.mask(lq); v=np.clip((Y+40)/98,0,1); u=np.clip(1-np.abs((X+3)/44),0,1); c=ramp(1-v*.62-.30*(1-u)**2+.12*u,[(0,'#c96a00'),(.25,'#ee9400'),(.5,'#ffb90f'),(.78,'#ffd52e'),(1,'#fff07a')]); over(s,c,m*.97)
    # 冰块
    for x,y,r,a in((-19,-12,17,.28),(17,2,16,-.35),(-14,27,15,-.2)):
        q=[(x+r*(p*math.cos(a)-w*math.sin(a)),y+r*(p*math.sin(a)+w*math.cos(a))) for p,w in((-1,-1),(1,-1),(1,1),(-1,1))]; ge=Polygon(q).buffer(-3).buffer(5,quad_segs=8); k=s.mask(ge)*m; e=edt(k>.5)/S; f=np.clip(((x-X)*.6+(y-Y)*.8)/r*.35+.5,0,1)
        over(s,ramp(f,[(0,'#ffd76a'),(.45,'#ffeeb0'),(1,'#ffffff')]),k*(.52+.30*f)); over(s,np.ones(3),k*np.clip(1.3-np.abs(e-1.6)/1.5,0,1)*.95); over(s,np.ones(3),k*soft(np.abs((X-x+r*.35)*.7+(Y-y+r*.35)*.7)<1.6,.5)*.8*(np.hypot(X-x+r*.35,Y-y+r*.35)<r*.55))
    for _ in range(22): # 往上冒的气泡
        x,y,r=s.r.uniform(-36,32),s.r.uniform(-24,54),s.r.uniform(1.2,2.8); d=np.hypot(X-x,Y-y); over(s,np.array([1,.99,.86]),np.clip(1.3-np.abs(d-r)/.8,0,1)*.85*m)
    # 玻璃上的反光
    over(s,np.ones(3),soft((np.abs(X+36+Y*.03)<4)&(Y>-26)&(Y<46),.7)*.85); over(s,np.ones(3),soft((np.abs(X+26+Y*.03)<1.4)&(Y>-14)&(Y<34),.5)*.6); over(s,np.ones(3),soft((np.abs(X-32+Y*.04)<2)&(Y>-20)&(Y<40),.6)*.55)
    # 厚厚的白泡沫，溢出来一道
    fm=unary_union([Point(x,y).buffer(q) for x,y,q in((-40,-48,17),(-20,-58,20),(4,-61,21),(27,-55,19),(43,-46,14),(-52,-40,10),(0,-44,20))]+[LineString([(-47,-40),(-47,-14)]).buffer(8.5),LineString([(24,-40),(24,-26)]).buffer(8)]); t=Pan(-66,-84,90,80,34); k=s.mask(fm)
    t.lay(k,t.puff(k,1.05),[(0,'#d8bd8c'),(.28,'#f2e2c0'),(.5,'#fffaee'),(1,'#ffffff')],.5,.4,detail=np.clip(t.n(3),-1,1.5)*.45,ink='#a8814a',iw=1.3,shadow=0); over(s,t.c,k); s.save('o_beer')
def redpot():
    a=np.asarray(Image.open('o_potb.png').convert('RGBA'),np.float32)/255; H,W=a.shape[:2]; Y,X=np.mgrid[0:H,0:W].astype(np.float32); X=X/4-96; Y=Y/4-56; l=a[...,:3].mean(-1)
    r=np.random.default_rng(3); n=G(r.standard_normal((H,W)),22); n/=n.std(); heat=np.clip((Y+16+(X/60)**2*9+n*3)/60,0,1)*(np.abs(X)<63)                 # 从锅口往下越来越烫
    heat=np.where(Y<-20,0,heat); c=ramp(heat,[(0,'#3a0a06'),(.18,'#8e1206'),(.42,'#dc2408'),(.68,'#f8380c'),(.88,'#ff5a14'),(1,'#ff9236')]); c=np.clip(c*(.70+.62*np.clip(l*1.9,0,1))[...,None]+(np.clip(l-.55,0,1)*.7)[...,None],0,1); e=edt(a[...,3]>.5)/4; c*=(1-.45*np.clip(1-e/1.6,0,1))[...,None]
    k=np.clip(heat*4.2,0,1)[...,None]; Image.fromarray((np.clip(np.dstack([a[...,:3]*(1-k)+c*k,a[...,3]]),0,1)*255).astype(np.uint8)).save('o_potr.png')
if __name__=='__main__':
    beer(); redpot(); o=Image.new('RGB',(1300,430),'#ead7b6')
    for i,(n,z) in enumerate((('o_beer',.6),('o_potr',.6),('o_beer',.1),('o_potr',.1))): b=Image.open(n+'.png').convert('RGBA'); b=b.resize((round(b.width*z),round(b.height*z)),Image.LANCZOS); o.paste(b,([10,420,930,1020][i],10),b)
    o.save('/tmp/h.png')
