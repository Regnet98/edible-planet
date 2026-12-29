# 餐厅里面：木筋墙、窗外的黄昏、柜台、能滑的操作台（菜板 | 煎锅 | 研发机）、冰窖抽屉
from house import *
import sys
def grain(s,ang=0,f=2.2,seed=0): # 木纹
    a=math.radians(ang); u=s.X*math.cos(a)+s.Y*math.sin(a); v=-s.X*math.sin(a)+s.Y*math.cos(a); return np.sin(v*f+1.7*np.sin(u*.035+seed)+.8*np.sin(u*.011+v*.05))+.6*np.sin(v*f*2.3+np.sin(u*.06+seed)*1.6)
def pic_(s,m,im,k=.95): # 一块发光的画面，比如窗外
    a=np.asarray(im,np.float32)/255; M=m[...,None]; s.C=s.C*(1-M); s.H=np.where(m>.5,0,s.H); s.E=s.E*(1-M)+a*M*k; s.A=np.maximum(s.A,m)
def room():
    W,H=400,384; s=Scene(W,H,71); X,Y=s.X,s.Y; full=np.ones((s.h,s.w),np.float32)
    s.add(full,'#f2dfb8',2,.01,s.n(1.2)*.10+s.n(9)*.5,mul=1+s.n(24)*.03,base=0)
    # 地板：往里收的木板
    fl=np.clip((Y-298)*2,0,1); a=(X-215)/np.maximum(Y-150,1)*9; pl=np.abs(a-np.round(a)); R=np.random.default_rng(3).random(200); s.add(fl,'#b0703c',0,.01,-np.clip(1-pl/.03,0,1)*1.2+.08*np.sin(a*26),mul=(.82+.26*R[np.round(a).astype(int)%200]+.05*np.sin(a*26+Y*.05)).astype(np.float32),base=1)
    # 墙裙
    w=np.clip((Y-214)*2,0,1)*np.clip((300-Y)*2,0,1); v=X/17; d=np.abs(v-np.round(v)); s.add(w,'#7c3b20',3,1,-np.clip(1-d/.06,0,1)*1.6+grain(s,90,2.0)*.12,mul=1+grain(s,90,2.0)*.05,base=2)
    # 窗：外面是小镇的黄昏
    sky=Image.open('tr_sky.jpg').convert('RGB').crop((60,560,60+392,1120)).resize((round(W*s.q),round(W*s.q*560/392)),Image.LANCZOS); wx,wy,ww,wh=22,50,92,122
    s.add(s.rr(wx-8,wy-8,ww+16,wh+16,3),WD,7,2.4,grain(s,0,2)*.12,mul=1+grain(s,0,2)*.05); m=s.rr(wx,wy,ww,wh,2); c=Image.new('RGB',(s.w,s.h)); c.paste(sky.resize((round(ww*s.q),round(wh*s.q)),Image.LANCZOS),(round(wx*s.q),round(wy*s.q))); near=Image.open('tr_near.png').convert('RGBA')
    for x,k,fl_ in((40,.13,0),(86,.16,1)): n=near.resize((round(360*s.q*k),round(470*s.q*k)),Image.LANCZOS); n=n.transpose(Image.FLIP_LEFT_RIGHT) if fl_ else n; c.paste(n,(round((x-180*k)*s.q),round((wy+wh-14-452*k)*s.q)),n)
    d=ImageDraw.Draw(c); d.rectangle((wx*2,(wy+wh-15)*2,(wx+ww)*2,(wy+wh)*2),fill='#6f7f3c'); pic_(s,m,c)
    for r in((wx+ww/2-2,wy,4,wh),(wx,wy+wh*.38,ww,4)): s.add(s.rr(*r,.8),'#fbf3e2',5,1.4,base=2)
    for q in(-1,1): # 红格子小窗帘
        x0=wx-10 if q<0 else wx+ww-20; P=[(x0,wy-4),(x0+30,wy-4),(x0+(18 if q<0 else 30),wy+72),(x0+(0 if q<0 else 12),wy+72)]; m=s.poly(P); ch=((np.floor(X/4.2)%2)+(np.floor(Y/4.2)%2))*.5; col=hexc('#fff4e4')*(1-ch[...,None])+hexc('#cf3a2a')*ch[...,None]; s.add(m,col,4,1.2,np.sin(X*.85+Y*.05*q)*1.5,base=6)
    s.add(s.rr(wx-16,wy-13,ww+32,5,2.5),'#c98a2e',4,2.4,gloss=.6,base=9); s.add(s.rr(wx-12,wy+wh+6,ww+24,7,2),WD,9,2,base=3)
    # 门：开着，客人从这里进来
    dx,dy,dw,dh=300,84,78,216; arch=lambda e:[(dx-e,dy+dh)]+[(dx+dw/2-(dw/2+e)*math.cos(t),dy+40-(40+e)*math.sin(t)) for t in np.linspace(0,math.pi,24)]+[(dx+dw+e,dy+dh)]
    s.add(s.poly(arch(10)),WD,8,2.4,grain(s,90,2)*.12,mul=1+grain(s,90,2)*.05); m=s.poly(arch(0)); c=Image.new('RGB',(s.w,s.h)); c.paste(sky.resize((round((dw+8)*s.q),round((dh-20)*s.q)),Image.LANCZOS),(round((dx-4)*s.q),round(dy*s.q))); n=near.resize((round(360*s.q*.26),round(470*s.q*.26)),Image.LANCZOS); c.paste(n,(round((dx+18-180*.26)*s.q),round((dy+dh-46-452*.26)*s.q)),n); d=ImageDraw.Draw(c); d.rectangle((dx*2-10,(dy+dh-48)*2,(dx+dw+6)*2,(dy+dh)*2),fill='#7c8a40'); d.polygon([((dx+26)*2,(dy+dh-48)*2),((dx+44)*2,(dy+dh-48)*2),((dx+74)*2,(dy+dh)*2),((dx+4)*2,(dy+dh)*2)],fill='#dcc090'); c=Image.fromarray(cv2.GaussianBlur(np.asarray(c),(0,0),.8)); pic_(s,m,c)
    # 梁
    b=lambda *a,**k:beam(s,*a,**k); b(-10,14,410,14,24,9); b(-10,211,290,211,11,6); b(388,211,410,211,11,6); b(4,20,4,300,15,7); b(396,20,396,300,15,7); b(136,26,136,206,12,6); b(278,26,278,206,12,6); b(142,64,176,28,9,5); b(272,64,238,28,9,5)
    # 架子：盘子、罐子、杯子
    for y in(116,176):
        s.add(s.rr(146,y,122,7,1.5),'#8a4424',11,1.6,grain(s,0,2)*.12,base=3); 
        for x in(156,250): s.add(s.rr(x,y+7,5,11,2),'#5a2414',7,2,base=3)
    for i,(x,c_) in enumerate(((161,'#fbf3e4'),(186,'#e9f0ee'),(211,'#fbf3e4'))): s.add(s.ell(x,102,14.5,14.5),c_,6,4,gloss=.5,base=4); s.add(s.ell(x,102,9.5,9.5),c_,-1.4,1.4); r=np.exp(-((np.hypot(X-x,Y-102)-12)/1.0)**2)*s.ell(x,102,14,14); s.C=s.C*(1-r[...,None]*.75)+hexc(['#c8382a','#3a6a9a','#c8382a'][i])*r[...,None]*.75
    s.add(s.rr(232,96,13,20,2),'#d8d0c4',7,5,gloss=.9,base=5); s.add(s.rr(249,90,13,26,3),'#a85a2a',8,5,gloss=.6,base=5)
    for x,c_,l in((156,'#c8462e','#f0d8b0'),(174,'#8aa83a','#f0d8b0'),(192,'#e8b23a','#f0d8b0'),(210,'#7a3a8a','#f0d8b0')): s.add(s.rr(x-7.5,154,15,22,4),c_,8,6,gloss=1.,base=5); s.add(s.rr(x-6.5,150,13,5.5,1.5),l,9,2,base=6); s.add(s.rr(x-5,162,10,8,1),'#fff6e2',1,.6)
    for x in(230,247): s.add(s.rr(x-7,157,14,19,2.5),'#b8c4c8',9,5,gloss=.9,base=5); t=s.ell(x+9.5,167,5.5,6.5)*(1-s.ell(x+9.5,167,3,4)); s.add(t,'#b8c4c8',6,2,gloss=.9,base=4)
    s.H-=0
    # 从房顶垂下来的灯
    for x,y in((78,20),(206,20)): pass
    for x,l in((205,52),):
        s.add(s.rr(x-.9,20,1.8,l-14,.5),'#2a1c18',12,.8,base=6); m=s.poly([(x-7,l-10),(x+7,l-10),(x+23,l+9),(x-23,l+9)]); s.add(m,'#2f6a4a',16,7,gloss=.8,base=8); s.glow(s.ell(x,l+10,15,4),'#fff0b0')
    c=s.light(k=.9,reach=16,ao=.07,amb=(.60,.52,.50),sun=(1.10,.94,.74)); lamp=np.exp(-(((X-205)/150)**2+((Y-110)/110)**2))*.34*np.clip((Y-50)/14,0,1)+np.exp(-(((X-338)/70)**2+((Y-330)/60)**2))*.25; c=c*(1+lamp[...,None]*np.array([1,.8,.45])); c=1-np.exp(-c*1.5); c/=1-math.exp(-1.5); bl=cv2.GaussianBlur(np.clip(c-.72,0,1),(0,0),18); c=c+bl*.5; Image.fromarray((np.clip(c,0,1)*255).astype(np.uint8)).save('sh_room.jpg',quality=88)
