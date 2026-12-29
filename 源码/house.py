# 回餐厅过场的背景：黄昏的山坡，一栋德式木筋屋（米色砖墙、红棕木头），门单独画，好打开
from soft import *
WD='#6f2a19'; WD2='#4c1c12'; CR='#f1e0bb'
def wall(s,P,brick=True):
    m=s.poly(P); bw,bh=15,7.4; row=np.floor(s.Y/bh); u=(s.X+(row%2)*bw/2)/bw; fx,fy=np.abs(u-np.round(u))*bw,np.abs(s.Y/bh-np.round(s.Y/bh))*bh; g=np.clip(1-np.minimum(fx,fy)/.75,0,1); R=np.random.default_rng(4); t=R.random((200,200)); k=t[(row.astype(int))%200,np.floor(u).astype(int)%200].astype(np.float32); pl=np.clip(s.n(13)*1.1+.15,0,1); g=g*(1-pl*.85)                      # 有的地方抹了灰，盖住砖缝
    s.add(m,CR,1,.01,-g*.75+s.n(1.1)*.05+pl*.35,mul=(1-.10*g+(k-.5)*.13*(1-pl)+s.n(22)*.022),base=float(s.H[m>.5].max()) if (m>.5).any() and s.H.max()>0 else 0); return m
def beam(s,x0,y0,x1,y1,w=9,h=3.2,col=WD):
    L=math.hypot(x1-x0,y1-y0); c,z=(x1-x0)/L,(y1-y0)/L; nx,ny=-z*w/2,c*w/2; m=s.poly([(x0+nx,y0+ny),(x1+nx,y1+ny),(x1-nx,y1-ny),(x0-nx,y0-ny)]); u=(s.X-x0)*c+(s.Y-y0)*z; v=-(s.X-x0)*z+(s.Y-y0)*c; sd=x0*3+y0*7; gr=np.sin(v*2.4+1.6*np.sin(u*.045+sd)+sd)+.6*np.sin(v*5.1+np.sin(u*.08+sd*2)*2); s.add(m,col,h,1.3,gr*.10+s.n(.7)*.04,mul=1+gr*.055+s.n(6)*.05,base=float(np.median(s.H[m>.5])) if (m>.5).any() else 0)
def window(s,x,y,w,h,shut=True,box=True,arch=False):
    if shut:
        for q in(-1,1):
            sx=x-w*.52-3 if q<0 else x+w+3; m=s.rr(sx,y-1,w*.52,h+2,1.5); lo=np.abs(((s.Y-y)/4.4)%1-.5)*2; s.add(m,'#3f6a46',2,1,lo*1.0*((np.abs(s.X-sx-w*.26)<w*.18)),mul=1+s.n(5)*.04)
    s.add(s.rr(x-3.5,y-3.5,w+7,h+7,1.5),'#fbf3e2',2.4,1.2); gl=s.rr(x,y,w,h,1); s.add(gl,'#8a4a14',-2.2,.6,gloss=.3); g=np.clip(1.1-np.hypot((s.X-x-w/2)/(w*.9),(s.Y-y-h*.62)/(h*.8)),0,1); s.E=s.E*(1-gl[...,None])+gl[...,None]*(hexc('#ff9c2e')*(.45+.5*g)[...,None]+hexc('#fff0a8')*(g**2*.5)[...,None])
    for a in((x+w/2-1.1,y,2.2,h),(x,y+h*.42,w,2.2)): m=s.rr(*a,.4); s.add(m,'#fbf3e2',3,.8)
    if box:
        by=y+h+4; s.add(s.rr(x-5,by,w+10,8,1.5),WD2,5,1.4,s.n(1)*.1); R=s.r
        for i in range(int(w*1.5)): a,b=R.uniform(x-6,x+w+6),by-R.uniform(-1.5,6); s.add(s.ell(a,b,R.uniform(1.6,2.8),R.uniform(1.4,2.2)),['#3d7030','#5a9440','#2f5a26'][R.integers(3)],1.0,1)
        for i in range(int(w*.95)): a,b=R.uniform(x-6,x+w+6),by-R.uniform(-3,8); s.add(s.ell(a,b,R.uniform(1.5,2.5),R.uniform(1.4,2.3)),['#e0301f','#f05a40','#c81c24','#ff8a78'][R.integers(4)],1.6,1.4)
