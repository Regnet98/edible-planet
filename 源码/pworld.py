# 五颗星球的世界：星球、远中近景、地层贴图、障碍物、收工牌和按钮
from pfood import *
from numpy.fft import rfft2,irfft2
IDS=['sweet','pot','soda','fruit','burger']
os.makedirs('pw',exist_ok=True)
def pf(n): return Image.open(f'pf/{n}.png').convert('RGBA')
# ---- 会上下左右接得上的地层贴图 ----
TW,TH=500,853
def nz(r,s,ay=1.): f=np.fft.fftfreq(TH)[:,None]*ay; g_=np.fft.rfftfreq(TW)[None]; k=np.exp(-2*(np.pi*s)**2*(f*f+g_*g_)); n=irfft2(rfft2(r.standard_normal((TH,TW)))*k,(TH,TW)); return ((n-n.mean())/n.std()).astype(np.float32)
Yt,Xt=np.mgrid[0:TH,0:TW].astype(np.float32)
def shade(h,k=1.): gy,gx=(np.roll(h,-1,0)-np.roll(h,1,0))/2,(np.roll(h,-1,1)-np.roll(h,1,1))/2; n=np.sqrt(gx*gx+gy*gy+1/(k*k)); return (-gx*-.55-gy*-.65)/n+ (1/k)/n*.55, np.clip(((-gx*-.42-gy*-.5)/n+(1/k)/n*.76),0,1)**22
def wrapd(cx,cy): return (Xt-cx+TW/2)%TW-TW/2,(Yt-cy+TH/2)%TH-TH/2
def tile(name,st,seed,h,k=1.,gl=.12,con=.20,feats=(),wash=.0):
    d,sp=shade(h,k); v=np.clip(.52+con*(h-h.mean())/max(h.std(),1e-3)*.5+(d-.55)*.75,0,1); c=ramp(v,st)+sp[...,None]*gl
    for f in feats: c=f(c)
    c=c*(1-wash)+np.array([1,.97,.9])*wash; Image.fromarray((np.clip(c,0,1)*255).astype(np.uint8)).save(f'pw/{name}.jpg',quality=80)
def spots(n,r0,r1,col,seed,rx=1.,al=.9,hi=.35,rot=True): # 一颗颗：巧克力豆、籽、气泡
    def f(c):
        R=np.random.default_rng(seed); P_=[]; k=0
        while len(P_)<n and k<n*40:
            k+=1; x,y,q=R.uniform(0,TW),R.uniform(0,TH),R.uniform(r0,r1)
            if any(((x-a+TW/2)%TW-TW/2)**2+((y-b+TH/2)%TH-TH/2)**2<(q+e+6)**2 for a,b,e in P_): continue
            P_.append((x,y,q)); dx,dy=wrapd(x,y); a=R.uniform(0,3.14) if rot else 0; u=(dx*math.cos(a)+dy*math.sin(a))/(q*rx); w=(-dx*math.sin(a)+dy*math.cos(a))/q; d=np.sqrt(u*u+w*w); m=np.clip((1-d)*q/1.4,0,1)*al; sh=np.clip((1.25-np.hypot(u-.18/rx,w-.28))*q/3,0,1)*.30*(1-m); c=c*(1-sh[...,None]); t=np.clip(.55-.35*(u+w)*.6,0,1); cc=np.array(hexc(col)); q_=cc*(.55+.75*t[...,None])+np.clip(t[...,None]-.8,0,1)*hi*3; c=c*(1-m[...,None])+q_*m[...,None]
        return c
    return f
def rings(n,r0,r1,seed,col=(1,1,1)): # 空心的气泡
    def f(c):
        R=np.random.default_rng(seed)
        for _ in range(n): x,y,q=R.uniform(0,TW),R.uniform(0,TH),r0+(r1-r0)*R.uniform(0,1)**2; dx,dy=wrapd(x,y); d=np.hypot(dx,dy); m=np.clip(1-np.abs(d-q)/1.6,0,1)*.55+np.clip(1-np.hypot(dx+q*.35,dy+q*.4)/(q*.28+1),0,1)*.7+np.clip(1-d/q,0,1)*.10; c=c*(1-m[...,None])+np.array(col)*m[...,None]
        return c
    return f