def counter():
    s=Scene(400,74,72); g=grain(s,0,1.5,2); s.add(s.rr(-10,3,420,48,3),'#c98a4c',12,3,g*.16,mul=1+g*.06+s.n(20)*.04,base=0); 
    for x in(118,262): k=np.exp(-((s.X-x)/.8)**2)*(s.Y<51); s.H-=k*1.2; s.C*=(1-k*.3)[...,None]
    g=grain(s,0,2.4,5); s.add(s.rr(-10,46,420,16,3),WD,9,3,g*.14,mul=1+g*.06,base=0)
    for x in range(14,400,31): s.add(s.poly([(x-3.4,54),(x,51),(x+3.4,54),(x,60)]),'#f0cf8a',.8,.6)
    x,y=30,30; s.add(s.ell(x,y+7,19,7),'#5a2414',4,2,base=10); s.add(s.poly([(x-15,y+6)]+[(x-15*math.cos(t),y+6-21*math.sin(t)) for t in np.linspace(0,math.pi,24)]+[(x+15,y+6)]),'#e8b23a',18,13,gloss=1.2,base=12); s.add(s.ell(x,y-16.5,3.6,3.2),'#f2c95a',8,3,gloss=1,base=26)   # 柜台铃
    c=s.light(reach=14,ao=.07,amb=(.62,.55,.52),sun=(1.08,.94,.76)); s.out(c,'sh_counter')
