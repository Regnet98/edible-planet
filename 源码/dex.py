# 圣诞版、最好版（传说）、酸菜神秘层、烤焦层、会往下逃的传说食材、新食材弹窗
DEX=json.load(open('dex.json'))
for k in 'sbcr': ART['mash_'+k]='data:image/jpeg;base64,'+base64.b64encode(open(f'mash_{k}.jpg','rb').read()).decode()
s=re.sub(r"const LINE = \{.*?\};\n","const DEX = "+json.dumps(DEX,ensure_ascii=False)+";   // 名字：[它是怎么被剩下的, 介绍]\n",s,count=1,flags=re.S)
R("const NUR = FOODS[2],","""// 只长在酸菜层里的
const SOUR = [
  {n: '酸菜球', s: 'kraut', k: .30, w: 44, h: 42, v: 60, d: 60},
  {n: '酸黄瓜', s: 'gurke', k: .27, w: 60, h: 28, v: 70, d: 60},
  {n: '黑麦酸面包', s: 'brot', k: .27, w: 44, h: 40, v: 80, d: 60},
];
const CHEESE = [
  {n: '大孔芝士', s: 'emm', k: .27, w: 56, h: 38, v: 70, d: 60},
  {n: '布里芝士', s: 'brie', k: .27, w: 54, h: 34, v: 75, d: 60},
  {n: '马苏里拉球', s: 'mozz', k: .28, w: 42, h: 42, v: 65, d: 60},
];
const BREAD = [
  {n: '可颂', s: 'crois', k: .27, w: 58, h: 34, v: 60, d: 60},
  {n: '法棍', s: 'bagu', k: .28, w: 66, h: 24, v: 55, d: 60},
  {n: '贝果', s: 'bagel', k: .27, w: 42, h: 40, v: 60, d: 60},
  {n: '肉桂卷', s: 'roll', k: .27, w: 42, h: 40, v: 65, d: 60},
];
const BALL = {n: '肉丸', s: 'ball', k: .29, w: 40, h: 38, v: 25, d: 20}, ONLY = [...SOUR, ...CHEESE, ...BREAD];
// 三种神秘层：名字、贴图、里面的食材、边的颜色、字的颜色
const ZONES = {
  sour: {n: '酸菜层', tex: 'mash_s', foods: SOUR, edge: ['rgba(60,70,10,.35)', '#5d7a22', '#93b542', '#e2ec9c'], ink: '#3c4a0c'},
  cheese: {n: '芝士层', tex: 'mash_c', foods: CHEESE, edge: ['rgba(120,70,0,.35)', '#b8780e', '#f0b62a', '#fff2b0'], ink: '#6a3c04'},
  bread: {n: '面包层', tex: 'mash_r', foods: [...BREAD, FOODS[4], SOUR[2]], edge: ['rgba(90,40,10,.35)', '#8e4712', '#cf7f24', '#ffdc9c'], ink: '#5c2a0a'},
};
const zoneOf = f => SOUR.includes(f) ? 'sour' : CHEESE.includes(f) ? 'cheese' : BREAD.includes(f) || f.s === 'pretzel' ? 'bread' : '';
const NUR = FOODS[2],""")
R("const FULL = [...FOODS, BOSS],","const FULL = [...FOODS, BOSS, ...SOUR, BALL, ...CHEESE, ...BREAD],")
SK=dict(pea=('黄豌豆','','泪珠豌豆','圣诞豌豆'),bacon=('粉培根','加长培根','伊比利亚火腿','圣诞培根'),nur=('慕尼黑白香肠','加长纽伦堡','松露香肠','圣诞纽伦堡'),thu=('血肠','加长图林根','和牛香肠','圣诞图林根'),pretzel=('巧克力扭结','','鱼子酱扭结','圣诞扭结'),schnitzel=('辣味肉排','','维也纳小牛排','圣诞肉排'),cake=('草莓蛋糕','双层蛋糕','萨赫蛋糕','圣诞蛋糕'),knuckle=('红烧猪肘','','金箔猪肘','圣诞猪肘'),kraut=('紫甘蓝酸菜','','香槟酸菜','圣诞酸菜'),gurke=('辣味酸黄瓜','','施普雷林区酸黄瓜','圣诞酸黄瓜'),brot=('核桃黑面包','','威斯特法伦黑面包','圣诞黑面包'),
 ball=('番茄肉丸','','驼鹿肉丸','圣诞肉丸'),emm=('红切达','','洞藏格吕耶尔','圣诞大孔芝士'),brie=('蓝纹芝士','','松露布里','圣诞布里'),mozz=('烟熏马苏里拉','','布拉塔','圣诞马苏里拉'),crois=('巧克力可颂','','夏朗德黄油可颂','圣诞可颂'),bagu=('芝麻法棍','','总统府法棍','圣诞法棍'),bagel=('全味贝果','','三文鱼贝果','圣诞贝果'),roll=('抹茶卷','','藏红花卷','圣诞肉桂卷'))
