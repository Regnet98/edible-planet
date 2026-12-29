# 数金币：数字是金的，数完放大、发亮、震一下
from playwright.sync_api import sync_playwright
from PIL import Image
import os
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':460,'height':800});e=[];g.on('pageerror',lambda x:e.append(str(x)[:300]));g.goto('file:///'+os.path.abspath('game.html').replace(chr(92),'/'));g.wait_for_timeout(3500)
    n=0
    for total in(675,12840):
        g.click('#go');g.wait_for_timeout(200);g.evaluate("()=>{const s=dig.s;s.things=[];s.gen.y=1e9;s.mode='up';s.y=5;s.tail=[0,1,2,3,4,5].map((k,i)=>({f:dig.FOODS[k],x:200,y:40+i*20,tilt:0,safe:9,pop:0}));dig.save.seen=[...dig.ALL]}");g.wait_for_function("dig.s.mode==='air'&&dig.s.air.some(a=>a.t>1.2)",timeout=9000)
        for i in range(4):
            q=g.evaluate("(()=>{const r=document.getElementById('c').getBoundingClientRect(),a=dig.s.air.find(a=>a.state==='fly'&&a.t>.2),k=r.width/400;return a&&[r.left+k*a.x,r.top+k*a.y]})()")
            if q:g.mouse.click(*q)
            g.wait_for_timeout(420)
        g.wait_for_function("dig.s.show",timeout=30000);g.evaluate(f"dig.s.show.total={total}");g.wait_for_function("dig.s.show.stage==='count'&&dig.s.show.p>.5",timeout=40000);g.screenshot(path=f'/tmp/g{n}.png');n+=1
        for t in(.05,.4,.9,1.5):
            g.wait_for_function(f"dig.s.show.stage==='done'&&dig.s.show.t>={t}",timeout=9000);g.screenshot(path=f'/tmp/g{n}.png');n+=1
        g.wait_for_timeout(500)
    print('没有报错' if not e else e);b.close()
o=Image.new('RGB',(2300,1600))
for i in range(n):o.paste(Image.open(f'/tmp/g{i}.png').convert('RGB'),(i%5*460,i//5*800))
o.save('/tmp/g.png')
