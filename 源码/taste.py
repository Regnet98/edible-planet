import json,math,random,sys
import cast as K, art2 as A
import importlib.util as iu
sp=iu.spec_from_file_location('soft','art2.py'); V2=iu.module_from_spec(sp); sp.loader.exec_module(V2)
from art2 import p,g,ell,uid
V2._u[0]=50000
U=json.load(open('urls6.json'))
INK='#33100c'
def eye(*a,**k): # 第五版的眼睛，加一点柔和的明暗
    x,y,rx,ry=a[:4]; rot=a[9] if len(a)>9 else 0; i=uid('e')
    s=K.eye(*a,**k); return f'<radialGradient id="{i}" cx=".42" cy=".62" r=".75"><stop offset=".5" stop-color="#5a2412" stop-opacity="0"/><stop offset="1" stop-color="#5a2412" stop-opacity=".45"/></radialGradient>'+ell(x+1,y+3,rx+5,ry+5,'#3a0f08',rot,'filter="url(#b2)" opacity=".45"')+s+ell(x,y,rx,ry,f'url(#{i})',rot)
def fs(st): # 香肠：得意，懒得动
    k=INK; l='#c2511f'
    if st=='idle': return eye(50,-36,14,15,k,.5,.35,.35,.5,-4,l)+eye(82,-34,12.5,14,k,.42,.3,.35,.5,6,l)+p('M52 -8 Q72 0 90 -13 Q94 -17 91 -21',s=k,w=4.6)
    if st=='sleep': return K.shut(50,-34,14,k)+K.shut(82,-32,12,k)+p('M60 -9 Q68 -5 75 -10',s=k,w=4.6)+p('M72 -7 C80 -4 80 10 74 10 C68 10 69 0 72 -7Z','#fff3d8',k,2)
    if st=='shock': return eye(47,-42,17,20,k,0,.1,.1,.24,-6)+eye(84,-40,14,17,k,0,-.1,.1,.24,8)+K.yell(67,-6,13,12,k,-4)
def fk(st): # 猪肘：不好惹
    k=INK; ey=36; T='#fff0d2'; l='#6e2010'; tusk=lambda a,b,h:p(f'M{-a-6} {b} L{-a+1} {b-h} L{-a+15} {b-3}Z',T,k,3.6)+p(f'M{a+8} {b} L{a+1} {b-h} L{a-13} {b-3}Z',T,k,3.6)
    if st=='idle': return eye(-42,ey,15,13,k,.32,.2,.1,.44,14,l)+eye(42,ey,15,13,k,.32,-.2,.1,.44,-14,l)+p('M-75 73 L-66 80 C-30 68 34 68 68 80 L77 73',s=k,w=5.6)+tusk(40,75,25)
    if st=='sleep': return K.shut(-42,ey+2,14,k,8)+K.shut(42,ey+2,14,k,-8)+p('M-50 82 C-24 74 26 74 52 82',s=k,w=5.6)+tusk(33,79,19)
    c=uid('c'); m='M-74 76 C-40 62 40 62 76 76 C70 106 40 110 0 110 C-40 110 -70 106 -74 76Z'
    return eye(-42,ey-2,19,19,k,0,.1,0,.24)+eye(42,ey-2,19,19,k,0,-.1,0,.24)+p(m,'#4a0c0c',k,5)+f'<clipPath id="{c}"><path d="{m}"/></clipPath><g clip-path="url(#{c})">'+ell(0,116,46,24,'#e8604c')+'</g>'+p('M-52 102 L-44 78 L-30 106Z',T,k,3.4)+p('M54 102 L46 78 L32 106Z',T,k,3.4)
