import json,sys
from faces import *
import faces as F
def tag(x,y,a,b=''):
    w=max(34*len(a),23*len(b))+44; s=f'<rect x="{x-w/2}" y="{y}" width="{w}" height="{84 if b else 52}" rx="20" fill="#4a1c12"/><text x="{x}" y="{y+37}" text-anchor="middle" font-family="Noto Sans SC, sans-serif" font-weight="700" font-size="31" fill="#fff3dc">{a}</text>'
    return s+(f'<text x="{x}" y="{y+69}" text-anchor="middle" font-family="Noto Sans SC, sans-serif" font-weight="500" font-size="22" fill="#f5d9b0">{b}</text>' if b else '')
def bolt(x,y): d=f'M{x} {y-62} L{x-20} {y-14} L{x+10} {y-10} L{x-14} {y+46}'; return p(d,s='#6a2412',w=17)+p(d,s='#ffd24a',w=8)
def all_():
    s=fig('nur','glare',640,250,1.9)+fig('thu','glare',1080,240,1.55,0,-1)+bolt(858,240)+tag(620,372,'纽伦堡香肠','小，但不服')+tag(1100,372,'图林根香肠','大，更不服')
    s+=cook_(1700,250,1.5)+tag(1700,412,'小厨师','厨师帽就是钻头')
    s+=fig('pea','idle',230,250,1.3)+tag(230,372,'豌豆','什么都盯着看')
    for n,x,y,k,a,b in(('bacon',240,690,1.25,'培根','没骨头，随便吧'),('pretzel',640,700,1.12,'扭结面包','抱着胳膊生气'),('schnitzel',1040,680,1.3,'肉排','拿柠檬当眼罩'),('cake',1400,740,1.08,'黑森林蛋糕','看不起你'),('knuckle',1770,700,.98,'巨型猪肘','镇星之宝')): s+=fig(n,'idle',x,y,k)+tag(x,850,a,b)
    return board(2000,1000,U['mash_big2'],s,'0 0 2000 1000','德国星全员：八种食材和小厨师')
def obs():
    s=''
    for n,x,z,a,b in(('o_stein',340,2.1,'陶瓷啤酒杯','推荐，游戏里已经换上'),('o_spud',1000,2.2,'没煮熟的硬土豆','最合理，但容易看漏'),('o_pot',1660,2.1,'铸铁锅','最硬，但看着像工具')): s+=ob(n,x,200,z)+tag(x,370,a,b)
    return board(2000,500,U['mash_big2'],s,'0 0 2000 500','三种障碍物')
def states():
    s=''; H=['没见过','睡觉','平时','被钩住','挨着对手']
    for j,(n,k) in enumerate((('nur',1.25),('thu',.88),('pea',.86),('bacon',.72),('pretzel',.64),('schnitzel',.8),('cake',.68))):
        y=150+j*210+(24 if n=='cake' else 0)
        for i,st in enumerate(('dark','sleep','idle','shock','glare')):
            if st=='glare' and n not in('nur','thu'): continue
            s+=fig(n,st,200+i*330,y,k)
    s+=''.join(tag(200+i*330,20,t) for i,t in enumerate(H))
    return board(1720,1620,U['mash_big2'],s,'0 0 1720 1620','每种食材的表情')
if __name__=='__main__':
    B={}
    for n,f,w,h,y,t in(('Germany',all_,2000,1000,0,'德国星全员'),('Obstacles',obs,2000,500,1120,'障碍物：三个备选'),('Moods9',states,1720,1620,1740,'每种食材的表情')):
        open(f'project/{n}.dc.html','w').write(BD.page(t,w,h,f(),'#f3dcb4')); B[n+'.dc.html']=dict(x=0,y=y,w=w,h=h,title=t,page='v9')
    json.dump(B,open('boards.json','w'),ensure_ascii=False)