def textures():
    r=np.random.default_rng(7); N=lambda s,ay=1.:nz(r,s,ay)
    lt=lambda c:[(0,C(c)[1][1]),(.35,C(c)[2][1]),(.62,C(c)[3][1]),(1,C(c)[4][1])]
    # 甜品：饼干、蛋糕、果冻、巧克力、焦糖
    tile('sweet0',lt('#dba461'),1,N(3)*1.1+N(12)*2+N(40)*3,.7,.05,feats=[spots(26,9,17,'#5a2c18',2,1.2)])
    h=N(2.2); pore=np.clip(-N(4)-.6,0,2)*-3; tile('sweet1',lt('#f2cf86'),1,h*.7+pore+N(30)*2,.8,.03,feats=[lambda c:c*(1-(q:=np.clip(9-np.abs((Yt+8*np.sin(Xt*.0251))%213.25-107),0,1)[...,None]))+np.array([1,.96,.92])*q])
    tile('sweet2',lt('#f07a9a'),1,N(26)*9+N(60)*10,.9,.5,feats=[rings(26,5,22,3)])
    sw=np.sin(Yt*2*np.pi/TH*6+N(46)*2.6+np.sin(Xt*2*np.pi/TW)*1.2); tile('sweet3',lt('#7c4226'),1,sw*5+N(30)*3,.9,.45)
    ck=np.abs(N(22)); tile('sweet4',[(0,'#2a0e04'),(.4,'#7a3408'),(.7,'#b8620f'),(1,'#e8a040')],1,-np.clip(.22-ck,0,1)*40+N(40)*4,.8,.5)
    # 火锅：清汤、番茄、菌菇、麻辣、牛油；右半边另铺一层红油
    fl=lambda a,b:np.sin(Yt*2*np.pi/TH*a+N(40)*2.4+np.sin(Xt*2*np.pi/TW*b)*1.6)
    tile('pot0',lt('#efd9a4'),1,fl(4,1)*5+N(24)*5,.8,.35,feats=[rings(20,8,26,4,(1,.98,.86)),spots(18,5,8,'#6aa83a',5,1.8),spots(8,6,9,'#c8342a',6,1.3)])
    tile('pot1',lt('#ea7444'),1,fl(5,1)*5+N(24)*5,.8,.35,feats=[rings(16,8,24,7,(1,.86,.6)),spots(14,6,10,'#6aa83a',8,1.6),spots(9,12,20,'#d83a22',9,1.2)])
    tile('pot2',lt('#c79c64'),1,fl(4,2)*5+N(24)*5,.8,.3,feats=[rings(14,8,24,10,(1,.94,.8)),spots(16,12,22,'#e8d4b0',11,1.4)])
    tile('pot3',lt('#c23a1c'),1,fl(6,1)*5+N(24)*5,.8,.4,feats=[rings(22,8,28,12,(1,.7,.4)),spots(26,5,9,'#8a120a',13,2.2),spots(40,2.4,3.6,'#3a1408',14)])
    tile('pot4',[(0,'#1c0604'),(.4,'#5a140a'),(.7,'#94280f'),(1,'#e0702c')],1,fl(5,2)*6+N(24)*5,.8,.45,feats=[spots(30,3,5,'#2a0c06',15),rings(12,10,30,16,(1,.5,.2))])
    tile('pot_r',lt('#d8482a'),1,fl(5,1)*5+N(20)*5,.8,.45,feats=[rings(26,6,24,17,(1,.78,.5)),spots(22,5,9,'#a81a10',18,2.3),spots(36,2.2,3.4,'#4a1a0a',19)])
    # 饮料：橙汁、汽水、绿茶、奶茶、可乐
    for i,(c,b,cc) in enumerate((('#ffab38',46,(1,.95,.76)),('#7cc8e4',70,(1,1,1)),('#a9c65c',30,(.96,1,.84)),('#d3a273',18,(1,.95,.86)),('#6a3018',54,(1,.8,.6)))): tile(f'soda{i}',lt(c),1,fl(3+i%2,1+i%2)*7+N(30)*7,.6,.5,feats=[rings(b,3,17,20+i,cc)]+([spots(22,9,15,'#7a4a2c',30,1,.34,.2)] if i==3 else [])+([spots(20,7,14,'#ffd27a',31,2.6,.35,0)] if i==0 else []))
    # 水果：青皮、西瓜瓤、橙子瓣、猕猴桃、果核
    st=np.sin(Xt*2*np.pi/TW*7+N(34)*1.9+N(9)*.3); tile('fruit0',lt('#7fb84a'),1,N(3)*.7+N(30)*2,.7,.22,feats=[lambda c:c*(1-np.clip(st*1.6-.3,0,1)[...,None]*np.array([.52,.34,.50]))])
    tile('fruit1',lt('#f2635c'),1,N(2.4)*.9+N(14)*2+N(40)*3,.7,.25,feats=[spots(30,6,9,'#2a1410',21,1.7,.95,.5)])
    vx=np.abs(np.sin(Xt*2*np.pi/TW*2+N(60)*.8)); cell=np.abs(N(9,.35)); tile('fruit2',lt('#ffa02c'),1,-np.clip(.24-cell,0,1)*14+N(30)*2,.7,.35,feats=[lambda c:c*(1-(q:=np.clip(1-vx*14,0,1)[...,None]*.85))+np.array([1,.94,.78])*q])
    ra=np.sin(Yt*2*np.pi/TH*40+N(26)*3); tile('fruit3',lt('#93cc3e'),1,ra*.9+N(20)*3,.7,.3,feats=[spots(46,4,6.5,'#1e1a12',22,2.0,.95,.5)])
    tile('fruit4',[(0,'#2a1208'),(.4,'#6a3a1c'),(.7,'#9c6434'),(1,'#d8a468')],1,np.sin(Yt*2*np.pi/TH*9+N(22)*3.4)*3+N(3)*.8+N(12)*2,.8,.12)
    # 汉堡：一条条风带，像木星
    def band(a,b=26): return np.sin(Yt*2*np.pi/TH*a+N(b,.22)*1.7)*4+N(5,.16)*1.6+N(16,.18)*3
    for i,(c,a) in enumerate((('#eebb6c',5),('#96cc52',6),('#ffc444',5),('#8a4a2a',6))): tile(f'burger{i}',lt(c),1,band(a),.7,.16,feats=[spots(26,6,8,'#fff0cc',40,1.7,.9,.2)] if i==0 else [spots(7,24,40,'#e86a2e',41,1.8,.22,.1)] if i==2 else [])
    tile('burger4',[(0,'#160805'),(.4,'#4a2010'),(.7,'#7c3c1e'),(1,'#c47a48')],1,band(6)+N(3)*1.4,.8,.16)
    # 神秘层
    q=np.minimum(np.abs((Xt%125)-62.5)/62.5,np.abs((Yt%106.6)-53.3)/53.3); wall=lambda w,h_:np.minimum(np.clip((62.5-np.abs((Xt%125)-62.5))/w,0,1),np.clip((TH/h_/2-np.abs((Yt%(TH/h_))-TH/h_/2))/w,0,1))
    tile('z_choco',lt('#6a3822'),1,wall(12,8)*14+N(30)*2,.8,.4); tile('z_candy',lt('#ffb0cc'),1,np.sin((Xt*2*np.pi/TW*3+Yt*2*np.pi/TH*5))*6+N(30)*2,.7,.4,feats=[lambda c:c*(1-(q:=np.clip(np.sin((Xt*2*np.pi/TW*3+Yt*2*np.pi/TH*5))*5,0,1)[...,None]*.6))+np.array([1,.99,.97])*q])
    wv=np.where((np.floor(Xt/62.5)+np.floor(Yt/53.3))%2>0,np.sin((Xt%62.5)/62.5*3.14),np.sin((Yt%53.3)/53.3*3.14)); tile('z_dimsum',lt('#d9ae62'),1,wv*9+N(2,.3)*.6,.7,.15); tile('z_veg',lt('#6cb044'),1,N(5)*2.4+N(1.8)*1+N(18)*3,.8,.14)
    tile('z_spicy',lt('#d42c18'),1,fl(7,2)*5+N(12)*3,.8,.5,feats=[spots(34,5,9,'#8a0e08',50,2.4),spots(60,2.4,3.8,'#4a1608',51)])
    tile('z_milk',lt('#dcb48a'),1,fl(4,1)*7+N(26)*5,.7,.4,feats=[spots(40,10,16,'#5a3018',52,1,.45,.3)]); tile('z_ice',lt('#a9dcf0'),1,N(3)*1.6+N(9)*2+np.abs(N(30))*4,.9,.35)
    tile('z_tropic',lt('#ffbf3a'),1,N(3,.4)*1.2+N(20)*4,.7,.3,feats=[spots(18,8,14,'#f0702e',53,1.8,.5,.2)]); tile('z_berry',lt('#7a4cb4'),1,N(14)*5+N(4)*1,.8,.4,feats=[spots(40,14,26,'#5a3aa8',54,1,.75,.5),spots(26,10,16,'#d83a6c',55,1,.8,.5)])
    tile('z_break',lt('#e2a64c'),1,wall(14,8)*-13+N(3)*.8,.8,.2); tile('z_sushi',lt('#f4ecdc'),1,N(5,.7)*3.4+N(2)*.6,.8,.2,feats=[spots(20,5,8,'#2a4a34',56,3,.85,.2)])