SKN={f'{a}_{t}':v[i] for i,t in enumerate('clbx') for a,v in SK.items() if v[i]}
s=re.sub(r"const SKINS = \{.*?\};","const SKINS = "+json.dumps(SKN,ensure_ascii=False)+";",s,count=1)
R("const ALL = [...FOODS, BOSS].map","const ALL = [...FOODS, BOSS, ...SOUR, BALL, ...CHEESE, ...BREAD].map")
_n=set(DEX); _g=set(SKN.values())|{'豌豆','培根','纽伦堡香肠','图林根香肠','扭结面包','肉排','黑森林蛋糕','巨型猪肘','酸菜球','酸黄瓜','黑麦酸面包','肉丸','大孔芝士','布里芝士','马苏里拉球','可颂','法棍','贝果','肉桂卷'}; assert _n==_g,(_n^_g)
# 价钱：换色、加长 ×2，圣诞 ×2.5，传说 ×4 再加 200
R("v: f.v * (body ? 2 : 1) *","v: (body === 'b' ? f.v * 4 + 200 : body === 'x' ? Math.round(f.v * 2.5) : f.v * (body ? 2 : 1)) *")
s=s.replace("(body ? 'schnitzel_c-' : 'schnitzel-')","(body ? 'schnitzel_' + body + '-' : 'schnitzel-')").replace("body ? 'schnitzel_c-idle' :","body ? 'schnitzel_' + body + '-idle' :")
R("  SPR[s + '-dark'] = [long ? bk + '?' : f.s + '?', '', ...box, d]; SPR[s + '-darkwatch'] = [long ? bk + '?' : f.s + '?', f.s + '-peek', ...box, d];","  const dark = long ? [bk + '?', box] : body === 'b' ? [skin('idle', ''), box] : [f.s + '?', base.slice(2, 6)];\n  SPR[s + '-dark'] = [dark[0], '', ...dark[1], d]; SPR[s + '-darkwatch'] = [dark[0], f.s + '-peek', ...dark[1], d];")
R("got = ['c', 'l'].filter(b => save.seen.includes(SKINS[f.s + '_' + b]) && m >= skinD(f.s + '_' + b));","got = ['c', 'l', 'x'].filter(b => SKINS[f.s + '_' + b] && save.seen.includes(SKINS[f.s + '_' + b]) && m >= skinD(f.s + '_' + b));\n  if (ONLY.includes(f) && save.seen.includes(f.n)) { const no = ['c', 'x'].filter(b => !save.seen.includes(SKINS[f.s + '_' + b])); if (no.length && Math.random() < BAL.神秘层.新皮肤) return special(f, any(no)); }")
s=s.replace(", knuckle_c: 900}","}")
R("const pool = FOODS.map(","const pool = [...FOODS, BALL].map(")
# ---- 炫彩的问号 ----
R("function jelly(f, kind, x, y, k, a, sx, sy) {","""const RB = document.createElement('canvas'), rq = RB.getContext('2d');
function rainbow(key, x, y, k, a, sx, sy) {   // 把形状染成会流动的彩虹
  const i = img[key]; if (!i) return; const w = RB.width = Math.ceil(i.c.width / 2), h = RB.height = Math.ceil(i.c.height / 2), t = calm.matches ? 0 : S.t * 150;
  rq.drawImage(i.c, 0, 0, w, h); rq.globalCompositeOperation = 'source-in';
  const q = rq.createLinearGradient(0, 0, w, h * .7); for (let n = 0; n <= 6; n++) q.addColorStop(n / 6, `hsl(${(n * 60 - t + 7200) % 360} 100% ${n % 2 ? 66 : 58}%)`); rq.fillStyle = q; rq.fillRect(0, 0, w, h);
  rq.globalCompositeOperation = 'soft-light'; rq.drawImage(i.c, 0, 0, w, h); rq.globalAlpha = .28; rq.globalCompositeOperation = 'luminosity'; rq.drawImage(i.c, 0, 0, w, h); rq.globalAlpha = 1; rq.globalCompositeOperation = 'source-over';
  g.save(); g.translate(x, y); g.rotate(a); g.scale(k * sx, k * sy); g.drawImage(RB, i.x, i.y, i.w, i.h); g.restore();
}
function twinkle(x, y, r, n = 4) {            // 一闪一闪的小星
  if (calm.matches) return; g.fillStyle = '#fffbe6';
  for (let i = 0; i < n; i++) { const q = (S.t * .9 + i / n + x * .003) % 1, z = 7 * Math.sin(q * Math.PI), a = i * 2.4 + Math.floor(S.t * .9 + i / n) * 1.7, px = x + Math.cos(a) * r, py = y + Math.sin(a) * r * .7; g.beginPath(); for (let j = 0; j < 8; j++) { const l = j % 2 ? z * .24 : z, b = j * Math.PI / 4; g.lineTo(px + Math.cos(b) * l, py + Math.sin(b) * l); } g.fill(); }
}
function jelly(f, kind, x, y, k, a, sx, sy) {""")
R("sprite(f.s + kind, 0, 0, k * 1.12, 0, sx * (1 + w), sy * (1 - w)); g.fillStyle = '#ffe9d0'; g.font = '19px","(f.body === 'b' ? rainbow : sprite)(f.s + (f.body === 'b' ? '-dark' : kind), 0, 0, k * 1.12, 0, sx * (1 + w), sy * (1 - w)); g.fillStyle = f.body === 'b' ? '#fff' : '#ffe9d0'; if (f.body === 'b') { g.shadowColor = 'rgba(40,0,50,.85)'; g.shadowBlur = 7; } g.font = (f.body === 'b' ? 27 : 19) + 'px")
R("  if (kind === '-dark') g.fillText('?',","  if (kind === '-dark' || f.body === 'b') g.fillText('?',")
R("; if (raw.u_new) { g.save(); g.translate(clamp(bx","; if (f.body === 'b') twinkle(x, y, Math.max(f.w, f.h) * .75, 5); if (raw.u_new && !known(f)) { g.save(); g.translate(clamp(bx")
R("  if (known(f)) return sprite(f.s + '-' + mood, x, y, k, a, sx, sy);","  if (known(f)) { sprite(f.s + '-' + mood, x, y, k, a, sx, sy); if (f.body === 'b') twinkle(x, y, Math.max(f.w, f.h) * .6 * z); return; }")
# ---- 铺地图：神秘层、传说食材 ----
R("const last3 =","const last3 =") if False else None
R("  let first = null;\n  for (const at of [low","""  // 神秘层：一片一片的黑影，进去才知道是什么
  const Z = BAL.神秘层, Y = BAL.传说; S.myst = []; let za = Math.max(Z.最浅, usual * rnd(...(Math.random() < Z.出现 ? Z.第一片 : Z.没出时))); const kinds = Object.keys(ZONES).sort(() => Math.random() - .5);
  for (let i = 0; i < 8; i++) { S.myst.push({t: kinds[i % 3], a: Math.round(za), b: Math.round(za + Z.多长), lit: 0, open: false}); za += Z.多长 + rnd(...Z.再隔); }
  S.gen.leg = (save.met ? Math.max(Y.最浅, 40 - Math.log(1 - Math.random()) * Y.平均隔 * Y.空局 ** (save.dry | 0)) : Math.max(45, low * rnd(...Y.第一次))) * M;
  let first = null;
  for (const at of [low""")
