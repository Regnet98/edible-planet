# 图鉴的书：磨砂硬卡纸封面、纸、金属环、木桌、土豆泥星球
from soft import *
import sys
PW,PH=330,590
G2=lambda k:B(k,1.2)
def cover():
    s=Scene(PW+24,PH+24,3); f=fibre(s,int(9000),seed=8); m=s.rr(4,4,PW+14,PH+14,11); base=hexc('#85241f')
    mul=1+f*.085+s.n(26)*.028+s.n(.5)*.022; s.add(m,base,7,2.4,f*.12+s.n(.6)*.035,mul=mul)
    for x,r,d in((22,3.2,1.5),(37,1.8,.8)): k=np.exp(-((s.X-x)/r)**2)*m; s.H-=k*d; s.C*=(1-k*.20)[...,None]      # 书脊旁边的折痕
    # 一枚大金币镶在正中：先压一圈凹槽，再把金币放进去
    cx,cy,R0=PW/2+22,PH/2-6,96; d=np.hypot(s.X-cx,s.Y-cy); s.H-=np.clip((R0+7-d)/3,0,1)*3.2; rim=np.exp(-((d-R0-11)/2.6)**2); s.H+=rim*1.8; s.C*=(1-np.exp(-((d-R0-3)/3.2)**2)*.35)[...,None]
    # 用了很多年：整体褪色发暗、手摸的油印、折痕、划痕、四角磨到露出纸板
    X,Y=s.X,s.Y; e=np.minimum.reduce([X-4,PW+18-X,Y-4,PH+18-Y]); mix=lambda k,col:s.C*(1-k[...,None])+hexc(col)*k[...,None]
    fade=np.clip(.30+.26*s.n(60)+.16*s.n(14),0,.62)*m; s.C=mix(fade*.55,'#a8563f'); dirt=np.clip(.55*np.exp(-np.maximum(e,0)/20)+.13*s.n(34)+.10*s.n(6),0,.7)*m; s.C=mix(dirt*.62,'#3a150e')
    def crease(P,w,dep,wear): # 折痕：凹下去一条，棱上磨白
        P=np.array(P,float); D=np.full_like(X,99.); 
        for (x0,y0),(x1,y1) in zip(P,P[1:]): u=np.clip(((X-x0)*(x1-x0)+(Y-y0)*(y1-y0))/((x1-x0)**2+(y1-y0)**2),0,1); D=np.minimum(D,np.hypot(X-x0-u*(x1-x0),Y-y0-u*(y1-y0)))
        s.H-=np.exp(-(D/w)**2)*dep*m; k=np.exp(-(D/(w*.62))**2)*np.clip(.35+.55*nz,0,1)*wear*m; s.C=mix(k,'#e2b795')
    nz=s.n(1.1)
    def wob(x0,y0,x1,y1,a,n=14): t=np.linspace(0,1,n); q=np.cumsum(s.r.standard_normal(n)); q=q-q[0]-t*(q[-1]-q[0]); L=math.hypot(x1-x0,y1-y0); return [(x0+(x1-x0)*u-(y1-y0)/L*v*a,y0+(y1-y0)*u+(x1-x0)/L*v*a) for u,v in zip(t,q)]
    crease(wob(262,6,346,96,1.6),1.5,1.7,.85); crease(wob(296,6,346,58,1.2),1.0,.9,.55); crease(wob(4,520,96,608,1.6),1.4,1.5,.75); crease(wob(56,478,232,500,1.8),.9,.7,.34); crease(wob(300,430,346,412,1.4),1.0,.9,.5); crease(wob(60,128,150,112,1.3),.8,.5,.28)
    for i in range(24): # 细划痕
        x,y,t,l=s.r.uniform(48,340),s.r.uniform(12,600),s.r.normal(.7,.55),s.r.uniform(8,46); u=(X-x)*math.cos(t)+(Y-y)*math.sin(t); v=-(X-x)*math.sin(t)+(Y-y)*math.cos(t)-(u/l)**2*s.r.uniform(-3,3); k=np.exp(-(v/.42)**2)*np.clip((l/2-np.abs(u))/5,0,1)*m; s.H-=k*.35; s.C=mix(k*s.r.uniform(.12,.42),'#e8bd98')
    for x,y,r,a in((92,176,33,.30),(276,505,25,.26),(120,470,12,.34),(300,170,9,.30),(148,520,6,.34)): # 油渍和肉汁印
        d=np.hypot(X-x,Y-y)+s.n(7)*1.7; k=np.clip((r-d)/2.4,0,1)*a*.55+np.exp(-((d-r+1.4)/1.5)**2)*a*.75; s.C=mix(np.clip(k,0,1)*m,'#3d120b')
    # 边和角：表面的纸磨掉了，露出里面一层层的纸板
    cr=np.minimum.reduce([np.hypot(X-PW-18,Y-4),np.hypot(X-PW-18,Y-PH-18),np.hypot(X-4,Y-4)*1.25,np.hypot(X-4,Y-PH-18)*1.15]); w1,w2,w3=s.n(4),s.n(1.4),s.n(.6); bite=(4.2-e)/3.2+(30-cr)/15*(cr<44)+w1*.55+w2*.42+w3*.16-.62; sp=np.exp(-((X-22)/3.6)**2)*(w1*.9+w2*.5+.05)*1.1+np.exp(-((X-6)/4)**2)*(.35+w1*.7+w2*.4); bite=np.maximum(bite,sp-.55)
    k=np.clip(bite*3,0,1)*m; edge=np.exp(-((bite-.0)/.16)**2)*m; s.H-=G2(k)*1.5; bd=np.stack([hexc('#cda884')*(1+.05*w2+.05*w3+f*.05-.16*np.clip(1.4-e/3,0,1))]*1,0)[0] if False else (hexc('#c9a27c')[None,None]*(1+.055*w2+.05*w3+f*.06-.10*(np.sin(cr*1.5)>.2)*(cr<26))[...,None]); s.C=s.C*(1-k[...,None])+bd*k[...,None]; s.C=mix(edge*.5,'#e9c9a6')
    c=s.light(reach=6,ao=.05); g=np.clip(1.10-.30*np.hypot((s.X-90)/420,(s.Y-80)/560)**1.3,.6,1.2); s.out(c*g[...,None]*1.04,'bk_cover')
    # 摊开时的内壳：同样的卡纸，没有字
    s=Scene(PW+24,PH+24,4); f=fibre(s,9000,seed=9); m=s.rr(4,4,PW+14,PH+14,11); s.add(m,base,7,2.4,f*.16,mul=1+f*.085+s.n(26)*.03); c=s.light(reach=6,ao=.05); s.out(c,'bk_shell')
