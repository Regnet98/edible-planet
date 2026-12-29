import math,random,re
from shapely.geometry import LineString,Point,Polygon
from shapely.ops import unary_union
OUT='#4a2219'; _u=[0]
def uid(p='u'): _u[0]+=1; return f'{p}{_u[0]}'
DEFS=''.join(f'<filter id="b{n}" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="{n}"/></filter>' for n in(1,2,4,7,11,18))
def lin(stops,x1=0,y1=0,x2=0,y2=1,units=''):
    i=uid('g'); return i,f'<linearGradient id="{i}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" {units}>'+''.join(f'<stop offset="{o}" stop-color="{c}"'+(f' stop-opacity="{a[0]}"' if a else '')+'/>' for o,c,*a in stops)+'</linearGradient>'
def p(d,f='none',s='none',w=0,x=''): return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" fill-rule="evenodd" {x}/>'
def g(s,x=0,y=0,k=1,r=0,e=''): return f'<g transform="translate({x:.1f} {y:.1f}) rotate({r}) scale({k})" {e}>{s}</g>'
def ell(x,y,a,b,f,r=0,e=''): return f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{f}" transform="rotate({r} {x} {y})" {e}/>'
def bl(n,o=1): return f'filter="url(#b{n})" opacity="{o}"'
def soft(x,y,a,b,r=0,o=.7,c='#fff3dc',n=4): return ell(x,y,a,b,c,r,bl(n,o))
def pts(d,n=14):
    t=re.findall(r'[MCQLZ]|-?[\d.]+',d); i=0; out=[]; cur=None; cmd=None
    while i<len(t):
        if t[i].isalpha(): cmd=t[i]; i+=1
        if cmd=='Z': continue
        k={'M':2,'L':2,'Q':4,'C':6}[cmd]; v=list(map(float,t[i:i+k])); i+=k
        if cmd in'ML': out.append(tuple(v))
        else:
            c=[cur]+[(v[j],v[j+1]) for j in range(0,k,2)]
            for s in range(1,n+1):
                q=s/n; b=c
                while len(b)>1: b=[(a[0]*(1-q)+e[0]*q,a[1]*(1-q)+e[1]*q) for a,e in zip(b,b[1:])]
                out.append(b[0])
        cur=out[-1]
        if cmd=='M': cmd='L'
    return out
