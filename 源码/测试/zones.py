# 三种神秘层：碰到几成、多长、传说带路是不是一定接着那一层；每层看一眼；新食材在地里的样子
from playwright.sync_api import sync_playwright
from PIL import Image
import os
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':460,'height':800});e=[];g.on('pageerror',lambda x:e.append(str(x)[:300]));g.goto('file:///'+os.path.abspath('game.html').replace(chr(92),'/'));g.wait_for_timeout(4500);print('图鉴',g.evaluate("dig.ALL.length"))
    print(g.evaluate("""()=>{const D=dig,o=[];for(const [a,b] of [[60,150],[150,300],[300,500]]){let my=0,leg=0,N=300,ty={},bad=0,lead=0,len=new Set();D.save.met=true;D.save.dry=0;for(let k=0;k<N;k++){const d=a+Math.random()*(b-a);D.save.seen=['豌豆','培根','肉丸'];D.save.recent=[d,d,d];D.reset();D.build();const S=D.s;S.mode='down';for(let y=0;y<d*40+6000;y+=2000){S.y=y;D.update(1/120)}S.y=0;
      const L=S.things.filter(q=>q.legend);leg+=L.some(q=>q.y<d*40);for(const q of L){const t=D.zoneOf(q.f.base);if(!t)continue;lead++;const m=q.y/40,z=S.myst.find(z=>z.a>m&&z.a<m+45);if(!z||z.t!==t)bad++}
      const z=S.myst.find(z=>z.a<d);if(z){my++;ty[D.ZONES[z.t].n]=(ty[D.ZONES[z.t].n]||0)+1}for(const z of S.myst)len.add(z.b-z.a);for(let i=1;i<S.myst.length;i++)if(S.myst[i].a<S.myst[i-1].b+50)bad+=100}
      o.push([a+'-'+b+'米','碰到神秘层',Math.round(100*my/N)+'%',ty,'碰到传说',Math.round(100*leg/N)+'%','带路的',lead,'没接上',bad,'长度',[...len]])}return o}"""))
    g.click('#go');n=0
    for t in ('sour','cheese','bread'):
        g.evaluate("""t=>{const D=dig;D.save.seen=[...D.ALL].filter((_,i)=>i%3);D.save.recent=[200,200,200];D.reset();D.build();const S=D.s;S.mode='down';S.gen.leg=1e9;S.things=S.things.filter(q=>q.y<20*40);S.myst=[{t,a:40,b:190,lit:0,open:false}];S.gen.y=30*40;S.y=20*40;D.update(1/120);S.path=[];S.y=52*40;S.cam=S.y-190;S.speed=0;for(const q of S.things)if(Math.abs(q.y-S.y)<90)q.gone=true}""",t);g.wait_for_timeout(1500);g.screenshot(path=f'/tmp/y{n}.png');n+=1
    g.evaluate("()=>{const D=dig;window.L=[];for(const f of [D.BALL,...D.CHEESE,...D.BREAD])for(const b of ['','c','b','x'])L.push(D.special(f,b));D.save.seen=[...D.ALL]}");g.wait_for_timeout(5000)
    g.evaluate("""()=>{const s=dig.s;s.mode='down';s.path=[];s.gen.y=1e9;s.myst=[];s.y=2000;s.x=200;s.cam=1810;s.speed=0;s.stop=9;s.lanes=[[0,200],[1e9,200]];s.things=L.map((f,i)=>({f,x:60+(i%4)*92,x0:60+(i%4)*92,y:1860+Math.floor(i/4)*84,w:1,h:1,move:0,ph:i,awake:i%4%2==0,woke:0}))}""");g.wait_for_timeout(150);g.screenshot(path='/tmp/y3.png');print(e);b.close()
o=Image.new('RGB',(1840,800))
for i in range(4):o.paste(Image.open(f'/tmp/y{i}.png').convert('RGB'),(i*460,0))
o.save('/tmp/y.png')
