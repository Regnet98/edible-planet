# 点一下出网：能抓几成、几组、网多快消失；看画面；看每 200 米的分界
from playwright.sync_api import sync_playwright
from PIL import Image
U='file:///'+__import__('os').path.abspath('game.html').replace(chr(92),'/')
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);g=b.new_page(viewport={'width':460,'height':800});e=[];g.on('pageerror',lambda x:e.append(str(x)));g.goto(U);g.wait_for_timeout(3000)
    print(g.evaluate("""()=>{const D=dig,out=[],cv=document.getElementById('c'),R=cv.getBoundingClientRect(),tap=(x,y)=>cv.dispatchEvent(new PointerEvent('pointerdown',{clientX:R.left+x/400*R.width,clientY:R.top+y/700*R.height,pointerId:1,bubbles:true}));
     for(const n of [4,8,20,35])for(const [name,err,times] of [['随手点一下',26,1],['对准点一下',8,1],['随手点两下',26,2],['对准点两下',8,2]]){let hit=0,full=0,sec=0,gr=0;const N=30;for(let r=0;r<N;r++){D.reset();D.build();const S=D.s;S.mode='up';S.y=-1;S.x=200;S.things=[];S.gen.y=1e9;S.tail=Array.from({length:n},()=>({f:D.FULL[Math.floor(Math.random()*7)],x:200,y:50,tilt:0,safe:1,pop:0}));
       let t=0,next=0,left=0;const st=()=>{S.t+=1/120;D.update(1/120);t+=1/120};while(S.mode!=='air')st();gr+=S.waves.length;let armed=null;
       while(S.mode==='air'&&t<60){st();const f=S.air.filter(a=>a.state==='fly'&&a.t>1.15&&a.t<1.75);if(!f.length){armed=null;continue}if(armed===null){armed=times;next=t}if(armed>0&&t>=next&&S.cool<=0){const m=q=>f.reduce((s,a)=>s+a[q],0)/f.length;tap(m('x')+(Math.random()-.5)*2*err,m('y')+(Math.random()-.5)*2*err);armed--;next=t+.45}}
       sec+=t;hit+=S.got.length;full+=S.missed===0}
      out.push(n+'个 '+gr/N+'组 '+name+' 抓到'+Math.round(100*hit/N/n)+'% 不漏'+Math.round(100*full/N)+'% '+(sec/N).toFixed(1)+'秒')}return out.join('\\n')}"""))
    g.click('#go');g.wait_for_timeout(200)
    g.evaluate("()=>{const s=dig.s;s.mode='up';s.things=[];s.gen.y=1e9;s.y=20;s.x=200;s.tail=Array.from({length:12},(_,i)=>({f:dig.FOODS[i%7],x:200,y:60+i*20,tilt:0,safe:9,pop:0}))}")
    g.wait_for_function("dig.s.mode==='air'&&dig.s.air.length&&dig.s.air.every(a=>a.t>1.15)",timeout=9000)
    c=g.evaluate("(()=>{const r=document.getElementById('c').getBoundingClientRect(),f=dig.s.air,k=r.width/400,m=q=>f.reduce((s,a)=>s+a[q],0)/f.length;return [r.left+k*m('x'),r.top+k*m('y')]})()")
    g.mouse.move(c[0]+10,c[1]);g.screenshot(path='t0.png');g.evaluate("window.R0=requestAnimationFrame;window.t0=performance.now()");g.mouse.down();g.mouse.up();g.screenshot(path='t1.png');print('点一下抓到',g.evaluate("dig.s.got.length"),'网还在',g.evaluate("dig.s.nets.map(n=>+n.t.toFixed(2))"))
    g.wait_for_timeout(420);print('0.4 秒后网还剩',g.evaluate("dig.s.nets.length"));g.screenshot(path='t2.png');g.wait_for_function("dig.s.mode==='end'",timeout=20000);g.wait_for_function("dig.s.show.open",timeout=60000);g.click('#go');g.wait_for_timeout(200)
    for i,m in enumerate((200,400,600,800,1000)):
        g.evaluate("m=>{const s=dig.s;s.mode='down';s.things=[];s.gen.y=1e9;s.path=[];s.y=m*40-60;s.lv=9;s.heat=0;s.speed=0;dig.aim(200)}",m);g.wait_for_timeout(120);g.screenshot(path=f't{3+i}.png')
    print(e);b.close()
o=Image.new('RGB',(1840,1600))
for i in range(8):o.paste(Image.open(f't{i}.png').convert('RGB'),(i%4*460,i//4*800))
o.save('/tmp/t.png')
import os
for i in range(8):os.remove(f't{i}.png')
