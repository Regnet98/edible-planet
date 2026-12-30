# 新餐厅：退远的大厅、点餐机、客人入座、端菜、镜头推近、一天打烊。每个人口味不变，心情每天不同
for k in('h_hall','h_kit'): ART[k]=jpg(k+'.jpg')
for k in('t_table','t_chair','t_bar','k_mach','k_slip','l_skirt','l_oma','l_boss','l_opa','l_student','l_tourist'): ART[k]=uri(Image.open(k+'.png').convert('RGBA'),84)
for k in('k_front','k_desk','k_talk'): ART.pop(k,None)
FOLKS=json.load(open('people.json')); FOLKS.pop('说明')
def cut(a,b,new):
    global s
    assert s.count(a)==1,(s.count(a),a); i=s.index(a); j=s.index(b,i+len(a)); s=s[:i]+new+s[j:]
cut("const GUESTS = [","const LINEUP","const PEOPLE = "+json.dumps(FOLKS,ensure_ascii=False)+", GUESTS = ['oma', 'student', 'opa', 'tourist', 'boss'].map(s => ({s, n: PEOPLE[s].n}));\n")
s=s.replace("36, 150], ['炒'","36, 166], ['炒'").replace("'k_wok', 36, 238]","'k_wok', 36, 252]").replace("364, 150], ['蒸'","364, 166], ['蒸'").replace("'k_steam', 364, 238]","'k_steam', 364, 252]")
R("cook: null, meal: null, coins:","front: null, wait: [], act: null, folk: [], cam: [200, 250, 1], opts: null, pick: -1, over: 0, cook: null, meal: null, coins:")
R("  SH.stock.forEach(f => icon(f, -999, -999, 10)); TR = null;","  if (!save.day || !save.day.left || !save.day.left.length || list) newDay(); SH.queue = save.day.left.slice(); SH.stock.forEach(f => icon(f, -999, -999, 10)); TR = null;")
cut("function newGuest() {","const take = n =>","""// ---- 一天：五个人各来一次，每人今天碰上一件事 ----
const DOOR_ = [57, 258], SPOT = [206, 560], SEATS = [{x: 326, y: 456, s: 1.22}, {x: 78, y: 450, s: 1.18}, {x: 344, y: 322, s: .92}, {x: 232, y: 326, s: .92}], MOODN = {happy: '开心', sad: '难过', angry: '生气', tired: '累', daze: '发呆', shy: '不好意思'}, kAt = y => .112 + clamp((y - 250) / 310, 0, 1) * .138;
function newDay() {
  const n = (save.day?.n | 0) + 1, order = [0, 1, 2, 3, 4].sort(() => Math.random() - .5); if (n === 1) order.sort((a, b) => ({0: -2, 4: -1}[a] || 0) - ({0: -2, 4: -1}[b] || 0)); const old = save.day?.ev || {}, ev = {};
  for (const i of order) { const E = PEOPLE[GUESTS[i].s].事; let k; do k = Math.floor(Math.random() * E.length); while (k === old[i]); ev[i] = k; } save.day = {n, left: order, ev, sum: 0, hearts: 0, seen: 0}; store();
}
function newGuest() {
  const q = SH, who = q.queue.shift(), P = PEOPLE[GUESTS[who].s], [mood, line] = P.事[save.day.ev[who]], tale = (save.tale ??= {})[GUESTS[who].s] | 0, last = tale === 4 && P.要, c = {who, P, mood, base: mood, line, ask: last ? P.要说 : P.点[(save.day.n + who) % P.点.length], want: ['', P.口味], st: 'in', go: [[118, 330], SPOT], x: DOOR_[0], y: DOOR_[1], a: 0, step: 0, wink: rnd(1, 4), t: 0, ph: rnd(0, 6)}; q.front = c; q.folk.push(c); play('coin3', .5, {rate: 1.9});
}
// 点餐机：按食材和口味给三个选择，好的、一般的、不合适的混在一起
function menuFor(c) {
  const q = SH, kinds = [...new Map(q.stock.map(f => [f.n, f])).values()].slice(0, 16), A = [], need = (save.tale[GUESTS[c.who].s] | 0) === 4 && c.P.要; for (const a of kinds) { for (const m of ['煎', '炒', '炸', '蒸']) { A.push({F: [a], m}); for (const b of kinds) if (a !== b) A.push({F: [a, b], m}); } }
  for (const o of A) { const r = judge(o.F.map(f => ({f})), o.m, -1, c, []); o.s = need && o.F.some(f => root(f).s === need) ? Math.max(95, r.s) : r.s; o.avg = r.avg; o.fame = r.fame; } if (!A.length) return [];
  const known = o => o.fame && (save.cook || {})[o.fame], key = o => o.F.map(f => f.n).sort().join(), out = [], add = L => { const k = L.filter(o => !out.some(p => key(p) === key(o))); if (k.length) out.push(k[Math.floor(Math.random() * k.length)]); }, S_ = A.sort((a, b) => b.s - a.s || (known(b) ? 1 : 0) - (known(a) ? 1 : 0)), n = S_.length;
  add(need && S_.some(o => o.s >= 95) ? S_.filter(o => o.s >= 95) : S_.slice(0, Math.max(3, Math.ceil(n * .02)))); add(S_.filter(o => o.s >= 45 && o.s < 68).slice(0, 40)); add(S_.filter(o => o.s < 42).slice(-Math.ceil(n * .3))); while (out.length < 3 && out.length < new Set(S_.map(key)).size) { const l = out.length; add(S_); if (out.length === l) break; }
  for (const o of out) { o.name = known(o) ? o.fame : o.F.length === 1 ? o.F[0].n : o.F[0].n + '配' + o.F[1].n; o.known = !!known(o); } return out.sort(() => Math.random() - .5);
}
function reactTo(c, o) {                     // 客人看着单子说话
  const P = c.P, pickOne = L => L[Math.floor(Math.random() * L.length)]; if (o.s >= 68) return [pickOne(P.好), 'happy']; for (const [d, [lo, hi]] of Object.entries(P.口味)) { const v = o.avg[DIM.indexOf(d)], k = v < lo - .3 ? d + '-' : v > hi + .3 ? d + '+' : ''; if (k && P.不[k]) return [P.不[k], o.s < 45 ? 'angry' : 'sad']; } return [pickOne(P.行), 'daze'];
}
function send(o) {                           // 单子送去后厨，客人找位子坐
  const q = SH, c = q.front, used = q.folk.map(f => f.seat); c.order = o; c.seat = SEATS.find(s_ => !used.includes(s_)); c.st = 'walk'; c.go = [[c.seat.x + (c.seat.x > 200 ? -30 : 34) * c.seat.s, c.seat.y + 6]]; c.mood = c.base; q.wait.push(c); q.act ??= c; q.front = null; q.opts = null; q.pick = -1; q.say2 = null; q.next = 2.2; q.fly = {t: 0}; play('swing', .8, {rate: 1.4}); play('coin3', .6, {rate: 2.4}); if (!save.met2) { save.met2 = true; store(); tell('单子已经送到后厨了，点右上角过去'); }
}
""")
R("if (!c || c.far > 14) return tell('还没有客人');","if (!q.act) return tell('还没有单子，先去前台问问客人');"); R("  if (!q.take) return tell('先去前台问问客人想吃什么'); q.bell = 0;","  q.bell = 0;"); R("const q = SH, c = q.line[0]; if (q.cook) return; if (q.meal) return serve();","const q = SH; if (q.cook) return; if (q.meal) return serve();")
cut("function serve() {","const dishName = r","""const lastSig = c => { const v = (save.last || {})[GUESTS[c.who].s]; return v ? [v] : []; };
function scoreFor(c, M_) {
  const r = judge(M_.plate, M_.m, M_.spice, c, lastSig(c)), tale = save.tale[GUESTS[c.who].s] | 0, has = M_.plate.some(p => root(p.f).s === c.P.要); if (tale === 4 && has) { r.s = Math.max(r.s, 95); r.lines = []; r.final = true; }
  const o = c.order; if (o && o.F) { const A = o.F.map(f => root(f).n).sort().join('+'); if (A !== r.sig && !r.final) { r.s = Math.max(5, r.s - 8); r.swap = true; } } else if (r.s >= 68) { r.pay = Math.round(r.pay * 1.3); r.own = true; } if (r.s >= 68) r.pay = Math.max(1, Math.round(r.pay * (c.base === 'happy' ? 1.2 : 1.1))); return r;
}
function serve() {
  const q = SH, c = q.act; if (!q.meal || !c || q.ev) return; const r = scoreFor(c, q.meal); (save.last ??= {})[GUESTS[c.who].s] = r.sig; q.ev = {c, meal: q.meal, r, t: 0, i: -1, lt: 0, pops: 0, pages: []}; q.wait = q.wait.filter(w => w !== c); q.act = q.wait[0] || null; q.meal = null; q.plate = []; q.spice = -1; if (c.st !== 'sit') { c.st = 'sit'; c.go = []; } keep(); go(0); play('coin3', .7, {rate: 2.2});
}
function pagesFor(c, r) {                    // 吃完说的话，接着是他的故事
  const P = c.P, s_ = GUESTS[c.who].s, T = save.tale[s_] | 0, liked = r.s >= 68, one = L => L[Math.floor(Math.random() * L.length)], A = []; if (r.swap) A.push(['我点的好像不是这个……', 'daze']); if (r.own) A.push(['你怎么知道我想吃这个？', 'happy']); if (r.lines[0]) A.push([r.lines[0], liked ? 'happy' : 'sad']); if (!r.final) A.push([one(liked ? P.爱吃 : P.不爱), liked ? 'happy' : c.base === 'happy' ? 'daze' : c.base]);
  const tell_ = (t, m) => { let l = ''; for (const b of t.match(/[^。！？]+[。！？”）]*/g) || [t]) { if ((l + b).length > 44 && l) { A.push([l, m, 1]); l = b; } else l += b; } if (l) A.push([l, m, 1]); };
  if (liked && P.故事.length) { if (T < 4 || r.final) { if (T < 5) { tell_(P.故事[T], ['happy', 'happy', 'tired', 'sad', 'shy'][T]); r.tale = T + 1; } } else if (T >= 5) A.push([P.以后, 'happy']); } return A;
}
function evStep(dt) {                        // 端上桌、吃、说话、付钱
  const q = SH, e = q.ev, c = e.c, r = e.r; e.t += dt; if (e.i < 0) { c.eat = e.t > 1.4 && e.t < 3.6; if (e.t > 1.4 + e.pops * .45 && e.t < 3.5) { e.pops++; play('pop', .3, {rate: .7 + Math.random() * .3}); } if (e.t > 3.8) { c.eat = false; e.i = 0; e.lt = 0; e.pages = pagesFor(c, r); c.mood = e.pages[0]?.[1] || 'happy'; play(r.s >= 68 ? 'perfect' : 'lid', r.s >= 68 ? .5 : .4, {rate: r.s >= 68 ? 1 : .6}); for (const x of r.F) learn(x.f); note(c, r); if (r.tale) save.tale[GUESTS[c.who].s] = r.tale; if (r.s >= 68) (save.fav ??= {})[GUESTS[c.who].s] = true; store(); } return; }
  e.lt += dt; const pg = e.pages[e.i]; if (pg && e.lt > Math.max(3, 1.4 + pg[0].length * .13)) { e.lt = 0; e.i++; if (e.pages[e.i]) c.mood = e.pages[e.i][1]; }
  if (e.i >= e.pages.length) { const D = save.day; play(r.s >= 58 ? 'cash' : 'coin1', .8); q.coins += r.pay; q.served++; D.left = D.left.filter(w => w !== c.who); D.sum += r.pay; D.hearts += Math.max(1, Math.round(r.s / 20)); D.seen++; keep(); for (let n = 0; n < Math.min(14, 4 + r.pay / 4); n++) q.fx.push({coin: true, x: 200 + rnd(-20, 20), y: 400, vx: rnd(-70, 70), vy: rnd(-260, -120), t: -n * .03}); q.fx.push({s: '+' + r.pay, x: 200, y: 300, t: 0}); q.ev = null; c.st = 'out'; c.mood = r.s >= 68 ? 'happy' : c.base; c.go = [[118, 340], DOOR_]; c.x = c.seat.x + (c.seat.x > 200 ? -30 : 34) * c.seat.s; c.y = c.seat.y + 4; c.seat = null; }
}
""")
i=s.index("  if (q.line.length < 3 && (q.next -= dt) <= 0)"); j=s.index("if (q.ev) evStep(dt);",i); s=s[:i]+"  if (!q.front && q.queue.length && q.wait.length < 3 && !q.ev && (q.next -= dt) <= 0) newGuest(); if (q.fly && (q.fly.t += dt) > .9) q.fly = null; "+s[j:]
R("const c = q.line[0], r = judge(q.plate, q.pot, q.spice, c, q.ate[c.who]); q.meal = {","const r = judge(q.plate, q.pot, q.spice, q.act || {want: ['', {}]}, []); q.meal = {")
cut("  let n = 0; for (const c of q.line) { c.t += dt;","  for (const f of q.fx) { f.t += dt;","""  for (const c of q.folk) {
    c.t += dt; if ((c.wink -= dt) < -.13) c.wink = rnd(1.8, 4.5); c.a = clamp(c.a + (q.ev && c === q.front ? -4 : 3) * dt, 0, 1); c.walk = false; const to = c.go[0]; if (to) { const d = Math.hypot(to[0] - c.x, to[1] - c.y), v = (70 + 420 * (kAt(c.y) - .1)) * (c.st === 'out' ? 1.25 : 1.1) * dt; if (d <= v) { [c.x, c.y] = to; c.go.shift(); } else { c.x += (to[0] - c.x) * v / d; c.y += (to[1] - c.y) * v / d; c.walk = true; c.dir = Math.sign(to[0] - c.x); } }
    if (!c.go.length) { if (c.st === 'in') { c.st = 'ask'; c.said = 0; c.sayT = 0; } else if (c.st === 'walk') { c.st = 'sit'; play('thump', .25, {rate: 1.6}); } else if (c.st === 'out') c.off = true; } if (c.st === 'ask') c.sayT += dt;
  } q.folk = q.folk.filter(c => !c.off); const idle = !q.queue.length && !q.front && !q.wait.length && !q.ev && !q.folk.length; q.over = idle ? q.over + dt : 0; if (q.over > .6 && !q.rang) { q.rang = true; play('tada', .7); }
  { const e = q.ev, c = e && e.c, S_ = c && c.seat, z = S_ ? .345 / (kAt(S_.y) * .95) : 1, w = S_ ? 122 * S_.s : 0, ty = S_ ? S_.y - .63 * w : 0, X = S_ ? clamp(S_.x, 200 / z, 400 - 200 / z) : 200, Y = S_ ? clamp(ty - 98 / z, 250 / z - 60, 500 - 250 / z) : 250, u = calm.matches ? 1 : Math.min(1, dt * 4.5); q.cam[2] += (z - q.cam[2]) * u; q.cam[0] += (X - q.cam[0]) * u; q.cam[1] += (Y - q.cam[1]) * u; }
""")
cut("function guest(c) {","function heart(x, y, r, c) {","""const LEGS = {oma: 1, boss: 1, opa: 1, student: 1, tourist: 1};
function face(c, F) {                        // 六种表情，画在同一张脸上
  const ink = '#2b150c', [x1, x2, y] = F.eye, m = c.eat ? 'eat' : c.mood, look = Math.sin(c.t * .6 + c.ph), still = calm.matches; g.lineCap = g.lineJoin = 'round';
  if (m === 'shy') { g.fillStyle = 'rgba(226,70,60,.30)'; for (const x of [x1 - 22, x2 + 22]) { g.beginPath(); g.ellipse(x, y + 40, 27, 16, 0, 0, 7); g.fill(); } }
  for (const [x, d] of [[x1, -1], [x2, 1]]) {
    g.strokeStyle = g.fillStyle = ink; g.lineWidth = 5; const dot = (dx, dy, ky = 1.25) => { g.fillStyle = ink; g.beginPath(); g.ellipse(x + dx, y + dy, F.r, F.r * ky, 0, 0, 7); g.fill(); g.fillStyle = 'rgba(255,255,255,.9)'; g.beginPath(); g.arc(x + dx - 2, y + dy - 3, 1.9, 0, 7); g.fill(); }, arc = (r, a, b, dy) => { g.beginPath(); g.arc(x, y + dy, r, a, b); g.stroke(); };
    if (m === 'eat') arc(10, .2, Math.PI - .2, -5); else if (m === 'happy') arc(11, Math.PI * 1.12, Math.PI * 1.88, 6); else if (c.wink < 0) { g.beginPath(); g.moveTo(x - 9, y); g.quadraticCurveTo(x, y + 5, x + 9, y); g.stroke(); }
    else if (m === 'tired') { dot(0, 3, .8); g.lineWidth = 6; g.beginPath(); g.moveTo(x - 12, y - 2); g.quadraticCurveTo(x, y - 6, x + 12, y - 1); g.stroke(); g.strokeStyle = 'rgba(90,50,60,.55)'; g.lineWidth = 3.4; g.beginPath(); g.moveTo(x - 10, y + 15); g.quadraticCurveTo(x, y + 21, x + 11, y + 15); g.stroke(); }
    else if (m === 'angry') { dot(d * -2, 1, 1.05); g.lineWidth = 6; g.beginPath(); g.moveTo(x - d * 12, y - 2); g.lineTo(x + d * 11, y - 12); g.stroke(); }
    else if (m === 'sad') { dot(0, 3, 1.15); g.lineWidth = 4; g.beginPath(); g.moveTo(x - d * 10, y - 9); g.quadraticCurveTo(x, y - 10, x + d * 13, y - 2); g.stroke(); }
    else if (m === 'daze') dot(3, -4, 1.1); else if (m === 'shy') { dot(5, 5, 1); g.lineWidth = 4; arc(12, Math.PI * 1.2, Math.PI * 1.8, 4); } else dot(look * 3, 0);
  }
  if (m === 'sad' && !still) { const u = (c.t * .45) % 1; if (u < .7) { g.fillStyle = 'rgba(120,190,226,.9)'; const ty = y + 14 + u * 64; g.beginPath(); g.moveTo(x2 + 6, ty - 11); g.quadraticCurveTo(x2 + 14, ty + 3, x2 + 6, ty + 5); g.quadraticCurveTo(x2 - 2, ty + 3, x2 + 6, ty - 11); g.fill(); } }
  const [b1, b2, by] = F.bw, up = {happy: -8, daze: -9, shy: -4, eat: -3}[m] || 0, inn = {angry: 15, sad: -13, tired: -3, daze: -2}[m] || 0; g.strokeStyle = F.brow; g.lineWidth = 8; for (const [x, d] of [[b1, 1], [b2, -1]]) { g.beginPath(); g.moveTo(x, by + up + 3 - inn * .5); g.quadraticCurveTo(x + d * 20, by + up - 7 + inn * .1, x + d * 42, by + up - 1 + inn); g.stroke(); }
  const [mx, my] = F.mouth, hid = F.hide; g.strokeStyle = ink; g.fillStyle = '#8a2a20'; g.lineWidth = 5; const curve = (w, h) => { if (hid) return; g.beginPath(); g.moveTo(mx - w, my - h * .3); g.quadraticCurveTo(mx, my + h, mx + w, my - h * .3); g.stroke(); }, open_ = (w, h) => { g.beginPath(); g.ellipse(mx, my + (hid ? 6 : 0), w, h, 0, 0, 7); g.fill(); g.stroke(); }, chat = c.talk && !still ? 3 + 7 * Math.abs(Math.sin(c.t * 11) * Math.sin(c.t * 3.7)) : 0;
  if (m === 'eat') open_(10, 3 + 6 * Math.abs(Math.sin(c.t * 13))); else if (chat > 4) open_(m === 'sad' || m === 'tired' ? 10 : 13, chat); else if (m === 'happy') { g.beginPath(); g.moveTo(mx - 20, my - 4); g.quadraticCurveTo(mx, my + (hid ? 20 : 26), mx + 20, my - 4); g.closePath(); g.fill(); g.stroke(); } else if (m === 'sad') curve(15, -13); else if (m === 'angry') { if (!hid) { g.beginPath(); g.moveTo(mx - 16, my + 4); g.lineTo(mx - 5, my - 2); g.lineTo(mx + 6, my + 3); g.lineTo(mx + 17, my - 2); g.stroke(); } } else if (m === 'tired') curve(12, -4); else if (m === 'daze') open_(6, 7); else if (m === 'shy') curve(11, 9); else curve(16, 10);
  if (m === 'angry' && !still) for (const d of [-1, 1]) { const u = (c.t * 1.1 + (d > 0 ? .5 : 0)) % 1; g.globalAlpha = (1 - u) * .8 * c.a; g.drawImage(STEAM, 325 + d * (110 + u * 50) - 40, y - 60 - u * 60, 80, 80); g.globalAlpha = c.a; }
  if (m === 'daze' && !still) { g.fillStyle = '#fffaf0'; g.strokeStyle = '#2b150c'; g.lineWidth = 4; for (let i = 0; i < 3; i++) { const u = clamp((c.t * .7) % 1.6 * 3 - i, 0, 1); g.globalAlpha = u * c.a; g.beginPath(); g.arc(470 + i * 34, y - 130 - i * 12, 10 + i * 3, 0, 7); g.fill(); g.stroke(); } g.globalAlpha = c.a; }
}
function guest(c) {                          // 绘本里的人。站着有腿，坐下只看见上半身
  const s_ = GUESTS[c.who].s, F = FOLK[s_], m = raw['p_' + s_], still = calm.matches, sit = c.st === 'sit' && c.seat; if (!m) return; const k = sit ? kAt(c.seat.y) * .95 : kAt(c.y), w = sit ? 122 * c.seat.s : 0, X = sit ? c.seat.x : c.x, Y = sit ? c.seat.y - .63 * w + 6 * c.seat.s : c.y - 430 * k, ph = c.t * 7.5, hop = c.walk && !still ? Math.abs(Math.sin(ph)) * 16 : 0, br = still ? 0 : c.eat ? Math.sin(c.t * 13) * .008 : Math.sin(c.t * 2 + c.ph) * .005;
  g.save(); g.globalAlpha = c.a; g.translate(X, Y); g.scale(k, k);
  if (!sit) { g.fillStyle = 'rgba(70,34,10,.22)'; g.beginPath(); g.ellipse(0, 428, 210, 26, 0, 0, 7); g.fill(); const L = raw['l_' + s_], oma = s_ === 'oma'; for (const d of [-1, 1]) { const sw = c.walk && !still ? Math.sin(ph + (d > 0 ? Math.PI : 0)) : 0, up = Math.max(0, sw) * 26; g.save(); g.translate(d * 82, (oma ? 140 : -60) - up - hop * .4); g.rotate(sw * .07); if (L) g.drawImage(L, -100, 0); g.restore(); } if (oma && raw.l_skirt) { g.save(); g.translate(0, -hop * .7); g.rotate(c.walk && !still ? Math.sin(ph) * .03 : 0); g.drawImage(raw.l_skirt, -260, -40); g.restore(); } }
  g.translate(0, -hop); g.rotate(c.walk && !still ? Math.sin(ph) * .022 : 0); g.scale(1, 1 + br); g.translate(-325, -820); g.drawImage(m, 0, 0, 640, 820); face(c, F); g.restore();
}
""")
cut("function frontRoom() {","function kitchen_() {","""function balloon(s_, x, y, w = 300, size = 18, side = 0) {   // 对话泡，y 是尖尖的位置
  const L = wrap(s_, size, w - 32), h = 22 + L.length * size * 1.42, X = clamp(x, w / 2 + 8, W - w / 2 - 8), top = y - 14 - h; g.save(); g.shadowColor = 'rgba(60,24,8,.30)'; g.shadowBlur = 7 * SC; g.shadowOffsetY = 3 * SC; g.fillStyle = '#fffaf0'; g.beginPath(); g.roundRect(X - w / 2, top, w, h, 15); g.fill(); g.restore(); g.strokeStyle = '#2b150c'; g.lineWidth = 2; g.stroke(); const tx = clamp(x + side, X - w / 2 + 24, X + w / 2 - 24); g.fillStyle = '#fffaf0'; g.beginPath(); g.moveTo(tx - 10, top + h - 2.4); g.lineTo(tx + side * .3, y); g.lineTo(tx + 10, top + h - 2.4); g.fill(); g.beginPath(); g.moveTo(tx - 10, top + h); g.lineTo(tx + side * .3, y); g.lineTo(tx + 10, top + h); g.stroke(); g.font = size + 'px StarCN,system-ui,sans-serif'; g.fillStyle = CH; g.textAlign = 'left'; g.textBaseline = 'middle'; const lw = Math.max(...L.map(l => g.measureText(l).width)); L.forEach((l, i) => g.fillText(l, X - lw / 2, top + 12 + size * .7 + i * size * 1.42)); return top;
}
function table(S_, back) { const w = 122 * S_.s, m = raw[back ? 't_chair' : 't_table']; if (m) g.drawImage(m, S_.x - w / 2, S_.y - .767 * w - (back ? .02 * w : 0), w, w); }
function hallScene() {                       // 大厅：远的先画，近的后画
  const q = SH, m = raw.h_hall, still = calm.matches; if (m) g.drawImage(m, 0, -60, 400, 560); const L = []; for (const S_ of SEATS) { const c = q.folk.find(c => c.seat === S_ && c.st === 'sit'); L.push([S_.y, () => { const w = 122 * S_.s; g.fillStyle = 'rgba(70,34,10,.20)'; g.beginPath(); g.ellipse(S_.x, S_.y, w * .46, w * .10, 0, 0, 7); g.fill(); table(S_, true); if (c) guest(c); table(S_); const e = q.ev; if (e && e.c === c && e.t > .7) { const u = still ? 1 : ease((e.t - .7) / .45); g.save(); g.globalAlpha = u; drawMeal(e.meal, S_.x, S_.y - .52 * w - 14 * (1 - u), w * .52, clamp((e.t - 1.6) / 1.9, 0, 1)); g.restore(); } else if (c && q.wait.includes(c) && !still) { const a = (S.t * .5 + S_.x) % 1; g.fillStyle = 'rgba(74,36,22,.6)'; for (let i = 0; i < 3; i++) { g.beginPath(); g.arc(S_.x - 7 + i * 7, S_.y - .52 * w + (Math.floor(a * 3) === i ? -2 : 0), 1.8, 0, 7); g.fill(); } } }]); }
  for (const c of q.folk) if (c.st !== 'sit') L.push([c.y, () => guest(c)]); L.sort((a, b) => a[0] - b[0]).forEach(l => l[1]());
}
function slip(e = 1) { const m = raw.k_slip; if (!m) return; g.save(); g.beginPath(); g.rect(130, 500, 270, 200); g.clip(); g.translate(0, -(1 - e) * 196); g.drawImage(m, 134, 506, 262, 186); }
function frontRoom() {                       // 前台
  const q = SH, still = calm.matches, c = q.front, e = q.ev, [cx, cy, z] = q.cam; g.save(); g.beginPath(); g.rect(0, 0, W, 520); g.clip(); g.translate(200, 250); g.scale(z, z); g.translate(-cx, -cy); for (const f of q.folk) f.talk = f === c && c.st === 'ask' && c.sayT < 1.6 || e && f === e.c && e.i >= 0 && e.lt < 1.8; hallScene(); g.restore();
  if (raw.t_bar) g.drawImage(raw.t_bar, 0, 475, 400, 226);
  // 说话
  if (e) { if (e.i >= 0 && e.pages[e.i]) { const S_ = e.c.seat, k = kAt(S_.y) * .95, w = 122 * S_.s, hx = 200 + (S_.x - cx) * z, hy = 250 + (S_.y - .63 * w - 640 * k - cy) * z; balloon(e.pages[e.i][0], hx, clamp(hy, 128, 156), 330, 18); } } else if (c && c.st === 'ask') balloon(c.said ? c.ask : c.line, 206, 246); else if (c && c.st === 'menu' && q.say2) balloon(q.say2, 206, 246);
  // 点餐机和单子
  let scr = '欢迎光临'; const row = (i, o) => { const y = 536 + i * 39, on = q.pick === i; if (on) { box(143, y - 18, 242, 37, 8); g.fillStyle = 'rgba(232,162,46,.32)'; g.fill(); g.strokeStyle = '#c8442e'; g.lineWidth = 1.8; g.stroke(); } o.F.forEach((f, k) => icon(f, 162 + k * 27, y, 27)); let fs = 15.5; const X = 164 + o.F.length * 27, wd = 342 - X; g.font = fs + 'px StarCN,system-ui,sans-serif'; fs = Math.min(fs, fs * wd / g.measureText(o.name).width); g.textAlign = 'left'; g.textBaseline = 'middle'; g.fillStyle = o.known ? '#b5493a' : CH; g.font = fs + 'px StarCN,system-ui,sans-serif'; g.fillText(o.name, X, y + 1); const m = raw[POTS.find(p => p[0] === o.m)[2]]; if (m) { const h = 28; g.drawImage(m, 366 - h * m.width / m.height / 2, y - 14, h * m.width / m.height, h); } };
  if (e) { scr = e.i < 0 ? '上菜中' : '谢谢'; slip(); g.fillStyle = CH; label(e.c.P.n, 265, 534, 19, '#a8562c', NOGLOW); if (e.i >= 0) { for (let i = 0; i < 5; i++) heart(265 + (i - 2) * 26, 566, 9, i < Math.round(e.r.s / 20) ? '#d8402f' : '#e4d0b0'); label(dishName(e.r).slice(0, 14), 265, 598, 16, CH, NOGLOW); if (e.pages[e.i]?.[2]) label('他的故事 ' + e.r.tale + ' / 5', 265, 624, 15, '#8a5a42', NOGLOW); else e.r.tags.forEach((t, i) => pill(t, 265 + (i - (e.r.tags.length - 1) / 2) * 70, 626, 66, 12, '#5f8a44')); label('点一下继续', 265, 662, 14, '#b08a68', NOGLOW); } else label('慢慢吃', 265, 590, 20, CH, NOGLOW); g.restore(); }
  else if (c && c.st === 'ask') { scr = '请说'; slip(); label(c.P.n, 265, 534, 20, '#a8562c', NOGLOW); label('今天：' + MOODN[c.base], 265, 562, 16, '#8a5a42', NOGLOW); label((save.fav || {})[GUESTS[c.who].s] ? '爱吃：' + c.P.喜欢 : '爱吃：还不知道', 265, 588, 16, CH, NOGLOW); pill(c.said ? '看看点餐机' : '嗯，你说', 265, 646, 160, 18); g.restore(); }
  else if (c && c.st === 'menu') { scr = q.opts.length ? '选一个' : '没有食材'; slip(still ? 1 : ease((c.menuT += lastReal) / .5)); q.opts.forEach((o, i) => row(i, o)); if (!q.opts.length) { text('食材用完了。\\n出门去挖一点吧。', 160, 552, 18, 220); pill('对不起', 265, 650, 120, 17); } else { pill('就这个', 200, 663, 100, 16, q.pick < 0 ? '#c9b79a' : '#4f8a3e'); pill('我来想想', 326, 663, 112, 16, '#f3dfb4', CH); } g.restore(); }
  else if (!q.over) { scr = q.wait.length ? '已送后厨' : '请稍等'; slip(); label(q.wait.length ? q.wait.length + ' 位客人在等' : '客人马上就来', 265, 562, 18, CH, NOGLOW); label('第 ' + save.day.n + ' 天，还有 ' + (q.queue.length + (c ? 1 : 0)) + ' 位没来', 265, 592, 15, '#8a5a42', NOGLOW); if (q.wait.length) pill('去后厨', 265, 646, 130, 18); g.restore(); }
  if (raw.k_mach) g.drawImage(raw.k_mach, 3, 456, 130, 114.4); { g.save(); g.shadowColor = 'rgba(150,255,190,.8)'; g.shadowBlur = 5 * SC; g.font = '14px StarCN,system-ui,sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = '#c4f4cc'; g.fillText(scr, 66, 508); g.restore(); }
  for (const [k, n, x] of [['k_book1', '菜谱', 12], ['k_book2', '评分', 72]]) { if (raw[k]) g.drawImage(raw[k], x, 592, 54, 44.3); label(n, x + 27, 646, 15, '#fff3d4', 'rgba(50,20,6,.9)'); }
  if (q.fly) { const u = ease(q.fly.t / .9); g.save(); g.globalAlpha = 1 - u * u; g.translate(265 + 90 * u, 590 - 500 * u); g.rotate(u * .8); g.scale(1 - .7 * u, 1 - .7 * u); if (raw.k_slip) g.drawImage(raw.k_slip, -131, -93, 262, 186); g.restore(); }
  if (q.over > .6) {                         // 打烊
    const u = still ? 1 : ease((q.over - .6) / .5), D = save.day; g.fillStyle = `rgba(40,18,8,${.45 * u})`; g.fillRect(0, 0, W, H); g.save(); g.translate(0, -(1 - u) * 300); if (raw.k_board) g.drawImage(raw.k_board, 24, 150, 352, 236); label('第 ' + D.n + ' 天，打烊了', 200, 199, 25, '#fff1cf', 'rgba(74,32,10,.95)'); label('来了 ' + D.seen + ' 位，赚了 ' + D.sum + ' 金币', 200, 251, 18, '#fff1cf', 'rgba(74,32,10,.95)'); const h = D.seen ? Math.round(D.hearts / D.seen) : 0; for (let i = 0; i < 5; i++) heart(200 + (i - 2) * 30, 303, 11, i < h ? '#e8503a' : 'rgba(60,26,10,.45)'); pill('出门去挖矿', 120, 420, 150, 19, '#4f8a3e'); pill('明天再开', 286, 420, 130, 19); g.restore();
  }
}
""")
i=s.index("  const q = SH, still = calm.matches; if (raw.k_desk)"); j=s.index("  // 锅\n",i)
s=s[:i]+"""  const q = SH, still = calm.matches; if (raw.h_kit) g.drawImage(raw.h_kit, 0, 0, W, H);
  // 小窗口：看得见外面坐着的客人
  g.save(); g.beginPath(); g.rect(12, 68, 107, 46); g.clip(); if (raw.h_hall) g.drawImage(raw.h_hall, 0, raw.h_hall.height * .10, raw.h_hall.width, raw.h_hall.height * .5, -14, 40, 190, 133); q.wait.forEach((c, i) => { const m = raw['p_' + GUESTS[c.who].s], k = .098; g.save(); g.translate(30 + i * 34, 126); g.scale(k, k); g.translate(-325, -820); if (m) { g.drawImage(m, 0, 0, 640, 820); face(c, FOLK[GUESTS[c.who].s]); } g.restore(); }); g.restore();
  // 单子夹在铁杆上，点一张就做那一张
  q.wait.forEach((c, i) => { const x = 128 + i * 90, on = q.act === c, y = on ? 57 : 53; g.save(); if (on) { g.shadowColor = 'rgba(232,120,30,.95)'; g.shadowBlur = 9 * SC; } if (raw.k_ticket) g.drawImage(raw.k_ticket, x, y, 87, 64); g.restore(); label(c.P.n + (c.order && c.order.F ? ' · ' + c.order.m : ''), x + 43, y + 17, 13.5, on ? '#c8442e' : '#a8562c', NOGLOW); const t = c.order && c.order.F ? c.order.name : '你来想', L = t.split(/(?=配)/); L.forEach((l, j) => label(l, x + 43, y + (L.length > 1 ? 32 : 39) + j * 15, Math.min(13, 78 / l.length), CH, NOGLOW)); }); if (!q.wait.length) label('还没有单子', 262, 92, 15, '#6a7a80', 'rgba(255,255,255,.8)');
"""+s[j:]
R("N && q.take && !still ?","N && q.act && !still ?"); R("g.drawImage(raw.k_book1, 12, 49, 54, 44.3); label('菜谱', 39, 97, 14,","g.drawImage(raw.k_book1, 10, 304, 54, 44.3); label('菜谱', 37, 354, 14,")
i=s.index(" if (!q.room && s_ < .5) { for (const [k, n, y] of [['k_book1'"); j=s.index(" if (!q.room && !q.ev) pill('后厨'",i); s=s[:i]+s[j:]
R("if (!q.room && !q.ev) pill('后厨', 362, 78, 60, 16, '#f3dfb4', CH);","if (!q.room && !q.ev && !q.over) { pill('后厨', 362, 78, 60, 16, q.wait.length ? '#c8442e' : '#f3dfb4', q.wait.length ? '#fff6e2' : CH); }")
R("y = q.room ? 322 : 486;","y = q.room ? 322 : 452;")
# 点
cut("  if (x < 74 && y > 54 && y < 108 && !q.cook && !q.ev) return openCook(0);","  if (q.cook) return; if (q.meal) {","""  if (q.room && x < 70 && y > 298 && y < 364 && !q.cook) return openCook(0);
  if (q.room && y > 50 && y < 122 && x > 126) { const c = q.wait[Math.floor((x - 128) / 90)]; if (c && !q.cook) { q.act = c; play('pop', .6, {rate: 1.3}); } return; }
  if (!q.room) {
    if (q.over > .9) { if (inPill(x, y, 120, 420, 150)) return leave(); if (inPill(x, y, 286, 420, 130)) { newDay(); q.queue = save.day.left.slice(); q.over = 0; q.rang = false; q.next = .4; play('swing', .8); } return; } if (q.over) return;
    if (q.ev) { if (q.ev.i >= 0 && q.ev.lt > .25) q.ev.lt = 99; return; } if (inPill(x, y, 362, 78, 60)) return go(1); if (y > 586 && y < 660 && x < 128) return openCook(x < 69 ? 0 : 3); const c = q.front; if (!c || c.st === 'in') { if (q.wait.length && inPill(x, y, 265, 646, 130)) go(1); return; }
    if (c.st === 'ask') { if (!c.said) { c.said = 1; c.sayT = 0; return play('pop', .5); } c.st = 'menu'; c.menuT = 0; q.opts = menuFor(c); q.pick = -1; q.say2 = null; return play('coin3', .6, {rate: 2.6}); }
    if (!q.opts.length) { if (inPill(x, y, 265, 650, 120)) { save.day.left = save.day.left.filter(w => w !== c.who); store(); c.st = 'out'; c.mood = 'sad'; c.go = [[118, 340], DOOR_]; q.front = null; q.next = 1.5; tell(c.P.n + '：没关系，我下次再来'); } return; }
    if (x > 138 && y > 514 && y < 638) { const i = Math.floor((y - 517) / 39); if (q.opts[i]) { q.pick = i; [q.say2, c.mood] = q.opts[i].say ??= reactTo(c, q.opts[i]); c.sayT = 0; play(q.opts[i].s >= 68 ? 'coin2' : 'pop', .6, {rate: q.opts[i].s >= 68 ? 1.5 : .8}); } return; }
    if (inPill(x, y, 200, 663, 100)) return q.pick < 0 ? tell('先点一样，看看他怎么说') : send(q.opts[q.pick]); if (inPill(x, y, 326, 663, 112)) return send({}); return;
  }
""")
R("if (dx < 0 && !q.room && !q.ev) go(1);","if (dx < 0 && !q.room && !q.ev && !q.over) go(1);")
R("(q.room) return q.cook ? 0 : go(0); return q.ev ? 0 : leave(); }","(q.room) return q.cook ? 0 : go(0); return q.ev ? 0 : leave(); }")
R("window.dig = {leave,","window.dig = {PEOPLE, SEATS, newDay, menuFor, reactTo, send, leave,")