def paper():
    s=Scene(PW,PH,6); f=fibre(s,6000,(5,20),12); m=s.poly([[0,0],[PW,0],[PW,PH],[0,PH]]); s.add(m,'#fdf3dd',1,.01,f*.045+s.n(1.1)*.03+s.n(30)*.4,mul=1+f*.018+s.n(40)*.012); s.H=B(s.H,.4); c=s.light(reach=2,ao=0)
    g=1.05-.16*np.clip(1-s.X/40,0,1)**1.6-.10*np.clip((s.X-PW+26)/26,0,1)**2-.10*np.clip(np.hypot((s.X-70)/430,(s.Y-60)/640)-.35,0,1); c=1-np.exp(-c*g[...,None]*1.62); c=c/(1-math.exp(-1.62)); Image.fromarray((np.clip(c,0,1)*255).astype(np.uint8)).save('bk_paper.jpg',quality=90)
def cards(): # 贴在纸上的小卡片（抓到的）和压下去的凹槽（还没抓到的）
    s=Scene(120,116,7); f=fibre(s,700,(4,14),3); m=s.rr(9,8,100,96,13); s.add(m,'#fffaf0',2.4,2.2,f*.05+s.n(1)*.03,mul=1+f*.02); c=s.light(reach=6,ao=.05); sh=np.roll(B(m,3.4*s.q),(int(4*s.q),int(3*s.q)),(0,1))*.42; a=m+sh*(1-m); c=c*m[...,None]+hexc('#5a2a10')*(1-m[...,None]); c=np.where(a[...,None]>1e-3,(c*m[...,None]+hexc('#5a2a10')*(sh*(1-m))[...,None])/np.maximum(a,1e-3)[...,None],0); s.out(c*1.0,'bk_card',a)
    s=Scene(120,116,8); m=s.rr(9,8,100,96,13); d=edt(m>.5)/s.q; dark=np.exp(-d/4.5)*np.clip(.75-(s.X-59)/100*.8-(s.Y-56)/96*.8,.1,1)*m; lit=np.clip(1-np.abs(edt(m<.5)/s.q-1.2)/1.4,0,1)*np.clip(((s.X-59)/100+(s.Y-56)/96)*1.3,0,1)*(1-m); a=np.clip(m*.13+dark*.42,0,1); c=np.tile(hexc('#4a1c08'),(s.h,s.w,1)); a2=np.clip(a+lit*.85,0,1); c=c*(1-(lit>.02)[...,None])+np.array([1,1,.95])*(lit>.02)[...,None]; Image.fromarray((np.dstack([c,a2])*255).astype(np.uint8)).save('bk_slot.png')
