# 餐厅：选锅、切、摆盘、挤酱、上菜、客人的感想；每位客人的愿望都做得到
from playwright.sync_api import sync_playwright
from PIL import Image
import os
n=0
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':460,'height':800});e=[];g.on('pageerror',lambda x:e.append(str(x.stack)[:300]));g.goto('file:///'+os.path.abspath('game.html').replace(chr(92),'/'));g.wait_for_timeout(3500)
    r=g.evaluate("(()=>{const r=document.getElementById('c').getBoundingClientRect();return [r.left,r.top,r.width/400]})()");P=lambda x,y:(r[0]+x*r[2],r[1]+y*r[2]);E=g.evaluate
    def shot():
        global n; g.screenshot(path=f'/tmp/h{n}.png');n+=1
    def tap(x,y,w=300): g.mouse.click(*P(x,y));g.wait_for_timeout(w)
    def pull(x,y,X,Y,k=8): g.mouse.move(*P(x,y));g.mouse.down();g.mouse.move(*P(X,Y),steps=k);g.mouse.up();g.wait_for_timeout(120)
    def pick(name):
        i=E("n=>{const m=new Map();for(const f of dig.shop.stock)m.set(f.n,f.v);return [...m].sort((a,b)=>a[1]-b[1]).findIndex(q=>q[0]===n)}",name); E("i=>{dig.shop.tray=Math.max(0,i*64-150)}",i);g.wait_for_timeout(80);t=E("dig.shop.tray");tap(44+i*64-t,650)
    g.click('#home');g.wait_for_function("dig.shop&&dig.shop.line.length===3&&dig.shop.line.every(c=>c.far<14)",timeout=20000);g.wait_for_timeout(700)
    E("()=>{const c=dig.shop.line[0];c.who=2;c.want=['肉要油，可是别把我吃腻了。',{油:[2,5],酸:[1.4,5]}]}");g.wait_for_timeout(400);shot()
    pick('巨型猪肘');g.wait_for_timeout(1500);shot();g.wait_for_timeout(1500);tap(200,494,700);print('盛出来',E("[dig.shop.mode,dig.shop.to,dig.shop.lay.map(l=>[l.f.n,l.m])]"));shot()
    # 换回菜板，切酸黄瓜，装盘
    tap(40,361,700);print('切换',E("dig.shop.mode"));pick('酸黄瓜');
    for _ in range(3): tap(172,500,220)
    shot();tap(204,570,700);pick('酸菜球');g.wait_for_timeout(500)
    E("()=>{const q=dig.shop,P=[[-28,-22],[66,-52],[82,-18],[84,18],[66,52],[-34,58]];q.lay.filter(l=>l.t==='f').forEach((l,i)=>[l.x,l.y]=P[i])}");c=E("(()=>{const l=dig.shop.lay[0];return [l.x,l.y]})()");pull(212+c[0],474+c[1],212+c[0]-22,474+c[1]+4);print('拖了',E("(()=>{const l=dig.shop.sel;return l&&[l.f.n,Math.round(l.x),Math.round(l.y)]})()"));shot()
    tap(30,338+74);pull(120,545,300,560,16);tap(30,338+74);tap(30,338+216);pull(180,420,200,520,6);tap(30,338+216);shot();print('摆盘分',E("dig.shop.lay.map(l=>l.t).join('')"))
    tap(358,588,900);shot();g.wait_for_function("dig.shop.ev&&dig.shop.ev.i===0",timeout=9000);g.wait_for_timeout(500);shot();print('评价',E("JSON.stringify(dig.shop.ev.r,(k,v)=>k==='f'?v.n:v)"));g.wait_for_function("!dig.shop.ev",timeout=20000);g.wait_for_timeout(400);shot();print('金币',E("dig.shop.coins"),E("dig.save.know"),E("dig.save.dish"));g.wait_for_timeout(2500)
    # 三种别的锅，样子
    tap(338,532-0,400);print('锅',E("dig.shop.pot.m"));tap(62,532,400);pick('图林根香肠');pick('肉排');pick('豌豆');g.wait_for_timeout(1300);shot();g.wait_for_timeout(1800);tap(200,494,600);E("dig.shop.to=1");g.wait_for_timeout(500);tap(338,456,400);pick('纽伦堡香肠');g.wait_for_timeout(1500);shot();g.wait_for_timeout(1500);tap(200,494,700);shot()
    E("dig.shop.to=1");g.wait_for_timeout(500);tap(338,532,400);E("dig.shop.lay=[]");pick('可颂');pick('培根');g.wait_for_timeout(1300);shot();g.wait_for_timeout(1700);tap(200,494,700);shot()
    # 每个愿望最高能拿几分：两样搭配、四种锅全试
    print(E("""(()=>{const D=dig,B=Object.values(D.FULL),G=D.GUESTS,out=[];for(const c of G)for(const w of c.want){let best=0,bn='',cnt=0,all=0;for(let i=0;i<B.length;i++)for(let j=i+1;j<B.length;j++)for(const m of ['生','煎','炒','炸','蒸']){const r=D.judge([{t:'f',f:B[i],m,n:1,i:0,src:1,x:-60,y:0},{t:'f',f:B[j],m:m==='蒸'?'蒸':'生',n:1,i:0,src:2,x:60,y:0}],{want:w});all++;if(r.s>=60)cnt++;if(r.s>best){best=r.s;bn=B[i].n+'+'+B[j].n+' '+m}}out.push(c.n+'「'+w[0]+'」最高'+best+' '+bn+' 及格'+Math.round(cnt/all*100)+'%')}return out.join('\\n')})()"""))
    print(e);b.close()
o=Image.new('RGB',(3220,1600))
for i in range(min(n,14)):o.paste(Image.open(f'/tmp/h{i}.png').convert('RGB'),(i%7*460,i//7*800))
o.crop((0,0,3220,800)).save('/tmp/ha.png');o.crop((0,800,3220,1600)).save('/tmp/hb.png');o.save('/tmp/h.png')
