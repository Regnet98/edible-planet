# 价钱：按真实价格排。传说食材每一只都有编号，价钱由编号算出来
PR=json.load(open('prices.json')); import math as _m
def _tier(d,lo,hi,root):
    v={n:e**root for n,e in d.items()}; a,b=min(v.values()),max(v.values()); return {n:round(lo+(x-a)/(b-a)*(hi-lo)) for n,x in v.items()}
PRICE={**_tier(PR['普通'],1,30,1),**_tier(PR['稀有'],31,60,.5),**_tier(PR['圣诞'],61,100,.5)}
for d in(PR['普通'],PR['稀有'],PR['圣诞']): _l=sorted(d,key=d.get); assert all(PRICE[a]<=PRICE[b] for a,b in zip(_l,_l[1:]))
assert set(PRICE)|set(PR['传说'])==_g,(set(PRICE)|set(PR['传说']))^_g
R("v: (body === 'b' ? f.v * 4 + 200 : body === 'x' ? Math.round(f.v * 2.5) : f.v * (body ? 2 : 1)) * (mood === 'cool' ? 3 : mood ? 2 : 1)","v: body === 'b' ? LEG[SKINS[bk]][0] : PRICE[body ? SKINS[bk] : f.n]")
R("const FULL = [...FOODS, BOSS,","const PRICE = "+json.dumps(PRICE,ensure_ascii=False)+", LEG = "+json.dumps(PR['传说'],ensure_ascii=False)+""";
// 编号决定一切：同一个名字加同一个编号，价钱永远一样。k 是第几个骰子，以后外表的变化也从这里掷
function dice(name, no, k = 0) { let h = 2166136261 ^ k * 7919; for (const c of name + '#' + no) { h ^= c.charCodeAt(0); h = Math.imul(h, 16777619); } h ^= h >>> 15; h = Math.imul(h, 2246822507); h ^= h >>> 13; h = Math.imul(h, 3266489909); return ((h ^ h >>> 16) >>> 0) / 4294967296; }
function legPrice(name, no) { const [lo, hi] = LEG[name], r = hi / lo, u = dice(name, no), w = Math.min(1, Math.max(0, (r - 2) / 6)), far = u < .85 ? .463 * u / .85 : .463 + .537 * ((u - .85) / .15) ** 1.7; return Math.round(lo * r ** (u + (far - u) * w)); }   // 差得小的平均分；差得大的，八成半落在便宜那一头，越贵越少见
const noText = no => 'No.' + String(no).padStart(5, '0');
function mint(f) {                           // 抓到一只传说，给它一个没用过的编号
  const mine = (save.leg ??= {})[f.n] ??= []; let no; do no = 1 + Math.floor(Math.random() * 99999); while (mine.some(q => q[0] === no));
  const v = legPrice(f.n, no); mine.push([no, v, Math.round(S.deepest / M)]); store(); return {...f, no, v};
}
const FULL = [...FOODS, BOSS,""")
# 一网多兜和完美只加在普通的上面，传说按自己的价钱算
R("const mul = c >= 5 ? 2 : c >= 3 ? 1.5 : 1, sum = Math.round(hits.reduce((v, h) => v + h.f.v, 0) * mul);","for (const h of hits) if (h.f.body === 'b') { h.f = mint(h.f); S.rich = (S.rich || 0) + h.f.v; }\n  const mul = c >= 5 ? 2 : c >= 3 ? 1.5 : 1, sum = Math.round(hits.reduce((v, h) => v + (h.f.no ? 0 : h.f.v), 0) * mul) + hits.reduce((v, h) => v + (h.f.no ? h.f.v : 0), 0);")
R("Math.round(S.coins * PERFECT_RATE)","Math.round((S.coins - (S.rich || 0)) * PERFECT_RATE)")
# 每抓到一只传说都亮一次相
R("if (f && S.hide.has(f.n)) {","if (f && (S.hide.has(f.n) || f.no && !f.shown)) {")
R("    if (S.hide.has(q.rev.n) && q.t >= openAt(q)) {\n","    if ((S.hide.has(q.rev.n) || q.rev.no && !q.rev.shown) && q.t >= openAt(q)) {\n      q.rev.shown = true; ")
R("g.fillText(f.v, X + 59, 585);","g.fillText(f.body === 'b' && !f.no ? LEG[f.n].join(' 到 ') : f.v, X + 59, 585); if (f.no) { g.font = '19px StarCN,system-ui,sans-serif'; const w = g.measureText(noText(f.no)).width + 22; box(NX - w / 2, 540, w, 27, 13.5); g.fillStyle = 'rgba(255,240,200,.16)'; g.fill(); label(noText(f.no), NX, 554, 19, '#ffe9b8', no); } else if (f.body === 'b') { const a = (save.leg || {})[f.n] || [], m = a.reduce((x, y) => !x || y[1] > x[1] ? y : x, 0); if (m) label('抓到过 ' + a.length + ' 只，最贵 ' + noText(m[0]) + '，' + m[1], NX, 554, 16, K.sub, no); }")
R("const store = () => {","if (save.pv !== 2) { save.pv = 2; save.best = 0; }   // 换了新价钱，最好成绩重新算\nconst store = () => {")
i=s.index("const FULL = [...FOODS, BOSS,"); j=s.index("];",i)+2 if s.index("];",i)<s.index("\n",i) else s.index("\n",i); j=s.index("\n",i); s=s[:j]+"\nfor (const f of FULL) f.v = PRICE[f.n];"+s[j:]
