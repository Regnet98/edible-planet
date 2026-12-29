from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);g=b.new_page(viewport={'width':460,'height':800});e=[];g.on('pageerror',lambda x:e.append(str(x)))
    g.goto('file:///'+__import__('os').path.abspath('game.html').replace(chr(92),'/')+'');g.evaluate("localStorage.setItem(dig.KEY,JSON.stringify({seen:dig.ALL.filter(n=>n!=='粉培根'),best:50,deep:300,up:{}}))");g.reload();g.wait_for_timeout(3000);g.click('#go');g.wait_for_timeout(700)
    g.evaluate("""()=>{const s=dig.s;s.things=[];s.gen.y=1e9;s.y=1500;s.lv=1;s.heat=6;s.speed=20;s.x=200;const T=(o,x,y)=>s.things.push({x,x0:x,y:1500+y,move:0,ph:1,lane:2,...o}),F=f=>({f,w:f.w,h:f.h});
      T({hard:'pot',w:66,h:40},90,90);T({hard:'pot',w:66,h:40},320,110);T({beer:true,w:58,h:34},280,220);T(F(dig.FULL[7]),110,240);T(F(dig.special(dig.FOODS[1],'c','')),300,330);T(F(dig.FOODS[6]),90,350);window.T0=s.things.map(t=>[t.x,t.y])}""")
    for i in range(3):
        g.wait_for_timeout(330);g.evaluate("()=>{dig.s.speed=Math.min(dig.s.speed,60)}");g.screenshot(path=f'o{i}.png')
    print('跑了多远',g.evaluate("dig.s.things.map((t,i)=>[t.f?t.f.n:t.hard||'啤酒',Math.round(t.x-T0[i][0]),Math.round(t.y-T0[i][1])])"))
    r=g.evaluate("""()=>{const s=dig.s;s.mode='down';s.things=[{beer:true,x:200,x0:200,y:s.y+30,w:58,h:34,move:0,ph:0}];s.heat=5;s.x=200;dig.aim(200);for(let i=0;i<40;i++)dig.update(1/120);const a=s.heat;s.things=[{hard:'pot',x:200,x0:200,y:s.y+150,w:66,h:40,move:0,ph:0}];for(let i=0;i<60&&s.mode==='down'&&s.heat===a;i++){s.t+=1/120;dig.update(1/120)}return ['喝啤酒后',a,'碰蒸汽后',s.heat,s.mode]}""");print(r)
    g.evaluate("()=>{const s=dig.s;s.mode='up';s.heat=9;s.things=[];s.y=9000;s.tail=[]}");g.wait_for_timeout(600);g.screenshot(path='o3.png');print(e);b.close()
o=Image.new('RGB',(1840,800))
for i in range(4):o.paste(Image.open(f'o{i}.png').convert('RGB'),(i*460,0))
o.save('o.png')
