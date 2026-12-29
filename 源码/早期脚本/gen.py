import re,math,random,json,sys
L='#3d1a10'   # 统一描边色
def P(d,f='none',s=L,w=7,x=''): return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {x}/>'
def F(d,f,x=''): return f'<path d="{d}" fill="{f}" stroke="none" stroke-width="0" {x}/>'
def C(x,y,r,f,s=L,w=7): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{s}" stroke-width="{w}"/>'
def E_(x,y,a,b,f,s='none',w=0,t=''): return f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{f}" stroke="{s}" stroke-width="{w}" {t}/>'
def G(s,x=0,y=0,k=1,r=0,e=''): return f'<g transform="translate({x} {y}) rotate({r}) scale({k})" {e}>{s}</g>'
def flat(s,c,extra=0):
    s=re.sub(r'fill="(?!none)[^"]*"',f'fill="{c}"',s)
    s=re.sub(r'stroke="(?!none)[^"]*"',f'stroke="{c}"',s)
    s=re.sub(r'stroke-width="([\d.]+)"',lambda m:f'stroke-width="{float(m[1])+(extra if float(m[1])>0 else 0)}"',s)
    return s
# ---- 表情 ----
def face(st,x=0,y=0,k=1,blush='#f0795a'):
    s=''
    if st=='sleep':
        s+=P('M-27 -3 Q-18 7 -9 -3',w=5)+P('M9 -3 Q18 7 27 -3',w=5)+E_(0,13,4.5,5.5,L)
    if st=='shock':
        for q in(-1,1): s+=C(17*q,-5,13.5,'#fff',w=5)+C(17*q+1,-4,4,L,w=0)
        s+=P('M-32 -29 L-20 -33',w=5)+P('M32 -29 L20 -33',w=5)+E_(0,20,7.5,10,'#8d2424',L,5)
    if st=='meh':
        for q in(-1,1):
            s+=C(17*q,0,11.5,'#fff',w=5)+C(17*q,4,4,L,w=0)+F(f'M{17*q-15} -17 H{17*q+15} V-1 H{17*q-15} Z',  'LID')+P(f'M{17*q-13} -1 H{17*q+13}',w=5)
        s+=P('M-9 20 Q0 14 9 20',w=5)
    s+=E_(-35,11,6.5,4.5,blush)+E_(35,11,6.5,4.5,blush)
    return G(s,x,y,k)
def lid(s,c): return s.replace('LID',c)
def zzz(x,y,k=1): return G(P('M0 0 H13 L0 15 H13',w=5,s='#8a5a2a')+P('M20 -20 H29 L20 -9 H29',w=4,s='#8a5a2a'),x,y,k)
# ---- 食材：返回 (形体, 脸) ----
def pea(st):
    b=C(0,0,54,'#7fbf3f')+F('M-49 14 A51 51 0 0 0 50 8 A60 60 0 0 1 -49 14Z','#5d9c2c')+E_(-22,-29,13,7,'#d5efa0',t='transform="rotate(-35 -22 -29)"')
    b=P('M2 -52 Q4 -74 24 -76',w=16)+P('M2 -52 Q4 -74 24 -76',s='#5d9c2c',w=5)+b
    return b,lid(face(st,0,4,.95,'#e8a03c'),'#7fbf3f')
def bacon(st):
    f=lambda x:14*math.cos(math.pi*x/62)
    X=range(-100,101,8)
    line=lambda dy,a=-100,b=100:'M'+' L'.join(f'{x} {f(x)+dy:.1f}' for x in X if a<=x<=b)
    band=lambda t,u:line(t)+' L'+' L'.join(f'{x} {f(x)+u:.1f}' for x in reversed(X))+'Z'
    b=P(band(-38,38),'#c8412f')+F(band(-34,-29),'#e2664c')+F(band(-26,-14),'#f7d3b0')+F(band(19,28),'#f7d3b0')+F(band(28,35),'#a52f24')+P(band(-38,38))
    return b,lid(face(st,0,15,.82,'#ff9a78'),'#c8412f')
def sausage(st):
    w='M-78 -16 Q0 40 78 -16'
    b=P('M-96 -30 L-112 -44 M-98 -28 L-118 -28',w=13)+P('M96 -30 L112 -44 M98 -28 L118 -28',w=13)
    b+=P(w,w=80)+P(w,s='#a9431f',w=66)+f'<g transform="translate(-1 -5)">'+P(w,s='#d9652f',w=54)+'</g>'
    b+=P('M-76 -34 Q-60 -24 -46 -18',s='#ffc08a',w=9)
    for x,y in((-66,2),(66,2)): b+=P(f'M{x-9} {y+11} L{x+9} {y-13}',s='#7d2c15',w=7)
    return b,lid(face(st,0,9,.95,'#ff9b62'),'#d9652f')
