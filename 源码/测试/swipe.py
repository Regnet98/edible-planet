# 一笔能划到几成：随手一条直线、随手一圈、瞄准的一圈；第几局有没有新食材
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();e=[];g.on('pageerror',lambda x:e.append(str(x)));g.goto('file:///'+__import__('os').path.abspath('game.html').replace(chr(92),'/')+'');g.wait_for_timeout(2500)
    print(g.evaluate("""()=>{const D=dig,out=[];const cv=document.getElementById('c'),R=cv.getBoundingClientRect();const ev=(t,x,y)=>cv.dispatchEvent(new PointerEvent(t,{clientX:R.left+x/400*R.width,clientY:R.top+y/700*R.height,pointerId:1,bubbles:true}));
     cv.setPointerCapture=()=>{};
     for(const n of [4,8,14,22,35])for(const kind of ['直线','随手圈','瞄准圈']){let hit=0,all=0,full=0;const N=40;for(let r=0;r<N;r++){D.reset();D.build();const S=D.s;S.mode='up';S.y=-1;S.x=200;S.things=[];S.gen.y=1e9;S.tail=Array.from({length:n},()=>({f:D.FULL[Math.floor(Math.random()*7)],x:200,y:50,tilt:0,safe:1,pop:0}));
       let t=0;const st=()=>{S.t+=1/120;D.update(1/120);t+=1/120};while(S.mode!=='air')st();
       while(!S.air.length||!S.air.every(a=>a.t>1.15))st();
       const cx=S.air.reduce((s,a)=>s+a.x,0)/n,cy=S.air.reduce((s,a)=>s+a.y,0)/n,mx=Math.max(...S.air.map(a=>Math.abs(a.x-cx))),my=Math.max(...S.air.map(a=>Math.abs(a.y-cy))),z=kind==='随手圈'?18:5;
       const pts=[],q=[(Math.random()-.5)*2*z,(Math.random()-.5)*2*z],jx=1+(Math.random()-.5)*(kind==='随手圈'?.4:.1);
       if(kind==='直线')for(let i=0;i<=40;i++)pts.push([cx-140+7*i+q[0],cy+q[1]+(i-20)*2]);else for(let i=0;i<=60;i++){const a=i/60*6.6,k=.76;pts.push([cx+q[0]+Math.cos(a)*mx*k*jx,cy+q[1]+Math.sin(a)*my*k*jx])}
       ev('pointerdown',...pts[0]);const T=.33;for(let i=1;i<pts.length;i++){ev('pointermove',...pts[i]);const m=Math.max(1,Math.round(T/pts.length*120));for(let j=0;j<m;j++)if((i+j)%1===0)st()}
       ev('pointerup',...pts[pts.length-1]);for(let i=0;i<3;i++)st();hit+=S.got.length;all+=n;full+=S.got.length===n}
      out.push(n+'个 '+kind+' '+Math.round(100*hit/all)+'% 全中 '+Math.round(100*full/N)+'%')}return out.join('\\n')}"""))
    print(g.evaluate("""()=>{const D=dig,o=[];for(const [a,b] of [[25,60],[60,120],[150,300]]){let ok=0,tot=0,until=[];for(let r=0;r<60;r++){D.save.seen=['豌豆','培根'];D.save.recent=[];let k=0;while(D.save.seen.length<20&&k<60){k++;const depth=a+Math.random()*(b-a);D.reset();D.build();const S=D.s;S.mode='down';S.y=depth*40;D.aim(200);D.update(1/120);const now=new Set(S.things.filter(q=>q.f&&q.y<depth*40&&!D.save.seen.includes(q.f.n)).map(q=>q.f.n));if(D.save.seen.length<18){tot++;ok+=now.size>0}for(const n of now)if(Math.random()<.7)D.save.seen.push(n);D.save.recent=[...D.save.recent,depth].slice(-3)}until.push(D.save.seen.length+'/'+k)}o.push([a+'-'+b+'米','碰得到新食材的局',Math.round(100*ok/tot)+'%',until.slice(0,4)])}return o}"""),e[:3]);b.close()
