import comic as C, art2 as A, math, random, json
from art2 import pts,path,rope,p,g,ell,uid,unary_union,Point,Polygon,LineString
CIR=lambda r,x=0,y=0:path(Point(x,y).buffer(r,quad_segs=20))
BIG='M-500 -500L500 -500L500 500L-500 500Z'
# 新画法：有颜色的墨线、一块干净的冷色阴影、一道霓虹边光。没有网点，没有腮红
def bod(d,base,shade,light,rim,ink,inner='',w=4.6,sx=13,sy=11,lx=5,rl=4.2):
    c=uid('c')
    return f'<clipPath id="{c}"><path d="{d}" clip-rule="evenodd"/></clipPath>'+g(p(d,ink,ink,w),2,2.6)+p(d,ink,ink,w*1.7)+p(d,base)+f'<g clip-path="url(#{c})">'+inner+(g(p(BIG+d,shade,x='style="mix-blend-mode:multiply"' if 0 else ''),-sx,-sy) if sx else '')+(g(p(BIG+d,rim),-rl,-rl*.8) if rim else '')+(g(p(BIG+d,light),lx,lx*1.1) if light else '')+'</g>'
def eye(x,y,rx,ry,ink,lid=0,px=0,py=0,pr=.42,rot=0,lc='#000',low=0):
    c=uid('c'); s=f'<clipPath id="{c}"><ellipse cx="0" cy="0" rx="{rx}" ry="{ry}"/></clipPath>'+f'<ellipse cx="0" cy="0" rx="{rx+3.4}" ry="{ry+3.4}" fill="{ink}"/><g clip-path="url(#{c})"><rect x="-60" y="-60" width="120" height="120" fill="#fffdf4"/>'
    q=min(rx,ry)*pr; s+=ell(px*rx,py*ry,q,q*1.12,ink)+ell(px*rx-q*.3,py*ry-q*.42,q*.3,q*.3,'#fff')
    if lid: yy=-ry+2*ry*lid; s+=p(f'M-60 -60L60 -60L60 {yy:.1f}L-60 {yy:.1f}Z',lc)+p(f'M-60 {yy:.1f}L60 {yy:.1f}',s=ink,w=4)
    if low: yy=ry-2*ry*low; s+=p(f'M-60 60L60 60L60 {yy:.1f}Q0 {yy-ry*.5:.1f} -60 {yy:.1f}Z',lc)+p(f'M-60 {yy:.1f}Q0 {yy-ry*.5:.1f} 60 {yy:.1f}',s=ink,w=3.4)
    return g(s+'</g>',x,y,1,rot)
def shut(x,y,w,ink,rot=0,h=7,sw=5): return g(p(f'M{-w} 0 Q0 {h} {w} 0',s=ink,w=sw),x,y,1,rot)
def yell(x,y,w,h,ink,rot=0): 
    c=uid('c'); d=f'M{-w} {-h*.5} C{-w*.6} {-h*1.15} {w*.6} {-h*1.15} {w} {-h*.5} C{w*1.15} {h*.5} {w*.6} {h} 0 {h} C{-w*.6} {h} {-w*1.15} {h*.5} {-w} {-h*.5}Z'
    return g(p(d,'#5a0a2c',ink,4)+f'<clipPath id="{c}"><path d="{d}"/></clipPath><g clip-path="url(#{c})">'+ell(0,h*.95,w*.8,h*.62,'#ff5a7a')+p(f'M{-w*.7} {-h*1.1}L{w*.7} {-h*1.1}L{w*.6} {-h*.55}L{-w*.6} {-h*.55}Z','#fffdf4')+'</g>',x,y,1,rot)
def tube(cl,rf,n=26): # 粗细会变的管子
    q=pts(cl,n); L=len(q)-1; return unary_union([LineString([q[i],q[i+1]]).buffer((rf(i/L)+rf((i+1)/L))/2,quad_segs=10) for i in range(L)]).buffer(2).buffer(-2),q