def pretzel(st):
    w='M-46 62 C-30 30 10 10 30 -25 C50 -65 105 -70 108 -15 C110 45 55 84 0 84 C-55 84 -110 45 -108 -15 C-105 -70 -50 -65 -30 -25 C-10 10 30 30 46 62'
    belly='M-96 30 C-76 70 -38 86 0 86 C38 86 76 70 96 30'
    b=P(w,w=46)+P(belly,w=62)+P(w,s='#9c4f1c',w=32)+P(belly,s='#9c4f1c',w=48)
    b+='<g transform="translate(-1 -4)">'+P(w,s='#c9772d',w=23)+P(belly,s='#c9772d',w=38)+'</g>'
    b+=P('M-22 -20 C-8 4 12 16 26 32',w=46,x='style="stroke-linecap:butt"')+P('M-32 -32 C-12 4 14 14 34 42',s='#c9772d',w=30)
    b+=P('M-100 -30 C-94 -52 -76 -58 -62 -52',s='#ffd08a',w=7)+P('M62 -54 C76 -58 90 -52 97 -38',s='#ffd08a',w=7)
    for x,y,r in((-101,4,20),(-46,-44,50),(48,-42,-30),(103,2,70),(-74,52,10),(76,50,40),(4,12,0),(-37,38,0),(34,36,40)):
        b+=f'<rect x="{x-5}" y="{y-4}" width="10" height="8" rx="2" transform="rotate({r} {x} {y})" fill="#fffaf0" stroke="none" stroke-width="0"/>'
    return b,lid(face(st,0,82,.82,'#f29a4a'),'#c9772d')
def schnitzel(st):
    d='M-96 6 C-104 -34 -72 -58 -40 -54 C-18 -74 30 -72 48 -54 C84 -56 108 -26 98 6 C104 36 74 60 44 54 C18 72 -24 70 -44 56 C-78 62 -100 38 -96 6Z'
    b=P(d,'#e6a23a')+F('M-92 14 C-80 44 -50 46 -34 40 C-10 56 20 54 42 40 C70 44 90 30 97 8 C104 36 74 58 44 52 C18 69 -24 67 -44 53 C-76 58 -94 38 -92 14Z','#c47f22')
    b+=P('M-76 -22 Q-66 -40 -44 -40',s='#ffe09a',w=8)
    for x,y in((-74,4),(-58,30),(66,-28),(80,2),(58,26),(-14,-52),(20,48),(-30,44)): b+=P(f'M{x} {y} q5 -5 10 0',s='#a8661a',w=4.5)
    b+=G(C(0,0,27,'#fff3b0')+C(0,0,20,'#ffd93b',w=0)+''.join(P(f'M0 0 L{19*math.cos(a):.1f} {19*math.sin(a):.1f}',s='#fff3b0',w=4) for a in[i*math.pi/3 for i in range(6)]),52,-46)
    return b,lid(face(st,-6,6,1.05,'#f0703a'),'#e6a23a')
def cake(st):
    b=P('M-70 -46 Q-70 -58 -58 -58 H58 Q70 -58 70 -46 V60 Q70 70 60 70 H-60 Q-70 70 -70 60Z','#7d4527')
    b+=F('M-66 -14 H66 V36 H-66Z','#fff3e0')+F('M-66 28 H66 V36 H-66Z','#ecd3b4')
    b+=F('M-66 48 H66 V60 Q66 66 58 66 H-58 Q-66 66 -66 60Z','#5f3019')
    b+=P('M-78 -50 Q-78 -74 -54 -74 H54 Q78 -74 78 -50 Q78 -34 66 -34 Q55 -34 54 -46 Q50 -26 36 -26 Q24 -26 22 -44 Q16 -36 6 -38 Q-4 -40 -6 -46 Q-12 -20 -28 -22 Q-42 -24 -42 -46 Q-46 -34 -60 -34 Q-78 -34 -78 -50Z','#fffaf0')
    for x,r in((-50,20),(-26,-30),(34,15),(56,-25)): b+=f'<rect x="{x-9}" y="-65" width="18" height="6" rx="3" transform="rotate({r} {x} -62)" fill="#5f3019" stroke="none" stroke-width="0"/>'
    b+=C(2,-88,19,'#d42a3c')+E_(-5,-95,5,4,'#ffb3b3')+P('M4 -106 Q10 -126 28 -128',w=5)
    return b,lid(face(st,0,8,.95,'#f58d8d'),'#fff3e0')
