from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);g=b.new_page(viewport={'width':460,'height':800});e=[];g.on('pageerror',lambda x:e.append(str(x)))
    U='file:///'+__import__('os').path.abspath('game.html').replace(chr(92),'/')+'';g.goto(U);g.evaluate("localStorage.setItem(dig.KEY,JSON.stringify({seen:dig.FOODS.map(f=>f.n).concat('巨型猪肘'),best:50}))");g.reload();g.wait_for_timeout(2500)
    g.click('#go');n=g.evaluate("[dig.s.things.filter(t=>t.f).length,dig.s.things.filter(t=>t.f&&t.f.base).length,[...new Set(dig.s.things.filter(t=>t.f&&t.f.base).map(t=>t.f.s))].length]");print('食材/特殊/种类',n)
    g.evaluate("""()=>{const s=dig.s,F=dig.FOODS,L=[[0,'c','cool'],[2,'l','cool'],[3,'c','love'],[4,'c','mad'],[1,'l',''],[5,'c','cry'],[6,'l','cool'],[0,'','mad'],[3,'l','cry']];window.V=L.map(a=>dig.special(F[a[0]],a[1],a[2]));s.things=[];s.y=1500;s.speed=0;
     [[70,60],[320,40],[90,150],[310,140],[110,240],[330,230],[70,330],[200,320],[290,330]].forEach(([x,y],i)=>s.things.push({f:V[i],x,x0:x,y:1560+y,w:1,h:1,move:0,ph:0}))}""");g.wait_for_timeout(500);g.screenshot(path='q0.png')
    g.evaluate("()=>{const s=dig.s;s.mode='up';s.things=[];s.y=1200;s.tail=V.map((f,i)=>({f,x:200,y:1240+i*40,tilt:0,safe:9,pop:0}))}");g.wait_for_timeout(900);g.screenshot(path='q1.png')
    g.evaluate("()=>{const s=dig.s;s.things=[];s.y=20}");g.wait_for_function("dig.s.mode==='air'")
    while g.evaluate("dig.s.mode")=='air':
        g.wait_for_function("dig.s.mode!=='air'||(!dig.s.net&&dig.s.cool<=0&&dig.s.air.some(a=>a.state==='fly'&&a.t>1.15&&a.t<1.8))",timeout=9000)
        if g.evaluate("dig.s.mode")!='air':break
        x,y,k=g.evaluate("(()=>{const r=document.getElementById('c').getBoundingClientRect(),f=dig.s.air.filter(a=>a.state==='fly'&&a.t>.2);const k=r.width/400;return [r.left+k*f.reduce((s,a)=>s+a.x,0)/f.length,r.top+k*f.reduce((s,a)=>s+a.y,0)/f.length,k]})()")
        g.mouse.move(x-100*k,y);g.mouse.down()
        for i in range(1,8):g.mouse.move(x-100*k+i*30*k,y)
        g.wait_for_timeout(60);g.mouse.up()
    g.wait_for_function("dig.s.show&&dig.s.show.stage==='count'&&dig.s.show.p>.5",timeout=30000);g.screenshot(path='q2.png')
    g.wait_for_function("dig.s.show.open",timeout=20000);g.wait_for_timeout(700);g.screenshot(path='q3.png');print(g.evaluate("dig.s.show.total"),e);b.close()
o=Image.new('RGB',(1840,800))
for i in range(4):o.paste(Image.open(f'q{i}.png').convert('RGB'),(i*460,0))
o.save('q.png')
