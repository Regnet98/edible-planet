from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);g=b.new_page(viewport={'width':460,'height':800});e=[];g.on('pageerror',lambda x:e.append(str(x)))
    g.goto('file:///'+__import__('os').path.abspath('game.html').replace(chr(92),'/')+'');g.evaluate("localStorage.setItem(dig.KEY,JSON.stringify({seen:dig.ALL,best:50,deep:900}))");g.reload();g.wait_for_timeout(3000);g.click('#go');g.wait_for_timeout(500)
    for i,m in enumerate((294,594,894,1000)):
        g.evaluate(f"()=>{{const s=dig.s;s.mode='down';s.y={m}*40-(({m}%100)?0:60);s.cam=s.y-190;s.things=s.things.filter(t=>t.y>s.y+60);s.path=[];s.lv=Math.floor(s.y/4000);s.safe=9;s.gen.y=Math.max(s.gen.y,s.y);s.things.forEach(t=>0)}}");g.wait_for_timeout(260);g.screenshot(path=f'e{i}.png');print(g.evaluate("[dig.s.mode,Math.round(dig.s.y/40),Math.round(dig.s.speed),dig.s.kick]"))
    print(e);b.close()
o=Image.new('RGB',(1840,800))
for i in range(4):o.paste(Image.open(f'e{i}.png').convert('RGB'),(i*460,0))
o.save('e.png')