def knuckle(st):
    bone=P('M-17 -78 L-20 -132 C-44 -132 -46 -164 -20 -166 C-14 -184 14 -184 20 -166 C46 -164 44 -132 20 -132 L17 -78Z','#fff4dc')+F('M6 -90 L8 -134 C24 -136 32 -146 28 -156 C42 -148 38 -134 18 -134 L15 -90Z','#e5cfa6')
    d='M-34 -98 C-50 -84 -58 -62 -82 -40 C-126 -4 -134 62 -88 96 C-46 124 46 124 88 96 C134 62 126 -4 82 -40 C58 -62 50 -84 34 -98 C16 -108 -16 -108 -34 -98Z'
    b=bone+P(d,'#b8481f')
    b+=F('M-109 46 C-84 92 72 96 112 34 C112 62 104 80 86 92 C46 119 -46 119 -86 92 C-100 82 -108 66 -109 46Z','#8c2f14')
    b+=F('M-30 -93 C-46 -78 -54 -58 -76 -38 C-104 -14 -108 14 -98 20 C-84 26 -80 2 -60 4 C-42 6 -44 22 -26 18 C-10 14 -12 -2 6 0 C24 2 22 20 42 16 C60 12 58 -2 76 2 C94 8 108 16 107 2 C104 -14 92 -28 78 -38 C54 -58 46 -78 30 -93 C14 -101 -14 -101 -30 -93Z','#e08a2c')
    for a in('M-46 -62 L-22 -36','M-14 -92 L14 -58','M22 -84 L46 -50','M-72 -34 L-50 -10','M-22 -36 L-2 -10','M14 -58 L38 -28','M46 -50 L72 -22','M38 -28 L56 -8',
             'M46 -62 L22 -36','M14 -92 L-14 -58','M-22 -84 L-46 -50','M72 -34 L50 -10','M-14 -58 L-38 -28','M22 -36 L2 -10','M-38 -28 L-56 -8'): b+=P(a,s='#a4521a',w=5)
    b+=P('M-62 -42 C-80 -28 -92 -14 -94 0',s='#ffd884',w=9)+P('M-96 40 Q-94 56 -84 68',s='#e2743c',w=9)
    return b,lid(face(st,0,52,1.25,'#ef7a45'),'#b8481f')
def ice():
    return P('M-50 -40 Q-50 -50 -40 -50 H40 Q50 -50 50 -40 V40 Q50 50 40 50 H-40 Q-50 50 -50 40Z','#a9dcf0')+F('M-46 26 H30 V-46 H40 Q46 -46 46 -40 V40 Q46 46 40 46 H-40 Q-46 46 -46 40Z','#74b6d8')+P('M-32 -12 V-32 H-12',s='#fff',w=9)+P('M-20 16 L-4 0 L4 12 L18 -6',s='#fff',w=5)
def drill():
    b=P('M-30 -18 L0 -92 L30 -18Z','#dfe5ea')+F('M4 -80 L26 -20 H6Z','#aab6c0')+P('M-20 -42 L12 -58 M-28 -22 L22 -42',w=6)
    b+=P('M-40 -14 Q-40 -24 -30 -24 H30 Q40 -24 40 -14 V34 Q40 58 0 58 Q-40 58 -40 34Z','#ff6a1f')+F('M22 -20 H30 Q36 -20 36 -14 V34 Q36 52 6 54 Q22 46 22 30Z','#d04a0c')
    b+=C(-2,14,21,'#c9eef7')+P('M-12 8 Q-8 0 0 0',s='#fff',w=6)+P('M-30 -12 H8',s='#ffb184',w=6)
    return b
ALL=dict(pea=pea,bacon=bacon,sausage=sausage,pretzel=pretzel,schnitzel=schnitzel,cake=cake,knuckle=knuckle)
NAMES=dict(pea='豌豆',bacon='培根',sausage='香肠',pretzel='扭结面包',schnitzel='肉排',cake='黑森林蛋糕',knuckle='巨型猪肘')
def food(n,st='sleep',x=0,y=0,k=1,r=0,rim=16,label=None):
    b,f=ALL[n](st)
    if st=='dark': s=flat(b,'#fff6d8',rim)+flat(b,'#24120c')+f'<text x="0" y="{ {"pretzel":100,"knuckle":60,"cake":22}.get(n,20)}" text-anchor="middle" font-family="ZCOOL KuaiLe, sans-serif" font-size="{56 if n=="knuckle" else 44}" fill="#fff6d8" stroke="#fff6d8" stroke-width="3">?</text>'
    else: s=flat(b,'#fff6d8',rim)+b+f
    return G(s,x,y,k,r)
