from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);g=b.new_page(viewport={'width':460,'height':800});e=[];g.on('pageerror',lambda x:e.append(str(x)))
    g.goto('file:///'+__import__('os').path.abspath('game.html').replace(chr(92),'/')+'');g.wait_for_timeout(3500);g.screenshot(path='p0.png');g.click('#go');g.wait_for_timeout(500)
    J="""([kind,dx,mode])=>{const D=dig,s=D.s;s.mode=mode;s.gen.y=1e9;s.y=5200;s.lv=1;s.heat=4;s.kick=0;s.chill=0;s.safe=-1;s.speed=250;s.x=200;s.vx=0;D.aim(200);s.stop=0;s.tail=mode==='up'?[{f:D.FOODS[0],x:200,y:5240,tilt:0,safe:-1,pop:0},{f:D.FOODS[1],x:200,y:5280,tilt:0,safe:-1,pop:0}]:[];
      const o={x:200+dx,x0:200+dx,y:mode==='up'?5110:5290,move:0,ph:0,w:kind==='pot'?66:58,h:kind==='pot'?40:34};kind==='pot'?o.hard='pot':o.beer=true;s.things=[o];const h0=s.heat;let t=0;while(t<.9&&s.mode===mode){s.stop=0;s.t+=1/120;D.update(1/120);t+=1/120}return [s.mode,'热度',h0,'→',+s.heat.toFixed(2),o.gone?'撞碎':'没碰','尾巴',s.tail.length]}"""
    for a in (['pot',0,'down'],['pot',62,'down'],['beer',0,'down'],['beer',58,'down'],['pot',0,'up']): print(a,g.evaluate(J,a))
    g.evaluate("""()=>{const s=dig.s;s.mode='down';s.heat=3;s.y=1500;s.cam=1310;s.x=200;s.speed=240;dig.aim(200);s.tail=[];s.path=[];s.gen.y=1e9;s.things=[{hard:'pot',x:206,x0:206,y:1590,w:66,h:40,move:0,ph:0},{hard:'pot',x:90,x0:90,y:1700,w:66,h:40,move:0,ph:0},{beer:true,x:194,x0:194,y:1800,w:58,h:34,move:0,ph:0}]}""")
    g.wait_for_function("dig.s.things[0].gone");g.wait_for_timeout(130);g.screenshot(path='p1.png');g.wait_for_function("dig.s.things[2].gone",timeout=8000);g.wait_for_timeout(130);g.screenshot(path='p2.png');print('还在下潜',g.evaluate("dig.s.mode"))
    g.evaluate("()=>{const s=dig.s;s.things=[];s.mode='up';s.y=20;s.tail=[0,1,2,3,4,5,6,0].map((k,i)=>({f:dig.FOODS[k],x:200,y:60+i*40,tilt:0,safe:9,pop:0}))}");g.wait_for_function("dig.s.mode==='air'&&dig.s.air.some(a=>a.t>1.2)",timeout=9000);g.screenshot(path='p3.png');print(e);b.close()
o=Image.new('RGB',(1840,800))
for i in range(4):o.paste(Image.open(f'p{i}.png').convert('RGB'),(i*460,0))
o.save('p.png')