def bench():
    W,H=1200,206; s=Scene(W,H,73); X,Y=s.X,s.Y; g=grain(s,0,.95,1); row=np.floor(Y/41.5); T=np.random.default_rng(8).random(20)[row.astype(int)%20]; f=np.abs(Y/41.5-np.round(Y/41.5))*41.5
    s.add(np.ones((s.h,s.w),np.float32),'#d9a565',2,.01,g*.14-np.clip(1-f/.9,0,1)*1.5+s.n(.7)*.03,mul=(1+g*.045+(T-.5)*.12+s.n(26)*.035).astype(np.float32),base=0)
    # 灶台：铁板，两个火眼
    s.add(s.rr(414,8,372,186,16),'#c9893a',5,3,gloss=.7,base=2); s.add(s.rr(420,14,360,174,12),'#3a3634',3,3,s.n(.9)*.10+s.n(7)*.25,mul=1+s.n(3)*.06,gloss=.35,base=5)
    x=600; s.add(s.ell(x,92,96,80),'#242020',-3,4,base=7)
    for r in(1.,.76,.52,.28): e=np.hypot((X-x)/96,(Y-92)/80); k=np.exp(-((e-r*.93)/.024)**2); s.H+=k*2.4; s.C=s.C*(1-k[...,None]*.5)+hexc('#6a625c')*k[...,None]*.5
    # 菜板
    g2=grain(s,0,1.5,9); s.add(s.rr(40,20,268,164,18),'#efcb8c',10,4,g2*.13,mul=1+g2*.055+s.n(14)*.03,base=2); m=s.rr(54,34,240,136,12)-s.rr(60,40,228,124,9); s.H-=np.clip(m,0,1)*2.2; s.C*=(1-np.clip(m,0,1)*.12)[...,None]; o=s.ell(290,102,8,8); s.add(o,'#b98244',-6,2)
    for i in range(30): x,y,t,l=s.r.uniform(80,270),s.r.uniform(55,150),s.r.normal(1.2,.3),s.r.uniform(10,34); u=(X-x)*math.cos(t)+(Y-y)*math.sin(t); v=-(X-x)*math.sin(t)+(Y-y)*math.cos(t); k=np.exp(-(v/.5)**2)*np.clip((l/2-np.abs(u))/4,0,1); s.H-=k*.7; s.C*=(1-k*.10)[...,None]
    c=s.light(reach=12,ao=.06,amb=(.63,.57,.54),sun=(1.06,.94,.78)); c=1-np.exp(-c*1.5); c/=1-math.exp(-1.5); Image.fromarray((np.clip(c,0,1)*255).astype(np.uint8)).save('sh_bench.jpg',quality=88)
