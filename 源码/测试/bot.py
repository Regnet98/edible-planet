# 机器人试玩：不同反应速度，看一局多长
from playwright.sync_api import sync_playwright
import sys
JS="""(o)=>{const D=dig,res=[];for(let r=0;r<o.n;r++){D.save.seen=o.seen;D.save.deep=o.deep;D.reset();D.build();const S=D.s;S.mode='down';let t=0,think=0,aim=200,wait=[];S.x=200;
 const dt=1/120;while((S.mode==='down'||S.mode==='up')&&t<600){
  if((think-=dt)<=0){think=o.react*(.7+Math.random()*.6);const dn=S.mode==='down',dir=dn?1:-1;let best=S.x,bs=1e9;
   for(let x=16;x<=384;x+=8){let c=Math.abs(x-S.x)*.12;for(const q of S.things){if(q.gone)continue;const dy=(q.y-S.y)*dir;if(dy<-20||dy>o.look)continue;if(q.hard==='pot'&&dn){if(Math.abs(q.x-x)<40)c+=8;continue}if(q.beer){if(dn&&Math.abs(q.x-x)<30)c-=20;continue}if(!dn&&!q.hard){const tt=Math.max(0,dy)/300,xx=S.x+Math.sign(x-S.x)*Math.min(Math.abs(x-S.x),tt*330);if(Math.abs(q.x-xx)<34)c-=60*Math.exp(-Math.max(0,dy)/110);continue}
     let lo=q.x-q.w/2,hi=q.x+q.w/2;if(q.hard==='pin'){lo=q.x0-q.move-12;hi=q.x0+q.move+12}if(q.hard==='fork'){lo=q.side<0?0:400-q.reach;hi=q.side<0?q.reach:400}if(!q.hard&&q.move){lo-=20;hi+=20}
     const tt=Math.max(0,dy-14)/Math.max(200,S.speed),xx=S.x+Math.sign(x-S.x)*Math.min(Math.abs(x-S.x),Math.max(0,tt-.05)*330),gap=Math.max(lo-xx,xx-hi);const m=o.margin;if(gap<m)c+=(m-gap+6)*30*Math.exp(-Math.max(0,dy)/110)}
    if(c<bs){bs=c;best=x}}
   wait.push([t+o.lag,best+(Math.random()-.5)*2*o.noise])}
  while(wait.length&&wait[0][0]<=t)aim=wait.shift()[1];
  if(Math.random()<o.lapse*dt)think=.5+Math.random()*.7;
  D.aim(aim);S.stop=0;S.t+=dt;{const was=S.mode,b4=S.things.filter(q=>Math.abs(q.y-S.y)<120).map(q=>[q.hard||'食材',Math.round(q.x-S.x),Math.round(q.y-S.y),Math.round(q.w)]);D.update(dt);if(was==='down'&&S.mode==='up')o.kill=[Math.round(S.y/40),Math.round(S.x),Math.round(aim),b4.filter(q=>Math.abs(q[1])<(q[3]+30)/2&&Math.abs(q[2])<60)[0]]}t+=dt;if(t>1&&!S.path.length)break}
 const n=S.waves.reduce((a,w)=>a+w.length,0);res.push([t+Math.max(1,S.waves.length)*2.9+1,S.deepest/40,n,S.waves.length,o.kill])}
 return res}"""
P=dict(新手=dict(react=.30,lag=.24,look=300,noise=26,margin=20,lapse=.16),熟练=dict(react=.17,lag=.17,look=430,noise=12,margin=22,lapse=.035),高手=dict(react=.10,lag=.12,look=500,noise=6,margin=24,lapse=.008))
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();e=[];g.on('pageerror',lambda x:e.append(str(x)));g.goto('file:///'+__import__('os').path.abspath('game.html').replace(chr(92),'/')+'');g.wait_for_timeout(2500)
    for k,v in P.items():
        r=g.evaluate(JS,{**v,'n':40,'seen':['豌豆','培根'] if k=='新手' else ['豌豆','培根','纽伦堡香肠','图林根香肠','扭结面包','肉排','黑森林蛋糕','巨型猪肘'],'deep':0 if k=='新手' else 300})
        for i,n in enumerate(('时长秒','深度米','食材','波')): a=sorted(x[i] for x in r); print(k,n,'一成',round(a[4]),'中位',round(a[20]),'九成',round(a[36]),end=' | ')
        print();from collections import Counter;print('  撞到',Counter((x[4][3] or ['?'])[0] for x in r if x[4]).most_common(), [x[4] for x in r if x[4]][:5])
    print(e[:3]);b.close()