# ---- 障碍物：static 不动，roll 滚，wall 从墙边戳出来，spin 转圈 ----
def hz_():
    s=Pan(-90,-56,90,60,301); put(s,L_('M40 -6 C70 -14 84 -8 88 -4',7),WD,1); put(s,P('M-66 -20 C-62 34 -40 48 -4 48 C32 48 54 34 58 -20Z'),C('#c8743a'),1,gloss=1.4,tight=1.2,detail=s.n(3)*.4); put(s,O(-4,-22,63,17),C('#8a3c14'),.8,gloss=1.7,tight=1.5); put(s,unary_union([O(x,-20,11,8) for x in(-50,-26,14,40)]+[L_('M-50 -20 L-50 14',7),L_('M14 -20 L14 26',7),L_('M40 -20 L40 6',6)]).buffer(-1).buffer(1),C('#a04a18'),1,gloss=1.7,tight=1.5); s.save('pw/sweet_static')
    s=Pan(-116,-30,116,30,302); t=np.sin((s.X+s.Y)*.15); put(s,LineString([(-94,0),(94,0)]).buffer(19),C('#fff4ee'),1.05,gloss=1.4,tight=1.2,col=(np.tile(hexc('#ea2c40'),(s.h,s.w,1)),np.clip(t*5,0,1))); s.save('pw/sweet_roll')
    s=Pan(-330,-46,70,46,303); put(s,P('M-340 -40 C-200 -44 -90 -40 -14 -13 L-14 13 C-90 40 -200 44 -340 40Z'),C('#f6b8cc'),.9,detail=np.sin(s.X*.09+s.Y*.05)*1.2+s.n(20)*.8,gloss=.8,tight=.5); put(s,P('M-24 -17 L34 -9 L62 -3 L62 3 L34 9 L-24 17Z'),STL,1,gloss=1.3,tight=1.1,detail=np.sin(s.Y*.8)*.6); s.save('pw/sweet_wall')
    s=Pan(-66,-66,66,66,304)
    for i in range(8): a=i*45; put(s,RO(P('M0 0 C12 -24 30 -46 56 -30 C60 -14 34 -2 0 0Z'),a,origin=(0,0)),C(['#ff5a78','#ffd23c','#54c8e8','#8ad84a'][i%4]),1,gloss=1.4,tight=1.3)
    put(s,O(0,0,11),WHT,1,gloss=1.2); s.save('pw/sweet_spin')
    s=Pan(-92,-60,92,58,305); [put(s,O(q*66,-4,15,10),C('#8a4a2a'),1) for q in(-1,1)]; put(s,P('M-68 -18 C-66 34 -42 48 0 48 C42 48 66 34 68 -18Z'),C('#a8603a'),1,detail=s.n(3)*.8+np.sin(s.Y*.5)*.3,gloss=.7,tight=.4); put(s,O(0,-20,70,18),C('#5a2c18'),1); put(s,O(0,-21,60,13),C('#e04a24'),.7,gloss=1.6,tight=1.4); [put(s,O(x,-22+y,6,4),C(c),1,gloss=1) for x,y,c in((-30,2,'#6ab83a'),(-6,-4,'#fff4d8'),(22,2,'#6ab83a'),(38,-3,'#fff4d8'))]; s.save('pw/pot_static')
    s=Pan(-116,-34,116,34,306); put(s,LineString([(-96,0),(96,0)]).buffer(20,cap_style='flat').buffer(3),C('#a4b84a'),1,gloss=.9,tight=.7,mul=1-np.clip(1-np.abs(np.abs(s.X)-34)/3,0,1)[...,None]*.4,detail=s.n(9)*.3); [put(s,LineString([(x-3,0),(x+3,0)]).buffer(22,cap_style='flat').buffer(1.5),C('#c8d870'),1,gloss=.8,shadow=.3) for x in(-34,34)]; [put(s,O(q*98,0,5,18),C('#f0e6b8'),.8) for q in(-1,1)]; s.save('pw/pot_roll')
    s=Pan(-330,-40,70,40,307)
    for q in(-1,1): put(s,P(f'M-340 {q*20-8} L-150 {q*20-7} L60 {q*11-3} Q66 {q*11} 60 {q*11+3} L-150 {q*20+7} L-340 {q*20+8}Z'),C('#b8402a'),1,gloss=1.2,tight=1,detail=s.n(1.2)*.15); put(s,P(f'M-20 {q*14.4-4.6} L60 {q*11-3} Q66 {q*11} 60 {q*11+3} L-20 {q*14.4+4.6}Z'),C('#e8c070'),1,gloss=.9,shadow=.2)
    s.save('pw/pot_wall')
    s=Pan(-112,-50,60,50,308); put(s,LineString([(-104,0),(-36,0)]).buffer(7),WD,1,gloss=.7); put(s,LineString([(-40,0),(-28,0)]).buffer(5),STL,1); g_=O(8,0,44); put(s,g_,STL,.7,gloss=1.2); [put(s,O(8+q*math.cos(a),q*math.sin(a),4.4),C('#3a4048'),.7,shadow=0) for q,n in((0,1),(16,6),(31,12)) for a in np.linspace(0,6.28,n+1)[:-1]]; s.save('pw/pot_spin')
    s=Pan(-88,-58,88,58,309); [put(s,RO(RR(x-30,y-28,60,56,12),a),C('#b8e4f8'),.9,gloss=1.7,tight=1.6,detail=s.n(9)*1.0) for x,y,a in((-42,8,-12),(44,12,14),(2,-14,6))]; s.save('pw/soda_static')
    s=Pan(-116,-40,116,40,310); put(s,RR(-92,-31,184,62,12),C('#3aa06a'),1,gloss=1.5,tight=1.3,detail=s.n(20)*.4,col=(np.tile(hexc('#fff6e8'),(s.h,s.w,1)),np.clip(9-np.abs(s.X-8*np.sin(s.Y*.12))*1,0,1))); [put(s,RR(q*96-6,-28,12,56,5),STL,1,gloss=1.2) for q in(-1,1)]; s.save('pw/soda_roll')
    s=Pan(-330,-40,70,40,311); t=np.sin((s.X+s.Y*.8)*.085); put(s,LineString([(-340,0),(56,0)]).buffer(22,cap_style='flat'),C('#fff6ee'),1,gloss=1.3,tight=1.1,col=(np.tile(hexc('#f0503c'),(s.h,s.w,1)),np.clip(t*6,0,1))); put(s,O(56,0,8,22),C('#5a2018'),.6,shadow=0); s.save('pw/soda_wall')
    s=Pan(-66,-66,66,66,312); [put(s,RO(P('M0 0 L56 -23 Q62 0 56 23Z'),i*45,origin=(0,0)),C(['#ff6a8a','#ffd24a','#6ad0e0','#ff9a4a'][i%4]),.9,gloss=.6,detail=np.sin(np.hypot(s.X,s.Y)*.4)*.5) for i in range(8)]; put(s,O(0,0,8),WD,1); s.save('pw/soda_spin')
    s=Pan(-88,-56,88,56,313); put(s,P('M-74 0 C-74 -40 -36 -48 0 -46 C40 -46 76 -30 76 2 C74 34 36 46 -2 46 C-40 46 -74 36 -74 0Z'),C('#9a6a3c'),1,detail=np.sin(s.X*.22+s.n(7)*1.6)*2.4+s.n(3)*.9,gloss=.4,tight=.3); s.save('pw/fruit_static')
    s=Pan(-116,-30,116,30,314); put(s,LineString([(-104,0),(104,0)]).buffer(18,cap_style='flat').buffer(2),C('#8a4a7a'),1,gloss=.8); [put(s,LineString([(x-2,0),(x+2,0)]).buffer(20,cap_style='flat').buffer(1.4),C('#d8c890'),1,shadow=.3) for x in(-62,0,62)]; [put(s,O(q*105,0,4,17),C('#f4ecc0'),.8) for q in(-1,1)]; s.save('pw/fruit_roll')
    s=Pan(-330,-40,70,40,315); put(s,P('M-190 -26 L10 -26 C40 -24 58 -8 66 16 L-190 16Z'),STL,.7,gloss=1.4,tight=1.2,detail=s.n(20)*.8); put(s,P('M-340 -28 L-182 -30 L-182 20 L-340 20Z').buffer(3),C('#3a8a4a'),.9,gloss=.9); [put(s,O(x,-5,5),STL,1) for x in(-230,-290)]; s.save('pw/fruit_wall')
    s=Pan(-66,-66,66,66,316); [put(s,RO(P('M0 -8 C20 -16 46 -18 58 -6 C60 4 50 12 34 10 C18 10 8 8 0 8Z'),i*51.4,origin=(0,0)),C('#f8d23c'),1,gloss=1.2,tight=1) for i in range(7)]; put(s,O(0,0,17),C('#ffe88a'),1.1,gloss=1.4); s.save('pw/fruit_spin')
    s=Pan(-98,-46,98,46,317); put(s,P('M66 -11 L92 -5 L92 5 L66 11Z'),C('#fff0e0'),1); put(s,RR(52,-19,18,38,4),C('#fff0e0'),1); put(s,P('M-90 -26 C-92 -34 -80 -36 -70 -34 L30 -34 C44 -32 48 -20 56 -16 L56 16 C48 20 44 32 30 34 L-70 34 C-80 36 -92 34 -90 26Z'),C('#e02a22'),1,gloss=1.5,tight=1.3); put(s,RR(-60,-20,70,40,8),C('#fff4e4'),.5,gloss=.6,shadow=.2); put(s,O(-26,0,15,14),C('#e8342a'),.8,gloss=1); put(s,O(-26,-15,9,4),GRN,.8); s.save('pw/burger_static')
    s=Pan(-116,-32,116,32,318); put(s,P('M-104 -24 L-40 -20 C-24 -10 -10 -10 6 -16 C30 -28 70 -28 100 -22 L100 22 C70 28 30 28 6 16 C-10 10 -24 10 -40 20 L-104 24Z'),C('#7a3e20'),1.05,gloss=1.1,tight=.9,detail=s.n(4)*.3); put(s,RR(-112,-10,10,20,4),STL,1); s.save('pw/burger_roll')
    s=Pan(-330,-46,70,46,319); [put(s,P(f'M-340 {q*8-7} C-200 {q*10-7} -120 {q*34-6} 20 {q*30-7} Q60 {q*24-6} 66 {q*13} Q50 {q*30+7} 10 {q*36+4} C-120 {q*40+4} -200 {q*18+6} -340 {q*8+7}Z').buffer(2),STL,1,gloss=1.3,tight=1.1) for q in(-1,1)]; put(s,RR(-338,-16,70,32,8),C('#e0342a'),1,gloss=1); s.save('pw/burger_wall')
    s=Pan(-112,-48,62,48,320); put(s,LineString([(-104,0),(-40,0)]).buffer(8.5),C('#2a2a30'),1,gloss=1); put(s,LineString([(-44,0),(-16,0)]).buffer(5),STL,1); g_=RR(-22,-36,76,72,9); put(s,g_,STL,.7,gloss=1.3,tight=1.1,detail=s.n(20)*.6); [put(s,RR(-8,y-3.4,48,6.8,3),C('#3a4048'),.6,shadow=0) for y in(-18,0,18)]; s.save('pw/burger_spin')
