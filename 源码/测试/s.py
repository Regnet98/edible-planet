from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);pg=b.new_page(viewport={'width':460,'height':800});e=[]
    pg.on('pageerror',lambda x:e.append(str(x)))
    pg.goto('file:///'+__import__('os').path.abspath('game.html').replace(chr(92),'/')+'');pg.evaluate("localStorage.setItem(dig.KEY,JSON.stringify({seen:['豌豆','培根','纽伦堡香肠','图林根香肠'],best:50}))");pg.reload();pg.wait_for_timeout(2200)
    n=[0]
    def shot(): pg.screenshot(path=f's{n[0]}.png');n[0]+=1
    # 害怕的表情
    for _ in range(6):
        pg.click('#go')
        ok=pg.evaluate("""()=>{const s=dig.s,F=Object.fromEntries(dig.FOODS.map(f=>[f.s,f]));F.knuckle=dig.FULL[7];window.F=F;if(Object.keys(F).length<8)return 0;s.things=[];s.y=1500;s.speed=0;s.x=200;
          [['pea',110,40],['thu',310,40],['pretzel',90,130],['schnitzel',310,130],['cake',90,30],['bacon',200,150]].forEach(([k,x,y],i)=>i!=4&&s.things.push({f:F[k],x,x0:x,y:1500+y,w:1,h:1,move:0,ph:0}));return 1}""")
        if ok: break
        pg.reload();pg.wait_for_timeout(2000)
    pg.wait_for_timeout(300);shot()
    # 画面外的硬块不判定
    r=pg.evaluate("""()=>new Promise(res=>{const s=dig.s;s.things=[];s.mode='up';s.y=2600;s.tail=[];for(let i=0;i<14;i++)s.tail.push({f:F[['pea','nur','bacon'][i%3]],x:200,y:2640+i*36,tilt:0,safe:-1,pop:0});setTimeout(()=>{const n=s.tail.length,low=s.tail[n-1];for(let y=20;y<=700;y+=30)s.things.push({hard:'pot',x:low.x,x0:low.x,y:s.cam+700+40+y,w:62,h:34,move:0,ph:0});setTimeout(()=>res([n,s.tail.length,Math.round(low.y-s.cam)]),350)},900)})""")
    print('offscreen',r)
    pg.evaluate("""()=>{const s=dig.s;s.things=[];s.y=30;s.tail=['cake','thu','nur','pea','bacon','schnitzel','pea','thu','nur','pea','knuckle'].map((k,i)=>({f:F[k],x:200,y:60+i*30,tilt:0,safe:1,pop:0}));}""")
    pg.wait_for_function("dig.s.mode==='air'")
    for _ in range(1):
        pg.wait_for_function("dig.s.mode!=='air'||(!dig.s.net&&!dig.s.used&&dig.s.air.some(a=>a.state==='fly'&&a.t>1.15&&a.t<1.8))",timeout=9000)
        if pg.evaluate("dig.s.mode")!='air':break
        x,y,k=pg.evaluate("(()=>{const r=document.getElementById('c').getBoundingClientRect(),f=dig.s.air.filter(a=>a.state==='fly'&&a.t>.2);const k=r.width/400;return [r.left+k*f.reduce((s,a)=>s+a.x,0)/f.length,r.top+k*f.reduce((s,a)=>s+a.y,0)/f.length,k]})()")
        import math
        pg.mouse.move(x+68*k,y);pg.mouse.down()
        for i in range(1,27):pg.mouse.move(x+math.cos(i/4)*62*k,y+math.sin(i/4)*48*k)
        pg.mouse.up();pg.wait_for_function("dig.s.mode!=='air'",timeout=9000)
    print(pg.evaluate("[dig.s.missed,[...dig.s.hide].length,dig.s.show.total]"))
    seen=0;t0=pg.evaluate("performance.now()")
    pg.wait_for_function("dig.s.show.stage==='drop'&&dig.s.show.body.length>3",timeout=20000);shot()
    pg.wait_for_function("dig.s.show.stage==='reveal'&&dig.s.show.t>.7",timeout=20000);shot()
    pg.wait_for_function("dig.s.show.stage==='reveal'&&dig.s.show.t>1.9",timeout=20000);shot()
    pg.wait_for_function("dig.s.show.stage==='reveal'&&dig.s.show.rev.s==='knuckle'&&dig.s.show.t>2.3",timeout=30000);shot()
    pg.wait_for_function("dig.s.show.stage==='count'&&dig.s.show.p>.55",timeout=20000);shot()
    pg.wait_for_function("dig.s.show.open",timeout=20000);pg.wait_for_timeout(500);shot()
    print(e[:3],round((pg.evaluate("performance.now()")-t0)/1000,1),'s');pg.wait_for_timeout(200)
    pg.click('#go');pg.wait_for_timeout(300);print(pg.evaluate("[dig.s.mode,document.getElementById('panel').className]"));b.close()
o=Image.new('RGB',(1840,1600))
for i in range(n[0]):o.paste(Image.open(f's{i}.png'),(i%4*460,i//4*800))
o.save('all.png')
