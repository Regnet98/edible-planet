import json,sys
import taste as T
from taste import *
T.U.update(json.load(open('urls8.json'))); U=T.U
k=INK
def eyes(x,y,rx,ry,lid=0,px=.1,py=-.25,lc='#c2411f',pr=.46): return eye(-x,y,rx,ry,k,lid,px,py,pr,0,lc)+eye(x,y,rx,ry,k,lid,-px,py,pr,0,lc)
def f1(): return eyes(17,10,14,16)+p('M-17 38 Q0 54 19 36',s=k,w=4.6)+p('M4 46 C4 60 20 58 17 40Z','#ff8f86',k,3)
def f2(): return eyes(16,2,8.5,10,.18,.05,-.15,'#d98a5e',.52)+p('M-27 -13 L-8 -9M27 -13 L8 -9',s='#3f1c0c',w=6)
def f3(): return eyes(17,-40,14,16,0,.05,-.35)+p('M-20 -10 C-8 -4 8 -4 21 -11 C18 10 -14 12 -20 -10Z','#5a1410',k,4)+p('M-16 -8 C-6 -4 6 -4 17 -8 L15 -2 C6 1 -6 1 -14 -2Z','#fffaf0')
def f4(): return eyes(15,40,12,12,.42,.15,.05,'#8a4a1e')+p('M-31 24 L-6 32M31 24 L6 32',s='#33100c',w=6.5)+p('M-11 66 Q0 59 12 66',s=k,w=4.6)
def f5():
    ring=lambda x:f'<circle cx="{x}" cy="-2" r="17" fill="#fff8e6" stroke="{k}" stroke-width="8"/><circle cx="{x}" cy="-2" r="17" fill="none" stroke="#e8ab3c" stroke-width="4.4"/>'
    pu=lambda x:ell(x,-5,7.6,8.6,k)+ell(x-2.4,-8.6,2.6,2.6,'#fff')+ell(x+2.4,-2,1.2,1.2,'#fff')
    return p('M-34 -4 L-40 -8M34 -4 L40 -8',s='#e8ab3c',w=4)+ring(-18.5)+ring(18.5)+pu(-17)+pu(17)+p('M-5 41 L-5 49 L0 49 L0 41M0 41 L0 49 L5 49 L5 41','#fffaf0',k,2.2)
FACE=[f1,f2,f3,f4,f5]; NM=[('小汤锅','什么都想装进来'),('小厨师','厨师帽就是钻头'),('大勺子','一勺一勺挖过去'),('胡椒磨','磨着磨着就下去了'),('鼹鼠','天生会挖，看不清')]
def hero(i,x,y,z,r=0):
    im=lambda f='':f'<image href="{U["h%d"%(i+1)]}" x="-84" y="-128" width="168" height="228" {f}/>'
    return g(g(im('filter="url(#sh)"'),6,12,1,0,'opacity=".6"')+im('filter="url(#halo)"')+im()+FACE[i](),x,y,z,r)
def big():
    s=''
    for i,(a,b) in enumerate(NM):
        x=200+i*400; s+=hero(i,x,330,2.05); w=300
        s+=f'<rect x="{x-w/2}" y="600" width="{w}" height="116" rx="22" fill="#4a1c12"/><text x="{x}" y="648" text-anchor="middle" font-family="Noto Sans SC, sans-serif" font-weight="700" font-size="38" fill="#fff3dc">{i+1} {a}</text><text x="{x}" y="692" text-anchor="middle" font-family="Noto Sans SC, sans-serif" font-weight="500" font-size="25" fill="#f5d9b0">{b}</text>'
    return board(2000,780,U['mash_hero'],s,'0 0 2000 780','五个主角候选：小汤锅、小厨师、大勺子、胡椒磨、鼹鼠')
def scene(i):
    PT=[(196+46*math.sin((196+i_*14-180)/105)+12*math.sin((196+i_*14)/29),196+i_*14) for i_ in range(42)]; x0,y0=PT[0]; s=''
    for n,st,x,y,q,r in(('sausage','sleep',84,84,.52,6),('sausage','dark',326,322,.5,-10),('sausage','sleep',64,430,.42,-14),('sausage','sleep',334,206,.40,10),('knuckle','sleep',312,560,.62,4)): s+=food(n,st,x,y,q,r)
    s+=ice(306,66,.48,8)+ice(62,300,.48,-10)+zz(142,46,.72)+zz(376,488,.85)
    ch=[(x0,y0+40)]+[PT[j] for j in(11,20,29)]; d='M'+'L'.join(f'{a:.0f} {b:.0f}' for a,b in ch); s+=g(p(d,s='#5a2814',w=5,x='filter="url(#b2)" opacity=".5"'),2,4)+p(d,s='#5a2814',w=4.4)+p(d,s='#e0b070',w=2.2)
    for (q,r),(a,b) in zip(((.48,-6),(.5,8),(.46,-12)),ch[1:]): s+=food('sausage','shock',a-6,b,q,r)
    return s+hero(i,x0,y0,.72,6)
def games(): return '<div style="display: flex; gap: 40px; padding: 40px">'+''.join(board(416,728,U['mash'],scene(i),'0 0 400 700',f'{NM[i][0]}在游戏里的样子') for i in range(5))+'</div>'
def pair(): return board(1600,1000,U['mash_big'],food('knuckle','idle',1125,520,2.25)+food('sausage','idle',420,560,2.5,-3),'0 0 1600 1000','换回之前那版的香肠和猪肘')
if __name__=='__main__':
    B={}
    for n,f,w,h,x,y,t in(('HeroPick',big,2000,780,0,0,'五个主角'),('HeroGame',games,2320,808,0,900,'放进游戏里的大小'),('FoodBack',pair,1600,1000,2080,-220,'香肠和猪肘：已换回之前那版')):
        open(f'project/{n}.dc.html','w').write(BD.page(t,w,h,f(),'#f3dcb4')); B[n+'.dc.html']=dict(x=x,y=y,w=w,h=h,title=t,page='v8')
    B['HeroPick.dc.html'].update(x=0,y=0); B['HeroGame.dc.html'].update(x=0,y=900); B['FoodBack.dc.html'].update(x=0,y=1828)
    json.dump(B,open('boards.json','w'),ensure_ascii=False)