# ---- 星球 ----
def globes():
    def ball(n,seed,c,**k): s=Pan(-100,-106,100,106,seed); put(s,O(0,4,88),C(c),1,**k); return s
    s=ball('sweet',331,'#dca35c',gloss=.6); dots(s,14,CHO,7,lambda x,y:y>8,4,1.2); put(s,P('M-84 -20 C-80 -70 -40 -90 0 -86 C44 -90 82 -66 84 -18 C86 0 74 6 70 -6 C66 -14 56 -10 56 6 C56 26 40 26 40 8 C40 -4 26 -4 24 12 C22 40 4 40 4 14 C4 0 -10 0 -12 10 C-14 28 -32 26 -32 6 C-34 -10 -46 -8 -48 4 C-52 22 -70 18 -70 0 C-72 -12 -84 -4 -84 -20Z'),C('#f68ab0'),1,gloss=1.3,tight=1.1); dots(s,30,[C('#ffe14a'),C('#6ad0f0'),C('#ffffff'),C('#8ae06a')],2.4,lambda x,y:y<-14 and abs(x)<72,5,2.6); put(s,O(6,-92,14),RED2,1,gloss=1.5,tight=1.5); s.save('pw/sweet_globe')
    s=Pan(-100,-106,100,106,332); r=np.hypot(s.X,s.Y-4); put(s,O(0,4,90),C('#c8963a'),1,gloss=1.4,tight=1.2); w=np.clip((s.X-26*np.sin((s.Y-4)*.036))*.6+.5,0,1); put(s,O(0,4,79),C('#f2ddaa'),.7,gloss=1.2,detail=np.sin(np.hypot(s.X,s.Y)*.2+s.n(12)*2)*1.0,col=(np.tile(hexc('#d8391e'),(s.h,s.w,1)),w),shadow=0); put(s,L_('M'+' L'.join(f'{26*math.sin((y-4)*.036):.1f} {y}' for y in range(-72,82,6)),4),C('#d8a040'),1.1,gloss=1.4); dots(s,9,C('#8a120a'),4,lambda x,y:x>26*math.sin((y-4)*.036)+12 and math.hypot(x,y-4)<66,6,2.2); dots(s,8,GRN,4,lambda x,y:x<26*math.sin((y-4)*.036)-12 and math.hypot(x,y-4)<66,7,1.6); [put(s,O(x,y,a),C('#fff4d8' if x<0 else '#ff9a5a'),.9,gloss=1.4,shadow=.3) for x,y,a in((-40,30,9),(-22,44,6),(44,-24,9),(50,30,7))]; s.save('pw/pot_globe')
    s=Pan(-100,-106,100,106,333); put(s,LineString([(24,-50),(52,-102)]).buffer(6.5),C('#f0503c'),1,gloss=1.2); put(s,O(0,4,88),C('#ffa830'),1,gloss=1.8,tight=1.6,detail=np.sin(s.Y*.12+s.n(16)*1.4)*1.5,col=(np.tile(hexc('#5abce0'),(s.h,s.w,1)),np.clip((s.Y-6-9*np.sin(s.X*.07))*.12,0,.95))); put(s,unary_union([O(x,-46-22*math.cos(x*.02),14,12) for x in range(-52,60,15)]).buffer(-1).buffer(1),C('#fffaf0'),1,gloss=.8,detail=s.n(4)*.5); [put(s,O(x,y,a),C('#e4f8ff'),1,gloss=1.8,tight=1.6,shadow=.2) for x,y,a in((-44,10,9),(-20,46,12),(34,30,8),(52,4,6),(14,66,6),(-54,48,5))]; s.save('pw/soda_globe')
    s=Pan(-100,-106,100,106,334); t=np.sin((s.X/(np.sqrt(np.clip(1-((s.Y-4)/90)**2,.05,1))*90))*7+s.n(9)*.9); put(s,O(0,4,88),C('#4aa03e'),1,gloss=1.3,mul=1-np.clip(t*2,0,1)[...,None]*np.array([.6,.45,.58])); w=O(0,4,88).intersection(P('M-14 -4 L110 -84 L110 76Z')); put(s,w,C('#d8eeb0'),.6,shadow=.2); put(s,O(0,4,80).intersection(P('M-8 -4 L110 -80 L110 72Z')),C('#f0463e'),.7,gloss=1.3,detail=s.n(2)*.5,shadow=0); [put(s,O(x,y,3.2,5.6,a),C('#241210'),1,shadow=.2) for x,y,a in((34,-14,-60),(50,2,-90),(34,14,-120),(62,-22,-60),(64,24,-110))]; lf(s,-14,-90,-150,24,10); put(s,L_('M0 -84 C0 -96 6 -100 12 -102',5),C('#7a5a2a'),1); s.save('pw/fruit_globe')
    s=Pan(-128,-106,128,106,335); ring=lambda f:unary_union([O(0,14,120,26,-14).difference(O(0,14,99,17,-14))]).intersection(f); from shapely.geometry import box as bx; m=ringm(s,ring(bx(-200,-200,200,200))); s.lay(m,s.puff(m,.5),C('#e8a43c'),1,.6,s.n(2)*1.2,shadow=0)
    B=[(-90,'#e2a048'),(-28,'#74c04a'),(-14,'#ffc83c'),(-2,'#e2402e'),(12,'#7a3e20'),(38,'#ffc83c'),(46,'#dc9a44')]; y=s.Y+s.n(16)*3+np.sin(s.X*.09)*2; col=np.zeros((s.h,s.w,3)); 
    for a,c in B: col=np.where((y>a)[...,None],hexc(c),col)
    put(s,O(0,4,86),C('#dc9a44'),1,gloss=1.1,detail=np.sin(y*.42)*.8+s.n(6)*.4,col=(col,np.full((s.h,s.w),.96))); dots(s,20,C('#fff2d0'),3,lambda x,y:y<-40,6,1.8); put(s,O(36,20,17,10),C('#e8402e'),.8,gloss=1.2,detail=np.cos(np.hypot(s.X-36,(s.Y-20)*1.7)*.8)*1); fr=O(0,14,120,26,-14).difference(O(0,14,99,17,-14)).intersection(P('M-140 14 L-140 120 L140 120 L140 -30Z').difference(P('M-140 40 L-140 -40 L140 -90 L140 -44Z'))); m=s.mask(fr) if fr.geom_type!='Polygon' else ringm(s,fr); s.lay(m,s.puff(m,.5),C('#e8a43c'),1,.6,s.n(2)*1.2,shadow=.6); s.save('pw/burger_globe')