def house(name='tr_house',sign=True):
    s=Scene(360,470,31,2.4); R=s.r
    # 烟囱
    m=s.poly([(236,36),(262,36),(262,120),(236,120)]); s.add(m,'#b0654a',5,1.2,-np.clip(1-np.abs(s.Y/7-np.round(s.Y/7))*7/.8,0,1)*.7,mul=1+s.n(3)*.05,base=0); s.add(s.rr(232,31,34,8,1.5),'#d8c8b0',7,1.5,base=2)
    # 主体
    wall(s,[(52,318),(308,318),(308,440),(52,440)]); s.H*=1.0; m=wall(s,[(40,214),(320,214),(320,322),(40,322)]); s.H+=m*5; m=wall(s,[(180,46),(326,216),(34,216)]); s.H+=m*5
    # 石头基座
    y=424
    for r_ in range(2):
        x=48+(-8 if r_ else 0)
        while x<312:
            w=R.uniform(17,30); x2=min(x+w,314); 
            if not(146<(x+x2)/2<214): s.add(s.rr(max(x,48)+.7,y+.7,x2-max(x,48)-1.4,13,4),['#b9ab95','#a5988a','#c8baa2','#968a7e'][R.integers(4)],4,3.2,s.n(1.4)*.25,mul=1+s.n(4)*.05)
            x=x2
        y+=14
    B_=lambda *a,**k:beam(s,*a,**k)
    # 底层木筋
    for x in(57,104,140,220,256,303): B_(x,322,x,426,10)
    B_(50,372,140,372,8);B_(220,372,310,372,8); B_(62,418,100,377,7);B_(298,418,260,377,7); B_(50,420,142,420,9);B_(218,420,310,420,9)
    # 二层
    B_(36,319,324,319,13,5); 
    for x in(45,92,140,220,268,315): B_(x,220,x,314,10)
    B_(40,298,320,298,8)
    for a,b in((49,88),(272,311)): B_(a,294,b,226,7);B_(a,226,b,294,7)
    for x in range(48,320,22): s.add(s.rr(x-4,322,8,7,1.5),WD2,6,1.4)                                             # 挑出来的梁头
    # 山墙
    B_(30,216,330,216,13,5); B_(98,142,262,142,9); B_(180,60,180,140,9); B_(136,142,136,212,9);B_(224,142,224,212,9); B_(132,210,84,166,8);B_(228,210,276,166,8); B_(150,138,178,96,7);B_(210,138,182,96,7)
    # 窗
    window(s,104,236,26,46); window(s,167,236,26,46); window(s,230,236,26,46); window(s,164,158,32,38,shut=False); window(s,72,334,24,28,shut=False); window(s,264,334,24,28,shut=False)
    # 屋檐：瓦边 + 雕花檐板
    for q in(-1,1):
        X=lambda x:180+q*x
        for i in range(27): # 瓦
            t=i/26; x,y=X(t*172),16+t*200; s.add(s.ell(x,y,9.2,7.2),['#b5492e','#a33c26','#c45a3a','#93331f'][R.integers(4)],10,4,s.n(1.5)*.12,base=9)
        P=[(X(-3),24),(X(170),222),(X(158),236),(X(-3),50)]; m=s.poly(P); s.add(m,WD,16,2,s.n(1.2)*.1,mul=1+s.n(5)*.05,base=8)
        for i in range(17): t=(i+.7)/17.4; x,y=X(t*160+2),46+t*188; s.add(s.ell(x,y,5.6,5.6),WD,14,2.5,base=8); s.add(s.ell(x,y+.4,2,2),WD2,-1.5,.5)
        for i in range(13): t=(i+.9)/14; x,y=X(t*165),33+t*193; h_=s.ell(x-1.3,y-.7,1.9,1.9); h_=np.maximum(h_,s.ell(x+1.3,y-.7,1.9,1.9)); h_=np.maximum(h_,s.poly([(x-3,y),(x+3,y),(x,y+3.6)])); s.add(h_,'#f7e6c4',.5,.6)
    s.add(s.ell(180,30,7,7),'#f2c45a',22,5,gloss=.8,base=8)
    # 门洞和灯
    dw=lambda x0,y0,w,h:[(x0,y0+h),(x0,y0+w*.42)]+[(x0+w/2-w/2*math.cos(a),y0+w*.42-w*.42*math.sin(a)) for a in np.linspace(0,math.pi,16)]+[(x0+w,y0+w*.42),(x0+w,y0+h)]
    s.add(s.poly(dw(143,340,74,112)),'#cbbca4',5,3,s.n(1.6)*.2,mul=1+s.n(5)*.05); o=s.poly(dw(152,349,56,103)); s.add(o,'#6a2e10',-6,1); g=np.clip(1.15-np.hypot((s.X-180)/46,(s.Y-418)/84),0,1); s.E=s.E*(1-o[...,None])+o[...,None]*(hexc('#ff9a36')*(.35+.75*g)[...,None]+hexc('#fff2b8')*(g**2*.7)[...,None])
    for x in(132,228): # 门口的灯
        s.add(s.rr(x-1,352,2,8,.5),'#2a1c18',9,.8); l=s.poly([(x-5,360),(x+5,360),(x+3.6,374),(x-3.6,374)]); s.add(l,'#ffcf6a',11,2); s.E+=l[...,None]*hexc('#ffb84a')*.7; s.add(s.poly([(x-6.5,361),(x,354),(x+6.5,361)]),'#2a1c18',13,1.5)
    s.add(s.rr(143,447,74,9,2),'#c0b29c',8,2,s.n(1.4)*.2,base=0)
    # 挂着的扭结面包招牌
    if sign:
     for a in((280,330,318,330,2.6),(318,330,318,336,2)): B_(*a,h=9,col='#2a1c18')
     s.add(s.ell(318,352,17,17),WD2,8,3,base=3); s.add(s.ell(318,352,14.4,14.4),'#f6e2b4',1,1.5); p=Image.open('f_pretzel.png').convert('RGBA').resize((round(24*s.q),round(17*s.q)),Image.LANCZOS); a=np.zeros((s.h,s.w,4),np.float32); y0,x0=round(343.5*s.q),round(306*s.q); a[y0:y0+p.height,x0:x0+p.width]=np.asarray(p,np.float32)/255; s.add(a[...,3],a[...,:3],1.4,1)
    c=s.light(k=.9,reach=20,ao=.075,amb=(.60,.52,.58),sun=(1.12,.92,.70)); s.out(c,name)
    if not sign: return
    # 门板：一扇，另一扇镜像
    s=Scene(28,103,33,2.4); P=[(0,103),(0,23.5)]+[(28-28*math.cos(a),23.5-23.5*math.sin(a)) for a in np.linspace(0,math.pi/2,10)]+[(28,103)]; m=s.poly(P); v=np.abs(s.X/7-np.round(s.X/7))*7; s.add(m,'#7a3018',3,1.5,-np.clip(1-v/.7,0,1)*1.1+.12*np.sin(s.X*3+np.sin(s.Y*.06)*2),mul=1+s.n(1,8)*.06)
    for y in(36,84): s.add(s.rr(0,y,22,4,1.6),'#2a1c18',1.6,1,gloss=.3)
    s.add(s.ell(23.5,62,2.4,2.4),'#e8b84a',3,2,gloss=.9); s.out(s.light(reach=6,amb=(.62,.54,.56),sun=(1.1,.92,.72)),'tr_door')
