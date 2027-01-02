const fs=require('fs');fs.writeFileSync('/tmp/yb.js',fs.readFileSync(__dirname+'/一把端上去.html','utf8').match(/<script>([\s\S]*)<\/script>/)[1]);const W=require('/tmp/yb.js'),{rnd,shuffle}=W;
const subs=l=>{let o=[[]];for(const c of l)o=o.concat(o.map(x=>[...x,c]));return o.filter(x=>x.length)},sum=a=>a.reduce((x,c)=>x+c.v,0),up=a=>a.slice().sort((x,y)=>x.v-y.v);
const near=(h,x)=>subs(h).sort((a,b)=>Math.abs(sum(a)-x)-Math.abs(sum(b)-x)||b.length-a.length)[0];
const P={瞎点:h=>shuffle(h.slice()).slice(0,rnd(1,h.length)),
 新手:(h,g,K,H,l)=>up(near(h,(g.lo+g.hi)/2+rnd(-2,2)+(l==='远'?1:l==='超'?-1:0))),
 胆小:(h,g)=>{const o=subs(h).filter(x=>sum(x)<=g.lo);return up(o.length?o.sort((a,b)=>sum(b)-sum(a)||b.length-a.length)[0]:[up(h)[0]])},
 全端:h=>up(h),
 懂规则:(h,g,K)=>up(near(h,K[Math.floor((K.length-1)/2)])),
 精算:(h,g,K,H)=>{let b=-1,c;for(const s of subs(h)){const p=up(s);let e=0;for(const L of K)e+=W.eat(p,L,H).m;if(e>b)b=e,c=p}return c}};
function day(f){let h=[],H=[],m=0,hit=0,over=0,each=[];for(const u of shuffle(W.GUEST.slice()).slice(0,5)){const g=W.newGuest(u,H);let K=[];for(let x=g.lo;x<=g.hi;x++)K.push(x);let l='',pot=0;for(const t of shuffle([0,1,2])){while(h.length<W.handSize(H))h.push(W.card());const mine=h.filter(c=>c.t===t);if(!mine.length)continue;const p=f(mine.slice(0,9),g,K,H,l),r=W.eat(p,g.L,H);const gone=r.over?p.slice(0,r.S.indexOf(-1)):p;h=h.filter(c=>!gone.includes(c));K=W.learn(K,r,p);if(!K.length)K=[g.L];l=r.f;pot+=r.m;hit+=r.hit;over+=r.over}m+=pot;each.push(pot);H.push(shuffle(Object.keys(W.HELP).filter(x=>!H.includes(x)))[0])}return{m,hit,over,each}}
const N=1200,R={};for(const n in P)R[n]=Array.from({length:N},()=>day(P[n]));const q=R.新手.map(x=>x.m).sort((a,b)=>a-b);console.log('新手中位',q[N/2]);const C=[550,600,650,700,750,800,900,1000,1100,1200,1400,1800];
for(const n in R){const a=R[n];console.log(n,'平均',Math.round(a.reduce((x,y)=>x+y.m,0)/N),'压线',(a.reduce((x,y)=>x+y.hit,0)/N/15*100).toFixed(0)+'%','超',(a.reduce((x,y)=>x+y.over,0)/N/15*100).toFixed(0)+'%','每桌',[0,1,2,3,4].map(i=>Math.round(a.reduce((x,y)=>x+y.each[i],0)/N)).join('→'),'|',C.map(g=>g+':'+Math.round(a.filter(x=>x.m>=g).length/N*100)).join(' '))}
