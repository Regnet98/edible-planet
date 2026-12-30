# 菜谱册和评分册：和图鉴用同一本书的翻页，绿封面
R("function drawShop(real) {","""const DISH = Object.entries(TASTE.菜), CPG = [{t: 0, a: 0}, {t: 0, a: 8}, {t: 1}, ...GUESTS.map((_, i) => ({t: 2, g: i}))], CTAB = [['菜谱', '#3f7350', 0], ['家乡菜', '#b07a2c', 2], ['评分', '#b5493a', 3]];
const foodOf = n => FULL.find(f => f.n === n), made_ = n => (save.cook || {})[n], tryable = d => d.料.some(n => save.seen.includes(n));
const hearts = (x, y, n, z = 7) => { for (let i = 0; i < 5; i++) heart(x + (i - 2) * z * 2.5, y, z, i < n ? '#d8402f' : 'rgba(150,100,60,.28)'); };
function bowlRow(x, y, n, z = 1) {           // 五只小碗，做得越多越满
  for (let i = 0; i < 5; i++) { const full = i < bowls(n), X = x + (i - 2) * 21 * z, lo = i ? RANK[i - 1] : 0, part = full ? 1 : i === bowls(n) ? (n - lo) / (RANK[i] - lo) : 0; g.save(); g.translate(X, y); g.scale(z, z); g.beginPath(); g.moveTo(-8, -3); g.quadraticCurveTo(-7, 6, 0, 6); g.quadraticCurveTo(7, 6, 8, -3); g.closePath(); g.fillStyle = full ? '#fffaf0' : 'rgba(255,250,240,.55)'; g.fill(); if (part > 0) { g.save(); g.clip(); g.fillStyle = full ? '#e8a22e' : '#f0c878'; g.fillRect(-9, 6 - 9 * part, 18, 12); g.restore(); if (full) { g.fillStyle = '#f2b84a'; g.beginPath(); g.ellipse(0, -3.4, 6.6, 3.2, 0, Math.PI, 0); g.fill(); } } g.strokeStyle = full ? '#5a3214' : 'rgba(90,50,20,.45)'; g.lineWidth = 1.5; g.beginPath(); g.moveTo(-8.6, -3); g.lineTo(8.6, -3); g.moveTo(-8, -3); g.quadraticCurveTo(-7, 6, 0, 6); g.quadraticCurveTo(7, 6, 8, -3); g.stroke(); g.restore(); }
}
function plateAt(d, n, x, y, w) {            // 做过的是画，没做过的是黑影
  const on = made_(n), m = raw[(on ? 'm_' : 'q_') + d.图]; g.save(); g.shadowColor = 'rgba(80,34,10,.35)'; g.shadowBlur = 6 * SC; g.shadowOffsetY = 3 * SC; if (raw.d_plate && !on) g.drawImage(raw.d_plate, x - w / 2, y - w / 2, w, w); if (on && m) g.drawImage(m, x - w / 2, y - w / 2, w, w); g.restore(); if (!on && m) { g.globalAlpha *= .86; g.drawImage(m, x - w / 2, y - w / 2, w, w); g.globalAlpha = 1; label('?', x, y, w * .26, '#ffe9d0', NOGLOW); }
}
const cookCell = i => [PX + 90 + (i % 2) * 150, PY + 104 + Math.floor(i / 2) * 134];
function cookLeaf(n) {
  const ink = '#4a2416', sub = '#8a5a42', no = NOGLOW, X = NX + 7; g.save(); leaf(); g.clip(); if (raw.bk_paper) g.drawImage(raw.bk_paper, PX, PY, PW, PH); g.globalCompositeOperation = 'multiply'; g.fillStyle = n < 0 ? '#fff6e4' : ['#eef4de', '#fbeccb', '#fbe4d6'][CPG[n].t]; g.fillRect(PX, PY, PW, PH); g.globalCompositeOperation = 'source-over';
  for (let i = 0; i < 6; i++) { g.fillStyle = 'rgba(60,24,10,.62)'; g.beginPath(); g.arc(PX + 11, PY + 52 + i * 97, 3.6, 0, 7); g.fill(); }
  const cooked = DISH.filter(([k]) => made_(k)).length;
  if (n < 0) {
    label('目录', X, PY + 40, 31, ink, no); const R_ = save.rev || {}, vis = Object.values(R_).reduce((a, r) => a + r.n, 0);
    [['菜谱', '做出来 ' + cooked + ' / ' + DISH.length, '#3f7350'], ['家乡菜', '还锁着', '#b07a2c'], ['客人评分', vis ? '一共 ' + vis + ' 条' : '还没有客人写', '#b5493a']].forEach(([t, s_, c], i) => { const y = PY + 88 + i * 158; g.save(); g.shadowColor = 'rgba(80,34,10,.32)'; g.shadowBlur = 7 * SC; g.shadowOffsetY = 3 * SC; box(PX + 34, y, 272, 136, 10); g.fillStyle = '#fffaf0'; g.fill(); g.restore(); g.fillStyle = c; box(PX + 34, y, 9, 136, 4); g.fill(); label(t, PX + 224, y + 50, 25, ink, no); label(s_, PX + 224, y + 84, 16, sub, no); if (i === 0) plateAt(DISH[3][1], DISH[3][0], PX + 104, y + 68, 116); else if (i === 1) homeDish(3, PX + 104, y + 68, 108); else if (raw.p_oma) g.drawImage(raw.p_oma, 40, 0, 400, 400, PX + 52, y + 16, 104, 104); });
  } else if (CPG[n].t === 0) {
    label('菜谱  ' + cooked + ' / ' + DISH.length, X, PY + 28, 24, ink, no); DISH.slice(CPG[n].a, CPG[n].a + 8).forEach(([k, d], i) => { const [x, y] = cookCell(i), c = made_(k); plateAt(d, k, x, y, 132); label(c ? k : '？？？', x, y + 56, 17, c ? ink : sub, no); if (c) bowlRow(x, y + 75, c.n, .72); });
  } else if (CPG[n].t === 1) {
    label('家乡菜', X, PY + 28, 24, ink, no); for (let i = 0; i < 10; i++) { const x = PX + 66 + (i % 3) * 102 + (i === 9 ? 102 : 0), y = PY + 108 + Math.floor(i / 3) * 122; homeDish(i, x, y, 96); label('？？？', x, y + 46, 15, sub, no); } label('等有这些食材的星球开了，就能做', X, PY + PH - 30, 16, sub, no);
  } else {
    const G_ = GUESTS[CPG[n].g], r = (save.rev || {})[G_.s], F = FOLK[G_.s]; label('评分册', X, PY + 28, 24, ink, no); g.save(); g.shadowColor = 'rgba(80,34,10,.4)'; g.shadowBlur = 7 * SC; g.shadowOffsetY = 3 * SC; g.translate(PX + 96, PY + 126); g.rotate(-.05); g.fillStyle = '#fffaf0'; g.fillRect(-56, -66, 112, 134); g.restore(); g.save(); g.translate(PX + 96, PY + 126); g.rotate(-.05); g.beginPath(); g.rect(-49, -59, 98, 106); g.clip(); g.fillStyle = '#e8c890'; g.fillRect(-49, -59, 98, 106); if (raw['p_' + G_.s]) { g.drawImage(raw['p_' + G_.s], -62, -62, 124, 159); eyes_(F, -62, -62, 124 / 640); } g.restore();
    label(G_.n, PX + 230, PY + 82, 26, ink, no); if (r) { hearts(PX + 230, PY + 116, Math.round(r.sum / r.n), 8.5); label('来吃过 ' + r.n + ' 次', PX + 230, PY + 146, 16, sub, no); label('最喜欢', PX + 230, PY + 172, 14, sub, no); let fs = 18; g.font = fs + 'px StarCN'; fs = Math.min(fs, fs * 150 / g.measureText(r.top[0]).width); label(r.top[0], PX + 230, PY + 193, fs, '#b5493a', no); } else label('还没来吃过', PX + 230, PY + 122, 17, sub, no);
    for (let i = 0; i < 4; i++) { const y = PY + 218 + i * 90, e = r && r.list[i]; g.strokeStyle = 'rgba(120,70,30,.25)'; g.lineWidth = 1; g.beginPath(); g.moveTo(PX + 32, y + 84); g.lineTo(PX + PW - 18, y + 84); g.stroke(); if (!e) continue; hearts(PX + PW - 66, y + 15, e[1], 5.2); text(e[0], PX + 34, y + 15, 17, 190, '#b5493a'); text('“' + e[2] + '”', PX + 34, y + 40, 17, 276, ink, 1.3); }
  }
  g.restore();
}
function eyes_(F, x, y, k) { g.fillStyle = '#2b150c'; for (const a of [F.eye[0], F.eye[1]]) { g.beginPath(); g.ellipse(x + a * k, y + F.eye[2] * k, F.r * k * 1.1, F.r * k * 1.4, 0, 0, 7); g.fill(); } g.strokeStyle = F.brow; g.lineWidth = 1.7; g.lineCap = 'round'; for (const [a, d] of [[F.bw[0], 1], [F.bw[1], -1]]) { g.beginPath(); g.moveTo(x + a * k, y + F.bw[2] * k); g.quadraticCurveTo(x + (a + d * 20) * k, y + (F.bw[2] - 9) * k, x + (a + d * 42) * k, y + F.bw[2] * k); g.stroke(); } if (!F.hide) { g.strokeStyle = '#2b150c'; g.lineWidth = 1.3; g.beginPath(); g.moveTo(x + (F.mouth[0] - 16) * k, y + F.mouth[1] * k); g.quadraticCurveTo(x + F.mouth[0] * k, y + (F.mouth[1] + 12) * k, x + (F.mouth[0] + 16) * k, y + F.mouth[1] * k); g.stroke(); } }
function homeDish(i, x, y, w) {              // 家乡菜：一碗一碗的黑影，形状都不一样
  if (raw.d_plate) g.drawImage(raw.d_plate, x - w / 2, y - w / 2, w, w); const R_ = k => dice('home' + i, k), u = w / 100; g.fillStyle = 'rgba(30,16,26,.86)'; const kind = i % 4; if (kind === 1) { g.beginPath(); g.ellipse(x, y, 30 * u, 19 * u, 0, 0, 7); g.fill(); } for (let k = 0; k < (kind === 2 ? 34 : 15); k++) { const a = R_(k) * 6.28, r = Math.sqrt(R_(k + 50)) * 24 * u, X = x + Math.cos(a) * r, Y = y + Math.sin(a) * r * .6 - 4 * u; g.save(); g.translate(X, Y); g.rotate(R_(k + 90) * 3); g.beginPath(); if (kind === 0) g.roundRect(-6 * u, -5 * u, 12 * u, 10 * u, 2 * u); else if (kind === 2) g.roundRect(-9 * u, -1.6 * u, 18 * u, 3.2 * u, 1.5 * u); else g.ellipse(0, 0, 8 * u, 6 * u, 0, 0, 7); g.fill(); g.restore(); } label('?', x, y - 2, w * .27, '#ffe9d0', NOGLOW);
}
function cookCover() {
  if (raw.ck_cover) g.drawImage(raw.ck_cover, PX - 11, PY - 12, PW + 24, PH + 24); const [k, d] = DISH.map(q => [q, made_(q[0])]).sort((a, b) => (b[1]?.n || 0) - (a[1]?.n || 0))[0][0], x = 217, y = 351; g.save(); g.beginPath(); g.arc(x, y, 97, 0, 7); g.clip(); g.fillStyle = '#f4e4c0'; g.fillRect(x - 100, y - 100, 200, 200); const m = raw['m_' + d.图]; if (m) g.drawImage(m, x - 112, y - 108, 224, 224); g.restore(); g.strokeStyle = 'rgba(30,50,34,.55)'; g.lineWidth = 3; g.beginPath(); g.arc(x, y, 97, 0, 7); g.stroke(); label('爷爷的菜谱', x, 200, 40, '#f8e6b8', 'rgba(14,36,22,.9)'); label('谁做的，谁吃完', x, 508, 19, '#d8e2bc', 'rgba(14,36,22,.8)');
}
function cookTabs(only) { CTAB.forEach(([t, c], i) => { const on = B.page >= 0 && CPG[B.page].t === i; if (only !== undefined && on !== only) return; const y = PY + 54 + i * 104, w = on ? 30 : 24, x = PX + PW - 5, h = 92; g.save(); g.shadowColor = 'rgba(50,18,6,.45)'; g.shadowBlur = 6 * SC; g.shadowOffsetX = 2 * SC; g.shadowOffsetY = 3 * SC; g.fillStyle = c; g.beginPath(); g.roundRect(x, y, w, h, [0, 9, 9, 0]); g.fill(); g.restore(); [...t].forEach((q, k) => label(q, x + 5 + (w - 5) / 2, y + h / 2 + (k - (t.length - 1) / 2) * 23, 19, '#fff3dc', NOGLOW)); }); }
function openCook(page) { if (B) return; B = {kind: 'cook', page: -2, from: -2, dir: 1, f: 1, t: 0, card: null, dish: null}; play('thump', .5, {rate: .9}); if (page !== undefined) { B.t = .5; flip(page); } }
const canFill = d => SH && !SH.cook && !SH.meal && d.料.every(n => [...SH.stock, ...SH.plate.map(p => p.f)].some(f => f.n === n));
function drawDish() {                        // 点开一道菜
  const [k, d] = B.dish, c = made_(k), t = (B.dt += lastReal), u = calm.matches ? 1 : ease(t / .22), y0 = 96; g.fillStyle = `rgba(40,18,8,${.62 * u})`; g.fillRect(-10, -10, W + 20, H + 20); g.save(); g.translate(200, 350); g.scale(.86 + .14 * u, .86 + .14 * u); g.translate(-200, -350); g.globalAlpha = u; g.save(); g.shadowColor = 'rgba(30,10,4,.6)'; g.shadowBlur = 18 * SC; g.shadowOffsetY = 8 * SC; box(34, y0, 332, 520, 14); g.fillStyle = '#fbf0d8'; g.fill(); g.restore(); g.save(); box(34, y0, 332, 520, 14); g.clip(); if (raw.bk_paper) g.drawImage(raw.bk_paper, 34, y0, 332, 540); g.restore();
  plateAt(d, k, 200, y0 + 132, 270); g.globalAlpha = u; label(c ? k : '？？？', 200, y0 + 262, 29, '#4a2416', NOGLOW); const hint = d.料.findIndex(n => save.seen.includes(n));
  d.料.forEach((n, i) => { const x = 130 + i * 140, y = y0 + 326, f = foodOf(n), see = c || i === hint; box(x - 40, y - 36, 80, 72, 12); g.fillStyle = 'rgba(255,255,255,.6)'; g.fill(); if (see) icon(f, x, y - 5, 52); else label('?', x, y - 2, 36, '#b98a5a', NOGLOW); label(see ? n : '猜猜看', x, y + 50, 15, '#6a3a20', NOGLOW); }); label('+', 200, y0 + 324, 32, '#a8562c', NOGLOW);
  if (c) { bowlRow(200, y0 + 412, c.n, 1.15); label('做过 ' + c.n + ' 次' + (c.best ? '，最好 ' + c.best + ' 颗心，最多卖 ' + c.pay : ''), 200, y0 + 438, 16, '#8a5a42', NOGLOW); label('最合适：' + d.锅, 200, y0 + 460, 16, '#8a5a42', NOGLOW); if (c.n) stamp(322, y0 + 54, 1, .9, '吃光'); if (SH) pill(canFill(d) ? '放进盘子' : '食材不够', 200, y0 + 494, 150, 18, canFill(d) ? '#4f8a3e' : '#b9a489'); }
  else { label(hint < 0 ? '先去挖到它的食材' : '它的搭档是谁？自己试试看', 200, y0 + 424, 18, '#8a5a42', NOGLOW); }
  g.restore();
}
function tapCook(x, y) {
  if (B.dish) { const [k, d] = B.dish; if (made_(k) && SH && Math.abs(x - 200) < 80 && Math.abs(y - 590) < 24) { if (!canFill(d)) return beep(160, .12, 'sine', .06, 110); const q = SH; q.stock.push(...q.plate.map(p => p.f)); q.plate = []; q.spice = -1; q.pot = d.锅; q.sell = false; for (const n of d.料) q.plate.push({f: take(n), t: 0, x: 200, y: KY}); keep(); B = null; go(1); return play('pop', .8); } B.dish = null; return play('swing', .4, {rate: 1.3}); }
  if (B.f < .6) return; if (x < 100 && y < 62) return flip(B.page === -2 ? -3 : B.page < 0 ? -2 : -1); if (B.page === -2) return flip(-1);
  if (B.page < 0) { const i = Math.floor((y - PY - 80) / 158); if (i >= 0 && i < 3) flip(CTAB[i][2]); return; }
  if (x > PX + PW - 12) { const i = Math.floor((y - PY - 46) / 104); if (i >= 0 && i < 3) flip(CTAB[i][2]); return; }
  const p = CPG[B.page]; if (p.t === 0) { const i = [...Array(8).keys()].find(i => { const [a, b] = cookCell(i); return Math.abs(x - a) < 72 && y > b - 62 && y < b + 74; }); const e = i !== undefined && DISH[p.a + i]; if (e) { B.dish = e; B.dt = 0; play('pop', .7); } } else if (p.t === 1) beep(160, .12, 'sine', .06, 110);
}
function drawShop(real) {""")
R("function drawPage(n) {","function drawPage(n) {\n  if (B && B.kind) return cookLeaf(n);")
R("function cover() { if (raw.bk_cover)","function cover() { if (B && B.kind) return cookCover(); if (raw.bk_cover)")
R("function tabs(only) {","function tabs(only) {\n  if (B.kind) return cookTabs(only);\n ")
R("to >= PG.length) return;","to >= (B.kind ? CPG : PG).length) return;")
R("function closeBook() { B = null;","function closeBook() { if (B.kind) { B = null; play('thump', .5); return; } B = null;")
R("function tapBook(x, y) {","function tapBook(x, y) {\n  if (B.kind) return tapCook(x, y);")
R("const onOld = (x, y) => B &&","const onOld = (x, y) => B && !B.kind &&")
R("const body = () => { if (raw.bk_shell) g.drawImage(raw.bk_shell,","const body = () => { const sh_ = B.kind ? raw.ck_shell : raw.bk_shell; if (sh_) g.drawImage(sh_,")
R("label(closed ? '返回' : B.page < 0 ? '合上' : '星球', 54, 33,","label(closed ? '返回' : B.page < 0 ? '合上' : B.kind ? '目录' : '星球', 54, 33,")
R("  if (B.card) { B.card.t += real; drawReveal(B.card); }\n}","  if (B.card) { B.card.t += real; drawReveal(B.card); }\n  if (B.dish) drawDish();\n}")
R("if (Math.abs(dx) > 55 && !B.card)","if (Math.abs(dx) > 55 && !B.card && !B.dish)")
R("if (e.key === 'Escape') B.card ? B.card = null :","if (e.key === 'Escape') B.dish ? B.dish = null : B.card ? B.card = null :")
