# 出门：走出餐厅，镜头抬到星空，点一颗开了的星球，飞过去，落地就开挖
i=s.index("    const c = g.createLinearGradient(0, 0, 0, H), m = (a, b) => a.map("); j=s.index("    const j = clamp(t / .28, 0, 1), y = t < .28",i)
SKYB=s[i:j]; s=s[:i]+"    const cl = skyline(up, sky, 46, 612);\n"+s[j:]
SKYB=SKYB.replace("mix(560, 46,","mix(560, R0,").replace("mix(1180, 612,","mix(1180, Y0,")
assert 'R0' in SKYB and 'Y0' in SKYB
R("function drawTrip(real) {","""function skyline(up, sky, R0, Y0) {           // 从地面一直到太空：天色、星星、星球、远山、云
  const mix = (a, b, k) => a + (b - a) * k, W2 = W / 2;
"""+SKYB+"""    return cl;
}
let LV = null;                               // 出门。st：out 走出来，pick 选星球，fly 飞过去
const SKY = [{x: 200, y: 318, r: 82, n: '土豆泥星球', open: true}, {x: 72, y: 178, r: 32}, {x: 326, y: 150, r: 40}, {x: 334, y: 452, r: 33}, {x: 66, y: 470, r: 29}], FLY = {go: 1.25, down: 3.5, end: 3.62};
function leave() { keep(); SH = null; LV = {t: 0, st: 'out', no: 9, on: -1, puff: []}; S.mode = 'end'; S.show = null; S.pops = []; S.shake = 0; play('lid', .7, {rate: .8}); }
function planets(q, dy, ex) {                // ex：飞过去的时候别的星球往外散
  const still = calm.matches; q.no += lastReal; SKY.forEach((p, i) => {
    const bob = still ? 0 : Math.sin(S.t * 1.1 + i * 2) * 4, out = 1 + ex * 1.3, x = p.open ? p.x : 200 + (p.x - 200) * out, y = (p.open ? p.y : 318 + (p.y - 318) * out) + dy + bob; if (y > H + 200 || y < -200) return;
    if (p.open) { if (ex) return; const h = g.createRadialGradient(x, y, p.r * .7, x, y, p.r * 2); h.addColorStop(0, `rgba(255,220,130,${.42 + (still ? 0 : .14 * Math.sin(S.t * 2.6))})`); h.addColorStop(1, 'rgba(255,200,110,0)'); g.fillStyle = h; g.fillRect(x - p.r * 2, y - p.r * 2, p.r * 4, p.r * 4); banner(x + p.r * .2, y - p.r * .62, p.r * .52); if (raw.bk_globe) g.drawImage(raw.bk_globe, x - p.r * 1.23, y - p.r * 1.31, p.r * 2.46, p.r * 2.62); label(p.n, x, y + p.r + 30, 26, '#fff3d4', 'rgba(20,8,44,.95)'); label('点它，飞过去', x, y + p.r + 58, 17, '#ffd98a', 'rgba(20,8,44,.95)'); return; }
    const jx = q.on === i && q.no < .5 && !still ? Math.sin(q.no * 50) * 6 * (1 - q.no * 2) : 0, r = p.r, s_ = g.createRadialGradient(x - r * .4, y - r * .5, 2, x, y, r); s_.addColorStop(0, '#6a5490'); s_.addColorStop(.4, '#2c1f4c'); s_.addColorStop(1, '#0d0820'); g.fillStyle = s_; g.beginPath(); g.arc(x + jx, y, r, 0, 7); g.fill(); g.strokeStyle = 'rgba(190,170,240,.30)'; g.lineWidth = 1.4; g.stroke(); label('?', x + jx, y + 1, r * 1.05, '#d8c8f4', NOGLOW); if (q.on === i && q.no < 1.4) label('还没解锁', x, y + r + 18, 16, '#d8c8f4', 'rgba(20,8,44,.95)');
  });
}
function starry(k, dy) { for (let i = 0; i < 90; i++) { g.globalAlpha = k * (.3 + .7 * ((i * 37) % 10) / 10) * (calm.matches ? 1 : .75 + .25 * Math.sin(S.t * 2 + i)); g.fillStyle = '#fff6e0'; const z = 1 + i % 2 + (i % 13 === 0 ? 1.2 : 0); g.fillRect((i * 61.7) % 400, ((i * 97.3) % 760 + dy * (.10 + .06 * (i % 3)) + 1520) % 760, z, z); } g.globalAlpha = 1; }
function drawLeave(real) {
  const q = LV, was = q.t, hit = v => was < v && q.t >= v, mix = (a, b, k) => a + (b - a) * k, still = calm.matches; q.t += real * (still && q.st !== 'pick' ? 4 : 1); const t = q.t; SC = cv.width / W;
  if (q.st !== 'fly') {
    const p = q.st === 'pick' ? 1 : ease((t - 1.25) / 1.5), z = 1 + .62 * (1 - ease(t / 1.0)), c = g.createLinearGradient(0, 0, 0, H); k_ = q.st === 'pick' ? Math.min(1, t * 1.2) : 0, rgb = (a, b) => `rgb(${a.map((v, i) => Math.round(mix(v, b[i], k_))).join()})`; c.addColorStop(0, rgb([27, 23, 64], [18, 14, 48])); c.addColorStop(.6, rgb([27, 23, 64], [36, 26, 82])); c.addColorStop(1, rgb([27, 23, 64], [70, 48, 122])); g.fillStyle = c; g.fillRect(-20, -20, W + 40, H + 40); starry(Math.min(1, p * 2), p * 300);
    if (p > 0) planets(q, -(1 - p) * 620, 0);
    if (p < 1) { g.save(); g.translate(200, mix(345, 545, clamp(1 - (z - 1) / .62, 0, 1))); g.scale(z, z); g.translate(-200, -545); const fy = p * 900; if (raw.tr_sky) { const sy = p * 760; g.globalAlpha = 1; g.drawImage(raw.tr_sky, -30, sy - 30, W + 60, H + 60); } g.translate(0, fy); if (raw.tr_land) g.drawImage(raw.tr_land, -300, 300, 1000, 570); if (raw.tr_home) g.drawImage(raw.tr_home, 23.6, 140, 352.8, 460.6);
      const o = ease((t - .15) / .4) * (1 - ease((t - 1.1) / .35)), [dx, dy, dw] = DOOR, dg = raw.tr_door; if (dg) for (const s_ of [1, -1]) { const w = dw / 2 * (1 - o * .84); g.save(); g.translate(s_ > 0 ? dx : dx + dw, dy); g.transform(s_, o * .10, 0, 1, 0, 0); g.drawImage(dg, 0, 0, w + .6, 101); g.restore(); } if (o > 0) { const l = g.createRadialGradient(200, 560, 10, 200, 580, 150); l.addColorStop(0, `rgba(255,214,120,${.62 * o})`); l.addColorStop(1, 'rgba(255,190,90,0)'); g.fillStyle = l; g.fillRect(20, 440, 360, 280); }
      if (t > .45) { const u = ease((t - .45) / .6), hop = still ? 0 : Math.abs(Math.sin((t - .45) * 13)) * 6 * (u < 1 ? 1 : 0); g.save(); g.globalAlpha = Math.min(1, (t - .45) * 6); g.translate(mix(200, 142, u), mix(554, 588, u) - hop); g.scale(.78 + .37 * u, .78 + .37 * u); sprite('chef', 0, 20, .35); g.restore(); } g.restore(); }
    if (q.st === 'out' && t > 2.8) { q.st = 'pick'; q.t = 0; }
    if (q.st === 'pick') { const a = still ? 1 : Math.min(1, t * 4); g.globalAlpha = a; label('去哪颗星球？', 200, 62, 27, '#fff3d4', 'rgba(20,8,44,.95)'); g.globalAlpha = 1; pill('回餐厅', 50, 28, 82, 16, '#f3dfb4', CH); }
    return;
  }
  // 飞过去：从下面窜上来，绕到星球上空，掉头，穿过云，一头扎进土豆泥
  const A = clamp(t / FLY.go, 0, 1), D = clamp((t - FLY.go) / (FLY.down - FLY.go), 0, 1), up = 3000 * (1 - D * D * (1.5 - .5 * D)), sky = clamp(up / 2100, 0, 1); let cl = 9999;
  if (A < 1) { const c = g.createLinearGradient(0, 0, 0, H); c.addColorStop(0, '#1b1740'); c.addColorStop(1, '#402868'); g.fillStyle = c; g.fillRect(-20, -20, W + 40, H + 40); starry(1, 300 + ease(A) * 500); const r = 82 + 28 * ease(A); banner(200 + r * .2, 318 - r * .62, r * .5); if (raw.bk_globe) g.drawImage(raw.bk_globe, 200 - r * 1.23, 318 - r * 1.31, r * 2.46, r * 2.62); planets(q, 0, ease(A) * 1.4); }
  else cl = skyline(up, sky, 110, 318);
  const e = ease(A), x = A < 1 ? mix(70, 200, e) + Math.sin(e * Math.PI) * 120 : 200 + Math.sin(D * 7) * 10 * (1 - D), y = A < 1 ? mix(820, 96, e) : D < .82 ? mix(96, 250, ease(D / .82)) : mix(250, GROUND + 46, ((D - .82) / .18) ** 2), turn = A < 1 ? Math.max(0, (A - .72) / .28) : 1, a = ease(turn) * Math.PI - (A < 1 ? Math.cos(e * Math.PI) * -.5 * (1 - turn) : 0) + Math.sin(t * 9) * .04;
  hero(x, y, a, A < 1 ? 1.15 - .45 * e : .70 + .42 * ease(D * 1.6), A < 1 ? 1 - turn * .6 : D < .1 ? .4 : .75, t); if (cl > -200 && cl < 1500) clouds(-900 + cl * 1.7, 6, .8 * clamp((1500 - cl) / 500, 0, 1));
  if (hit(.02)) { play('burst', .9, {rate: 1.1}); play('swing', .8, {rate: .7}); S.shake = 8; } if (hit(FLY.go)) play('swing', .9, {rate: .55}); if (hit(FLY.down - .02)) { play('burst', 1, {rate: .8}); }
  if (t > .5 && t < FLY.down - .4) { g.globalAlpha = .75; label('点一下跳过', 200, 676, 16, '#fff6e2', 'rgba(30,10,20,.9)'); g.globalAlpha = 1; }
  if (t >= FLY.down) return land();
}
function land() { LV = null; start(); S.cam = -GROUND; S.shake = 18; bits(200, 4, 34, '#fff0bd', 420); }
cv.addEventListener('pointerdown', e => {
  const q = LV; if (!q) return; const [x, y] = at(e); if (q.st === 'out') { if (q.t > .3) q.t = Math.max(q.t, 2.79); return; } if (q.st === 'fly') { if (q.t > .4) land(); return; } if (q.t < .15) return;
  if (inPill(x, y, 50, 28, 82)) { LV = null; return openShop(); } const i = SKY.findIndex(p => Math.hypot(x - p.x, y - p.y) < p.r + 12 || p.open && Math.abs(x - p.x) < 90 && y > p.y && y < p.y + p.r + 72); if (i < 0) return; if (SKY[i].open) { q.st = 'fly'; q.t = 0; return; } q.on = i; q.no = 0; beep(160, .12, 'sine', .06, 110);
});
function drawTrip(real) {""")
R("function hero(x, y, a, k = 1, flame = 0) {","function hero(x, y, a, k = 1, flame = 0, t_ = TR ? TR.t : 0) {"); R("Math.sin(TR.t * 60)","Math.sin(t_ * 60)")
R("window.dig = {judge,","window.dig = {leave, openCook, points, bank, unpack, DISH, CPG, get lv() { return LV; }, judge,")
R("TR = null; SH = null; $('home').hidden = true; reset();","TR = null; SH = null; LV = null; $('home').hidden = true; reset();")
