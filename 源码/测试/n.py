from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);g=b.new_page(viewport={'width':460,'height':800});e=[];g.on('pageerror',lambda x:e.append(str(x)))
    U='file:///'+__import__('os').path.abspath('game.html').replace(chr(92),'/')+'';g.goto(U);g.evaluate("localStorage.setItem('dig-v2','{\"seen\":[\"豌豆\"],\"best\":9}');localStorage.setItem(dig.KEY,JSON.stringify({seen:['培根','豌豆','图林根香肠','纽伦堡香肠'],best:50}))");g.reload();g.wait_for_timeout(2500)
    print('旧存档清掉',g.evaluate("localStorage.getItem('dig-v2')"),'总数',g.evaluate("dig.ALL.length"),g.evaluate("dig.ALL.join('、')"))
    N=[]
    for _ in range(6):
        g.reload();g.wait_for_timeout(1200);g.click('#go');N.append(g.evaluate("[dig.s.things.filter(t=>t.f).length,dig.s.things.filter(t=>t.f&&t.f.body).length,dig.s.things.filter(t=>t.f&&t.f.mood).length]"))
    print('食材/皮肤/表情',N)
    g.evaluate("""()=>{const s=dig.s,F=dig.FOODS,L=[[1,'',''],[1,'c','cool'],[1,'l',''],[0,'c',''],[0,'','love'],[3,'l','mad'],[3,'','cool'],[2,'c','']];window.V=L.map(a=>dig.special(F[a[0]],a[1],a[2]));s.things=[];s.y=1500;s.speed=0;
     [[80,40],[310,40],[80,140],[310,140],[80,240],[310,240],[80,330],[310,330]].forEach(([x,y],i)=>s.things.push({f:V[i],x,x0:x,y:1540+y,w:1,h:1,move:0,ph:0}))}""");g.wait_for_timeout(500);g.screenshot(path='n0.png')
    g.evaluate("()=>{const s=dig.s;s.mode='up';s.things=[];s.y=20;s.tail=V.map((f,i)=>({f,x:200,y:60+i*40,tilt:0,safe:9,pop:0}))}");g.wait_for_function("dig.s.mode==='air'")
    while g.evaluate("dig.s.mode")=='air':
        g.wait_for_function("dig.s.mode!=='air'||(!dig.s.net&&dig.s.cool<=0&&dig.s.air.some(a=>a.state==='fly'&&a.t>1.15&&a.t<1.8))",timeout=9000)
        if g.evaluate("dig.s.mode")!='air':break
        x,y,k=g.evaluate("(()=>{const r=document.getElementById('c').getBoundingClientRect(),f=dig.s.air.filter(a=>a.state==='fly'&&a.t>.2);const k=r.width/400;return [r.left+k*f.reduce((s,a)=>s+a.x,0)/f.length,r.top+k*f.reduce((s,a)=>s+a.y,0)/f.length,k]})()")
        g.mouse.move(x-100*k,y);g.mouse.down()
        for i in range(1,8):g.mouse.move(x-100*k+i*30*k,y)
        g.wait_for_timeout(60);g.mouse.up()
    t0=g.evaluate("performance.now()");seen=[]
    for i in range(5):
        g.wait_for_function(f"dig.s.show&&(dig.s.show.nr===({i}+1)&&dig.s.show.stage==='reveal'&&dig.s.show.t>1.35||dig.s.show.stage==='count')",timeout=30000)
        if g.evaluate("dig.s.show.stage")=='count':break
        seen.append(g.evaluate("dig.s.show.rev.n"));
        if i<3:g.screenshot(path=f'n{i+1}.png')
    g.wait_for_function("dig.s.show.open",timeout=30000);g.wait_for_timeout(500);print('依次揭晓',seen,'用时',round((g.evaluate("performance.now()")-t0)/1000,1),g.evaluate("document.getElementById('text').textContent"),e);b.close()
o=Image.new('RGB',(1840,800))
for i in range(4):o.paste(Image.open(f'n{i}.png').convert('RGB'),(i*460,0))
o.save('n.png')