def ring():
    s=Scene(46,22,9,4); m=s.poly([(x,11-6.5*math.sin(math.pi*(x-5)/36)**.7+0) for x in np.linspace(5,41,30)]+[(x,16.4-6.5*math.sin(math.pi*(x-5)/36)**.7) for x in np.linspace(41,5,30)]); s.add(m,'#c9c3b8',4,2.6,gloss=1.1); c=s.light(reach=5,ao=.03,k=1.2); t=s.X/46; c*= (1+.30*np.cos(t*9))[...,None]; sh=np.roll(B(m,1.6*s.q),(int(3*s.q),int(1.6*s.q)),(0,1))*.5; a=m+sh*(1-m); c=np.where(a[...,None]>1e-3,(c*m[...,None]+hexc('#3a1a0a')*(sh*(1-m))[...,None])/np.maximum(a,1e-3)[...,None],0); s.out(c,'bk_ring',a)
def table():
    im=Image.open('table_src.webp').convert('RGB').crop((0,40,860,1536)); im=im.resize((800,1392),Image.LANCZOS).crop((0,0,800,1392)).resize((800,1400)); a=np.asarray(im,np.float32)/255; H,W=a.shape[:2]; Y,X=np.mgrid[0:H,0:W].astype(np.float32); X/=2;Y/=2
    # 阳光从左上角 45 度照下来：一道道亮光，桌面整体也亮
    u=(X-Y)/1.414; v=(X+Y)/1.414; w=np.zeros((H,W),np.float32)
    for u0,ww in((-330,120),(-185,150),(-10,150),(165,110)): w=np.maximum(w,((u>u0)&(u<u0+ww)).astype(np.float32))
    w=cv2.GaussianBlur(w,(0,0),17)*np.clip(1.15-v/980,.35,1); g=.80+.24*w-.10*np.clip(v/780-.45,0,1); c=a*g[...,None]*np.array([1.02,.985,.93]); c=c+w[...,None]*np.array([.055,.046,.022])+(np.exp(-np.hypot(X+20,Y+20)/170)*.16)[...,None]*np.array([1,.95,.78]); Image.fromarray((np.clip(c,0,1)*255).astype(np.uint8)).save('bk_table.jpg',quality=86)