def path(geo):
    if geo.geom_type=='MultiPolygon': return ''.join(path(x) for x in geo.geoms)
    return ''.join('M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in list(r.simplify(.12).coords)[:-1])+'Z' for r in [geo.exterior,*geo.interiors])
def rope(d,r): return LineString(pts(d,22)).buffer(r,quad_segs=10)
# 一个形体：渐变底色 + 左上暖光 + 右下冷影 + 边缘一线反光 + 细描边
def vol(d,light,base,dark,bounce='#8fb0d8',inner='',w=3.4,sh=30,hl=16,so=.75,ho=.75,ol=OUT,bo=.55):
    i,df=lin([(0,light),(.42,base),(1,dark)],.2,0,.75,1); c=uid('c')
    return (df+f'<clipPath id="{c}"><path d="{d}" clip-rule="evenodd"/></clipPath>'+p(d,f'url(#{i})')+f'<g clip-path="url(#{c})">'+inner
      +g(p(d,s=dark,w=sh,x=bl(7,so)),-7,-9)+g(p(d,s=light,w=hl,x=bl(4,ho)),5,6)+g(p(d,s=bounce,w=6,x=bl(2,bo)),-2.5,-3)+'</g>'+(p(d,s=ol,w=w) if w else ''))
def face(st,x=0,y=0,k=1,lidc='#c96a3c',blush='#e8604c'):
    L='#3a1812'; s=''.join(ell(q*35,12,9,6,blush,0,bl(2,.55)) for q in(-1,1))
    if st=='sleep': s+=p('M-26 -2 Q-18 6 -10 -2',s=L,w=3.8)+p('M10 -2 Q18 6 26 -2',s=L,w=3.8)+ell(0,13,3.6,4.6,L)
    if st=='shock':
        for q in(-1,1): s+=ell(17*q,-5,13,14,'#fffaf0')+p(f'M{17*q-13} -5 a13 14 0 1 0 26 0 a13 14 0 1 0 -26 0Z',s=L,w=2.8)+ell(17*q+1,-3,5,5.6,L)+ell(17*q-1,-5.5,1.8,1.8,'#fff')
        s+=p('M-31 -27 Q-25 -32 -18 -31',s=L,w=3.4)+p('M31 -27 Q25 -32 18 -31',s=L,w=3.4)+ell(0,21,7.5,10,L)+ell(0,25,4.6,4.6,'#c4473f')
    if st=='meh':
        for q in(-1,1): s+=p(f'M{17*q-12} -1 a12 12 0 0 0 24 0Z','#fffaf0',L,2.8)+p(f'M{17*q-5} -1 a5 5.5 0 0 0 10 0Z',L)+p(f'M{17*q-15} -2 H{17*q+15}'.replace('H','L')+' -2',s=L,w=3.8)
        s+=p('M-9 21 Q0 15 9 21',s=L,w=3.6)
    return g(s,x,y,k)
# ---- 食材：返回 图, 轮廓 ----
CIR=lambda r,x=0,y=0:path(Point(x,y).buffer(r,quad_segs=16))
def pea(st):
    d=CIR(54); stem=path(rope('M1 -50 Q3 -70 21 -76',5))
    leaf='M2 -50 C-18 -66 -34 -60 -40 -48 C-26 -40 -12 -42 2 -50Z'
    s=vol(stem,'#b9d27a','#6f9c48','#3f6e3c',w=2.8,sh=5,hl=3)+vol(d,'#d6e795','#94bd57','#417d4b','#a8dcd0',sh=36)+vol(leaf,'#b9d27a','#76a34c','#3f6e3c',w=2.8,sh=8,hl=5)
    return s+soft(-24,-22,13,7,-38,.85)+face(st,0,7,.95,blush='#e58a4c'),[d,stem,leaf]
def bacon(st):
    f=lambda x:14*math.cos(math.pi*x/62)+2*math.sin(x/17); X=range(-100,101,5)
    band=lambda t,u:'M'+'L'.join(f'{x} {f(x)+t:.1f}' for x in X)+'L'+'L'.join(f'{x} {f(x)+u:.1f}' for x in reversed(X))+'Z'
    def fat(t,u,n): 
        R=random.Random(n); a=[(x,f(x)+t+R.uniform(-2,2)) for x in X]; b=[(x,f(x)+u+R.uniform(-2.5,2.5)) for x in reversed(X)]
        i,df=lin([(0,'#fde6d2'),(1,'#eab59b')]); return df+p('M'+'L'.join(f'{x} {y:.1f}' for x,y in a+b)+'Z',f'url(#{i})')
    d=path(Polygon(pts(band(-37,37),2)).buffer(-4).buffer(4))
    fold=''.join(ell(x,0,17,60,'#fff0e0',0,bl(7,.38)) for x in(-66,58))+''.join(ell(x,0,16,60,'#5d1a2c',0,bl(7,.34)) for x in(-24,30,-100,100))
    s=vol(d,'#e77d68','#c5483f','#7f2733','#c9a2d8',fat(-25,-13,3)+fat(18,29,4)+p(band(-6,-4),'#a9383a',x='opacity=".6"')+fold,sh=16,hl=9,so=.6)
    return s+face(st,0,14,.82,blush='#ff9a86'),[d]
def sausage(st):
    w='M-78 -16 Q0 40 78 -16'; d=path(rope(w,34)); k=[path(rope(f'M{q*92} -28 L{q*113} -44',5).union(rope(f'M{q*92} -28 L{q*117} -29',5))) for q in(-1,1)]
    i=''.join(p(f'M{x-8} {y+12} Q{x+3} {y+2} {x+8} {y-14}',s='#6d2219',w=6,x='opacity=".62"')+p(f'M{x-5} {y+13} Q{x+6} {y+3} {x+11} {y-13}',s='#f0a070',w=1.8,x='opacity=".6"') for x,y in((-68,2),(-50,10),(52,9),(70,0)))
    s=''.join(vol(q,'#c9764c','#9b4630','#642a22',w=2.8,sh=5,hl=3) for q in k)+vol(d,'#ee9a62','#c65a35','#7a2b27','#c7a0cf',i,sh=30)
    s+=p('M-80 -34 Q-56 -14 -20 -6',s='#fff0d8',w=7,x=bl(2,.75))+p('M34 -8 Q50 -14 62 -22',s='#fff0d8',w=4,x=bl(2,.4))
    return s+face(st,0,11,.95),[d,*k]
def pretzel(st):
    w='M-46 62 C-30 30 10 10 30 -25 C50 -65 105 -70 108 -15 C110 45 55 84 0 84 C-55 84 -110 45 -108 -15 C-105 -70 -50 -65 -30 -25 C-10 10 30 30 46 62'
    full=rope(w,19).union(rope('M-96 30 C-76 70 -38 86 0 86 C38 86 76 70 96 30',26)).buffer(-3).buffer(3); d=path(full)
    st_='M-38 -38 C-14 6 14 16 38 46'; seg=LineString(pts(st_,22)); sd=path(seg.buffer(17,quad_segs=10))
    c=uid('c'); C=('#efb878','#b36a35','#6b331f')
    s=vol(d,*C,'#a99bd0',sh=26,hl=13)+f'<clipPath id="{c}"><path d="{d}" clip-rule="evenodd"/></clipPath><g clip-path="url(#{c})">'+g(p(sd,'#4a2219',x=bl(4,.5)),3,5)+vol(sd,*C,'#a99bd0',w=0,sh=16,hl=9)
    mid=LineString(pts(st_,22)[7:17])
    for q in(17,-17):
        o=mid.offset_curve(q); s+=p('M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in o.coords),s=OUT,w=3.2)
    s+='</g>'+p('M-100 -26 C-96 -50 -78 -58 -60 -50',s='#fff0d2',w=6,x=bl(2,.7))+p('M64 -52 C78 -56 90 -48 96 -34',s='#fff0d2',w=5,x=bl(2,.6))
    for x,y,r in((-102,6,20),(-46,-42,50),(48,-44,-30),(104,2,70),(-76,54,10),(78,50,40),(2,10,0),(-36,40,0),(30,38,40),(-88,-30,15),(-60,68,30),(62,68,10)):
        s+=g('<rect x="-3.6" y="-2" width="9" height="8" rx="2.4" fill="#5b2a1c" opacity=".45"/><rect x="-4.5" y="-4" width="9" height="7.6" rx="2.4" fill="#fffaf2"/><rect x="-4.5" y="1" width="9" height="2.6" rx="1.3" fill="#cfc6de"/>',x,y,1,r)
    return s+face(st,0,85,.8,blush='#ea7a4a'),[d]
def schnitzel(st):
    R=random.Random(5); base=pts('M-98 2 C-108 -36 -70 -56 -38 -50 C-16 -70 26 -64 46 -50 C86 -58 112 -26 98 2 C110 32 74 52 48 46 C20 62 -20 58 -42 46 C-78 56 -104 34 -98 2Z',26)
    P=Polygon([(x*(1+R.uniform(-.018,.018)),y*(1+R.uniform(-.04,.04))) for x,y in base]).buffer(2.2).buffer(-1.4); d=path(P); cr=''
    for _ in range(150):
        x,y=R.uniform(-102,102),R.uniform(-62,60)
        if P.contains(Point(x,y)): q=R.random(); cr+=ell(round(x,1),round(y,1),round(R.uniform(1.6,4.2),1),round(R.uniform(1.2,2.8),1),'#fbdc97' if q<.5 else '#9a5522',R.randint(0,180),f'opacity="{.65 if q<.5 else .42}"')
    s=vol(d,'#f7cf84','#d99643','#8a4722','#b5a3cc',cr+soft(-30,-30,52,14,-10,.5,'#ffe9b4',7),sh=26)
    r=CIR(26); lem=vol(r,'#fff3a8','#f2cd4d','#d39a2c','#c9dca0',''.join(p(f'M{6*math.cos(a):.1f} {6*math.sin(a):.1f}L{19*math.cos(a-.36):.1f} {19*math.sin(a-.36):.1f}Q{23*math.cos(a):.1f} {23*math.sin(a):.1f} {19*math.cos(a+.36):.1f} {19*math.sin(a+.36):.1f}Z','#fff0a0') for a in[i*math.pi/3 for i in range(6)]),w=2.8,sh=9,hl=5)
    par=''.join(vol(CIR(9,x,y),'#a9cf74','#5f9450','#33603f',w=2.4,sh=7,hl=4) for x,y in((-9,2),(7,4),(0,-7)))
    s+=ell(56,-32,28,24,'#4a2219',0,bl(4,.45))+g(par,28,-52,.95)+g(lem,54,-42)
    return s+face(st,-6,8,1,blush='#e8693c'),[d,CIR(26,54,-42)]
def cake(st):
    d='M-69 -46 Q-69 -57 -58 -57 L58 -57 Q69 -57 69 -46 L69 59 Q69 70 58 70 L-58 70 Q-69 70 -69 59Z'
    i1,f1=lin([(0,'#fffaf0'),(.7,'#f6e5d8'),(1,'#d9bfc8')]); i2,f2=lin([(0,'#8a5138'),(1,'#4c2524')]); R=random.Random(3)
    crumbs=''.join(ell(R.randint(-66,66),R.choice([R.randint(-48,-18),R.randint(42,64)]),2.2,1.6,R.choice(['#a96b4a','#3c1b1c']),0,'opacity=".6"') for _ in range(46))
    i3,f3=lin([(0,'#5d2230',0),(.6,'#5d2230',.05),(1,'#3b1838',.42)],0,0,1,.25)
    inn=f1+f2+f3+'<rect x="-72" y="-60" width="144" height="132" fill="url(#%s)"/>'%i2+crumbs+'<path d="M-72 -14 Q-30 -19 0 -14 T72 -14 L72 37 Q30 41 0 37 T-72 37Z" fill="url(#%s)"/>'%i1+p('M-72 39 Q-30 43 0 39 T72 39',s='#b52b41',w=5,x='opacity=".85"')+'<rect x="-72" y="-60" width="144" height="132" fill="url(#%s)"/>'%i3
    top='M-78 -52 Q-78 -74 -54 -74 L54 -74 Q78 -74 78 -52 Q78 -34 66 -34 Q55 -34 54 -46 Q50 -24 37 -24 Q24 -24 22 -44 Q16 -35 6 -37 Q-4 -40 -6 -46 Q-12 -18 -27 -20 Q-42 -22 -42 -46 Q-46 -32 -60 -33 Q-78 -34 -78 -52Z'
    s=vol(d,'#8a5138','#6d3b2c','#4c2524','#a99bd0',inn,sh=8,so=.3,hl=5,ho=.25)+g(p(top,'#3b1420',x=bl(4,.4)),2,6)+vol(top,'#ffffff','#fbf1e6','#d3bccb','#c5b8e2',sh=14,hl=8,so=.8)
    for x,r in((-54,20),(-28,-30),(34,15),(57,-25)): s+=g('<rect x="-8" y="-2.4" width="16" height="4.8" rx="2.4" fill="#5b2c23"/><rect x="-7" y="-2" width="12" height="1.6" rx=".8" fill="#a56a50"/>',x,-62,1,r)
    ch=CIR(19,2,-86); s+=ell(4,-71,20,5,'#5d2230',0,bl(2,.45))+vol(ch,'#f0697a','#bf2740','#6b1030','#d58bc0',w=3,sh=12,hl=6)+soft(-5,-94,5,3.4,-30,.95,'#fff',1)+p('M4 -103 Q9 -122 27 -126',s='#5a3524',w=3.6)
    return s+face(st,0,10,.92,blush='#ee8a94'),[d,top,ch]
def knuckle(st):
    bone='M-16 -78 L-19 -132 C-44 -132 -46 -164 -20 -166 C-14 -184 14 -184 20 -166 C46 -164 44 -132 19 -132 L16 -78Z'
    d='M-34 -98 C-50 -84 -58 -62 -82 -40 C-126 -4 -134 62 -88 96 C-46 124 46 124 88 96 C134 62 126 -4 82 -40 C58 -62 50 -84 34 -98 C16 -108 -16 -108 -34 -98Z'
    cr='M-34 -98 C-50 -82 -58 -60 -82 -38 C-112 -12 -116 16 -100 24 C-84 30 -78 6 -58 8 C-40 10 -42 28 -24 24 C-8 20 -10 2 8 4 C26 6 24 26 44 22 C62 18 60 2 78 6 C96 12 112 20 111 4 C108 -14 96 -28 82 -40 C58 -62 50 -84 34 -98 C16 -106 -16 -106 -34 -98Z'
    h=''
    for a in range(-6,7):
        for q in(1,-1):
            x=a*30; h+=p(f'M{x-q*70} -110 Q{x-q*4} -50 {x+q*66} 30',s='#8c3f22',w=3.6,x='opacity=".75"')+p(f'M{x-q*70+3} -107 Q{x-q*4+3} -47 {x+q*66+3} 33',s='#ffd890',w=1.8,x='opacity=".55"')
    s=vol(bone,'#fffaf0','#f3e2cb','#c0a5b0',sh=14,hl=7)+ell(0,-90,30,9,OUT,0,bl(4,.5))+vol(d,'#d9794c','#a8432f','#5a1c28','#c08fc6',soft(-82,60,9,26,24,.35,'#ffc49a',4),sh=46,hl=16)
    s+=f'<g>'+g(p(cr,'#4a1720',x=bl(4,.45)),2,7)+vol(cr,'#f5b765','#cf7a34','#8a3a26','#c08fc6',h,w=2.8,sh=24,hl=14,so=.6)+'</g>'
    s+=p('M-60 -48 C-80 -30 -90 -16 -94 -2',s='#fff2d6',w=9,x=bl(2,.8))+soft(-18,-84,14,5,-14,.7)+p('M100 58 C92 78 78 90 60 97',s='#d9a0c8',w=5,x=bl(2,.5))
    return s+face(st,0,56,1.25,blush='#f07a50'),[d,bone]
def ice(b='#6d8fc4'):
    d='M-50 -38 Q-50 -50 -38 -50 L38 -50 Q50 -50 50 -38 L50 38 Q50 50 38 50 L-38 50 Q-50 50 -50 38Z'
    inn=p('M-50 -26 L30 -30 L50 -50 L-50 -50Z','#ffffff',x='opacity=".45"')+p('M30 -30 L34 50 L50 50 L50 -50Z','#5f7fb8',x='opacity=".35"')+p('M-24 18 L-6 0 L4 12 L20 -8',s='#fff',w=2.6,x='opacity=".8"')+''.join(ell(x,y,r,r,'#fff',0,'opacity=".55"') for x,y,r in((-28,30,3),(12,32,4),(-12,34,2),(-34,-8,2.4)))
    return vol(d,'#effaff','#b4d8ec','#7396c4','#e9d8f6',inn,ol='#3f4f78',sh=16,hl=9,so=.5)+soft(-30,-36,12,4,-10,.95,'#fff',1),[d]
def drill():
    tip='M-29 -18 L-3 -88 Q0 -94 3 -88 L29 -18Z'; bd='M-40 -14 Q-40 -25 -29 -25 L29 -25 Q40 -25 40 -14 L40 30 Q40 58 0 58 Q-40 58 -40 30Z'
    i,df=lin([(0,'#8d9bb8'),(.28,'#ffffff'),(.55,'#c3cbdc'),(1,'#66718f')],0,0,1,0); c=uid('c')
    s=df+f'<clipPath id="{c}"><path d="{tip}"/></clipPath>'+p(tip,f'url(#{i})')+f'<g clip-path="url(#{c})">'+''.join(p(f'M-34 {y} Q0 {y+4} 34 {y-22}',s='#56607e',w=4.5)+p(f'M-34 {y+4} Q0 {y+8} 34 {y-18}',s='#fff',w=2,x='opacity=".7"') for y in(-20,-40,-60,-76))+'</g>'+p(tip,s=OUT,w=3.4)
    s+=vol(bd,'#ff9b78','#e2553c','#8f2338','#f0a8d0',sh=30,hl=14)+p('M-38 34 Q0 46 38 34',s='#8f2338',w=2.6,x='opacity=".7"')
    s+=vol(CIR(20,-1,8),'#f4fbff','#a9d3e6','#4f79a6','#fff',w=3.4,sh=12,hl=5)+p('M-12 2 Q-8 -4 0 -5',s='#fff',w=4,x='opacity=".95"')
    return s,[tip,bd]
ALL=dict(pea=pea,bacon=bacon,sausage=sausage,pretzel=pretzel,schnitzel=schnitzel,cake=cake,knuckle=knuckle)
NAMES=dict(pea='豌豆',bacon='培根',sausage='香肠',pretzel='扭结面包',schnitzel='肉排',cake='黑森林蛋糕',knuckle='巨型猪肘')
QY=dict(pretzel=98,knuckle=62,cake=24)
def shadow(D,c,k,dx=4,dy=9,o=.42): return f'<g transform="translate({dx} {dy})" {bl(4,o)}>'+''.join(p(d,c) for d in D)+'</g>'
def food(n,st,x,y,k,r=0,T=None):
    s,D=ALL[n]('sleep' if st=='dark' else st); T=T or dict(sh='#5b4a78',sil=('#6a5a86','#3a2f58','#241c3e'),q='#efe6ff')
    # 影子始终朝右下，不跟着食材转
    a=math.radians(-r); ox,oy=5/k*.45,11/k*.45; dx,dy=ox*math.cos(a)-oy*math.sin(a),ox*math.sin(a)+oy*math.cos(a)
    out=shadow(D,T['sh'],k,dx,dy)
    if st=='dark':
        U=unary_union([Polygon(pts(d.split('Z')[0]+'Z' if n!='pretzel' else d.split('Z')[0],8)).buffer(.1) for d in D]); u=path(U)
        if n=='pretzel': u=D[0]
        out+=vol(u,*T['sil'],T['silb'] if 'silb' in T else '#a99be0',w=0,sh=22,hl=9,ho=.8)+f'<text x="0" y="{QY.get(n,17)}" text-anchor="middle" font-family="Noto Sans SC, sans-serif" font-weight="700" font-size="{54 if n=="knuckle" else 42}" fill="{T["q"]}">?</text>'
    else: out+=s
    return g(out,x,y,k,r)
def zz(x,y,k,c): return g(p('M0 0 L12 0 L0 14 L12 14',s=c,w=3.4)+p('M19 -19 L27 -19 L19 -9 L27 -9',s=c,w=2.8),x,y,k)
