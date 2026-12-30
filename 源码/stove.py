# 后厨第二版：四口锅真的摆在台面上，食材从透明抽屉里拖进锅，四口锅各做各的；每位客人有名字
for k in('k_tray','k_glass','k_mini','k_grid','k_b0','k_b1','k_b2','k_b3'): ART[k]=uri(Image.open(k+'.png').convert('RGBA'),84)
for k in('k_crates',): ART.pop(k,None)
i=s.index("const POTS = ["); j=s.index("SPICE = [",i); s=s[:i]+"const POTS = [['煎', '铁板', 'k_grid'], ['炒', '炒锅', 'k_wok'], ['炸', '炸锅', 'k_fry'], ['蒸', '蒸笼', 'k_steam']], "+s[j:]
R(", KY = 412, PL = [200, 226];",""";
// 锅在台面上的位置：中间、宽、高。牌子写在 [4],[5]
const PAN = {煎: [102, 206, 148, 84, 34, 154], 炒: [299, 182, 128, 92, 372, 262], 蒸: [102, 326, 122, 82, 34, 402], 炸: [298, 336, 132, 72, 246, 402]}, COOK = 3, LAY = [[], [[0, 0, 66]], [[-29, 2, 56], [29, 2, 56]], [[-34, 9, 48], [34, 9, 48], [0, -14, 48]]], BOT = [188, 231, 275, 318], PILLS = [[367, 441], [367, 470]];
const newPots = () => Object.fromEntries(POTS.map(p => [p[0], {m: p[0], P: [], sp: -1, t: 0, done: false}]));
const nm = c => { const k = GUESTS[c.who].s; return (save.named || {})[k] ? PEOPLE[k].名 : PEOPLE[k].n; };""")
cut("const CRATES = [","function icon(","const CRATES = [['肉', ['bacon', 'nur', 'thu', 'ball', 'schnitzel', 'knuckle'], '#b8402a'], ['面包', ['pretzel', 'brot', 'crois', 'bagu', 'bagel'], '#b07a2c'], ['蔬菜', ['pea', 'kraut', 'gurke'], '#4f8a3e'], ['芝士', ['emm', 'brie', 'mozz'], '#b8901c'], ['甜点', ['cake', 'roll'], '#a04a78'], ['空着', [], '#7a868c']];\n")
cut("function keep() {","const RANK","const potFood = () => Object.values(SH.pots).flatMap(o => o.P.map(p => p.f));\nfunction keep() { const q = SH, m = {}; for (const f of [...q.stock, ...potFood(), ...(q.meal ? q.meal.plate.map(p => p.f) : []), ...(q.hold && q.hold.f ? [q.hold.f] : [])]) { const k = skey(f); m[k] = (m[k] || 0) + 1; } save.stock = m; save.gold = q.coins; store(); }\n")
R("SH = {t: 0, room: 0,","SH = {pots: newPots(), hold: null, open: -1, tro: 0, t: 0, room: 0,")
R("都放进后厨的框里了","都放进后厨的抽屉里了")
cut("const cellW = ","function react(","const TC = 64, traySpan = () => Math.max(0, inCrate(CRATES[SH.open]).length * TC - 366);\n")
cut("const moodOf = ","const faced","const moodOf = (P, i) => { const r = P.map((p, j) => j === i ? 0 : react(P[i].f, p.f)); return r.includes(-1) ? -1 : r.includes(1) ? 1 : 0; };\n")
cut("function addFood(f) {","const lastSig","""const potAt = (x, y) => { for (const [k, [a, b, w, h]] of Object.entries(PAN)) if (Math.abs(x - a) < w / 2 + 20 && Math.abs(y - b) < h / 2 + 26) return k; return ''; };
const giveBack = f => { SH.stock.push(f); keep(); play('swing', .4, {rate: 1.4}); };
function putIn(m, f, x, y) {                  // 食材下锅，马上就开始做
  const q = SH, o = q.pots[m]; if (o.P.length >= 3) { giveBack(f); return tell('一口锅最多三样'); }
  o.P.push({f, t: 0, x, y}); o.t = 0; o.done = false; const [cx, cy] = PAN[m], n = o.P.length; keep(); play('thump', .5, {rate: 1.1}); play('steam', .7, {rate: {煎: 1.2, 炒: 1.35, 炸: 1.7, 蒸: .8}[m], at: .06}); q.talk = {f, t: 0, x: cx, y: cy - 30};
  const i = n - 1, k = moodOf(o.P, i); if (k) { play(k > 0 ? 'coin2' : 'thump', .55, {rate: k > 0 ? 1.7 : .7, at: .18}); o.P.forEach((p, j) => { const v = j !== i && react(f, p.f); if (v) q.fx.push({mood: v, x: cx + (LAY[n][i][0] + LAY[n][j][0]) / 2, y: cy - 34, t: 0}); }); }
}
function shakeOn(m, j) { const q = SH, o = q.pots[m]; if (!o.P.length) return tell('锅里还没有食材'); o.sp = o.sp === j ? -1 : j; play('pop', .6, {rate: 1.3}); tell(o.sp < 0 ? '不放' + SPICE[j][1] + '了' : '加了' + SPICE[j][1]); }
function dish(m) {                           // 做好了，装盘。食材对得上哪张单子，就算哪一位的
  const q = SH, o = q.pots[m]; if (q.meal) return; if (!q.act) return tell('还没有单子，先去前台问问客人');
  const names = L => L.map(f => root(f).n).sort().join('+'), mine = names(o.P.map(p => p.f)); q.act = q.wait.find(c => c.order && c.order.F && names(c.order.F) === mine) || q.act;
  const r = judge(o.P, m, o.sp, q.act, []); q.meal = {plate: o.P.map(p => ({f: p.f})), m, spice: o.sp, r, t: 0, from: PAN[m]}; q.pots[m] = {m, P: [], sp: -1, t: 0, done: false}; q.talk = null; q.bell = 9; keep(); play(r.tier === 2 ? 'tadaBig' : r.tier ? 'tada' : 'pop', r.tier ? .8 : .7); if (r.tier) S.shake = 5 * r.tier; if (r.fame && !(save.cook ??= {})[r.fame]) { save.cook[r.fame] = {n: 0, best: 0, pay: 0}; q.meal.fresh = true; store(); }
}
function ring() { const q = SH; if (!q.meal || q.bell < 1) return; q.bell = 0; play('coin3', .8, {rate: 2.2}); }
""")
R(" q.meal = null; q.plate = []; q.spice = -1; if (c.st !== 'sit')"," q.meal = null; if (c.st !== 'sit')")
R(" for (const p of q.plate) p.t += dt;",""" for (const o of Object.values(q.pots)) if (o.P.length) { for (const p of o.P) p.t += dt; const was = o.t; o.t += dt; if (!o.done) { if (q.room && Math.floor(was / .9) < Math.floor(o.t / .9)) play('steam', .28, {rate: {煎: 1.25, 炒: 1.4, 炸: 1.8, 蒸: .8}[o.m]}); if (o.t >= COOK) { o.done = true; play('coin3', .5, {rate: 1.7}); } } }
  q.tro = Math.min(1, q.tro + dt * 5); if (q.meal && q.bell >= .45 && q.bell - dt < .45) serve(); if (q.room && !save.met3) { save.met3 = true; store(); tell('点开抽屉，把食材拖到锅里'); }""")
