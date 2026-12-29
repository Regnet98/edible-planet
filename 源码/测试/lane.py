from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();g.goto('file:///'+__import__('os').path.abspath('game.html').replace(chr(92),'/')+'');g.wait_for_timeout(2500)
    r=g.evaluate("""()=>{const D=dig,o=[];for(let i=0;i<30;i++){D.save.seen=['豌豆','培根','纽伦堡香肠','图林根香肠','扭结面包','肉排','黑森林蛋糕'];D.save.deep=300;D.reset();D.build();const S=D.s;S.mode='down';let t=0,n=0;while(S.mode==='down'&&t<300){while(n<S.lanes.length-1&&S.lanes[n][0]<S.y-28)n++;D.aim(S.lanes[n][1]);S.stop=0;S.t+=1/120;D.update(1/120);t+=1/120}
      const f=S.things.filter(q=>q.f).length,h=S.things.filter(q=>q.hard).length;o.push([Math.round(S.y/40),Math.round(t),f,h,S.things.filter(q=>q.f&&!D.save.seen.includes(q.f.n)).length])}return o}""")
    print('照着空道走 [深度,秒,食材,厨具,没见过的]',r);b.close()