def bits_():
    # 煎锅（从上往下看，把手朝自己）
    s=Scene(176,206,74); x,y=88,80; s.add(s.poly([(x-10,y+50),(x+10,y+50),(x+13,y+118),(x-13,y+118)]),'#6a2e18',11,8,grain(s,90,2)*.12,gloss=.4,base=4); s.add(s.poly([(x-12,y+50),(x+12,y+50),(x+10,y+72),(x-10,y+72)]),'#8a8480',12,5,gloss=.8,base=5); s.add(s.ell(x,y+110,4,4),'#2a120a',-5,1.5)
    s.add(s.ell(x,y,76,67),'#4a4644',16,5,gloss=.9,base=2); s.add(s.ell(x,y,69,60.5),'#2c2827',-9,9,s.n(1.4)*.10,mul=1+s.n(8)*.10,gloss=.5); r=np.hypot((s.X-x)/69,(s.Y-y)/60.5); s.H+=np.sin(r*46)*.10*(r<.8); s.G=np.where(r<.9,.25+.35*np.clip(s.n(9),0,1),s.G); c=s.light(reach=12,ao=.05,amb=(.64,.58,.56),sun=(1.08,.95,.8)); s.shadow=1; out_(s,c,'sh_pan')
    # 菜刀
    s=Scene(64,190,75); s.add(s.rr(23,118,18,62,8),'#6a2e18',9,7,grain(s,90,2.2)*.12,gloss=.4,base=3); 
    for yy in(134,150,166): s.add(s.ell(32,yy,2.4,2.4),'#e8c878',1.5,1.5,gloss=.9)
    s.add(s.poly([(14,10),(46,14),(50,26),(50,118),(14,118)]),'#cfd2d2',4,3,s.n(.4,8)*.05,gloss=.9,base=3); e=np.clip(1-(s.X-14)/7,0,1)*(s.X>13)*(s.Y>9)*(s.Y<118); s.C+=e[...,None]*.16; s.add(s.ell(42,26,3,3),'#6a4a30',-3,1); out_(s,s.light(reach=8,amb=(.66,.62,.6)),'sh_knife')
    # 盘子
    s=Scene(116,66,76); s.X=s.X-8; s.Y=s.Y-4; s.add(s.ell(50,28,44,22),'#fffaf0',7,8,gloss=.6,base=1); s.add(s.ell(50,28,29,13.5),'#fffaf0',-3,4); r=np.hypot((s.X-50)/44,(s.Y-28)/22); k=np.exp(-((r-.88)/.035)**2); s.C=s.C*(1-k[...,None]*.8)+hexc('#cf3a2a')*k[...,None]*.8; out_(s,s.light(reach=6,amb=(.70,.66,.64)),'sh_plate')
    # 冰窖抽屉
    s=Scene(400,100,77); g=grain(s,0,1.7,3); s.add(np.ones((s.h,s.w),np.float32),'#8a4626',8,.01,g*.14,mul=1+g*.06,base=0); m=s.rr(8,10,384,84,9); s.add(m,'#cfe6ee',-6,5,s.n(3)*.8+s.n(9)*1.2,mul=1+s.n(7)*.05,gloss=.5)
    k=np.clip(1-edt(m>.5)/s.q/9+s.n(2)*.3,0,1)*m; s.C=s.C*(1-k[...,None]*.7)+hexc('#ffffff')*k[...,None]*.7; s.H+=k*2.5
    c=s.light(reach=10,ao=.07,amb=(.66,.64,.68),sun=(1.0,.94,.84)); c=1-np.exp(-c*1.5); c/=1-math.exp(-1.5); Image.fromarray((np.clip(c,0,1)*255).astype(np.uint8)).save('sh_tray.jpg',quality=88)