def ns(*a): return 0
# ---- 远中近景：用食材搭出来的山和树 ----
SKY=dict(sweet=('#f9b9d2','#fdeee6'),pot=('#f0a878','#fbe8c8'),soda=('#74cfe8','#e8f8f0'),fruit=('#8fd4e4','#f2f6d2'),burger=('#f7c873','#fdf0d6'))
def comp(W_,H_,L,haze=None,hz=0):
    k=2.5; o=Image.new('RGBA',(int(W_*k),int(H_*k)))
    for n,x,yb,h,r in L: # 名字、中心 x、底边 y、高、歪
        a=n if isinstance(n,Image.Image) else pf(n); bb=a.getbbox(); a=a.crop(bb); z=h*k/a.height; a=a.resize((max(1,int(a.width*z)),max(1,int(a.height*z))),Image.LANCZOS)
        if r: a=a.rotate(-r,Image.BICUBIC,expand=True)
        o.alpha_composite(a,(max(0,int(x*k-a.width/2)),max(0,int(yb*k-a.height)))) if x*k-a.width/2>=0 and yb*k-a.height>=0 else o.paste(a,(int(x*k-a.width/2),int(yb*k-a.height)),a)
    if hz: q=np.asarray(o,np.float32); q[...,:3]=q[...,:3]*(1-hz)+np.array(hexc(haze))*255*hz; o=Image.fromarray(q.astype(np.uint8))
    return o
