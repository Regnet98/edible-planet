import art2 as A, math, random, re, json, colorsys
from art2 import *
INK='#1d0d1c'
def sat(c,s=1.28,o=.06):
    r,g_,b=[int(c[i:i+2],16)/255 for i in(1,3,5)]; h,q,v=colorsys.rgb_to_hsv(r,g_,b)
    if q>.1: q=min(1,q*s+o)
    v=min(1,v*1.12) if v>.45 else v
    return '#%02x%02x%02x'%tuple(round(x*255) for x in colorsys.hsv_to_rgb(h,q,v))
def dots(c,n=7.5,r=2.35):
    i=uid('d'); return i,f'<pattern id="{i}" width="{n}" height="{n}" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><circle cx="{n/2}" cy="{n/2}" r="{r}" fill="{c}"/></pattern>'
# 美漫上色：平涂、硬边阴影、网点过渡、右下更粗的墨线
def cvol(d,light,base,dark,bounce='',inner='',w=3.4,sh=30,hl=16,so=.75,ho=.75,ol=None,bo=.55):
    light,base,dark=sat(light),sat(base),sat(dark,1.35,.1); c=uid('c'); i,df=dots(dark); big=sh>14
    ink='' if not w else g(p(d,INK,INK,w*1.25),1.6,2.2)+p(d,INK,INK,w*1.5)
    return (df+f'<clipPath id="{c}"><path d="{d}" clip-rule="evenodd"/></clipPath>'+ink+p(d,base)+f'<g clip-path="url(#{c})">'+inner
      +(g(p(d,s=f'url(#{i})',w=sh*1.75),-7,-9) if big else '')+g(p(d,s=dark,w=sh*.82),-5,-7)+g(p(d,s=light,w=hl*.62,x='opacity=".95"'),3.4,4)+'</g>')
A.vol=cvol; A.OUT=INK
A.bl=lambda n,o=1: f'opacity="{0 if n>=7 else min(1,o*1.25) if n<4 else o}"'
def comic(n,st):
    s,D=A.ALL[n](st); return s.replace('#3a1812',INK).replace('#4a2219',INK),D