def button(): # “图鉴”按钮：一本躺着的小书
    s=Scene(168,66,51,3); f=fibre(s,900,seed=4); s.add(s.rr(9,10,150,48,9),'#7a1d18',4,2,base=0); s.add(s.rr(13,11,143,42,6),'#f3e3c0',3,1.2,np.sin(s.Y*5)*.18,mul=(1-.06*(np.sin(s.Y*5)>0))); m=s.rr(8,5,152,43,10); s.add(m,'#a92c22',5,3,f*.12+s.n(.6)*.04,mul=1+f*.07+s.n(20)*.03,base=8)
    k=np.exp(-((s.X-21)/1.6)**2)*m; s.H-=k*1.0; s.C*=(1-k*.25)[...,None]; fr=np.clip(1-np.abs(edt(m>.5)/s.q-4.4)/.8,0,1)*(s.X>25); s.C=s.C*(1-fr[...,None]*.8)+hexc('#f2c45a')*fr[...,None]*.8
    c=s.light(reach=7,ao=.05); sh=np.roll(B(s.A,2.6*s.q),(int(3*s.q),int(2*s.q)),(0,1))*.5; a=s.A+sh*(1-s.A); c=np.where(a[...,None]>1e-3,(c*s.A[...,None]+hexc('#4a1c08')*(sh*(1-s.A))[...,None])/np.maximum(a,1e-3)[...,None],0); s.out(c*1.05,'bk_btn',a); im=Image.open('bk_btn.png'); co=Image.open('u_coin.png').convert('RGBA').resize((round(33*s.q),)*2,Image.LANCZOS); d=Image.new('RGBA',im.size); d.paste((40,6,4,150),(round(33*s.q),round(12.5*s.q)),co.split()[3]); d=Image.fromarray(cv2.GaussianBlur(np.asarray(d),(0,0),3)); im.alpha_composite(d); im.alpha_composite(co,(round(32*s.q),round(10*s.q))); im.save('bk_btn.png',optimize=True)
def font():
    import glob; from fontTools.ttLib import TTFont; import os
    if os.path.exists('/tmp/sm.ttf'): return '/tmp/sm.ttf'
    from fontTools.merge import Merger
    need=set('美食图鉴小厨师的收藏餐厅'); L=[]
    from fontTools import subset
    for i,f in enumerate(sorted(glob.glob('fonts/smiley-sans/files/*.woff2'))):
        t=TTFont(f); w=[c for c in need if ord(c) in t.getBestCmap()]
        if not w: continue
        need-=set(w); o=subset.Options(); o.layout_features=[]; o.glyph_names=False; q=subset.Subsetter(o); q.populate(text=''.join(w)); q.subset(t); t.flavor=None; p=f'/tmp/s{i}.ttf'; t.save(p); L.append(p)
    m=Merger().merge(L); m.save('/tmp/sm.ttf'); return '/tmp/sm.ttf'
