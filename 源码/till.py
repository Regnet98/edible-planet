# 收银机、木牌按钮、出门先看到餐厅、收工页的大网兜
for k in('k_reg','k_till','k_go_kit','k_go_hall','k_go_out'): ART[k]=uri(Image.open(k+'.png').convert('RGBA'),84)
for k in('k_mach','k_slip','k_boxb','k_boxf'): ART.pop(k,None)
# ---- 木牌按钮 ----
R("function drawShop(real) {","""const GO = {kit: ['k_go_kit', 292, 54, 104, .60], hall: ['k_go_hall', 3, 3, 104, .40], out: ['k_go_out', 3, 3, 104, .40]};
function sign(k, s_, n = 0) {                // 挂着的木牌。有单子的时候会晃，右上角有数字
  const [art, x, y, w, tx] = GO[k], m = raw[art], h = w * 150 / 320, sw = n && !calm.matches ? Math.sin(S.t * 5) * .035 : 0; g.save(); g.translate(x + w / 2, y); g.rotate(sw); if (n) { g.shadowColor = 'rgba(255,190,60,.95)'; g.shadowBlur = 12 * SC; } if (m) g.drawImage(m, -w / 2, 0, w, h); g.shadowBlur = 0; label(s_, (tx - .5) * w, h * .55, s_.length > 2 ? 15 : 18, '#4a2412', 'rgba(255,236,196,.8)'); if (n) { g.fillStyle = '#c8442e'; g.beginPath(); g.arc(w / 2 - 14, 9, 9.5, 0, 7); g.fill(); g.strokeStyle = '#fff6e2'; g.lineWidth = 1.6; g.stroke(); label(n, w / 2 - 14, 9.5, 14, '#fff', NOGLOW); } g.restore();
}
const onSign = (k, x, y) => { const [, a, b, w] = GO[k]; return x > a - 4 && x < a + w + 4 && y > b - 2 && y < b + w * .47 + 5; };
function drawShop(real) {""")
R("pill(q.room ? '前台' : '出门', 42, 28, 66, 16, '#f3dfb4', CH);","sign(q.room ? 'hall' : 'out', q.room ? '前台' : '出门');")
R("{ pill('后厨', 362, 78, 60, 16, q.wait.length ? '#c8442e' : '#f3dfb4', q.wait.length ? '#fff6e2' : CH); }","sign('kit', '后厨', q.wait.length);")
R("if (inPill(x, y, 42, 28, 70)) { if (q.room)","if (onSign('hall', x, y)) { if (q.room)")
R("if (inPill(x, y, 362, 78, 60)) return go(1);","if (onSign('kit', x, y)) return go(1);")
# ---- 收银机 ----
i=s.index("function slip(e = 1) {"); j=s.index("\n",i); s=s[:i]+r"""const REG = [74, 433], SX = 104, SY = 463, SW_ = 264, SH_ = 132, MID = 236, LCD = '#f4ecc6', LCG = '#9fe0b0', KEYY = 625;
function keycap(s_, x, w, c, ink = '#fff6e2', dim) {   // 收银机上的大按键，按下去会凹
  const q = SH, dn = drag && !drag.moved && Math.abs(drag.x0 - x) < w / 2 && Math.abs(drag.y0 - KEYY) < 19 ? 3 : 0; g.fillStyle = '#12201c'; box(x - w / 2 - 1, KEYY - 14, w + 2, 32, 8); g.fill(); g.fillStyle = dim ? '#6d7f74' : c; box(x - w / 2, KEYY - 16 + dn, w, 29, 7); g.fill(); g.strokeStyle = '#1c120c'; g.lineWidth = 1.6; g.stroke(); g.fillStyle = 'rgba(255,255,255,.22)'; box(x - w / 2 + 4, KEYY - 13 + dn, w - 8, 7, 4); g.fill(); label(s_, x, KEYY - .5 + dn, 17, dim ? 'rgba(255,246,226,.55)' : ink, NOGLOW);
}
const onKey = (x, y, X, w) => Math.abs(x - X) < w / 2 + 5 && Math.abs(y - KEYY) < 24;
function portrait(c, x, y, w, h) { const s_ = GUESTS[c.who].s, m = raw['p_' + s_], k = w / 380; if (!m) return; g.save(); box(x, y, w, h, 6); g.clip(); g.fillStyle = '#d8b67e'; g.fillRect(x, y, w, h); g.translate(x + w / 2, y + 4); g.scale(k, k); g.translate(-325, h * .42 / k - FOLK[s_].eye[2]); g.drawImage(m, 0, 0, 640, 820); face(c, FOLK[s_]); g.restore(); box(x, y, w, h, 6); g.strokeStyle = 'rgba(159,224,176,.7)'; g.lineWidth = 1.6; g.stroke(); }
"""+s[j+1:]
i=s.index("  // 点餐机和单子\n"); j=s.index("  if (q.over > .6) {                         // 打烊",i)
s=s[:i]+r"""  // 收银机：大屏幕、按键、钱箱
  if (q.fly) { const t = q.fly.t, up_ = still ? 1 : ease(t / .5), v = ease((t - .6) / .65); g.save(); if (t < .6) { g.beginPath(); g.rect(260, 300, 130, 147); g.clip(); } g.translate(322 + (346 - 322) * v, 448 - 66 * up_ * (1 - v) + (78 - 448) * v); g.rotate(v * .5); g.scale(1 - .6 * v, 1 - .6 * v); g.globalAlpha = 1 - v * v * .8; g.fillStyle = '#fffaf0'; g.beginPath(); g.moveTo(-30, 70); for (let i = 0; i <= 10; i++) g.lineTo(-30 + i * 6, i % 2 ? 0 : 4); g.lineTo(30, 70); g.fill(); g.strokeStyle = '#2b150c'; g.lineWidth = 1.5; g.stroke(); label(q.fly.n || '', 0, 17, 14, '#a8562c', NOGLOW); g.strokeStyle = 'rgba(70,40,24,.6)'; for (let i = 0; i < 4; i++) { g.beginPath(); g.moveTo(-22, 31 + i * 9); g.lineTo(i % 2 ? 14 : 22, 31 + i * 9); g.stroke(); } g.restore(); }
  if (raw.k_reg) g.drawImage(raw.k_reg, REG[0], REG[1], 324, 270);
  { const u = q.till === undefined ? 0 : still ? (q.till < 1.7 ? 1 : 0) : ease(q.till / .16) * (1 - ease((q.till - 1.5) / .3)); if (u > 0) { g.fillStyle = '#1c0f08'; g.fillRect(90, 651, 292, 20); for (let i = 0; i < 15; i++) coinDraw(104 + i * 19, 659 + (i * 7) % 5, 9); } g.save(); g.translate(MID, 649 + 17 * u); g.scale(1 + .035 * u, 1 + .05 * u); if (raw.k_till) g.drawImage(raw.k_till, -162, 0, 324, 324 * raw.k_till.height / raw.k_till.width); g.restore(); }
  g.save(); box(SX, SY, SW_, SH_, 5); g.clip(); const gl = g.createRadialGradient(MID, SY + 50, 10, MID, SY + 60, 190); gl.addColorStop(0, 'rgba(70,150,116,.34)'); gl.addColorStop(1, 'rgba(6,24,20,.30)'); g.fillStyle = gl; g.fillRect(SX, SY, SW_, SH_);
  const row = (i, o) => { const y = SY + 39 + i * 35, on = q.pick === i; box(SX + 5, y - 16, SW_ - 10, 32, 6); g.fillStyle = on ? '#f0c04a' : 'rgba(210,240,214,.12)'; g.fill(); o.F.forEach((f, k) => icon(f, SX + 24 + k * 27, y, 27)); let fs = 16; const X = SX + 27 + o.F.length * 27, wd = SX + SW_ - 42 - X; g.font = fs + 'px StarCN,system-ui,sans-serif'; fs = Math.min(fs, fs * wd / g.measureText(o.name).width); g.textAlign = 'left'; g.textBaseline = 'middle'; g.font = fs + 'px StarCN,system-ui,sans-serif'; g.fillStyle = on ? '#3a1e10' : o.known ? '#ffd45a' : LCD; g.fillText(o.name, X, y + 1); const m = raw[POTS.find(p => p[0] === o.m)[2]]; if (m) { const h = Math.min(26, 32 * m.height / m.width), w = h * m.width / m.height; g.drawImage(m, SX + SW_ - 26 - w / 2, y - h / 2, w, h); } };
  const one = (s_, c_) => keycap(s_, MID, 200, c_ || '#4f8a3e');
  let keys = () => { keycap('', 170, 122, '#7f9086', '', true); keycap('', 304, 122, '#7f9086', '', true); };
  if (e) { if (e.i < 0) { portrait(e.c, SX + 8, SY + 9, 92, SH_ - 18); label('慢慢吃', SX + 182, SY + 66, 24, LCD, NOGLOW); } else { label(nm(e.c), MID, SY + 18, 17, LCG, NOGLOW); for (let i = 0; i < 5; i++) heart(MID + (i - 2) * 30, SY + 44, 11, i < Math.round(e.r.s / 20) ? '#f0584a' : 'rgba(210,240,214,.22)'); label(dishName(e.r).slice(0, 14), MID, SY + 75, 17, LCD, NOGLOW); if (e.pages[e.i]?.[2]) label('他的故事 ' + e.r.tale + ' / 5', MID, SY + 106, 16, '#ffd45a', NOGLOW); else e.r.tags.forEach((t, i) => label(t, MID + (i - (e.r.tags.length - 1) / 2) * 84, SY + 106, 15, '#ffd45a', NOGLOW)); keys = () => one('继续', '#b8782c'); } }
  else if (c && c.st === 'ask') { portrait(c, SX + 8, SY + 9, 92, SH_ - 18); const X = SX + 182; label(nm(c), X, SY + 24, 22, '#ffd45a', NOGLOW); label('今天：' + MOODN[c.base], X, SY + 56, 16, LCD, NOGLOW); const L = (save.fav || {})[GUESTS[c.who].s] ? wrap(c.P.喜欢, 16, 140) : ['还不知道']; label('爱吃', X, SY + 82, 14, LCG, NOGLOW); label(L[0], X, SY + 104, 16, LCD, NOGLOW); keys = () => one(c.said ? '看菜单' : '嗯，你说', c.said ? '#4f8a3e' : '#b8782c'); }
  else if (c && c.st === 'menu') { c.menuT += lastReal; if (q.opts.length) { label('现在能做的', MID, SY + 13, 14, LCG, NOGLOW); q.opts.forEach((o, i) => { if (still || c.menuT > i * .12) row(i, o); }); keys = () => { keycap('下单', 170, 122, '#4f8a3e', '#fff6e2', q.pick < 0); keycap('我来想想', 304, 122, '#e8cf96', '#4a2416'); }; } else { label('食材用完了', MID, SY + 52, 22, LCD, NOGLOW); label('出门去挖一点吧', MID, SY + 84, 16, LCG, NOGLOW); keys = () => one('对不起', '#b8782c'); } }
  else if (q.over) label('欢迎光临', MID, SY + 66, 24, LCG, NOGLOW);
  else { label(q.wait.length ? q.wait.length + ' 位客人在等' : '欢迎光临', MID, SY + 52, 23, LCD, NOGLOW); label('第 ' + save.day.n + ' 天，还有 ' + (q.queue.length + (c ? 1 : 0)) + ' 位没来', MID, SY + 88, 15, LCG, NOGLOW); if (q.wait.length) keys = () => one('去后厨'); }
  if (!still) { g.fillStyle = 'rgba(0,16,10,.10)'; for (let y = SY; y < SY + SH_; y += 4) g.fillRect(SX, y, SW_, 1.4); } g.fillStyle = 'rgba(255,255,255,.055)'; g.beginPath(); g.moveTo(SX + 150, SY); g.lineTo(SX + 214, SY); g.lineTo(SX + 134, SY + SH_); g.lineTo(SX + 70, SY + SH_); g.fill(); g.restore(); keys();
  for (const [k, n, y] of [['k_book1', '菜谱', 508], ['k_book2', '评分', 592]]) { if (raw[k]) g.drawImage(raw[k], 9, y, 58, 47.6); label(n, 38, y + 57, 15, '#fff3d4', 'rgba(50,20,6,.9)'); }
"""+s[j:]
R("(q.fly.t += dt) > .9","(q.fly.t += dt) > 1.3"); R("q.fly = {t: 0};","q.fly = {t: 0, n: nm(c)};")
R("q.coins += r.pay; q.served++;","q.coins += r.pay; q.served++; q.till = 0;"); R("q.tro = Math.min(1,","if (q.till !== undefined && (q.till += dt) > 1.9) q.till = undefined; q.tro = Math.min(1,")
R("x: 200 + rnd(-20, 20), y: 400, vx: rnd(-70, 70), vy: rnd(-260, -120)","x: MID + rnd(-70, 70), y: 650, vx: rnd(-80, 80), vy: rnd(-330, -170)"); R("q.fx.push({s: '+' + r.pay, x: 200, y: 300, t: 0}); q.ev = null;","q.fx.push({s: '+' + r.pay, x: 318, y: 420, t: 0}); q.ev = null;")
R("if (y > 586 && y < 660 && x < 128) return openCook(x < 69 ? 0 : 3);","if (x < 72 && y > 500 && y < 664) return openCook(y < 582 ? 0 : 3);")
R("if (q.wait.length && inPill(x, y, 265, 646, 130)) go(1);","if (q.wait.length && onKey(x, y, MID, 200)) go(1);")
R("    if (c.st === 'ask') { if (!c.said)","    if (c.st === 'ask') { if (y < 440) { if (c.said) return; } if (!c.said)")
R("if (inPill(x, y, 265, 650, 120)) { save.day.left","if (onKey(x, y, MID, 200)) { save.day.left")
R("if (x > 138 && y > 514 && y < 638) { const i = Math.floor((y - 517) / 39);","if (x > SX && x < SX + SW_ && y > SY + 21 && y < SY + SH_ + 2) { const i = Math.floor((y - SY - 21.5) / 35);")
R("if (inPill(x, y, 200, 663, 100)) return q.pick","if (onKey(x, y, 170, 122)) return q.pick"); R("if (inPill(x, y, 326, 663, 112)) return send({});","if (onKey(x, y, 304, 122)) return send({});")
R("Math.abs(dx) > 90) { if (dx < 0 && !q.room","Math.abs(dx) > 90 && (!q.room || d.y0 < 124)) { if (dx < 0 && !q.room")
R("tell('单子已经送到后厨了，点右上角过去')","tell('小票已经送到后厨了，点右上角过去')")
# ---- 出门：先看到整个餐厅，往上滑才是星空 ----
R("  if (q.st !== 'fly') {\n    const p = q.st === 'pick' ? 1 : ease((t - 1.25) / 1.5), z = 1 + .62 * (1 - ease(t / 1.0)),","""  if (q.st !== 'fly') {
    if (q.st === 'yard') { if (!q.d) { q.p += (q.go - q.p) * Math.min(1, real * (still ? 60 : 5.5)); if (q.go && q.p > .992) { q.st = 'pick'; q.t = 0; } if (!q.go && q.p < .002) q.p = 0; } } const yard = q.st === 'yard', T = yard ? 9 : t;
    const p = q.st === 'pick' ? 1 : yard ? q.p : 0, z = .86 + .76 * (1 - ease(T / 1.0)),""")
