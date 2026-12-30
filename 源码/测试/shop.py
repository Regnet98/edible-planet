# 餐厅：客人进门、点餐机、送单、入座、换单子、做菜、吃、讲故事、收钱、卖、菜谱、打烊、第二天、出门
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':460,'height':800});e=[];pg.on('pageerror',lambda x:e.append(str(x.stack)[:300]))
    pg.goto('file://'+__import__('os').path.abspath('game.html'));pg.wait_for_timeout(2300)
    r=pg.evaluate("(()=>{const r=document.getElementById('c').getBoundingClientRect();return [r.left,r.top,r.width/400]})()")
    tap=lambda x,y,w=250:(pg.mouse.click(r[0]+x*r[2],r[1]+y*r[2]),pg.wait_for_timeout(w)); q=lambda s,a=None:pg.evaluate(s,a)
    ask=lambda:(pg.wait_for_function("dig.shop.front&&dig.shop.front.st==='ask'",timeout=15000),pg.wait_for_timeout(200),tap(265,646,300),tap(265,646,700))
    best=lambda:q("dig.shop.opts.reduce((a,o,i,L)=>o.s>L[a].s?i:a,0)")
    def put(): q("(()=>{const s=dig.shop,o=s.act.order;s.plate=o.F.map(f=>({f:s.stock.splice(s.stock.findIndex(g=>g.n===f.n),1)[0],t:0,x:200,y:412}));s.pot=o.m})()")
    def eat(n):
        tap(200,380,2600);assert q("!!dig.shop.meal");tap(200,378,900);assert q("dig.shop.room===0&&!!dig.shop.ev");pg.wait_for_function(f"dig.shop.served==={n}",timeout=60000)
    q("dig.save.stock={'pea||':5,'bacon||':5,'nur||':3,'kraut||':2,'gurke||':2,'pretzel||':2,'cake|b|4242':1,'roll||':3,'thu||':3}");pg.click('#home',force=True);pg.wait_for_timeout(2500)
    ask();assert q("dig.shop.opts.length")==3; tap(200,663);assert q("!!dig.shop.front"),'没选不能送'
    i=best();tap(240,536+i*39,300);assert q("dig.shop.front.mood")=='happy' and q("!!dig.shop.say2");tap(200,663,400);assert q("dig.shop.wait.length===1&&!dig.shop.front")
    ask();tap(326,663,400);assert q("dig.shop.wait.length")==2 and q("!dig.shop.wait[1].order.F")
    tap(362,78,700);assert q("dig.shop.room")==1;tap(260,85);assert q("dig.shop.act===dig.shop.wait[1]");tap(170,85);assert q("dig.shop.act===dig.shop.wait[0]")
    tap(200,380);assert not q("!!dig.shop.cook"),'空盘子不能出菜'
    n=q("dig.shop.stock.length");tap(57,445,500);tap(57,587,500);assert q("dig.shop.plate.length")==2;tap(40,384);assert q("dig.shop.plate.length")==0 and q("dig.shop.stock.length")==n
    tap(364,150);assert q("dig.shop.pot")=='炸'
    who=q("dig.shop.act.P.n");put();pg.wait_for_timeout(100);eat(1);print(who,q("[dig.shop.coins,JSON.stringify(dig.save.tale),JSON.stringify(dig.save.last)]"));assert q("Object.values(dig.save.tale).some(v=>v===1)") or q("dig.shop.coins")>0
    pg.wait_for_timeout(800);assert q("dig.save.gold")>0
    # 第五段故事：要那道当年没吃完的；别的菜不讲
    for s_,want,no in(('oma','roll','pea'),('boss','thu','pea')):
        for k,exp in((no,4),(want,5)):
            sv=q(f"dig.shop.served");q("""([s_,k])=>{const q=dig.shop,i=dig.GUESTS.findIndex(g=>g.s===s_);q.ev=null;q.front=null;q.wait=[];q.act=null;q.folk=[];q.opts=null;q.cook=null;q.meal=null;q.plate=[];q.room=0;dig.save.tale[s_]=4;delete (dig.save.last||{})[s_];q.queue=[i];q.next=0}""",[s_,k])
            ask();q("dig.shop.pick=-1");tap(326,663,400);q("k=>{const s=dig.shop,i=s.stock.findIndex(f=>(f.base||f).s===k);s.plate=[{f:s.stock.splice(i,1)[0],t:0,x:200,y:412}];s.pot='煎';s.room=1}",k);pg.wait_for_timeout(500);eat(sv+1);assert q(f"dig.save.tale.{s_}")==exp,(s_,k,q("dig.save.tale"))
    print('五段故事都讲完了')
    # 卖：普通一下，传说两下
    q("dig.shop.room=1;dig.shop.scroll={}");pg.wait_for_timeout(500);tap(354,332);g1=q("dig.shop.coins");tap(57,445);assert q("dig.shop.coins")==g1+5
    leg=q("dig.shop.stock.find(f=>f.no)")
    if leg: q("dig.shop.stock.splice(0,1e9,dig.shop.stock.find(f=>f.no))");pg.wait_for_timeout(100);g2=q("dig.shop.coins");tap(57,658);tap(57,658);assert q("dig.shop.coins")-g2==leg['v']
    tap(354,332)
    # 菜谱册放进盘子
    q("dig.shop.stock.push(...['培根','豌豆','酸菜球'].map(n=>dig.FULL.find(f=>f.n===n)))");q("dig.save.cook={'培根豌豆':{n:1,best:90,pay:20}}");tap(37,326,900);pg.wait_for_function("dig.book&&dig.book.f>=1");i=q("dig.DISH.findIndex(d=>d[0]==='培根豌豆')");tap(43+90+(i%2)*150,74+104+i//2*134,500);assert q("dig.book.dish[0]")=='培根豌豆';tap(200,590,500);assert q("!dig.book&&dig.shop.plate.length===2");tap(40,384)
    # 打烊、第二天、存档
    tap(42,28,600);assert q("dig.shop.room")==0;q("(()=>{const q=dig.shop;q.queue=[];q.front=null;q.wait=[];q.act=null;q.folk=[];q.ev=null})()");pg.wait_for_function("dig.shop.over>1");d=q("dig.save.day.n");pg.wait_for_timeout(300);tap(286,420,400);assert q("dig.save.day.n")==d+1 and q("dig.shop.over")<.6
    T=q("JSON.stringify([dig.save.tale,dig.save.day.n])");pg.reload();pg.wait_for_timeout(2300);assert q("JSON.stringify([dig.save.tale,dig.save.day.n])")==T;q("dig.openShop()");pg.wait_for_timeout(1500)
    # 没有食材
    q("dig.shop.stock=[]");ask();assert q("dig.shop.opts.length")==0;tap(265,650,500);assert q("!dig.shop.front")
    print('fps',q("()=>new Promise(r=>{let n=0,t=performance.now();const f=()=>{n++;performance.now()-t>2000?r(n/2):requestAnimationFrame(f)};f()})"))
    tap(42,28,300);assert q("!dig.shop&&dig.lv.st")=='out';pg.wait_for_function("dig.lv.st==='pick'");tap(326,150);assert q("dig.lv.st")=='pick';tap(50,28,900);assert q("!!dig.shop");tap(42,28,300);pg.wait_for_function("dig.lv.st==='pick'");pg.wait_for_timeout(300);tap(200,318);assert q("dig.lv.st")=='fly';pg.wait_for_function("!dig.lv",timeout=9000);assert q("dig.s.mode")=='down'
    print('errors',e);b.close()
