# 真鼠标划一圈，看画面；点一下不算；划第二次没用
from playwright.sync_api import sync_playwright
from PIL import Image
import math
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);g=b.new_page(viewport={'width':460,'height':800});e=[];g.on('pageerror',lambda x:e.append(str(x)))
    g.goto('file:///'+__import__('os').path.abspath('game.html').replace(chr(92),'/')+'');g.wait_for_timeout(3500);n=[0]
    def shot(): g.screenshot(path=f'q{n[0]}.png');n[0]+=1
    shot();g.click('#go');g.wait_for_timeout(300)
    g.evaluate("""()=>{dig.save.seen.push('纽伦堡香肠','图林根香肠','扭结面包','肉排');const s=dig.s;s.mode='down';s.heat=3;s.y=1500;s.speed=200;s.gen.y=1e9;s.path=[];s.things=[{hard:'pot',x:110,x0:110,y:1660,w:66,h:40,move:0,ph:0},{beer:true,x:290,x0:290,y:1650,w:46,h:54,move:0,ph:1},{hard:'pot',x:300,x0:300,y:1790,w:66,h:40,move:0,ph:2},{hard:'fork',side:-1,reach:150,x:0,x0:0,y:1840,w:0,h:34,ph:1,move:0}]}""");g.wait_for_timeout(300);shot()
    # 蛇形往上走，看尾巴
    g.evaluate("""()=>{const D=dig,s=D.s;s.things=[];s.mode='up';s.trail=null;s.y=4000;s.x=200;s.path=[];s.tail=[0,1,2,3,4,5,0,1,3].map((k,i)=>({f:D.FOODS[k],x:200,y:4040+i*40,tilt:0,safe:9,pop:0}));window.iv=setInterval(()=>D.aim(200+130*Math.sin(D.s.y/90)),8)}""");g.wait_for_timeout(1900);shot();g.evaluate("clearInterval(iv)")
    g.evaluate("()=>{const s=dig.s;s.things=[];s.y=20}");g.wait_for_function("dig.s.mode==='air'&&dig.s.air.length&&dig.s.air.every(a=>a.t>1.05)",timeout=9000)
    c=g.evaluate("(()=>{const r=document.getElementById('c').getBoundingClientRect(),f=dig.s.air,k=r.width/400,m=q=>f.reduce((s,a)=>s+a[q],0)/f.length;return [r.left+k*m('x'),r.top+k*m('y'),k]})()");x,y,k=c
    g.mouse.move(x,y);g.mouse.down();g.mouse.up();print('点一下以后还能划',g.evaluate("!dig.s.used"),'(点中了就算)')
    g.mouse.move(x+50*k,y);g.mouse.down()
    for i in range(1,26):
        a=i/25*6.5;g.mouse.move(x+math.cos(a)*56*k,y+math.sin(a)*42*k)
        if i==17:shot()
    g.mouse.up();shot();print('划到',g.evaluate("[dig.s.got.length,dig.s.air.length,dig.s.used,dig.s.missed]"))
    g.mouse.down();print('第二笔被拦住',g.evaluate("!dig.s.net"));g.mouse.up()
    g.wait_for_function("dig.s.mode==='end'",timeout=9000);g.wait_for_timeout(500);shot();g.wait_for_function("dig.s.show.open",timeout=60000);g.wait_for_timeout(400);shot();print(g.evaluate("dig.save.recent"),e);b.close()
o=Image.new('RGB',(1840,1600))
for i in range(min(n[0],8)):o.paste(Image.open(f'q{i}.png').convert('RGB'),(i%4*460,i//4*800))
o.save('q.png')