def pea(st):
    k='#12403a'; d='M-55 12 C-60 -30 -30 -55 4 -55 C44 -55 62 -22 56 14 C50 46 20 55 -8 54 C-38 53 -51 38 -55 12Z'
    sp,_=tube('M6 -50 C4 -74 14 -92 34 -90 C50 -88 50 -70 38 -70 C31 -70 31 -78 36 -79',lambda t:6-2.6*t); s=bod(path(sp),'#3fb950','#1c7f55','','',k,sx=3,sy=3)
    s+=bod(d,'#b9f23c','#3fb950','#eaff9a','#3ff0e0',k,sx=15,sy=12)
    if st=='idle': s+=eye(-17,-6,24,26,k,0,.3,.1,.44,-6)+eye(26,-12,14,15,k,0,.3,.15,.46,8)+p('M-4 35 Q12 42 28 28',s=k,w=4.6)+p('M8 38L12 48L19 35Z','#fffdf4',k,2.6)
    if st=='sleep': s+=shut(-18,-2,18,k,-4,10)+shut(24,-8,11,k,6,7)+ell(6,28,6,4.6,k)
    if st=='shock': s+=eye(-18,-12,26,30,k,0,.05,.05,.2,-6)+eye(28,-16,16,19,k,0,-.05,.05,.22,8)+yell(8,33,12,11,k)
    return s,[d,path(sp)]
def sausage(st):
    k='#4a0d2b'; G,q=tube('M-108 26 C-78 44 -44 40 -18 14 C4 -10 30 -34 66 -28',lambda t:19+22*t**1.3); d=path(G)
    t1=path(rope('M-112 24 L-131 12 M-131 12',5.4).union(rope('M-114 27 L-134 33',5.4))); t2=path(rope('M84 -58 L92 -78',5.4).union(rope('M88 -56 L108 -70',5.4)))
    mk=''.join(p(f'M{x-3} {y-13} Q{x+6} {y} {x+2} {y+14}',s='#8f1230',w=7) for x,y in((-84,31),(-62,33),(-40,26)))
    zz='M-92 20 '+' '.join(f'Q{-84+i*17} {(6 if i%2 else 36)-i*i*.75-i*1.2:.0f} {-75+i*17} {21-i*i*.95-i*1.5:.0f}' for i in range(6))
    s=bod(t1,'#c4243a','#8f1230','','',k,sx=2,sy=2)+bod(t2,'#c4243a','#8f1230','','',k,sx=2,sy=2)+bod(d,'#ff4b2e','#b8143f','#ff9a5c','#ff6ad5',k,mk,sx=13,sy=13)
    s+=p(zz,s=k,w=15)+p(zz,s='#ffc81e',w=9)+g(p(zz,s='#fff0a0',w=2.6),-1,-2)
    if st=='idle': s+=eye(50,-36,14,15,k,.5,.35,.35,.5,-4,'#d9302c')+eye(82,-34,12.5,14,k,.42,.3,.35,.5,6,'#d9302c')+p('M52 -8 Q72 0 90 -13',s=k,w=5)+p('M90 -13 Q94 -17 91 -21',s=k,w=4)
    if st=='sleep': s+=shut(50,-34,14,k)+shut(82,-32,12,k)+p('M60 -9 Q68 -5 75 -10',s=k,w=4.6)+p('M72 -7 C80 -4 80 10 74 10 C68 10 69 0 72 -7Z','#8fe8ff',k,2.4)
    if st=='shock': s+=eye(47,-42,17,20,k,0,.1,.1,.24,-6)+eye(84,-40,14,17,k,0,-.1,.1,.24,8)+yell(67,-6,13,12,k,-4)
    return s,[d,t1,t2]