# ---- 土豆泥场景 ----
def scene(W=400,H=700):
    R=random.Random(7); s=f'<rect width="{W}" height="{H}" fill="#f8dd8c"/>'
    # 一勺一勺的土豆泥纹
    for y in range(-10,H+40,58):
        for x in range(-30,W+60,96):
            x0=x+(48 if (y//58)%2 else 0)+R.randint(-14,14); y0=y+R.randint(-10,10)
            s+=P(f'M{x0-34} {y0} q17 -24 36 -6 q16 -16 32 4',s='#fff0bd',w=9)+P(f'M{x0-30} {y0+11} q17 -20 34 -4',s='#e9c468',w=5)
    for i in range(34):
        x,y,a=R.randint(6,W-6),R.randint(6,H-6),R.randint(0,180)
        s+=f'<rect x="{x-6}" y="{y-2}" width="{R.choice([9,12])}" height="4.5" rx="2" transform="rotate({a} {x} {y})" fill="#5f9a35"/>'
    for x,y,a,b in((338,96,30,14),(52,590,34,15)): s+=E_(x,y,a,b,'#ffc21f')+E_(x-7,y-4,a*.4,b*.3,'#fff0a0')
    # 勺子挖过的隧道
    pts=[]
    for i in range(0,41):
        y=196+i*14; pts.append((196+46*math.sin((y-180)/105)+(12*math.sin(y/29)),y,33+5*math.sin(i*2.1)))
    o=lambda dy,dr,c:''.join(f'<circle cx="{x:.0f}" cy="{y+dy:.0f}" r="{r+dr:.1f}" fill="{c}"/>' for x,y,r in pts)
    s+=o(-3,10,'#fff3c4')+o(0,1,'#d79a35')+o(6,-3,'#edbf5c')
    # 肉汁：沿右壁往下流
    for i,side in((5,1),(9,-1),(13,1),(18,-1),(23,1),(27,-1),(31,1),(36,-1)):
        x,y,r=pts[i]; x+=side*(r-3); l=R.randint(24,44)
        s+=P(f'M{x:.0f} {y-20:.0f} q{side*5} 12 0 {l}',s='#8a3d12',w=17)+P(f'M{x-3:.0f} {y-14:.0f} q{side*4} 6 1 {l*.4:.0f}',s='#e79a55',w=5)
    return s,pts
def board_scene():
    s,pts=scene()
    for n,st,x,y,k,r in(('pretzel','sleep',68,120,.46,-8),('pea','sleep',330,205,.36,0),('cake','dark',338,330,.44,6),('bacon','sleep',72,300,.42,14),('schnitzel','dark',66,455,.5,-6),('knuckle','dark',322,590,.56,8)):
        s+=food(n,st,x,y,k,r)
    s+=G(flat(ice(),'#fff6d8',14)+ice(),290,62,.52,8)+G(flat(ice(),'#fff6d8',14)+ice(),330,452,.52,-10)
    s+=zzz(98,66,.75)+zzz(350,172,.65)+zzz(104,262,.7)
    x0,y0,_=pts[0]
    chain=[(x0,y0+10)]+[(pts[i][0],pts[i][1]) for i in(7,12,18,25)]
    s+=P('M'+' L'.join(f'{a:.0f} {b:.0f}' for a,b in chain),w=6)
    for (n,k,r),(a,b) in zip((('sausage',.42,-8),('pea',.36,10),('schnitzel',.44,8),('cake',.4,-12)),chain[1:]): s+=food(n,'shock',a,b,k,r)
    s+=G(flat(drill(),'#fff6d8',16)+drill(),x0,y0,.72,8)
    for dx,dy,q in((-40,-40,6),(-52,-22,4),(38,-52,5),(54,-30,7),(30,-74,4),(-22,-78,5)): s+=C(x0+dx,y0+dy,q,'#fff0bd','#e9c468',2)
    return f'<svg width="800" height="1400" viewBox="0 0 400 700" role="img" aria-label="钻头拖着一串吓醒的食材，在土豆泥地层里往上钻" style="display:block">{s}</svg>'
def svg(inner,w,h,vb,lab): return f'<svg width="{w}" height="{h}" viewBox="{vb}" role="img" aria-label="{lab}" style="display:block">{inner}</svg>'
def page(title,w,h,body,bg):
    return f'''<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=ZCOOL+KuaiLe&display=swap">
<style>
body{{margin:0}}
a{{color:#8c2f14}}a:hover{{color:#3d1a10}}
</style>
</helmet>
<div style="width: {w}px; height: {h}px; box-sizing: border-box; overflow: hidden; background: {bg}; color: #3d1a10; font-family: 'ZCOOL KuaiLe', 'PingFang SC', sans-serif">
{body}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
'''
def cell(n,st,w,h,k,lab,dy=0,fs=34):
    z=zzz(*{'pea':(48,-62),'bacon':(100,-62),'sausage':(104,-72),'pretzel':(122,-78),'schnitzel':(106,-66),'cake':(94,-78),'knuckle':(104,-78)}[n]) if st=='sleep' else ''
    return f'<div style="display: flex; flex-direction: column; align-items: center; gap: 4px">{svg(G(food(n,st)+z,0,dy,k),w,h,f"{-w/2} {-h/2} {w} {h}",NAMES[n])}<div style="font-size: {fs}px; line-height: 1.2">{lab}</div></div>'
def board_foods():
    row=lambda c:f'<div style="display: flex; justify-content: space-around; align-items: flex-end">{c}</div>'
    a=row(cell('pea','sleep',240,220,1.15,'豌豆',12)+cell('bacon','sleep',340,240,1.2,'培根',10)+cell('sausage','sleep',350,240,1.15,'香肠',10))
    b=row(cell('pretzel','sleep',350,300,1.1,'扭结面包',-2)+cell('schnitzel','sleep',340,270,1.2,'肉排',14)+cell('cake','sleep',320,270,1.2,'黑森林蛋糕',30))
    left=f'<div style="display: flex; flex-direction: column; gap: 30px; width: 1070px">{a}{b}</div>'
    k=cell('knuckle','sleep',480,560,1.7,'巨型猪肘',60,46)
    return page('食材样图',1600,760,f'<div style="display: flex; align-items: center; justify-content: space-between; height: 100%; box-sizing: border-box; padding: 40px 50px 40px 20px">{left}{k}</div>','#f8dd8c')
def board_faces():
    heads=['没见过','在地里睡觉','被钩住','进了袋子']; r=''
    for n,k,dy in(('sausage',1.05,8),('schnitzel',1.05,8),('knuckle',.82,24)):
        for st in('dark','sleep','shock','meh'):
            z=''
            if st=='sleep': z=zzz(*{'sausage':(104,-72),'schnitzel':(106,-66),'knuckle':(104,-78)}[n])
            if st=='shock':
                a={'sausage':(-122,-72),'schnitzel':(-112,-60),'knuckle':(-128,-70)}[n]
                z=''.join(P(f'M{a[0]+i*14} {a[1]+(2-i)*12} l-{16-i*4} -{8+i*8}',s='#d0420c',w=6) for i in range(3))
            r+=f'<div style="display: flex; justify-content: center">{svg(G(food(n,st)+z,0,dy,k),310,{"knuckle":310}.get(n,210),f"-155 {-155 if n=="knuckle" else -105} 310 {310 if n=="knuckle" else 210}",NAMES[n]+heads[["dark","sleep","shock","meh"].index(st)])}</div>'
    h=''.join(f'<div style="text-align: center; font-size: 36px; line-height: 1.2">{t}</div>' for t in heads)
    return page('表情变化',1400,900,f'<div style="display: grid; grid-template-columns: repeat(4, 1fr); gap: 14px 0; padding: 36px 40px">{h}{r}</div>','#fbe9b4')
open('project/Main.dc.html','w').write(page('地层和钻头',800,1400,board_scene(),'#f8dd8c'))
open('project/Foods.dc.html','w').write(board_foods())
open('project/Faces.dc.html','w').write(board_faces())
json.dump({"v":3,"createdOnFiles":{"v":1,"at":"2026-12-29T07:50:00Z"},"title":"食材样图","launch":{"view":"canvas"},"pages":[],
"boards":{"Main.dc.html":{"x":0,"y":0,"w":800,"h":1400,"title":"游戏里的样子"},"Foods.dc.html":{"x":880,"y":0,"w":1600,"h":760,"title":"七种食材"},"Faces.dc.html":{"x":880,"y":880,"w":1400,"h":900,"title":"表情变化"}},
"order":["Main.dc.html","Foods.dc.html","Faces.dc.html"],"notes":{},"designSystems":[]},open('project/canvas.json','w'),ensure_ascii=False)
