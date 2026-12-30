# 回餐厅的过场：一帧一帧看，跳过，看完再挖
from playwright.sync_api import sync_playwright
from PIL import Image
import os
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':460,'height':800});e=[];g.on('pageerror',lambda x:e.append(str(x)[:300]));g.goto('file:///'+os.path.abspath('game.html').replace(chr(92),'/'));g.wait_for_timeout(3500)
    def play():
        if g.evaluate("!document.getElementById('panel').hidden"): g.click('#go');g.wait_for_timeout(200);g.evaluate("()=>{const s=dig.s;s.things=[];s.gen.y=1e9;s.mode='up';s.y=5;s.tail=[0,1,2,3,4,5,6,0,3].map((k,i)=>({f:dig.FOODS[k],x:200,y:40+i*20,tilt:0,safe:9,pop:0}));dig.save.seen=[...dig.ALL]}");g.wait_for_function("dig.s.mode==='air'&&dig.s.air.some(a=>a.t>1.2)",timeout=9000)
        for i in range(5):
            q=g.evaluate("(()=>{const r=document.getElementById('c').getBoundingClientRect(),a=dig.s.air.find(a=>a.state==='fly'&&a.t>.2),k=r.width/400;return a&&[r.left+k*a.x,r.top+k*a.y]})()")
            if q:g.mouse.click(*q)
            g.wait_for_timeout(420)
        g.wait_for_function("dig.s.show&&dig.s.show.open",timeout=40000);g.wait_for_timeout(300)
    play();g.screenshot(path='/tmp/x0.png');g.click('#home',force=True)
    for i,t in enumerate((.62,1.75,2.6,2.95,3.3,3.7,4.1,4.5,4.9,5.25,6.3,7.3),1):
        g.wait_for_function(f"dig.trip.t>={t}",timeout=30000);g.screenshot(path=f'/tmp/x{i}.png')
    g.wait_for_function("dig.shop",timeout=30000);g.wait_for_timeout(2500);g.screenshot(path='/tmp/x13.png');print('进餐厅',g.evaluate("[dig.trip,dig.shop.stock.length]"));g.evaluate("dig.start()");g.wait_for_timeout(300)
    play();print('再挖一趟',g.evaluate("[dig.trip,document.getElementById('home').hidden]"));g.click('#home',force=True);g.wait_for_timeout(500);g.mouse.click(230,400);g.wait_for_timeout(200);g.wait_for_timeout(300);print('点一下跳过',g.evaluate("!!dig.shop"),e);b.close()
o=Image.new('RGB',(3220,1600))
for i in range(14):o.paste(Image.open(f'/tmp/x{i}.png').convert('RGB'),(i%7*460,i//7*800))
o.resize((2100,1043)).save('/tmp/x.png')