R("clamp(1 - (z - 1) / .62, 0, 1)","clamp(1 - (z - .86) / .76, 0, 1)")
R("mix(345, 545,","mix(345, 566,")
a=s.index('function drawLeave('); k_='g.drawImage(raw.tr_sky, -30, sy - 30, W + 60, H + 60);'; j=s.index(k_,a); s=s[:j]+'g.drawImage(raw.tr_sky, -90, sy - 150, W + 180, H + 250);'+s[j+len(k_):]
a=s.index("      const o = ease((t - .15) / .4)",s.index("function drawLeave(")); b=s.index("    if (q.st === 'out' && t > 2.8)",a); blk=s[a:b].replace("(t - ","(T - ").replace("if (t > .45)","if (T > .45)"); s=s[:a]+blk+s[b:]
R("    if (q.st === 'out' && t > 2.8) { q.st = 'pick'; q.t = 0; }","""    if (q.st === 'out' && t > 1.5) { q.st = 'yard'; q.t = 0; q.p = 0; q.go = 0; }
    if (yard) { const a = Math.min(1, t * 3) * clamp(1 - p * 4, 0, 1), b = still ? 0 : (S.t * .9) % 1; if (a > 0) { g.globalAlpha = a; for (let i = 0; i < 3; i++) { const y = 84 - i * 13 - b * 6; g.globalAlpha = a * (still ? .9 : .35 + .65 * Math.max(0, Math.sin((S.t * 1.6 - i * .28) * Math.PI))); g.strokeStyle = 'rgba(60,28,40,.55)'; g.lineWidth = 9; g.lineCap = g.lineJoin = 'round'; g.beginPath(); g.moveTo(184, y); g.lineTo(200, y - 11); g.lineTo(216, y); g.stroke(); g.strokeStyle = '#fff6da'; g.lineWidth = 5; g.stroke(); } g.globalAlpha = a; label('往上滑，去星球', 200, 112, 25, '#fff6da', 'rgba(50,24,50,.95)'); label('点一下餐厅，回去开店', 200, 672, 17, '#fff6da', 'rgba(40,24,10,.95)'); g.globalAlpha = 1; } }""")
