# 传说编号：同一种抓两只，各有编号和价钱，都会亮相；一网多兜不翻传说的倍；图鉴里记着
from playwright.sync_api import sync_playwright
from PIL import Image
import os
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':460,'height':800});e=[];g.on('pageerror',lambda x:e.append(str(x)[:300]));g.goto('file:///'+os.path.abspath('game.html').replace(chr(92),'/'));g.wait_for_timeout(3500);E=g.evaluate
    g.click('#go');g.wait_for_timeout(200);E("()=>{const s=dig.s,D=dig,h=D.special(D.FOODS[1],'b');s.things=[];s.gen.y=1e9;s.mode='up';s.y=5;s.tail=[h,h,D.FOODS[2],D.FOODS[3]].map((f,i)=>({f,x:200,y:40+i*20,tilt:0,safe:9,pop:0}));D.save.seen=D.save.seen.concat('纽伦堡香肠','图林根香肠')}");g.wait_for_function("dig.s.mode==='air'&&dig.s.air.some(a=>a.t>1.25)",timeout=9000)
    for i in range(5):
        q=E("(()=>{const r=document.getElementById('c').getBoundingClientRect(),a=dig.s.air.find(a=>a.state==='fly'&&a.t>.2),k=r.width/400;return a&&[r.left+k*a.x,r.top+k*a.y]})()")
        if q:g.mouse.click(*q)
        g.wait_for_timeout(420)
    n=0
    for i in range(2):
        g.wait_for_function("dig.s.show&&dig.s.show.stage==='reveal'&&dig.s.show.t>2.4",timeout=20000);g.screenshot(path=f'/tmp/l{n}.png');n+=1;g.mouse.click(230,650);g.wait_for_timeout(500)
    print('编号、价钱、深度',E("dig.save.leg"),'金币',E("[dig.s.coins,dig.s.rich]"),E("dig.s.show.lines"));g.wait_for_function("dig.s.show.open",timeout=20000);g.wait_for_timeout(300);g.screenshot(path='/tmp/l2.png')
    print('再算一遍一样',E("dig.save.leg['伊比利亚火腿'].every(q=>dig.legPrice('伊比利亚火腿',q[0])===q[1])"));g.click('#book');g.wait_for_timeout(800);g.keyboard.press('ArrowRight');g.wait_for_timeout(900);E("()=>{const D=dig;D.book.card={rev:D.special(D.FOODS[1],'b'),t:3,nr:1,book:true}}");g.wait_for_timeout(700);g.screenshot(path='/tmp/l3.png')
    print(e);b.close()
o=Image.new('RGB',(1840,800))
for i in range(4):o.paste(Image.open(f'/tmp/l{i}.png').convert('RGB'),(i*460,0))
o.save('/tmp/l.png')
