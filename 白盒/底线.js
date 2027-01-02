// 每位客人心里有一条底线 L（3-9）。三道：咸、甜、酸。你从 3 张里挑 1 张，数字=重口味=钱；超过底线就翻脸。正好=双倍。端完看脸色
const r=(a,b)=>a+Math.floor(Math.random()*(b-a+1)),pk=a=>a[r(0,a.length-1)];
const near=(h,x)=>h.slice().sort((a,b)=>Math.abs(a-x)-Math.abs(b-x)||a-b)[0],under=(h,x)=>{const o=h.filter(c=>c<=x);return o.length?Math.max(...o):Math.min(...h)};
const S={乱端:h=>pk(h),总端最小:h=>Math.min(...h),总端最大:h=>Math.max(...h),总端中间:h=>near(h,5),
 看脸色:(h,k)=>{if(!k.n)return near(h,4);if(k.hit)return under(h,k.hit);return k.face==='淡'?near(h,k.v+3):under(h,k.v+1)},
 精算:(h,k,pot)=>{let b=-1e9,c;for(const x of h){let e=0;for(const L of k.P)e+=x>L?(MODE==='全没'?-pot:0):x===L?2*x:x;if(e>b)b=e,c=x}return c}};
let MODE;const face=(v,L)=>v===L?'正好':L-v<=2?'差不多':'淡';
function table(f){const L=r(3,9),k={n:0,P:[3,4,5,6,7,8,9]};let pot=0;for(let i=0;i<3;i++){const h=[r(1,9),r(1,9),r(1,9)],v=f(h,k,pot);if(v>L){if(MODE==='全没')return 0;k.P=k.P.filter(x=>x<v);k.v=v-3;k.face='差不多';k.n++;continue}const z=face(v,L);pot+=v===L?2*v:v;k.n++;k.v=v;k.face=z;if(z==='正好')k.hit=v;k.P=k.P.filter(x=>x>=v&&face(v,x)===z)}return pot}
for(MODE of['全没','只丢这道']){const N=20000,day=f=>{let m=0;for(let i=0;i<5;i++)m+=table(f);return m};const b=Array.from({length:N},()=>day(S.乱端)).sort((a,b)=>a-b),goal=b[N/2];console.log('超过底线：'+MODE,'目标',goal*10);for(const[n,f]of Object.entries(S)){const m=Array.from({length:N},()=>day(f));let z=0;for(let i=0;i<N;i++)z+=table(f)===0;console.log('  ',n,'达标',(m.filter(x=>x>=goal).length/N*100).toFixed(0)+'%','平均',Math.round(m.reduce((a,b)=>a+b)/N*10),'翻脸',(z/N*100).toFixed(0)+'%')}}
