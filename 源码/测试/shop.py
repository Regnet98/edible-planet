# 餐厅：接单、再问一句、搭配、按铃、端菜、收钱、滑食材框、回去挖矿
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':460,'height':800});e=[];pg.on('pageerror',lambda x:e.append(str(x.stack)[:300]))
    pg.goto('file://'+__import__('os').path.abspath('game.html'));pg.wait_for_timeout(2300)
    r=pg.evaluate("(()=>{const r=document.getElementById('c').getBoundingClientRect();return [r.left,r.top,r.width/400]})()")
    tap=lambda x,y,w=250:(pg.mouse.click(r[0]+x*r[2],r[1]+y*r[2]),pg.wait_for_timeout(w))
    q=lambda s:pg.evaluate(s)
    pg.click('#home',force=True);pg.wait_for_timeout(4500);assert q("dig.shop.line.length")==3
    tap(292,664);assert q("dig.shop.hint");tap(122,664,700);assert q("dig.shop.room===1&&dig.shop.take")
    tap(200,380);assert not q("!!dig.shop.cook"),'空盘子不能出菜'
    for x,y in((57,445),(57+53,587),(57,516),(57,516)): tap(x,y,500)
    assert q("dig.shop.plate.length")==3; n=q("dig.shop.stock.length")
    tap(40,384);assert q("dig.shop.plate.length")==0 and q("dig.shop.stock.length")==n+3
    tap(57,445,500);tap(57+53,587,500);tap(364,150);assert q("dig.shop.pot")=='炸';tap(198,658);assert q("dig.shop.spice")==0
    tap(200,380,2600);assert q("!!dig.shop.meal");tap(200,378,900);assert q("dig.shop.room===0&&!!dig.shop.ev")
    pg.wait_for_function("dig.shop.served===1",timeout=20000);print('coins',q("dig.shop.coins"),'know',q("JSON.stringify(dig.save?.know||{})"));pg.wait_for_timeout(4000);assert q("dig.shop.line.length")==3
    # 食材很多的时候能滑
    q("dig.shop.stock.push(...['培根','肉丸','肉排'].map(n=>dig.FULL.find(f=>f.n===n)).map(f=>({...f,n:'最好的'+f.n,base:f})))");tap(122,664,700);pg.mouse.move(r[0]+300*r[2],r[1]+445*r[2]);pg.mouse.down();pg.mouse.move(r[0]+150*r[2],r[1]+445*r[2],steps=6);pg.mouse.up();pg.wait_for_timeout(100);s_=q("dig.shop.scroll[0]");print('scroll',s_);assert s_>100
    # 同一道菜给同一个人两次，会嫌
    print(q("""(()=>{const F=dig.FULL,f=n=>F.find(x=>x.n===n),P=[{f:f('培根')},{f:f('酸菜球')}],c={want:dig.GUESTS[2].want[1]};const a=dig.judge(P,'煎',-1,c,[]),z=dig.judge(P,'煎',-1,c,[a.sig]);return [a.s,z.s,a.pay,z.pay,z.lines]})()"""))
    fps=q("()=>new Promise(r=>{let n=0,t=performance.now();const f=()=>{n++;performance.now()-t>2000?r(n/2):requestAnimationFrame(f)};f()})");print('fps',fps)
    tap(42,28,600);assert q("dig.shop.room")==0;tap(50,28,800);assert q("!dig.shop&&dig.s.mode")=='down'
    print('errors',e);b.close()