def bg(): # 三层：天和远山、小镇和草地（比屏幕宽，远看用）、餐厅；分开画，落下来的时候可以推近
    W,H=400,700; s=Scene(W,H,41); X,Y=s.X,s.Y
    st=[(0,'#1b1740'),(.18,'#332358'),(.36,'#7a4274'),(.50,'#d2705e'),(.62,'#f7a868'),(.74,'#ffd79a'),(1,'#ffe8bc')]; v=np.clip(Y/560,0,1); xs=[a for a,_ in st]; cs=np.array([hexc(c) for _,c in st]); sky=np.stack([np.interp(v,xs,cs[:,i]) for i in range(3)],-1).astype(np.float32)
    sky+=(np.exp(-(((X-70)/230)**2+((Y-430)/120)**2))*.30)[...,None]*np.array([1,.75,.4])
    for _ in range(90): x,y,r=s.r.uniform(0,W),s.r.uniform(0,250),s.r.uniform(.5,1.3); sky+=(np.exp(-((X-x)**2+(Y-y)**2)/r**2)*s.r.uniform(.3,.9)*(1-y/280))[...,None]
    def ridge(y0,amp,seed,col,snow=0):
        nonlocal sky
        R=np.random.default_rng(seed); x=np.linspace(0,W,s.w); h=np.zeros_like(x)
        for f_,a in((1.3,1),(2.7,.6),(5.3,.34),(11,.17),(23,.08)): p=R.uniform(0,6.3); h+=a*np.abs(np.sin(x/W*math.pi*f_+p))
        y=y0-amp*(h/2)[None,:]; m=np.clip((Y-y)*2+.5,0,1); c=np.tile(hexc(col),(s.h,s.w,1)); d=Y-y; nz=B(R.standard_normal((s.h,s.w)),7)*22+B(R.standard_normal((s.h,s.w)),18)*50; gy,gx=np.gradient(nz-d*.0); lit=np.clip(-(gx+gy*.6)*1.6,-1,1); lit=B(lit,1.2); c=c*(1+(.20 if snow else .10)*lit)[...,None]
        if snow: k=np.clip((snow+7*np.sin(X*.33)+5*np.sin(X*.71+1)-d)/5,0,1); c=c*(1-k[...,None])+(np.array([1,.90,.86])*(1+.10*lit)[...,None])*k[...,None]
        hz=np.clip((d)/150,0,1)[...,None]*.45; c=c*(1-hz)+hexc('#ffcf9a')*hz; sky=sky*(1-m[...,None])+c*m[...,None]
    ridge(505,170,7,'#8a5a86',34); ridge(520,95,12,'#7c5272'); ridge(560,62,15,'#5a5a5c')
    base=cv2.GaussianBlur(sky,(0,0),.6); a=np.clip(base,0,1); bl=cv2.GaussianBlur(np.clip(a-.62,0,1),(0,0),16); Image.fromarray((np.clip(a+bl*.45,0,1)*255).astype(np.uint8)).save('tr_sky.jpg',quality=88)
    # 草坡、石头路、灌木。宽 1000，正中还是 200
    OX=300; W,H,Y0=1000,330,540; s=Scene(W,H,43); X=s.X-OX; Y=s.Y+Y0; top=572-20*np.exp(-((X-200)/150)**2)+4*np.sin(X*.03)-10*np.clip((np.abs(X-200)-180)/300,0,1)+5*np.sin(X*.013+1); m=np.clip((Y-top)*2+.5,0,1); gr=s.n(.8,1.9); s.add(m,'#7f9a45',2,.01,gr*.32+s.n(14)*2,mul=1+gr*.07+s.n(20)*.07,base=0); ell=lambda x,y,a,b:s.ell(x+OX,y-Y0,a,b)
    pw=18+np.clip(Y-575,0,300)*.42; pc=200+10*np.sin((Y-575)*.03); p=np.clip((pw-np.abs(X-pc))/1.5+s.n(2)*.6,0,1)*(Y>574)
    for sx in(1,-1): c2=612+.00009*(X-200)**2+5*np.sin(X*.02); p=np.maximum(p,np.clip((8.5-np.abs(Y-c2-14))/1.5+s.n(2)*.6,0,1)*(sx*(X-200)>20))   # 通到两边邻居家的横路
    s.add(p,'#e2c698',-.5,2,s.n(1.2)*.2,mul=1+s.n(5)*.05)
    for _ in range(90): t=s.r.uniform(0,1)**.8; y=584+t*270; x=200+10*math.sin((y-575)*.03)+s.r.uniform(-.8,.8)*(18+(y-575)*.42); r=2.6+min(t*12,6); s.add(ell(x,y,r*1.3,r*.8),['#cbb594','#b8a386','#dac8a8'][s.r.integers(3)],2,r*.7,s.n(1)*.1)
    for x,y,r in((22,574,26),(52,582,17),(372,574,24),(344,584,15),(-40,578,20),(442,578,22),(-236,580,24),(640,580,26),(-275,590,16),(676,590,18)):
        for _ in range(26): a,d=s.r.uniform(0,6.3),r*math.sqrt(s.r.uniform(0,1)); s.add(ell(x+d*math.cos(a),y-r*.3+d*math.sin(a)*.8,r*.26,r*.24),['#3f6a30','#527f3a','#335826'][s.r.integers(3)],4,4,s.n(1)*.3,base=8-d*.1)
        for _ in range(10): a,d=s.r.uniform(0,6.3),r*.9*math.sqrt(s.r.uniform(0,1)); s.add(ell(x+d*math.cos(a),y-r*.3+d*math.sin(a)*.7,2.2,2.2),['#ffe9e0','#f07a6a'][s.r.integers(2)],3,2)
    for _ in range(210):
        y=s.r.uniform(586,850); x=s.r.uniform(-290,690)
        if abs(x-200)>30+(y-575)*.45: s.add(ell(x,y,1.8,1.6),['#fff4e0','#ffd34a','#f08a7a'][s.r.integers(3)],2,1.4)
    c=s.light(k=.8,reach=14,ao=.05,amb=(.58,.50,.56),sun=(1.12,.92,.66)); c=1-np.exp(-c*1.55); c/=1-math.exp(-1.55); im=Image.new('RGBA',(W*2,(H+240)*2)); g_=Image.fromarray((np.clip(np.dstack([c,s.A]),0,1)*255).astype(np.uint8)); up=240
    def put(h_,cx,base,k,flip=0,tone=None):
        q=h_.transpose(Image.FLIP_LEFT_RIGHT) if flip else h_
        if tone is not None: a=np.asarray(q,np.float32)/255; l=a[...,:3]; red=np.clip((l[...,0]-l[...,1]-.12)*4,0,1)*(l[...,0]<.93); L=l.mean(-1,keepdims=True); l=l*(1-red[...,None])+np.clip(L*1.75*np.array(tone),0,1)*red[...,None]; q=Image.fromarray((np.dstack([l,a[...,3]])*255).astype(np.uint8))
        q=q.resize((round(360*2*k),round(470*2*k)),Image.LANCZOS); im.alpha_composite(q,(round((cx+OX-180*k)*2),round((base-Y0+up-452*k)*2)))
    im.alpha_composite(g_,(0,up*2)); nb=Image.open('tr_near.png').convert('RGBA'); put(nb,-110,586,.60,1,(.62,.60,.72)); put(nb,518,585,.66,0,(.80,.62,.36)); put(nb,-222,584,.46,0,(.98,.52,.36)); put(nb,632,583,.44,1,(.50,.66,.66))
    im.save('/tmp/fore0.png'); hs=Image.open('tr_house.png').convert('RGBA'); hs=hs.resize((round(360*2*.98),round(470*2*.98)),Image.LANCZOS)
    # 餐厅的影子落在草上
    sh=Image.new('L',im.size); d=ImageDraw.Draw(sh); U=lambda x,y:((x+OX)*2,(y-Y0+up)*2); d.polygon([U(96,583),U(316,583),U(400,606),U(170,606)],fill=120); sh=cv2.GaussianBlur(np.asarray(sh),(0,0),9); im.paste(Image.new('RGBA',im.size,(40,20,40,255)),(0,0),Image.fromarray((sh.astype(np.float32)*np.asarray(im)[...,3]/255).astype(np.uint8)))
    bot=np.asarray(im).copy(); a=bot.astype(np.float32)/255; bl=cv2.GaussianBlur(np.clip(a[...,:3]-.62,0,1)*a[...,3:],(0,0),12); a[...,:3]=np.clip(a[...,:3]+bl*.4,0,1); Image.fromarray((a*255).astype(np.uint8)).save('tr_land.png')
    a=np.asarray(hs,np.float32)/255; bl=cv2.GaussianBlur(np.clip(a[...,:3]-.62,0,1)*a[...,3:],(0,0),16); a[...,:3]=np.clip(a[...,:3]+bl*.55,0,1); Image.fromarray((a*255).astype(np.uint8)).save('tr_home.png')
if __name__=='__main__':
    import sys
    if 'b' not in sys.argv[1:]: house(); house('tr_near',False)
    bg(); o=Image.new('RGBA',(1000,1700)); o.paste(Image.open('tr_sky.jpg').resize((1000,1750)),(0,0)); l=Image.open('tr_land.png'); l=l.resize((l.width//2,l.height//2)); h_=Image.open('tr_home.png'); h_=h_.resize((h_.width//2,h_.height//2)); o.alpha_composite(l,(0,820)); o.alpha_composite(h_,(300+round(200-180*.98),820+240+round(583-540-452*.98))); o.convert('RGB').save('/tmp/ho.png')
