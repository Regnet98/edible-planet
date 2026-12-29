# 回餐厅的过场：一帧一帧看，跳过，看完再挖
from playwright.sync_api import sync_playwright
from PIL import Image
import os
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':460,'height':800});e=[];g.on('pageerror',lambda x:e.append(str(x)[:300]));g.goto('file:///'+os.path.abspath('game.html').replace(chr(92),'/'));g.wait_for_timeout(3500)
    def play():
        g.click('#go');g.wait_for_timeout(200);g.evaluate("()=>{const s=dig.s;s.things=[];s.gen.y=1e9;s.mode='up';s.y=5;s.tail=[0,1,2,3,4,5,6,0,3].map((k,i)=>({f:dig.FOODS[k],x:200,y:40+i*20,tilt:0,safe:9,pop:0}));dig.save.seen=[...dig.ALL]}");g.wait_for_function("dig.s.mode==='air'&&dig.s.air.some(a=>a.t>1.2)",timeout=9000)
        for i in range(5):
            q=g.evaluate("(()=>{const r=document.getElementById('c').getBoundingClientRect(),a=dig.s.air.find(a=>a.state==='fly'&&a.t>.2),k=r.width/400;return a&&[r.left+k*a.x,r.top+k*a.y]})()")
            if q:g.mouse.click(*q)
            g.wait_for_timeout(420)
        g.wait_for_function("dig.s.show&&dig.s.show.open",timeout=40000);g.wait_for_timeout(300)
    play();g.screenshot(path='/tmp/x0.png');g.click('#home')
    for i,t in enumerate((.2,.62,1.15,1.75,2.2,2.75,3.3,3.85,4.6,5.2),1):
        g.wait_for_function(f"dig.trip.t>={t}",timeout=30000);g.screenshot(path=f'/tmp/x{i}.png')
    g.wait_for_function("dig.trip.done",timeout=30000);g.wait_for_timeout(300);g.screenshot(path='/tmp/x11.png');print('到了',g.evaluate("[document.getElementById('title').textContent,document.getElementById('go').textContent]"))
    play();print('再挖一趟',g.evaluate("[dig.trip,document.getElementById('home').hidden]"));g.click('#home');g.wait_for_timeout(500);g.mouse.click(230,400);g.wait_for_timeout(200);print('点一下跳过',g.evaluate("dig.trip.done"),e);b.close()
o=Image.new('RGB',(2760,1600))
for i in range(12):o.paste(Image.open(f'/tmp/x{i}.png').convert('RGB'),(i%6*460,i//6*800))
o.resize((1840,1067)).save('/tmp/x.png')
