const r=(a,b)=>a+Math.floor(Math.random()*(b-a+1)),sh=a=>{for(let i=a.length-1;i>0;i--){const j=r(0,i);[a[i],a[j]]=[a[j],a[i]]}return a};
const subs=l=>{let o=[[]];for(const c of l)o=o.concat(o.map(x=>[...x,c]));return o},sum=a=>a.reduce((x,y)=>x+y.v,0);
const V=[[6,8],[4,6],[1,4]],P=[10,20,30];
function day(kind,HAND,MAX,stop){let pile=[],hand=[],m=0,ex=0,full=0,sat=0;const dr=()=>{if(!pile.length)pile=sh(Array.from({length:6*MAX},(_,i)=>({t:i%3,v:1+Math.floor(i/3)%MAX})));return pile.pop()};
for(let g=0;g<5;g++){while(hand.length<HAND)hand.push(dr());const D=V.map(([a,b])=>({t:r(0,2),v:r(a,b)}));let pay=0,hit=0;
 for(const i of[2,1,0]){const d=D[i];let v=d.v;if(kind==='乱'){for(let k=0;k<4&&v<10;k++){const q=Math.random(),c=hand.filter(x=>x.t===d.t);if(q<.5&&c.length){const x=c[r(0,c.length-1)];hand.splice(hand.indexOf(x),1);v+=x.v}else if(q<.75)v+=r(1,MAX);else if(k)break}}
  else{const ss=subs(hand.filter(x=>x.t===d.t)).filter(s=>v+sum(s)<=10).sort((a,b)=>sum(b)-sum(a)||a.length-b.length)[0];for(const x of ss)hand.splice(hand.indexOf(x),1);v+=sum(ss);if(kind==='会')while(10-v>=stop)v+=r(1,MAX)}
  if(v===10){hit++;ex++;pay+=P[i]}else if(v===8||v===9)pay+=P[i]/2}
 if(hit===3){pay*=2;full++}m+=pay}return{m,ex,full}}
for(const[H,M]of[[5,6],[6,6],[7,6],[6,5]]){const N=10000,R=k=>(s=>Array.from({length:N},()=>day(k,H,M,s))),A=R('乱')(),b=A.map(x=>x.m).sort((a,b)=>a-b),goal=b[N/2];console.log('手牌',H,'最大',M,'乱玩中位',goal);for(const[n,x]of[['乱玩',A],['只用手牌',R('手')()],['会玩,差3以上才翻',R('会')(3)],['差2也翻',R('会')(2)]]){const q=x.map(y=>y.m).sort((a,b)=>a-b);console.log('  ',n,'达标',[goal,120,150,180].map(G=>G+':'+(x.filter(y=>y.m>=G).length/N*100).toFixed(0)+'%').join(' '),'中位',q[N/2],'刚好率',(x.reduce((a,y)=>a+y.ex,0)/N/15*100).toFixed(0)+'%','全中/桌',(x.reduce((a,y)=>a+y.full,0)/N/5*100).toFixed(0)+'%')}}
