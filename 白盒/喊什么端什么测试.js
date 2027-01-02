// 客人喊的话能看见后面两句。每句：全端光 k 道=k*k*10；或“稍等”摸 2 张（1 张同味道）；没有就摸 2 张。一次“换口味”。手牌清空 ×3
// s=客人有多刁：新冒出来的一句，专挑你最少的味道
const r=(a,b)=>a+Math.floor(Math.random()*(b-a+1)),pk=a=>a[r(0,a.length-1)];
const C={H:9,N:6,W:2,see:2,miss:2},G=[0,.2,.3,.45,.6];
function table(f,s){const h=[0,0,0];for(let i=0;i<C.H;i++)h[r(0,2)]++;const say=()=>{if(Math.random()<s){const m=Math.min(...h);return pk([0,1,2].filter(t=>h[t]===m))}return r(0,2)};const Q=Array.from({length:3},say);let bill=0,wait=C.W,x=1;
 for(let k=0;k<C.N;k++){let t=Q[k];while(Q.length<Math.min(C.N,k+1+C.see))Q.push(say());const see=Q.slice(k+1,k+1+C.see),left=C.N-k-1;let a=f({h:h.slice(),t,see,wait,x,left});if(typeof a==='number'&&x){x=0;t=a;a=''}
  if(!h[t]){h[r(0,2)]++;h[r(0,2)]++;continue}if(a==='等'&&wait){wait--;h[t]++;h[r(0,2)]++;continue}const n=h[t],all=h[0]+h[1]+h[2];h[t]=0;bill+=10*n*n;if(all===n)return{w:1,m:bill*3}}return{w:0,m:bill}}
const only=h=>{const z=[0,1,2].filter(t=>h[t]);return z.length===1?z[0]:-1};
const P={瞎点:s=>{const q=Math.random();return q<.25?'等':q<.35&&s.x?r(0,2):''},
 新手:s=>{if(!s.h[s.t]&&s.x){return s.h.indexOf(Math.max(...s.h))}return s.h[s.t]===1&&s.wait&&Math.random()<.4?'等':''},
 懂规则:s=>{const o=only(s.h);if(o>=0&&o!==s.t&&s.x&&(!s.see.includes(o)||s.left<2))return o;if(!s.h[s.t])return '';if(o===s.t)return s.h[s.t]>=4||s.left<2||!s.wait?'':'等';return s.see.includes(s.t)&&s.left>1?'等':''}};
const N=8000;let last;for(const n in P){const A=Array.from({length:N},()=>{let m=0,w=0;for(const s of G){const z=table(P[n],s);m+=z.m;w+=z.w}return{m,w}}),m=A.map(x=>x.m).sort((a,b)=>a-b);const one=Array.from({length:N},()=>table(P[n],.3).m).sort((a,b)=>a-b);console.log(n,'每天清空',(A.reduce((a,x)=>a+x.w,0)/N).toFixed(1),'中位',m[N>>1],'一桌中位',one[N>>1],'前1%',one[N*.99|0],[4200,5500,6600,7600].map(g=>g+':'+Math.round(A.filter(x=>x.m>=g).length/N*100)+'%').join(' '))}
