# 餐厅：前台接客点餐，后厨听食材的脾气搭配，按铃变成一盘水彩的菜
TASTE0=json.load(open('taste.json'))
KFOOD=['pea','bacon','nur','thu','pretzel','schnitzel','cake','knuckle','kraut','gurke','brot','ball','emm','brie','mozz','crois','bagu','bagel','roll','herb','ketchup','mustard','cream','plate']
for _k,_v in TASTE0['菜'].items():
    ART['m_'+_v['图']]=uri(Image.open('m_'+_v['图']+'.png').convert('RGBA'),84); ART['q_'+_v['图']]=uri(Image.open('q_'+_v['图']+'.png').convert('RGBA'),70)
for k in('ck_cover','ck_shell'): ART[k]=uri(Image.open(k+'.png').convert('RGBA'),82)
for k in('k_front','k_desk'): ART[k]=jpg(k+'.jpg')
for k in ['k_crates','k_ticket','k_talk','k_bell','k_home','k_pan','k_wok','k_fry','k_steam']+['d_'+n for n in KFOOD]+['p_'+n for n in('oma','student','opa','tourist','boss')]: ART[k]=uri(Image.open(k+'.png').convert('RGBA'),84)
TASTE=json.load(open('taste.json')); assert all(n in _n for n in [*TASTE['口味'],*TASTE['变种']]) and all(x in TASTE['口味'] for k in TASTE['名菜'] for x in k.split('+')); TASTE.pop('说明')
FOLK=json.load(open('folk.json'))
R("function draw(real) {","""let SH = null;                               // 餐厅。room：0 前台，1 后厨
const TASTE = /*TASTE*/, FOLK = /*FOLK*/, DIM = ['油', '咸', '酸', '甜', '脆'];
// 每位客人：说的话、心里想的（每项平均要在几到几之间）、再问一句的时候多说的
const GUESTS = [
  {s: 'oma', n: '老奶奶', hi: '孩子，这店又开了？', want: [['牙不好了，想吃点软的。', {脆: [0, 1.2]}, '抿一抿就能化的那种，别硌着我。'], ['医生叫我清淡点，别太油，别太咸。', {油: [0, 2.4], 咸: [0, 2.6]}, '你爷爷以前总给我多放一勺油，可别学他。'], ['想吃甜的，软乎乎的那种。', {甜: [2.6, 5], 脆: [0, 1.6]}, '像小时候过生日那样。']]},
  {s: 'student', n: '学生', hi: '还有吃的吗？随便什么都行！', want: [['饿死了，要又油又香的！', {油: [3.6, 5]}, '越流油越好，我今天跑了十公里。'], ['想吃嘎嘣脆的！', {脆: [3.4, 5]}, '咬下去要有声音，不然不算吃过。'], ['考完试了，来点甜的庆祝一下！', {甜: [3.4, 5]}, '甜得让我忘掉最后一题。']]},
  {s: 'opa', n: '大胡子', hi: '哟，换了个小的掌勺。', want: [['来点咸的，我要下酒。', {咸: [3.5, 5]}, '咸到我想再要一杯。'], ['肉要油，可是别把我吃腻了。', {油: [3, 5], 酸: [2.4, 5]}, '你爷爷有个办法，旁边放点酸的。'], ['要脆的，咬起来得有声音。', {脆: [3.4, 5]}, '我胡子底下牙还好着呢。']]},
  {s: 'tourist', n: '游客', hi: '你好！地图上没有这家店！', want: [['坐车坐得没胃口，想吃点酸的。', {酸: [3, 5]}, '酸得我眯眼睛都行。'], ['什么都行，就是别太咸。', {咸: [0, 2.4]}, '昨天那家咸得我喝了三瓶水。'], ['想吃点甜的，再拍张照。', {甜: [2.6, 5]}, '我朋友都说德国的蛋糕最好。']]},
  {s: 'boss', n: '上班族', hi: '一位。快一点就好。', want: [['中午吃得太油了，晚上清淡点。', {油: [0, 1.8]}, '开会的时候胃一直在响。'], ['今天很累，想吃点甜的。', {甜: [2.8, 5]}, '就一口，别告诉我老婆。'], ['要咸一点，脆一点。', {咸: [3, 5], 脆: [3, 5]}, '像薯片那样，可是要像顿饭。']]}];
const LINEUP = [[140, 436, .44], [292, 432, .33], [362, 428, .26]], GATE = [470, 428, .26], CH = '#4a2416', NOGLOW = 'rgba(0,0,0,0)', COOKT = 1.5;
const POTS = [['煎', '煎锅', 'k_pan', 36, 150], ['炒', '炒锅', 'k_wok', 36, 238], ['炸', '炸锅', 'k_fry', 364, 150], ['蒸', '蒸笼', 'k_steam', 364, 238]], SPICE = [['ketchup', '番茄酱'], ['mustard', '芥末'], ['cream', '奶油'], ['herb', '欧芹']], KY = 412, PL = [200, 226];
// 食材框：名字、里面放哪些、左边、上边、宽
const CRATES = [['肉', ['bacon', 'nur', 'thu', 'ball', 'schnitzel', 'knuckle'], 6, 4, 388], ['面包', ['pretzel', 'brot', 'crois', 'bagu', 'bagel'], 6, 75, 388], ['蔬菜', ['pea', 'kraut', 'gurke'], 6, 146, 191], ['芝士', ['emm', 'brie', 'mozz'], 203, 146, 191], ['甜点', ['cake', 'roll'], 6, 217, 135], ['调味', null, 147, 217, 247]];
function icon(f, x, y, size, a = 0, sx = 1, sy = 1, mood = 'idle') {   // 画一个食材，不管大小都塞进 size 里
  const b = SPR[f.s + '-idle'], z = size / Math.max(b[4], b[5]), c = Math.cos(a), s_ = Math.sin(a), mx = (b[2] + b[4] / 2 + (b[6] ? b[6][0] : 0)) * z, my = (b[3] + b[5] / 2 + (b[6] ? b[6][1] : 0)) * z; sprite(f.s + '-' + mood, x - (mx * c - my * s_), y - (mx * s_ + my * c), z, a, sx, sy);
}
const root = f => f.base || f;
function keep() { const q = SH, m = {}; for (const f of [...q.stock, ...q.plate.map(p => p.f)]) { const k = skey(f); m[k] = (m[k] || 0) + 1; } save.stock = m; save.gold = q.coins; store(); }
const RANK = [1, 3, 6, 10, 15], bowls = n => RANK.filter(v => n >= v).length;   // 一道菜做得越多，碗越满，也越值钱
function openShop(list) {
  const brought = list ? S.got.length : 0, got = Object.entries(save.stock || {}).flatMap(([k, n]) => Array.from({length: n}, () => unpack(k))); SH = {t: 0, room: 0, slide: 0, stock: got, line: [], plate: [], spice: -1, pot: '煎', cook: null, meal: null, coins: save.gold | 0, shown: save.gold | 0, sell: false, sure: '', bell: 9, fx: [], say: null, talk: null, scroll: {}, next: .2, served: 0, ev: null, wants: [], ate: {}, hint: false, take: false, swap: 1};
  SH.stock.forEach(f => icon(f, -999, -999, 10)); TR = null; $('panel').hidden = true; $('home').hidden = true; S.mode = 'end'; S.show = null; S.pops = []; S.air = []; save.know ??= {}; if (brought) tell('带回来 ' + brought + ' 样食材，都放进后厨的框里了');
  try { ac = ac || new (window.AudioContext || window.webkitAudioContext)(); ac.resume(); } catch {} rig();
}
const inCrate = c => { const m = new Map(); for (const f of SH.stock) if (c[1].includes(root(f).s)) m.set(f.n, {f: m.get(f.n) && m.get(f.n).f.v > f.v ? m.get(f.n).f : f, c: (m.get(f.n)?.c || 0) + 1}); return [...m.values()].sort((a, b) => a.f.v - b.f.v); };
function tell(s) { SH.say = {s, t: 0}; }
function newGuest() {
  const q = SH; let who; do who = Math.floor(Math.random() * GUESTS.length); while (q.line.some(p => p.who === who) || q.last === who); q.last = who; const W_ = GUESTS[who].want, n = q.wants[who] = ((q.wants[who] ?? Math.floor(Math.random() * W_.length)) + 1) % W_.length;
  q.line.push({who, want: W_[n], x: GATE[0], y: GATE[1], k: GATE[2], mood: 0, wink: rnd(1, 4), t: 0, ph: rnd(0, 6)});
}
const take = n => { let i = -1; SH.stock.forEach((f, k) => { if (f.n === n && (i < 0 || f.v < SH.stock[i].v)) i = k; }); return i < 0 ? null : SH.stock.splice(i, 1)[0]; };
const go = r => { if (SH.room !== r) { SH.room = r; play('swing', .4, {rate: r ? 1.1 : .9}); } };
// ---- 口味和脾气 ----
const baseTaste = f => { const v = TASTE.口味[root(f).n].slice(), o = TASTE.变种[f.n]; if (o) for (const [k, x] of Object.entries(o)) v[DIM.indexOf(k)] = x; return v; };
const tasteOf = (f, m) => baseTaste(f).map((v, i) => clamp(v + TASTE.做法[m][i], 0, 5));
const word = (i, v) => i === 4 ? v >= 4 ? '很脆' : v >= 2.5 ? '有点脆' : v <= 1 ? '很软' : '' : v >= 4 ? '很' + DIM[i] : v >= 2 ? '有点' + DIM[i] : v < 1 ? '不' + DIM[i] : '';
const knowText = f => { const k = save.know[f.n] || [], v = baseTaste(f); return k.map(i => word(i, v[i])).filter(Boolean).join('，'); };
function learn(f) { const k = save.know[f.n] ??= [], v = baseTaste(f), o = [0, 1, 2, 3, 4].filter(i => !k.includes(i)).sort((a, b) => v[b] - v[a]); k.push(...o.slice(0, 2)); }
const famous = (a, b) => TASTE.名菜[root(a).n + '+' + root(b).n] || TASTE.名菜[root(b).n + '+' + root(a).n] || '';
const cellW = (C, n) => n * 56 > C[4] - 30 && n * 56 < C[4] - 5 ? (C[4] - 30) / n : 56;   // 差一点点就挤一挤，差得多才能滑
function react(a, b) {                       // 两样放一起合不合得来：1 喜欢，-1 讨厌，0 没感觉
  const x = baseTaste(a), y = baseTaste(b), pair = (i, p, j, q) => x[i] >= p && y[j] >= q || y[i] >= p && x[j] >= q; const A = root(a).s, B_ = root(b).s;
  if (A === B_ || [A, B_].sort().join() === 'nur,thu') return -1; if (famous(a, b) || pair(0, 3, 2, 3) || pair(1, 3, 3, 4)) return 1; if (x[0] >= 4 && y[0] >= 4 || pair(3, 4, 2, 4)) return -1; if (x[4] >= 4 && y[4] <= 1 || y[4] >= 4 && x[4] <= 1) return 1; return 0;
}
const moodOf = i => { const P = SH.plate, r = P.map((p, j) => j === i ? 0 : react(P[i].f, p.f)); return r.includes(-1) ? -1 : r.includes(1) ? 1 : 0; };
const faced = (f, m) => { const s_ = root(f).s, k = m > 0 ? 'love' : m < 0 ? 'mad' : ''; return k && FACE[s_ + '-' + k + '-idle'] ? special(root(f), f.body || '', k) : f; };
function judge(plate, m, spice, c, ate) {    // 客人吃完怎么想。第一样是主角，用锅做；别的是配菜
  const F = plate.map((p, i) => ({f: p.f, v: tasteOf(p.f, i ? '生' : m)})), n = F.length, sauce = spice >= 0 && spice < 3 ? TASTE.酱[SPICE[spice][1]] : [0, 0, 0, 0, 0], avg = DIM.map((_, i) => { const a = F.reduce((a, x) => a + x.v[i], 0) / n, M_ = Math.max(...F.map(x => x.v[i])); return clamp((i === 4 ? a : a * .5 + M_ * .5) + sauce[i], 0, 5); }), top = i => F.reduce((a, x) => x.v[i] > a.v[i] ? x : a), low = i => F.reduce((a, x) => x.v[i] < a.v[i] ? x : a), good = [], bad = [], tags = [];
  let s_ = 45; const want = c.want[1];
  for (const [d, [lo, hi]] of Object.entries(want)) { const i = DIM.indexOf(d), v = avg[i], off = v < lo ? v - lo : v > hi ? v - hi : 0; if (!off) { s_ += 30 / Object.keys(want).length; good.push([3, [hi < 3 ? '一点不油，舒服。' : '油得正好，香！', '咸淡刚刚好。', '酸得真开胃。', '甜到心里去了。', hi < 3 ? '软软的，正合适。' : '脆！就是这个声音。'][i]]); } else { s_ -= Math.min(28, 10 + 8 * Math.abs(off)); bad.push([Math.abs(off) + 1, off > 0 ? [top(0).f.n + '太油了。', top(1).f.n + '咸得我要喝水。', top(2).f.n + '酸得我眯眼睛。', '太甜了点。', top(4).f.n + '太硬，我咬不动。'][i] : ['不够油，吃着没劲。', '淡了点，再咸些就好了。', '要是再酸一点就好了。', '再甜一点就好了。', low(4).f.n + '软塌塌的，我想要脆的。'][i]]); } }
  const oil = F.find(x => x.v[0] >= 3.5), sour = F.find(x => x.v[2] >= 3), salt = F.find(x => x.v[1] >= 3), sweet = F.find(x => x.v[3] >= 3), hard = F.find(x => x.v[4] >= 4), soft = F.find(x => x.v[4] <= 1);
  if (oil && sour && oil !== sour) { s_ += 12; tags.push('解腻'); good.push([2.5, oil.f.n + '这么油，配' + sour.f.n + '正好不腻。']); } else if (avg[0] >= 3.8 && !sour) { s_ -= 12; bad.push([1.4, '有点腻，要是配点酸的就好了。']); }
  if (salt && sweet && salt !== sweet) { s_ += 8; tags.push('又咸又甜'); good.push([1.5, '又咸又甜，没想到还挺配。']); } if (hard && soft && hard !== soft) { s_ += 8; tags.push('有脆有软'); good.push([1.2, '有脆的有软的，嚼着有意思。']); } if (n === 1) { s_ -= 10; bad.push([.8, '就这一样？有点单调。']); } if (new Set(F.map(x => root(x.f).n)).size < n) s_ -= 8;
  let fame = ''; for (const a of F) for (const b of F) if (a !== b) fame ||= famous(a.f, b.f); if (fame) { s_ += 10; tags.push('名菜'); good.push([4, '这不是' + fame + '吗！地道！']); } if (spice >= 0) s_ += 3;
  const sig = F.map(x => root(x.f).n).sort().join('+'), again = (ate || []).includes(sig); if (again) { s_ -= 26; bad.push([9, '又是这个？上次吃过了。']); }
  s_ = Math.round(clamp(s_, 5, 100)); good.sort((a, b) => b[0] - a[0]); bad.sort((a, b) => b[0] - a[0]); const lines = []; if (again) lines.push(bad.shift()[1]); if (s_ >= 58 && good.length) lines.push(good[0][1]); if (bad.length && lines.length < 2) lines.push(bad[0][1]); if (!lines.length) lines.push(good.length ? good[0][1] : '嗯，能吃饱。');
  const sum = F.reduce((a, x) => a + x.f.v, 0), pay = Math.max(1, Math.round(sum * (.5 + s_ / 100 * 1.3) * (fame ? 1.3 + .08 * bowls((save.cook || {})[fame]?.n || 0) : 1))); return {s: s_, tags, tier: Math.min(2, tags.length), fame, lines, pay, F, avg, sig};
}
// ---- 成品：水彩的菜 ----
const inked = new Map();
function plated(s_, m) {                     // 做法会改颜色：煎的焦，炒的亮，炸的金黄，蒸的白
  const key = s_ + m, im = raw['d_' + s_]; if (inked.has(key) || !im) return inked.get(key); const c = document.createElement('canvas'), q = c.getContext('2d'), Z = c.width = c.height = im.width; q.drawImage(im, 0, 0); q.globalCompositeOperation = 'source-atop'; const R_ = k => dice(s_ + m, k);
  if (m === '煎') { const h = q.createLinearGradient(0, 0, Z, Z); h.addColorStop(0, 'rgba(120,50,10,0)'); h.addColorStop(1, 'rgba(90,30,6,.26)'); q.fillStyle = h; q.fillRect(0, 0, Z, Z); }
  if (m === '炒') { q.fillStyle = 'rgba(140,60,0,.12)'; q.fillRect(0, 0, Z, Z); for (let i = 0; i < 26; i++) { q.strokeStyle = i % 2 ? '#4f8f34' : '#86b84a'; q.lineWidth = 3; q.beginPath(); q.ellipse(Z * (.2 + .6 * R_(i)), Z * (.25 + .5 * R_(i + 60)), 6, 4, R_(i + 9) * 3, 0, 7); q.stroke(); } }
  if (m === '炸') { q.fillStyle = 'rgba(238,160,30,.26)'; q.fillRect(0, 0, Z, Z); for (let i = 0; i < 260; i++) { q.fillStyle = i % 2 ? 'rgba(255,226,150,.55)' : 'rgba(170,84,12,.30)'; q.beginPath(); q.arc(R_(i) * Z, R_(i + 300) * Z, 1.5 + R_(i + 700) * 3, 0, 7); q.fill(); } }
  if (m === '蒸') { q.fillStyle = 'rgba(255,252,244,.24)'; q.fillRect(0, 0, Z, Z); } inked.set(key, c); return c;
}
const shadeOf = new Map(), mealC = document.createElement('canvas'), mealG = mealC.getContext('2d'); mealC.width = mealC.height = 600;
function shadow(s_) { if (shadeOf.has(s_)) return shadeOf.get(s_); const im = raw['d_' + s_]; if (!im) return null; const c = document.createElement('canvas'), q = c.getContext('2d'); c.width = c.height = im.width; q.drawImage(im, 0, 0); q.globalCompositeOperation = 'source-in'; q.fillStyle = 'rgba(92,64,84,1)'; q.fillRect(0, 0, c.width, c.height); shadeOf.set(s_, c); return c; }
function drawMeal(M_, x, y, w, gone = 0) {   // w：盘子图多宽。gone：吃掉多少
  g.save(); g.translate(x, y); const u = w / 12.4, sh = calm.matches ? 0 : SH.t; g.fillStyle = 'rgba(70,36,16,.26)'; g.beginPath(); g.ellipse(w * .035, w * .055, w * .465, w * .345, 0, 0, 7); g.fill(); if (raw.d_plate) g.drawImage(raw.d_plate, -w / 2, -w / 2, w, w);
  const own = M_.r.fame && raw['m_' + TASTE.菜[M_.r.fame].图];
  if (own) {
    if (gone < .98) { mealG.globalCompositeOperation = 'source-over'; mealG.clearRect(0, 0, 600, 600); mealG.drawImage(own, 0, 0, 600, 600); if (gone > 0) { mealG.globalCompositeOperation = 'destination-out'; for (let i = 0; i < 26; i++) { const a = dice(M_.r.fame, i) * 6.28, rr_ = 40 + 190 * (1 - i / 26), k = clamp(gone * 26 - i, 0, 1); if (k <= 0) continue; mealG.beginPath(); mealG.arc(300 + Math.cos(a) * rr_, 290 + Math.sin(a) * rr_ * .72, 88 * k, 0, 7); mealG.fill(); } } g.drawImage(mealC, -w / 2, -w / 2, w, w); }
    if (gone < .4) { const F_ = M_.plate, two = TASTE.菜[M_.r.fame].料, ex = F_.filter(p => !two.includes(root(p.f).n)).map(p => [root(p.f).s, 2.9, -2.5, .62]); if (M_.spice >= 0) ex.push([SPICE[M_.spice][0], -3.2, 2.35, .42]); for (const [n, X, Y, k] of ex) { const m = raw['d_' + n], W_ = 6.1 * u * k; if (m) g.drawImage(m, X * u - W_ / 2, Y * u - W_ / 2, W_, W_); } }
  }
  const P = own ? [] : M_.plate, at_ = [[[0, .1, 1.42]], [[-1.55, .55, 1.16], [1.85, -.55, 1.02]], [[-1.35, 1.0, 1.10], [2.0, .35, .92], [.25, -1.75, .90]]][P.length - 1] || [], it = P.map((p, i) => ({s: root(p.f).s, m: i ? '生' : M_.m, at: at_[i]})); if (M_.spice >= 0 && !own) it.push({s: SPICE[M_.spice][0], m: '生', at: P.length === 1 ? [2.7, 1.1, .62] : P.length === 2 ? [.9, 1.95, .60] : [-2.9, -1.15, .56]}); if (M_.r.tier && M_.spice !== 3 && !own) it.push({s: 'herb', m: '生', at: P.length === 3 ? [2.75, 2.1, .5] : [-2.2, -1.7, .52]});
  it.sort((a, b) => a.at[1] - b.at[1]); const left = it.length - Math.floor(gone * (it.length + .99));
  it.forEach((q, i) => { if (i >= left) return; const [X, Y, k] = q.at, W_ = 6.1 * u * k, c = q.m === '生' ? raw['d_' + q.s] : plated(q.s, q.m), s_ = shadow(q.s); if (!c) return; const px = X * u - W_ / 2, py = Y * u * .9 - W_ / 2 - .3 * u; if (s_) { g.globalAlpha = .34; g.drawImage(s_, px + W_ * .035, py + W_ * .05, W_, W_); g.globalAlpha = 1; } g.drawImage(c, px, py, W_, W_); });
  if (gone < .5 && !calm.matches) for (let i = 0; i < 3 + M_.r.tier * 2; i++) { const v = (sh * .28 + i / 5) % 1; g.globalAlpha = .34 * Math.sin(v * Math.PI); g.drawImage(STEAM, (i - 2) * u * 1.5 + Math.sin(sh * 1.2 + i * 2) * 8 - u * 1.6, -u * 2 - v * u * 5 - u * 1.6, u * 3.2, u * 4); } g.globalAlpha = 1;
  if (M_.r.tier === 2 && !gone) for (let i = 0; i < 9; i++) { const a = i * .7 + sh * .25, r = w * (.44 + .05 * Math.sin(i * 3)), z = 3 + 3.5 * Math.abs(Math.sin(sh * 2.4 + i * 1.9)); g.fillStyle = '#f2b632'; g.save(); g.translate(Math.cos(a) * r, Math.sin(a) * r * .74); g.beginPath(); for (let j = 0; j < 8; j++) { const q = j % 2 ? z * .32 : z * 1.5, b = j * Math.PI / 4; g.lineTo(Math.cos(b) * q, Math.sin(b) * q); } g.fill(); g.restore(); } g.restore();
}
function addFood(f) {
  const q = SH; if (q.cook || q.meal) { q.stock.push(f); return; } if (q.plate.length >= 3) { q.stock.push(f); play('lid', .4); return tell('一盘最多三样'); }
  q.plate.push({f, t: 0, x: 200, y: KY}); keep(); play('pop', .6, {rate: .9 + q.plate.length * .12}); q.talk = {f, t: 0}; const i = q.plate.length - 1, m = moodOf(i); if (m) { play(m > 0 ? 'coin2' : 'thump', .55, {rate: m > 0 ? 1.7 : .7, at: .18}); for (const [j, p] of q.plate.entries()) if (j !== i && react(f, p.f)) q.fx.push({mood: react(f, p.f), a: i, b: j, t: 0}); }
}
function ring() {
  const q = SH, c = q.line[0]; if (q.cook) return; if (q.meal) return serve(); if (!q.plate.length) return tell('盘子还是空的，先挑一样当主角'); if (!c || c.far > 14) return tell('还没有客人');
  if (!q.take) return tell('先去前台问问客人想吃什么'); q.bell = 0; play('coin3', .8, {rate: 2.2}); q.cook = {t: 0, hit: 0}; q.talk = null;
}
function serve() { const q = SH, c = q.line[0]; if (!q.meal || !c || q.ev) return; q.ev = {c, meal: q.meal, r: q.meal.r, t: 0, i: -1, lt: 0, pops: 0}; (q.ate[c.who] ??= []).push(q.meal.r.sig); q.meal = null; q.plate = []; q.spice = -1; keep(); go(0); play('coin3', .7, {rate: 2.2}); }
function evStep(dt) {                        // 端上去、吃、说感想、付钱
  const q = SH, e = q.ev, c = e.c, r = e.r; e.t += dt; if (e.i < 0) { c.eat = e.t > 1.1 && e.t < 3; if (e.t > 1.1 + e.pops * .45 && e.t < 2.9) { e.pops++; play('pop', .3, {rate: .7 + Math.random() * .3}); } if (e.t > 3.1) { c.eat = false; e.i = 0; e.lt = 0; c.mood = r.s >= 58 ? 1 : r.s < 38 ? -1 : 0; c.joy = .01; play(r.s >= 58 ? 'perfect' : 'lid', r.s >= 58 ? .5 : .4, {rate: r.s >= 58 ? 1 : .6}); for (const x of r.F) learn(x.f); note(c, r); store(); } return; }
  if (c.joy && (c.joy += dt) > 1.05) c.joy = 0; e.lt += dt; if (e.lt > 3.4) { e.lt = 0; e.i++; }
  if (e.i >= r.lines.length) { play(r.s >= 58 ? 'cash' : 'coin1', .8); q.coins += r.pay; q.served++; keep(); for (let n = 0; n < Math.min(14, 4 + r.pay / 4); n++) q.fx.push({coin: true, x: c.x + rnd(-20, 20), y: 400, vx: rnd(-70, 70), vy: rnd(-260, -120), t: -n * .03}); q.fx.push({s: '+' + r.pay, x: c.x, y: 300, t: 0}); c.gone = 0; q.ev = null; q.take = q.hint = false; }
}
const dishName = r => r.fame || (r.F.length === 1 ? '一盘' + r.F[0].f.n : r.F[0].f.n + '配' + r.F.slice(1).map(x => x.f.n).join('和'));
function note(c, r) {                        // 客人在评分册上写一笔，菜谱上记一次
  const h = Math.max(1, Math.round(r.s / 20)), R_ = (save.rev ??= {})[GUESTS[c.who].s] ??= {n: 0, sum: 0, top: null, list: []}, d = dishName(r); R_.n++; R_.sum += h; if (!R_.top || r.s > R_.top[1]) R_.top = [d, r.s]; R_.list.unshift([d, h, r.lines[0]]); R_.list.length = Math.min(4, R_.list.length);
  if (r.fame) { const k = (save.cook ??= {})[r.fame] ??= {n: 0, best: 0, pay: 0}, was = bowls(k.n); k.n++; k.best = Math.max(k.best, h); k.pay = Math.max(k.pay, r.pay); if (bowls(k.n) > was && was) tell(r.fame + '：第 ' + bowls(k.n) + ' 只碗满了，以后卖得更贵'); }
}
function shopStep(dt) {
  const q = SH; q.t += dt; q.bell += dt; q.swap = Math.min(1, q.swap + dt * 4); q.slide += (q.room - q.slide) * Math.min(1, dt * 10); if (q.say && (q.say.t += dt) > 2.8) q.say = null; if (q.talk && (q.talk.t += dt) > 3.4) q.talk = null; q.shown += (q.coins - q.shown) * Math.min(1, dt * 7); for (const p of q.plate) p.t += dt;
  if (q.line.length < 3 && (q.next -= dt) <= 0) { newGuest(); q.next = .9; } if (q.ev) evStep(dt);
  if (q.cook) { const k = q.cook, was = k.t; k.t += dt; const hit = v => was < v && k.t >= v; if (hit(.42)) { play('thump', .7, {rate: .9}); play('steam', .8, {rate: q.pot === '蒸' ? .8 : 1.2}); } if (hit(.9)) play('steam', .5, {rate: q.pot === '炸' ? 1.8 : 1.4}); if (hit(.42 + COOKT)) { const c = q.line[0], r = judge(q.plate, q.pot, q.spice, c, q.ate[c.who]); q.meal = {plate: q.plate.map(p => ({f: p.f})), m: q.pot, spice: q.spice, r, t: 0}; q.cook = null; play(r.tier === 2 ? 'tadaBig' : r.tier ? 'tada' : 'pop', r.tier ? .8 : .7); if (r.tier) S.shake = 5 * r.tier; if (r.fame && !(save.cook ??= {})[r.fame]) { save.cook[r.fame] = {n: 0, best: 0, pay: 0}; q.meal.fresh = true; store(); } } }
  if (q.meal) q.meal.t += dt;
  let n = 0; for (const c of q.line) { c.t += dt; if ((c.wink -= dt) < -.13) c.wink = rnd(1.8, 4.5); const go_ = c.gone > .5; if (c.gone >= 0) c.gone += dt; const to = go_ ? [-140, 440, .44] : LINEUP[n]; if (!go_) n++; const d = Math.hypot(to[0] - c.x, to[1] - c.y), v = Math.min(1, dt * (go_ ? 210 : 190) / Math.max(1, d)); c.x += (to[0] - c.x) * v; c.y += (to[1] - c.y) * v; c.k += (to[2] - c.k) * v; c.walk = d > 3; c.far = d; } q.line = q.line.filter(c => c.x > -135);
  for (const f of q.fx) { f.t += dt; if (f.t < 0) continue; if (f.coin) { if (f.t < .42) { f.vy += 760 * dt; f.x += f.vx * dt; f.y += f.vy * dt; } else { const k = Math.min(1, dt * 13); f.x += (166 - f.x) * k; f.y += (29 - f.y) * k; if (Math.hypot(f.x - 166, f.y - 29) < 8) { f.t = 99; play('coin' + Math.floor(Math.random() * 5), .35, {rate: 1.3}); } } } } q.fx = q.fx.filter(f => f.t < (f.coin ? 3 : f.mood ? 1.3 : 1.1));
}
function guest(c) {                          // 绘本里的人。眼睛和嘴在这里画，会看、会眨、会嚼
  const G_ = GUESTS[c.who], F = FOLK[G_.s], m = raw['p_' + G_.s], still = calm.matches; if (!m) return; const hop = c.walk && !still ? Math.abs(Math.sin(c.t * 8)) * 9 * c.k : 0, joy = c.joy > 0 && c.mood > 0 && !still ? Math.abs(Math.sin(c.joy * 9)) * 16 * c.k : 0, br = still ? 0 : c.eat ? Math.sin(c.t * 13) * .008 : Math.sin(c.t * 2 + c.ph) * .005;
  g.save(); g.translate(c.x, c.y - hop - joy); g.rotate(c.walk && !still ? Math.sin(c.t * 8) * .025 : 0); g.scale(c.k, c.k * (1 + br)); g.translate(-325, -820); g.drawImage(m, 0, 0, 640, 820); const ink = '#2b150c', [x1, x2, y] = F.eye, look = Math.sin(c.t * .6 + c.ph), ox = c.eat ? 0 : look * 3, oy = c.eat || SH.ev ? 3 : 0; g.lineCap = 'round';
  for (const x of [x1, x2]) { if (c.mood > 0) { g.strokeStyle = ink; g.lineWidth = 5; g.beginPath(); g.arc(x, y + 5, 10, Math.PI * 1.15, Math.PI * 1.85); g.stroke(); } else if (c.wink < 0 || c.eat) { g.strokeStyle = ink; g.lineWidth = 5; g.beginPath(); g.moveTo(x - 9, y); g.quadraticCurveTo(x, y + 5, x + 9, y); g.stroke(); } else { g.fillStyle = ink; g.beginPath(); g.ellipse(x + ox, y + oy, F.r, F.r * 1.25, 0, 0, 7); g.fill(); g.fillStyle = 'rgba(255,255,255,.9)'; g.beginPath(); g.arc(x + ox - 2, y + oy - 3, 1.9, 0, 7); g.fill(); } }
  const [b1, b2, by] = F.bw, up = c.mood > 0 ? -7 : 0, an = c.mood < 0 ? 8 : 0; g.strokeStyle = F.brow; g.lineWidth = 8; for (const [x, d] of [[b1, 1], [b2, -1]]) { g.beginPath(); g.moveTo(x, by + up + 3 - an * .6); g.quadraticCurveTo(x + d * 20, by + up - 7, x + d * 42, by + up - 1 + an); g.stroke(); }
  const [mx, my] = F.mouth; g.strokeStyle = ink; g.fillStyle = '#8a2a20'; g.lineWidth = 5; if (F.hide) { if (c.mood > 0 || c.eat) { g.beginPath(); g.ellipse(mx, my + 4, 15, c.eat ? 4 + 5 * Math.abs(Math.sin(c.t * 13)) : 10, 0, 0, 7); g.fill(); g.stroke(); } } else if (c.eat) { g.beginPath(); g.ellipse(mx, my, 10, 3 + 6 * Math.abs(Math.sin(c.t * 13)), 0, 0, 7); g.fill(); g.stroke(); } else if (c.mood > 0) { g.beginPath(); g.moveTo(mx - 20, my - 4); g.quadraticCurveTo(mx, my + 26, mx + 20, my - 4); g.closePath(); g.fill(); g.stroke(); } else { g.beginPath(); c.mood < 0 ? (g.moveTo(mx - 15, my + 7), g.quadraticCurveTo(mx, my - 7, mx + 15, my + 7)) : (g.moveTo(mx - 16, my - 2), g.quadraticCurveTo(mx, my + 10, mx + 16, my - 2)); g.stroke(); }
  g.restore();
}
function heart(x, y, r, c) { g.fillStyle = c; g.beginPath(); g.moveTo(x, y + r * .9); g.bezierCurveTo(x - r * 1.5, y - r * .1, x - r * .8, y - r * 1.1, x, y - r * .35); g.bezierCurveTo(x + r * .8, y - r * 1.1, x + r * 1.5, y - r * .1, x, y + r * .9); g.fill(); }
function pill(s, x, y, w, size = 18, c = '#a8562c', ink = '#fff6e2') { const h = size * 2; g.save(); g.shadowColor = 'rgba(60,24,8,.32)'; g.shadowBlur = 4 * SC; g.shadowOffsetY = 2 * SC; box(x - w / 2, y - h / 2, w, h, h * .32); g.fillStyle = c; g.fill(); g.restore(); g.strokeStyle = 'rgba(43,21,12,.85)'; g.lineWidth = 1.7; g.stroke(); label(s, x, y + 1, size, ink, NOGLOW); }
const inPill = (x, y, X, Y, w, h = 38) => Math.abs(x - X) < w / 2 + 4 && Math.abs(y - Y) < h / 2 + 3;
function text(s_, x, y, size, width, col = CH, gap = 1.42) { const L = s_.split('\\n').flatMap(l => wrap(l, size, width)); g.textAlign = 'left'; g.textBaseline = 'middle'; g.font = size + 'px StarCN,system-ui,sans-serif'; g.fillStyle = col; L.forEach((l, i) => g.fillText(l, x, y + i * size * gap)); return L.length; }
function frontRoom() {                       // 前台
  const q = SH, still = calm.matches, m = raw.k_front; if (m) g.drawImage(m, 0, 0, W, H); if (!still) for (const x of [114.5, 296.5]) { const a = .16 + .05 * Math.sin(q.t * 7 + x) + .03 * Math.sin(q.t * 17 + x), l = g.createRadialGradient(x, 216, 4, x, 216, 92); l.addColorStop(0, `rgba(255,214,120,${a * 1.7})`); l.addColorStop(1, 'rgba(255,190,90,0)'); g.fillStyle = l; g.fillRect(x - 92, 124, 184, 184); }
  for (const c of q.line.slice().sort((a, b) => a.y - b.y)) guest(c); if (m) g.drawImage(m, 0, m.height * 434 / 700, m.width, m.height * 266 / 700, 0, 434, W, 266);
  const c = q.line.find(c => c.gone === undefined), e = q.ev; if (e) { const u = still ? 1 : ease(e.t / .5); drawMeal(e.meal, 150, 446 - 26 * (1 - u), 200, clamp((e.t - 1.2) / 1.8, 0, 1)); }
  if (raw.k_talk) g.drawImage(raw.k_talk, 6, 508, 388, 186); if (!c || c.far > 14 && !e) { label('下一位客人正在进来……', 200, 606, 18, '#a07a5a', NOGLOW); return; }
  label(GUESTS[c.who].n, 81, 529, 18, '#fff6e2', NOGLOW);
  if (e) { if (e.i < 0) label(e.t < 1.1 ? '请慢用' : '……', 200, 606, 22, CH, NOGLOW); else if (e.i < e.r.lines.length) { text(e.r.lines[e.i], 30, 574, 22, 340); for (let i = 0; i < 5; i++) heart(268 + i * 24, 530, 8.5, i < Math.round(e.r.s / 20) ? '#d8402f' : '#e4d0b0'); e.r.tags.forEach((s_, i) => pill(s_, 62 + i * 88, 662, 80, 14, '#5f8a44')); } return; }
  const n = text(q.hint ? c.want[2] : (c.first ??= GUESTS[c.who].hi) + '\\n' + c.want[0], 30, 566, 20, 340); if (q.take) { pill('去后厨', 200, 664, 150, 19); } else { pill('好，交给我', 122, 664, 156, 19); pill(q.hint ? '明白了' : '能再说说吗？', 292, 664, 150, 19, '#f3dfb4', CH); }
}
function kitchen_() {                        // 后厨
  const q = SH, still = calm.matches; if (raw.k_desk) g.drawImage(raw.k_desk, 0, 0, W, KY); g.fillStyle = '#5a321a'; g.fillRect(0, KY, W, H - KY); if (raw.k_desk) { g.globalAlpha = .45; g.drawImage(raw.k_desk, 0, KY, W, 380); g.globalAlpha = 1; }
  const c = q.line.find(c => c.gone === undefined); if (raw.k_ticket) g.drawImage(raw.k_ticket, 78, 52, 252, 62); if (c && q.take) { label(GUESTS[c.who].n, 116, 70, 13, '#a8562c', NOGLOW); const L = wrap(c.want[0], 15, 220); L.forEach((l, i) => label(l, 204, (L.length > 1 ? 78 : 92) + i * 17, 15, CH, NOGLOW)); } else label('还没接单', 204, 84, 16, '#a07a5a', NOGLOW);
  // 锅
  for (const [k, n, art, x, y] of POTS) { const on = q.pot === k, m = raw[art]; if (on) { box(x - 31, y - 40, 62, 82, 12); g.fillStyle = 'rgba(255,244,216,.92)'; g.fill(); g.strokeStyle = '#2b150c'; g.lineWidth = 1.8; g.stroke(); } if (m) { const h = 56, w = h * m.width / m.height; g.globalAlpha = on ? 1 : .86; g.drawImage(m, x - w / 2, y - 36, w, h); g.globalAlpha = 1; } label(n, x, y + 31, 15, on ? '#b8402a' : '#fff0d2', on ? NOGLOW : 'rgba(50,20,6,.9)'); }
  if (q.meal) {                              // 做好了
    const M_ = q.meal, u = still ? 1 : M_.t < .5 ? 1.18 - .18 * ease(M_.t / .5) + .06 * Math.sin(M_.t * 26) * (1 - M_.t / .5) : 1; if (M_.r.tier) { const l = g.createRadialGradient(200, 240, 30, 200, 240, 220); l.addColorStop(0, `rgba(255,236,160,${.35 * M_.r.tier})`); l.addColorStop(1, 'rgba(255,220,130,0)'); g.fillStyle = l; g.fillRect(0, 60, W, 350); } g.save(); g.translate(200, 236); g.scale(u, u); drawMeal(M_, 0, 0, 300); g.restore();
    const a = still ? 1 : clamp((M_.t - .3) * 4, 0, 1); g.globalAlpha = a; const s_ = M_.r.fame ? (M_.fresh ? '新菜谱：' : '名菜：') + M_.r.fame : ['做好了', '不错的搭配', '绝配！'][M_.r.tier]; g.font = '22px StarCN,system-ui,sans-serif'; pill(s_, 200, 134, g.measureText(s_).width + 40, 20, M_.r.tier ? '#c8442e' : '#a8562c'); g.globalAlpha = 1; if (!still && M_.t < .7) { g.globalAlpha = 1 - M_.t / .7; for (let i = 0; i < 9; i++) g.drawImage(STEAM, 200 + Math.cos(i * .7) * (40 + M_.t * 150) - 80, 230 + Math.sin(i * .7) * (30 + M_.t * 110) - 80, 160, 160); g.globalAlpha = 1; } pill('端给客人', 200, 378, 168, 22, '#4f8a3e');
    if (M_.fresh) { const v = M_.t - .75; if (v > 0) { if (v - lastReal <= 0) { play('thump', 1, {rate: .7}); S.shake = 12; } stamp(302, 318, still ? 1 : 1 + 1.4 * Math.exp(-v * 14), 1); } }
  } else {
    const w = 300; g.fillStyle = 'rgba(60,28,10,.24)'; g.beginPath(); g.ellipse(210, 252, w * .465, w * .345, 0, 0, 7); g.fill(); if (raw.d_plate) g.drawImage(raw.d_plate, 200 - w / 2, 236 - w / 2, w, w); const k = q.cook, P = q.plate, N = P.length, pos = [[[200, 224, 118]], [[152, 232, 96], [250, 232, 96]], [[148, 252, 84], [252, 252, 84], [200, 186, 80]]][N - 1] || [];
    if (!N) label(q.sell ? '点哪样，就卖掉哪样' : q.stock.length ? '挑一样当主角' : '没有食材了，出门去挖吧', 200, 230, 19, '#a8845e', NOGLOW);
    P.forEach((p, i) => { const tg = pos[i]; if (p.t < .02) { p.x = 200; p.y = 430; } const e = Math.min(1, .22 + p.t); p.x += (tg[0] - p.x) * e * .35; p.y += (tg[1] - p.y) * e * .35; let x = p.x, y = p.y, z = tg[2], a = 0; const m = moodOf(i); if (k) { const u = clamp(k.t / .42, 0, 1); x += (200 - x) * u; y += (226 - y) * u - Math.sin(u * Math.PI) * 90; a = u * 5; z *= 1 - .35 * u; if (k.t > .46) return; } else if (!still) { if (m < 0) x += Math.sin(q.t * 42) * 1.3; if (m > 0) y -= Math.abs(Math.sin(q.t * 5 + i)) * 5; } g.fillStyle = 'rgba(80,44,30,.22)'; if (!k) { g.beginPath(); g.ellipse(x + 4, tg[1] + z * .40, z * .42, z * .11, 0, 0, 7); g.fill(); } icon(faced(p.f, k ? 0 : m), x, y, z, a, 1, 1, m ? 'idle' : 'idle'); if (!k) label(i ? '配菜' : '主角', x, tg[1] + z * .56 + 6, 14, i ? '#a07a5a' : '#c8442e', 'rgba(255,248,232,.95)'); });
    if (q.spice >= 0 && !k) { const m = raw['d_' + SPICE[q.spice][0]]; if (m) g.drawImage(m, 276, 280, 62, 62); }
    for (const f of q.fx) if (f.mood && !k && pos[f.a] && pos[f.b]) { const x = (pos[f.a][0] + pos[f.b][0]) / 2, y = (pos[f.a][1] + pos[f.b][1]) / 2 - 34 - f.t * 26; g.globalAlpha = 1 - f.t / 1.3; if (f.mood > 0) heart(x, y, 15, '#d8402f'); else { g.strokeStyle = '#6a2a1a'; g.lineWidth = 4; g.lineCap = 'round'; for (let i = 0; i < 4; i++) { const a = i * 1.57 + .78; g.beginPath(); g.moveTo(x + Math.cos(a) * 5, y + Math.sin(a) * 5); g.lineTo(x + Math.cos(a) * 14, y + Math.sin(a) * 14); g.stroke(); } } g.globalAlpha = 1; }
    if (k) { const u = still ? 1 : ease(clamp(k.t / .3, 0, 1)), m = raw[POTS.find(p => p[0] === q.pot)[2]], sh_ = k.t > .42 && !still ? Math.sin(q.t * 46) * 2 : 0; if (m) { const h = 270, w_ = h * m.width / m.height; g.globalAlpha = u; g.drawImage(m, 200 - w_ / 2 + sh_, 226 - h * .43 - (1 - u) * 60, w_, h); g.globalAlpha = 1; } if (k.t < .46) P.forEach((p, i) => { const tg = pos[i], v = clamp(k.t / .42, 0, 1); icon(p.f, tg[0] + (200 - tg[0]) * v, tg[1] + (226 - tg[1]) * v - Math.sin(v * Math.PI) * 90, tg[2] * (1 - .35 * v), v * 5, 1, 1, 'shock'); }); else { const v = clamp((k.t - .42) / COOKT, 0, 1); P.forEach((p, i) => { const a = i * 2.1 + q.t * (q.pot === '炒' ? 5 : 1.4), r = N > 1 ? 34 : 0, hp = q.pot === '炒' && !still ? Math.abs(Math.sin(q.t * 9 + i * 1.7)) * 34 : 0; icon(p.f, 200 + Math.cos(a) * r, 224 + Math.sin(a) * r * .7 - hp, 74, Math.sin(q.t * 6 + i) * .2, 1, 1, 'shock'); }); for (let i = 0; i < 10; i++) { const t = (q.t * .9 + i / 10) % 1, z = 60 + t * 90; g.globalAlpha = Math.sin(t * Math.PI) * (.35 + .6 * v); g.drawImage(STEAM, 200 + Math.sin(i * 2.4) * 62 - z / 2, 236 - t * 120 - z / 2, z, z); } g.globalAlpha = clamp((v - .7) / .3, 0, 1); for (let i = 0; i < 7; i++) g.drawImage(STEAM, 200 + Math.cos(i * .9) * 60 - 130, 226 + Math.sin(i * .9) * 44 - 130, 260, 260); g.globalAlpha = 1; } }
    // 食材说话：脾气就是线索
    if (q.talk && !k) { const i = P.findIndex(p => p.f === q.talk.f), tg = pos[i]; if (tg) { const s_ = TASTE.脾气[root(q.talk.f).n], kn = knowText(q.talk.f), L = wrap(s_, 16, 190), w_ = 214, h = 16 + L.length * 22 + (kn ? 19 : 0), x = clamp(tg[0], 122, 278), y = tg[1] - tg[2] * .52 - h - 12, a = clamp(Math.min(q.talk.t * 7, (3.4 - q.talk.t) * 4), 0, 1); g.globalAlpha = a; g.fillStyle = '#fffaf0'; box(x - w_ / 2, y, w_, h, 14); g.fill(); g.strokeStyle = '#2b150c'; g.lineWidth = 1.8; g.stroke(); g.fillStyle = '#fffaf0'; g.beginPath(); g.moveTo(tg[0] - 8, y + h - 2); g.lineTo(tg[0], y + h + 11); g.lineTo(tg[0] + 8, y + h - 2); g.fill(); g.beginPath(); g.moveTo(tg[0] - 8, y + h); g.lineTo(tg[0], y + h + 11); g.lineTo(tg[0] + 8, y + h); g.stroke(); L.forEach((l, j) => label(l, x, y + 19 + j * 22, 16, CH, NOGLOW)); if (kn) label(kn, x, y + h - 14, 14, '#b8402a', NOGLOW); g.globalAlpha = 1; } }
    if (!k) { if (raw.k_bell) { const w_ = 86, sw = q.bell < .5 && !still ? Math.sin(q.bell * 40) * .1 * (1 - q.bell * 2) : N && q.take && !still ? Math.sin(q.t * 3) * .03 : 0; g.save(); g.translate(200, 398); g.rotate(sw); g.drawImage(raw.k_bell, -w_ / 2, -62, w_, 62.5); g.restore(); label('按铃出菜', 286, 388, 17, N ? '#fff3d4' : 'rgba(255,240,210,.6)', 'rgba(50,20,6,.9)'); } if (N || q.spice >= 0) pill('清空', 40, 384, 58, 15, '#f3dfb4', CH); pill(q.sell ? '不卖了' : '卖食材', 354, 332, 76, 15, q.sell ? '#c8442e' : '#f3dfb4', q.sell ? '#fff6e2' : CH); }
    if (raw.k_book1) g.drawImage(raw.k_book1, 12, 49, 54, 44.3); label('菜谱', 39, 97, 14, '#fff3d4', 'rgba(50,20,6,.9)');
  }
  // 食材框：一类一个
  g.save(); g.translate(0, KY); if (raw.k_crates) g.drawImage(raw.k_crates, 0, 2, 400, 287);
  for (const [i, C] of CRATES.entries()) { const [n, , x, y, w] = C; [...n].forEach((c, j) => label(c, x + 11.5, y + 35 + (j - (n.length - 1) / 2) * 17, 14, '#fff6e2', NOGLOW)); const L = C[1] ? inCrate(C) : SPICE.map((s_, j) => ({sp: j, n: s_[1]})), cw = cellW(C, L.length), max = Math.max(0, L.length * cw - (w - 30) - 1); const sc = q.scroll[i] = clamp(q.scroll[i] || 0, 0, max); g.save(); g.beginPath(); g.rect(x + 23, y + 5, w - 30, 58); g.clip();
    if (!L.length) label('空的', x + w / 2 + 10, y + 34, 14, 'rgba(120,80,40,.55)', NOGLOW);
    L.forEach((e, j) => { const X = x + 23 + cw * (j + .5) - sc, Y = y + 29; if (X < x - 20 || X > x + w + 30) return; if (e.f) { icon(e.f, X, Y, 40); let fs = 12.5; g.font = fs + 'px StarCN,system-ui,sans-serif'; fs = Math.min(fs, fs * 52 / g.measureText(e.f.n).width); if (q.sell) { coinDraw(X - 13, y + 56, 6.5); label(e.f.v, X + 6, y + 56, 14, '#b8402a', 'rgba(255,246,222,.95)'); } else label(e.f.n, X, y + 56, fs, CH, 'rgba(255,246,222,.9)'); g.fillStyle = '#7a3a20'; g.beginPath(); g.arc(X + 19, y + 13, 8, 0, 7); g.fill(); label(e.c, X + 19, y + 13.5, 12, '#fff', NOGLOW); } else { if (q.spice === e.sp) { box(X - 25, y + 6, 50, 56, 9); g.fillStyle = 'rgba(216,64,47,.20)'; g.fill(); } const m = raw['d_' + SPICE[e.sp][0]]; if (m) g.drawImage(m, X - 25, y + 3, 50, 50); label(e.n, X, y + 56, 12.5, CH, 'rgba(255,246,222,.9)'); } }); g.restore(); if (sc < max - 4) label('›', x + w - 9, y + 32, 22, '#7a3a20', 'rgba(255,246,222,.95)'); if (sc > 4) label('‹', x + 28, y + 32, 22, '#7a3a20', 'rgba(255,246,222,.95)'); }
  g.restore();
}
function stamp(x, y, k, a, s_ = '新菜') {     // 红印章
  g.save(); g.translate(x, y); g.rotate(-.2); g.scale(k, k); g.globalAlpha *= a; g.strokeStyle = g.fillStyle = '#c4322a'; g.lineWidth = 3.4; g.beginPath(); g.arc(0, 0, 32, 0, 7); g.fillStyle = 'rgba(255,246,226,.82)'; g.fill(); g.stroke(); g.lineWidth = 1.3; g.beginPath(); g.arc(0, 0, 27, 0, 7); g.stroke(); label(s_, 0, 1, 22, '#c4322a', NOGLOW); g.restore();
}
function drawShop(real) {
  shopStep(real); const q = SH, still = calm.matches, s_ = still ? q.room : q.slide; SC = cv.width / W; g.fillStyle = '#3a1c10'; g.fillRect(-20, -20, W + 40, H + 40);
  if (s_ < .995) { g.save(); g.translate(-s_ * W, 0); g.beginPath(); g.rect(0, 0, W, H); g.clip(); frontRoom(); g.restore(); } if (s_ > .005) { g.save(); g.translate((1 - s_) * W, 0); g.beginPath(); g.rect(0, 0, W, H); g.clip(); kitchen_(); g.restore(); }
  pill(q.room ? '前台' : '出门', 42, 28, 66, 16, '#f3dfb4', CH); if (!q.room && s_ < .5) { for (const [k, n, y] of [['k_book1', '菜谱', 58], ['k_book2', '评分', 116]]) { if (raw[k]) g.drawImage(raw[k], 10, y, 58, 47.6); label(n, 39, y + 48, 14, '#fff3d4', 'rgba(50,20,6,.9)'); } } if (!q.room && !q.ev) pill('后厨', 362, 78, 60, 16, '#f3dfb4', CH); { const n = String(Math.round(q.shown)), w = [...n].reduce((v, c) => v + DIG.w[c], 0) * 32 / DIG.h; box(150, 12, w + 56, 34, 11); g.fillStyle = 'rgba(66,28,12,.78)'; g.fill(); coinDraw(167, 29, 13); digits(n, 188 + w / 2, 29.5, 32); }
  for (const f of q.fx) if (f.t >= 0) { if (f.coin) coinDraw(f.x, f.y, 8); else if (f.s) { const u = f.t / 1.1; g.globalAlpha = 1 - u * u; digits(f.s, f.x, f.y - 26 * u, 38); g.globalAlpha = 1; } }
  if (q.say) { const a = clamp(Math.min(q.say.t * 8, (2.8 - q.say.t) * 4), 0, 1), y = q.room ? 322 : 486; g.globalAlpha = a; let fs = 16; g.font = fs + 'px StarCN,system-ui,sans-serif'; fs = Math.min(fs, fs * 350 / g.measureText(q.say.s).width); g.font = fs + 'px StarCN,system-ui,sans-serif'; const w = g.measureText(q.say.s).width + 30; box(W / 2 - w / 2, y - 16, w, 32, 11); g.fillStyle = 'rgba(58,24,10,.93)'; g.fill(); label(q.say.s, W / 2, y + 1, fs, '#fff3dc', NOGLOW); g.globalAlpha = 1; }
  if (q.t < .7 && !still) { g.globalAlpha = 1 - ease(q.t / .7); g.fillStyle = '#ffe9b4'; g.fillRect(-20, -20, W + 40, H + 40); g.globalAlpha = 1; }
}
let drag = null;
const crateAt = (x, y) => CRATES.findIndex(([, , a, b, w]) => x >= a && x < a + w && y >= KY + b && y < KY + b + 69);
cv.addEventListener('pointerdown', e => { if (!SH || B || SH.t < .3) return; const [x, y] = at(e); try { cv.setPointerCapture(e.pointerId); } catch {} const i = SH.room ? crateAt(x, y) : -1; drag = {x0: x, y0: y, x, y, i, sc: i < 0 ? 0 : SH.scroll[i] || 0}; });
cv.addEventListener('pointermove', e => { if (!SH || !drag) return; [drag.x, drag.y] = at(e); const dx = drag.x - drag.x0; if (Math.abs(dx) > 8) drag.moved = true; if (drag.i >= 0 && drag.moved) SH.scroll[drag.i] = drag.sc - dx; });
cv.addEventListener('wheel', e => { if (!SH || B || !SH.room) return; e.preventDefault(); const i = crateAt(...at(e)); if (i >= 0) SH.scroll[i] = (SH.scroll[i] || 0) + e.deltaY + e.deltaX; }, {passive: false});
const letGo = e => {
  const d = drag; drag = null; if (!SH || !d) return; const q = SH, {x, y} = d, dx = x - d.x0; if (d.i < 0 && Math.abs(dx) > 90) { if (dx < 0 && !q.room && !q.ev) go(1); else if (dx > 0 && q.room && !q.cook) go(0); return; } if (d.moved || e.type === 'pointercancel') return;
  if (inPill(x, y, 42, 28, 70)) { if (q.room) return q.cook ? 0 : go(0); return q.ev ? 0 : leave(); }
  if (x < 74 && y > 54 && y < 108 && !q.cook && !q.ev) return openCook(0); if (!q.room && x < 74 && y > 112 && y < 168 && !q.ev) return openCook(3);
  if (!q.room) {
    if (q.ev) { if (q.ev.i >= 0) q.ev.lt = 9; return; } if (inPill(x, y, 362, 78, 60)) return go(1); const c = q.line[0]; if (!c || c.far > 14) return;
    if (inPill(x, y, q.take ? 200 : 122, 664, 156)) { const first = !q.take && !save.met2; q.take = true; q.hint = false; go(1); if (first) { save.met2 = true; store(); tell('爷爷说：别看菜谱，看它们什么脾气'); } return; } if (!q.take && inPill(x, y, 292, 664, 150)) { q.hint = !q.hint; return play('pop', .5, {rate: 1.2}); } return;
  }
  if (q.cook) return; if (q.meal) { if (inPill(x, y, 200, 378, 168, 48) || y < KY && q.meal.t > .8) serve(); return; }
  if (d.i >= 0) { const C = CRATES[d.i], j = Math.floor((x - C[2] - 23 + (q.scroll[d.i] || 0)) / cellW(C, C[1] ? inCrate(C).length : 4)); if (x < C[2] + 22 || j < 0) return; if (!C[1]) { if (j < 4) { q.spice = q.spice === j ? -1 : j; play('pop', .5, {rate: 1.3}); } return; } const f = inCrate(C)[j]; if (!f) return;
    if (q.sell) { const one = q.stock.filter(k => k.n === f.f.n).sort((a, b) => a.v - b.v)[0], key = one.no ? one.n + one.no : ''; if (key && q.sure !== key) { q.sure = key; play('lid', .5); return tell('传说食材！再点一次，就卖 ' + one.v); } q.sure = ''; q.stock.splice(q.stock.indexOf(one), 1); q.coins += one.v; play('coin' + Math.floor(Math.random() * 5), .7, {rate: 1.1}); q.fx.push({s: '+' + one.v, x: 200, y: 200, t: 0}); for (let i = 0; i < 4; i++) q.fx.push({coin: true, x: x + rnd(-10, 10), y, vx: rnd(-50, 50), vy: rnd(-240, -140), t: -i * .04}); return keep(); }
    addFood(take(f.f.n)); return; }
  if (inPill(x, y, 354, 332, 76)) { q.sell = !q.sell; q.sure = ''; play('pop', .5, {rate: 1.1}); return q.sell ? tell('卖食材按成本价，做成菜更值钱') : undefined; }
  const P = POTS.find(p => Math.abs(x - p[3]) < 34 && Math.abs(y - p[4]) < 44); if (P) { q.pot = P[0]; play('lid', .7, {rate: 1.1}); return tell({煎: '煎主角：香一点，脆一点', 炒: '炒主角：更入味，会咸一点', 炸: '炸主角：最脆，也最油', 蒸: '蒸主角：变软，去油'}[P[0]]); }
  if (Math.abs(x - 200) < 130 && y > 330 && y < KY && Math.abs(x - 220) < 120) return ring(); if (inPill(x, y, 40, 384, 58)) { q.stock.push(...q.plate.map(p => p.f)); q.plate = []; keep(); q.spice = -1; q.talk = null; return play('swing', .5); }
  const i = q.plate.findIndex(p => Math.hypot(x - p.x, y - p.y) < 44); if (i >= 0) { const p = q.plate[i]; if (q.talk && q.talk.f === p.f) { q.plate.splice(i, 1); q.stock.push(p.f); q.talk = null; play('swing', .4, {rate: 1.4}); } else { q.talk = {f: p.f, t: 0}; play('pop', .4); } }
};
cv.addEventListener('pointerup', letGo); cv.addEventListener('pointercancel', letGo);
addEventListener('keydown', e => { if (!SH || SH.cook || B) return; if (e.key === 'ArrowLeft') go(0); else if (e.key === 'ArrowRight' && !SH.ev) go(1); });
function draw(real) {""")
R("/*TASTE*/",json.dumps(TASTE,ensure_ascii=False)); R("/*FOLK*/",json.dumps(FOLK))
R("  if (TR) drawTrip(real);","  if (SH) drawShop(real); if (TR) drawTrip(real);")
i=s.index("  if (t >= T_.end && !q.done)"); j=s.index("\n",i); s=s[:i]+"  if (t >= T_.end && !q.done) { q.done = true; return openShop(L); }"+s[j:]
R("  TR = null; $('home').hidden = true;","  TR = null; SH = null; $('home').hidden = true;")
R('<button id="home" hidden>','<button id="home">')
R("$('home').addEventListener('click', goHome);","$('home').addEventListener('click', () => load.then(() => S.mode === 'end' && S.show ? goHome() : openShop()));")
R("cv.style.cursor = B ?","cv.style.cursor = B || SH ?")
R("window.dig = {goHome,","window.dig = {judge, react, tasteOf, GUESTS, FULL, openShop, get shop() { return SH; }, mint, legPrice, PRICE, LEG, goHome,")
# 回餐厅的按钮：一块挂着的木招牌，画着亮灯的小屋
s=re.sub(r"#home\{height:62px;.*?#home\[hidden\]\{display:none\}","#home{width:148px;height:73px;border:0;background:var(--homeb) center/100% 100% no-repeat;color:#fff1cf;font-size:20px;padding:10px 8px 0 54px;text-shadow:0 1.5px 0 #4a200a,0 0 5px #4a200a99;filter:drop-shadow(0 3px 4px #5a2a1255);transform-origin:50% 0;transition:filter .15s;animation:swingsign 4.5s ease-in-out infinite}\n@keyframes swingsign{0%,100%{transform:rotate(-1.6deg)}50%{transform:rotate(1.6deg)}}\n@media (prefers-reduced-motion:reduce){#home{animation:none}}\n#home:hover{filter:brightness(1.1) saturate(1.1) drop-shadow(0 0 9px #ffc75a)}\n#home:active{animation:none;transform:translateY(2px) scale(.97)}\n#home[hidden]{display:none}",s,count=1,flags=re.S)
s=s.replace("+#go{width:188px;font-size:27px}","+#go{width:172px;font-size:26px}")
R("document.documentElement.style.setProperty('--btn',","document.documentElement.style.setProperty('--homeb', 'url(' + ART.k_home + ')'); document.documentElement.style.setProperty('--btn',")
# 开始页的蒙布上下薄一点，看得见新的山和地
R("#panel{color:#4a1424;background:#fbefdadb}","#panel{color:#4a1424;background:linear-gradient(#fbefda26,#fbefda55 14%,#fbefdad9 32%,#fbefdad9 58%,#fbefda66 80%,#fbefda33)}")