def hill(W_,H_,d,c,seed,det=None,gl=.5): s=Pan(0,0,W_,H_,seed); put(s,P(d),C(c),.8,detail=(s.n(4)*.5+s.n(14)*.8) if det is None else det(s),gloss=gl,tight=.3,shadow=0,iw=.6); s.save('/tmp/_h%d'%seed); return Image.open('/tmp/_h%d.png'%seed)
def lands():
    G_=dict(sweet=('#f6b0c8','#e8b878','#fff0e6'),pot=('#e8c890','#c88a4a','#d8432a'),soda=('#a8dcf0','#ffc060','#fffdf6'),fruit=('#8cc860','#78b84a','#6cb040'),burger=('#e8a850','#f0c050','#7cc848'))
    FAR=dict(sweet=[('cupcake',70,262,190,-3),('tower',214,262,232,0),('icecream',352,300,250,4),('macaron',140,270,64,0),('donut',292,272,86,8)],pot=[('baozi',84,262,150,0),('duck',228,262,142,0),('shaomai',352,262,168,3),('jiaozi',158,270,70,-4),('tofu',296,270,72,0)],soda=[('oj',64,262,186,-3),('punch',212,262,190,0),('boba',346,262,214,3),('coconut',136,270,92,0),('tea',282,270,80,0)],fruit=[('pineapple',66,262,216,-3),('melon',206,262,174,0),('apple',342,262,170,4),('strawberry',134,272,96,0),('kiwi',280,272,88,0)],burger=[('burger',206,262,200,0),('pizza',66,268,190,176),('fries',346,264,200,3),('onionring',132,272,86,0),('waffle',286,272,80,-6)])
    MID=dict(sweet=[('lolly',46,140,110,-6),('lolly',108,146,84,5),('gummy',178,148,64,0),('marsh',246,150,54,-5),('lolly',318,144,100,4),('candy',376,152,34,-14)],pot=[('broccoli',44,146,84,0),('chili',112,150,48,-60),('broccoli',176,150,58,0),('corn',250,150,84,4),('lotus',318,150,56,0),('carrot',378,152,30,-70)],soda=[('lemonade',44,148,92,-5),('popsicle',110,150,84,8),('taroball',182,152,44,0),('cheesetea',252,150,78,0),('shake',320,150,100,4),('pearls',378,152,40,0)],fruit=[('grape',44,146,90,0),('orange',112,150,62,0),('banana',184,152,46,-8),('dragon',254,150,72,0),('cherry',322,148,80,4),('blueberry',378,152,44,0)],burger=[('drumstick',46,150,62,-60),('fries',112,150,84,-4),('friedegg',186,152,34,0),('hotdog',252,152,38,-5),('taco',324,152,56,0),('nugget',380,152,38,0)])
    NEAR=dict(sweet=[('cherry',60,64,34,0),('marsh',330,66,30,8)],pot=[('chili',70,70,24,20),('fishball',340,66,28,0)],soda=[('lemonade',58,62,0.1,0),('popsicle',344,68,40,24)],fruit=[('strawberry',62,66,34,-8),('raspberry',338,66,34,8)],burger=[('nugget',64,66,26,0),('fries',340,64,40,8)])
    for i,n in enumerate(IDS):
        a,b,c=G_[n]; f=hill(428,304,'M-20 268 C60 214 130 246 200 232 C280 218 350 250 450 216 L450 330 L-20 330Z',a,340+i); comp(428,304,[(n_,x,y,h,r) for n_,x,y,h,r in FAR[n]]+[(f.crop((0,0,f.width,f.height)),214,304,304-0,0)] if 0 else FAR[n],SKY[n][1],.30).save(f'/tmp/_f.png'); o=Image.open('/tmp/_f.png'); f=f.resize(o.size,Image.LANCZOS); q=np.asarray(f,np.float32).copy(); q[...,:3]=q[...,:3]*.8+np.array(hexc(SKY[n][1]))*255*.2; o.alpha_composite(Image.fromarray(q.astype(np.uint8))); o.save(f'pw/{n}_far.png')
        m=hill(420,170,'M-20 128 C40 100 90 126 150 116 C220 104 280 130 340 112 C390 100 430 118 450 112 L450 190 L-20 190Z',b,350+i); o=comp(420,170,MID[n],SKY[n][1],.10); o.alpha_composite(m.resize(o.size,Image.LANCZOS)); o.save(f'pw/{n}_mid.png')
        e=hill(416,104,'M-10 58 C14 44 34 62 58 54 C84 44 104 64 130 56 C158 46 180 66 208 58 C236 48 258 66 284 56 C312 46 334 64 360 54 C384 46 404 60 430 52 L430 76 C404 100 388 78 362 88 C338 100 318 78 290 90 C262 100 244 78 214 90 C186 100 166 78 138 90 C110 100 92 78 64 88 C40 98 16 80 -10 90Z',c,360+i,(lambda s:s.n(2)*1.1+s.n(9)) if n in('fruit','burger') else None,1.0); o=comp(416,104,[q for q in NEAR[n] if q[3]>1]); o.alpha_composite(e.resize(o.size,Image.LANCZOS)); o.save(f'pw/{n}_near.png')
