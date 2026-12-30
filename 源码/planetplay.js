// ---- 每颗星球自己的障碍和走法 ----
const KS = (a, b) => PL === 'mash' ? b : PL + '_' + a, own_t = () => calm.matches ? 0 : S.t;
const splitX = y => 200 + 34 * Math.sin(y * .0062) + 16 * Math.sin(y * .0171);                       // 鸳鸯锅中间那条弯弯的隔板
const BAND = 50, windAt = m => { if (m < 12) return 0; const i = Math.floor(m / BAND), u = (m / BAND - i) * BAND, e = Math.min(1, u / 5, (BAND - u) / 5); return (i % 2 ? 1 : -1) * e * (85 + 105 * clamp(m / 600, 0, 1)); };   // 汉堡星球的风带
const slab = (a, b, y, h) => b - a > 6 && S.things.push({hard: 'slab', x: (a + b) / 2, x0: (a + b) / 2, y, w: b - a, h, a, b, move: 0, ph: rnd(0, 6), lane: -1});
const ROWS = {
  sweet(m, y, lane, thing) {                 // 硬饼干板：只留一个缺口；果冻：弹开
    const G_ = S.gen; if (m < 32) return null; G_.gate ??= 36; if (m >= G_.gate) { const n = clamp(lane + Math.round(rnd(-1, 1)), 0, 4), h = 46; slab(-20, 40 + n * 80 - h, y, 34); slab(40 + n * 80 + h, 420, y, 34); G_.gate = m + rnd(17, 30) - 5 * clamp(m / 600, 0, 1); return {lane: n, dy: 250}; }
    if (Math.random() < (m > 400 && m < 600 ? .5 : .16)) { const s = [0, 1, 2, 3, 4].filter(q => q !== lane)[Math.floor(rnd(0, 4))]; S.things.push({jel: true, r: 27, x: 40 + s * 80, x0: 40 + s * 80, y: y + rnd(-14, 14), w: 54, h: 46, move: 0, ph: rnd(0, 6), hue: Math.floor(rnd(0, 4)), lane}); return {dy: 150}; } return null;
  },
  pot(m, y, lane, thing) {                   // 一双大筷子从两边一起夹
    const G_ = S.gen; if (m < 30) return null; G_.gate ??= 34; if (m < G_.gate) return null; const ph = rnd(0, 6); if (lane > 0) S.things.push({hard: 'fork', side: -1, reach: lane * 80 - 8, x: 0, x0: 0, y, w: 0, h: 34, move: 0, ph, lane}); if (lane < 4) S.things.push({hard: 'fork', side: 1, reach: (4 - lane) * 80 - 8, x: W, x0: W, y, w: 0, h: 34, move: 0, ph, lane}); G_.gate = m + rnd(16, 30); return {dy: 240};
  },
  soda(m, y, lane) {                         // 一串串往上浮的气泡
    if (m < 8 || Math.random() > .42) return null; const n = 1 + (Math.random() < .5) + (m > 200 && Math.random() < .5); for (let i = 0; i < n; i++) { const r = rnd(13, 27), x = rnd(30, W - 30); S.things.push({bub: true, r, x, x0: x, y: y + rnd(-60, 60), w: r * 2, h: r * 2, move: 0, ph: rnd(0, 6), up: rnd(46, 92), lane}); } return {dy: 120};
  },
  fruit(m, y, lane, thing) {                        // 果肉走廊：两边是硬皮，中间的路一拐一拐
    const G_ = S.gen; if (m < 44) return null; G_.gate ??= 48; if (m < G_.gate) return null; const n = 5 + Math.floor(rnd(0, 3)), L = []; let q = lane, d = Math.random() < .5 ? -1 : 1, Y = y; for (let i = 0; i < n; i++) { const g_ = m < 200 ? 64 : 56, cx = 40 + q * 80; slab(-20, cx - g_, Y, 30); slab(cx + g_, 420, Y, 30); L.push([Y, cx]); const o_ = [0, 1, 2, 3, 4].filter(s => Math.abs(s - q) > 1); { const known = FOODS.filter(f => save.seen.includes(f.n) && share(f, m) > 0), f = known[Math.floor(rnd(0, known.length))]; if (f && Math.random() < .75 && o_.length) thing({f, w: f.w, h: f.h}, o_[Math.floor(rnd(0, o_.length))], Y + 104); } Y += 208; if (q + d < 0 || q + d > 4 || Math.random() < .25) d = -d; q = clamp(q + d, 0, 4); }
    G_.gate = (Y / M) + rnd(28, 46); return {lane: clamp(Math.round((L[L.length - 1][1] - 40) / 80), 0, 4), lanes: L, dy: Y - y + 60};
  },
  burger(m, y, lane) {                       // 跟着风飘的薯条
    if (m < 14 || Math.random() > .20) return null; const w = Math.sign(windAt(m)) || 1, n = 1 + (m > 150 && Math.random() < .5); for (let i = 0; i < n; i++) S.things.push({hard: 'fry', x: rnd(0, W), x0: 0, y: y + i * 46, w: 46, h: 13, move: 0, ph: rnd(0, 6), vx: w * rnd(46, 84), lane}); return {dy: 150};
  },
};
function drift(t) { const dt = 1 / 120; if (t.bub) { t.y -= t.up * dt; t.x = t.x0 + Math.sin(S.t * 1.7 + t.ph) * 13; } else if (t.hard === 'fry') { t.x += t.vx * dt; if (t.x < -40) t.x = W + 40; if (t.x > W + 40) t.x = -40; } else if (t.hard === 'seed') { t.t += dt; if (t.t > .7) t.x += t.vx * dt; if (t.x < -30 || t.x > W + 30) t.gone = true; } }
function force(dt) {                         // 风、吸管的吸力、被弹开
  let f = S.shove || 0; S.shove = f * Math.exp(-dt * 6); if (PL === 'burger' && S.y > 0) f += windAt(S.y / M);
  if (PL === 'soda') for (const t of S.things) if (t.hard === 'fork' && !t.gone && Math.abs(t.y - S.y) < 74 && t.tip > t.reach * .6) f += t.side * 150 * (1 - Math.abs(t.y - S.y) / 74);
  if (PL === 'fruit' && S.mode === 'down' && S.y > 60 * M && (S.spit = (S.spit ?? 2.4) - dt) <= 0) { S.spit = rnd(2.2, 3.8) - .6 * clamp(S.y / M / 600, 0, 1); const sd = Math.random() < .5 ? -1 : 1, y = S.y + S.speed * 1.25 + 60; S.things.push({hard: 'seed', x: sd < 0 ? 10 : W - 10, x0: 0, y, w: 15, h: 11, move: 0, ph: 0, t: 0, vx: -sd * rnd(170, 230), lane: -1}); }
  return f;
}
const flow_ = () => PL === 'pot' && S.y > 0 ? S.x > splitX(S.y) ? 1.16 : .84 : PL === 'soda' ? .92 : 1;
function bump(t, down) {                     // 气泡和果冻：不会让你掉头，只会把你弄歪
  const sd = Math.sign(S.x - t.x) || (Math.random() < .5 ? -1 : 1); S.shake = Math.max(S.shake, 7); S.shove = sd * (t.jel ? 640 : 300);
  if (t.hard) { t.gone = true; S.shove = Math.sign(t.vx) * 420; S.speed *= .6; play('lid', .5, {rate: 1.5}); bits(t.x, t.y, 9, t.hard === 'fry' ? '#ffd24a' : '#3a1c14', 200); pop(clamp(S.x, 80, 320), S.y - 50, t.hard === 'fry' ? '被薯条撞歪了' : '被籽打歪了'); return; }
  if (t.bub) { t.gone = true; S.speed *= down ? .3 : 1.25; S.kick = down ? 0 : .6; play('pop', .9, {rate: 1.6 - t.r * .025}); bits(t.x, t.y, 12, '#e8fbff', 190); } else { if (S.t - (t.hitT || -9) < .35) { S.shove *= .2; return; } t.hitT = S.t; S.speed *= .72; play('lid', .5, {rate: .6}); play('pop', .5, {rate: .7}); }
}
function stillDraw(t) {                      // 不动的那种：周围一圈红光，和土豆泥星球的铁锅一个意思
  const k = KIT.pot.k, T = own_t(), fl = .86 + .14 * Math.sin(T * 9 + t.ph) * Math.sin(T * 5.3), r = 54, h = g.createRadialGradient(t.x, t.y + 6, 6, t.x, t.y + 6, r); h.addColorStop(0, `rgba(255,60,10,${.75 * fl})`); h.addColorStop(.55, `rgba(255,84,20,${.40 * fl})`); h.addColorStop(1, 'rgba(255,90,20,0)'); g.fillStyle = h; g.fillRect(t.x - r, t.y + 6 - r, r * 2, r * 2); sprite(PL + '_static', t.x + (PL === 'soda' ? Math.sin(T * 1.3 + t.ph) * 4 : 0), t.y, k, Math.sin(T * 1.6 + t.ph) * .05);
  if (t.boil !== undefined && PL === 'pot' && raw.puff) for (let i = 0; i < 5; i++) { const q = (T * .8 + i / 5) % 1, z = 14 + 26 * q; g.globalAlpha = .7 * Math.min(1, q * 6) * (1 - q); g.drawImage(raw.puff, t.x + Math.sin(i * 2.4 + T * 3) * 9 - z / 2, t.y - 12 - q * 46 - z / 2, z, z); } g.globalAlpha = 1;
}
let SLABP = {};
function slabDraw(t) {                       // 硬板：饼干，或者果皮
  const h = t.h, a = t.a, b = t.b, y = t.y - h / 2, r = 9, C_ = PL === 'sweet' ? ['#e2a45a', '#5a2c12', '#ffe2ae', '#a8652a'] : ['#5fae3e', '#1e4a1c', '#d8f0a8', '#357a2a']; g.fillStyle = 'rgba(40,16,8,.30)'; g.beginPath(); g.roundRect(a + 3, y + 6, b - a, h, r); g.fill(); g.fillStyle = C_[0]; g.beginPath(); g.roundRect(a, y, b - a, h, r); g.fill(); g.save(); g.clip();
  g.fillStyle = C_[3]; g.globalAlpha = .55; g.fillRect(a, y + h * .72, b - a, h * .3); g.globalAlpha = .6; g.fillStyle = C_[2]; g.fillRect(a, y + 2, b - a, h * .16); g.globalAlpha = 1;
  if (PL === 'sweet') for (let x = Math.ceil(a / 26) * 26; x < b; x += 26) { g.fillStyle = 'rgba(110,56,20,.55)'; for (const v of [.34, .62]) { g.beginPath(); g.arc(x + (v > .5 ? 13 : 0), y + h * v, 2.6, 0, 7); g.fill(); } if ((x / 26 | 0) % 3 === 0) { g.fillStyle = '#5a2c18'; g.beginPath(); g.arc(x + 8, y + h * .5, 4.6, 0, 7); g.fill(); g.fillStyle = 'rgba(255,220,190,.5)'; g.beginPath(); g.arc(x + 6.8, y + h * .5 - 1.6, 1.4, 0, 7); g.fill(); } }
  else for (let x = Math.ceil(a / 22) * 22; x < b; x += 22) { g.fillStyle = 'rgba(24,70,26,.62)'; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + 9, y + h / 2, x + 1, y + h); g.lineTo(x + 9, y + h); g.quadraticCurveTo(x + 15, y + h / 2, x + 8, y); g.fill(); }
  g.restore(); g.strokeStyle = C_[1]; g.lineWidth = 2.6; g.beginPath(); g.roundRect(a, y, b - a, h, r); g.stroke(); const e = a < 0 ? b - 7 : a + 7, T = own_t(); g.fillStyle = `rgba(255,240,170,${.5 + .3 * Math.sin(T * 5)})`; g.beginPath(); g.arc(e, y + h / 2, 3.4, 0, 7); g.fill();
}
function seedDraw(t) {                       // 先在墙边抖一抖，再射出来
  const T = own_t(), q = t.t < .7 ? Math.sin(T * 60) * 2.5 : 0; if (t.t < .7) { g.globalAlpha = .4 + .5 * Math.abs(Math.sin(T * 16)); g.fillStyle = '#ff4a2a'; g.beginPath(); g.arc(t.x, t.y, 15, 0, 7); g.fill(); g.globalAlpha = 1; } else for (let i = 1; i < 4; i++) { g.globalAlpha = .22 / i; g.fillStyle = '#2a1410'; g.beginPath(); g.ellipse(t.x - Math.sign(t.vx) * i * 9, t.y, 9, 4, 0, 0, 7); g.fill(); g.globalAlpha = 1; }
  g.save(); g.translate(t.x + q, t.y); g.scale(Math.sign(t.vx), 1); g.fillStyle = '#fff2d0'; g.beginPath(); g.ellipse(0, 0, 12.5, 8.6, 0, 0, 7); g.fill(); g.fillStyle = '#241210'; g.beginPath(); g.moveTo(11, 0); g.quadraticCurveTo(2, -8.6, -7, -5.4); g.quadraticCurveTo(-11, 0, -7, 5.4); g.quadraticCurveTo(2, 8.6, 11, 0); g.fill(); g.fillStyle = 'rgba(255,240,220,.6)'; g.beginPath(); g.ellipse(-2, -2.6, 3.6, 1.5, -.3, 0, 7); g.fill(); g.restore();
}
function fryDraw(t) {
  g.save(); g.translate(t.x, t.y + Math.sin(own_t() * 2 + t.ph) * 4); g.rotate(Math.sin(own_t() * 1.4 + t.ph) * .22); g.fillStyle = 'rgba(60,24,4,.28)'; g.beginPath(); g.roundRect(-21, -3, 46, 14, 4); g.fill(); const q = g.createLinearGradient(0, -7, 0, 7); q.addColorStop(0, '#ffe58a'); q.addColorStop(.5, '#ffc638'); q.addColorStop(1, '#d88a16'); g.fillStyle = q; g.beginPath(); g.roundRect(-23, -7, 46, 14, 4); g.fill(); g.strokeStyle = '#6a3408'; g.lineWidth = 2.2; g.stroke(); g.fillStyle = 'rgba(255,255,240,.6)'; g.fillRect(-18, -4.6, 34, 2.4); g.restore();
}
function bubDraw(t) {
  const T = own_t(), w = 1 + Math.sin(T * 4 + t.ph) * .05, r = t.r; g.save(); g.translate(t.x, t.y); g.scale(w, 2 - w); const h = g.createRadialGradient(-r * .3, -r * .35, r * .1, 0, 0, r); h.addColorStop(0, 'rgba(255,255,255,.75)'); h.addColorStop(.45, 'rgba(230,250,255,.22)'); h.addColorStop(.88, 'rgba(210,244,255,.40)'); h.addColorStop(1, 'rgba(255,255,255,.95)'); g.fillStyle = h; g.beginPath(); g.arc(0, 0, r, 0, 7); g.fill(); g.strokeStyle = 'rgba(40,70,96,.55)'; g.lineWidth = 1.6; g.stroke(); g.fillStyle = 'rgba(255,255,255,.95)'; g.beginPath(); g.ellipse(-r * .38, -r * .42, r * .22, r * .13, -.6, 0, 7); g.fill(); g.beginPath(); g.arc(r * .34, r * .42, r * .08, 0, 7); g.fill(); g.restore();
}
function jelDraw(t) {
  const T = own_t(), q = S.t - (t.hitT || -9), b = q < .7 ? Math.sin(q * 30) * .28 * Math.exp(-q * 5) : Math.sin(T * 3 + t.ph) * .03, C_ = [['#ff7a9c', '#b8284e'], ['#7adc7a', '#2a8a3a'], ['#ffc04a', '#b86a10'], ['#8ab4ff', '#3a56b8']][t.hue]; g.save(); g.translate(t.x, t.y + 22); g.scale(1 + b, 1 - b); g.fillStyle = 'rgba(60,20,20,.28)'; g.beginPath(); g.ellipse(3, 2, 29, 6, 0, 0, 7); g.fill(); const h = g.createLinearGradient(0, -46, 0, 0); h.addColorStop(0, C_[0]); h.addColorStop(1, C_[1]); g.globalAlpha = .88; g.fillStyle = h; g.beginPath(); g.moveTo(-28, 0); g.bezierCurveTo(-30, -34, -20, -46, 0, -46); g.bezierCurveTo(20, -46, 30, -34, 28, 0); g.quadraticCurveTo(0, 7, -28, 0); g.fill(); g.globalAlpha = 1; g.strokeStyle = C_[1]; g.lineWidth = 2.2; g.stroke(); g.fillStyle = 'rgba(255,255,255,.75)'; g.beginPath(); g.ellipse(-10, -33, 9, 4.4, -.5, 0, 7); g.fill(); g.fillStyle = 'rgba(255,255,255,.4)'; g.beginPath(); g.ellipse(13, -10, 4, 7, .3, 0, 7); g.fill(); g.restore();
}
let POTP = null;
function sceneOwn(c, real) {                 // 铺在地层上面、坑下面的那一层
  const T = own_t(), y0 = Math.max(0, c - 20), y1 = c + H + 20; if (y1 < 0) return; g.save(); g.beginPath(); g.rect(-20, y0, W + 40, y1 - y0); g.clip();
  if (PL === 'pot') { if (raw.pot_r) { g.save(); g.beginPath(); g.moveTo(W + 20, y0); for (let y = y0; y <= y1; y += 16) g.lineTo(splitX(y), y); g.lineTo(splitX(y1), y1); g.lineTo(W + 20, y1); g.closePath(); g.clip(); const dk = clamp((c / M - 380) / 500, 0, .6); for (let y = Math.floor(y0 / 696) * 696; y < y1; y += 696) g.drawImage(raw.pot_r, -4, y, W + 8, 697); if (dk) { g.fillStyle = `rgba(40,4,0,${dk})`; g.fillRect(-20, y0, W + 40, y1 - y0); } g.restore(); }
    for (const [col, w, d] of [['rgba(50,20,4,.35)', 13, 4], ['#7a4a12', 11, 0], ['#d8a040', 7.5, 0], ['#ffe9a4', 2.2, -2]]) { g.strokeStyle = col; g.lineWidth = w; g.lineJoin = 'round'; g.beginPath(); for (let y = y0 - 16; y <= y1 + 16; y += 16) { const x = splitX(y) + d; y < y0 ? g.moveTo(x, y) : g.lineTo(x, y); } g.stroke(); } }
  if (PL === 'soda' && !calm.matches) for (let i = 0; i < 34; i++) { const sp = 40 + 50 * dice('bub', i), y = y1 - ((T * sp + dice('bub', i + 60) * 900 + y1 * .6) % 780), x = dice('bub', i + 120) * W + Math.sin(T * 1.4 + i) * 6, r = 1.5 + 4 * dice('bub', i + 180) ** 2; if (y < y0) continue; g.strokeStyle = 'rgba(255,255,255,.65)'; g.lineWidth = 1.1; g.beginPath(); g.arc(x, y, r, 0, 7); g.stroke(); }
  if (PL === 'burger') { for (let i = Math.floor(y0 / M / BAND); i * BAND * M < y1; i++) { const y = i * BAND * M; if (i > 0) { g.font = '19px StarCN,system-ui,sans-serif'; g.textAlign = i % 2 ? 'left' : 'right'; g.textBaseline = 'middle'; g.shadowColor = 'rgba(255,250,230,.95)'; g.shadowBlur = 7; g.fillStyle = '#4a1f0c'; g.fillText(i % 2 ? '风往右吹 →' : '← 风往左吹', i % 2 ? 14 : W - 74, y + 66); g.shadowBlur = 0; g.strokeStyle = 'rgba(255,250,232,.55)'; g.lineWidth = 3; g.setLineDash([16, 12]); g.beginPath(); for (let x = -12; x <= W + 12; x += 12) g.lineTo(x, y + Math.sin(x * .03 + i) * 6); g.stroke(); g.setLineDash([]); } }
    if (!calm.matches) for (let i = 0; i < 26; i++) { const y = y0 + ((dice('wind', i) * 760 - y0 * 1 % 760 + 1520) % 760), w = windAt(y / M); if (Math.abs(w) < 20) continue; const l = 34 + 60 * dice('wind', i + 40), x = ((dice('wind', i + 80) * 520 + T * w * 1.5) % 520 + 520) % 520 - 60; g.strokeStyle = `rgba(255,252,238,${.22 + .3 * dice('wind', i + 120)})`; g.lineWidth = 1.6 + 1.6 * dice('wind', i + 7); g.lineCap = 'round'; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + Math.sign(w) * l * .5, y - 5, x + Math.sign(w) * l, y); g.stroke(); } }
  g.restore();
}
