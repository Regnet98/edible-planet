from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();g.goto('file:///'+__import__('os').path.abspath('game.html').replace(chr(92),'/')+'');g.wait_for_timeout(2500)
    r=g.evaluate("""()=>{const D=dig,o=[];for(let i=0;i<25;i++){D.save.seen=['豌豆','培根','纽伦堡香肠','图林根香肠','扭结面包','肉排','黑森林蛋糕'];D.save.deep=300;D.reset();D.build();const S=D.s;S.mode='down';S.gen.leg=1e9;S.things=S.things.filter(q=>!q.legend);let t=0,n=0;const T={};while(S.mode==='down'&&S.y<1500*40){for(const q of [100,300,600,900,1200,1500])if(!T[q]&&S.y>q*40-60)T[q]=[Math.round(t),Math.round(S.speed)];while(n<S.lanes.length-1&&S.lanes[n][0]<S.y-28)n++;D.aim(S.lanes[n][1]);S.stop=0;S.t+=1/120;D.update(1/120);t+=1/120}
      const f=S.things.filter(q=>q.f).length,h=S.things.filter(q=>q.hard).length;o.push([Math.round(S.y/40),Math.round(t),f,h,JSON.stringify(T),S.things.filter(q=>q.f&&!D.save.seen.includes(q.f.n)).length])}return o}""")
    print('到 1500 米的',sum(x[0]>=1499 for x in r),'/',len(r),'没见过的个数',set(x[5] for x in r));print(r[0]);b.close()