def globe(): # 土豆泥星球：一坨打得很松的土豆泥，浇着肉汁，化着黄油，撒欧芹
    s=Scene(300,320,21,2.4); cx,cy,R=150,180,122; an=np.arctan2(s.Y-cy,s.X-cx); rr=np.hypot(s.X-cx,s.Y-cy); wob=R*(1+.020*np.sin(an*3+.6)+.024*np.sin(an*5+2+np.sin(an*2))+.013*np.sin(an*11+1.5*np.sin(an*3)))
    m=np.clip((wob-rr)*s.q+.5,0,1); z=np.sqrt(np.clip(1-(rr/wob)**2,0,1)); sw=np.zeros_like(rr)
    for i in range(34): # 勺子压出来的一道道弯
        a,d=s.r.uniform(0,6.3),R*math.sqrt(s.r.uniform(0,1)); x,y,r=cx+d*math.cos(a),cy+d*math.sin(a),s.r.uniform(18,44); q=np.hypot((s.X-x)*1.0,(s.Y-y)*1.25); sw=np.maximum(sw*.985,np.clip(1-np.abs(q-r)/7.5,0,1)*np.clip(np.cos(np.arctan2(s.Y-y,s.X-x)-s.r.uniform(0,6.3))*1.6,0,1))
    sw=B(sw,1.6*s.q); s.add(m,'#fbe9bd',0,.01,z*88+sw*6.5+s.n(5)*.7+s.n(1.3)*.10,mul=1+s.n(18)*.025-.05*(1-sw)*(s.n(9)>0),base=0,gloss=.10)
    # 肉汁
    th=.60+.05*np.sin(an*5+1.2)+.03*np.sin(an*9); gr=np.clip((th*R-np.hypot(s.X-cx-6,(s.Y-cy+74)*1.62))/1.2+.5,0,1)*m; dr=np.zeros_like(gr)
    for x,y0,l,w in((101,138,46,7.5),(130,146,78,9.5),(170,148,40,8),(203,138,70,9),(224,126,26,7)): dr=np.maximum(dr,np.clip((w-np.abs(s.X-x-3*np.sin(s.Y*.07+x)))*s.q,0,1)*((s.Y>y0-24)&(s.Y<y0+l))); dr=np.maximum(dr,s.ell(x+3*math.sin((y0+l)*.07+x),y0+l,w*1.35,w*1.6))
    gr=np.clip(B(np.maximum(gr,dr*m),1.6*s.q)*4-1.5,0,1)*m; s.add(gr,'#9c4a14',5,7,s.n(16)*.5,mul=1+.18*s.n(20)*.4,gloss=1.0)
    # 黄油
    for q,(x,y,w,h) in enumerate(((132,92,52,34),)): b=s.poly([(x,y+10),(x+w*.55,y-6),(x+w,y+9),(x+w-2,y+h),(x+w*.46,y+h+12),(x+1,y+h-1)]); s.add(B(b,1.2),'#ffd84e',9,5,gloss=.8); t=s.poly([(x,y+10),(x+w*.55,y-6),(x+w,y+9),(x+w*.46,y+24)]); s.C=s.C*(1-t[...,None]*.5)+hexc('#fff0a0')*t[...,None]*.5
    for _ in range(46): # 欧芹
        a,d=s.r.uniform(0,6.3),R*.93*math.sqrt(s.r.uniform(0,1)); x,y,t,l=cx+d*math.cos(a),cy+d*math.sin(a),s.r.uniform(0,3.1),s.r.uniform(3.4,6); u=(s.X-x)*math.cos(t)+(s.Y-y)*math.sin(t); v=-(s.X-x)*math.sin(t)+(s.Y-y)*math.cos(t); s.add(np.clip((1-np.hypot(u/l,v/1.9))*3*s.q*.8,0,1),['#3f7a28','#5c9a34','#2f6420'][s.r.integers(3)],1.6,1.2)
    c=s.light(k=.62,reach=22,ao=.06,amb=(.60,.55,.58),sun=(1.08,.98,.82)); lim=np.clip((rr/wob-.80)/.2,0,1)**2; c=c*(1-lim[...,None]*np.array([.10,.24,.36])); s.out(c,'bk_globe')
def flag(): # 旗杆插在顶上，旗子在游戏里自己飘
    pass
if __name__=='__main__':
    for f in (sys.argv[1:] or ['cover','paper','cards','ring','table','globe','button']): globals()[f]()
    o=Image.new('RGB',(1700,1250),'#caa678'); o.paste(Image.open('bk_table.jpg').resize((480,840)),(0,0)); a=Image.open('bk_cover.png'); o.paste(a,(500,10),a); a=Image.open('bk_globe.png'); o.paste(a,(1230,10),a); o.paste(Image.open('bk_paper.jpg').resize((220,393)),(1230,800)); x=1470
    for n in('bk_card','bk_slot','bk_ring'): a=Image.open(n+'.png'); o.paste(a,(x-0,800 if n!='bk_ring' else 1150),a); x+=0 if n=='bk_slot' else 0; x=1470 if n=='bk_slot' else x; 
    o.save('/tmp/bk.png')
