from playwright.sync_api import sync_playwright
from PIL import Image
import re
BOT=re.search(r'BOT = """(.*?)"""',open('t.py').read(),re.S)[1]
ALL="['豌豆','培根','纽伦堡香肠','图林根香肠','扭结面包','肉排','黑森林蛋糕']"
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':460,'height':800});e=[]
    pg.on('pageerror',lambda x:e.append(str(x)));pg.on('console',lambda m:m.type=='error' and e.append(m.text))
    U='file:///'+__import__('os').path.abspath('game.html').replace(chr(92),'/')+''
    pg.goto(U);pg.wait_for_timeout(2500);pg.click('#go');pg.wait_for_timeout(2600);pg.screenshot(path='z0.png')
    pg.evaluate("localStorage.setItem('dig-v2',JSON.stringify({seen:%s,best:0}))"%ALL);pg.reload();pg.wait_for_timeout(2500)
    pg.click('#go');pg.wait_for_timeout(200);pg.evaluate(BOT)
    pg.evaluate("""()=>{const s=dig.s,T=s.things,n=T.find(t=>t.f&&t.f.s==='nur').f,u=T.find(t=>t.f&&t.f.s==='thu').f;s.y=760;s.things=T.filter(t=>t.hard||Math.abs(t.y-1100)>90&&Math.abs(t.y-2900)>300);s.things.push({f:n,x:290,x0:290,y:1090,w:40,h:20,move:0,ph:0},{f:u,x:350,x0:350,y:1110,w:66,h:26,move:0,ph:0})}""")
    pg.wait_for_timeout(500);pg.screenshot(path='z1.png')
    pg.evaluate("dig.s.y=2700");pg.wait_for_timeout(700);pg.screenshot(path='z2.png')
    pg.evaluate("""()=>{const s=dig.s,F=[...new Set(s.things.filter(t=>t.f).map(t=>t.f))];s.mode='up';for(const k of['nur','thu','schnitzel','cake','pretzel','pea','bacon','knuckle']){const f=F.find(f=>f.s===k);if(f)s.tail.push({f,x:s.x,y:s.y+9,px:s.x,py:s.y,safe:1,pop:0})}}""")
    pg.wait_for_timeout(900);pg.screenshot(path='z3.png')
    pg.evaluate("dig.s.y=60");pg.wait_for_function("dig.s.mode==='air'",timeout=20000);pg.evaluate("for(let i=1;i<9999;i++)clearInterval(i)")
    pg.wait_for_function("dig.s.air.some(a=>a.t>1.2)");pg.screenshot(path='z4.png')
    q=pg.evaluate("(()=>{const r=document.getElementById('c').getBoundingClientRect(),f=dig.s.air.filter(a=>a.t>0);const k=r.width/400;return [r.left+k*f.reduce((s,a)=>s+a.x,0)/f.length,r.top+k*f.reduce((s,a)=>s+a.y,0)/f.length]})()")
    pg.mouse.move(q[0]-110,q[1]);pg.mouse.down()
    for i in range(1,8):pg.mouse.move(q[0]-110+i*32,q[1])
    pg.wait_for_timeout(60);pg.mouse.up();pg.wait_for_timeout(700);pg.screenshot(path='z5.png')
    print(e[:4],pg.evaluate("new Promise(r=>{let n=0,t=performance.now();const f=()=>{n++;performance.now()-t<1000?requestAnimationFrame(f):r(n)};f()})"));b.close()
o=Image.new('RGB',(1380,1600))
for i in range(6):o.paste(Image.open(f'z{i}.png'),(i%3*460,i//3*800))
o.save('all.png')