def pots(): # 炒锅、炸锅、蒸笼、大盘子。中心都在 (110,92)
    L=dict(reach=12,ao=.05,amb=(.64,.58,.56),sun=(1.08,.95,.8)); x,y=110,92
    s=Scene(220,214,81); s.add(s.poly([(x-9,y+66),(x+9,y+66),(x+12,y+116),(x-12,y+116)]),'#c98a4c',11,8,grain(s,90,2)*.12,gloss=.4,base=4); s.add(s.rr(x-11,y+66,22,14,3),'#5a5450',13,5,gloss=.8,base=5); m=s.rr(x-20,y-90,40,18,8)-s.rr(x-12,y-84,24,20,5); s.add(np.clip(m,0,1),'#5a5450',12,5,gloss=.8,base=3)
    s.add(s.ell(x,y,88,77),'#5c5652',18,4,gloss=1.,base=2); m=s.ell(x,y,82,71.5); r=np.hypot((s.X-x)/82,(s.Y-y)/71.5); s.add(m,'#3a3431',-3,1.5); s.H-=np.sqrt(np.clip(1-r*r,0,1))*26*m; f=np.sin(np.arctan2(s.Y-y,s.X-x)*40+s.n(4)*2)*.05*(r>.4); s.C*=(1+f+.10*s.n(10)*.5)[...,None]; s.G=s.G*(1-m)+m*(.3+.5*np.exp(-((r-.78)/.07)**2)); out_(s,s.light(**L),'sh_wok')
    s=Scene(220,214,82)
    for q in(-1,1): m=s.rr(x+q*88-15,y-17,30,34,10)-s.rr(x+q*88-7,y-8,14,16,5); s.add(np.clip(m,0,1),'#8a8480',13,5,gloss=.8,base=3)
    s.add(s.rr(x-6,y+66,12,52,5),'#8a8480',12,5,gloss=.8,base=8); s.add(s.rr(x-9,y+92,18,30,7),'#a8321f',15,7,gloss=.7,base=8)
    s.add(s.ell(x,y,84,73),'#a8a29c',22,6,gloss=1.1,base=2); m=s.ell(x,y,76,65.5); s.add(m,'#6a625c',-8,3); m=s.ell(x,y,73,62.5); s.add(m,'#e8a21e',-2,2,s.n(7)*.8,mul=1+s.n(12)*.05,gloss=1.1); r=np.hypot((s.X-x)/73,(s.Y-y)/62.5); s.C=s.C*(1-(np.clip(r-.72,0,1)*1.3*m)[...,None])
    d=np.minimum(np.abs(((s.X+s.Y)/11)%1-.5),np.abs(((s.X-s.Y)/11)%1-.5)); k=np.clip(1-(.5-d)/.07,0,1); k=np.clip((np.abs(np.abs(d))<.07).astype(np.float32),0,1)*s.ell(x,y,66,56); s.H+=k*1.6; s.C=s.C*(1-k[...,None]*.42)+hexc('#fff0c8')*k[...,None]*.42; e=np.exp(-((np.hypot((s.X-x)/66,(s.Y-y)/56)-1)/.03)**2); s.H+=e*4; s.C=s.C*(1-e[...,None]*.8)+hexc('#c8c2ba')*e[...,None]*.8; out_(s,s.light(**L),'sh_fryer')
    s=Scene(220,214,83); s.add(s.ell(x,y+7,90,79),'#8a8480',8,5,gloss=.9,base=1); g=np.sin(np.arctan2((s.Y-y)/74,(s.X-x)/84)*60); s.add(s.ell(x,y,84,73),'#dcae66',24,5,g*.25,mul=1+g*.05,base=3); r=np.hypot((s.X-x)/84,(s.Y-y)/73)
    k=np.exp(-((r-.94)/.012)**2); s.H-=k*1.6; s.C*=(1-k*.25)[...,None]; m=s.ell(x,y,72,62); s.add(m,'#c8924a',-11,2); u=(s.X-x)/9.5; sl=np.abs(u-np.round(u)); s.H-=np.clip((sl-.38)*14,0,1)*3*m; s.C*=(1-np.clip((sl-.38)*14,0,1)*.55*m)[...,None]; gg=grain(s,90,2.6); s.C*=(1+gg*.05*m)[...,None]
    for q in(-26,26): s.add(s.rr(x-70,y+q-4,140,8,3)*m,'#b87f3a',-3,2)
    out_(s,s.light(**L),'sh_steamer')
    s=Scene(320,276,84); x,y=160,136; s.add(s.ell(x,y,148,124),'#fffaf1',12,10,gloss=.6,base=1); r=np.hypot((s.X-x)/148,(s.Y-y)/124); m=s.ell(x,y,112,92); s.add(m,'#fffaf1',-5,9,gloss=.25); k=np.exp(-((r-.925)/.016)**2); s.C=s.C*(1-k[...,None]*.85)+hexc('#cf3a2a')*k[...,None]*.85; k=np.exp(-((r-.875)/.006)**2); s.C=s.C*(1-k[...,None]*.6)+hexc('#cf3a2a')*k[...,None]*.6; out_(s,s.light(reach=10,ao=.05,amb=(.70,.66,.64),sun=(1.0,.92,.80)),'sh_dish',(5,7),5,.42)
    # 酱瓶和欧芹碟
    for n,c1,c2 in(('ketchup','#d8301f','#fff4e4'),('mustard','#eab020','#7a3a14'),('cream','#fff6e6','#3f7a8a')):
        s=Scene(46,62,85); s.add(s.poly([(20,6),(26,6),(28,20),(18,20)]),c2,9,4,gloss=.6,base=2); s.add(s.rr(13,17,20,7,2.5),c2,12,3,gloss=.6,base=2); s.add(s.rr(9,22,28,34,8),c1,13,10,gloss=1.,base=2); s.add(s.rr(13,33,20,13,2.5),'#fffaf0' if n!='cream' else '#3f7a8a',.8,1); s.add(s.ell(23,39.5,3.6,3.6),c1 if n!='cream' else '#fffaf0',.8,1.5); out_(s,s.light(reach=8,amb=(.66,.60,.58)),'sh_'+n,(2,3),2.2,.4)
    s=Scene(46,46,86); s.add(s.ell(23,23,18,17),'#fffaf1',6,5,gloss=.5,base=1); s.add(s.ell(23,23,13.5,12.5),'#e6ddd0',-3,3)
    for i in range(60): a,d=s.r.uniform(0,6.3),11*math.sqrt(s.r.uniform(0,1)); s.add(s.ell(23+d*math.cos(a),23+d*math.sin(a)*.9,s.r.uniform(1.4,2.8),s.r.uniform(1.2,2.2)),['#3f7a28','#5c9a34','#2f6420'][s.r.integers(3)],1.8,1.4)
    out_(s,s.light(reach=6),'sh_herb',(2,3),2.2,.4)