# ---- 收工牌、再来一次、回餐厅 ----
def boards():
    hs=Image.open('k_home.png').convert('RGBA').crop((36,48,142,150)); _m=Image.new('L',hs.size); ImageDraw.Draw(_m).rounded_rectangle((1,1,104,100),16,fill=255); hs.putalpha(_m)
    def three(s,cs,**k): [put(s,RR(8,5+i*37,294,34,7),C(c),.8,shadow=.6,**k) for i,c in enumerate(cs)]
    def board(n,s):
        s.save('/tmp/_b'); Image.open('/tmp/_b.png').resize((620,232),Image.LANCZOS).save(f'pw/{n}_board.png')
    s=Pan(0,0,310,116,371); three(s,('#8a4c2e','#7c4228','#8a4c2e'),gloss=1,tight=.8,detail=s.n(20)*.5); put(s,P('M6 2 L304 2 L304 14 C298 26 288 22 284 14 C278 30 262 30 258 16 C250 24 240 20 236 14 L74 14 C70 26 56 26 52 14 C46 32 30 30 26 14 C20 22 8 22 6 12Z').buffer(1.5),C('#f890b4'),1,gloss=1.3,tight=1.1); dots(s,26,[C('#ffe14a'),C('#6ad0f0'),C('#ffffff')],1.8,lambda x,y:y<11,5,2.6); board('sweet',s)
    s=Pan(0,0,310,116,372); put(s,RR(6,4,298,108,9),C('#c8963a'),1,gloss=1.4,tight=1.2); put(s,RR(14,11,282,94,5),C('#9a2418'),.6,gloss=.9,detail=s.n(1.6,)*.12+np.sin(s.Y*.5+s.n(12))*.2,shadow=.3); [put(s,L_(f'M{x} {y} L{x+q*14} {y} L{x+q*14} {y+w*12} L{x+q*5} {y+w*12} L{x+q*5} {y+w*6}',1.6),C('#e8b84a'),1,shadow=0) for x,y,q,w in((19,17,1,1),(291,17,-1,1),(19,99,1,-1),(291,99,-1,-1))]; board('pot',s)
    s=Pan(0,0,310,116,373); three(s,('#8ed0ee','#7cc4e6','#8ed0ee'),gloss=1.7,tight=1.6,detail=s.n(8)*1.2); [put(s,O(x,y,r),C('#eefaff'),1,gloss=1.8,tight=1.6,shadow=.2) for x,y,r in((22,20,6),(34,30,3.6),(288,98,6),(276,88,3.6),(20,64,4),(292,52,4.6),(26,100,4))]; board('soda',s)
    s=Pan(0,0,310,116,374); put(s,RR(4,2,302,112,20),C('#4a9a3a'),1,gloss=1.2,mul=1-np.clip(np.sin(s.X*.2+s.n(8))*2,0,1)[...,None]*np.array([.45,.3,.42])); put(s,RR(12,9,286,98,14),C('#e4f2bc'),.5,shadow=.2); put(s,RR(17,14,276,88,11),C('#dc3a34'),.6,gloss=1,detail=s.n(2)*.5,shadow=0); [put(s,O(x,y,2.8,4.8,a),C('#241210'),1,shadow=.2) for x,y,a in((30,28,20),(42,92,-20),(280,30,-20),(268,92,20),(28,62,0),(284,64,0))]; board('fruit',s)
    s=Pan(0,0,310,116,375); put(s,RR(4,2,302,112,14),C('#d8342a'),1,gloss=1.3,tight=1); ck=((np.floor(s.X/11)+np.floor(s.Y/11))%2); put(s,RR(14,10,282,96,6),C('#c89a5c'),.4,gloss=.3,detail=s.n(1.6)*.3,shadow=.4,mul=(1-.10*ck)[...,None]*np.ones(3)); board('burger',s)
    BT=dict(sweet='#f47aa6',pot='#e8a83a',soda='#ff9a24',fruit='#6cb83c',burger='#dc9a44')
    for i,(n,c) in enumerate(BT.items()):
        s=Pan(-90,-36,90,36,380+i); put(s,RR(-84,-26,168,54,26),C(c),1,gloss=1.4 if n!='burger' else .9,tight=1.1,detail=s.n(9)*.6,mul=1-np.clip(np.sin(s.X*.2+s.n(8))*2,0,1)[...,None]*np.array([.35,.2,.3]) if n=='fruit' else None)
        if n=='sweet': dots(s,40,[C('#ffe14a'),C('#6ad0f0'),C('#ffffff')],2,lambda x,y:abs(x)>50,5,2.6)
        if n=='pot': [put(s,O(q*66,-2,17,22),C('#ffd05a'),1,gloss=1.4) for q in(-1,1)]
        if n=='soda': [put(s,O(x,y,r),C('#fff0c0'),1,gloss=1.7,shadow=.2) for x,y,r in((-68,-6,6),(-58,8,4),(64,6,6),(70,-8,4),(54,-12,3))]
        if n=='burger': dots(s,26,C('#fff2d0'),2.6,lambda x,y:abs(x)>46 or y<-14,5,1.8)
        s.save('/tmp/_b'); Image.open('/tmp/_b.png').resize((432,173),Image.LANCZOS).save(f'pw/{n}_go.png')
        s=Pan(0,0,180,88,390+i); [put(s,L_(f'M{x} 0 L{x} 18',3),C('#5a3a28'),1,shadow=0) for x in(40,140)]; put(s,RR(6,14,168,68,10),C({'sweet':'#8a4c2e','pot':'#9a2418','soda':'#7cc4e6','fruit':'#4a9a3a','burger':'#d8342a'}[n]),.8,gloss=1.1,tight=.9,detail=s.n(9)*.6); s.save('/tmp/_b'); o=Image.open('/tmp/_b.png').resize((360,176),Image.LANCZOS); o.alpha_composite(hs,(24,48)); o.save(f'pw/{n}_home.png')
if __name__=='__main__':
    J=sys.argv[1:] or ['textures','hz_','globes','lands','boards']
    for j in J: globals()[j](); print(j)
