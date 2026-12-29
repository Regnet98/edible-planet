# 图鉴：翻开封面 → 星球 → 食材，按品级分四页。没解锁的是黑影，传说是炫彩问号
R("function draw(real) {","""let B = null;                                // 图鉴。page：-1 星球，0 到 3 是四个品级
const PX = 26, PY = 94, PW = 348, PH = 590, minis = new Map();
const PAPER = [['#fff3dc', '#f3dfb8'], ['#ffe4c4', '#f8c79a'], ['#e2f1d6', '#bcdcb4'], ['#3a1450', '#160a34']], TABC = ['#c29a68', '#e2553a', '#1f7a48', '#8a3ac0'];
const pageOf = lv => FULL.flatMap(f => (lv === 0 ? [''] : lv === 1 ? ['c', 'l'] : lv === 2 ? ['x'] : ['b']).filter(b => !b || SKINS[f.s + '_' + b]).map(b => ({f, b, n: b ? SKINS[f.s + '_' + b] : f.n})));
function mini(e) {                           // 格子里的小图，只画一次。没解锁的只有形状
  const open = save.seen.includes(e.n), key = e.f.s + e.b + open; if (minis.has(key)) return minis.get(key);
  const c = document.createElement('canvas'), q = c.getContext('2d'), Z = 200; c.width = c.height = Z; minis.set(key, c);
  const bk = e.f.s + '_' + e.b, own = open || e.b === 'b' || e.b === 'l', bx = own && e.b ? BODY[bk].box : SPR[e.f.s + '-idle'].slice(2, 6), k = Math.min(184 / bx[2], 176 / bx[3]), x = (Z - bx[2] * k) / 2, y = (Z - bx[3] * k) / 2;
  const lemon = e.f.s === 'schnitzel', art = !open && e.b !== 'b' ? (e.b === 'l' ? bk : e.f.s) + '?' : lemon ? (e.b ? bk : e.f.s) + '-idle' : e.b ? BODY[bk].a : e.f.s;
  if (raw[art]) q.drawImage(raw[art], x, y, bx[2] * k, bx[3] * k);
  if (open) open_('data:image/svg+xml;charset=utf-8,' + encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" width="${bx[2] * k}" height="${bx[3] * k}" viewBox="${bx.join(' ')}">${FACE[e.f.s + '-idle']}</svg>`)).then(m => m && q.drawImage(m, x, y));
  return c;
}
function prism(c, x, y, z, ph) {             // 和地里一样会流动的彩虹
  const w = RB.width = RB.height = 200, t = calm.matches ? 0 : S.t * 150 + ph * 40; rq.drawImage(c, 0, 0); rq.globalCompositeOperation = 'source-in'; const q = rq.createLinearGradient(0, 0, w, w * .7); for (let n = 0; n <= 6; n++) q.addColorStop(n / 6, `hsl(${(n * 60 - t + 72000) % 360} 100% ${n % 2 ? 66 : 58}%)`); rq.fillStyle = q; rq.fillRect(0, 0, w, w);
  rq.globalCompositeOperation = 'soft-light'; rq.drawImage(c, 0, 0); rq.globalCompositeOperation = 'source-over'; g.drawImage(RB, x - z / 2, y - z / 2, z, z);
}
let globe = null;
function planet() {                          // 德国星球：切开一块，看得见一层一层
  if (globe) return globe; const c = globe = document.createElement('canvas'), q = c.getContext('2d'), R = 230, L = [[1, raw.mash || img.mash.c], [.80, raw.mash1], [.63, raw.mash2], [.46, raw.mash3], [.28, raw.mash_b]]; c.width = c.height = 480; q.translate(240, 240);
  const ball = (r, m, a0 = 0, a1 = 7) => { q.save(); q.beginPath(); if (a1 < 7) q.moveTo(0, 0); q.arc(0, 0, r, a0, a1); q.closePath(); q.clip(); if (m) q.drawImage(m, -R, -R, R * 2, R * 3.5); q.restore(); };
  ball(R, L[0][1]); const sh = q.createRadialGradient(-80, -100, 30, 0, 0, R); sh.addColorStop(0, 'rgba(255,255,255,.45)'); sh.addColorStop(.5, 'rgba(255,255,255,0)'); sh.addColorStop(1, 'rgba(110,50,16,.62)'); q.fillStyle = sh; q.beginPath(); q.arc(0, 0, R, 0, 7); q.fill();
  const a0 = -.35, a1 = 1.15; for (const [k, m] of L) { ball(R * k * .97, m, a0, a1); q.strokeStyle = k > .9 ? '#fffaf0' : '#8a5426'; q.lineWidth = k > .9 ? 9 : 6; q.beginPath(); q.arc(0, 0, R * k * .97, a0, a1); q.stroke(); }
  const cg = q.createRadialGradient(0, 0, 0, 0, 0, 90); cg.addColorStop(0, 'rgba(255,190,80,.95)'); cg.addColorStop(1, 'rgba(255,90,20,0)'); q.save(); q.beginPath(); q.moveTo(0, 0); q.arc(0, 0, R, a0, a1); q.closePath(); q.clip(); q.fillStyle = cg; q.fillRect(-R, -R, R * 2, R * 2); q.restore();
  q.strokeStyle = '#fffaf0'; q.lineWidth = 8; q.lineJoin = 'round'; q.beginPath(); q.moveTo(Math.cos(a0) * R, Math.sin(a0) * R); q.lineTo(0, 0); q.lineTo(Math.cos(a1) * R, Math.sin(a1) * R); q.stroke(); return c;
}
const LOCKED = [[104, 532, 38], [200, 556, 44], [296, 532, 38]];
function drawPage(n) {
  const dark = n === 3, ink = dark ? '#fff0c8' : '#4a1424', no = 'rgba(0,0,0,0)', col = PAPER[Math.max(0, n)];
  g.fillStyle = grad(PY, PY + PH, col); g.beginPath(); g.roundRect(PX, PY, PW, PH, [4, 18, 18, 4]); g.fill(); g.save(); g.clip();
  const sp = g.createLinearGradient(PX, 0, PX + 34, 0); sp.addColorStop(0, 'rgba(70,24,10,.38)'); sp.addColorStop(1, 'rgba(70,24,10,0)'); g.fillStyle = sp; g.fillRect(PX, PY, 34, PH);
  if (dark) { g.globalAlpha = .14; g.fillStyle = hues(PX, PY, PX + PW, PY + PH, calm.matches ? 0 : S.t * 40); g.fillRect(PX, PY, PW, PH); g.globalAlpha = 1; }
  if (n < 0) {
    label('星球', NX, PY + 38, 32, ink, no); const bob = calm.matches ? 0 : Math.sin(S.t * 1.6) * 5, y = 264 + bob;
    const h = g.createRadialGradient(NX, y, 60, NX, y, 170); h.addColorStop(0, 'rgba(255,190,110,.75)'); h.addColorStop(1, 'rgba(255,200,130,0)'); g.fillStyle = h; g.fillRect(PX, 90, PW, 330); g.drawImage(planet(), NX - 104, y - 104, 208, 208);
    label('德国星球', NX, 398, 30, ink, no); const have = ALL.filter(q => save.seen.includes(q)).length; box(NX - 90, 421, 180, 14, 7); g.fillStyle = '#e2c492'; g.fill(); box(NX - 90, 421, Math.max(14, 180 * have / ALL.length), 14, 7); g.fillStyle = '#e2553a'; g.fill(); label('食材 ' + have + ' / ' + ALL.length + '，点开看看', NX, 453, 18, '#8a4a3a', no);
    LOCKED.forEach(([x, y2, r], i) => { const q = g.createRadialGradient(x - r * .4, y2 - r * .5, 2, x, y2, r); q.addColorStop(0, '#6a4a7a'); q.addColorStop(.35, '#2a1636'); q.addColorStop(1, '#0a0410'); g.fillStyle = q; g.beginPath(); g.arc(x, y2, r, 0, 7); g.fill(); label('?', x, y2 + 1, r * 1.05, '#ffe9d0', no); });
    label('还没发现的星球', NX, 634, 18, '#8a4a3a', no);
  } else {
    const list = pageOf(n), got = list.filter(e => save.seen.includes(e.n)).length; label(TIER[n].n + '  ' + got + ' / ' + list.length, NX, PY + 32, 25, ink, no);
    list.forEach((e, i) => {
      const [x, y] = cell(i), on = save.seen.includes(e.n), c = mini(e), z = 94; box(x - 50, y - 48, 100, 96, 16); g.fillStyle = dark ? 'rgba(255,240,200,.13)' : on ? 'rgba(255,255,255,.62)' : 'rgba(90,40,20,.13)'; g.fill();
      if (on) { g.drawImage(c, x - z / 2, y - z / 2, z, z); if (n === 3) twinkle(x, y, 40, 3); }
      else if (n === 3) { prism(c, x, y, z * .92, i); g.shadowColor = 'rgba(40,0,50,.85)'; g.shadowBlur = 7; label('?', x, y, 38, '#fff', 'rgba(40,0,50,.9)'); }
      else { g.drawImage(c, x - z * .46, y - z * .46, z * .92, z * .92); label('?', x, y + 2, 36, '#fff3e0', 'rgba(8,2,14,1)'); }
      const nm = on ? e.n : '？？？'; let fs = 17; g.font = fs + 'px StarCN,system-ui,sans-serif'; fs = Math.min(fs, fs * 106 / g.measureText(nm).width); label(nm, x, y + 61, fs, on ? ink : dark ? '#a890c0' : '#a07a62', no);
    });
  }
  g.restore();
}
const cell = i => [PX + 64 + (i % 3) * 110, PY + 106 + Math.floor(i / 3) * 125];
const snap = document.createElement('canvas');
function drawBook(real) {
  B.t += real; B.f = Math.min(1, B.f + real / .42); const e = calm.matches ? 1 : ease(B.f);
  g.fillStyle = '#5a2a18'; g.fillRect(-30, -30, W + 60, H + 60); const v = g.createRadialGradient(NX, 340, 80, NX, 340, 480); v.addColorStop(0, 'rgba(190,104,52,.9)'); v.addColorStop(1, 'rgba(60,22,12,.4)'); g.fillStyle = v; g.fillRect(-30, -30, W + 60, H + 60);
  g.shadowColor = 'rgba(30,6,4,.65)'; g.shadowBlur = 20; g.shadowOffsetY = 8; g.fillStyle = '#8e1f1c'; g.beginPath(); g.roundRect(PX - 9, PY - 9, PW + 20, PH + 18, [6, 24, 24, 6]); g.fill(); g.shadowColor = 'transparent'; g.shadowBlur = g.shadowOffsetY = 0;
  for (let i = 3; i > 0; i--) { g.fillStyle = i % 2 ? '#d9bf90' : '#f6e6c4'; g.beginPath(); g.roundRect(PX, PY + i, PW + i * 2, PH - i, [4, 18, 18, 4]); g.fill(); }
  // 书签
  if (B.page >= 0) for (let i = 0; i < 4; i++) { const on = i === B.page, x = PX + 14 + i * 82; g.fillStyle = TABC[i]; g.beginPath(); g.roundRect(x, PY - (on ? 36 : 28), 74, 46, 12); g.fill(); label(TIER[i].n, x + 37, PY - (on ? 17 : 13), 18, '#fffaf0', 'rgba(0,0,0,0)'); }
  const turn = (draw, k) => { g.save(); g.translate(PX, 0); g.transform(Math.max(.001, k), -.10 * (1 - k), 0, 1, 0, 0); g.translate(-PX, 0); draw(); g.fillStyle = `rgba(50,14,6,${.45 * (1 - k)})`; g.beginPath(); g.roundRect(PX, PY, PW, PH, [4, 18, 18, 4]); g.fill(); g.restore(); };
  const from = B.from, k = Math.cos(e * Math.PI / 2);
  if (B.f >= 1 || calm.matches) drawPage(B.page);
  else if (B.dir > 0) { drawPage(B.page); turn(from === 'cover' ? cover : () => drawPage(from), k); }
  else { drawPage(from); turn(() => drawPage(B.page), Math.sin(e * Math.PI / 2)); }
  box(12, 13, 78, 42, 21); g.fillStyle = '#fff8ec'; g.fill(); label(B.page < 0 ? '合上' : '星球', 51, 34, 19, '#4a1424', 'rgba(0,0,0,0)');
  if (B.card) { B.card.t += real; drawReveal(B.card); }
}
function cover() {
  g.fillStyle = grad(PY, PY + PH, ['#c8322a', '#8e1626']); g.beginPath(); g.roundRect(PX, PY, PW, PH, [4, 18, 18, 4]); g.fill(); g.strokeStyle = '#ffc86a'; g.lineWidth = 4; box(PX + 18, PY + 18, PW - 36, PH - 36, 14); g.stroke(); coinDraw(NX, 330, 80); label('美食图鉴', NX, 200, 52, '#fff3dc', 'rgba(60,4,10,.6)');
}
function openBook() { if (B) return; B = {page: -1, from: 'cover', dir: 1, f: 0, t: 0, card: null}; $('panel').hidden = true; try { ac = ac || new (window.AudioContext || window.webkitAudioContext)(); ac.resume(); } catch {} rig(); play('swing', .7, {rate: .8}); minis.clear(); }
function flip(to) { if (!B || to === B.page || to > 3) return; if (to < -1) return closeBook(); B.dir = to > B.page ? 1 : -1; B.from = B.page; B.page = to; B.f = 0; play('swing', .6, {rate: 1.1}); }
function closeBook() { B = null; $('panel').hidden = false; $('book').focus({preventScroll: true}); play('thump', .5); }
function tapBook(x, y) {
  if (B.card) { if (B.card.t > OPEN + .25) { B.card = null; play('swing', .4, {rate: 1.3}); } return; }
  if (B.f < .6) return; if (x < 100 && y < 62) return flip(B.page < 0 ? -2 : -1);
  if (B.page < 0) { if (Math.hypot(x - NX, y - 264) < 112 || Math.abs(x - NX) < 110 && y > 365 && y < 455) return flip(0); if (LOCKED.some(([a, b, r]) => Math.hypot(x - a, y - b) < r + 6)) beep(160, .12, 'sine', .06, 110); return; }
  if (y > PY - 40 && y < PY + 10) { const i = Math.floor((x - PX - 10) / 82); if (i >= 0 && i < 4) flip(i); return; }
  const list = pageOf(B.page), i = list.findIndex((_, n) => { const [a, b] = cell(n); return Math.abs(x - a) < 53 && y > b - 50 && y < b + 72; }); if (i < 0) return;
  if (!save.seen.includes(list[i].n)) return beep(160, .12, 'sine', .06, 110); const f = special(list[i].f, list[i].b); B.card = {rev: f, t: OPEN + .001, nr: 1, book: true}; play('pop', .8);
}
let down0 = null;
cv.addEventListener('pointerdown', e => { if (B) down0 = [...at(e), e.pointerId]; });
addEventListener('pointerup', e => {         // 点是选，左右划是翻页
  if (!B || !down0 || down0[2] !== e.pointerId) return; const [x, y] = at(e), dx = x - down0[0]; down0 = null;
  if (Math.abs(dx) > 55 && !B.card) { if (B.page - Math.sign(dx) >= -1) flip(B.page - Math.sign(dx)); } else if (Math.abs(dx) < 18) tapBook(x, y);
});
addEventListener('keydown', e => { if (!B) return; if (e.key === 'Escape') B.card ? B.card = null : flip(B.page < 0 ? -2 : -1); else if (e.key === 'ArrowRight' && !B.card) flip(B.page + 1); else if (e.key === 'ArrowLeft' && !B.card && B.page >= 0) flip(B.page - 1); });
function draw(real) {""")
R("  cv.style.cursor = '';","  if (B) drawBook(real);\n  cv.style.cursor = B ? 'pointer' : '';")
R("label('点一下继续', NX, 656,","label(q.book ? '点一下合上' : '点一下继续', NX, 656,")
R("  g.globalAlpha = clamp(1 - u / .3, 0, 1); g.fillStyle = '#fffdf2'; g.fillRect(-30, -30, W + 60, H + 60); g.globalAlpha = 1;   // 亮相","  g.globalAlpha = q.book ? 0 : clamp(1 - u / .3, 0, 1); g.fillStyle = '#fffdf2'; g.fillRect(-30, -30, W + 60, H + 60); g.globalAlpha = 1;   // 亮相")
R('    <button id="go">开始</button>\n','    <button id="go">开始</button>\n    <button id="book">图鉴</button>\n')
R("#go:hover{","#book{min-width:132px;min-height:46px;border:0;border-radius:23px;background:#d8382c;color:#fffaf0;font-size:21px;padding:0 22px;box-shadow:0 4px 8px #5a220840}\n#book:hover{background:#e4493a}\n#book:active{transform:translateY(2px)}\n#panel.sheet #book{position:absolute;right:32px;top:28px;min-width:0;min-height:44px;font-size:18px;padding:0 15px}\n#go:hover{")
R("$('go').addEventListener('click', () => load.then(start));","$('go').addEventListener('click', () => load.then(start));\n$('book').addEventListener('click', () => load.then(openBook));")
R("e.currentTarget.textContent = '图鉴已清空';","minis.clear(); e.currentTarget.textContent = '图鉴已清空';")
R("window.dig = {ZONES,","window.dig = {get book() { return B; }, cell, pageOf, ZONES,")