R("[...FULL.filter(f => !save.seen.includes(f.n)).map(f => ({f, d: f.d, base: true})),\n    ...Object.keys(SKINS).filter(q => !save","[...FULL.filter(f => !ONLY.includes(f) && !save.seen.includes(f.n)).map(f => ({f, d: f.d, base: true})),\n    ...Object.keys(SKINS).filter(q => !q.endsWith('_b') && !ONLY.some(f => q.slice(0, -2) === f.s) && !save")
R("  let {y, lane, beer = BAL.冰啤酒.从 * M} = S.gen;","  let {y, lane, beer = BAL.冰啤酒.从 * M} = S.gen; const inMyst = m => S.myst.find(z => m >= z.a && m < z.b);")
R("    if (S.fresh.some(q => q.f === BOSS)) S.gen.met = true;","""    const zone = inMyst(m); if (zone && m < zone.a + BAL.神秘层.开头空) { y += gapAt(m) / dense; continue; }   // 刚进去看不清，先空一段
    if (!zone && y >= S.gen.leg && !(S.fresh.length && y >= S.fresh[0].at)) {   // 传说食材：独占一排，就在空道上，追得到
      const all = Object.keys(SKINS).filter(q => q.endsWith('_b')).map(q => FULL.find(f => f.s === q.slice(0, -2))).filter(f => zoneOf(f) ? true : save.seen.includes(f.n) && f.d <= m * 1.3 && (f !== BOSS || m >= f.d)).filter((f, _, a) => { const lead = S.lead ??= Math.random() < BAL.传说.带路; return !!zoneOf(f) === (lead && !S.myst.some(z => z.b < m && z.b > m - 160)) || !a.some(q => !!zoneOf(q) === lead); }), no = all.filter(f => !save.seen.includes(SKINS[f.s + '_b'])), list = no.length ? no : all, f = special(list[Math.floor(Math.random() * list.length)], 'b');
      S.things.push({f, legend: true, x: 40 + lane * 80, x0: 40 + lane * 80, y, w: f.w, h: f.h, move: 0, ph: rnd(0, 6), lane}); const kind = zoneOf(f.base); S.lead = undefined;
      if (kind) {                            // 带路的：它一出现，前面一定接着它那一层
        const a = Math.round(m + BAL.传说.带路隔几米); S.myst = S.myst.filter(z => z.b < m || z.a > a + BAL.神秘层.多长 + 200); S.myst.push({t: kind, a, b: a + BAL.神秘层.多长, lit: 0, open: false}); S.myst.sort((p, q) => p.a - q.a);
      }
      S.gen.leg = y + (150 - Math.log(1 - Math.random()) * BAL.传说.平均隔) * M; y += gapAt(m) / dense; continue;
    }
    if (S.fresh.some(q => q.f === BOSS)) S.gen.met = true;""")
