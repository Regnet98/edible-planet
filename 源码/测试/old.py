# 封面上的金币老头：眼睛跟着鼠标，点他生气，点五下转过身，点旁边才翻开
from playwright.sync_api import sync_playwright
from PIL import Image
import os
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':460,'height':800});e=[];g.on('pageerror',lambda x:e.append(str(x)[:300]));g.goto('file:///'+os.path.abspath('game.html').replace(chr(92),'/'));g.wait_for_timeout(3500);n=0
    r=g.evaluate("(()=>{const r=document.getElementById('c').getBoundingClientRect();return [r.left,r.top,r.width/400]})()");P=lambda x,y:(r[0]+x*r[2],r[1]+y*r[2])
    def shot():
        global n; g.screenshot(path=f'/tmp/o{n}.png');n+=1
    g.click('#book');g.wait_for_timeout(1000)
    for q in((60,120),(380,150),(216,660)): g.mouse.move(*P(*q));g.wait_for_timeout(700);shot()
    for i in range(4): g.mouse.click(*P(200,360));g.wait_for_timeout(160);i in(0,3) and shot()
    g.wait_for_timeout(500);shot();print('点他不会翻开',g.evaluate("dig.book.page"))
    g.mouse.click(*P(200,360));g.wait_for_timeout(140);shot();g.wait_for_timeout(700);shot();g.wait_for_timeout(5500);shot()
    g.mouse.click(*P(120,600));g.wait_for_timeout(300);shot();g.wait_for_timeout(900);print('点旁边翻开',g.evaluate("dig.book.page"),e);b.close()
o=Image.new('RGB',(2300,1600))
for i in range(n):o.paste(Image.open(f'/tmp/o{i}.png').convert('RGB'),(i%5*460,i//5*800))
o.save('/tmp/o.png')