BOX=dict(sausage=(-150,-96,282,168),knuckle=(-158,-204,316,340)); F=dict(sausage=fs,knuckle=fk)
def food(n,st,x,y,k,r=0,sh=.5):
    a,b,w,h=BOX[n]; im=lambda u,e='':f'<image href="{u}" x="{a}" y="{b}" width="{w}" height="{h}" {e}/>'
    q=math.radians(-r); d=9/k*.55; dx,dy=.6*d*math.cos(q)-1.5*d*math.sin(q),.6*d*math.sin(q)+1.5*d*math.cos(q)
    s=g(im(U[n],'filter="url(#sh)"'),dx,dy,1,0,f'opacity="{sh}"')+(g(im(U[n],'filter="url(#sh)"'),0,0,1,0,'opacity=".8"') if st=='dark' else '')
    s+=im(U[n+'_sil'])+f'<text x="{58 if n=="sausage" else 0}" y="{-14 if n=="sausage" else 66}" text-anchor="middle" font-family="Noto Sans SC, sans-serif" font-weight="700" font-size="50" fill="#ffe9d0">?</text>' if st=='dark' else im(U[n])+F[n](st)
    return g(s,x,y,k,r)
DEF=f'<defs>{A.DEFS}<filter id="sh" x="-20%" y="-20%" width="150%" height="150%"><feColorMatrix values="0 0 0 0 .35 0 0 0 0 .16 0 0 0 0 .08 0 0 0 1 0"/><feGaussianBlur stdDeviation="6"/></filter><filter id="halo" x="-20%" y="-20%" width="140%" height="140%"><feMorphology operator="dilate" radius="4"/><feColorMatrix values="0 0 0 0 1 0 0 0 0 .97 0 0 0 0 .9 0 0 0 1 0"/><feGaussianBlur stdDeviation=".8"/></filter></defs>'
def steam(x,y,k,sd,o=.8): # 热气：下面细、中间鼓、上面散开
    R=random.Random(sd); f=uid('s'); s=''
    for q,w,H in((-46,13,150),(6,18,205),(54,12,135)):
        L=[];Rr=[]; ph=R.uniform(0,6)
        for i in range(33):
            u=i/32; cx=q+(9+15*u)*math.sin(ph+u*6.2); hw=w*(.18+math.sin(math.pi*min(1,u*1.05))**.8)*(.55+.6*u); L.append((cx-hw,-u*H)); Rr.append((cx+hw,-u*H))
        s+=p('M'+'L'.join(f'{a:.1f} {b:.1f}' for a,b in L+Rr[::-1])+'Z',f'url(#{f}g)')
    return g(f'<linearGradient id="{f}g" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="-205"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".25" stop-color="#fff" stop-opacity=".95"/><stop offset=".6" stop-color="#fff" stop-opacity=".6"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient><filter id="{f}" filterUnits="userSpaceOnUse" x="-140" y="-270" width="280" height="330"><feGaussianBlur stdDeviation="5"/></filter><filter id="{f}d" filterUnits="userSpaceOnUse" x="-140" y="-270" width="280" height="330"><feColorMatrix values="0 0 0 0 .62 0 0 0 0 .38 0 0 0 0 .22 0 0 0 .5 0"/><feGaussianBlur stdDeviation="9"/></filter><g filter="url(#{f}d)" transform="translate(6 5)">{s}</g><g filter="url(#{f})" opacity="{o}">{s}</g>',x,y,k)
def hero_drill(x,y,k,r): # 主角：小汤锅钻机，窗口里一双馋眼
    e=''.join(ell(a,17,6.2,7.4,'#fff6e0')+ell(a+1.4,14.6,3.2,4,INK)+ell(a+.4,13,1.1,1.1,'#fff') for a in(-8,8))
    im=lambda f='':f'<image href="{U["drill"]}" x="-62" y="-112" width="124" height="188" {f}/>'
    return g(g(im('filter="url(#sh)"'),6,12,1,0,'opacity=".6"')+im('filter="url(#halo)"')+im()+e+p('M-14 6 Q-6 -1 2 3',s='#ffffff',w=3,x='opacity=".55"'),x,y,k,r)
