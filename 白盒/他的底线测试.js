// 手牌：咸甜酸各 3 张，数字 1-9=味道多重=价钱。客人有底线 L：不超过就给钱，正好双倍，超过全没。三道，随时可结账
const r=(a,b)=>a+Math.floor(Math.random()*(b-a+1)),pk=a=>a[r(0,a.length-1)];
const W=[[3,5],[3,6],[4,7],[5,8],[6,9],[3,9]];
const face=(v,L)=>v===L?'正好':L-v<=2?'差不多':'淡',near=(h,x)=>h.slice().sort((a,b)=>Math.abs(a-x)-Math.abs(b-x)||a-b)[0];
const P={
 瞎点:(h)=>Math.random()<.15?null:pk(h),
 新手:(h,k)=>{const mid=(k.w[0]+k.w[1])/2;if(!k.n)return near(h,mid+r(-1,2));if(k.f==='淡')return near(h,k.v+r(1,4));return near(h,k.v+r(-1,2))},
 懂规则:(h,k)=>{const mid=Math.floor((k.w[0]+k.w[1])/2);if(!k.n){return near(h,mid-1)}if(k.hit){const o=h.filter(x=>x<=k.hit);return o.length?Math.max(...o):null}const top=k.f==='淡'?k.v+3:k.v+1,o=h.filter(x=>x<=top);return o.length?Math.max(...o):null},
 精算:(h,k,pot)=>{let b=0,c=null;for(const x of h){let e=0;for(const L of k.P)e+=x>L?-pot:x===L?2*x:x;if(e>b)b=e,c=x}return c}};
function day(f,T){const H=[0,1,2].map(()=>[r(1,9),r(1,9),r(1,9)]);let m=0,bad=0;const G=W.slice().sort(()=>Math.random()-.5).slice(0,T);for(const w of G){const L=r(w[0],w[1]),k={w,n:0,P:[]};for(let x=w[0];x<=w[1];x++)k.P.push(x);let pot=0;for(const t of[0,1,2].sort(()=>Math.random()-.5)){const h=H[t],v=f(h,k,pot);if(v===null){if(f===P.瞎点&&!k.n)continue;break}h.splice(h.indexOf(v),1);h.push(r(1,9));if(v>L){pot=0;bad++;break}const z=face(v,L);pot+=v===L?2*v:v;k.n++;k.v=v;k.f=z;if(z==='正好')k.hit=v;k.P=k.P.filter(x=>x>=v&&face(v,x)===z)}m+=pot}return{m,bad:bad/T}}
const N=20000;for(const T of[3,5]){const R={};for(const n in P)R[n]=Array.from({length:N},()=>day(P[n],T));console.log('客人',T);for(const n in R)console.log('  ',n,'平均',(R[n].reduce((a,x)=>a+x.m,0)/N*10).toFixed(0),'翻脸',(R[n].reduce((a,x)=>a+x.bad,0)/N*100).toFixed(0)+'%',[30,35,40,45,50,55,60,65,70].map(g=>g*10+':'+Math.round(R[n].filter(x=>x.m>=g).length/N*100)).join(' '))}
