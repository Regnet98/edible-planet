# 餐厅里面（样品）：客人排队、聊天框点单、柜台、左右滑的操作台、冰窖
for k in('sh_room','sh_bench','sh_tray'): ART[k]=jpg(k+'.jpg')
for k in('sh_counter','sh_pan','sh_knife','sh_plate','sh_mach','sh_lever'): ART[k]=uri(Image.open(k+'.png').convert('RGBA'),86)
for k in('oma','student','opa','tourist','boss'): i=Image.open(f'g_{k}.png').convert('RGBA'); ART['g_'+k]=uri(i.resize((i.width*3//4,i.height*3//4),Image.LANCZOS),86)
R("function draw(real) {","""let SH = null;                               // 餐厅。cam：操作台滑到哪，0 菜板，1 煎锅，2 研发机
const GUESTS = [{s: 'oma', glass: true, brow: '#a8a098'}, {s: 'student', brow: '#4a2a18'}, {s: 'opa', brow: '#a85a26', beard: true}, {s: 'tourist', brow: '#b8862a'}, {s: 'boss', brow: '#2a1a18'}];
const LINEUP = [[112, 352, .92], [250, 345, .60], [331, 339, .46]], GATE = [340, 330, .34], BY = 404, BH = 206, TY = 610;   // 排队的位置；门口；操作台、冰窖从哪开始
const FRY = new Set(['pea', 'bacon', 'nur', 'thu', 'schnitzel', 'knuckle', 'ball']), howOf = f => FRY.has((f.base || f).s) ? 'pan' : 'cut', dishName = f => (howOf(f) === 'pan' ? '煎' : '切') + f.n;
const GREEN = [3, 5.6], BURNT = 8, PANS = [[112, 86], [290, 86]], SPOTS = [[128, 366], [212, 366], [296, 366]], CH = '#4a2416', NOGLOW = 'rgba(0,0,0,0)';
function icon(f, x, y, size, a = 0, sx = 1, sy = 1, mood = 'idle') {   // 画一个食材，不管大小都塞进 size 里
  const b = SPR[f.s + '-idle'], z = size / Math.max(b[4], b[5]), c = Math.cos(a), s_ = Math.sin(a), mx = (b[2] + b[4] / 2 + (b[6] ? b[6][0] : 0)) * z, my = (b[3] + b[5] / 2 + (b[6] ? b[6][1] : 0)) * z; sprite(f.s + '-' + mood, x - (mx * c - my * s_), y - (mx * s_ + my * c), z, a, sx, sy);
}
function openShop(list) {
  const real = (list || []).filter(f => !f.no), base = real.length ? real : []; const extra = FULL.filter(f => f !== BOSS && ['bacon', 'nur', 'thu', 'schnitzel', 'gurke', 'pretzel', 'brie', 'cake'].includes(f.s)); for (let i = 0; base.length < 12; i++) base.push(extra[i % extra.length]);
  base.forEach(f => icon(f, -999, -999, 10));
  SH = {t: 0, cam: 1, to: 1, stock: base, line: [], plates: [null, null, null], pans: [null, null], board: null, slot: [null, null], lab: 0, coins: 0, shown: 0, bell: 9, fly: [], fx: [], say: null, tray: 0, chop: 9, n: 0, next: .3, served: 0};
  TR = null; $('panel').hidden = true; $('home').hidden = true; S.mode = 'end'; S.show = null; S.pops = []; S.air = [];
  try { ac = ac || new (window.AudioContext || window.webkitAudioContext)(); ac.resume(); } catch {} rig();
}
const kinds = () => { const m = new Map(); for (const f of SH.stock) m.set(f.n, {f, c: (m.get(f.n)?.c || 0) + 1}); return [...m.values()].sort((a, b) => a.f.v - b.f.v); };
function tell(s) { SH.say = {s, t: 0}; }
function newGuest() {                        // 想吃的东西，冰窖里一定有
  const q = SH, want = q.line.map(p => p.f.n), all = kinds(), free = all.filter(k => !want.includes(k.f.n)), pick = free.length ? free : all; if (!pick.length) return;
  let who; do who = Math.floor(Math.random() * GUESTS.length); while (q.line.some(p => p.who === who) || q.last === who); q.last = who; q.line.push({who, f: pick[Math.floor(Math.random() * pick.length)].f, x: GATE[0], y: GATE[1], k: GATE[2], mood: 0, wink: rnd(1, 4), t: 0, ph: rnd(0, 6)});
}
const take = n => { const i = SH.stock.findIndex(f => f.n === n); return i < 0 ? null : SH.stock.splice(i, 1)[0]; };
function plate(f, how, q_, x, y) {           // 做好了，飞到柜台的盘子上
  const i = SH.plates.findIndex(p => !p); if (i < 0) { tell('盘子满了，先上菜'); play('lid', .4); return false; }
  SH.plates[i] = {f, how, q: q_, here: false}; SH.fly.push({f, x, y, X: SPOTS[i][0], Y: SPOTS[i][1] - 8, t: 0, d: .42, end: () => { if (SH.plates[i]) SH.plates[i].here = true; play('lid', .5, {rate: 1.5}); }}); play('swing', .5, {rate: 1.4}); return true;
}
function put(f, at_) {                       // 食材放到该去的地方。at_：拖到了哪里，没拖就自己找
  const q = SH, st = at_ ? at_.st : Math.round(q.to) === 2 ? 'lab' : howOf(f), back = () => { q.stock.push(f); };
  if (st === 'lab') { const i = at_ && at_.i !== undefined && !q.slot[at_.i] ? at_.i : q.slot.findIndex(s => !s); if (i < 0 || q.lab) { back(); return tell('两个漏斗都满了，拉一下红把手'); } q.slot[i] = f; play('pop', .6, {rate: .8 + i * .2}); return; }
  if (st !== howOf(f)) { back(); play('lid', .4); return tell(f.n + (howOf(f) === 'pan' ? '要用煎锅煎' : '要在菜板上切')); }
  if (st === 'pan') { const i = at_ && at_.i !== undefined && !q.pans[at_.i] ? at_.i : q.pans.findIndex(p => !p); if (i < 0) { back(); return tell('两个锅都占着呢'); } q.to = 1; q.pans[i] = {f, t: 0, drop: 0}; play('thump', .5, {rate: 1.3}); play('steam', .5, {rate: 1.2}); return; }
  if (q.board) { back(); return tell('菜板上还有东西'); } q.to = 0; q.board = {f, cuts: 0, drop: 0}; play('thump', .5, {rate: 1.1});
}
function serve(i) {
  const q = SH, p = q.plates[i], c = q.line.find(g_ => g_.f.n === p.f.n && g_.slot !== undefined && !g_.gone); if (!p || !p.here) return;
  if (!c) { const w = q.line[0]; if (w) { w.no = 0; } play('lid', .5, {rate: .7}); return tell(w ? '没有人点' + p.f.n : '客人还没来'); }
  q.plates[i] = null; const pay = Math.max(1, Math.round(p.f.v * [.5, 1.2, 1.5][p.q]) + (p.q === 2 && p.f.v < 3 ? 1 : 0)); c.gone = -1; q.bell = 0; play('coin3', .7, {rate: 2.2});
  q.fly.push({f: p.f, plate: true, x: SPOTS[i][0], y: SPOTS[i][1] - 6, X: c.x, Y: c.y - 70 * c.k, t: 0, d: .4, end: () => {
    c.gone = 0; c.mood = p.q ? 1 : -1; c.q = p.q; play(p.q === 2 ? 'cash' : 'coin1', .8); if (p.q === 2) play('perfect', .4); q.coins += pay; q.served++; for (let n = 0; n < Math.min(12, 4 + pay / 3); n++) q.fx.push({coin: true, x: c.x + rnd(-20, 20), y: c.y - 60 * c.k, vx: rnd(-70, 70), vy: rnd(-260, -120), t: -n * .03}); q.fx.push({s: '+' + pay, x: c.x, y: c.y - 215 * c.k, t: 0}); tell(['糊了，只给一半的钱', '好吃！', '火候正好，多给一半！'][p.how === 'cut' && p.q === 2 ? 1 : p.q]);
  }});
}
function shopStep(dt) {
  const q = SH; q.t += dt; q.bell += dt; q.chop += dt; if (!drag || drag.kind !== 'bench') q.cam += (q.to - q.cam) * Math.min(1, dt * 11); if (q.say && (q.say.t += dt) > 2.2) q.say = null; q.shown += (q.coins - q.shown) * Math.min(1, dt * 7);
  if (q.line.length < 3 && (q.next -= dt) <= 0) { newGuest(); q.next = 1.3; } if (q.stock.length < 4) { tell('冰窖空了，样品里自动补货'); for (const s_ of ['bacon', 'nur', 'thu', 'schnitzel', 'gurke', 'pretzel', 'brie', 'cake']) q.stock.push(FULL.find(f => f.s === s_)); }
  let n = 0; for (const c of q.line) {
    c.t += dt; if (c.no !== undefined && (c.no += dt) > .7) c.no = undefined; if ((c.wink -= dt) < -.13) c.wink = rnd(1.8, 4.5); const go = c.gone > .75; if (c.gone >= 0) c.gone += dt; let to = go ? [-90, 356, .96] : LINEUP[n]; if (!go) c.slot = n; if (c.gone === undefined || c.gone <= .75) n++;
    const d = Math.hypot(to[0] - c.x, to[1] - c.y), v = Math.min(1, dt * (go ? 170 : 150) / Math.max(1, d)); c.x += (to[0] - c.x) * v; c.y += (to[1] - c.y) * v; c.k += (to[2] - c.k) * v; c.walk = d > 3; c.far = d;
  }
  q.line = q.line.filter(c => c.x > -85);
  q.pans.forEach((p, i) => { if (!p) return; const was = p.t; p.t += dt; p.drop += dt; if (was < GREEN[0] && p.t >= GREEN[0]) play('coin4', .5, {rate: 1.8}); if (was < GREEN[1] && p.t >= GREEN[1]) play('steam', .7, {rate: .8}); if (Math.random() < dt * (p.t > GREEN[1] ? 12 : 6)) q.fx.push({smoke: p.t > GREEN[1] ? 1 : 0, pan: i, x: rnd(-30, 30), y: rnd(-20, 10), vx: rnd(-8, 8), vy: rnd(-60, -36), t: 0, r: rnd(9, 17)}); if ((p.siz = (p.siz || 0) - dt) < 0 && Math.round(q.cam) === 1) { p.siz = 1.6; play('steam', .16, {rate: 1.7}); } });
  if (q.board) q.board.drop += dt;
  if (q.lab) { const was = q.lab; q.lab += dt; if (Math.floor(was * 5) !== Math.floor(q.lab * 5)) play('thump', .35, {rate: 1.2 + q.lab * .2}); if (q.lab > 2.6) { q.lab = 0; play('burst', .6, {rate: 1.2}); for (let i = 0; i < 14; i++) q.fx.push({smoke: 0, lab: true, x: rnd(-40, 40), y: rnd(-30, 20), vx: rnd(-60, 60), vy: rnd(-90, -20), t: 0, r: rnd(14, 28)}); q.stock.push(...q.slot.filter(Boolean)); q.slot = [null, null]; tell('研发的规则还没定，食材先还给你'); } }
  for (const f of q.fly) { f.t += dt / f.d; if (f.t >= 1 && !f.done) { f.done = true; f.end(); } } q.fly = q.fly.filter(f => !f.done);
  for (const f of q.fx) { f.t += dt; if (f.t < 0) continue; if (f.coin) { if (f.t < .42) { f.vy += 760 * dt; f.x += f.vx * dt; f.y += f.vy * dt; } else { const k = Math.min(1, dt * 13); f.x += (166 - f.x) * k; f.y += (29 - f.y) * k; if (Math.hypot(f.x - 166, f.y - 29) < 8) { f.t = 99; play('coin' + Math.floor(Math.random() * 5), .35, {rate: 1.3}); } } } else if (f.vx !== undefined) { f.x += f.vx * dt; f.y += f.vy * dt; } } q.fx = q.fx.filter(f => f.t < (f.coin ? 3 : f.s ? 1.1 : 1.3));
}
function guest(c, i) {
  const G_ = GUESTS[c.who], m = raw['g_' + G_.s], still = calm.matches, hop = c.walk && !still ? Math.abs(Math.sin(c.t * 9)) * 7 * c.k : 0, joy = c.gone > 0 && c.gone < .75 && c.mood > 0 && !still ? Math.abs(Math.sin(c.gone * 11)) * 12 * c.k : 0, br = still ? 0 : Math.sin(c.t * 2 + c.ph) * .008, shake = c.no !== undefined && !still ? Math.sin(c.no * 30) * 6 * (1 - c.no / .7) : 0; if (!m) return;
  g.save(); g.translate(c.x, c.y - hop - joy); g.rotate(c.walk && !still ? Math.sin(c.t * 9) * .03 : 0); g.scale(c.k, c.k * (1 + br)); g.fillStyle = 'rgba(60,20,8,.16)'; g.drawImage(m, -84, -228, 168, 228);
  // 眼睛看着你手里的活；嘴跟着心情
  const X = shake, E = -98, look = drag && drag.f ? [drag.x, drag.y] : [c.x + Math.sin(c.t * .7 + c.ph) * 60, 480], dx = look[0] - c.x, dy = look[1] - (c.y - 98 * c.k), L = Math.hypot(dx, dy) || 1, ox = dx / L * 3.4, oy = dy / L * 3.2, shut = c.wink < 0 || c.mood > 0;
  for (const s_ of [-1, 1]) {
    const x = s_ * 16.5 + X;
    if (shut) { g.strokeStyle = '#3f1c0c'; g.lineWidth = 3.6; g.lineCap = 'round'; g.beginPath(); c.mood > 0 ? g.arc(x, E + 4, 7, Math.PI * 1.12, Math.PI * 1.88) : (g.moveTo(x - 7, E + 1), g.lineTo(x + 7, E + 1)); g.stroke(); }
    else { g.fillStyle = '#fffdf6'; g.strokeStyle = '#3f1c0c'; g.lineWidth = 2.8; g.beginPath(); g.ellipse(x, E, 9, 10.5, 0, 0, 7); g.fill(); g.stroke(); g.fillStyle = '#2a0f08'; g.beginPath(); g.arc(x + ox, E + oy, 4.6, 0, 7); g.fill(); g.fillStyle = '#fff'; g.beginPath(); g.arc(x + ox - 1.5, E + oy - 1.7, 1.5, 0, 7); g.fill(); }
    g.strokeStyle = G_.brow; g.lineWidth = 4.6; g.lineCap = 'round'; const b = c.mood < 0 || c.no !== undefined ? 4 : c.mood > 0 ? -3 : -1, up = c.mood > 0 ? -3 : 0; g.beginPath(); g.moveTo(x - 8, E - 16 + up + (s_ < 0 ? -b : b) * .6); g.lineTo(x + 8, E - 16 + up + (s_ < 0 ? b : -b) * .6); g.stroke();
    if (G_.glass) { g.strokeStyle = '#c8922a'; g.lineWidth = 2.6; g.beginPath(); g.arc(x, E, 14, 0, 7); g.stroke(); }
  }
  if (G_.glass) { g.beginPath(); g.moveTo(-2.6 + X, E - 2); g.lineTo(2.6 + X, E - 2); g.stroke(); }
  if (!G_.beard) { g.strokeStyle = '#6a2416'; g.fillStyle = '#7a1c18'; g.lineWidth = 3.4; g.beginPath(); if (c.mood > 0) { g.arc(0, E + 34, 11, 0, Math.PI); g.closePath(); g.fill(); g.stroke(); } else if (c.mood < 0 || c.no !== undefined) { g.arc(X, E + 47, 9, Math.PI * 1.15, Math.PI * 1.85); g.stroke(); } else { g.arc(X, E + 30, 11, Math.PI * .22, Math.PI * .78); g.stroke(); } }
  g.restore();
}
function bubble(c, i) {                      // 聊天框：想吃什么、怎么做
  if (c.gone !== undefined || c.far > 14) return; const big = i === 0, pop_ = calm.matches ? 1 : ease(clamp(c.near = Math.min(1, (c.near || 0) + .06), 0, 1)), w = big ? 156 : 62, h = big ? 78 : 58, bx = big ? 216 : c.x - 2, by = big ? 104 : c.y - 228 * c.k - 24 + (GUESTS[c.who].s === 'boss' ? 14 : 6), tx = big ? 150 : c.x, ty = big ? 168 : by + h / 2 + 12;
  g.save(); g.translate(bx, by); g.scale(pop_, pop_); g.translate(-bx, -by); g.shadowColor = 'rgba(60,20,8,.42)'; g.shadowBlur = 10 * SC; g.shadowOffsetY = 4 * SC; g.fillStyle = '#fffaf0'; g.beginPath(); g.roundRect(bx - w / 2, by - h / 2, w, h, big ? 20 : 16); g.fill(); g.shadowColor = NOGLOW; g.beginPath(); if (big) { g.moveTo(bx - 56, by + h / 2 - 6); g.quadraticCurveTo(tx + 6, ty - 8, tx, ty); g.quadraticCurveTo(tx + 26, ty - 8, bx - 22, by + h / 2 - 6); } else { g.moveTo(bx - 8, by + h / 2 - 3); g.lineTo(tx, ty); g.lineTo(bx + 8, by + h / 2 - 3); } g.fill();
  const hw = howOf(c.f) === 'pan' ? raw.sh_pan : raw.sh_knife; if (big) { icon(c.f, bx - 40, by - 1, 56); g.font = '19px StarCN,system-ui,sans-serif'; const nm = c.f.n, fs = Math.min(19, 19 * 82 / g.measureText(nm).width); label(nm, bx + 31, by - 14, fs, CH, NOGLOW); if (hw) { const hh = 30, ww = hh * hw.width / hw.height; g.drawImage(hw, bx + 8 - ww / 2, by + 1, ww, hh); } label(howOf(c.f) === 'pan' ? '煎一下' : '切一下', bx + 47, by + 17, 15, '#a05a3a', NOGLOW); }
  else { icon(c.f, bx, by, 42); }
  g.restore();
}
function gauge(x, y, r, t) {                 // 火候：绿色那段拿出来最好
  const A = v => -Math.PI / 2 + v / BURNT * Math.PI * 2; g.lineCap = 'butt'; g.lineWidth = 9; g.strokeStyle = 'rgba(30,10,4,.72)'; g.beginPath(); g.arc(x, y, r, 0, 7); g.stroke(); g.lineWidth = 6; for (const [a, b, c] of [[0, GREEN[0], '#f2c45a'], [GREEN[0], GREEN[1], '#5cb84a'], [GREEN[1], BURNT, '#d8382c']]) { g.strokeStyle = c; g.beginPath(); g.arc(x, y, r, A(a) + .02, A(b) - .02); g.stroke(); }
  const a = A(Math.min(t, BURNT - .05)); g.fillStyle = '#fffaf0'; g.strokeStyle = '#4a2416'; g.lineWidth = 2; g.beginPath(); g.arc(x + Math.cos(a) * r, y + Math.sin(a) * r, 6.5, 0, 7); g.fill(); g.stroke();
}
function sliced(f, x, y, size, n) {          // 切开的样子：一片一片错开
  const gap = 7; for (let i = 0; i <= n; i++) { const w = size / (n + 1), l = x - size / 2 + i * w, o = (i - n / 2) * gap; g.save(); g.beginPath(); g.rect(l + o - (i ? 0 : 40), y - size, w + (i ? 0 : 40) + (i === n ? 40 : 0), size * 2); g.clip(); icon(f, x + o, y + (i % 2 ? 2 : -2), size); g.restore(); }
}
function drawShop(real) {
  shopStep(real); const q = SH, still = calm.matches; SC = cv.width / W;
  g.fillStyle = '#3a1c10'; g.fillRect(-20, -20, W + 40, H + 40); if (raw.sh_room) g.drawImage(raw.sh_room, 0, 0, W, 384);
  const order = q.line.slice().sort((a, b) => a.y - b.y); for (const c of order) guest(c); q.line.filter(c => c.gone === undefined).forEach((c, i) => bubble(c, i));
  // 柜台和盘子
  if (raw.sh_counter) g.drawImage(raw.sh_counter, 0, 338, W, 74); if (q.bell < .5 && !still) { g.strokeStyle = `rgba(255,246,200,${1 - q.bell * 2})`; g.lineWidth = 2; for (const r of [20, 28]) { g.beginPath(); g.arc(30, 362, r + q.bell * 26, -2.6, -.5); g.stroke(); } }
  SPOTS.forEach(([x, y], i) => { const p = q.plates[i]; if (raw.sh_plate) g.drawImage(raw.sh_plate, x - 46, y - 25, 92, 52); if (p && p.here) { const hit_ = q.line.some(c => c.slot !== undefined && c.gone === undefined && c.f.n === p.f.n), b = hit_ && !still ? Math.abs(Math.sin(q.t * 4)) * 4 : 0; p.how === 'cut' ? sliced(p.f, x, y - 12 - b, 48, 3) : icon(p.f, x, y - 12 - b, 50); if (!p.q) { g.globalAlpha = .5; icon(p.f, x, y - 12 - b, 50, 0, 1, 1, 'dark'); g.globalAlpha = 1; } } });
  // 操作台：三段连着，跟着手指滑
  const ox = -q.cam * W; g.save(); g.beginPath(); g.rect(0, BY, W, BH); g.clip(); g.translate(ox, BY); if (raw.sh_bench) g.drawImage(raw.sh_bench, 0, 0, W * 3, BH);
  if (q.board) { const b = q.board, d = still ? 1 : 1 + .5 * Math.max(0, 1 - b.drop / .16), y = 100 - 30 * Math.max(0, 1 - b.drop / .16); b.cuts ? sliced(b.f, 170, y, 128, b.cuts) : icon(b.f, 170, y, 128 * d); label('还要切 ' + (4 - b.cuts) + ' 刀', 170, 170, 17, '#7a4420', NOGLOW); } else label('点一下冰窖里的食材', 170, 102, 18, '#a8743c', NOGLOW);
  if (raw.sh_knife) { const k = q.chop < .22 && !still ? Math.sin(q.chop / .22 * Math.PI) : 0, on = q.chop < .3; g.save(); g.translate(on ? 170 + (q.board ? (q.board.cuts - 2.5) * 30 : 40) : 350, on ? 96 - 30 * (1 - k) : 104); g.rotate(on ? .12 : 0); g.drawImage(raw.sh_knife, -32, -95, 64, 190); g.restore(); }
  PANS.forEach(([x, y], i) => { const p = q.pans[i], X = W + x; if (raw.sh_pan) g.drawImage(raw.sh_pan, X - 88 + (p && !still ? Math.sin(q.t * 40 + i) * .5 : 0), y - 80, 176, 206); if (p) { const h = Math.max(0, 1 - p.drop / .18), j = still ? 0 : Math.sin(p.t * 31) * .7, done = clamp(p.t / GREEN[0], 0, 1), burn = clamp((p.t - GREEN[1]) / 1.6, 0, 1); icon(p.f, X + j, y - 40 * h, 92 * (1 + .3 * h), Math.sin(p.t * 1.3) * .05, 1, 1, p.t < .7 ? 'shock' : 'idle'); if (burn > 0) { g.globalAlpha = .72 * burn; icon(p.f, X + j, y, 92, Math.sin(p.t * 1.3) * .05, 1, 1, 'dark'); g.globalAlpha = 1; } gauge(X, y, 63, p.t); if (p.t > GREEN[0] && p.t < GREEN[1]) { const u = still ? 1 : 1 + .06 * Math.sin(q.t * 11); label('可以出锅了', X, y + 84, 18 * u, '#fff6dc', 'rgba(20,60,10,1)'); } } });
  // 研发机
  const jl = q.lab && !still ? Math.sin(q.lab * 70) * 2 : 0; g.save(); g.translate(W * 2 + 200 + jl, 96); if (raw.sh_mach) g.drawImage(raw.sh_mach, -166, -94, 320, 216); q.slot.forEach((f, i) => { if (f) { g.save(); g.beginPath(); g.rect(-190, -140, 400, 60 + (q.lab ? 0 : 12)); g.clip(); icon(f, i ? 40 : -90, -84 + Math.min(60, q.lab * 60), 46); g.restore(); } else if (!q.lab) label('放这里', i ? 40 : -90, -82, 13, '#ffe2b0', 'rgba(50,20,6,.9)'); });
  const gl = g.createRadialGradient(-25, 26, 3, -25, 26, 38); gl.addColorStop(0, q.lab ? `hsl(${q.lab * 500 % 360} 90% 66%)` : 'rgba(150,90,60,.5)'); gl.addColorStop(1, 'rgba(40,16,24,0)'); g.fillStyle = gl; g.beginPath(); g.arc(-25, 26, 38, 0, 7); g.fill(); label('?', -25, 27, 40, q.lab ? '#fffaf0' : '#b88a6a', NOGLOW); const gz = -2.4 + (q.lab ? Math.min(4.2, q.lab * 2) : 0); g.strokeStyle = '#c8382a'; g.lineWidth = 2; g.beginPath(); g.moveTo(60, 18); g.lineTo(60 + Math.cos(gz) * 11, 18 + Math.sin(gz) * 11); g.stroke();
  if (raw.sh_lever) { g.save(); g.translate(-92, 38); g.rotate(q.lab ? -2.2 * Math.min(1, q.lab * 5) : -.5 + (q.slot[0] && q.slot[1] && !still ? Math.sin(q.t * 6) * .12 : 0)); g.drawImage(raw.sh_lever, -20, -74, 40, 86); g.restore(); } g.restore();
  for (const f of q.fx) if (f.smoke !== undefined) { const x = f.lab ? W * 2 + 200 + f.x : W + PANS[f.pan][0] + f.x, y = (f.lab ? 80 : PANS[f.pan][1]) + f.y, r = f.r * (1 + f.t * 1.4), a = .5 * (1 - f.t / 1.3), c_ = f.smoke ? '70,56,52' : '255,250,240', s_ = g.createRadialGradient(x, y, 0, x, y, r); s_.addColorStop(0, `rgba(${c_},${a})`); s_.addColorStop(1, `rgba(${c_},0)`); g.fillStyle = s_; g.fillRect(x - r, y - r, r * 2, r * 2); }
  g.restore(); const sh_ = g.createLinearGradient(0, BY, 0, BY + 16); sh_.addColorStop(0, 'rgba(50,16,4,.5)'); sh_.addColorStop(1, 'rgba(50,16,4,0)'); g.fillStyle = sh_; g.fillRect(0, BY, W, 16);
  // 两边的牌子：滑过去是什么
  const now = Math.round(q.to), nm = ['菜板', '煎锅', '研发机']; for (const d of [-1, 1]) if (nm[now + d]) { const w = nm[now + d].length > 2 ? 28 : 28, h = nm[now + d].length * 19 + 34, x = d < 0 ? 0 : W - w, y = BY + 96 - h / 2; g.save(); g.shadowColor = 'rgba(40,12,4,.5)'; g.shadowBlur = 6 * SC; g.fillStyle = '#7c3018'; g.beginPath(); g.roundRect(x, y, w, h, d < 0 ? [0, 12, 12, 0] : [12, 0, 0, 12]); g.fill(); g.restore(); label(d < 0 ? '‹' : '›', x + w / 2, y + 13, 24, '#ffd88a', NOGLOW); [...nm[now + d]].forEach((c, i) => label(c, x + w / 2, y + 34 + i * 19, 16, '#fff3dc', NOGLOW)); }
  for (let i = 0; i < 3; i++) { g.fillStyle = i === now ? '#fff3dc' : 'rgba(255,243,220,.42)'; g.beginPath(); g.arc(W / 2 + (i - 1) * 14, BY + BH - 7, i === now ? 4 : 3, 0, 7); g.fill(); }
  // 冰窖
  if (raw.sh_tray) g.drawImage(raw.sh_tray, 0, TY, W, H - TY); const ks = kinds(), max = Math.max(0, ks.length * 64 - 376); q.tray = clamp(q.tray, 0, max); g.save(); g.beginPath(); g.roundRect(9, TY + 8, 382, 76, 9); g.clip(); ks.forEach((k, i) => { const x = 44 + i * 64 - q.tray, y = TY + 39; if (x < -40 || x > W + 40) return; g.fillStyle = 'rgba(40,80,110,.16)'; box(x - 29, TY + 11, 58, 70, 12); g.fill(); const need = q.line.some(c => c.gone === undefined && c.f.n === k.f.n); if (need) { g.strokeStyle = '#e2553a'; g.lineWidth = 2.5; g.stroke(); } icon(k.f, x, y - 1, 46); const fs = Math.min(14, 14 * 54 / (g.font = '14px StarCN,system-ui,sans-serif', g.measureText(k.f.n).width)); label(k.f.n, x, TY + 72, fs, '#2a3a4a', NOGLOW); g.fillStyle = '#3a5a72'; g.beginPath(); g.arc(x + 21, TY + 19, 9, 0, 7); g.fill(); label(k.c, x + 21, TY + 20, 13, '#fff', NOGLOW); }); g.restore();
  // 飞着的
  for (const f of q.fly) { const e = ease(f.t), x = f.x + (f.X - f.x) * e, y = f.y + (f.Y - f.y) * e - Math.sin(Math.PI * f.t) * 60; if (f.plate && raw.sh_plate) g.drawImage(raw.sh_plate, x - 46, y - 16, 92, 52); icon(f.f, x, y, 52, f.plate ? 0 : f.t * 6.28); }
  for (const f of q.fx) if (f.t >= 0) { if (f.coin) coinDraw(f.x, f.y, 8); else if (f.s) { const u = f.t / 1.1; g.globalAlpha = 1 - u * u; digits(f.s, f.x, f.y - 26 * u, 36); g.globalAlpha = 1; } }
  if (drag && drag.f) icon(drag.f, drag.x, drag.y - 26, 70, 0, 1, 1, 'shock');
  if (q.say) { const a = clamp(Math.min(q.say.t * 8, (2.2 - q.say.t) * 4), 0, 1); g.globalAlpha = a; g.font = '18px StarCN,system-ui,sans-serif'; const w = g.measureText(q.say.s).width + 32; box(W / 2 - w / 2, BY + 6, w, 32, 16); g.fillStyle = 'rgba(58,20,10,.9)'; g.fill(); label(q.say.s, W / 2, BY + 23, 18, '#fff3dc', NOGLOW); g.globalAlpha = 1; }
  // 上面：回去、金币
  g.save(); g.shadowColor = 'rgba(40,12,4,.5)'; g.shadowBlur = 6 * SC; g.shadowOffsetY = 2 * SC; box(12, 10, 84, 38, 12); g.fillStyle = '#fbf0d8'; g.fill(); g.restore(); label('去挖矿', 54, 30, 18, CH, NOGLOW); { const n = String(Math.round(q.shown)), w = [...n].reduce((v, c) => v + DIG.w[c], 0) * 34 / DIG.h; g.fillStyle = 'rgba(50,16,6,.66)'; box(148, 11, w + 58, 37, 18.5); g.fill(); coinDraw(166, 29.5, 14); digits(n, 190 + w / 2, 30, 34); }
  if (q.t < .7 && !still) { g.globalAlpha = 1 - ease(q.t / .7); g.fillStyle = '#ffe9b4'; g.fillRect(-20, -20, W + 40, H + 40); g.globalAlpha = 1; }
}
let drag = null;
cv.addEventListener('pointerdown', e => {
  if (!SH || SH.t < .3) return; const [x, y] = at(e); try { cv.setPointerCapture(e.pointerId); } catch {}
  if (y >= TY) { const i = Math.floor((x - 12 + SH.tray) / 64), k = kinds()[i]; drag = {kind: 'tray', k, x0: x, y0: y, x, y, tray: SH.tray}; } else if (y >= BY) drag = {kind: 'bench', x0: x, y0: y, x, y, cam: SH.cam}; else drag = {kind: 'top', x0: x, y0: y, x, y};
});
cv.addEventListener('pointermove', e => {
  if (!SH || !drag) return; [drag.x, drag.y] = at(e); const dx = drag.x - drag.x0, dy = drag.y - drag.y0;
  if (drag.kind === 'bench' && Math.abs(dx) > 6) { drag.moved = true; SH.cam = clamp(drag.cam - dx / W, -.12, 2.12); }
  if (drag.kind === 'tray' && !drag.f) { if (dy < -16 && drag.k && Math.abs(dy) > Math.abs(dx) * .6) { drag.f = take(drag.k.f.n); play('pop', .5); } else if (Math.abs(dx) > 8) { drag.moved = true; SH.tray = drag.tray - dx; } }
});
const letGo = e => {
  const d = drag; drag = null; if (!SH || !d) return; const q = SH, {x, y} = d, dx = x - d.x0;
  if (d.f) { const bx = x + q.to * W; if (y < BY || y >= TY + 6) { q.stock.push(d.f); return; } const p = Math.round(q.to); return put(d.f, p === 0 ? {st: 'cut'} : p === 1 ? {st: 'pan', i: x < W / 2 ? 0 : 1} : {st: 'lab', i: x < W / 2 + 10 ? 0 : 1}); }
  if (d.kind === 'bench' && d.moved) { q.to = clamp(Math.abs(dx) > 46 ? Math.round(d.cam) - Math.sign(dx) : Math.round(d.cam), 0, 2); if (q.to !== Math.round(d.cam)) play('swing', .3, {rate: 1.3}); return; }
  if (d.moved || e.type === 'pointercancel') return;
  if (d.kind === 'tray') { if (d.k) { const f = take(d.k.f.n); if (f) put(f); } return; }
  if (d.kind === 'top') { if (x < 104 && y < 56) { SH = null; return start(); } const i = SPOTS.findIndex(([a, b]) => Math.abs(x - a) < 42 && Math.abs(y - b + 8) < 34); if (i >= 0) { if (q.plates[i]) serve(i); return; } if (Math.hypot(x - 30, y - 362) < 26) { q.bell = 0; play('coin3', .8, {rate: 2.2}); } else if (y > 120) { const c = q.line[0], j = c ? q.plates.findIndex(p => p && p.here && p.f.n === c.f.n) : -1; if (j >= 0) serve(j); } return; }
  const now = Math.round(q.to), wy = y - BY; if (x < 32 && now > 0 && Math.abs(wy - 96) < 50) { q.to--; return play('swing', .3, {rate: 1.3}); } if (x > W - 32 && now < 2 && Math.abs(wy - 96) < 56) { q.to++; return play('swing', .3, {rate: 1.3}); }
  if (now === 1) { const i = PANS.findIndex(([a, b]) => Math.hypot(x - a, wy - b) < 82), p = q.pans[i]; if (p && p.t > .3) { if (p.t < GREEN[0]) return tell('还没熟，等到绿色'); if (plate(p.f, 'pan', p.t < GREEN[1] ? 2 : 0, PANS[i][0], BY + PANS[i][1])) q.pans[i] = null; } }
  else if (now === 0 && q.board && x < 312) { if (q.chop < .12) return; q.chop = 0; q.board.cuts++; play('thump', .55, {rate: 1.6 + q.board.cuts * .08}); if (q.board.cuts >= 4) { const f = q.board.f; q.board.cuts = 3; if (plate(f, 'cut', 2, 170, BY + 100)) q.board = null; } }
  else if (now === 2) { if (x < 160 && wy > 50 || q.slot[0] && q.slot[1]) { if (!(q.slot[0] && q.slot[1])) return tell('先放两个食材进漏斗'); if (!q.lab) { q.lab = .001; play('lid', .7, {rate: .7}); play('steam', .8); } } }
};
cv.addEventListener('pointerup', letGo); cv.addEventListener('pointercancel', letGo);
addEventListener('keydown', e => { if (!SH) return; if (e.key === 'ArrowLeft') SH.to = Math.max(0, Math.round(SH.to) - 1); else if (e.key === 'ArrowRight') SH.to = Math.min(2, Math.round(SH.to) + 1); });
function draw(real) {""")
R("  if (TR) drawTrip(real);","  if (SH) drawShop(real); if (TR) drawTrip(real);")
i=s.index("  if (t >= T_.end && !q.done)"); j=s.index("\n",i); s=s[:i]+"  if (t >= T_.end && !q.done) { q.done = true; return openShop(L); }"+s[j:]
R("  TR = null; $('home').hidden = true;","  TR = null; SH = null; $('home').hidden = true;")
R('<button id="home" hidden>','<button id="home">')
R("$('home').addEventListener('click', goHome);","$('home').addEventListener('click', () => load.then(() => S.mode === 'end' && S.show ? goHome() : openShop()));")
R("cv.style.cursor = B ?","cv.style.cursor = B || SH ?")
R("window.dig = {goHome,","window.dig = {openShop, get shop() { return SH; }, mint, legPrice, PRICE, LEG, goHome,")