R("pill('回餐厅', 50, 28, 82, 16, '#f3dfb4', CH); }","sign('hall', '回餐厅'); label('往下滑，回到餐厅', 200, 676, 15, '#c8b8ec', 'rgba(20,8,44,.95)'); }")
i=s.index("cv.addEventListener('pointerdown', e => {\n  const q = LV; if (!q) return;"); j=s.index("});\n",i)+4
s=s[:i]+"""cv.addEventListener('pointerdown', e => {
  const q = LV; if (!q) return; const [x, y] = at(e); if (q.st === 'out') { if (q.t > .3) q.t = Math.max(q.t, 1.49); return; } if (q.st === 'fly') { if (q.t > .4) land(); return; } if (q.t < .15) return; try { cv.setPointerCapture(e.pointerId); } catch {} q.d = {x, y, p: q.p, m: 0};
});
cv.addEventListener('pointermove', e => { const q = LV, d = q && q.d; if (!d) return; const [, y] = at(e); d.m = y - d.y; if (q.st === 'yard') q.p = clamp(d.p - d.m / 420, 0, 1); });
const lvUp = e => {
  const q = LV, d = q && q.d; if (!d) return; q.d = null; const {x, y, m} = d; if (Math.abs(m) > 10) { if (q.st === 'yard') { q.go = m < -36 ? 1 : m > 36 ? 0 : q.go; if (q.go) play('swing', .7, {rate: .7}); } else if (m > 50) { q.st = 'yard'; q.t = 1; q.p = .99; q.go = 0; play('swing', .7, {rate: .6}); } return; } if (e.type === 'pointercancel') return;
  if (q.st === 'yard') { if (y > 170 && y < 640 && x > 30 && x < 370) { LV = null; return openShop(); } if (y <= 170) { q.go = 1; play('swing', .7, {rate: .7}); } return; }
  if (onSign('hall', x, y)) { LV = null; return openShop(); } const i = SKY.findIndex(p => Math.hypot(x - p.x, y - p.y) < p.r + 12 || p.open && Math.abs(x - p.x) < 90 && y > p.y && y < p.y + p.r + 72); if (i < 0) return; if (SKY[i].open) { q.st = 'fly'; q.t = 0; return; } q.on = i; q.no = 0; beep(160, .12, 'sine', .06, 110);
};
cv.addEventListener('pointerup', lvUp); cv.addEventListener('pointercancel', lvUp);
cv.addEventListener('wheel', e => { const q = LV; if (!q || q.t < .3) return; e.preventDefault(); if (q.st === 'yard') q.go = e.deltaY < 0 ? 1 : 0; else if (q.st === 'pick' && e.deltaY > 0) { q.st = 'yard'; q.t = 1; q.p = .99; q.go = 0; } }, {passive: false});
addEventListener('keydown', e => { const q = LV; if (!q) return; if (e.key === 'ArrowUp' && q.st === 'yard') q.go = 1; else if (e.key === 'ArrowDown' && q.st === 'pick') { q.st = 'yard'; q.t = 1; q.p = .99; q.go = 0; } });
"""+s[j:]
# ---- 收工页：食材一直在大网兜里 ----
i=s.index("  const bx = q.stage === 'done' && q.open ?"); j=s.index("  g.save(); g.translate(0, q.net",i); s=s[:i]+"  const bx = q.stage === 'done' && q.open ? (q.box = calm.matches ? 1 : Math.min(1, (q.box || 0) + lastReal / .55)) : 0, be = ease(bx);\n"+s[j:]
R("g.translate(0, q.net - 98 * be); g.globalAlpha = 1 - be;","g.translate(0, q.net - NETUP * be);")
R("g.globalAlpha = .82 * (1 - be);","g.globalAlpha = .82;"); R("g.globalAlpha = 1 - be; part('u_rimfront'","g.globalAlpha = 1; part('u_rimfront'")
i=s.index("  g.restore(); if (bx && raw.k_boxf)"); j=s.index("\n",i); s=s[:i]+"  g.restore();"+s[j:]
R("let lastReal = 0;","const NETUP = 0; let lastReal = 0;")
