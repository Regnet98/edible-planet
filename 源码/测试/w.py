from playwright.sync_api import sync_playwright
from PIL import Image
ALL="['豌豆','培根','纽伦堡香肠','图林根香肠','扭结面包','肉排','黑森林蛋糕','巨型猪肘']"
SET="""(row)=>{const s=dig.s,F={};s.things.forEach(t=>t.f&&(F[t.f.s]=t.f));s.things=[];s.y=row;s.x=200;s.speed=0;
 [['pea',110,40],['schnitzel',290,30],['cake',80,130],['thu',320,120],['pretzel',130,190],['bacon',290,200],['nur',60,230],['knuckle',200,420]].forEach(([k,x,y])=>s.things.push({f:F[k],x,x0:x,y:row+y,w:F[k].w,h:F[k].h,move:0,ph:0}))}"""
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':460,'height':800});e=[]
    pg.on('pageerror',lambda x:e.append(str(x)))
    U='file:///'+__import__('os').path.abspath('game.html').replace(chr(92),'/')+'';pg.goto(U);pg.wait_for_timeout(2000)
    pg.click('#go');pg.evaluate("dig.s.y=1500");pg.evaluate(SET,1500);pg.wait_for_timeout(330);pg.screenshot(path='w0.png')
    pg.evaluate("localStorage.setItem('dig-v2',JSON.stringify({seen:%s,best:0}))"%ALL);pg.reload();pg.wait_for_timeout(2000)
    pg.click('#go');pg.evaluate(SET,1500);pg.wait_for_timeout(330);pg.screenshot(path='w1.png')
    # 12 节尾巴，左右猛甩
    pg.evaluate("""()=>{const s=dig.s,F=[...new Set(s.things.filter(t=>t.f).map(t=>t.f))].filter(f=>f.s!=='knuckle');s.things=[];s.mode='up';s.y=3000;for(let i=0;i<12;i++)s.tail.unshift({f:F[i%7],x:s.x,y:s.y+30,tilt:0,safe:1,pop:0});
      window.lg=[];window.iv=setInterval(()=>{dig.aim((Math.floor(performance.now()/420)%2)?60:340);const T=dig.s.tail;let m=1e9;for(let i=1;i<T.length;i++)m=Math.min(m,Math.hypot(T[i].x-T[i-1].x,T[i].y-T[i-1].y));lg.push(m)},50)}""")
    pg.wait_for_timeout(2300);pg.screenshot(path='w2.png');pg.wait_for_timeout(200);pg.screenshot(path='w3.png')
    print(e[:3],'min gap after settle',round(min(pg.evaluate("lg.slice(12)")),1));pg.evaluate("clearInterval(iv)");pg.evaluate("dig.s.y=40")
    pg.wait_for_function("dig.s.mode==='air'",timeout=9000);pg.wait_for_function("dig.s.mode==='end'",timeout=20000);print(pg.evaluate("dig.s.missed"));b.close()
o=Image.new('RGB',(1840,800))
for i in range(4):o.paste(Image.open(f'w{i}.png'),(i*460,0))
o.save('all.png')
