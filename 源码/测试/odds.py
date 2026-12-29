# 真实地图里各深度出什么
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();e=[];g.on('pageerror',lambda x:e.append(str(x)));g.goto('file:///'+__import__('os').path.abspath('game.html').replace(chr(92),'/')+'');g.wait_for_timeout(2500)
    r=g.evaluate("""()=>{const D=dig,run=(seen,n)=>{const A={},none={},boss=[];for(let i=0;i<n;i++){D.save.seen=seen;D.save.deep=300;D.reset();D.build();const S=D.s;S.x=-999;S.mode='down';for(let y=0;y<820*40;y+=1200){S.y=y;S.mode='down';S.speed=0;D.update(1e-6)}
      let c=0;for(const t of S.things)if(t.f){const z=Math.floor(t.y/4000)*100;A[z]=A[z]||{};const nm=(t.f.base||t.f).n;A[z][nm]=(A[z][nm]||0)+1/n;if(nm==='巨型猪肘'){if(t.y<450*40)c++;boss.push(Math.round(t.y/40))}}none[c]=(none[c]||0)+1}return [A,none,boss.slice(0,12)]};
      const all=D.FULL.map(f=>f.n);return [run(all,300),run(all.slice(0,3),100)]}""")
    N=['豌豆','培根','纽伦堡香肠','图林根香肠','扭结面包','肉排','黑森林蛋糕','巨型猪肘'];print('百分比',' '.join(x[:2] for x in N),'| 个数')
    for z,v in r[0][0].items(): t=sum(v.values());print(z,[round(v.get(n,0)/t*100,1) for n in N],round(t,1),'肘子',round(v.get(N[7],0),2))
    print('450 米以内碰到几个肘子（300 局）',r[0][1]);print('没抓过的人（100 局）450 米以内',r[1][1],'位置',r[1][2],e);b.close()
