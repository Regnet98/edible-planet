from art2 import *
import json
TH={
 'A':dict(name='主菜',food='黄油土豆泥',img='mash',sh='#7a4a34',tsh='#5a2c1c',hi='#fffaf0',lo='#d9a878',bg=[(0,'#fdf1d8'),(.5,'#f3dcb4')],
   sil=('#7a4a5c','#4c2a40','#2e172a'),silb='#e8b7a0',q='#fff1dc',z='#7a3f24',sw=[('奶油白','#f8e8c8'),('融化黄油','#f0ae3a'),('肉汁棕','#a5521f'),('葱花绿','#6fa548'),('梅子影','#4c2a40')]),
 'B':dict(name='配菜',food='红酒紫甘蓝',img='cabbage',sh='#3f0a22',tsh='#2c0616',hi='#f7c4d2',lo='#8a2450',bg=[(0,'#d56a92'),(.5,'#a33160')],
   sil=('#5a1838','#360a22','#1f0413'),silb='#f2a3bd',q='#ffe3ea',z='#ffe6ee',sw=[('甘蓝玫红','#a8306a'),('粉边','#e58fae'),('红酒汁','#7d1230'),('苹果绿','#94bd57'),('奶油白','#fbeddd')]),
 'C':dict(name='甜点',food='黑森林蛋糕',img='cake',sh='#1c0806',tsh='#160504',hi='#fff3e4',lo='#8a5138',bg=[(0,'#b67b52'),(.5,'#74402c')],
   sil=('#3c1a24','#220b14','#12050a'),silb='#e9b49a',q='#ffe9d6',z='#ffe9d6',sw=[('可可棕','#74402c'),('鲜奶油','#fbeddd'),('樱桃红','#b01c38'),('深巧克力','#2c100e'),('焦糖','#cf8a4a')]),
}
W,H=400,700
def ground(k):
    T=TH[k]; R=random.Random(11); i,df=lin(T['bg'],0,0,.25,1); s=df+f'<rect width="{W}" height="{H}" fill="url(#{i})"/>'
    if k=='A':
        for y in range(-30,H+90,54):
            for x in range(-40,W+110,104):
                a=x+R.randint(-24,24)+(52 if (y//54)%2 else 0); b=y+R.randint(-14,14); q=R.uniform(.8,1.3); f=max(.3,1-max(0,b)/950)
                d=f'M{a-62*q:.0f} {b+26} C{a-66*q:.0f} {b-6} {a-34*q:.0f} {b-30} {a-6*q:.0f} {b-24} C{a+18*q:.0f} {b-34} {a+58*q:.0f} {b-14} {a+62*q:.0f} {b+26}Z'
                j,df=lin([(0,T['hi'],round(f,2)),(.55,T['hi'],round(.18*f,2)),(1,T['hi'],0)]); m=R.randint(-14,14)
                s+=g(p(d,T['lo'],x=bl(7,.36)),0,-7)+df+p(d,f'url(#{j})',x='filter="url(#b1)"')+p(f'M{a-26*q+m:.0f} {b+2} Q{a+m:.0f} {b-12} {a+24*q+m:.0f} {b+4}',s=T['lo'],w=5,x=bl(2,.28))
        for x,y,q in((214,92,1),(62,560,1.1),(352,150,.6)):
            d=f'M{x-34*q} {y} C{x-32*q} {y-16*q} {x-8*q} {y-15*q} {x+6*q} {y-12*q} C{x+26*q} {y-16*q} {x+40*q} {y-4*q} {x+34*q} {y+6*q} C{x+22*q} {y+17*q} {x+6*q} {y+9*q} {x-8*q} {y+14*q} C{x-24*q} {y+16*q} {x-36*q} {y+10*q} {x-34*q} {y}Z'
            s+=vol(d,'#ffe7a0','#f3bd48','#cf8a34','#fff0c0',w=0,sh=8,hl=5)+soft(x-10*q,y-5*q,10*q,2.6*q,-6,.9,'#fffdf0',1)
        for _ in range(30):
            x,y=R.randint(4,W-4),R.randint(4,H-4); s+=g(f'<rect x="-4" y="0" width="10" height="4" rx="2" fill="{T["lo"]}" opacity=".6"/><rect x="-5" y="-2" width="10" height="4" rx="2" fill="{R.choice(["#7fa35a","#5c8a58","#a4bf78"])}"/>',x,y,1,R.randint(0,180))
    if k=='B':
        for n in range(120):
            x,y=R.randint(-30,W+30),R.randint(-20,H+20); a=R.uniform(-.7,.7)+math.sin(y/90)*.5; l=R.randint(36,84); w=R.uniform(10,20); dx,dy=l*math.cos(a),l*math.sin(a); c=R.uniform(-22,22)
            d=f'M{x-dx:.0f} {y-dy:.0f} Q{x+c:.0f} {y+c:.0f} {x+dx:.0f} {y+dy:.0f}'; f=1-.55*max(0,y)/H
            s+=g(p(d,s=T['lo'],w=round(w,1),x=bl(2,.3)),2,6)+p(d,s=R.choice(['#8f4f84','#83477d','#774079','#9c5b8c']),w=round(w,1),x=f'opacity="{.8*f:.2f}"')+g(p(d,s='#eeb9cf',w=2.4,x=bl(1,round(.34*f,2))),-1,-w*.28)
    if k=='C':
        for y in range(-20,H+80,62):
            for x in range(-20,W+70,82):
                a,b=x+R.randint(-20,20),y+R.randint(-16,16); r=R.randint(46,66); ph=R.uniform(0,6); n=R.choice([8,9,10]); f=1-.55*max(0,b)/H
                d='M'+'L'.join(f'{a+r*(1+.10*math.sin(n*t+ph)+.05*math.sin(2.3*n*t))*math.cos(t):.1f} {b+r*.72*(1+.10*math.sin(n*t+ph)+.05*math.sin(2.3*n*t))*math.sin(t):.1f}' for t in[j*math.pi/40 for j in range(80)])+'Z'
                j,df=lin([(0,'#4f9180'),(.5,'#2a6565'),(1,'#173f4c')],.2,0,.6,1); an=R.uniform(.4,2.6)
                v=''.join(p(f'M{a} {b} Q{a+r*.4*math.cos(an+q):.0f} {b+r*.2*math.sin(an+q):.0f} {a+r*.8*math.cos(an+q*1.2):.0f} {b+r*.55*math.sin(an+q*1.2):.0f}',s='#9ed0b0',w=1.6,x='opacity=".2"') for q in(-1.1,-.5,0,.5,1.1))
                s+=g(p(d,T['lo'],x=bl(4,.5)),3,9)+f'<g opacity="{f:.2f}">'+df+p(d,f'url(#{j})','#7db49b',.8,'')+v+'</g>'
    s+=ell(70,40,260,190,'#fff1d6',0,bl(18,.28 if k=='A' else .16))
    return s
def tunnel(k):
    T=TH[k]; P=[(196+46*math.sin((196+i*14-180)/105)+12*math.sin((196+i*14)/29),196+i*14,32+5*math.sin(i*2.1)) for i in range(42)]
    U=unary_union([Point(x,y).buffer(r,quad_segs=12) for x,y,r in P]); d=path(U); rd=path(U.buffer(5)); c=uid('c'); i,df=lin([(0,T['tun'][0]),(1,T['tun'][2])],0,0,.5,1)
    s=g(p(rd,T['sh'],x=bl(4,.35)),3,6)+p(rd,T['rid'])+df+f'<clipPath id="{c}"><path d="{d}"/></clipPath>'+p(d,f'url(#{i})')+f'<g clip-path="url(#{c})">'
    for n,(x,y,r) in enumerate(P[::2]): s+=p(f'M{x-r*.7:.0f} {y+8:.0f} Q{x:.0f} {y+r*.75:.0f} {x+r*.75:.0f} {y+4:.0f}',s=T['tun'][0],w=4,x=bl(2,.6))
    s+=g(p(d,s=T['tsh'],w=20,x=bl(7,.6)),4,6)+g(p(d,s=T['rid'],w=5,x=bl(2,.45)),-2,-2)
    R=random.Random(4)
    for a,q in((3,1),(12,-1),(22,1),(33,-1)):
        G=[LineString([(x+q*(r+2),y) for x,y,r in P[a:a+6]]).buffer(8)]; tips=[]
        for m,l in((1,34),(3,62),(5,30)):
            x,y,r=P[a+m]; X=x+q*(r-5); G+=[Polygon([(X+q*9,y-12),(X-6,y+2),(X-3.6,y+l),(X+3.6,y+l),(X+6,y+2)]),Point(X,y+l).buffer(5.6)]; tips.append((X,y+l))
        v=path(unary_union(G).buffer(5).buffer(-9).buffer(4.6)); s+=g(p(v,T['tsh'],x=bl(4,.6)),3,5)+vol(v,'#b8693a','#803a22','#4a1c1c','#e0a07c',w=0,sh=7,hl=4,bo=.6)
        for X,Y in tips: s+=soft(round(X-1.6),round(Y-3),1.6,4,0,.9,'#ffe9d2',1)
    return s+'</g>',P
URL=json.load(open('urls.json'))
def scene(k):
    T=TH[k]; P=[(196+46*math.sin((196+i*14-180)/105)+12*math.sin((196+i*14)/29),196+i*14,33) for i in range(42)]; s=DEFS_()
    for n,st,x,y,z,r in(('pretzel','sleep',70,120,.46,-8),('pea','sleep',330,205,.36,0),('cake','dark',338,330,.44,6),('bacon','sleep',72,300,.42,14),('schnitzel','dark',66,455,.5,-6),('knuckle','dark',322,590,.56,8)): s+=food(n,st,x,y,z,r,T)
    for x,y,r in((290,62,8),(330,452,-10)):
        q,D=ice(); s+=g(shadow(D,T['sh'],1,6,14,.45)+q,x,y,.54,r)
    s+=zz(102,64,.72,T['z'])+zz(352,172,.62,T['z'])+zz(106,262,.66,T['z'])
    x0,y0,_=P[0]; ch=[(x0,y0+10)]+[P[i][:2] for i in(7,12,18,25)]; d='M'+'L'.join(f'{a:.0f} {b:.0f}' for a,b in ch)
    s+=g(p(d,s=T['tsh'],w=5,x=bl(2,.5)),2,4)+p(d,s='#4a2219',w=4.4)+p(d,s='#d9a86a',w=2.2)
    for (n,z,r),(a,b) in zip((('sausage',.42,-8),('pea',.36,10),('schnitzel',.44,8),('cake',.4,-12)),ch[1:]): s+=food(n,'shock',a,b,z,r,T)
    q,D=drill(); s+=g(shadow(D,T['sh'],1,5,12,.5)+''.join(p(o,'#fffaf0','#fffaf0',11) for o in D)+q,x0,y0,.72,8)
    for a,b,q in((-42,-40,6),(-54,-20,4),(40,-52,5),(56,-28,7),(31,-76,4)): s+=vol(CIR(q,x0+a,y0+b),T['hi'],T['bg'][0][1],T['lo'],w=0,sh=4,hl=2)
    return f'<div style="position: relative; width: 800px; height: 1400px"><img src="{URL[T["img"]]}" alt="{T["food"]}地层" style="position: absolute; left: 0; top: 0; width: 800px; height: 1400px"><svg width="800" height="1400" viewBox="0 0 400 700" role="img" aria-label="{T["food"]}：钻头带着一串食材在{T["food"]}地层里往上钻" style="position: absolute; left: 0; top: 0">{s}</svg></div>'
def DEFS_(): return f'<defs>{DEFS}</defs>'
def page(title,w,h,body,bg,fg='#3a1e1a'):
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
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@500;700&display=swap">
<style>
body{{margin:0}}
a{{color:#8f2338}}a:hover{{color:#4a2219}}
</style>
</helmet>
<div style="width: {w}px; height: {h}px; box-sizing: border-box; overflow: hidden; background: {bg}; color: {fg}; font-family: 'Noto Sans SC', 'PingFang SC', sans-serif; font-weight: 500">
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
def pic(n,st,w,h,k,dy=0,T=None): return f'<svg width="{w}" height="{h}" viewBox="{-w/2} {-h/2} {w} {h}" role="img" aria-label="{NAMES[n]}" style="display:block">{DEFS_()}{food(n,st,0,dy,k,0,T)}</svg>'
def foods():
    c=lambda n,w,h,k,dy,f=30:f'<div style="display: flex; flex-direction: column; align-items: center; gap: 6px">{pic(n,"sleep",w,h,k,dy)}<div style="font-size: {f}px; line-height: 1.2">{NAMES[n]}</div></div>'
    r=lambda x:f'<div style="display: flex; justify-content: space-around; align-items: flex-end">{x}</div>'
    l=r(c('pea',240,230,1.2,14)+c('bacon',340,230,1.25,6)+c('sausage',350,230,1.2,8))+r(c('pretzel',350,280,1.15,-2)+c('schnitzel',350,270,1.3,8)+c('cake',300,290,1.2,32))
    faces=''.join(f'<div style="display: flex; flex-direction: column; align-items: center; gap: 2px">{pic("sausage",st,310,190,1,8)}<div style="font-size: 26px; line-height: 1.2">{t}</div></div>' for st,t in(('dark','没见过'),('sleep','睡觉'),('shock','被钩住'),('meh','进了袋子')))
    return page('第二版食材',1680,1080,f'<div style="display: flex; flex-direction: column; justify-content: space-between; height: 100%; box-sizing: border-box; padding: 40px 50px"><div style="display: flex; align-items: center; justify-content: space-between"><div style="display: flex; flex-direction: column; gap: 30px; width: 1070px">{l}</div>{c("knuckle",480,600,1.75,60,42)}</div><div style="display: flex; justify-content: space-around">{faces}</div></div>','#e6e4ee')
def pal():
    o=''
    for k,T in TH.items():
        w=(4.2,2.2,1.6,1,1); lum=lambda c:sum(int(c[i:i+2],16)*m for i,m in((1,.3),(3,.59),(5,.11)))
        o+=f'<div style="display: flex; flex-direction: column; gap: 14px"><div style="font-size: 34px; font-weight: 700; line-height: 1.2">{T["name"]}：{T["food"]}</div><div style="display: flex; height: 190px; border-radius: 10px; overflow: hidden">'+''.join(f'<div style="flex: {q} 1 0; min-width: 0; background: {c}; color: {"#2a1712" if lum(c)>125 else "#ffffff"}; display: flex; flex-direction: column; justify-content: flex-end; padding: 14px; font-size: 20px; line-height: 1.3">{n}</div>' for q,(n,c) in zip(w,T['sw']))+'</div></div>'
    return page('配色',2560,460,f'<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 80px; align-items: center; height: 100%; box-sizing: border-box; padding: 40px 50px">{o}</div>','#f7f1ea')
if __name__=='__main__':
    B={}
    for i,k in enumerate('ABC'):
        open(f'project/Dish{k}.dc.html','w').write(page(TH[k]['name'],800,1400,scene(k),TH[k]['bg'][1][1])); B[f'Dish{k}.dc.html']=dict(x=i*880,y=0,w=800,h=1400,title=f'{i+1} {TH[k]["name"]}：{TH[k]["food"]}',page='v3')
    open('project/Palette3.dc.html','w').write(pal())
    B['Palette3.dc.html']=dict(x=0,y=1520,w=2560,h=460,title='配色',page='v3')
    json.dump(B,open('boards.json','w'),ensure_ascii=False)
