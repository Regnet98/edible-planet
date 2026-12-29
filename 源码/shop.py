# 餐厅里面（样品二）：客人说想吃什么感觉，自己搭配，选锅，切，摆盘，上菜
for k in('sh_room','sh_bench','sh_tray'): ART[k]=jpg(k+'.jpg')
for k in('sh_counter','sh_pan','sh_wok','sh_fryer','sh_steamer','sh_dish','sh_ketchup','sh_mustard','sh_cream','sh_herb','sh_knife','sh_mach','sh_lever'): ART[k]=uri(Image.open(k+'.png').convert('RGBA'),86)
for k in('oma','student','opa','tourist','boss'): i=Image.open(f'g_{k}.png').convert('RGBA'); ART['g_'+k]=uri(i.resize((i.width*3//4,i.height*3//4),Image.LANCZOS),86)
TASTE=json.load(open('taste.json')); assert all(n in _n for n in [*TASTE['口味'],*TASTE['变种']]) and all(x in TASTE['口味'] for k in TASTE['名菜'] for x in k.split('+')); TASTE.pop('说明')
R("function draw(real) {","""let SH = null;                               // 餐厅。cam：操作台滑到哪，0 菜板或盘子，1 灶，2 研发机
const TASTE = /*TASTE*/, DIM = ['油', '咸', '酸', '甜', '脆'];
// 每位客人：说的话，和他心里想的（每项平均要在几到几之间）
const GUESTS = [
  {s: 'oma', n: '老奶奶', glass: true, brow: '#a8a098', want: [['牙不好了，想吃点软的。', {脆: [0, 1.2]}], ['医生叫我清淡点，别太油，别太咸。', {油: [0, 2.4], 咸: [0, 2.6]}], ['想吃甜的，软乎乎的那种。', {甜: [2.6, 5], 脆: [0, 1.6]}]]},
  {s: 'student', n: '学生', brow: '#4a2a18', want: [['饿死了，要又油又香的！', {油: [3.6, 5]}], ['想吃嘎嘣脆的！', {脆: [3.4, 5]}], ['考完试了，来点甜的庆祝一下！', {甜: [3.4, 5]}]]},
  {s: 'opa', n: '大胡子', brow: '#a85a26', beard: true, want: [['来点咸的，我要下酒。', {咸: [3.5, 5]}], ['肉要油，可是别把我吃腻了。', {油: [3, 5], 酸: [2.4, 5]}], ['要脆的，咬起来得有声音。', {脆: [3.4, 5]}]]},
  {s: 'tourist', n: '游客', brow: '#b8862a', want: [['要好看的！我要发照片。', {}, true], ['坐车坐得没胃口，想吃点酸的。', {酸: [3, 5]}], ['什么都行，就是别太咸。', {咸: [0, 2.4]}]]},
  {s: 'boss', n: '上班族', brow: '#2a1a18', want: [['中午吃得太油了，晚上清淡点。', {油: [0, 1.8]}], ['今天很累，想吃点甜的。', {甜: [2.8, 5]}], ['要咸一点，脆一点。', {咸: [3, 5], 脆: [3, 5]}]]}];
const LINEUP = [[112, 352, .92], [250, 345, .60], [331, 339, .46]], GATE = [340, 330, .34], BY = 404, BH = 206, TY = 610, CH = '#4a2416', NOGLOW = 'rgba(0,0,0,0)';
const POTS = [['煎', '煎锅', 'sh_pan', 62, 52], ['炒', '炒锅', 'sh_wok', 62, 128], ['炸', '炸锅', 'sh_fryer', 338, 52], ['蒸', '蒸笼', 'sh_steamer', 338, 128]], COOKT = 2.6, STOVE = [200, 90], DISH = [212, 136], SAUCE = [['ketchup', '#d32a1a', '#ff7a5e', '#8a120c'], ['mustard', '#eaa91a', '#ffe08a', '#a86a08'], ['cream', '#fff3dc', '#ffffff', '#c9ab86']], TOOLY = [74, 122, 170, 216];
const topY = () => BY - 66 * SH.rise, plating = () => SH.mode === 'plate' && Math.round(SH.to) === 0;
function icon(f, x, y, size, a = 0, sx = 1, sy = 1, mood = 'idle') {   // 画一个食材，不管大小都塞进 size 里
  const b = SPR[f.s + '-idle'], z = size / Math.max(b[4], b[5]), c = Math.cos(a), s_ = Math.sin(a), mx = (b[2] + b[4] / 2 + (b[6] ? b[6][0] : 0)) * z, my = (b[3] + b[5] / 2 + (b[6] ? b[6][1] : 0)) * z; sprite(f.s + '-' + mood, x - (mx * c - my * s_), y - (mx * s_ + my * c), z, a, sx, sy);
}
const cookedArt = new Map();
function cookedPic(f, m, mood = 'idle') {    // 每种做法一个样子：煎出焦纹，炒得油亮带葱花，炸得金黄起酥，蒸得白白嫩嫩
  const key = f.s + m + mood; if (cookedArt.has(key)) return cookedArt.get(key); if (!img[f.s + '-' + mood]) return null;
  const c = document.createElement('canvas'), q = c.getContext('2d'), Z = 260, keep = g; c.width = c.height = Z; g = q; icon(f, Z / 2, Z / 2, 210, 0, 1, 1, mood); g = keep; q.setTransform(1, 0, 0, 1, 0, 0); q.globalCompositeOperation = 'source-atop'; const R_ = k => dice(f.s + m, k);
  if (m === '煎') { q.fillStyle = 'rgba(140,60,10,.16)'; q.fillRect(0, 0, Z, Z); q.strokeStyle = 'rgba(70,22,4,.42)'; q.lineWidth = 9; q.lineCap = 'round'; for (let i = -3; i < 9; i++) { q.beginPath(); q.moveTo(i * 36, 0); q.lineTo(i * 36 + 90, Z); q.stroke(); } }
  if (m === '炒') { q.fillStyle = 'rgba(130,44,0,.24)'; q.fillRect(0, 0, Z, Z); for (let i = 0; i < 26; i++) { const x = R_(i) * Z, y = R_(i + 99) * Z; q.strokeStyle = i % 2 ? '#4f9a34' : '#8cc24e'; q.lineWidth = 3.4; q.beginPath(); q.ellipse(x, y, 6, 4, R_(i + 50) * 3, 0, 7); q.stroke(); } for (let i = 0; i < 10; i++) { q.fillStyle = 'rgba(255,250,220,.5)'; q.beginPath(); q.ellipse(R_(i + 200) * Z, R_(i + 300) * Z, 12, 4, -.6, 0, 7); q.fill(); } }
  if (m === '炸') { q.fillStyle = 'rgba(236,150,24,.40)'; q.fillRect(0, 0, Z, Z); for (let i = 0; i < 420; i++) { const x = R_(i) * Z, y = R_(i + 500) * Z, r = 2 + R_(i + 1000) * 4; q.fillStyle = ['rgba(255,222,130,.55)', 'rgba(176,90,10,.36)', 'rgba(255,196,80,.5)'][i % 3]; q.beginPath(); q.arc(x, y, r, 0, 7); q.fill(); } }
  if (m === '蒸') { q.fillStyle = 'rgba(255,250,240,.30)'; q.fillRect(0, 0, Z, Z); for (let i = 0; i < 34; i++) { const x = R_(i) * Z, y = R_(i + 70) * Z, r = 2.5 + R_(i + 140) * 4; q.fillStyle = 'rgba(255,255,255,.6)'; q.beginPath(); q.arc(x, y, r, 0, 7); q.fill(); q.strokeStyle = 'rgba(120,150,160,.35)'; q.lineWidth = 1; q.stroke(); } }
  cookedArt.set(key, c); return c;
}
const sizeOf = f => Math.min(146, 36 + 1.12 * Math.max((f.base || f).w, (f.base || f).h));
function bit(f, m, n, i, size, mood) {       // 一块食材，n 是切成几块，i 是第几块；中心在原点
  const c = cookedPic(f, m, mood); if (!c) return icon(f, 0, 0, size); const Z = 260, k = size / 210, w = 210 / n, l = 25 + i * w, a = i ? 0 : 25, b = i === n - 1 ? 25 : 0; g.drawImage(c, l - a, 0, w + a + b, Z, (-w / 2 - a) * k, -Z / 2 * k, (w + a + b) * k, Z * k);
}
const START_ = ['pea', 'bacon', 'nur', 'thu', 'schnitzel', 'gurke', 'kraut', 'pretzel', 'brie', 'cake', 'knuckle', 'crois', 'ball', 'emm'];
function fillUp() { for (const s_ of START_) { const f = FULL.find(f => f.s === s_); while (SH.stock.filter(q => q.n === f.n).length < 2) SH.stock.push(f); } }
function openShop(list) {
  SH = {t: 0, cam: 1, to: 1, mode: 'cut', rise: 0, stock: (list || []).filter(f => !f.no), line: [], pot: {m: '煎', items: [], swap: 1}, board: null, lay: [], sel: null, tool: -1, id: 0, slot: [null, null], lab: 0, coins: 0, shown: 0, bell: 9, fx: [], say: null, tray: 0, chop: 9, next: .3, served: 0, ev: null, wants: []};
  fillUp(); SH.stock.forEach(f => icon(f, -999, -999, 10)); TR = null; $('panel').hidden = true; $('home').hidden = true; S.mode = 'end'; S.show = null; S.pops = []; S.air = []; save.know ??= {};
  try { ac = ac || new (window.AudioContext || window.webkitAudioContext)(); ac.resume(); } catch {} rig();
}
const kinds = () => { const m = new Map(); for (const f of SH.stock) m.set(f.n, {f, c: (m.get(f.n)?.c || 0) + 1}); return [...m.values()].sort((a, b) => a.f.v - b.f.v); };
function tell(s) { SH.say = {s, t: 0}; }
function newGuest() {
  const q = SH; let who; do who = Math.floor(Math.random() * GUESTS.length); while (q.line.some(p => p.who === who) || q.last === who); q.last = who; const W_ = GUESTS[who].want, n = q.wants[who] = ((q.wants[who] ?? Math.floor(Math.random() * W_.length)) + 1) % W_.length;
  q.line.push({who, want: W_[n], x: GATE[0], y: GATE[1], k: GATE[2], mood: 0, wink: rnd(1, 4), t: 0, ph: rnd(0, 6)});
}
const take = n => { const i = SH.stock.findIndex(f => f.n === n); return i < 0 ? null : SH.stock.splice(i, 1)[0]; };
// ---- 口味 ----
const baseTaste = f => { const v = TASTE.口味[(f.base || f).n].slice(), o = TASTE.变种[f.n]; if (o) for (const [k, x] of Object.entries(o)) v[DIM.indexOf(k)] = x; return v; };
const tasteOf = (f, m) => baseTaste(f).map((v, i) => clamp(v + TASTE.做法[m][i], 0, 5));
const word = (i, v) => i === 4 ? v >= 4 ? '很脆' : v >= 2.5 ? '有点脆' : v <= 1 ? '很软' : '' : v >= 4 ? '很' + DIM[i] : v >= 2 ? '有点' + DIM[i] : v < 1 ? '不' + DIM[i] : '';
function knowText(f) { const k = save.know[f.n] || [], v = baseTaste(f), a = k.map(i => word(i, v[i])).filter(Boolean); return f.n + '：' + (a.length ? a.join('，') : '还不知道什么味道'); }
function learn(f) { const k = save.know[f.n] ??= [], v = baseTaste(f), o = [0, 1, 2, 3, 4].filter(i => !k.includes(i)).sort((a, b) => v[b] - v[a]); k.push(...o.slice(0, 2)); }
function platingScore(lay) {                 // 摆盘：只加分，不扣分
  const P = lay.filter(l => l.t === 'f'), got = []; if (!P.length) return {v: 0, got}; const rad = p => sizeOf(p.f) * (p.n > 1 ? .34 : .44), inside = p => ((p.x / 122) ** 2 + (p.y / 100) ** 2) < 1; const add = (ok, v, s) => ok && got.push([v, s]);
  add(P.every(inside), 5, '都在盘子里'); add(P.every((p, i) => !P.slice(i + 1).some(o => Math.hypot(o.x - p.x, o.y - p.y) < rad(p) * .62)), 6, '每样都看得清'); const area = P.reduce((v, p) => v + (sizeOf(p.f) ** 2) * .42 / p.n, 0) / (Math.PI * 122 * 100); add(area > .16 && area < .7, 4, '留了空');
  const cx = P.reduce((v, p) => v + p.x, 0) / P.length, cy = P.reduce((v, p) => v + p.y, 0) / P.length; add(Math.hypot(cx, cy) < 24, 5, '摆得稳'); const col = new Set(P.map(p => ({pea: 'g', gurke: 'g', kraut: 'y', brie: 'w', mozz: 'w', cake: 'w', emm: 'y', bacon: 'r', knuckle: 'b', nur: 'b', thu: 'b', ball: 'b'}[(p.f.base || p.f).s] || 'o'))); lay.forEach(l => l.t === 's' && col.add('s' + l.c)); if (lay.some(l => l.t === 'h')) col.add('h'); add(col.size >= 3, 5, '颜色好看'); add(lay.some(l => l.t !== 'f'), 5, '还淋了酱');
  return {v: got.reduce((a, b) => a + b[0], 0), got};
}
function judge(lay, c) {                     // 客人吃完怎么想
  const seen_ = new Map(); for (const l of lay) if (l.t === 'f') seen_.set(l.src, l); const F = [...seen_.values()].map(l => ({f: l.f, m: l.m, v: tasteOf(l.f, l.m), b: (l.f.base || l.f).n})), n = F.length, sauce = lay.reduce((a, l) => l.t === 's' && l.pts.length > 3 ? a.map((v, i) => Math.max(v, TASTE.酱[['番茄酱', '芥末', '奶油'][l.c]][i])) : a, [0, 0, 0, 0, 0]), avg = DIM.map((_, i) => { const a = F.reduce((a, x) => a + x.v[i], 0) / n, m = Math.max(...F.map(x => x.v[i])); return clamp((i === 4 ? a : a * .5 + m * .5) + sauce[i], 0, 5); }), top = i => F.reduce((a, x) => x.v[i] > a.v[i] ? x : a), low = i => F.reduce((a, x) => x.v[i] < a.v[i] ? x : a), good = [], bad = [];
  let s_ = 45; const want = c.want[1];
  for (const [d, [lo, hi]] of Object.entries(want)) { const i = DIM.indexOf(d), v = avg[i], off = v < lo ? v - lo : v > hi ? v - hi : 0; if (!off) { s_ += 26 / Object.keys(want).length; good.push([3, ['油得正好，香！', '咸淡刚刚好。', '酸得真开胃。', '甜到心里去了。', hi < 3 ? '软软的，正合适。' : '脆！就是这个声音。'][i].replace('油得正好，香！', hi < 3 ? '一点不油，舒服。' : '油得正好，香！')]); } else { s_ -= Math.min(26, 9 + 8 * Math.abs(off)); bad.push([Math.abs(off) + 1, off > 0 ? [top(0).f.n + '太油了。', top(1).f.n + '咸得我要喝水。', top(2).f.n + '酸得我眯眼睛。', '太甜了点。', top(4).f.n + '太硬，我咬不动。'][i] : ['不够油，吃着没劲。', '淡了点，再咸些就好了。', '要是再酸一点就好了。', '再甜一点就好了。', low(4).f.n + '软塌塌的，我想要脆的。'][i]]); } }
  const oil = F.find(x => x.v[0] >= 3.5), sour = F.find(x => x.v[2] >= 3), salt = F.find(x => x.v[1] >= 3), sweet = F.find(x => x.v[3] >= 3), hard = F.find(x => x.v[4] >= 4), soft = F.find(x => x.v[4] <= 1);
  if (oil && sour && oil !== sour) { s_ += 13; good.push([2.5, oil.f.n + '这么油，配' + sour.f.n + '正好不腻。']); } else if (avg[0] >= 3.4 && !sour) { s_ -= 12; bad.push([1.4, '有点腻，要是配点酸的就好了。']); }
  if (salt && sweet && salt !== sweet) { s_ += 8; good.push([1.5, '又咸又甜，没想到还挺配。']); } if (hard && soft && hard !== soft) { s_ += 8; good.push([1.2, '有脆的有软的，嚼着有意思。']); } if (n === 1) { s_ -= 8; bad.push([.8, '就这一样？有点单调。']); } if (new Set(F.map(x => x.b + x.m)).size < n) s_ -= 5;
  let fame = ''; for (const a of F) for (const b of F) if (a !== b) fame ||= TASTE.名菜[a.b + '+' + b.b] || TASTE.名菜[b.b + '+' + a.b] || ''; if (fame) { s_ += 12; good.push([4, '这不是' + fame + '吗！地道！']); }
  const p = platingScore(lay), photo = !!c.want[2]; s_ += p.v * (photo ? 1.4 : .6); if (photo && p.v < 18) bad.push([.9, '好吃是好吃，照片拍出来一般。']); s_ = Math.round(clamp(s_, 5, 100)); good.sort((a, b) => b[0] - a[0]); bad.sort((a, b) => b[0] - a[0]);
  const lines = []; if (s_ >= 60 && good.length) lines.push(good[0][1]); if (bad.length && lines.length < 2) lines.push(bad[0][1]); if (!lines.length) lines.push(good.length ? good[0][1] : '嗯，能吃饱。'); if (p.v >= 20) lines.push(photo ? '太好看了，等我拍十张！' : '摆得真好看，都舍不得吃。');
  const sum = F.reduce((a, x) => a + x.f.v, 0), pay = Math.max(1, Math.round(sum * (.5 + s_ / 100 * 1.3))), tip = Math.round(sum * p.v / 60); return {s: s_, plate: p, fame, lines, pay, tip, F, avg};
}
// ---- 摆盘 ----
function toDish(f, m, n) {                   // 一样食材放上盘子，切了几块就是几块
  const q = SH, src = ++q.id, pea = (f.base || f).s === 'pea' && n === 1, N = pea ? 3 : n, k = new Set(q.lay.filter(l => l.t === 'f').map(l => l.src)).size, a0 = k * 2.4 - 2.2, r = k ? 66 : 0, X = Math.cos(a0) * r * 1.15, Y = Math.sin(a0) * r * .85, sz = sizeOf(f);
  for (let i = 0; i < N; i++) q.lay.push({t: 'f', f, m, n, i: pea ? 0 : i, src, x: X + (i - (N - 1) / 2) * (pea ? 26 : sz / N + 7), y: Y + (pea && i === 1 ? -14 : 0), a: 0, pop: -i * .05});
  q.mode = 'plate'; q.to = 0; q.tool = -1; play('pop', .6, {rate: .9 + k * .1});
}
function drawDish(lay, gone = 0) {           // 原点是盘子中心
  if (raw.sh_dish) g.drawImage(raw.sh_dish, -160, -136, 320, 276); const P = lay.filter(l => l.t === 'f'), left = P.length - Math.floor(gone * (P.length + .99)); let n = 0;
  for (const l of lay) {
    if (l.t === 'f') { if (n++ >= left) continue; const s_ = sizeOf(l.f), k = calm.matches || l.pop === undefined || l.pop > .4 ? 1 : l.pop < 0 ? 0 : 1 + .35 * Math.exp(-l.pop * 9) * Math.cos(l.pop * 22) - Math.exp(-l.pop * 22), b = (l.f.base || l.f).s; if (k <= 0) continue;
      let vs = 0; if (l.n === 1 && (l.f.s === 'nur' || l.f.s === 'thu')) { const o = P.find(o => o.n === 1 && o.f.s === (b === 'nur' ? 'thu' : 'nur') && Math.hypot(o.x - l.x, o.y - l.y) < 92); if (o) vs = o.x > l.x ? 1 : -1; }   // 两根香肠是冤家，挨着就瞪
      g.save(); g.translate(l.x + (vs && !calm.matches ? Math.sin(SH.t * 40) * .8 : 0), l.y); g.rotate(l.a); g.scale(k * (vs || 1), k); g.fillStyle = 'rgba(90,40,16,.20)'; bit(l.f, l.m, l.n, l.i, s_, vs ? 'glare' : 'idle'); g.restore();
    } else if (l.t === 's' && l.pts.length) { if (gone > .7) continue; const [, c, hi, lo] = SAUCE[l.c], path = (dx, dy) => { g.beginPath(); g.moveTo(l.pts[0][0] + dx, l.pts[0][1] + dy); for (let i = 1; i < l.pts.length - 1; i++) g.quadraticCurveTo(l.pts[i][0] + dx, l.pts[i][1] + dy, (l.pts[i][0] + l.pts[i + 1][0]) / 2 + dx, (l.pts[i][1] + l.pts[i + 1][1]) / 2 + dy); const e = l.pts[l.pts.length - 1]; g.lineTo(e[0] + dx + .01, e[1] + dy); g.stroke(); }; g.lineCap = g.lineJoin = 'round'; g.strokeStyle = 'rgba(80,30,10,.25)'; g.lineWidth = 11; path(1.5, 2.5); g.strokeStyle = lo; g.lineWidth = 10; path(0, 0); g.strokeStyle = c; g.lineWidth = 8; path(-.3, -.5); g.strokeStyle = hi; g.lineWidth = 2.2; path(-1.6, -2); }
    else if (l.t === 'h' && gone < .7) for (const [x, y, a, i] of l.pts) { g.save(); g.translate(x, y); g.rotate(a); g.fillStyle = ['#3f7a28', '#62a63a', '#2f6420'][i % 3]; for (const d of [-.7, 0, .7]) { g.beginPath(); g.ellipse(Math.sin(d) * 3, -Math.cos(d) * 3, 1.6, 3.4, d, 0, 7); g.fill(); } g.restore(); }
  }
}
function put(f) {                            // 从冰窖拿出来，放到眼前的地方
  const q = SH, p = Math.round(q.to), back = s => { q.stock.push(f); play('lid', .4); tell(s); };
  if (p === 2) { const i = q.slot.findIndex(s => !s); if (i < 0 || q.lab) return back('两个漏斗都满了，拉一下红把手'); q.slot[i] = f; return play('pop', .6, {rate: .8 + i * .2}); }
  if (p === 1) return intoPot(f, 1) || back('锅里最多放三样');
  if (q.mode === 'plate') { if (new Set(q.lay.filter(l => l.t === 'f').map(l => l.src)).size >= 4) return back('一盘最多四样'); toDish(f, '生', 1); return tell(knowText(f)); }
  if (q.board) return back('菜板上还有东西'); q.board = {f, n: 1, drop: 0}; play('thump', .5, {rate: 1.1}); tell(knowText(f));
}
function intoPot(f, n) { const p = SH.pot; if (p.items.length >= 3) return false; p.items.push({f, n, t: 0, drop: 0}); play('thump', .5, {rate: 1.3}); play('steam', p.m === '炸' ? .8 : .5, {rate: p.m === '蒸' ? .8 : 1.2}); tell(knowText(f)); return true; }
function dishUp() {
  const p = SH.pot; if (!p.items.length) return tell('先从冰窖里拿食材'); if (p.items.some(i => i.t < COOKT)) return tell('还在' + p.m + '，马上就好'); const n = new Set(SH.lay.filter(l => l.t === 'f').map(l => l.src)).size; if (n + p.items.length > 4) return tell('盘子最多放四样，先上菜'); for (const i of p.items) toDish(i.f, p.m, i.n); p.items = []; play('swing', .6, {rate: 1.2});
}
function serve() {
  const q = SH, c = q.line[0]; if (!q.lay.some(l => l.t === 'f')) return tell('盘子还是空的'); if (!c || c.far > 14 || q.ev) return tell('等客人站好');
  q.ev = {c, lay: q.lay, r: judge(q.lay, c), t: 0, i: -1, lt: 0, pops: 0}; q.lay = []; q.sel = null; q.tool = -1; q.mode = 'cut'; q.to = 1; q.bell = 0; play('coin3', .7, {rate: 2.2});
}
function evStep(dt) {                        // 端上去、吃、说感想、付钱
  const q = SH, e = q.ev, c = e.c, r = e.r; e.t += dt; if (e.i < 0) { c.eat = e.t > .55 && e.t < 2.3; if (e.t > .55 + e.pops * .42 && e.t < 2.2) { e.pops++; play('pop', .3, {rate: .7 + Math.random() * .3}); } if (e.t > 2.4) { c.eat = false; e.i = 0; e.lt = 0; c.mood = r.s >= 60 ? 1 : r.s < 38 ? -1 : 0; c.joy = .01; play(r.s >= 60 ? 'perfect' : 'lid', r.s >= 60 ? .5 : .4, {rate: r.s >= 60 ? 1 : .6}); for (const x of r.F) learn(x.f); store(); if (r.fame && !(save.dish ??= []).includes(r.fame)) { save.dish.push(r.fame); store(); e.fresh = true; } } return; }
  if (c.joy && (c.joy += dt) > 1.05) c.joy = 0; if ((e.lt += dt) > 2.7) { e.lt = 0; e.i++; }
  if (e.i >= r.lines.length) { const pay = r.pay + r.tip; play(r.s >= 60 ? 'cash' : 'coin1', .8); q.coins += pay; q.served++; for (let n = 0; n < Math.min(14, 4 + pay / 4); n++) q.fx.push({coin: true, x: c.x + rnd(-20, 20), y: c.y - 60 * c.k, vx: rnd(-70, 70), vy: rnd(-260, -120), t: -n * .03}); q.fx.push({s: '+' + pay, x: c.x + 10, y: c.y - 215 * c.k, t: 0}); if (r.tip) tell('摆得好看，多给了 ' + r.tip + ' 小费'); c.gone = 0; q.ev = null; fillUp(); }
}
function shopStep(dt) {
  const q = SH; q.t += dt; q.bell += dt; q.chop += dt; if (!drag || drag.kind !== 'bench') q.cam += (q.to - q.cam) * Math.min(1, dt * 11); q.rise += ((plating() ? 1 : 0) - q.rise) * Math.min(1, dt * 12); if (q.say && (q.say.t += dt) > 2.4) q.say = null; q.shown += (q.coins - q.shown) * Math.min(1, dt * 7); for (const l of q.lay) if (l.pop !== undefined) l.pop += dt;
  if (q.line.length < 3 && (q.next -= dt) <= 0) { newGuest(); q.next = 1.3; } if (q.ev) evStep(dt);
  let n = 0; for (const c of q.line) {
    c.t += dt; if (c.no !== undefined && (c.no += dt) > .7) c.no = undefined; if ((c.wink -= dt) < -.13) c.wink = rnd(1.8, 4.5); const go = c.gone > .5; if (c.gone >= 0) c.gone += dt; const to = go ? [-90, 356, .96] : LINEUP[n]; if (!go) { c.slot = n; n++; }
    const d = Math.hypot(to[0] - c.x, to[1] - c.y), v = Math.min(1, dt * (go ? 170 : 150) / Math.max(1, d)); c.x += (to[0] - c.x) * v; c.y += (to[1] - c.y) * v; c.k += (to[2] - c.k) * v; c.walk = d > 3; c.far = d;
  }
  q.line = q.line.filter(c => c.x > -85); const p = q.pot; p.swap = Math.min(1, p.swap + dt * 4);
  for (const i of p.items) { const was = i.t; i.t += dt; i.drop += dt; if (was < COOKT && i.t >= COOKT) { play('coin4', .55, {rate: 1.8}); if (p.items.every(o => o.t >= COOKT)) tell(p.m + '好了，点锅盛到盘子里'); } }
  if (p.items.length && Math.random() < dt * (p.m === '蒸' ? 16 : 7)) q.fx.push({smoke: 0, x: rnd(-46, 46), y: rnd(-30, 20), vx: rnd(-8, 8), vy: rnd(-64, -36), t: 0, r: p.m === '蒸' ? rnd(14, 26) : rnd(9, 16)}); if (p.items.some(i => i.t < COOKT) && (p.siz = (p.siz || 0) - dt) < 0 && Math.round(q.cam) === 1) { p.siz = 1.3; play('steam', .2, {rate: p.m === '炸' ? 2 : 1.6}); }
  if (q.board) q.board.drop += dt;
  if (q.lab) { const was = q.lab; q.lab += dt; if (Math.floor(was * 5) !== Math.floor(q.lab * 5)) play('thump', .35, {rate: 1.2 + q.lab * .2}); if (q.lab > 2.6) { q.lab = 0; play('burst', .6, {rate: 1.2}); for (let i = 0; i < 14; i++) q.fx.push({smoke: 0, lab: true, x: rnd(-40, 40), y: rnd(-30, 20), vx: rnd(-60, 60), vy: rnd(-90, -20), t: 0, r: rnd(14, 28)}); q.stock.push(...q.slot.filter(Boolean)); q.slot = [null, null]; tell('研发的规则还没定，食材先还给你'); } }
  for (const f of q.fx) { f.t += dt; if (f.t < 0) continue; if (f.coin) { if (f.t < .42) { f.vy += 760 * dt; f.x += f.vx * dt; f.y += f.vy * dt; } else { const k = Math.min(1, dt * 13); f.x += (166 - f.x) * k; f.y += (29 - f.y) * k; if (Math.hypot(f.x - 166, f.y - 29) < 8) { f.t = 99; play('coin' + Math.floor(Math.random() * 5), .35, {rate: 1.3}); } } } else if (f.vx !== undefined) { f.x += f.vx * dt; f.y += f.vy * dt; } } q.fx = q.fx.filter(f => f.t < (f.coin ? 3 : f.s ? 1.1 : 1.3));
}
function guest(c, i) {
  const G_ = GUESTS[c.who], m = raw['g_' + G_.s], still = calm.matches, hop = c.walk && !still ? Math.abs(Math.sin(c.t * 9)) * 7 * c.k : 0, joy = c.joy > 0 && c.mood > 0 && !still ? Math.abs(Math.sin(c.joy * 9)) * 12 * c.k : 0, br = still ? 0 : c.eat ? Math.sin(c.t * 13) * .012 : Math.sin(c.t * 2 + c.ph) * .008, shake = c.no !== undefined && !still ? Math.sin(c.no * 30) * 6 * (1 - c.no / .7) : 0; if (!m) return;
  g.save(); g.translate(c.x, c.y - hop - joy); g.rotate(c.walk && !still ? Math.sin(c.t * 9) * .03 : 0); g.scale(c.k, c.k * (1 + br)); g.fillStyle = 'rgba(60,20,8,.16)'; g.drawImage(m, -84, -228, 168, 228);
  // 眼睛看着你手里的活；嘴跟着心情
  const X = shake, E = -98, look = drag && drag.f ? [drag.x, drag.y] : [c.x + Math.sin(c.t * .7 + c.ph) * 60, 480], dx = look[0] - c.x, dy = look[1] - (c.y - 98 * c.k), L = Math.hypot(dx, dy) || 1, ox = dx / L * 3.4, oy = dy / L * 3.2, shut = c.wink < 0 || c.mood > 0 || c.eat;
  for (const s_ of [-1, 1]) {
    const x = s_ * 16.5 + X;
    if (shut) { g.strokeStyle = '#3f1c0c'; g.lineWidth = 3.6; g.lineCap = 'round'; g.beginPath(); c.mood > 0 ? g.arc(x, E + 4, 7, Math.PI * 1.12, Math.PI * 1.88) : (g.moveTo(x - 7, E + 1), g.lineTo(x + 7, E + 1)); g.stroke(); }
    else { g.fillStyle = '#fffdf6'; g.strokeStyle = '#3f1c0c'; g.lineWidth = 2.8; g.beginPath(); g.ellipse(x, E, 9, 10.5, 0, 0, 7); g.fill(); g.stroke(); g.fillStyle = '#2a0f08'; g.beginPath(); g.arc(x + ox, E + oy, 4.6, 0, 7); g.fill(); g.fillStyle = '#fff'; g.beginPath(); g.arc(x + ox - 1.5, E + oy - 1.7, 1.5, 0, 7); g.fill(); }
    g.strokeStyle = G_.brow; g.lineWidth = 4.6; g.lineCap = 'round'; const b = c.mood < 0 || c.no !== undefined ? 4 : c.mood > 0 ? -3 : -1, up = c.mood > 0 ? -3 : 0; g.beginPath(); g.moveTo(x - 8, E - 16 + up + (s_ < 0 ? -b : b) * .6); g.lineTo(x + 8, E - 16 + up + (s_ < 0 ? b : -b) * .6); g.stroke();
    if (G_.glass) { g.strokeStyle = '#c8922a'; g.lineWidth = 2.6; g.beginPath(); g.arc(x, E, 14, 0, 7); g.stroke(); }
  }
  if (G_.glass) { g.beginPath(); g.moveTo(-2.6 + X, E - 2); g.lineTo(2.6 + X, E - 2); g.stroke(); }
  if (c.eat && !G_.beard) { g.fillStyle = '#7a1c18'; g.beginPath(); g.ellipse(0, E + 37, 7, still ? 4 : 2 + 4 * Math.abs(Math.sin(c.t * 13)), 0, 0, 7); g.fill(); } else if (!G_.beard) { g.strokeStyle = '#6a2416'; g.fillStyle = '#7a1c18'; g.lineWidth = 3.4; g.beginPath(); if (c.mood > 0) { g.arc(0, E + 34, 11, 0, Math.PI); g.closePath(); g.fill(); g.stroke(); } else if (c.mood < 0 || c.no !== undefined) { g.arc(X, E + 47, 9, Math.PI * 1.15, Math.PI * 1.85); g.stroke(); } else { g.arc(X, E + 30, 11, Math.PI * .22, Math.PI * .78); g.stroke(); } }
  g.restore();
}
function heart(x, y, r, c) { g.fillStyle = c; g.beginPath(); g.moveTo(x, y + r * .9); g.bezierCurveTo(x - r * 1.5, y - r * .1, x - r * .8, y - r * 1.1, x, y - r * .35); g.bezierCurveTo(x + r * .8, y - r * 1.1, x + r * 1.5, y - r * .1, x, y + r * .9); g.fill(); }
function bubble(c) {                         // 聊天框：想吃什么感觉；吃完说感想
  if (c.gone !== undefined || c.far > 14) return; const q = SH, e = q.ev && q.ev.c === c ? q.ev : null; if (e && e.i < 0) return; if (e && e.i >= e.r.lines.length) return; const s_ = e ? e.r.lines[e.i] : c.want[0], key = s_; if (c.key !== key) { c.key = key; c.near = 0; }
  const pop_ = calm.matches ? 1 : ease(c.near = Math.min(1, (c.near || 0) + .07)), L = wrap(s_, 19, 164), w = 192, h = 32 + L.length * 25 + (e ? 20 : 0), bx = 246, by = 62 + h / 2, tx = 152, ty = 176;
  g.save(); g.translate(tx, ty); g.scale(pop_, pop_); g.translate(-tx, -ty); g.shadowColor = 'rgba(60,20,8,.42)'; g.shadowBlur = 10 * SC; g.shadowOffsetY = 4 * SC; g.fillStyle = '#fffaf0'; g.beginPath(); g.roundRect(bx - w / 2, by - h / 2, w, h, 20); g.fill(); g.shadowColor = NOGLOW; const b = by + h / 2; g.beginPath(); g.moveTo(bx - 74, b - 8); g.quadraticCurveTo(tx + 4, (b + ty) / 2, tx, ty); g.quadraticCurveTo(tx + 24, (b + ty) / 2, bx - 40, b - 8); g.fill();
  label(GUESTS[c.who].n, bx, by - h / 2 + 15, 14, '#b0785a', NOGLOW); L.forEach((l, i) => label(l, bx, by - h / 2 + 38 + i * 25, 19, CH, NOGLOW)); if (e) for (let i = 0; i < 5; i++) heart(bx - 40 + i * 20, b - 16, 7, i < Math.round(e.r.s / 20) ? '#e2463a' : '#ecd9c4'); g.restore();
}
function drawShop(real) {
  shopStep(real); const q = SH, still = calm.matches; SC = cv.width / W; const by = topY(), hh = TY - by;
  g.fillStyle = '#3a1c10'; g.fillRect(-20, -20, W + 40, H + 40); if (raw.sh_room) g.drawImage(raw.sh_room, 0, 0, W, 384);
  for (const c of q.line.slice().sort((a, b) => a.y - b.y)) guest(c); if (q.line[0]) bubble(q.line.find(c => c.gone === undefined) || q.line[0]);
  if (raw.sh_counter) g.drawImage(raw.sh_counter, 0, 338, W, 74); if (q.bell < .5 && !still) { g.strokeStyle = `rgba(255,246,200,${1 - q.bell * 2})`; g.lineWidth = 2; for (const r of [20, 28]) { g.beginPath(); g.arc(30, 362, r + q.bell * 26, -2.6, -.5); g.stroke(); } }
  if (q.ev) { const e = q.ev, u = still ? 1 : ease(e.t / .5); g.save(); g.translate(212 + (150 - 212) * u, 474 + (360 - 474) * u - Math.sin(u * Math.PI) * 30); const k = 1 + (.36 - 1) * u; g.scale(k, k * (1 - .34 * u)); drawDish(e.lay, clamp((e.t - .7) / 1.5, 0, 1)); g.restore(); }
  // 操作台：三段连着
  g.save(); g.beginPath(); g.rect(0, by, W, hh); g.clip(); g.translate(-q.cam * W, by); if (raw.sh_bench) { const m = raw.sh_bench; g.drawImage(m, 0, hh - BH, W * 3, BH); if (q.rise > .02) { g.globalAlpha = Math.min(1, q.rise * 1.4); g.drawImage(m, m.width * 2 / 3, 0, m.width / 3, m.height, 0, 0, W, hh); g.globalAlpha = 1; } }
  const oy = hh - BH;
  if (q.rise < .5) {                         // 菜板
    const b = q.board, X = 172, Y = oy + 88; if (b) { const d = still ? 1 : 1 + .5 * Math.max(0, 1 - b.drop / .16), S_ = 106 * d, gap = 7; for (let i = 0; i < b.n; i++) { g.save(); g.translate(X + (i - (b.n - 1) / 2) * (S_ / b.n + gap), Y - 30 * Math.max(0, 1 - b.drop / .16) + (b.n > 1 ? (i % 2 ? 2 : -2) : 0)); bit(b.f, '生', b.n, i, S_); g.restore(); } pill('下锅', 116, oy + 152, 74); pill('装盘', 204, oy + 152, 74); if (b.n < 4) label('点食材切开', X, oy + 33, 14, '#a8743c', NOGLOW); } else label('从冰窖里拿一样来切', X, Y + 4, 18, '#a8743c', NOGLOW);
    if (raw.sh_knife) { const k = q.chop < .22 && !still ? Math.sin(q.chop / .22 * Math.PI) : 0, on = q.chop < .3; g.save(); g.translate(on ? X + 30 : 344, on ? oy + 94 - 30 * (1 - k) : oy + 108); g.rotate(on ? .12 : 0); g.drawImage(raw.sh_knife, -30, -88, 60, 178); g.restore(); }
  } else {                                   // 盘子
    g.save(); g.translate(...DISH); drawDish(q.lay); const l = q.sel; if (l && q.lay.includes(l) && q.tool < 0) { const r = sizeOf(l.f) * (l.n > 1 ? .42 : .56) + 6; g.strokeStyle = 'rgba(226,85,58,.85)'; g.lineWidth = 2; g.setLineDash([6, 5]); g.beginPath(); g.arc(l.x, l.y, r, 0, 7); g.stroke(); g.setLineDash([]); for (const [a, s_] of [[l.a - Math.PI / 4, 'r'], [l.a + Math.PI * .75, '×']]) { g.fillStyle = s_ === '×' ? '#7a4a3a' : '#e2553a'; g.beginPath(); g.arc(l.x + Math.cos(a) * r, l.y + Math.sin(a) * r, 12, 0, 7); g.fill(); g.strokeStyle = '#fffaf0'; g.lineWidth = 2; g.stroke(); if (s_ === '×') { g.beginPath(); const X = l.x + Math.cos(a) * r, Y = l.y + Math.sin(a) * r; g.moveTo(X - 4, Y - 4); g.lineTo(X + 4, Y + 4); g.moveTo(X + 4, Y - 4); g.lineTo(X - 4, Y + 4); g.stroke(); } else { const X = l.x + Math.cos(a) * r, Y = l.y + Math.sin(a) * r; g.beginPath(); g.arc(X, Y, 5, .6, 5.2); g.stroke(); g.fillStyle = '#fffaf0'; g.beginPath(); g.moveTo(X + 7, Y - 6); g.lineTo(X + 7, Y); g.lineTo(X + 1.5, Y - 1.5); g.fill(); } } } g.restore();
    if (!q.lay.length) label('把菜放上来，拖着摆', DISH[0], DISH[1] + 2, 18, '#c9a98a', NOGLOW);
    ['sh_ketchup', 'sh_mustard', 'sh_cream', 'sh_herb'].forEach((n, i) => { const on = q.tool === i, m = raw[n], y = TOOLY[i], w = i < 3 ? 35 : 40, h = i < 3 ? 47 : 40; if (on) { box(7, y - 24, 46, 48, 12); g.fillStyle = 'rgba(255,250,240,.75)'; g.fill(); g.strokeStyle = '#e2553a'; g.lineWidth = 2.5; g.stroke(); } if (m) g.drawImage(m, 30 - w / 2, y - h / 2 - (on ? 2 : 0), w, h); }); pill('清空', 30, 255, 48, 14); pill('上菜', 358, 250, 74, 20, '#e2553a');
  }
  if (q.cam < .5) { const x = 8, y = 7; box(x, y, 116, 31, 15.5); g.fillStyle = 'rgba(94,34,16,.92)'; g.fill(); const k = q.rise; box(x + 2.5 + k * 56, y + 2.5, 55, 26, 13); g.fillStyle = '#fff3dc'; g.fill(); label('菜板', x + 30, y + 16.5, 16, k < .5 ? CH : '#f0c8a0', NOGLOW); label('盘子', x + 86, y + 16.5, 16, k < .5 ? '#f0c8a0' : CH, NOGLOW); }
  { const p = q.pot, X = W + STOVE[0], Y = oy + STOVE[1], P = POTS.find(o => o[0] === p.m), sw = still ? 1 : ease(p.swap), m = raw[P[2]]; g.save(); g.translate(X, Y - (1 - sw) * 26); g.globalAlpha = sw; const busy = p.items.some(i => i.t < COOKT), sh_ = busy && !still ? Math.sin(q.t * 40) * .5 : 0; if (m) P[2] === 'sh_pan' ? g.drawImage(m, -103 + sh_, -94, 206, 241) : g.drawImage(m, -110 + sh_, -92, 220, 214);   // 只有一口锅
    const N = p.items.length, pos = [[[0, 0]], [[-32, 0], [32, 0]], [[-30, 16], [30, 16], [0, -24]]][N - 1] || [], S_ = [96, 74, 64][N - 1]; p.items.forEach((it, i) => { const h = Math.max(0, 1 - it.drop / .18), u = clamp(it.t / COOKT, 0, 1), live = u < 1 && !still, hop = p.m === '炒' && live ? Math.abs(Math.sin(it.t * 5 + i * 1.6)) * 26 : 0, wob = live ? p.m === '炸' ? Math.sin(q.t * 33 + i) * 1.4 : Math.sin(q.t * 27 + i) * .6 : 0; g.save(); g.translate(pos[i][0] + wob, pos[i][1] - 40 * h - hop); g.rotate((p.m === '炒' ? hop * .02 * (i % 2 ? 1 : -1) : 0) + (i - 1) * .1); for (let j = 0; j < it.n; j++) { g.save(); if (it.n > 1) g.translate((j - (it.n - 1) / 2) * (S_ / it.n + 4), j % 2 ? 4 : -4); bit(it.f, '生', it.n, j, S_, it.t < .6 && it.n === 1 ? 'shock' : 'idle'); if (u > .15) { const a = g.globalAlpha; g.globalAlpha = a * clamp((u - .15) / .7, 0, 1); bit(it.f, p.m, it.n, j, S_); g.globalAlpha = a; } g.restore(); } g.restore(); });
    if (p.m === '炸' && busy && !still) for (let i = 0; i < 16; i++) { const v = (q.t * 1.6 + i * .37) % 1, a = i * 2.4, r = 26 + (i * 17) % 40; g.strokeStyle = `rgba(255,248,210,${.8 * (1 - v)})`; g.lineWidth = 1.6; g.beginPath(); g.arc(Math.cos(a) * r, Math.sin(a) * r * .84, 2 + 5 * v, 0, 7); g.stroke(); }
    if (N) { const u = p.items.reduce((v, i) => Math.min(v, i.t / COOKT), 1); if (u < 1) { g.lineCap = 'round'; g.strokeStyle = 'rgba(40,14,6,.55)'; g.lineWidth = 8; g.beginPath(); g.arc(0, 0, 62, 0, 7); g.stroke(); g.strokeStyle = '#ffd36a'; g.lineWidth = 5; g.beginPath(); g.arc(0, 0, 62, -Math.PI / 2, -Math.PI / 2 + u * Math.PI * 2); g.stroke(); } else pill('盛到盘子里', 0, 62, 112, 17, '#4f9a3e'); } g.restore();
    POTS.forEach(([k, n, art, x, y], i) => { const on = p.m === k, X = W + x, Y = oy + y, m = raw[art]; box(X - 27, Y - 32, 54, 66, 13); g.fillStyle = on ? '#fff3dc' : 'rgba(255,243,220,.16)'; g.fill(); if (on) { g.strokeStyle = '#e2553a'; g.lineWidth = 2.5; g.stroke(); } if (m) { const hh_ = 44, ww = hh_ * m.width / m.height; g.drawImage(m, X - ww / 2, Y - 29, ww, hh_); } label(n, X, Y + 24, 15, on ? CH : '#f3dcc0', NOGLOW); }); }
  // 研发机
  const jl = q.lab && !still ? Math.sin(q.lab * 70) * 2 : 0; g.save(); g.translate(W * 2 + 200 + jl, oy + 96); if (raw.sh_mach) g.drawImage(raw.sh_mach, -166, -94, 320, 216); q.slot.forEach((f, i) => { if (f) { g.save(); g.beginPath(); g.rect(-190, -140, 400, 60 + (q.lab ? 0 : 12)); g.clip(); icon(f, i ? 40 : -90, -84 + Math.min(60, q.lab * 60), 46); g.restore(); } else if (!q.lab) label('放这里', i ? 40 : -90, -82, 13, '#ffe2b0', 'rgba(50,20,6,.9)'); });
  const gl = g.createRadialGradient(-25, 26, 3, -25, 26, 38); gl.addColorStop(0, q.lab ? `hsl(${q.lab * 500 % 360} 90% 66%)` : 'rgba(150,90,60,.5)'); gl.addColorStop(1, 'rgba(40,16,24,0)'); g.fillStyle = gl; g.beginPath(); g.arc(-25, 26, 38, 0, 7); g.fill(); label('?', -25, 27, 40, q.lab ? '#fffaf0' : '#b88a6a', NOGLOW); const gz = -2.4 + (q.lab ? Math.min(4.2, q.lab * 2) : 0); g.strokeStyle = '#c8382a'; g.lineWidth = 2; g.beginPath(); g.moveTo(60, 18); g.lineTo(60 + Math.cos(gz) * 11, 18 + Math.sin(gz) * 11); g.stroke();
  if (raw.sh_lever) { g.save(); g.translate(-92, 38); g.rotate(q.lab ? -2.2 * Math.min(1, q.lab * 5) : -.5 + (q.slot[0] && q.slot[1] && !still ? Math.sin(q.t * 6) * .12 : 0)); g.drawImage(raw.sh_lever, -20, -74, 40, 86); g.restore(); } g.restore();
  for (const f of q.fx) if (f.smoke !== undefined) { const x = f.lab ? W * 2 + 200 + f.x : W + STOVE[0] + f.x, y = oy + (f.lab ? 80 : STOVE[1]) + f.y, r = f.r * (1 + f.t * 1.4), a = .5 * (1 - f.t / 1.3), s_ = g.createRadialGradient(x, y, 0, x, y, r); s_.addColorStop(0, `rgba(255,250,240,${a})`); s_.addColorStop(1, 'rgba(255,250,240,0)'); g.fillStyle = s_; g.fillRect(x - r, y - r, r * 2, r * 2); }
  g.restore(); const sh_ = g.createLinearGradient(0, by, 0, by + 14); sh_.addColorStop(0, 'rgba(50,16,4,.5)'); sh_.addColorStop(1, 'rgba(50,16,4,0)'); g.fillStyle = sh_; g.fillRect(0, by, W, 14);
  // 两边的牌子
  const now = Math.round(q.to), nm = [q.mode === 'plate' ? '盘子' : '菜板', '灶台', '研发机']; for (const d of [-1, 1]) if (nm[now + d]) { const w = 27, h = nm[now + d].length * 19 + 32, x = d < 0 ? 0 : W - w, y = by + (now ? 90 : 78) - h / 2; g.save(); g.shadowColor = 'rgba(40,12,4,.5)'; g.shadowBlur = 6 * SC; g.fillStyle = '#7c3018'; g.beginPath(); g.roundRect(x, y, w, h, d < 0 ? [0, 12, 12, 0] : [12, 0, 0, 12]); g.fill(); g.restore(); label(d < 0 ? '‹' : '›', x + w / 2, y + 12, 24, '#ffd88a', NOGLOW); [...nm[now + d]].forEach((c, i) => label(c, x + w / 2, y + 33 + i * 19, 16, '#fff3dc', NOGLOW)); }
  // 冰窖
  if (raw.sh_tray) g.drawImage(raw.sh_tray, 0, TY, W, H - TY); const ks = kinds(), max = Math.max(0, ks.length * 64 - 376); q.tray = clamp(q.tray, 0, max); g.save(); g.beginPath(); g.roundRect(9, TY + 8, 382, 76, 9); g.clip(); ks.forEach((k, i) => { const x = 44 + i * 64 - q.tray, y = TY + 39; if (x < -40 || x > W + 40) return; g.fillStyle = 'rgba(40,80,110,.16)'; box(x - 29, TY + 11, 58, 70, 12); g.fill(); icon(k.f, x, y - 1, 46); const fs = Math.min(14, 14 * 54 / (g.font = '14px StarCN,system-ui,sans-serif', g.measureText(k.f.n).width)); label(k.f.n, x, TY + 72, fs, '#2a3a4a', NOGLOW); g.fillStyle = '#3a5a72'; g.beginPath(); g.arc(x + 21, TY + 19, 9, 0, 7); g.fill(); label(k.c, x + 21, TY + 20, 13, '#fff', NOGLOW); }); g.restore();
  for (const [on, x, s_] of [[q.tray > 4, 14, '‹'], [q.tray < max - 4, W - 14, '›']]) if (on) { g.fillStyle = 'rgba(58,90,114,.85)'; g.beginPath(); g.arc(x, TY + 46, 12, 0, 7); g.fill(); label(s_, x, TY + 45, 20, '#fff', NOGLOW); }
  for (const f of q.fx) if (f.t >= 0) { if (f.coin) coinDraw(f.x, f.y, 8); else if (f.s) { const u = f.t / 1.1; g.globalAlpha = 1 - u * u; digits(f.s, f.x, f.y - 26 * u, 36); g.globalAlpha = 1; } }
  if (drag && drag.f) icon(drag.f, drag.x, drag.y - 26, 70, 0, 1, 1, 'shock');
  if (q.ev && q.ev.i >= 0 && q.ev.r.fame) { const u = still ? 1 : ease(q.ev.t / 2.4 - .95 + .0) , a = clamp((q.ev.t - 2.4) * 5, 0, 1); g.globalAlpha = a; const s_ = (q.ev.fresh ? '新菜谱：' : '名菜：') + q.ev.r.fame; g.font = '21px StarCN,system-ui,sans-serif'; const w = g.measureText(s_).width + 40; box(W / 2 - w / 2, 414, w, 38, 19); g.fillStyle = '#e2553a'; g.fill(); label(s_, W / 2, 434, 21, '#fffaf0', NOGLOW); g.globalAlpha = 1; }
  if (q.say) { const a = clamp(Math.min(q.say.t * 8, (2.4 - q.say.t) * 4), 0, 1); g.globalAlpha = a; let fs = 17; g.font = fs + 'px StarCN,system-ui,sans-serif'; fs = Math.min(fs, fs * 350 / g.measureText(q.say.s).width); g.font = fs + 'px StarCN,system-ui,sans-serif'; const w = g.measureText(q.say.s).width + 30; box(W / 2 - w / 2, TY - 34, w, 30, 15); g.fillStyle = 'rgba(58,20,10,.9)'; g.fill(); label(q.say.s, W / 2, TY - 18, fs, '#fff3dc', NOGLOW); g.globalAlpha = 1; }
  g.save(); g.shadowColor = 'rgba(40,12,4,.5)'; g.shadowBlur = 6 * SC; g.shadowOffsetY = 2 * SC; box(12, 10, 84, 38, 12); g.fillStyle = '#fbf0d8'; g.fill(); g.restore(); label('去挖矿', 54, 30, 18, CH, NOGLOW); { const n = String(Math.round(q.shown)), w = [...n].reduce((v, c) => v + DIG.w[c], 0) * 34 / DIG.h; g.fillStyle = 'rgba(50,16,6,.66)'; box(148, 11, w + 58, 37, 18.5); g.fill(); coinDraw(166, 29.5, 14); digits(n, 190 + w / 2, 30, 34); }
  if (q.t < .7 && !still) { g.globalAlpha = 1 - ease(q.t / .7); g.fillStyle = '#ffe9b4'; g.fillRect(-20, -20, W + 40, H + 40); g.globalAlpha = 1; }
}
function pill(s, x, y, w, size = 17, c = '#7c3018') { g.save(); g.shadowColor = 'rgba(40,12,4,.45)'; g.shadowBlur = 5 * SC; g.shadowOffsetY = 2 * SC; const h = size * 1.75; box(x - w / 2, y - h / 2, w, h, h / 2); g.fillStyle = c; g.fill(); g.restore(); label(s, x, y + 1, size, '#fff3dc', NOGLOW); }
const inPill = (x, y, X, Y, w, h = 34) => Math.abs(x - X) < w / 2 + 4 && Math.abs(y - Y) < h / 2 + 3;
let drag = null;
cv.addEventListener('pointerdown', e => {
  if (!SH || SH.t < .3) return; const [x, y] = at(e), q = SH, by = topY(); try { cv.setPointerCapture(e.pointerId); } catch {}
  if (y >= TY) { const k = kinds()[Math.floor((x - 12 + q.tray) / 64)]; drag = {kind: 'tray', k, x0: x, y0: y, x, y, tray: q.tray}; return; }
  if (y < by) { drag = {kind: 'top', x0: x, y0: y, x, y}; return; }
  if (plating() && q.rise > .6) {            // 摆盘
    const X = x - DISH[0], Y = y - by - DISH[1], on = (X / 148) ** 2 + (Y / 124) ** 2 < 1, l = q.sel;
    if (q.tool >= 0 && on) { const n = q.tool < 3 ? {t: 's', c: q.tool, pts: [[X, Y]]} : {t: 'h', pts: []}; q.lay.push(n); drag = {kind: 'sauce', n, x, y, lx: X, ly: Y}; if (q.tool === 3) herb(n, X, Y); play('pop', .25, {rate: 1.6}); return; }
    if (q.tool < 0) {
      if (l && q.lay.includes(l)) { const r = sizeOf(l.f) * (l.n > 1 ? .42 : .56) + 6, hit_ = a => Math.hypot(X - l.x - Math.cos(a) * r, Y - l.y - Math.sin(a) * r) < 18; if (hit_(l.a - Math.PI / 4)) { drag = {kind: 'turn', l, x, y}; return; } if (hit_(l.a + Math.PI * .75)) { q.lay = q.lay.filter(o => o.t !== 'f' || o.src !== l.src); q.stock.push(l.f); q.sel = null; play('swing', .4, {rate: 1.5}); drag = null; return; } }
      const p = [...q.lay].reverse().find(o => o.t === 'f' && Math.hypot(o.x - X, o.y - Y) < sizeOf(o.f) * (o.n > 1 ? .30 : .42)); if (p) { q.sel = p; q.lay = q.lay.filter(o => o !== p).concat(p); drag = {kind: 'piece', l: p, dx: p.x - X, dy: p.y - Y, x, y}; play('pop', .35, {rate: 1.3}); return; }
    }
  }
  drag = {kind: 'bench', x0: x, y0: y, x, y, cam: q.cam};
});
function herb(n, X, Y) { for (let i = 0; i < 4; i++) n.pts.push([X + rnd(-11, 11), Y + rnd(-9, 9), rnd(0, 6), Math.floor(rnd(0, 3))]); }
cv.addEventListener('pointermove', e => {
  if (!SH || !drag) return; const d = drag, q = SH; [d.x, d.y] = at(e); const dx = d.x - d.x0, dy = d.y - d.y0, X = d.x - DISH[0], Y = d.y - topY() - DISH[1];
  if (d.kind === 'piece') { let x = X + d.dx, y = Y + d.dy; const k = Math.hypot(x / 140, y / 116); if (k > 1) { x /= k; y /= k; } d.l.x = x; d.l.y = y; return; }
  if (d.kind === 'turn') { d.l.a = Math.atan2(Y - d.l.y, X - d.l.x) + Math.PI / 4; return; }
  if (d.kind === 'sauce') { if (Math.hypot(X - d.lx, Y - d.ly) > (d.n.t === 'h' ? 13 : 4) && (X / 140) ** 2 + (Y / 116) ** 2 < 1) { d.lx = X; d.ly = Y; d.n.t === 'h' ? herb(d.n, X, Y) : d.n.pts.push([X, Y]); } return; }
  if (d.kind === 'bench' && Math.abs(dx) > 6) { d.moved = true; q.cam = clamp(d.cam - dx / W, -.12, 2.12); }
  if (d.kind === 'tray' && !d.f) { if (dy < -16 && d.k && Math.abs(dy) > Math.abs(dx) * .6) { d.f = take(d.k.f.n); play('pop', .5); } else if (Math.abs(dx) > 8) { d.moved = true; q.tray = d.tray - dx; } }
});
cv.addEventListener('wheel', e => { if (!SH) return; e.preventDefault(); if (at(e)[1] >= TY) SH.tray += e.deltaY + e.deltaX; else if (plating() && SH.sel) SH.sel.a += e.deltaY * .004; }, {passive: false});
const letGo = e => {
  const d = drag; drag = null; if (!SH || !d) return; const q = SH, {x, y} = d, dx = x - d.x0, by = topY(); if (['piece', 'turn', 'sauce'].includes(d.kind)) return;
  if (d.f) { if (y < by || y >= TY + 6) { q.stock.push(d.f); return; } return put(d.f); }
  if (d.kind === 'bench' && d.moved) { q.to = clamp(Math.abs(dx) > 46 ? Math.round(d.cam) - Math.sign(dx) : Math.round(d.cam), 0, 2); if (q.to !== Math.round(d.cam)) play('swing', .3, {rate: 1.3}); return; }
  if (d.moved || e.type === 'pointercancel') return;
  if (d.kind === 'tray') { if (d.k) { const f = take(d.k.f.n); if (f) put(f); } return; }
  if (d.kind === 'top') { if (x < 104 && y < 56) { SH = null; return start(); } if (q.ev && q.ev.i >= 0) { q.ev.lt = 9; return; } if (Math.hypot(x - 30, y - 362) < 26) { q.bell = 0; play('coin3', .8, {rate: 2.2}); } return; }
  const now = Math.round(q.to), wy = y - by, slide = n => { q.to = n; play('swing', .3, {rate: 1.3}); }, ty = now ? 90 : 78; if (x < 32 && now > 0 && Math.abs(wy - ty) < 46) return slide(now - 1); if (x > W - 32 && now < 2 && Math.abs(wy - ty) < 46) return slide(now + 1);
  if (now === 0 && x < 128 && wy < 42) { q.mode = q.mode === 'plate' ? 'cut' : 'plate'; q.sel = null; q.tool = -1; return play('swing', .4, {rate: 1.1}); }
  if (now === 1) {
    const P = POTS.find(p => Math.abs(x - p[3]) < 30 && Math.abs(wy - p[4]) < 36); if (P) { if (P[0] === q.pot.m) return; if (q.pot.items.length) return tell('锅里还有东西，先盛出来'); q.pot.m = P[0]; q.pot.swap = 0; play('lid', .7, {rate: 1.1}); return tell({煎: '煎：香一点，脆一点', 炒: '炒：更入味，会咸一点', 炸: '炸：最脆，也最油', 蒸: '蒸：变软，去油'}[P[0]]); }
    if (Math.hypot(x - STOVE[0], wy - STOVE[1]) < 92) dishUp();
  } else if (now === 0 && q.mode === 'cut') {
    const b = q.board; if (!b) return; if (inPill(x, wy, 116, 152, 74)) { if (intoPot(b.f, b.n)) { q.board = null; q.to = 1; } else tell('锅里最多放三样'); return; } if (inPill(x, wy, 204, 152, 74)) { if (new Set(q.lay.filter(l => l.t === 'f').map(l => l.src)).size >= 4) return tell('一盘最多四样'); q.board = null; return toDish(b.f, '生', b.n); }
    if (x < 312 && q.chop > .12) { if (b.n >= 4) return tell('已经切成四块了'); q.chop = 0; b.n++; play('thump', .55, {rate: 1.6 + b.n * .08}); }
  } else if (now === 0) {
    const t = TOOLY.findIndex(v => Math.abs(wy - v) < 24); if (x < 58 && t >= 0) { q.tool = q.tool === t ? -1 : t; q.sel = null; play('pop', .4, {rate: 1.4}); if (q.tool >= 0) tell(t < 3 ? '在盘子上画，再点一下瓶子放回去' : '在盘子上撒欧芹'); return; }
    if (inPill(x, wy, 30, 255, 48, 24)) { const gone = new Set(); for (const l of q.lay) if (l.t === 'f' && !gone.has(l.src)) { gone.add(l.src); q.stock.push(l.f); } q.lay = []; q.sel = null; q.tool = -1; return play('swing', .5); } if (inPill(x, wy, 358, 250, 74)) return serve(); q.sel = null;
  } else if (x < 160 && wy > 50 || q.slot[0] && q.slot[1]) { if (!(q.slot[0] && q.slot[1])) return tell('先放两个食材进漏斗'); if (!q.lab) { q.lab = .001; play('lid', .7, {rate: .7}); play('steam', .8); } }
};
cv.addEventListener('pointerup', letGo); cv.addEventListener('pointercancel', letGo);
addEventListener('keydown', e => { if (!SH) return; if (e.key === 'ArrowLeft') SH.to = Math.max(0, Math.round(SH.to) - 1); else if (e.key === 'ArrowRight') SH.to = Math.min(2, Math.round(SH.to) + 1); });
function draw(real) {""")
R("/*TASTE*/",json.dumps(TASTE,ensure_ascii=False))
R("  if (TR) drawTrip(real);","  if (SH) drawShop(real); if (TR) drawTrip(real);")
i=s.index("  if (t >= T_.end && !q.done)"); j=s.index("\n",i); s=s[:i]+"  if (t >= T_.end && !q.done) { q.done = true; return openShop(L); }"+s[j:]
R("  TR = null; $('home').hidden = true;","  TR = null; SH = null; $('home').hidden = true;")
R('<button id="home" hidden>','<button id="home">')
R("$('home').addEventListener('click', goHome);","$('home').addEventListener('click', () => load.then(() => S.mode === 'end' && S.show ? goHome() : openShop()));")
R("cv.style.cursor = B ?","cv.style.cursor = B || SH ?")
R("window.dig = {goHome,","window.dig = {judge, tasteOf, GUESTS, FULL, openShop, get shop() { return SH; }, mint, legPrice, PRICE, LEG, goHome,")
