# 80 张介绍卡：字不能碰到底下的价钱；看几张
from playwright.sync_api import sync_playwright
from PIL import Image
import os
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':460,'height':800});e=[];g.on('pageerror',lambda x:e.append(str(x)[:300]));g.goto('file:///'+os.path.abspath('game.html').replace(chr(92),'/'));g.wait_for_timeout(4000)
    g.evaluate("()=>{dig.save.seen=[...dig.ALL];window.Y=0;const f=CanvasRenderingContext2D.prototype.fillText;CanvasRenderingContext2D.prototype.fillText=function(s,x,y){if(this.font.startsWith('18px')&&y>420&&y<640)window.Y=Math.max(Y,y);return f.call(this,s,x,y)}}")
    g.click('#book');g.wait_for_timeout(900);g.keyboard.press('ArrowRight');g.wait_for_timeout(1100);g.keyboard.press('ArrowRight');g.wait_for_timeout(900)
    bad=[];n=0;shots={'泪珠豌豆','伊比利亚火腿','豌豆','藏红花卷','圣诞蛋糕','红烧猪肘','全味贝果','萨赫蛋糕'}
    for n_ in g.evaluate("dig.ALL"):
        g.evaluate("""n=>{const D=dig;Y=0;let f=D.FULL.find(f=>f.n===n);if(!f){const k=Object.keys(D.SKINS).find(k=>D.SKINS[k]===n);f=D.special(D.FULL.find(f=>f.s===k.slice(0,-2)),k.slice(-1))}D.book.card={rev:f,t:3,nr:1,book:true}}""",n_);g.wait_for_timeout(90)
        y=g.evaluate("Y")
        if y>566 or y<440: bad.append((n_,y))
        if n_ in shots: g.wait_for_timeout(500);g.screenshot(path=f'/tmp/q{n}.png');n+=1
    print('太长的',bad,e);b.close()
o=Image.new('RGB',(1840,1600))
for i in range(n):o.paste(Image.open(f'/tmp/q{i}.png').convert('RGB'),(i%4*460,i//4*800))
o.save('/tmp/q.png')
