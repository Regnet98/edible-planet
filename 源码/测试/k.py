from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);g=b.new_page(viewport={'width':460,'height':800});e=[];g.on('pageerror',lambda x:e.append(str(x)))
    g.goto('file:///'+__import__('os').path.abspath('game.html').replace(chr(92),'/')+'');g.wait_for_timeout(3000);g.screenshot(path='k0.png');g.click('#go');g.wait_for_timeout(900);print('新开局见过',g.evaluate("dig.save.seen"),'没见过的',g.evaluate("dig.s.things.filter(t=>t.f&&!dig.save.seen.includes(t.f.n)).map(t=>t.f.n+Math.round(t.y/40)+'米')"))
    g.evaluate("""()=>{const s=dig.s,K=dig.KIT;s.things=[];s.y=1500;s.speed=0;const T=(o,x,y)=>s.things.push({x,x0:x,y:1500+y,move:0,ph:0,...o});
      T({hard:'pot',w:66,h:40},90,60);T({hard:'stein',w:62,h:34},310,60);T({hard:'pin',w:24,h:78,move:50,roll:1.5},300,170);T({hard:'fork',side:-1,reach:190,w:0,h:34,ph:2.7},0,250);T({hard:'fork',side:1,reach:120,w:0,h:34,ph:2.7},0,330);T({hard:'whisk',w:48,h:48},110,350);T({f:dig.special(dig.FOODS[1],'c',''),w:1,h:1},110,150);}""");
    for i in range(1,3): g.wait_for_timeout(260);g.screenshot(path=f'k{i}.png')
    g.evaluate("()=>{const s=dig.s;s.y=17000;s.cam=16800;s.things.forEach(t=>t.y+=15500)}");g.wait_for_timeout(300);g.screenshot(path='k3.png')
    # 长尾巴 + 声音 + 帧率
    r=g.evaluate("""()=>new Promise(res=>{const s=dig.s;s.things=[];s.mode='up';s.y=30000;s.tail=[];for(let i=0;i<40;i++)s.tail.push({f:dig.FOODS[i%7],x:200,y:30040+i*40,tilt:0,safe:9,pop:0});let n=0,t0=performance.now();const f=()=>{n++;performance.now()-t0<2500?requestAnimationFrame(f):res([Math.round(n/2.5),!!dig.loops.on,Object.fromEntries(['bed','party','drill'].map(k=>[k,+dig.loops[k].a.gain.value.toFixed(2)]))])};f()})""");print('每秒帧数/循环声',r)
    g.evaluate("()=>{dig.s.y=20;dig.s.things=[]}");g.wait_for_function("dig.s.mode==='air'");print('分几波',g.evaluate("dig.s.waves.length"));g.wait_for_timeout(700);print(g.evaluate("['bed','party','drill'].map(k=>+dig.loops[k].a.gain.value.toFixed(2))"))
    g.wait_for_function("dig.s.mode==='end'",timeout=60000);g.wait_for_timeout(1500);print(g.evaluate("['bed','party','drill'].map(k=>+dig.loops[k].a.gain.value.toFixed(2))"),e);b.close()
o=Image.new('RGB',(1840,800))
for i in range(4):o.paste(Image.open(f'k{i}.png').convert('RGB'),(i*460,0))
o.save('k.png')