def ice(x,y,k,r): im=lambda f='':f'<image href="{U["ice"]}" x="-66" y="-66" width="132" height="132" {f}/>'; return g(g(im('filter="url(#sh)"'),7,13,1,0,'opacity=".5"')+im(),x,y,k,r)
def zz(x,y,k): return g(p('M0 0 L12 0 L0 14 L12 14 M19 -19 L27 -19 L19 -9 L27 -9',s='#fff6e2',w=8)+p('M0 0 L12 0 L0 14 L12 14 M19 -19 L27 -19 L19 -9 L27 -9',s='#7a3a20',w=3.6),x,y,k)
def board(w,h,bg,s,vb,lab): return f'<div style="position: relative; width: {w}px; height: {h}px"><img src="{bg}" alt="黄油土豆泥" style="position: absolute; left: 0; top: 0; width: {w}px; height: {h}px; object-fit: cover"><svg width="{w}" height="{h}" viewBox="{vb}" role="img" aria-label="{lab}" style="position: absolute; left: 0; top: 0">{DEF}{s}</svg></div>'
import boards as BD
def hero(): return board(1600,1000,U['mash_big'],food('knuckle','idle',1125,540,2.2)+steam(1000,400,1.5,1)+steam(1290,380,1.2,3)+food('sausage','idle',420,580,2.5,-3)+steam(400,540,1.25,2),'0 0 1600 1000','得意的香肠和不好惹的猪肘，摆在黄油土豆泥上')
def moods():
    s=''
    for i,(st,t) in enumerate((('dark','没见过'),('sleep','睡觉'),('idle','平时'),('shock','被钩住'))):
        x=200+i*400; s+=food('sausage',st,x,190,1.12,-3)+food('knuckle',st,x,560,1.02)
        if st=='sleep': s+=zz(x+118,96,1.5)+zz(x+128,420,1.7)
        w=36*len(t)+44; s+=f'<rect x="{x-w/2}" y="744" width="{w}" height="58" rx="29" fill="#4a1c12"/><text x="{x}" y="784" text-anchor="middle" font-family="Noto Sans SC, sans-serif" font-weight="700" font-size="32" fill="#fff3dc">{t}</text>'
    return board(1600,840,U['mash_big2'],s,'0 0 1600 840','香肠和猪肘的四种状态')
def game():
    PT=[(196+46*math.sin((196+i*14-180)/105)+12*math.sin((196+i*14)/29),196+i*14) for i in range(42)]; x0,y0=PT[0]; s=''
    for n,st,x,y,k,r in(('sausage','sleep',84,96,.52,6),('sausage','dark',326,322,.5,-10),('sausage','sleep',64,430,.42,-14),('sausage','sleep',330,196,.44,10)): s+=food(n,st,x,y,k,r)
    s+=food('knuckle','sleep',312,560,.62,4)
    for x,y,r in((292,60,8),(66,300,-10)): s+=ice(x,y,.48,r)
    s+=zz(142,58,.72)+zz(376,158,.66)+zz(108,392,.62)+zz(376,488,.85)
    ch=[(x0,y0+10)]+[PT[i] for i in(9,19,29)]; d='M'+'L'.join(f'{a:.0f} {b:.0f}' for a,b in ch); s+=g(p(d,s='#5a2814',w=5,x='filter="url(#b2)" opacity=".5"'),2,4)+p(d,s='#5a2814',w=4.4)+p(d,s='#e0b070',w=2.2)
    for (k,r),(a,b) in zip(((.48,-6),(.5,8),(.46,-12)),ch[1:]): s+=food('sausage','shock',a-6,b,k,r)
    s+=hero_drill(x0,y0,.72,6)+steam(326,505,.42,4,.7)
    return board(800,1400,U['mash'],s,'0 0 400 700','游戏画面：钻头带着三根吓醒的香肠，猪肘还在睡')
if __name__=='__main__':
    B={}
    for n,f,w,h,x,y,t in(('TasteHero',hero,1600,1000,0,0,'看着饿不饿'),('TasteMoods',moods,1600,840,0,1120,'四种状态'),('TasteGame',game,800,1400,1680,0,'游戏里的样子')):
        open(f'project/{n}.dc.html','w').write(BD.page(t,w,h,f(),'#f3dcb4')); B[n+'.dc.html']=dict(x=x,y=y,w=w,h=h,title=t,page='v6')
    json.dump(B,open('boards.json','w'),ensure_ascii=False)