def bacon(st):
    k='#4b0b34'; cl='M-108 -34 C-84 -74 -62 -28 -52 6 C-44 40 -14 48 4 14 C18 -14 34 -58 66 -44 C98 -30 96 14 74 18 C58 20 54 2 66 -4'
    rf=lambda t:27-13*max(0,(t-.5)/.5)**1.2; G,q=tube(cl,rf); d=path(G); L=len(q)-1
    def stripe(o,wd,c):
        P=[]
        for i in range(L+1):
            a,b=q[max(0,i-1)],q[min(L,i+1)]; h=math.hypot(b[0]-a[0],b[1]-a[1]) or 1; m=o*rf(i/L)/27; P.append((q[i][0]-(b[1]-a[1])/h*m,q[i][1]+(b[0]-a[0])/h*m))
        return p('M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in P),s=c,w=wd)
    s=bod(d,'#ff2f55','#b3124e','#ff8a8a','#ff8ad8',k,stripe(13,8.5,'#ffd9b8')+stripe(-13,7.5,'#ffd9b8')+stripe(3,3,'#c9184a'),sx=9,sy=10)
    if st=='idle': s+=eye(-40,14,14,16,k,.56,-.1,.5,.48,-24,'#c9184a')+eye(-8,24,13,13,k,.5,-.3,.5,.48,14,'#c9184a')+p('M-38 40 Q-22 54 -4 44',s=k,w=5)+p('M-26 47 C-30 66 -12 70 -12 49Z','#ff9ab8',k,3.4)
    if st=='sleep': s+=shut(-41,14,13,k,-20)+shut(-9,22,12,k,14)+p('M-34 40 Q-22 48 -8 42',s=k,w=4.6)
    if st=='shock': s+=eye(-46,2,17,20,k,0,.1,0,.22,-18)+eye(-4,12,15,18,k,0,-.1,0,.22,16)+yell(-24,42,13,12,k)
    return s,[d]
def pretzel(st):
    k='#3f1233'; f=lambda d:[(x,-y) for x,y in pts(d,24)]
    loop=f('M-30 -25 C-50 -65 -105 -70 -108 -15 C-110 45 -55 84 0 84 C55 84 110 45 108 -15 C105 -70 50 -65 30 -25'); L=len(loop)-1
    r=lambda t:17+21*math.sin(math.pi*t)**1.5; G=unary_union([LineString([loop[i],loop[i+1]]).buffer(r(i/L),quad_segs=10) for i in range(L)]).buffer(3).buffer(-3); d=path(G)
    a1=path(rope('M-36 34 C-20 10 14 -6 44 -34',15.5)); a2=path(rope('M36 34 C20 10 -14 -6 -44 -34',15.5)); B=('#f08a24','#a83a2a','#ffd07a','#ff6ad5',k)
    s=bod(d,*B,sx=11,sy=11)
    salt=''.join(g(f'<rect x="-6.5" y="-5" width="13" height="10" rx="1.5" fill="{k}"/><rect x="-4.6" y="-3.2" width="9.2" height="6.4" rx="1" fill="#fffdf4"/>',x,y,1,r_) for x,y,r_ in((-66,-98,20),(-30,-112,-15),(12,-114,10),(54,-104,35),(92,-74,-20),(-100,-56,50),(-116,8,10),(118,-14,30),(108,26,60)))
    # 两条胳膊交叉抱在胸前
    s+=bod(a1,*B,sx=6,sy=6)+bod(a2,*B,sx=6,sy=6)+''.join(p(f'M{q*47} {-40} l{-q*7} -8 M{q*55} {-32} l{-q*2} -10',s=k,w=3.6) for q in(1,-1))+salt
    y=-78
    if st=='idle': s+=eye(-23,y,16,16,k,.34,.25,.2,.42,0,'#c9582a')+eye(21,y,16,16,k,.34,-.1,.2,.42,0,'#c9582a')+p(f'M-46 {y-22}L-9 {y-9}',s=k,w=9)+p(f'M46 {y-23}L8 {y-9}',s=k,w=9)+p(f'M-12 {y+25} Q0 {y+16} 14 {y+26}',s=k,w=5)
    if st=='sleep': s+=shut(-23,y+2,14,k)+shut(21,y+2,14,k)+p(f'M-42 {y-14}L-14 {y-11}M40 {y-14}L12 {y-11}',s=k,w=7)+p(f'M-7 {y+23}L8 {y+23}',s=k,w=5)
    if st=='shock': s+=eye(-26,y,18,21,k,0,.05,.05,.22)+eye(24,y,18,21,k,0,-.05,.05,.22)+p(f'M-46 {y-32}L-20 {y-34}M46 {y-32}L18 {y-34}',s=k,w=7)+yell(0,y+28,12,9,k)
    return s,[d]
def schnitzel(st):
    k='#4a1a2e'; R=random.Random(4); b=pts('M-104 -14 C-104 -48 -66 -62 -30 -54 C0 -70 54 -66 78 -44 C108 -36 116 0 98 22 C96 44 82 66 66 62 C52 58 50 44 30 46 C-4 54 -40 44 -62 50 C-92 52 -114 18 -104 -14Z',16)
    P=Polygon(b); per=P.exterior.length; N=46; bumps=[P.exterior.interpolate(i*per/N) for i in range(N)]; d=path(unary_union([P]+[Point(q.x,q.y).buffer(R.uniform(5,8.5)) for q in bumps]).buffer(-1.2).buffer(1.2))
    cr=''.join(p(f'M{x} {y} q{a} -7 {a*2} 0',s='#c9581f',w=4) for x,y,a in((-84,-8,5),(-66,26,6),(-30,30,5),(44,28,6),(74,8,6),(84,-22,5),(-50,-38,6),(12,-52,5),(76,44,4)))+''.join(ell(x,y,4,3,'#ffe28a',r) for x,y,r in((-70,-28,10),(-88,10,40),(-46,36,0),(60,-46,20),(92,-4,60),(60,14,0),(20,38,20)))
    s=bod(d,'#ffab1f','#d9552a','#ffe28a','#ff6ad5',k,cr,sx=12,sy=12)
    def lemon(x,y,r,q=1):
        w=''.join(p(f'M{5*math.cos(a):.1f} {5*math.sin(a):.1f}L{(r-9)*math.cos(a-.4):.1f} {(r-9)*math.sin(a-.4):.1f}Q{(r-4)*math.cos(a):.1f} {(r-4)*math.sin(a):.1f} {(r-9)*math.cos(a+.4):.1f} {(r-9)*math.sin(a+.4):.1f}Z','#ffe21e') for a in[i*math.pi/3.5 for i in range(7)])
        return g(bod(CIR(r),'#fff7b8','#f2c61e','','',k,w,sx=4,sy=4),x,y,1,14)
    y=-10
    if st=='idle': s+=lemon(32,y-12,33)+eye(-28,y,21,18,k,.52,.25,.45,.42,-5,'#e8861f')+p('M-22 28 Q4 40 34 28',s=k,w=5)+p('M20 33 C30 36 30 54 23 54 C16 54 16 42 20 33Z','#8fe8ff',k,2.6)
    if st=='sleep': s+=lemon(-27,y-4,27)+lemon(30,y-6,27)+p('M-10 31 Q2 37 14 30',s=k,w=5)
    if st=='shock': s+=lemon(66,y-48,26)+eye(-28,y-4,22,24,k,0,.1,0,.2)+eye(22,y-2,17,19,k,0,-.1,0,.24)+yell(-2,31,17,12,k)
    return s,[d]
def cake(st):
    k='#3a0d33'; side='M-88 -8 C-40 -14 20 -26 64 -34 L64 58 Q64 66 56 67 L-74 72 Q-86 72 -87 62Z'; back='M62 -34 L92 -52 L92 36 Q92 42 86 46 L62 64Z'
    band=p('M-95 14 C-40 8 20 0 70 -6 L70 34 C20 40 -40 46 -95 50Z','#ffeedd')+p('M-95 50 C-40 46 20 40 70 34 L70 42 C20 48 -40 54 -95 58Z','#ff2f55')
    s=bod(back,'#7a2348','#4a1238','','#ff6ad5',k,p('M60 -6L95 -24L95 14L60 34Z','#e8b8d0'),sx=4,sy=0)+bod(side,'#8a2f4a','#54163c','','',k,band,sx=7,sy=6)
    ic='M-98 -8 C-100 -26 -70 -30 -40 -36 C0 -46 50 -62 84 -66 C104 -66 104 -44 96 -40 C92 -20 82 -22 80 -34 C70 -30 66 -26 64 -14 C62 2 46 2 46 -12 C42 -20 34 -18 28 -12 C22 14 4 16 2 -4 C-6 -12 -16 -8 -22 0 C-28 14 -44 14 -46 2 C-56 -6 -62 2 -66 8 C-78 18 -96 10 -98 -8Z'
    hair='M-34 -44 C-44 -66 -20 -78 -6 -74 C-18 -92 6 -106 20 -98 C14 -116 34 -128 48 -122 C40 -112 54 -106 54 -94 C70 -90 70 -72 60 -68 C78 -62 74 -44 58 -42 C30 -30 -8 -32 -34 -44Z'
    I=('#fff6ec','#e39ad2','','#4fd8ff',k)
    s+=bod(ic,*I,sx=6,sy=7)+bod(hair,*I,sx=10,sy=7)+p('M-14 -58 Q14 -50 46 -62M4 -84 Q24 -78 44 -88',s='#c96ab8',w=4)
    s+=bod(CIR(19,42,-134),'#ff2447','#a30d4a','','#ff9ad8',k,sx=7,sy=7)+ell(36,-141,5,3.4,'#fff',-30)+p('M44 -151 C48 -168 62 -176 76 -172',s=k,w=5)
    y=26; lash=lambda x,y,q:p(f'M{x} {y} l{q*9} -7 M{x-q*3} {y-6} l{q*7} -9',s=k,w=3.6)
    if st=='idle': s+=eye(-36,y,14,17,k,.36,.42,.1,.48,-4,'#ff9ad0')+eye(8,y-5,14,17,k,.36,.42,.1,.48,-4,'#ff9ad0')+lash(-49,y-8,-1)+lash(21,y-14,1)+p(f'M-22 {y+24} Q-12 {y+30} 0 {y+20}',s=k,w=4.6)+p(f'M-54 {y-26} Q-40 {y-32} -28 {y-27}',s=k,w=4)
    if st=='sleep': s+=shut(-36,y+2,13,k,-5,9)+shut(8,y-3,13,k,-5,9)+p(f'M-46 {y+8}l-6 5M-36 {y+11}l-1 7M18 {y+1}l7 4M8 {y+6}l1 7',s=k,w=3.4)+ell(-13,y+22,4.4,3.6,k)
    if st=='shock': s+=eye(-38,y-3,17,21,k,0,.05,0,.22,-4)+eye(8,y-8,17,21,k,0,-.05,0,.22,-4)+lash(-54,y-14,-1)+lash(24,y-20,1)+yell(-14,y+27,11,11,k)
    return s,[side,back,ic,hair,CIR(19,42,-134)]
def knuckle(st):
    k='#3a0a2e'; bone='M-13 -96 L-17 -138 C-44 -134 -50 -166 -24 -172 C-20 -192 10 -192 14 -174 C42 -176 46 -142 18 -138 L17 -96Z'
    d='M-46 -98 C-84 -86 -92 -54 -112 -30 C-146 8 -150 74 -108 102 C-60 128 60 128 110 100 C150 74 144 6 112 -30 C94 -54 84 -88 46 -100 C18 -110 -18 -108 -46 -98Z'
    hood='M-46 -98 C-84 -86 -92 -54 -112 -30 C-134 -4 -142 22 -134 44 C-122 52 -112 40 -104 26 C-92 34 -86 26 -76 16 C-66 6 -40 2 -20 14 L0 26 L20 14 C42 0 66 6 78 16 C88 28 96 34 106 24 C112 40 124 52 136 42 C142 20 134 -6 112 -30 C94 -54 84 -88 46 -100 C18 -110 -18 -108 -46 -98Z'
    h=''.join(p(f'M{x-q*80} -120 Q{x} -60 {x+q*70} 50',s='#c9441f',w=5) for x in range(-200,201,42) for q in(1,-1))
    s=bod(bone,'#fff3dc','#dba6d6','','#4fd8ff',k,sx=7,sy=4)+bod(d,'#e8263c','#8a0f4a','','#ff6ad5',k,p('M-140 60 C-60 6 60 6 140 60 L140 -40 L-140 -40Z','#6b0a3c'),sx=18,sy=16,rl=5)
    s+=bod(hood,'#ffa51f','#d9481f','#ffe08a','',k,h,sx=9,sy=11,lx=6)
    ey=34; mouth='M-74 74 C-40 60 40 60 76 74 C70 104 40 108 0 108 C-40 108 -70 104 -74 74Z'
    if st=='idle': s+=eye(-42,ey,13,11,k,.3,.2,.1,.44,14,'#6b0a3c')+eye(42,ey,13,11,k,.3,-.2,.1,.44,-14,'#6b0a3c')+p('M-66 78 C-30 66 34 66 68 78',s=k,w=6)+p('M-46 73 L-40 48 L-24 69Z','#fff3dc',k,4)+p('M48 73 L42 48 L26 69Z','#fff3dc',k,4)+p('M-66 78 l-9 -7M68 78 l9 -7',s=k,w=5)
    if st=='sleep': s+=shut(-42,ey+2,14,k,8)+shut(42,ey+2,14,k,-8)+p('M-50 80 C-24 72 26 72 52 80',s=k,w=6)+p('M-38 77 L-33 57 L-20 74Z','#fff3dc',k,4)+p('M40 77 L35 57 L22 74Z','#fff3dc',k,4)
    if st=='shock':
        c=uid('c'); s+=eye(-42,ey-2,18,18,k,0,.1,0,.24)+eye(42,ey-2,18,18,k,0,-.1,0,.24)+p(mouth,'#4a0730',k,6)+f'<clipPath id="{c}"><path d="{mouth}"/></clipPath><g clip-path="url(#{c})">'+ell(0,112,46,22,'#ff5a7a')+'</g>'+p('M-52 100 L-44 76 L-30 104Z','#fff3dc',k,4)+p('M54 100 L46 76 L32 104Z','#fff3dc',k,4)
    return s,[d,bone]
NEW=dict(pea=pea,bacon=bacon,sausage=sausage,pretzel=pretzel,schnitzel=schnitzel,cake=cake,knuckle=knuckle)
INFO=dict(pea=('豌豆','什么都盯着看','#6a2bd9'),sausage=('香肠','得意，懒得动','#1747e0'),bacon=('培根','没骨头，随便吧','#0b8f8a'),pretzel=('扭结面包','抱着胳膊生气','#1f5fd6'),schnitzel=('肉排','拿柠檬当眼罩','#7a22c9'),cake=('黑森林蛋糕','看不起你','#0f9a5c'),knuckle=('巨型猪肘','镇星之宝，不好惹','#1b2a8f'))
def pic(n,st,w,h,k,dx=0,dy=0): return f'<svg width="{w}" height="{h}" viewBox="{-w/2} {-h/2} {w} {h}" role="img" aria-label="{INFO[n][0]}" style="display:block">{g(NEW[n](st)[0],dx,dy,k)}</svg>'
def card(n,w,h,k,dx,dy,big=0):
    a,b,c=INFO[n]; return f'<div style="width: {w}px; height: {h}px; box-sizing: border-box; background: {c}; color: #ffffff; padding: 24px 28px; display: flex; flex-direction: column; justify-content: space-between"><div style="display: flex; justify-content: center">{pic(n,"idle",w-56,h-(190 if big else 150),k,dx,dy)}</div><div style="display: flex; flex-direction: column; gap: 2px"><div style="font-size: {52 if big else 36}px; font-weight: 700; line-height: 1.2">{a}</div><div style="font-size: {30 if big else 24}px; line-height: 1.3">{b}</div></div></div>'
def sheet():
    r=lambda x:f'<div style="display: flex; gap: 20px">{x}</div>'
    l=f'<div style="display: flex; flex-direction: column; gap: 20px">{r(card("sausage",500,470,1.6,8,14)+card("pretzel",500,470,1.25,0,28))}{r(card("bacon",500,470,1.5,16,8)+card("schnitzel",500,470,1.7,0,4))}</div>'
    m=card('knuckle',700,960,2.15,0,82,1); e=f'<div style="display: flex; flex-direction: column; gap: 20px">{card("cake",460,560,1.5,-4,76)}{card("pea",460,380,1.36,0,24)}</div>'
    return C.page('新角色',2260,1000,f'<div style="display: flex; gap: 20px; padding: 20px">{l}{m}{e}</div>','#fff6e6','#1d0d1c')
def moods():
    hd=''.join(f'<div style="font-size: 32px; font-weight: 700; text-align: center">{t}</div>' for t in('平时','睡觉','被钩住')); o=''
    for n,k,dy in(('sausage',.95,10),('pretzel',.85,2),('schnitzel',1,2),('cake',.85,32),('knuckle',.85,24)):
        for st in('idle','sleep','shock'): o+=f'<div style="display: flex; justify-content: center">{pic(n,st,330,290,k,0,dy)}</div>'
    return C.page('表情',1380,1660,f'<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 8px 0; padding: 40px">{hd}{o}</div>','#2456e8','#ffffff')
if __name__=='__main__':
    A.vol=lambda d,l,b,dk,*a,w=3.4,sh=30,**kw: bod(d,C.sat(b),C.sat(dk,1.35,.1),C.sat(l),'#ff6ad5' if sh>=30 else '','#1a0b3a',a[1] if len(a)>1 else '',w=4 if w else 0,sx=12 if sh>=14 else 4,sy=9 if sh>=14 else 4)
    A.ALL.update(NEW); C.INK='#1a0b3a'; T=C.TH['A']; B={}
    open('project/CastSheet.dc.html','w').write(sheet()); open('project/CastMoods.dc.html','w').write(moods()); open('project/CastGame.dc.html','w').write(C.page('游戏里的样子',800,1400,C.scene('A'),T['main'][0]))
    B['CastSheet.dc.html']=dict(x=0,y=0,w=2260,h=1000,title='七个新角色',page='v5'); B['CastGame.dc.html']=dict(x=0,y=1120,w=800,h=1400,title='游戏里的样子',page='v5'); B['CastMoods.dc.html']=dict(x=880,y=1120,w=1380,h=1660,title='表情',page='v5')
    json.dump(B,open('boards.json','w'),ensure_ascii=False)
