# 挖矿的新样子：真的土豆泥、丝滑的坑（过一会儿合上，留浅印）、地面的远山和前后分层
for a,b in(('mash','e_mash0'),('mash1','e_mash1'),('mash2','e_mash2'),('mash3','e_mash3'),('mash_b','e_mash4')): ART[a]=jpg(b+'.jpg')
for k in('e_far','e_mid','e_near'): ART[k]=uri(Image.open(k+'.png').convert('RGBA'),84)
R("devicePixelRatio || 1), w = Math.round(cv.clientWidth","devicePixelRatio || 1) * 1.0, w = Math.round(cv.clientWidth") if "Math.min(2, devicePixelRatio || 1), w" in s and False else None
s=s.replace("const dpr = Math.min(2, devicePixelRatio || 1)","const dpr = Math.min(2, devicePixelRatio || 1)")
# ---- 坑：每 5 个单位记一个点，最前头每一帧都贴着钻头 ----
R("Math.hypot(S.x - lastP.x, S.y - lastP.y) > 12","Math.hypot(S.x - lastP.x, S.y - lastP.y) > 5")
R("S.path.push({x: S.x, y: S.y, r:","S.path.push({x: S.x, y: S.y, s: (lastP ? lastP.s + Math.hypot(S.x - lastP.x, S.y - lastP.y) : 0), r:")
i=s.index("  // 勺子挖过的隧道，边上流着肉汁"); j=s.index("  if (under) {\n    for (const t of S.things) {",i)
s=s[:i]+"""  pit(c); burrow(c, under);
"""+s[j:]
R("function draw(real) {","""// 挖过的坑。刚挖开时深深一道，三秒后慢慢合上，只剩浅浅的印子
const HOLD = 3, SHUT = 2.4, INK = [['#fff0c6', '#8a4f1c', '#c07a34', '#e0a052', '#f0a02c'], ['#a06a3c', '#1c0a05', '#3a1a0c', '#5c2c14', '#ff7a22']];
function ribbon(P, wide, dx, dy) {           // 沿着路线铺一条宽窄会变的带子，两边是顺的
  const n = P.length, L = [], R_ = []; for (let i = 0; i < n; i++) { const a = P[Math.max(0, i - 1)], b = P[Math.min(n - 1, i + 1)], tx = b.x - a.x, ty = b.y - a.y, l = Math.hypot(tx, ty) || 1, w = wide(P[i], i); L.push([P[i].x - ty / l * w + dx, P[i].y + tx / l * w + dy]); R_.push([P[i].x + ty / l * w + dx, P[i].y - tx / l * w + dy]); }
  const run = (Q, first) => { first ? g.moveTo(...Q[0]) : g.lineTo(...Q[0]); for (let i = 1; i < Q.length - 1; i++) g.quadraticCurveTo(Q[i][0], Q[i][1], (Q[i][0] + Q[i + 1][0]) / 2, (Q[i][1] + Q[i + 1][1]) / 2); g.lineTo(...Q[Q.length - 1]); };
  g.beginPath(); run(L, true); run(R_.reverse(), false); g.closePath(); g.fill();
}
let grit = null;
function burrow(c, live) {
  const all = S.path, seen = []; let run = null; const runs = [];
  for (let i = 0; i < all.length; i++) { const p = all[i]; if (p.y < c - 70 || p.y > c + H + 70) { run = null; continue; } if (!run || Math.hypot(p.x - run[run.length - 1].x, p.y - run[run.length - 1].y) > 60) runs.push(run = []); run.push(p); }
  const last = all[all.length - 1], tip = live && last ? {x: S.x, y: S.y, s: last.s + Math.hypot(S.x - last.x, S.y - last.y), r: 17, t: S.t, wet: last.wet} : null; if (tip && run && run[run.length - 1] === last) run.push(tip);
  const shut = p => { const u = clamp((S.t - p.t - HOLD) / SHUT, 0, 1); return 1 - u * u * (3 - 2 * u); }, burnt = S.y / M > 800 && !(S.myst || []).some(z => S.y / M >= z.a && S.y / M < z.b), K = INK[burnt ? 1 : 0], wob = p => 1 + .05 * Math.sin(p.s * .11) + .035 * Math.sin(p.s * .23 + 1);
  for (const P of runs) {
    if (P.length < 2) continue;
    // 合上以后的浅印：一边暗一边亮
    g.fillStyle = burnt ? 'rgba(20,6,2,.30)' : 'rgba(150,92,38,.20)'; ribbon(P, p => 17 * wob(p), -.8, -1.2); g.fillStyle = burnt ? 'rgba(190,110,60,.16)' : 'rgba(255,250,228,.50)'; ribbon(P, p => 14.5 * wob(p), 1.6, 2.4); g.fillStyle = burnt ? 'rgba(60,24,10,.30)' : 'rgba(244,214,158,.55)'; ribbon(P, p => 11 * wob(p), .8, 1);
    const open = P.filter((p, i) => S.t - p.t < HOLD + SHUT || i && S.t - P[i - 1].t < HOLD + SHUT); if (open.length < 2) continue;
    g.fillStyle = 'rgba(110,60,20,.22)'; ribbon(open, p => 27 * wob(p) * shut(p), 3, 5); g.fillStyle = K[0]; ribbon(open, p => 25.5 * wob(p) * shut(p), 0, 0);   // 翻起来的边
    g.fillStyle = K[1]; ribbon(open, p => 18.5 * wob(p) * shut(p), 0, 0); g.fillStyle = K[2]; ribbon(open, p => 14.6 * wob(p) * shut(p), 2.2, 3); g.fillStyle = K[3]; ribbon(open, p => 9.5 * wob(p) * shut(p), 3.6, 4.6);
    // 钻头留下的螺旋纹
    g.lineCap = 'round'; for (let i = 1; i < open.length - 1; i++) { const p = open[i], q = open[i - 1], k = shut(p); if (Math.floor(p.s / 11) === Math.floor(q.s / 11) || k < .15) continue; const tx = p.x - q.x, ty = p.y - q.y, l = Math.hypot(tx, ty) || 1, nx = -ty / l, ny = tx / l, w = 15.5 * k, ax = tx / l, ay = ty / l; g.strokeStyle = burnt ? 'rgba(0,0,0,.30)' : 'rgba(96,50,14,.30)'; g.lineWidth = 2.2; g.beginPath(); g.moveTo(p.x + nx * w - ax * 5, p.y + ny * w - ay * 5); g.quadraticCurveTo(p.x + ax * 9, p.y + ay * 9, p.x - nx * w + ax * 1, p.y - ny * w + ay * 1); g.stroke(); g.strokeStyle = burnt ? 'rgba(230,130,70,.14)' : 'rgba(255,236,196,.34)'; g.lineWidth = 1.4; g.beginPath(); g.moveTo(p.x + nx * w - ax * 2.6, p.y + ny * w - ay * 2.6); g.quadraticCurveTo(p.x + ax * 11.4, p.y + ay * 11.4, p.x - nx * w + ax * 3.4, p.y - ny * w + ay * 3.4); g.stroke(); }
    // 坑里也是土豆泥：把纹理压暗了铺进去
    if (!grit && raw.mash3) { const m = document.createElement('canvas'); m.width = 400; m.height = 682; m.getContext('2d').drawImage(raw.mash3, 0, 0, 400, 682); grit = g.createPattern(m, 'repeat'); }
    if (grit) { g.save(); g.globalCompositeOperation = 'multiply'; g.globalAlpha = .85; g.fillStyle = grit; ribbon(open, p => 25 * wob(p) * shut(p), 0, 0); g.restore(); }
  }
  if (tip) {                                 // 钻头前面鼓起来的一圈，往两边推
    const dn = S.mode === 'down' ? 1 : -1, a = clamp((S.vx || 0) * .0012, -.5, .5) * dn; g.save(); g.translate(S.x, S.y); g.rotate((dn > 0 ? 0 : Math.PI) + (dn > 0 ? -a : a)); const spin = calm.matches ? .5 : (S.t * 5) % 1;
    const h = g.createRadialGradient(0, 20, 8, 0, 14, 46); h.addColorStop(0, 'rgba(90,44,12,.0)'); h.addColorStop(.42, 'rgba(96,50,16,.34)'); h.addColorStop(1, 'rgba(96,50,16,0)'); g.fillStyle = h; g.fillRect(-50, -34, 100, 100); g.lineCap = 'round';
    for (let i = 0; i < 2; i++) { const u = (spin + i / 2) % 1, r = 21 + u * 13; g.strokeStyle = K[0]; g.globalAlpha = (1 - u) * .95; g.lineWidth = 8 * (1 - u * .6); g.beginPath(); g.arc(0, 8, r, .30, Math.PI - .30); g.stroke(); } g.globalAlpha = 1;
    g.fillStyle = K[1]; g.beginPath(); g.ellipse(0, 4, 18.5, 22, 0, 0, Math.PI); g.fill(); g.restore();
    if (!calm.matches && S.stop <= 0 || S.stop === undefined) for (let i = 0; i < 2; i++) if (Math.random() < .5) { const sd = Math.random() < .5 ? -1 : 1; (S.clod ??= []).push({x: S.x + sd * rnd(12, 20), y: S.y + dn * rnd(4, 18), vx: sd * rnd(50, 170), vy: -dn * rnd(20, 150), r: rnd(2, 5.2), t: 0, a: rnd(0, 6)}); }
  }
}
function clods(real) {                       // 甩出来的小块
  const Q = S.clod; if (!Q) return; const burnt = S.y / M > 800;
  for (const b of Q) { b.t += real; b.x += b.vx * real; b.y += b.vy * real; b.vx *= .94; b.vy *= .95; const u = b.t / .55, r = b.r * (u < .7 ? 1 : (1 - u) / .3); if (r <= 0) continue; g.fillStyle = 'rgba(100,54,20,.28)'; g.beginPath(); g.ellipse(b.x + 1.6, b.y + 2.4, r * 1.1, r * .9, b.a, 0, 7); g.fill(); g.fillStyle = burnt ? '#5a2c16' : '#fbe8bc'; g.beginPath(); g.ellipse(b.x, b.y, r * 1.1, r * .9, b.a, 0, 7); g.fill(); g.fillStyle = burnt ? '#a0562c' : '#fffaf0'; g.beginPath(); g.ellipse(b.x - r * .25, b.y - r * .3, r * .5, r * .35, b.a, 0, 7); g.fill(); }
  S.clod = Q.filter(b => b.t < .55);
}
// 地面。d：镜头离地面平视还差多少，远的走得慢
const STEAM = document.createElement('canvas');
function vista(y, d, a = 1) {                // y：地面在哪条线上
  g.save(); g.globalAlpha *= a; const k = calm.matches ? 0 : S.t;
  for (const [x, yy, r, c1, c2] of [[322, -470, 17, '#e8a898', '#b0604e'], [58, -520, 11, '#c9d89a', '#7f9a50']]) { const Y = y + yy + d * .10, q = g.createRadialGradient(x - r * .4, Y - r * .4, 1, x, Y, r); q.addColorStop(0, c1); q.addColorStop(1, c2); g.globalAlpha = .42 * a; g.fillStyle = q; g.beginPath(); g.arc(x, Y, r, 0, 7); g.fill(); } g.globalAlpha = a;   // 别的星球
  if (!STEAM.width || STEAM.width !== 160) { STEAM.width = STEAM.height = 160; const q = STEAM.getContext('2d'), h = q.createRadialGradient(80, 80, 4, 80, 80, 78); h.addColorStop(0, 'rgba(255,253,246,.85)'); h.addColorStop(1, 'rgba(255,253,246,0)'); q.fillStyle = h; q.fillRect(0, 0, 160, 160); }
  const st = (x, Y, w, h, al) => { g.globalAlpha = al * a; g.drawImage(STEAM, x - w / 2, Y - h / 2, w, h); g.globalAlpha = a; };
  for (let i = 0; i < 4; i++) st(((i * 137 + k * (5 + i)) % 560) - 80, y - 330 + (i * 53) % 120 + d * .16, 230, 60, .55);
  if (raw.e_far) g.drawImage(raw.e_far, -14, y - 268 + d * .34, 428, 304.5);
  for (const [x, yy] of [[84, -248], [306, -290], [204, -206]]) for (let i = 0; i < 3; i++) { const u = (k * .12 + i / 3 + x * .01) % 1; st(x + Math.sin(u * 5 + x) * 8, y + yy - u * 70 + d * .34, 26 + u * 46, 30 + u * 40, .5 * (1 - u) * Math.min(1, u * 5)); }   // 山顶冒热气
  const hz = g.createLinearGradient(0, y - 130 + d * .3, 0, y + 10); hz.addColorStop(0, 'rgba(246,236,208,0)'); hz.addColorStop(1, 'rgba(246,232,196,.85)'); g.fillStyle = hz; g.fillRect(-20, y - 130 + d * .3, W + 40, 160);
  if (raw.e_mid) g.drawImage(raw.e_mid, -10, y - 148 + d * .62, 420, 169.6);
  g.restore();
}
function brow(y) { if (raw.e_near) g.drawImage(raw.e_near, -8, y - 62, 416, 104); }
// 坑壁：和土豆泥同一层，一点不差地一起走。宽窄歪七扭八，永远不重复
const h1 = (i, k) => { const v = Math.sin(i * 127.1 + k * 311.7) * 43758.5453; return v - Math.floor(v); }, vn = (y, per, k, hard_) => { const u = y / per, i = Math.floor(u), f = u - i, e = hard_ ? f : f * f * (3 - 2 * f); return h1(i, k) * (1 - e) + h1(i + 1, k) * e; }, PIT = [new Map(), new Map()];
function pitW(n, sd) {                       // 第 n 格（一格 8 个单位）这边的墙有多厚
  const M_ = PIT[sd]; let r = M_.get(n); if (r) return r; if (M_.size > 6000) M_.clear(); const y = n * 8, z = Math.min(4, Math.floor(y / (200 * M))), k = sd * 40, hd = z === 4; let w = 2 + 24 * vn(y, 233, k) ** 1.4 + 13 * vn(y, 87, k + 1, hd) + 6 * vn(y, 34, k + 2, hd) + 3 * vn(y, 15, k + 3, true);
  for (let c = Math.floor(y / 310) - 1; c <= Math.floor(y / 310) + 1; c++) { const a = h1(c, k + 5), at = (c + .15 + .7 * h1(c, k + 6)) * 310, len = 46 + 110 * h1(c, k + 7), d = (y - at) / len; if (a < .40 && d > -.12 && d < 1) w += (14 + 26 * h1(c, k + 8)) * (d < 0 ? 1 + d / .12 : (1 - d) ** 1.4); else if (a > .74 && d > 0 && d < 1) w *= 1 - .85 * Math.sin(d * Math.PI) ** .5; }   // 有的突出一块，有的塌了一角
  if (z === 1) w += 11 * Math.sqrt(Math.max(0, vn(y, 47, k + 9) - .35)); if (z === 2) w += 7 * vn(y, 150, k + 10); if (hd) w += 13 * Math.abs(vn(y, 29, k + 11, true) - .5);
  w = clamp(w, 1, 58) * clamp(y / 90, 0, 1); r = [w, w * (.34 + .42 * vn(y, 61, k + 12))]; M_.set(n, r); return r;
}
function pit(c) {
  const n0 = Math.max(0, Math.floor((c - 24) / 8)), n1 = Math.ceil((c + H + 24) / 8); if (n1 <= n0) return; const burnt = c / M > 790;
  for (const sd of [0, 1]) {
    const X = v => sd ? W - v : v, path = (j, dx, dy) => { g.beginPath(); g.moveTo(X(-30) + dx, n0 * 8 + dy); let px = X(pitW(n0, sd)[j]) + dx, py = n0 * 8 + dy; g.lineTo(px, py); for (let n = n0 + 1; n <= n1; n++) { const x = X(pitW(n, sd)[j]) + dx, y = n * 8 + dy; if (burnt) g.lineTo(x, y); else g.quadraticCurveTo(px, py, (px + x) / 2, (py + y) / 2); px = x; py = y; } g.lineTo(px, py); g.lineTo(X(-30) + dx, n1 * 8 + dy); g.closePath(); };
    for (const [d, a] of [[11, .07], [7, .09], [3.5, .13]]) { path(0, sd ? -d * .55 : d, d * 1.1); g.fillStyle = `rgba(74,34,8,${a})`; g.fill(); }
    g.save(); g.globalCompositeOperation = 'multiply'; path(0, 0, 0); g.fillStyle = burnt ? '#a08474' : '#dcb584'; g.fill(); path(1, 0, 0); g.fillStyle = burnt ? '#a08474' : '#dcb384'; g.fill(); g.restore();
    g.lineJoin = 'round'; path(0, sd ? 1.4 : -1.4, sd ? -1 : -1); g.strokeStyle = burnt ? 'rgba(255,170,110,.16)' : 'rgba(255,248,220,.50)'; g.lineWidth = 2.2; g.stroke(); path(0, 0, 0); g.strokeStyle = burnt ? 'rgba(20,6,2,.5)' : 'rgba(110,58,20,.38)'; g.lineWidth = 1.1; g.stroke(); path(1, 0, 0); g.strokeStyle = 'rgba(90,44,14,.22)'; g.lineWidth = 1.6; g.stroke();
  }
}
function draw(real) {""")
# 换掉地面
i=s.index("    if (c < 40) {                          // 地表是一坨一坨的"); j=s.index("    const ZONE = BAL.地层.每几米 * M, edge",i)
s=s[:i]+"""    if (c < 60) { vista(0, Math.max(0, c + 260)); g.beginPath(); g.rect(-30, -8, W + 60, c + H + 60); g.clip(); }
"""+s[j:]
R("  for (const z of S.myst || []) if (z.a * M < c + H + 40 && z.b * M > c - 40) {   // 神秘层的底","  if (c < 60) brow(0);\n  for (const z of S.myst || []) if (z.a * M < c + H + 40 && z.b * M > c - 40) {   // 神秘层的底")
R("    debris(real);\n    for (const p of [...S.tail].reverse())","    debris(real); clods(real);\n    for (const p of [...S.tail].reverse())")
i=s.index("  g.restore();\n  S.bits = S.bits.filter(b => b.life > 0);"); s=s[:i]+"  g.restore();\n"+s[i+len("  g.restore();\n"):]
# 回餐厅起飞的那一段，地面也一起换
i=s.index("if (up < 900) { g.save(); g.translate(0, up * 1.15);"); j=s.index("    if (k > .02 && raw.bk_globe)",i)
s=s[:i]+"if (up < 1300) { g.save(); g.translate(0, up * .55); g.globalAlpha = clamp((1300 - up) / 500, 0, 1); vista(GROUND, up * .25); g.restore(); } if (up < 900) { g.save(); g.translate(0, up * 1.15); if (img.mash) g.drawImage(img.mash.c, -4, GROUND - 8, W + 8, 697); brow(GROUND); g.restore(); }\n"+s[j:]

# 深度标尺往里挪一点，不被边上的土豆泥挡住
R("    g.fillText(m + ' 米', W - 8, m * M - 10);","    g.fillText(m + ' 米', W - 10, m * M - 10);")