i=s.index("  if (q.cook) { const k = q.cook, was = k.t;"); j=s.index("\n",i); s=s[:i]+s[j+1:]
R("y = q.room ? 322 : 452;","y = q.room ? 272 : 222;")
# ---- 名字 ----
s=s.replace("label(e.c.P.n, 265,","label(nm(e.c), 265,").replace("label(c.P.n, 265,","label(nm(c), 265,").replace("tell(c.P.n + '：","tell(nm(c) + '：").replace("label(c.P.n + (c.order","label(nm(c) + (c.order")
assert "c.P.n" not in s
R("return A;\n}\nfunction evStep","if (liked && !(save.named ??= {})[s_]) A.push([P.自我介绍, 'happy']); return A;\n}\nfunction evStep")
R("if (r.s >= 68) (save.fav ??= {})[GUESTS[c.who].s] = true;","if (r.s >= 68) { (save.fav ??= {})[GUESTS[c.who].s] = true; (save.named ??= {})[GUESTS[c.who].s] = true; }")
s=s.replace("label(G_.n, ","label((save.named || {})[G_.s] ? PEOPLE[G_.s].名 : G_.n, ")
# ---- 画 ----
i=s.index("  // 锅\n  for (const [k, n, art, x, y] of POTS)"); j=s.index("function stamp(",i)
s=s[:i]+r"""  counter(); if (q.meal) mealView(); else if (q.hold) { const h = q.hold, m = potAt(h.x, h.y - 14); if (h.f) { g.fillStyle = 'rgba(30,20,20,.22)'; g.beginPath(); g.ellipse(h.x, h.y + 26, 26, 8, 0, 0, 7); g.fill(); icon(h.f, h.x, h.y - 18, 68, still ? 0 : Math.sin(q.t * 9) * .09, 1, 1, 'shock'); } else { const b = raw['k_b' + h.sp]; g.save(); g.translate(h.x, h.y - 20); g.rotate(m ? 2.3 : 0); if (b) g.drawImage(b, -34, -34, 68, 68); g.restore(); } }
  if (q.talk && !q.meal && !q.hold) bubble(q.talk);
}
const SHADE = new Map(), HUE = {煎: '#a05a24', 炒: '#c07a34', 炸: '#e0962c', 蒸: '#d8e4e0'};
function browned(f, x, y, size, a, sx, sy, mood, m, u) {   // 越做颜色越深
  icon(f, x, y, size, a, sx, sy, mood); if (u <= 0) return; const key = f.s + '-' + mood, i = img[key]; if (!i) return; const id = key + '#' + m; if (!SHADE.has(id)) { const c = document.createElement('canvas'), z = c.getContext('2d'); c.width = i.c.width; c.height = i.c.height; z.drawImage(i.c, 0, 0); z.globalCompositeOperation = 'source-in'; z.fillStyle = HUE[m]; z.fillRect(0, 0, c.width, c.height); img[id] = {...i, c}; SHADE.set(id, 1); }
  g.save(); g.globalAlpha *= .62 * u; g.globalCompositeOperation = 'multiply'; const b = SPR[f.s + '-idle'], z = size / Math.max(b[4], b[5]), C_ = Math.cos(a), S_ = Math.sin(a), mx = (b[2] + b[4] / 2 + (b[6] ? b[6][0] : 0)) * z, my = (b[3] + b[5] / 2 + (b[6] ? b[6][1] : 0)) * z; sprite(id, x - (mx * C_ - my * S_), y - (mx * S_ + my * C_), z, a, sx, sy); g.restore();
}
function flame(x, y, h, w) { for (const [k, c] of [[1, 'rgba(90,150,235,.75)'], [.62, 'rgba(255,190,80,.9)']]) { g.fillStyle = c; g.beginPath(); g.moveTo(x - w * k, y); g.quadraticCurveTo(x - w * k * .8, y - h * k * .6, x, y - h * k); g.quadraticCurveTo(x + w * k * .8, y - h * k * .6, x + w * k, y); g.quadraticCurveTo(x, y + w * .5, x - w * k, y); g.fill(); } }
function puff(x, y, n, wide, high, a, size, speed = .55) { if (calm.matches) return; for (let i = 0; i < n; i++) { const t = (SH.t * speed + i / n) % 1, z = size * (.6 + t * .9); g.globalAlpha = Math.sin(t * Math.PI) * a; g.drawImage(STEAM, x + Math.sin(i * 2.4 + 1) * wide + Math.sin(SH.t + i) * 4 - z / 2, y - t * high - z / 2, z, z); } g.globalAlpha = 1; }
function counter() {                         // 四口锅、出菜台、抽屉
  const q = SH, still = calm.matches, T = still ? 0 : q.t, order = q.act && q.act.order && q.act.order.F ? q.act.order : null, over = q.hold ? potAt(q.hold.x, q.hold.y - 14) : '';
  { const on = q.pots.炒.P.length > 0; for (let i = 0; i < 9; i++) { const a = Math.PI * (.14 + .72 * i / 8), f = 1 + .3 * Math.sin(T * 13 + i * 2.1); flame(299 + Math.cos(a) * 60, 214 + Math.sin(a) * 38, (on ? 15 : 8) * f, on ? 5 : 3.4); } }
  { const [x, y, w, h] = PAN.炸, on = q.pots.炸.P.length; for (let i = 0; i < 12; i++) { const t = (T * .7 + dice('oil', i)) % 1; g.strokeStyle = `rgba(255,240,190,${.8 * (1 - t)})`; g.lineWidth = 1.3; g.beginPath(); g.arc(x + (dice('oil', i + 40) - .5) * w * .86, y + (dice('oil', i + 80) - .5) * h * .8, 1 + t * (on ? 5 : 2.4), 0, 7); g.stroke(); } }
  puff(102, 318, 4, 34, 60, .30, 54, .32);
  for (const [k, o] of Object.entries(q.pots)) {
    const [cx, cy, w, h, lx, ly] = PAN[k], N = o.P.length, u = o.done ? 1 : clamp(o.t / COOK, 0, 1), hot = over === k, aim_ = order && order.m === k && !o.done;
    if (hot || aim_ && q.hold && q.hold.f) { g.save(); g.strokeStyle = hot ? '#ffd45a' : 'rgba(255,212,90,.65)'; g.lineWidth = hot ? 4 : 2.5; if (!hot) g.setLineDash([7, 6]); g.beginPath(); if (k === '煎' || k === '炸') g.roundRect(cx - w / 2 - 3, cy - h / 2 - 3, w + 6, h + 6, 8); else g.ellipse(cx, cy, w / 2 + 4, h / 2 + 4, 0, 0, 7); g.stroke(); g.restore(); }
    o.P.forEach((p, i) => { const [dx, dy, z] = LAY[N][i], e = still ? 1 : Math.min(1, .2 + p.t); p.x += (cx + dx - p.x) * e * .35; p.y += (cy + dy - p.y) * e * .35; let x = p.x, y = p.y, a = 0, sy = 1; const m = moodOf(o.P, i), go_ = p.t > .3 && !still && !o.done;
      if (go_) { if (k === '炒') { y -= Math.abs(Math.sin(T * 6.5 + i * 1.7)) * 26; a = Math.sin(T * 6.5 + i) * .5; } if (k === '煎') { y -= Math.abs(Math.sin(T * 9 + i)) * 3; if (o.t > 1.4 && o.t < 1.9) { const v = (o.t - 1.4) / .5; y -= Math.sin(v * Math.PI) * 30; a = v * Math.PI * 2; } } if (k === '炸') { y += Math.sin(T * 5 + i * 2) * 3; a = Math.sin(T * 4 + i) * .14; } if (k === '蒸') sy = 1 + Math.sin(T * 4 + i) * .03; } else if (o.done && !still) y -= Math.abs(Math.sin(T * 4 + i)) * 4;
      g.fillStyle = 'rgba(20,10,8,.34)'; g.beginPath(); g.ellipse(cx + dx + 2, cy + dy + z * .38, z * .40, z * .12, 0, 0, 7); g.fill(); browned(m ? faced(p.f, m) : p.f, x, y, z, a, 1, sy, 'idle', k, u);
      if (k === '炸' && p.t > .15) { g.fillStyle = 'rgba(238,176,52,.50)'; g.beginPath(); g.ellipse(cx + dx, cy + dy + z * .30, z * .48, z * .17, 0, 0, 7); g.fill(); for (let j = 0; j < 7; j++) { const t = (T * 1.6 + j / 7) % 1, b = j * .9 + i; g.fillStyle = `rgba(255,246,206,${.85 * (1 - t)})`; g.beginPath(); g.arc(cx + dx + Math.cos(b) * z * .46, cy + dy + z * .28 + Math.sin(b) * z * .15 - t * 4, 1.5 + t * 3, 0, 7); g.fill(); } } });
    if (N && !o.done) { if (k === '蒸') puff(cx, cy, 6, 40, 90, .55, 78, .5); else puff(cx, cy - 8, 5, w * .3, 76, .42, 54, .8); if (k === '煎' && !still) for (let i = 0; i < 6; i++) { const t = (T * 2.3 + i / 6) % 1; g.fillStyle = `rgba(255,214,120,${1 - t})`; g.beginPath(); g.arc(cx + Math.cos(i * 2.2) * (20 + t * 46), cy + 14 - Math.sin(t * Math.PI) * 22, 1.7, 0, 7); g.fill(); } }
    if (o.sp >= 0) { const m = raw['d_' + SPICE[o.sp][0]]; if (m) g.drawImage(m, cx + w / 2 - 34, cy + h / 2 - 30, 34, 34); }
    if (N) { if (o.done) { const v = still ? 0 : Math.sin(T * 5) * 1.5; pill('好了，装盘', cx, cy + h / 2 + 12 + v, 96, 14, '#4f8a3e'); } else { g.lineCap = 'round'; g.lineWidth = 5; g.strokeStyle = 'rgba(40,24,16,.55)'; g.beginPath(); g.moveTo(cx - 34, cy + h / 2 + 11); g.lineTo(cx + 34, cy + h / 2 + 11); g.stroke(); g.strokeStyle = '#f2b632'; g.beginPath(); g.moveTo(cx - 34, cy + h / 2 + 11); g.lineTo(cx - 34 + 68 * u, cy + h / 2 + 11); g.stroke(); } }
    else { const n = POTS.find(p => p[0] === k)[1]; label(n, cx, cy + h / 2 + 13, 15, aim_ ? '#ffd45a' : '#fff6e2', 'rgba(20,24,28,.95)'); }
  }
  for (const f of q.fx) if (f.mood) { const x = f.x, y = f.y - f.t * 26; g.globalAlpha = clamp(1 - f.t / 1.3, 0, 1); if (f.mood > 0) heart(x, y, 15, '#d8402f'); else { g.strokeStyle = '#ffdc8a'; g.lineWidth = 4; g.lineCap = 'round'; for (let i = 0; i < 4; i++) { const a = i * 1.57 + .78; g.beginPath(); g.moveTo(x + Math.cos(a) * 5, y + Math.sin(a) * 5); g.lineTo(x + Math.cos(a) * 14, y + Math.sin(a) * 14); g.stroke(); } } g.globalAlpha = 1; }
  // 出菜台：空盘子、铃、四个调味瓶
  g.fillStyle = 'rgba(30,40,46,.28)'; g.beginPath(); g.ellipse(51, 460, 40, 27, 0, 0, 7); g.fill(); if (raw.d_plate) g.drawImage(raw.d_plate, 6, 411, 86, 86); if (!q.meal && raw.k_bell) g.drawImage(raw.k_bell, 98, 430, 64, 46.5);
  SPICE.forEach((s_, i) => { if (q.hold && q.hold.sp === i) return; const b = raw['k_b' + i]; g.fillStyle = 'rgba(30,40,46,.28)'; g.beginPath(); g.ellipse(BOT[i] + 3, 475, 16, 5, 0, 0, 7); g.fill(); if (b) g.drawImage(b, BOT[i] - 27, 424, 54, 54); });
  pill('菜谱', ...PILLS[0], 58, 13, '#3f7350'); pill(q.sell ? '不卖了' : '卖食材', ...PILLS[1], 58, 13, q.sell ? '#c8442e' : '#f3dfb4', q.sell ? '#fff6e2' : CH);
  drawers(order);
}
const boxOf = i => SH.open < 0 ? [3 + i % 3 * 132.5, 490 + Math.floor(i / 3) * 104, 129, 102] : [3 + i * 66, 624, 64, 72];
function drawers(order) {
  const q = SH, still = calm.matches, need = order ? order.F.map(f => f.n).filter(n => !Object.values(q.pots).some(o => o.P.some(p => p.f.n === n)) && !(q.hold && q.hold.f && q.hold.f.n === n)) : [];
  const badge = (n, x, y, r = 8) => { g.fillStyle = '#7a3a20'; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); label(n, x, y + .5, r * 1.5, '#fff', NOGLOW); }, want = (x, y, r) => { g.save(); g.strokeStyle = '#f2a51e'; g.lineWidth = 3; g.setLineDash([6, 5]); g.lineDashOffset = still ? 0 : -q.t * 14; g.beginPath(); g.arc(x, y, r, 0, 7); g.stroke(); g.restore(); };
  CRATES.forEach((C, i) => { const [x, y, w, h] = boxOf(i), big = q.open < 0, L = inCrate(C), m = raw[big ? 'k_glass' : 'k_mini']; if (m) g.drawImage(m, x, y, w, h);
    if (big) { g.save(); g.beginPath(); g.rect(x + 7, y + 7, w - 14, h - 26); g.clip(); const S_ = L.slice(0, 4), cw = (w - 18) / Math.max(2, S_.length); S_.forEach((e, j) => { const X = x + w / 2 + (j - (S_.length - 1) / 2) * cw, Y = y + 52, z = Math.min(44, cw + 6); icon(e.f, X, Y, z); if (need.includes(e.f.n)) want(X, Y, z * .56); badge(e.c, X + z * .34, Y - z * .36, 7.5); }); if (!L.length) label(C[1].length ? '空的' : '以后放新食材', x + w / 2, y + 48, 13, '#7a8a90', NOGLOW); g.fillStyle = 'rgba(255,255,255,.20)'; for (const [a, b] of [[14, 20], [42, 8]]) { g.beginPath(); g.moveTo(x + a + 34, y); g.lineTo(x + a + 34 + b, y); g.lineTo(x + a - 24 + b, y + h); g.lineTo(x + a - 24, y + h); g.fill(); } g.restore(); }
    else { const hot = q.open === i; if (hot) { box(x + 1, y + 1, w - 2, h - 2, 6); g.fillStyle = 'rgba(242,182,50,.35)'; g.fill(); } if (L[0]) icon(L[0].f, x + w / 2, y + 36, 30); if (L.some(e => need.includes(e.f.n)) && !hot) want(x + w / 2, y + 36, 18); }
    const tw = C[0].length * 14 + 10; box(x + (big ? 4 : w / 2 - tw / 2), y + 3, tw, 18, 5); g.fillStyle = C[2]; g.fill(); label(C[0], x + (big ? 4 + tw / 2 : w / 2), y + 12.5, 13, '#fff6e2', NOGLOW); });
  if (q.open < 0) return; const u = still ? 1 : ease(q.tro), C = CRATES[q.open], L = inCrate(C); g.save(); g.beginPath(); g.rect(0, 486, W, 137); g.clip(); g.translate(0, -(1 - u) * 60); g.globalAlpha = u; if (raw.k_tray) g.drawImage(raw.k_tray, 3, 488, 394, 132);
  const max = traySpan(), sc = q.scroll[q.open] = clamp(q.scroll[q.open] || 0, 0, max), pad = Math.max(0, (366 - L.length * TC) / 2); g.beginPath(); g.rect(14, 492, 372, 106); g.clip(); if (!L.length) label(C[1].length ? '这一格是空的，去挖一点吧' : '空着，以后放新食材', 200, 544, 16, '#6a7a80', NOGLOW);
  L.forEach((e, j) => { const X = 17 + pad + TC * (j + .5) - sc, Y = 538; if (X < -30 || X > 430) return; g.fillStyle = 'rgba(60,80,88,.22)'; g.beginPath(); g.ellipse(X, Y + 24, 24, 6, 0, 0, 7); g.fill(); icon(e.f, X, Y, 54); if (need.includes(e.f.n)) want(X, Y, 31); badge(e.c, X + 23, Y - 24, 9); if (q.sell) { coinDraw(X - 14, Y + 40, 7); label(e.f.v, X + 7, Y + 40, 15, '#b8402a', 'rgba(255,255,255,.95)'); } else { let fs = 13.5; g.font = fs + 'px StarCN,system-ui,sans-serif'; fs = Math.min(fs, fs * 61 / g.measureText(e.f.n).width); label(e.f.n, X, Y + 40, fs, '#2e2420', 'rgba(255,255,255,.95)'); } });
  if (sc < max - 4) label('›', 378, 540, 28, '#7a3a20', '#fff'); if (sc > 4) label('‹', 22, 540, 28, '#7a3a20', '#fff'); g.restore(); label('点这里合上', 200, 607, 12, '#4e5c62', NOGLOW);
}
function mealView() {                        // 装盘：从锅里飞到大盘子上，按铃端走
  const q = SH, M_ = q.meal, still = calm.matches, k = still ? 1 : ease(M_.t / .4), pop_ = still || M_.t < .4 ? 1 : 1 + .08 * Math.sin((M_.t - .4) * 24) * Math.max(0, 1 - (M_.t - .4) / .5); g.fillStyle = `rgba(24,30,34,${.5 * k})`; g.fillRect(0, 124, W, H - 124);
  if (M_.r.tier) { const l = g.createRadialGradient(200, 300, 30, 200, 300, 230); l.addColorStop(0, `rgba(255,236,160,${.42 * M_.r.tier * k})`); l.addColorStop(1, 'rgba(255,220,130,0)'); g.fillStyle = l; g.fillRect(0, 124, W, 400); } g.save(); g.translate(M_.from[0] + (200 - M_.from[0]) * k, M_.from[1] + (300 - M_.from[1]) * k); g.scale((.35 + .65 * k) * pop_, (.35 + .65 * k) * pop_); drawMeal(M_, 0, 0, 310); g.restore();
  g.globalAlpha = still ? 1 : clamp((M_.t - .4) * 4, 0, 1); const s_ = M_.r.fame ? (M_.fresh ? '新菜谱：' : '名菜：') + M_.r.fame : ['做好了', '不错的搭配', '绝配！'][M_.r.tier]; g.font = '22px StarCN,system-ui,sans-serif'; pill(s_, 200, 172, g.measureText(s_).width + 40, 20, M_.r.tier ? '#c8442e' : '#a8562c');
  const sw = still ? 0 : q.bell < .5 ? Math.sin(q.bell * 40) * .14 * (1 - q.bell * 2) : Math.sin(q.t * 3) * .04; if (raw.k_bell) { g.save(); g.translate(200, 516); g.rotate(sw); g.drawImage(raw.k_bell, -62, -88, 124, 90); g.restore(); } pill('按铃，端给' + (q.act ? nm(q.act) : '客人'), 200, 548, 190, 20, '#4f8a3e'); g.globalAlpha = 1;
  if (!still && M_.t > .35 && M_.t < 1) { g.globalAlpha = 1 - (M_.t - .35) / .65; for (let i = 0; i < 9; i++) g.drawImage(STEAM, 200 + Math.cos(i * .7) * (40 + M_.t * 150) - 80, 296 + Math.sin(i * .7) * (30 + M_.t * 110) - 80, 160, 160); g.globalAlpha = 1; }
  if (M_.fresh) { const v = M_.t - .9; if (v > 0) { if (v - lastReal <= 0) { play('thump', 1, {rate: .7}); S.shake = 12; } stamp(306, 384, still ? 1 : 1 + 1.4 * Math.exp(-v * 14), 1); } }
}
function bubble(b) {                         // 食材说话：脾气就是线索
  const s_ = TASTE.脾气[root(b.f).n], kn = knowText(b.f), L = wrap(s_, 16, 190), w_ = 214, h = 16 + L.length * 22 + (kn ? 19 : 0), x = clamp(b.x, 116, 284), y = Math.max(52, b.y - h - 14), a = clamp(Math.min(b.t * 7, (3.4 - b.t) * 4), 0, 1); g.globalAlpha = a; g.fillStyle = '#fffaf0'; box(x - w_ / 2, y, w_, h, 14); g.fill(); g.strokeStyle = '#2b150c'; g.lineWidth = 1.8; g.stroke(); g.fillStyle = '#fffaf0'; g.beginPath(); g.moveTo(b.x - 8, y + h - 2); g.lineTo(b.x, y + h + 11); g.lineTo(b.x + 8, y + h - 2); g.fill(); g.beginPath(); g.moveTo(b.x - 8, y + h); g.lineTo(b.x, y + h + 11); g.lineTo(b.x + 8, y + h); g.stroke(); L.forEach((l, j) => label(l, x, y + 19 + j * 22, 16, CH, NOGLOW)); if (kn) label(kn, x, y + h - 14, 14, '#b8402a', NOGLOW); g.globalAlpha = 1;
}
"""+s[j:]
# ---- 手：从抽屉拖进锅，从锅里拖出来，拿瓶子 ----
i=s.index("const crateAt = "); j=s.index("const letGo = e => {",i)
s=s[:i]+"""const trayAt = (x, y) => { const q = SH; if (q.open < 0 || y < 490 || y > 596) return null; const L = inCrate(CRATES[q.open]), pad = Math.max(0, (366 - L.length * TC) / 2), j = Math.floor((x - 17 - pad + (q.scroll[q.open] || 0)) / TC); return L[j] || null; };
const foodAt = (x, y) => { for (const [m, o] of Object.entries(SH.pots)) { const i = o.P.findIndex(p => Math.hypot(x - p.x, y - p.y) < 30); if (i >= 0) return {m, i}; } return null; };
cv.addEventListener('pointerdown', e => {
  if (!SH || B || SH.t < .3 || drag) return; const [x, y] = at(e), q = SH; try { cv.setPointerCapture(e.pointerId); } catch {} drag = {id: e.pointerId, x0: x, y0: y, x, y, sc: q.scroll[q.open] || 0}; if (!q.room || q.meal) return;
  const t = trayAt(x, y), b = y > 420 && y < 484 ? BOT.findIndex(v => Math.abs(v - x) < 21) : -1, p = foodAt(x, y); if (t) drag.tray = t; else if (b >= 0) drag.bot = b; else if (p) drag.pot = p;
});
cv.addEventListener('pointermove', e => {
  if (!SH || !drag || e.pointerId !== drag.id) return; const q = SH, d = drag; [d.x, d.y] = at(e); const dx = d.x - d.x0, dy = d.y - d.y0; if (q.hold) { q.hold.x = d.x; q.hold.y = d.y; return; } if (d.slide) { q.scroll[q.open] = d.sc - dx; return; } if (d.moved || Math.hypot(dx, dy) < 8) return; d.moved = true;
  if (d.tray) { if (q.sell || traySpan() && Math.abs(dx) > Math.abs(dy) * 1.3) { d.slide = true; return; } const f = take(d.tray.f.n); if (f) q.hold = {f, x: d.x, y: d.y}; } else if (d.bot >= 0) q.hold = {sp: d.bot, x: d.x, y: d.y}; else if (d.pot) { const o = q.pots[d.pot.m], p = o.P.splice(d.pot.i, 1)[0]; if (p) { if (!o.P.length) o.sp = -1; o.t = 0; o.done = false; q.hold = {f: p.f, x: d.x, y: d.y}; } } if (q.hold) { q.talk = null; play('pop', .5, {rate: 1.15}); }
});
cv.addEventListener('wheel', e => { if (!SH || B || !SH.room || SH.open < 0) return; e.preventDefault(); SH.scroll[SH.open] = (SH.scroll[SH.open] || 0) + e.deltaY + e.deltaX; }, {passive: false});
"""+s[j:]
R("  const d = drag; drag = null; if (!SH || !d) return; const q = SH, {x, y} = d, dx = x - d.x0; if (d.i < 0 && Math.abs(dx) > 90)","""  const d = drag; if (!d || e.pointerId !== d.id) return; drag = null; if (!SH) return; const q = SH, {x, y} = d, dx = x - d.x0;
  if (q.hold) { const h = q.hold, m = e.type === 'pointercancel' ? '' : potAt(x, y - 14) || potAt(x, y); q.hold = null; if (h.f) m ? putIn(m, h.f, x, y - 18) : giveBack(h.f); else if (m) shakeOn(m, h.sp); return; }
  if (!d.tray && !d.pot && !(d.bot >= 0) && Math.abs(dx) > 90)""")
