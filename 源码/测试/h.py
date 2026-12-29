from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);pg=b.new_page(viewport={'width':390,'height':780},device_scale_factor=2);e=[];pg.on('pageerror',lambda x:e.append(str(x)))
    pg.add_init_script("window.D=0;window.P=[];const d=AudioContext.prototype.decodeAudioData;AudioContext.prototype.decodeAudioData=function(a,f,g){return d.call(this,a,x=>{D++;f(x)},g)};const st=AudioBufferSourceNode.prototype.start;AudioBufferSourceNode.prototype.start=function(...a){P.push(+this.buffer.duration.toFixed(2));return st.apply(this,a)}")
    pg.goto('file:///'+__import__('os').path.abspath('game.html').replace(chr(92),'/')+'');pg.wait_for_timeout(2000);pg.screenshot(path='h0.png')
    pg.click('#go');pg.wait_for_timeout(1200)
    print(pg.evaluate("[D,P]"))
    pg.evaluate("()=>{const s=dig.s,F={};s.things.forEach(t=>t.f&&(F[t.f.s]=t.f));const f=Object.values(F);s.things=[];s.mode='up';s.y=30;s.tail=[0,1,2,3,0].map((k,i)=>({f:f[k],x:200,y:60+i*30,tilt:0,safe:1,pop:0}));}")
    pg.wait_for_function("dig.s.mode==='air'&&dig.s.air.some(a=>a.state==='fly'&&a.t>.9)")
    pg.mouse.move(100,350);pg.mouse.down()
    for i in range(1,7):pg.mouse.move(100+i*32,350-i*12);pg.wait_for_timeout(16)
    pg.screenshot(path='h1.png');pg.mouse.up();pg.wait_for_timeout(250);pg.screenshot(path='h2.png')
    pg.click('#mute');print(pg.evaluate("document.getElementById('mute').getAttribute('aria-pressed')"),pg.evaluate('P'),e);b.close()
o=Image.new('RGB',(2340,1560))
for i in range(3):o.paste(Image.open(f'h{i}.png').convert('RGB'),(i*780,0))
o.save('h.png')
a=Image.open('all.png').crop((460,800,1380,1600));h=o.resize((1200,800));v=Image.new('RGB',(2120,800));v.paste(a,(0,0));v.paste(h,(920,0));v.save('v.png')
