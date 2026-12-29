# 每项升级只影响自己：逐项升到顶，看哪些数变了；再存盘刷新，看还在不在
from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();e=[];g.on('pageerror',lambda x:e.append(str(x)));g.goto('file:///'+__import__('os').path.abspath('game.html').replace(chr(92),'/')+'');g.wait_for_timeout(2500)
    M="""()=>{const D=dig,S=(D.reset(),D.build(),D.s),o={};for(const k in D.BAL.升级)o[k]=D.stat(k);
      o.普通被发现=D.earshot(D.FOODS[0]);o.稀有被发现=D.earshot(D.FULL[7]);
      S.mode='down';S.things=[];S.gen.y=1e9;S.y=99.9*40;S.lv=0;S.speed=225;for(let i=0;i<30;i++){S.t+=1/120;D.update(1/120)}o.过一百米升温=+S.heat.toFixed(2);
      for(let i=0;i<700;i++)D.update(1/120);o.热了以后的速度=Math.round(S.speed);return o}"""
    base=g.evaluate(M);print('没升级',json.dumps(base,ensure_ascii=False))
    for k in list(g.evaluate("Object.keys(dig.BAL.升级)")):
        g.evaluate("k=>{dig.save.up={[k]:4}}",k);n=g.evaluate(M);print(k,'→ 变了:',{x:(base[x],n[x]) for x in base if base[x]!=n[x]})
    g.evaluate("()=>{dig.save.up={}}");g.evaluate("()=>{const i=document.querySelector('[data-up=blade]');i.value=3;i.dispatchEvent(new Event('input'))}");g.reload();g.wait_for_timeout(2000);print('存盘后刷新',g.evaluate("[dig.save.up,dig.stat('blade'),document.querySelector('[data-up=blade]').value]"));print('乱写等级不出错',g.evaluate("(()=>{dig.save.up={blade:99,noise:-3,stroke:'x'};return [dig.stat('blade'),dig.stat('noise'),dig.stat('stroke')]})()"),e);b.close()