TH={
 'A':dict(name='蓝 × 橙',food='蓝莓酱',main=['#1c3fb4','#2f62e6','#12266f'],acc=['#ff7a1c','#ffc02e'],hi='#8fc2ff',tun='#0d1a56',tl='#23409e',sil='#0a1038',sr='#6ea0ff',sh='#0b1647'),
 'B':dict(name='紫 × 黄',food='紫甘蓝',main=['#7a22a8','#9a35cc','#4a1270'],acc=['#ffc21c','#ff8a1c'],hi='#e6b3ff',tun='#330a52',tl='#6a2193',sil='#1f0535',sr='#c67cf2',sh='#2a0745'),
 'C':dict(name='绿 × 红',food='豌豆泥',main=['#178a4a','#27b25e','#0b5636'],acc=['#f0302c','#ff8a2a'],hi='#a6f0a0',tun='#07402c',tl='#15784a',sil='#04251c',sr='#5fd68a',sh='#063524'),
}
W,H=400,700
def ground(k):
    T=TH[k]; m,l,d=T['main']; R=random.Random(9); i,df=dots(d,9,2.6); s=df+f'<rect width="{W}" height="{H}" fill="{m}"/>'
    if k in'AC':
        for y in range(-20,H+70,48):
            for x in range(-20,W+60,60):
                a=x+(30 if (y//48)%2 else 0)+R.randint(-7,7); b=y+R.randint(-7,7); r=R.randint(27,37); c=uid('c')
                s+=f'<clipPath id="{c}"><circle cx="{a}" cy="{b}" r="{r}"/></clipPath><circle cx="{a}" cy="{b}" r="{r+2.2}" fill="{d}"/><circle cx="{a}" cy="{b}" r="{r}" fill="{l if R.random()<.32 else m}"/><g clip-path="url(#{c})"><circle cx="{a-9}" cy="{b-11}" r="{r*1.02:.0f}" fill="none" stroke="{d}" stroke-width="0"/><path d="M{a-r-9} {b-r-9} h{2*r+20} v{2*r+20} h{-2*r-20}Z M{a-7+r} {b-9} a{r} {r} 0 1 0 {-2*r} 0 a{r} {r} 0 1 0 {2*r} 0Z" fill="{d}" fill-rule="evenodd" opacity=".75"/></g>'
                s+=p(f'M{a-r*.62:.0f} {b-r*.2:.0f} Q{a-r*.55:.0f} {b-r*.62:.0f} {a-r*.1:.0f} {b-r*.68:.0f}',s=T['hi'],w=3,x='opacity=".5"')
                if k=='A' and R.random()<.6:
                    X,Y=a+R.randint(-3,9),b+R.randint(-2,9); st='M'+'L'.join(f'{X+(11 if j%2 else 5)*math.cos(j*math.pi/5):.1f} {Y+(9 if j%2 else 4)*math.sin(j*math.pi/5):.1f}' for j in range(10))+'Z'; s+=p(st,d)+ell(X,Y,3.4,2.8,T['tun'])
    else:
        for n,y in enumerate(range(-30,H+80,25)):
            f=lambda x:y+15*math.sin(x/47+n*.55)+7*math.sin(x/19+n*1.3); q='M'+'L'.join(f'{x} {f(x):.1f}' for x in range(-5,W+9,7)); s+=p(q+f'L{W+9} {H+90}L-9 {H+90}Z',[m,l,m,d][n%4])+p(q,s=T['hi'],w=3.4,x='opacity=".55"')+g(p(q,s=d,w=2.4),0,3.4)
    j,dg=lin([(0,d,0),(1,d,.72)]); s+=dg+f'<rect width="{W}" height="{H}" fill="url(#{j})"/><rect y="430" width="{W}" height="270" fill="url(#{i})" opacity=".55"/>'
    return s
PT=[(196+46*math.sin((196+i*14-180)/105)+12*math.sin((196+i*14)/29),196+i*14,33+3*math.sin(i*1.3)) for i in range(42)]
def tunnel(k):
    T=TH[k]; U=unary_union([Point(x,y).buffer(r,quad_segs=12) for x,y,r in PT]).buffer(6).buffer(-6); d=path(U); c=uid('c'); i,df=dots(T['tl'],8,2.4)
    s=df+p(path(U.buffer(5)),T['hi'],INK,2.5)+p(d,T['tun'],INK,3)+f'<clipPath id="{c}"><path d="{d}"/></clipPath><g clip-path="url(#{c})">'+g(p(d,s=f'url(#{i})',w=42),-6,-7)+g(p(d,s=T['tl'],w=16),-4,-5)+g(p(d,s=INK,w=11,x='opacity=".55"'),3,5)
    return s+'</g>'
def food(n,st,x,y,k,r,T):
    s,D=comic(n,'sleep' if st=='dark' else st); a=math.radians(-r); o=5/k*.6; dx,dy=o*math.cos(a)-1.5*o*math.sin(a),o*math.sin(a)+1.5*o*math.cos(a)
    out=g(''.join(p(q,T['sh'],T['sh'],5) for q in D),dx,dy)
    if st=='dark':
        out+=''.join(p(q,T['sr'],T['sr'],9) for q in D)+''.join(p(q,T['sil'],T['sil'],2) for q in D)+f'<text x="0" y="{A.QY.get(n,17)}" text-anchor="middle" font-family="Noto Sans SC, sans-serif" font-weight="900" font-size="{60 if n=="knuckle" else 46}" fill="{T["acc"][1]}">?</text>'
    else: out+=s
    return g(out,x,y,k,r)
def zz(x,y,k): return g(p('M0 0 L12 0 L0 14 L12 14 M19 -19 L27 -19 L19 -9 L27 -9',s=INK,w=8)+p('M0 0 L12 0 L0 14 L12 14 M19 -19 L27 -19 L19 -9 L27 -9',s='#fff',w=3.6),x,y,k)
def scene(k):
    T=TH[k]; s=ground(k)+tunnel(k)
    for n,st,x,y,z,r in(('pretzel','sleep',70,120,.46,-8),('pea','sleep',330,205,.36,0),('cake','dark',338,330,.44,6),('bacon','sleep',72,300,.42,14),('schnitzel','dark',66,455,.5,-6),('knuckle','sleep',318,585,.56,8)): s+=food(n,st,x,y,z,r,T)
    for x,y,r in((290,62,8),(330,452,-10)): q,D=A.ice(); s+=g(g(p(D[0],T['sh'],T['sh'],5),7,11)+q,x,y,.54,r)
    s+=zz(104,62,.72)+zz(352,170,.62)+zz(108,260,.66)+zz(372,528,.8)
    x0,y0,_=PT[0]; R=random.Random(2)
    st='M'+'L'.join(f'{x0+(q:=(R.uniform(66,84) if j%2 else 47))*math.cos(j*math.pi/12):.1f} {y0-14+q*math.sin(j*math.pi/12):.1f}' for j in range(24))+'Z'
    s+=g(p(st,INK,INK,5),2,3)+p(st,T['acc'][1],INK,3.4)+g(p(st,'#fff6d6'),x0*.28,(y0-14)*.28,.72)
    ch=[(x0,y0+10)]+[PT[i][:2] for i in(7,12,18,25)]; d='M'+'L'.join(f'{a:.0f} {b:.0f}' for a,b in ch); s+=p(d,s=INK,w=6)+p(d,s='#fff3d0',w=2.4)
    for (n,z,r),(a,b) in zip((('sausage',.44,-8),('pea',.36,10),('schnitzel',.45,8),('cake',.42,-12)),ch[1:]): s+=food(n,'shock',a,b,z,r,T)
    q,D=A.drill(); s+=g(q.replace('#4a2219',INK),x0,y0,.72,8)
    return f'<svg width="800" height="1400" viewBox="0 0 400 700" role="img" aria-label="{T["name"]}：钻头带着一串食材在{T["food"]}地层里往上钻" style="display:block">{s}</svg>'
import boards as BD
page=BD.page
def pic(n,st,w,h,k,dy=0): return f'<svg width="{w}" height="{h}" viewBox="{-w/2} {-h/2} {w} {h}" role="img" aria-label="{NAMES[n]}" style="display:block">{g(comic(n,st)[0],0,dy,k)}</svg>'
def foods():
    lab=lambda t,f=30:f'<div style="font-size: {f}px; font-weight: 700; line-height: 1.2">{t}</div>'
    c=lambda n,w,h,k,dy,f=30:f'<div style="display: flex; flex-direction: column; align-items: center; gap: 6px">{pic(n,"sleep",w,h,k,dy)}{lab(NAMES[n],f)}</div>'
    r=lambda x:f'<div style="display: flex; justify-content: space-around; align-items: flex-end">{x}</div>'
    l=r(c('pea',240,230,1.2,14)+c('bacon',340,230,1.25,6)+c('sausage',350,230,1.2,8))+r(c('pretzel',350,280,1.15,-2)+c('schnitzel',350,270,1.3,8)+c('cake',300,300,1.2,34))
    f=''.join(f'<div style="display: flex; flex-direction: column; align-items: center; gap: 2px">{pic(n,st,310,240,k,dy)}{lab(t,26)}</div>' for n,st,t,k,dy in(('sausage','sleep','睡觉',1.05,8),('sausage','shock','被钩住',1.05,8),('sausage','meh','进了袋子',1.05,8),('schnitzel','shock','被钩住',1.1,8)))
    return page('美漫食材',1680,1120,f'<div style="display: flex; flex-direction: column; justify-content: space-between; height: 100%; box-sizing: border-box; padding: 40px 50px"><div style="display: flex; align-items: center; justify-content: space-between"><div style="display: flex; flex-direction: column; gap: 30px; width: 1070px">{l}</div>{c("knuckle",480,600,1.75,60,42)}</div><div style="display: flex; justify-content: space-around">{f}</div></div>','#8fb8ff',INK)
def pal():
    o=''
    for T in TH.values():
        m,l,d=T['main']; cells=((3.4,m,T['food'],'#fff'),(2.6,l,'','#fff'),(2,d,'','#fff'),(1.2,T['acc'][0],'',INK),(.8,T['acc'][1],'',INK))
        o+=f'<div style="display: flex; flex-direction: column; gap: 14px"><div style="font-size: 36px; font-weight: 700; line-height: 1.2">{T["name"]}</div><div style="display: flex; height: 170px">'+''.join(f'<div style="flex: {q} 1 0; min-width: 0; background: {c}"></div>' for q,c,_,_ in cells)+f'</div><div style="display: flex; font-size: 24px; line-height: 1.3"><div style="flex: 8 1 0; min-width: 0">八成：{T["food"]}</div><div style="flex: 2 1 0; min-width: 0">两成：食材</div></div></div>'
    return page('二八配色',880,1120,f'<div style="display: flex; flex-direction: column; justify-content: space-between; height: 100%; box-sizing: border-box; padding: 56px 50px">{o}</div>','#f6f2ee',INK)
if __name__=='__main__':
    B={}
    for i,k in enumerate('ABC'):
        open(f'project/Comic{k}.dc.html','w').write(page(TH[k]['name'],800,1400,scene(k),TH[k]['main'][0])); B[f'Comic{k}.dc.html']=dict(x=i*880,y=0,w=800,h=1400,title=f'{TH[k]["name"]}：{TH[k]["food"]}',page='v4')
    open('project/ComicFoods.dc.html','w').write(foods()); open('project/ComicPalette.dc.html','w').write(pal())
    B['ComicFoods.dc.html']=dict(x=0,y=1520,w=1680,h=1120,title='美漫食材',page='v4'); B['ComicPalette.dc.html']=dict(x=1760,y=1520,w=880,h=1120,title='二八配色',page='v4')
    json.dump(B,open('boards.json','w'),ensure_ascii=False)
