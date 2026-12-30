# 餐厅：接单、再问一句、搭配、按铃、端菜、收钱、滑食材框、回去挖矿
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':460,'height':800});e=[];pg.on('pageerror',lambda x:e.append(str(x.stack)[:300]))
    pg.goto('file://'+__import__('os').path.abspath('game.html'));pg.wait_for_timeout(2300)
    r=pg.evaluate("(()=>{const r=document.getElementById('c').getBoundingClientRect();return [r.left,r.top,r.width/400]})()")
    tap=lambda x,y,w=250:(pg.mouse.click(r[0]+x*r[2],r[1]+y*r[2]),pg.wait_for_timeout(w))
    q=lambda s:pg.evaluate(s)
    q("dig.save.stock={'pea||':3,'bacon||':3,'nur||':2,'kraut||':2,'gurke||':2,'pretzel||':2,'cake|b|4242':1}");pg.click('#home',force=True);pg.wait_for_timeout(4500);assert q("dig.shop.line.length")==3
    tap(292,664);assert q("dig.shop.hint");tap(122,664,700);assert q("dig.shop.room===1&&dig.shop.take")
    tap(200,380);assert not q("!!dig.shop.cook"),'空盘子不能出菜'
    for x,y in((57,445),(57+53,587),(57,516),(57,516)): tap(x,y,500)
    assert q("dig.shop.plate.length")==3; n=q("dig.shop.stock.length")
    tap(40,384);assert q("dig.shop.plate.length")==0 and q("dig.shop.stock.length")==n+3
    tap(57,445,500);tap(57+53,587,500);tap(364,150);assert q("dig.shop.pot")=='炸';tap(198,658);assert q("dig.shop.spice")==0
    tap(200,380,2600);assert q("!!dig.shop.meal");tap(200,378,900);assert q("dig.shop.room===0&&!!dig.shop.ev")
    pg.wait_for_function("dig.shop.served===1",timeout=20000);print('coins',q("dig.shop.coins"),'know',q("JSON.stringify(dig.save?.know||{})"));pg.wait_for_timeout(4000);assert q("dig.shop.line.length")==3
    # 食材很多的时候能滑
    q("dig.shop.stock.push(...['培根','肉丸','肉排','纽伦堡香肠','图林根香肠','巨型猪肘'].flatMap(n=>[n]).map(n=>dig.FULL.find(f=>f.n===n)).flatMap(f=>[f,{...f,n:'最好的'+f.n,base:f}]))");tap(122,664,700);pg.mouse.move(r[0]+300*r[2],r[1]+445*r[2]);pg.mouse.down();pg.mouse.move(r[0]+150*r[2],r[1]+445*r[2],steps=6);pg.mouse.up();pg.wait_for_timeout(100);s_=q("dig.shop.scroll[0]");print('scroll',s_);assert s_>100
    # 同一道菜给同一个人两次，会嫌
    print(q("""(()=>{const F=dig.FULL,f=n=>F.find(x=>x.n===n),P=[{f:f('培根')},{f:f('酸菜球')}],c={want:dig.GUESTS[2].want[1]};const a=dig.judge(P,'煎',-1,c,[]),z=dig.judge(P,'煎',-1,c,[a.sig]);return [a.s,z.s,a.pay,z.pay,z.lines]})()"""))
    # 有名字的菜：记进菜谱、评分册，金币和食材都存下来
    q("dig.shop.plate=[];dig.shop.room=1;dig.shop.spice=-1;dig.shop.pot='煎';dig.shop.take=true");pg.wait_for_timeout(300);bac=q("dig.shop.stock.length");q("dig.shop.scroll={}");pg.wait_for_timeout(100)
    tap(57,445,400);tap(57,587,400);assert q("dig.shop.plate.map(p=>p.f.n).join()")=='培根,豌豆',q("dig.shop.plate.map(p=>p.f.n).join()")
    tap(200,380,2600);assert q("dig.shop.meal.r.fame")=='培根豌豆' and q("dig.shop.meal.fresh");g0=q("dig.shop.coins");tap(200,378,900);pg.wait_for_function("dig.shop.served===2",timeout=25000);print('菜谱',q("JSON.stringify(dig.save.cook)"),'评分',q("JSON.stringify(dig.save.rev)"));assert q("dig.save.gold")>g0 and q("Object.values(dig.save.stock).reduce((a,b)=>a+b)")==bac-2
    st=q("JSON.stringify(dig.save.stock)");pg.reload();pg.wait_for_timeout(2300);assert q("JSON.stringify(dig.save.stock)")==st and q("dig.save.gold")>0;q("dig.openShop()");pg.wait_for_timeout(4500)
    # 直接卖：普通的一下，传说要点两下
    q("dig.shop.room=1");pg.wait_for_timeout(500);tap(354,332);g1=q("dig.shop.coins");tap(57,445);assert q("dig.shop.coins")==g1+5
    q("dig.shop.scroll={}");n=[k for k in range(2)];g2=q("dig.shop.coins");leg=q("dig.shop.stock.find(f=>f.no)");tap(57,658);tap(57,658);print('传说卖',leg and (leg['n'],leg['v']),q("dig.shop.coins")-g2);assert q("dig.shop.coins")-g2==leg['v'];tap(354,332)
    # 从菜谱册放进盘子
    tap(39,80,900);pg.wait_for_function("dig.book.f>=1");q("dig.save.stock");i=q("dig.DISH.findIndex(d=>d[0]==='培根豌豆')");tap(43+90+(i%2)*150,74+104+i//2*134,500);assert q("dig.book.dish[0]")=='培根豌豆';tap(200,590,500);assert q("!dig.book&&dig.shop.plate.length===2&&dig.shop.pot==='炒'");tap(40,384)
    fps=q("()=>new Promise(r=>{let n=0,t=performance.now();const f=()=>{n++;performance.now()-t>2000?r(n/2):requestAnimationFrame(f)};f()})");print('fps',fps)
    tap(42,28,600);assert q("dig.shop.room")==0;tap(42,28,300);assert q("!dig.shop&&dig.lv.st")=='out';pg.wait_for_function("dig.lv.st==='pick'");tap(326,150);assert q("dig.lv.st")=='pick';tap(50,28,900);assert q("!!dig.shop");tap(42,28,300);pg.wait_for_function("dig.lv.st==='pick'");pg.wait_for_timeout(300);tap(200,318);assert q("dig.lv.st")=='fly';pg.wait_for_function("!dig.lv",timeout=9000);assert q("dig.s.mode")=='down'
    print('errors',e);b.close()