R("dress(pickFood(m), m); thing(","dress(zone && Math.random() < BAL.神秘层.占 ? ZONES[zone.t].foods[Math.floor(Math.random() * ZONES[zone.t].foods.length)] : pickFood(m), m); thing(")
R("    if (m > 30 && free.size > 3 && Math.random() < .10","    if (!zone && m > 30 && free.size > 3 && Math.random() < .10")
# ---- 追 ----
R("// 会动的厨具\n","""// 传说食材：看见你就跳起来，冒红色感叹号，然后顺着空道往下钻，比你慢一点，追一段就能追上
function chase(t, dt) {
  const L = BAL.传说, gap = t.y - S.y; if (t.gone) return;
  if (t.alert === undefined) { if (gap > 0 && gap < L.发现) { t.alert = S.t; t.awake = true; t.woke = S.t; S.met = true; beep(880, .09, 'square', .07, 880); setTimeout(() => beep(1320, .22, 'square', .07, 1320), 100); play('pop', .9, {rate: 1.6}); } return; }
  if (S.t - t.alert < L.愣) return;
  if (!t.go) { t.go = true; t.from = S.y; t.ratio = 1 - Math.max(60, gap) / (rnd(...L.追几米) * M); t.v = S.speed; play('burst', .5, {rate: 1.5}); }
  if (gap < -46) { if (!t.lost) { t.lost = true; pop(S.x, S.y - 40, '错过了，上来还能抓'); } return; }
  t.v += (S.speed - t.v) * Math.min(1, dt / L.反应); t.y += t.v * t.ratio * dt;
  t.li = t.li || 0; while (t.li < S.lanes.length - 1 && S.lanes[t.li][0] < t.y + 30) t.li++;
  const d = S.lanes[t.li][1] - t.x; t.x = t.x0 = t.x + clamp(d, -210 * dt, 210 * dt); t.run = Math.abs(d) > 4 ? Math.sign(d) : 0;
  if (Math.random() < .5) S.bits.push({x: t.x + rnd(-12, 12), y: t.y - 14, vx: rnd(-60, 60), vy: rnd(-160, -40), s: rnd(3, 6), life: .6, c: `hsl(${Math.floor(rnd(0, 360))} 100% 66%)`});
}
function legendDraw(t) {
  const q = t.alert === undefined ? 9 : S.t - t.alert, hop = q < .5 && !calm.matches ? Math.sin(clamp(q / .32, 0, 1) * Math.PI) * 24 : 0, r = 52 + (calm.matches ? 0 : Math.sin(S.t * 6) * 5);
  const h = g.createRadialGradient(t.x, t.y, 6, t.x, t.y, r); h.addColorStop(0, 'rgba(255,255,255,.95)'); h.addColorStop(.5, 'rgba(255,240,200,.5)'); h.addColorStop(1, 'rgba(255,240,220,0)'); g.fillStyle = h; g.fillRect(t.x - r, t.y - r, r * 2, r * 2);
  jelly(t.f, '-darkwatch', t.x, t.y - hop, t.f.k, t.go && !t.lost && !calm.matches ? Math.sin(S.t * 22) * .16 : 0, 1, 1);
  if (q < 1.5) {                             // 红色感叹号
    const k = calm.matches ? 1 : 1 + .9 * Math.exp(-q * 11) * Math.cos(q * 26), x = t.x, y = t.y - hop - Math.max(t.h, 34) * .5 - 34; g.save(); g.globalAlpha = Math.min(1, (1.5 - q) * 4); g.translate(x, y); g.scale(k, k);
    for (const [c, o] of [['#fffaf0', 4], ['#e0221a', 0]]) { g.fillStyle = c; g.beginPath(); g.moveTo(-8 - o, -26 - o); g.quadraticCurveTo(0, -31 - o, 8 + o, -26 - o); g.lineTo(4 + o * .8, 4 + o); g.quadraticCurveTo(0, 7 + o, -4 - o * .8, 4 + o); g.closePath(); g.fill(); g.beginPath(); g.arc(0, 15, 5.6 + o, 0, 7); g.fill(); }
    g.restore();
  }
}
// 会动的厨具
""")
R("{ stir(t); flee(t, dt);","{ stir(t); t.legend && down ? chase(t, dt) : flee(t, dt);")
R("if (hit(t, S.x, S.y, down ? BAL.难度.碰撞 :","if (hit(t, S.x, S.y, down ? t.legend ? BAL.传说.抓取宽 : BAL.难度.碰撞 :")
R("else { hook(t); turn('碰到了，往回走！'); }","else if (t.legend) { t.took = S.y - (t.from ?? S.y); hook(t); turn('抓到传说食材了！'); play('tada', .8); for (let i = 0; i < 40; i++) S.bits.push({x: t.x, y: t.y, vx: rnd(-340, 340), vy: rnd(-340, 340), s: rnd(3, 8), life: rnd(.5, 1), c: `hsl(${i * 9} 100% 64%)`}); }\n        else { hook(t); turn('碰到了，往回走！'); }")
R("save.recent = [...(save.recent || [])","save.dry = S.met ? 0 : (save.dry | 0) + (S.deepest / M >= BAL.传说.最浅); if (S.met) save.met = true; save.recent = [...(save.recent || [])")
R("save.deep = 0; save.recent = [];","save.deep = 0; save.met = false; save.dry = 0; save.recent = [];")
# ---- 画地层 ----
R("raw['mash' + Math.min(z, 3)]","z > 3 ? raw.mash_b : raw['mash' + z]")
R("g.fillStyle = `rgba(92,52,20,${Math.min(.34, (z - 3) * .09)})`;","g.fillStyle = `rgba(20,4,2,${Math.min(.4, (z - 4) * .08)})`;")
R("g.fillStyle = '#4a1424'; g.fillText(z * BAL.地层.每几米 + ' 米', 14, z * ZONE - 34);","g.fillStyle = '#4a1424'; g.fillText(z * BAL.地层.每几米 + ' 米' + (z === 4 ? '  烤焦了' : ''), 14, z * ZONE - 34);")
R("  // 深度刻度\n  g.fillStyle = '#6b3a12';","""  for (const z of S.myst || []) if (z.a * M < c + H + 40 && z.b * M > c - 40) {   // 神秘层的底
    const K = ZONES[z.t]; mystPath(z); g.save(); g.clip(); for (let y = Math.floor((c - 20) / 696) * 696; y < c + H + 20; y += 696) if (raw[K.tex]) g.drawImage(raw[K.tex], -4, y, W + 8, 697); g.restore();
    for (const [col, w] of K.edge.map((c, i) => [c, [18, 12, 7, 2.5][i]])) { g.strokeStyle = col; g.lineWidth = w; g.lineJoin = 'round'; mystPath(z); g.stroke(); }   // 边上一圈
    g.font = '30px StarCN,system-ui,sans-serif'; g.textAlign = 'left'; g.textBaseline = 'middle'; g.shadowColor = 'rgba(255,250,220,.95)'; g.shadowBlur = 8; g.fillStyle = K.ink; g.fillText(K.n, 14, z.a * M + 40); g.shadowBlur = 0;
  }
  // 深度刻度
""")
R("  for (let m = Math.max(10, Math.ceil(c / M / 10) * 10); m * M < c + H; m += 10) {","  for (let m = Math.max(10, Math.ceil(c / M / 10) * 10); m * M < c + H; m += 10) {\n    g.fillStyle = m > 800 && !(S.myst || []).some(z => m >= z.a && m < z.b) ? '#ffe2b8' : '#6b3a12';")
R("function draw(real) {","""function mystPath(z) {                       // 神秘层的边：上下都是波浪
  g.beginPath(); const e = (y0, x) => y0 * M + Math.sin(x * .026 + y0) * 10 + Math.sin(x * .07) * 4;
  for (let x = -24; x <= W + 24; x += 8) g.lineTo(x, e(z.a, x)); for (let x = W + 24; x >= -24; x -= 8) g.lineTo(x, e(z.b, x)); g.closePath();
}
function mystDark(real) {                    // 没进去之前：一片黑，飘着问号；钻头一进去，从钻头往外亮开
  for (const z of S.myst || []) {
    if (!z.open && S.mode === 'down' && S.y + 10 > z.a * M) { z.open = true; pop(S.x, S.y + 90, '原来是' + ZONES[z.t].n + '！', true); S.shake = 9; play('tada', .5, {rate: 1.2}); }
    if (z.open) z.lit = Math.min(1, z.lit + real * (calm.matches ? 9 : 1.7)); if (z.lit >= 1 || z.a * M > S.cam + H + 40 || z.b * M < S.cam - 40) continue;
    const c = S.cam, top = Math.max(z.a * M - 20, c - 20); g.save(); mystPath(z); g.clip();
    if (z.open) { g.beginPath(); g.rect(-30, c - 30, W + 60, H + 60); g.moveTo(S.x + 24 + 820 * z.lit * z.lit, S.y); g.arc(S.x, S.y, 24 + 820 * z.lit * z.lit, 0, Math.PI * 2, true); g.clip('evenodd'); }
    g.fillStyle = '#0b0610'; g.fillRect(-30, c - 30, W + 60, H + 60); g.textAlign = 'center'; g.textBaseline = 'middle';
    for (let r = Math.floor(top / 110); r * 110 < c + H + 60; r++) for (let i = 0; i < 4; i++) {
      const x = 50 + i * 100 + (r % 2 ? 26 : -16), y = r * 110 + 50, q = Math.sin(S.t * 2 + i * 1.9 + r * 1.3), n = (r * 7 + i * 3) % 4; g.save(); g.translate(x, y + (calm.matches ? 0 : q * 6)); g.rotate((n - 1.5) * .16); g.globalAlpha = .34 + .26 * (calm.matches ? .5 : q * .5 + .5); g.fillStyle = ['#b48ad8', '#e8d6ff', '#8a6ab8', '#d0a8f0'][n]; g.font = [34, 52, 28, 42][n] + 'px StarCN,system-ui,sans-serif'; g.fillText('?', 0, 0); g.restore();
    }
    g.restore(); if (!z.open) { g.save(); g.shadowColor = '#a060e0'; g.shadowBlur = 16; g.strokeStyle = '#5a2f86'; g.lineWidth = 5; mystPath(z); g.stroke(); g.restore(); }
  }
}
function draw(real) {""")
R("      if (t.gone || t.y < c - 100 || t.y > c + H + 100) continue;\n      if (t.beer)","      if (t.gone || t.legend || t.y < c - 100 || t.y > c + H + 100) continue;\n      if (t.beer)")
R("    sparks(S.things.filter(t => !t.gone && t.y > c - 60 && t.y < c + H + 60));","    sparks(S.things.filter(t => !t.gone && t.y > c - 60 && t.y < c + H + 60)); mystDark(real);\n    for (const t of S.things) if (t.legend && !t.gone && t.y > c - 100 && t.y < c + H + 100) legendDraw(t);")
R("  $('depth').textContent = under","  $('hud').classList.toggle('dark', under && c + 60 > 800 * M && !(S.myst || []).some(z => c + 60 > z.a * M && c + 60 < z.b * M));\n  $('depth').textContent = under")
R("#hud button{background:#fff8eccc","#hud.dark>div{color:#fff0d6;text-shadow:0 0 8px #1c0804,0 0 3px #1c0804}\n#hud button{background:#fff8eccc")
# ---- 弹窗 ----
R("const grand = f => (f.base || f) === BOSS;","const tier = f => f.body === 'b' ? 3 : f.body === 'x' ? 2 : f.body ? 1 : 0;   // 品级：普通、稀有、圣诞、传说\nconst grand = f => (f.base || f) === BOSS || tier(f) === 3;")
R("q.t > (grand(q.rev) ? 4.6 : openAt(q) < 1 ? 2.1 : 3.4) ||","q.t > openAt(q) + 12 ||")
i=s.index("function drawReveal(q) {"); j=s.index("function update(dt) {",i)
s=s[:i]+"""const TIER = [
  {n: '普通', ink: '#4a1424', sub: '#8a4a3a', body: ['#fff3dc', '#fff3dc'], win: ['#f1dcb6', '#f1dcb6'], tag: ['#b98a5a', '#b98a5a']},
  {n: '稀有', ink: '#fff6e6', sub: '#ffd9b8', body: ['#e2553a', '#9c2540'], win: ['#ffb27a', '#e8604a'], tag: ['#fff0d8', '#ffd09a'], tagInk: '#8a1f30'},
  {n: '圣诞', ink: '#fffaf0', sub: '#d8f0c8', body: ['#1f7a48', '#0f4a34'], win: ['#d83a32', '#8e1626'], tag: ['#e63a30', '#b01c26'], tagInk: '#fffaf0'},
  {n: '传说', ink: '#fff8dc', sub: '#ffe39a', body: ['#3a1450', '#160a34'], win: ['#7a2a9a', '#1c1050'], tag: ['#ffe98c', '#e89a16'], tagInk: '#4a1a04'},
];
const box = (x, y, w, h, r) => { g.beginPath(); g.roundRect(x, y, w, h, r); };
const grad = (y0, y1, [a, b]) => { const q = g.createLinearGradient(40, y0, 360, y1); q.addColorStop(0, a); q.addColorStop(1, b); return q; };
const hues = (x0, y0, x1, y1, t, l = 62) => { const q = g.createLinearGradient(x0, y0, x1, y1); for (let n = 0; n <= 8; n++) q.addColorStop(n / 8, `hsl(${(n * 45 + t + 7200) % 360} 100% ${l}%)`); return q; };
function wrap(str, size, width) {            // 一行放不下就换行；标点不放在行首
  g.font = size + 'px StarCN,system-ui,sans-serif'; const out = []; let l = '';
  for (const c of str.match(/[A-Za-z0-9]+|./gu)) { if (g.measureText(l + c).width > width && !'，。、！？”：……'.includes(c)) { out.push(l); l = c.trim(); } else l += c; } if (l) out.push(l); return out;
}
function drawReveal(q) {
  const f = q.rev, lv = tier(f), K = TIER[lv], open = openAt(q), lit = q.t >= open, u = q.t - open, inn = clamp(q.t / .25, 0, 1), still = calm.matches, T = still ? 0 : S.t;
  g.globalAlpha = inn; g.fillStyle = 'rgba(44,12,28,.86)'; g.fillRect(-30, -30, W + 60, H + 60);
  const fit = (w, h) => { const b = SPR[f.s + '-idle']; return {z: Math.min(w / b[4], h / b[5]) / f.k, mx: b[2] + b[4] / 2, my: b[3] + b[5] / 2}; };
  if (!lit) {                                // 还没揭晓：抖动的黑影，传说的是炫彩的
    const {z: z0, mx, my} = fit(230, 230), z = z0 * (.6 + .3 * (q.t / open)), jit = still ? 0 : Math.sin(q.t * 70) * 5 * (q.t / open) ** 2;
    food(f, 'idle', NX - mx * f.k * z + jit, 320 - my * f.k * z, 0, z); label('……这是？', NX, 506, 27, '#f0c9d4', 'rgba(30,6,16,.7)'); g.globalAlpha = 1; return;
  }
  if (lv) {                                  // 背后的光芒：稀有是暖色，圣诞是红绿，传说是一圈彩虹
    g.save(); g.translate(NX, 330); g.rotate(T * .3);
    for (let i = 0; i < 16; i++) { g.rotate(Math.PI / 8); g.fillStyle = lv === 3 ? `hsla(${i * 22.5 + T * 60},100%,62%,.55)` : lv === 2 ? i % 2 ? 'rgba(216,58,50,.5)' : 'rgba(48,150,86,.5)' : i % 2 ? 'rgba(240,120,70,.42)' : 'rgba(226,70,58,.16)'; g.beginPath(); g.moveTo(0, 0); g.lineTo(-62, -560); g.lineTo(62, -560); g.fill(); }
    g.restore();
  }
  const k = still ? 1 : 1 + .5 * Math.exp(-u * 9) * -Math.cos(u * 17), X = 38, Y = 84, CW = 324, CH = 526; g.save(); g.translate(NX, 340); g.scale(k, k); g.translate(-NX, -340);
  g.shadowColor = lv === 3 ? 'rgba(255,220,140,.9)' : 'rgba(20,4,12,.6)'; g.shadowBlur = lv === 3 ? 34 : 22; g.shadowOffsetY = lv === 3 ? 0 : 10;
  if (lv) { const e = [0, 5, 8, 9][lv]; g.fillStyle = lv === 3 ? hues(X, Y, X + CW, Y + CH, -T * 90) : lv === 2 ? '#fffaf4' : grad(Y, Y + CH, ['#ffe0a8', '#ffa45c']); box(X - e, Y - e, CW + e * 2, CH + e * 2, 28 + e); g.fill(); g.shadowColor = 'transparent'; g.shadowBlur = g.shadowOffsetY = 0;
    if (lv === 2) { g.save(); g.clip(); g.fillStyle = '#d8281f'; for (let i = -16; i < 34; i++) { const x = X + i * 30 + (T * 14) % 30; g.beginPath(); g.moveTo(x, Y - 12); g.lineTo(x + 15, Y - 12); g.lineTo(x + 15 - 300, Y + CH + 12); g.lineTo(x - 300, Y + CH + 12); g.fill(); } g.restore(); } }   // 拐杖糖的边
  g.fillStyle = grad(Y, Y + CH, K.body); box(X, Y, CW, CH, 26); g.fill(); g.shadowColor = 'transparent'; g.shadowBlur = g.shadowOffsetY = 0;
  if (lv === 3) { g.save(); g.clip(); g.globalAlpha = .20; g.fillStyle = hues(X, Y + CH, X + CW, Y, T * 70); g.fillRect(X, Y, CW, CH); g.globalAlpha = .16; g.fillStyle = '#fff'; const sx = X - 160 + (T * 170) % 760; g.beginPath(); g.moveTo(sx, Y); g.lineTo(sx + 56, Y); g.lineTo(sx - 84, Y + CH); g.lineTo(sx - 140, Y + CH); g.fill(); g.restore(); }   // 一道光扫过去
  const wx = X + 18, wy = Y + 50, ww = CW - 36, wh = 214; g.fillStyle = grad(wy, wy + wh, K.win); box(wx, wy, ww, wh, 18); g.fill(); g.save(); g.clip();
  if (lv) { const h = g.createRadialGradient(NX, wy + wh / 2, 10, NX, wy + wh / 2, 150); h.addColorStop(0, lv === 3 ? 'rgba(255,244,200,.95)' : 'rgba(255,246,220,.85)'); h.addColorStop(1, 'rgba(255,240,210,0)'); g.fillStyle = h; g.fillRect(wx, wy, ww, wh); }
  if (lv === 3) for (let i = 0; i < 14; i++) { g.save(); g.translate(NX, wy + wh / 2); g.rotate(i * Math.PI / 7 - T * .5); g.fillStyle = `hsla(${i * 26 + T * 80},100%,64%,.42)`; g.beginPath(); g.moveTo(0, 0); g.lineTo(-20, -210); g.lineTo(20, -210); g.fill(); g.restore(); }
  if (lv === 2) { g.fillStyle = '#fff'; for (let i = 0; i < 26; i++) { const y = wy + ((i * 47 + T * (18 + i % 5 * 7)) % (wh + 10)); g.globalAlpha = .5 + .4 * (i % 3) / 2; g.beginPath(); g.arc(wx + (i * 71) % ww + Math.sin(T + i) * 7, y, 1.6 + i % 4, 0, 7); g.fill(); } g.globalAlpha = 1; }
  g.restore();
  const {z, mx, my} = fit(238, 192), grow = still ? 1 : 1 + .3 * Math.exp(-u * 5) * Math.cos(u * 15); food(f, 'idle', NX - mx * f.k * z * grow, wy + wh / 2 + 4 - my * f.k * z * grow + (still ? 0 : Math.sin(u * 2.4) * 4), 0, z * grow);
  if (lv === 3) twinkle(NX, wy + wh / 2, 112, 8);
  g.fillStyle = grad(Y + 10, Y + 40, K.tag); box(NX - 46, Y + 10, 92, 31, 15.5); g.fill(); const no = 'rgba(0,0,0,0)'; label(K.n, NX, Y + 26, 19, K.tagInk || '#fffaf0', no);
  let ns = 36; g.font = ns + 'px StarCN,system-ui,sans-serif'; ns = Math.min(ns, ns * 284 / g.measureText(f.n).width);
  if (lv === 3) { g.font = ns + 'px StarCN,system-ui,sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; const gd = g.createLinearGradient(0, 356, 0, 392); gd.addColorStop(0, '#fffbe0'); gd.addColorStop(.55, '#ffd34a'); gd.addColorStop(1, '#ffb01e'); g.shadowColor = 'rgba(255,190,60,.7)'; g.shadowBlur = 12; g.fillStyle = gd; g.fillText(f.n, NX, 376); g.shadowBlur = 0; } else label(f.n, NX, 376, ns, K.ink, no);
  // 上半截是它自己的抱怨，下半截是介绍
  const say = wrap('“' + DEX[f.n][0] + '”', 19, 268); say.forEach((l, i) => label(l, NX, 410 + i * 25, 19, K.sub, no)); const ty = 410 + say.length * 25; g.globalAlpha *= .35; g.fillStyle = K.ink; g.fillRect(X + 34, ty - 5, CW - 68, 1.5); g.globalAlpha = inn;
  wrap(DEX[f.n][1], 18, 272).forEach((l, i) => { g.textAlign = 'left'; g.textBaseline = 'middle'; g.fillStyle = K.ink; g.font = '18px StarCN,system-ui,sans-serif'; g.fillText(l, X + 27, ty + 19 + i * 25); });
  coinDraw(X + 40, 584, 13); g.font = '20px StarCN,system-ui,sans-serif'; g.textAlign = 'left'; g.fillStyle = K.ink; g.fillText(f.v, X + 59, 585);
  const have = ALL.filter(n => known({n})).length; g.textAlign = 'right'; g.font = '17px StarCN,system-ui,sans-serif'; g.fillStyle = K.sub; g.fillText('图鉴 ' + have + ' / ' + ALL.length, X + CW - 26, 585);
  g.restore();
  for (const c of q.party || []) { g.save(); g.translate(c.x, c.y); g.rotate(c.a); g.fillStyle = lv === 3 ? `hsl(${c.x * 2 % 360} 100% 64%)` : c.c; g.fillRect(-c.s / 2, -c.s / 3, c.s, c.s * .66); g.restore(); }
  if (u > .8) { g.globalAlpha = .6 + .35 * Math.sin(u * 5); label('点一下继续', NX, 656, 17, '#fff6e6', 'rgba(30,6,16,.7)'); }
  g.globalAlpha = clamp(1 - u / .3, 0, 1); g.fillStyle = '#fffdf2'; g.fillRect(-30, -30, W + 60, H + 60); g.globalAlpha = 1;   // 亮相那一下的闪光
}
"""+s[j:]
R("window.dig = {BAL,","window.dig = {ZONES, zoneOf, CHEESE, BREAD, BALL, SOUR, SKINS, DEX, tier, BAL,")
