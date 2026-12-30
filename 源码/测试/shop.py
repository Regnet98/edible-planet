# 餐厅：收银机点单、打小票、入座、换单子、抽屉、拖进四口锅、装盘按铃、吃、名字、五段故事、卖、菜谱、打烊、第二天、出门往上滑
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':460,'height':800});e=[];pg.on('pageerror',lambda x:e.append(str(x.stack)[:300]))
    pg.goto('file://'+__import__('os').path.abspath('game.html'));pg.wait_for_timeout(2300)
    r=pg.evaluate("(()=>{const r=document.getElementById('c').getBoundingClientRect();return [r.left,r.top,r.width/400]})()")
    X=lambda x,y:(r[0]+x*r[2],r[1]+y*r[2]); tap=lambda x,y,w=250:(pg.mouse.click(*X(x,y)),pg.wait_for_timeout(w)); q=lambda s,a=None:pg.evaluate(s,a)
    def drag(a,c,w=200): pg.mouse.move(*X(*a));pg.mouse.down();pg.mouse.move(*X((a[0]+c[0])/2,(a[1]+c[1])/2),steps=4);pg.mouse.move(*X(*c),steps=4);pg.mouse.up();pg.wait_for_timeout(w)
    ask=lambda:(pg.wait_for_function("dig.shop.front&&dig.shop.front.st==='ask'",timeout=15000),pg.wait_for_timeout(200),tap(236,625,300),tap(236,625,700))
    best=lambda:q("dig.shop.opts.reduce((a,o,i,L)=>o.s>L[a].s?i:a,0)")
    put=lambda:q("(()=>{const s=dig.shop,o=s.act.order;for(const f of o.F)dig.putIn(o.m,s.stock.splice(s.stock.findIndex(g=>g.n===f.n),1)[0],200,300);return o.m})()")
    PAN={k:v[:2] for k,v in q("dig.PAN").items()}; total=lambda:q("Object.values(dig.save.stock).reduce((a,b)=>a+b,0)")
    def eat(n,m):
        pg.wait_for_function(f"dig.shop.pots['{m}'].done",timeout=9000);tap(*PAN[m],1000);assert q("!!dig.shop.meal");tap(200,520,1100);assert q("dig.shop.room===0&&!!dig.shop.ev");pg.wait_for_function(f"dig.shop.served==={n}",timeout=60000)
    q("dig.save.stock={'pea||':5,'bacon||':5,'nur||':3,'kraut||':2,'gurke||':2,'pretzel||':2,'cake|b|4242':1,'roll||':3,'thu||':3}");pg.click('#home',force=True);pg.wait_for_timeout(2500)
    ask();assert q("dig.shop.opts.length")==3; tap(170,625);assert q("!!dig.shop.front"),'没选不能送'
    tap(236,502+best()*35,300);assert q("dig.shop.front.mood")=='happy' and q("!!dig.shop.say2");tap(170,625,400);assert q("dig.shop.wait.length===1&&!dig.shop.front")
    ask();tap(304,625,400);assert q("dig.shop.wait.length")==2 and q("!dig.shop.wait[1].order.F")
    tap(346,78,900);assert q("dig.shop.room")==1;tap(260,85);assert q("dig.shop.act===dig.shop.wait[1]");tap(170,85);assert q("dig.shop.act===dig.shop.wait[0]")
    # 抽屉：点开、换一格、合上；食材拖进锅、拖到另一口锅、拖出来放回去
    n=total();tap(67,540,500);assert q("dig.shop.open")==0;tap(33+66*2,660,400);assert q("dig.shop.open")==2;tap(200,606,300);assert q("dig.shop.open")==-1;tap(330,540,500);assert q("dig.shop.open")==2
    drag((136,538),PAN['蒸']);assert q("dig.shop.pots.蒸.P.map(p=>p.f.n).join()")=='豌豆',q("JSON.stringify(dig.shop.pots.蒸.P)")
    pg.wait_for_timeout(500);drag(PAN['蒸'],PAN['炸']);assert q("dig.shop.pots.炸.P.length")==1 and q("dig.shop.pots.蒸.P.length")==0
    drag((318,450),PAN['炸']);assert q("dig.shop.pots.炸.sp")==3
    pg.wait_for_timeout(500);drag(PAN['炸'],(200,560));assert q("dig.shop.pots.炸.P.length")==0 and q("dig.shop.pots.炸.sp")==-1 and total()==n
    for i in range(4): drag((136,538),PAN['煎'],350)
    assert q("dig.shop.pots.煎.P.length")==3,'一口锅最多三样'; assert total()==n
    q("(()=>{const o=dig.shop.pots.煎;dig.shop.stock.push(...o.P.splice(0).map(p=>p.f))})()")
    # 四口锅同时做
    q("for(const m of ['煎','炒','炸','蒸'])dig.putIn(m,dig.shop.stock.splice(dig.shop.stock.findIndex(f=>f.n==='培根'||f.n==='豌豆'),1)[0],200,300)");pg.wait_for_function("Object.values(dig.shop.pots).every(o=>o.done)",timeout=9000);assert total()==n
    q("for(const o of Object.values(dig.shop.pots)){dig.shop.stock.push(...o.P.splice(0).map(p=>p.f));o.done=false;o.t=0}")
    who=q("dig.shop.act.P.n");m=put();eat(1,m);print(who,q("[dig.shop.coins,JSON.stringify(dig.save.tale),JSON.stringify(dig.save.named),dig.nm({who:0})]"));pg.wait_for_timeout(800);assert q("dig.save.gold")>0
    # 第五段故事：要那道当年没吃完的；别的菜不讲
    for s_,want,no in(('oma','roll','pea'),('boss','thu','pea')):
        for k,exp in((no,4),(want,5)):
            sv=q("dig.shop.served");q("""([s_,k])=>{const q=dig.shop,i=dig.GUESTS.findIndex(g=>g.s===s_);q.ev=null;q.front=null;q.wait=[];q.act=null;q.folk=[];q.opts=null;q.meal=null;q.room=0;dig.save.tale[s_]=4;delete (dig.save.last||{})[s_];q.queue=[i];q.next=0}""",[s_,k])
            ask();tap(304,625,400);q("k=>{const s=dig.shop,i=s.stock.findIndex(f=>(f.base||f).s===k);dig.putIn('煎',s.stock.splice(i,1)[0],200,300);s.room=1}",k);pg.wait_for_timeout(500);eat(sv+1,'煎');assert q(f"dig.save.tale.{s_}")==exp,(s_,k,q("dig.save.tale"))
    assert q("dig.save.named.oma&&dig.save.named.boss");print('五段故事都讲完了，名字',q("[0,4].map(w=>dig.nm({who:w}))"))
    # 卖：普通一下，传说两下
    q("dig.shop.room=1;dig.shop.open=-1;dig.shop.scroll={}");pg.wait_for_timeout(500);tap(367,470,500);assert q("dig.shop.sell&&dig.shop.open===0");g1=q("dig.shop.coins");tap(136,538);print('卖',q("dig.shop.coins")-g1);assert q("dig.shop.coins")>g1
    leg=q("dig.shop.stock.find(f=>f.no)||null")
    if leg: q("dig.shop.stock.splice(0,1e9,dig.shop.stock.find(f=>f.no))");tap(33+66*4,660,500);g2=q("dig.shop.coins");tap(200,538);tap(200,538);assert q("dig.shop.coins")-g2==leg['v']
    tap(367,470)
    # 菜谱册放进锅里
    q("dig.shop.stock.push(...['培根','豌豆','酸菜球'].map(n=>dig.FULL.find(f=>f.n===n)))");q("dig.save.cook={'培根豌豆':{n:1,best:90,pay:20}}");tap(367,441,900);pg.wait_for_function("dig.book&&dig.book.f>=1");i=q("dig.DISH.findIndex(d=>d[0]==='培根豌豆')");tap(43+90+(i%2)*150,74+104+i//2*134,500);assert q("dig.book.dish[0]")=='培根豌豆';tap(200,590,500);assert q("!dig.book&&dig.shop.pots.炒.P.length===2")
    # 打烊、第二天、存档
    tap(52,27,700);assert q("dig.shop.room")==0;q("(()=>{const q=dig.shop;q.queue=[];q.front=null;q.wait=[];q.act=null;q.folk=[];q.ev=null})()");pg.wait_for_function("dig.shop.over>1");d=q("dig.save.day.n");pg.wait_for_timeout(300);tap(286,420,400);assert q("dig.save.day.n")==d+1 and q("dig.shop.over")<.6
    T=q("JSON.stringify([dig.save.tale,dig.save.day.n,dig.save.stock])");pg.reload();pg.wait_for_timeout(2300);assert q("JSON.stringify([dig.save.tale,dig.save.day.n,dig.save.stock])")==T;q("dig.openShop()");pg.wait_for_timeout(1500)
    # 没有食材
    q("dig.shop.stock=[]");ask();assert q("dig.shop.opts.length")==0;tap(236,625,500);assert q("!dig.shop.front")
    print('fps',q("()=>new Promise(r=>{let n=0,t=performance.now();const f=()=>{n++;performance.now()-t>2000?r(n/2):requestAnimationFrame(f)};f()})"))
    # 出门：先看到餐厅，点餐厅回去；往上滑到星空，往下滑回来
    tap(52,27,300);assert q("!dig.shop&&dig.lv.st")=='out';pg.wait_for_function("dig.lv.st==='yard'");pg.wait_for_timeout(300);tap(200,450,900);assert q("!!dig.shop");tap(52,27,300);pg.wait_for_function("dig.lv.st==='yard'");pg.wait_for_timeout(300)
    drag((200,600),(200,480));pg.wait_for_function("dig.lv.st==='pick'");pg.wait_for_timeout(300);tap(200,120);assert q("dig.lv.st")=='pick';drag((200,300),(200,420));assert q("dig.lv.st")=='yard';pg.wait_for_timeout(1500);assert q("dig.lv.st==='yard'&&dig.lv.p<.05");pg.keyboard.press('ArrowUp');pg.wait_for_function("dig.lv.st==='pick'");pg.wait_for_timeout(300)
    tap(108,350);pg.wait_for_function("dig.lv.st==='fly'");assert q('dig.planet')=='pot';pg.wait_for_function("!dig.lv",timeout=9000);assert q("dig.s.mode")=='down'
    print('errors',e);b.close()