R("else if (dx > 0 && q.room && !q.cook) go(0); return; }","else if (dx > 0 && q.room && !q.meal) go(0); return; }")
R("  if (q.room && x < 70 && y > 298 && y < 364 && !q.cook) return openCook(0);\n","")
i=s.index("  if (q.cook) return; if (q.meal) { if (inPill("); j=s.index("cv.addEventListener('pointerup', letGo)",i)
s=s[:i]+"""  if (q.meal) { if (q.meal.t > .7 && y > 124) ring(); return; }
  if (inPill(x, y, ...PILLS[0], 58, 26)) return openCook(0); if (inPill(x, y, ...PILLS[1], 58, 26)) { q.sell = !q.sell; q.sure = ''; if (q.sell && q.open < 0) { q.open = 0; q.tro = 0; } play('pop', .5, {rate: 1.1}); return q.sell ? tell('点哪样，就卖掉哪样。做成菜更值钱') : undefined; }
  if (d.tray) { const f = d.tray.f; if (!q.sell) { q.talk = {f, t: 0, x, y: 508}; return play('pop', .4); }
    const one = q.stock.filter(k => k.n === f.n).sort((a, b) => a.v - b.v)[0], key = one.no ? one.n + one.no : ''; if (key && q.sure !== key) { q.sure = key; play('lid', .5); return tell('传说食材！再点一次，就卖 ' + one.v); } q.sure = ''; q.stock.splice(q.stock.indexOf(one), 1); q.coins += one.v; play('coin' + Math.floor(Math.random() * 5), .7, {rate: 1.1}); q.fx.push({s: '+' + one.v, x: 200, y: 240, t: 0}); for (let i = 0; i < 4; i++) q.fx.push({coin: true, x: x + rnd(-10, 10), y, vx: rnd(-50, 50), vy: rnd(-240, -140), t: -i * .04}); return keep(); }
  if (y > 486) { const i = CRATES.findIndex((_, i) => { const [a, b, w, h] = boxOf(i); return x >= a && x <= a + w && y >= b && y <= b + h; }); if (i >= 0) { q.open = q.open === i ? -1 : i; q.tro = 0; return play('swing', .6, {rate: 1.25}); } if (q.open >= 0 && y > 594 && y < 624) { q.open = -1; q.sell = false; return play('swing', .5, {rate: .9}); } return; }
  if (d.bot >= 0) { const L = Object.values(q.pots).filter(o => o.P.length); return L.length === 1 ? shakeOn(L[0].m, d.bot) : tell('把' + SPICE[d.bot][1] + '拖到锅上'); }
  const m = potAt(x, y); if (m) { const o = q.pots[m]; if (o.done) return dish(m); if (d.pot && o.P[d.pot.i]) { const p = o.P[d.pot.i]; q.talk = {f: p.f, t: 0, x: p.x, y: p.y - 30}; return play('pop', .4); } if (!o.P.length) { play('lid', .6, {rate: 1.1}); return tell({煎: '铁板：第一样香一点，脆一点', 炒: '炒锅：第一样更入味，会咸一点', 炸: '炸锅：第一样最脆，也最油', 蒸: '蒸笼：第一样变软，去油'}[m]); } }
};
"""+s[j:]
s=s.replace("&& !q.cook) { q.act = c;","&& !q.meal?.x) { q.act = c;") if "&& !q.cook) { q.act = c;" in s else s
# 菜谱册：放进锅里
i=s.index("const canFill = d =>"); j=s.index("\n",i); s=s[:i]+"const canFill = d => SH && !SH.meal && d.料.every(n => [...SH.stock, ...SH.pots[d.锅].P.map(p => p.f)].some(f => f.n === n));"+s[j:]
R("const q = SH; q.stock.push(...q.plate.map(p => p.f)); q.plate = []; q.spice = -1; q.pot = d.锅; q.sell = false; for (const n of d.料) q.plate.push({f: take(n), t: 0, x: 200, y: KY}); keep(); B = null; go(1); return play('pop', .8); }","const q = SH, o = q.pots[d.锅]; q.stock.push(...o.P.map(p => p.f)); q.pots[d.锅] = {m: d.锅, P: [], sp: -1, t: 0, done: false}; q.sell = false; for (const n of d.料) putIn(d.锅, take(n), 200, 480); q.talk = null; B = null; go(1); return; }")
s=s.replace("放进盘子","放进锅里")
s=s.replace("window.dig = {PEOPLE,","window.dig = {putIn, dish, nm, PAN, PEOPLE,",1)
import re as _re
print('旧变量',[m for m in ('q.plate','SH.plate','KY','q.spice','q.pot,','q.pot ','q.pot;','inCrate(C).length') if m in s])