def out_(s,c,n,off=(4,5),blur=3.5,al=.45):
    sh=np.roll(B(s.A,blur*s.q),(int(off[1]*s.q),int(off[0]*s.q)),(0,1))*al; sh[:int(off[1]*s.q)]=0; sh[:,:int(off[0]*s.q)]=0; a=s.A+sh*(1-s.A); c=1-np.exp(-np.clip(c,0,None)*1.55); c/=1-math.exp(-1.55); c=np.where(a[...,None]>1e-3,(c*s.A[...,None]+hexc('#2a1008')*(sh*(1-s.A))[...,None])/np.maximum(a,1e-3)[...,None],0); Image.fromarray((np.clip(np.dstack([c,a]),0,1)*255).astype(np.uint8)).save(n+'.png',optimize=True)
def machine(): # 研发机：两个漏斗、一个玻璃罩、压力表、烟囱，下面出菜口
    s=Scene(320,216,78); X,Y=s.X,s.Y; CU='#d07a40'; BR='#e2ac42'
    for x in(62,258): s.add(s.rr(x-13,168,26,30,6),'#5a4a44',10,6,gloss=.4,base=1)
    s.add(s.rr(262,14,20,70,5),'#8a8480',12,8,gloss=.7,base=1); s.add(s.rr(257,8,30,10,4),'#6a625c',16,4,gloss=.7,base=2)
    for x in(76,206): s.add(s.rr(x-9,48,18,30,3),BR,12,7,gloss=.8,base=3); s.add(s.poly([(x-34,12),(x+34,12),(x+10,52),(x-10,52)]),BR,16,12,gloss=.9,base=4); s.add(s.ell(x,14,35,10),BR,20,4,gloss=.9,base=5); s.add(s.ell(x,14,29,7),'#4a2410',-10,3)
    b=s.rr(28,66,256,126,30); s.add(b,CU,30,26,s.n(5)*.35+s.n(1)*.05,mul=1+s.n(12)*.05,gloss=.8,base=4)
    for x in(46,266): s.add(s.rr(x-5,70,10,118,3)*b,BR,4,3,gloss=.8)
    for x in(46,266):
        for y in range(82,186,16): s.add(s.ell(x,y,2.6,2.6),'#f6d684',2.5,2.4,gloss=.8)
    s.add(s.ell(141,120,48,48),BR,12,8,gloss=1.); s.add(s.ell(141,120,39,39),'#24161a',-10,4); 
    s.add(s.ell(226,112,22,22),BR,9,5,gloss=.9); s.add(s.ell(226,112,17,17),'#fff6e0',-2,1.4); 
    for i in range(9): t=math.radians(150+i*30); s.add(s.ell(226+13*math.cos(t),112+13*math.sin(t),1.2,1.2),'#c8382a' if i>6 else '#4a2416',.4,.4)
    s.add(s.rr(100,174,82,22,7),'#5a4a44',14,5,gloss=.6); s.add(s.rr(108,179,66,17,4),'#1a1012',-8,3)
    for i,cc in enumerate(('#d8382c','#f0b030','#4a9a4a')): s.add(s.ell(206+i*20,152,6.5,6.5),cc,6,5,gloss=1.2)
    s.add(s.ell(74,132,15,15),'#5a4a44',5,4,gloss=.6)
    out_(s,s.light(reach=16,ao=.05,amb=(.62,.54,.54),sun=(1.10,.94,.76)),'sh_mach')
    s=Scene(40,86,79); s.add(s.rr(16.5,16,7,60,3),'#b8b0a8',9,3.4,gloss=.9,base=2); s.add(s.ell(20,16,11,11),'#d8382c',16,10,gloss=1.1,base=3); out_(s,s.light(reach=6),'sh_lever')
if __name__=='__main__':
    for f in(sys.argv[1:] or ['room','counter','bench','bits_','machine','pots']): globals()[f]()
    o=Image.new('RGB',(2400,1050),'#cba'); o.paste(Image.open('sh_bench.jpg'),(0,0)); x=0
    for n in('sh_pan','sh_wok','sh_fryer','sh_steamer','sh_dish','sh_ketchup','sh_mustard','sh_cream','sh_herb'): a=Image.open(n+'.png'); (x+a.width>2400) and None; o.paste(a,(x,430 if n!='sh_herb' else 830) if n not in('sh_ketchup','sh_mustard','sh_cream') else (x,430),a); x+=(a.width if n!='sh_herb' else 0)*(.0 if n=='sh_cream' else 1); x=int(x)
    o.save('/tmp/v.png')
