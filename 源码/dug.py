# 小厨师真的在坑里：身体顺着坑弯，坑边盖住他，钻头尖埋在土里
R("function turn(why) {\n","function turn(why) {\n  for (let i = 1; i <= 10; i++) S.path.push({x: S.x, y: S.y + i * 5.4, s: (S.path.length ? S.path[S.path.length - 1].s : 0) + 5.4, r: 17, t: S.t, wet: false}); S.turnI = S.path.length;   // 掉头的地方挖开一个小洞\n")
R("function burrow(c, live) {","""// 身体的骨架：前头朝着走的方向，后面一节一节跟着坑走过的路。d 从尖到尾，每 2.5 一格
const BONE = 2.5, TIPD = -27, ENDD = 56;
function spine(real) {
  const dn = S.mode === 'down' ? 1 : -1, want = Math.atan2(S.vx || 0, Math.max(150, S.speed || 0)) * .9; if (S.hdM !== S.mode) { S.hdM = S.mode; S.hd = 0; } S.hd += (clamp(want, -1.05, 1.05) - S.hd) * Math.min(1, real * 16); const fx = Math.sin(S.hd), fy = Math.cos(S.hd) * dn, P = [];
  const lo = Math.min(S.path.length, dn < 0 ? S.turnI || 0 : 0); let i = S.path.length - 1, a = {x: S.x, y: S.y}, left = 0, gone = false; const back = [[S.x, S.y]];
  const next = () => { while (i >= lo) { const p = S.path[i--]; if ((p.y - a.y) * dn > 4 || Math.hypot(p.x - a.x, p.y - a.y) > 40) { i = lo - 1; break; } if (Math.hypot(p.x - a.x, p.y - a.y) > .5) return p; } return null; };
  let b = next(); for (let d = BONE; d <= ENDD; d += BONE) { let go_ = BONE; while (go_ > 0) { if (!b) { a = {x: a.x, y: a.y - dn * go_}; go_ = 0; break; } const l = Math.hypot(b.x - a.x, b.y - a.y); if (l > go_) { a = {x: a.x + (b.x - a.x) * go_ / l, y: a.y + (b.y - a.y) * go_ / l}; go_ = 0; } else { go_ -= l; a = {x: b.x, y: b.y}; b = next(); } } back.push([a.x, a.y]); }
  for (let d = TIPD; d < -.1; d += BONE) P.push([S.x - fx * d, S.y - fy * d]); P.push(...back);
  for (let k = 0; k < 9; k++) for (let j = 1, p = P[0]; j < P.length - 1; j++) { const q = P[j]; P[j] = [(p[0] + 2 * q[0] + P[j + 1][0]) / 4, (p[1] + 2 * q[1] + P[j + 1][1]) / 4]; p = q; }
  return S.bone = P.map(([x, y], j) => { const p = P[Math.max(0, j - 1)], q = P[Math.min(P.length - 1, j + 1)], l = Math.hypot(p[0] - q[0], p[1] - q[1]) || 1; return {x, y, fx: (p[0] - q[0]) / l, fy: (p[1] - q[1]) / l, d: TIPD + j * BONE}; });
}
const capAt = () => S.bone[5];              // 坑最前头那个圆弧的圆心
const bodyC = document.createElement('canvas'), bodyG = bodyC.getContext('2d');
function inBody(hot, fl) {                   // 把小厨师切成一条条，贴着骨架画
  const kk = Math.min(3, SC * 1.15), w = 64, h = ENDD - TIPD + 4, cw = Math.ceil(w * kk), ch = Math.ceil(h * kk); if (bodyC.width !== cw || bodyC.height !== ch) { bodyC.width = cw; bodyC.height = ch; } const keep_ = g; g = bodyG; g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.globalCompositeOperation = 'source-over'; g.clearRect(0, 0, cw, ch); g.setTransform(kk, 0, 0, kk, cw / 2, -TIPD * kk); g.imageSmoothingQuality = 'high';
  sprite('chefin', 0, 20, .335); if (hot > .02) { g.globalAlpha = Math.min(1, hot * 1.5) * fl; g.globalCompositeOperation = 'source-atop'; sprite('hot', 0, 20, .335); g.globalAlpha = 1; }
  g.globalCompositeOperation = 'source-atop'; const q = g.createLinearGradient(-19, 0, 19, 0); q.addColorStop(0, 'rgba(70,28,4,.55)'); q.addColorStop(.22, 'rgba(70,28,4,.12)'); q.addColorStop(.5, 'rgba(70,28,4,0)'); q.addColorStop(.8, 'rgba(70,28,4,.10)'); q.addColorStop(1, 'rgba(70,28,4,.45)'); g.fillStyle = q; g.fillRect(-32, TIPD, 64, h); g = keep_;
  const B_ = S.bone, sh = BONE * kk; for (let j = B_.length - 2; j >= 0; j--) { const a = B_[j], b = B_[j + 1], sy = (a.d - TIPD) * kk, L = Math.hypot(a.x - b.x, a.y - b.y); g.save(); g.translate((a.x + b.x) / 2, (a.y + b.y) / 2); g.rotate(Math.atan2(a.fx + b.fx, -(a.fy + b.fy))); g.drawImage(bodyC, 0, Math.max(0, sy - .8 * kk), cw, sh + 1.6 * kk, -w / 2, -L / 2 - .8, w, L + 1.6); g.restore(); }
}
function lips(real) {                        // 坑边和翻起来的土，盖在他身上
  const B_ = S.bone, burnt = S.y / M > 800 && !(S.myst || []).some(z => S.y / M >= z.a && S.y / M < z.b), K = INK[burnt ? 1 : 0], side = (sd, off, wide, from, to, col) => { const L = B_.filter(p => p.d >= from && p.d <= to); g.fillStyle = col; g.beginPath(); L.forEach((p, i) => { const o = off + .9 * Math.sin((S.y + p.d) * .16 + sd * 2), x = p.x - p.fy * sd * o, y = p.y + p.fx * sd * o; i ? g.lineTo(x, y) : g.moveTo(x, y); }); for (let i = L.length - 1; i >= 0; i--) { const p = L[i], e = Math.min(1, i / 5, (L.length - 1 - i) / 4), o = off + wide * e; g.lineTo(p.x - p.fy * sd * o, p.y + p.fx * sd * o); } g.closePath(); g.fill(); };
  side(-1, 11, 9, -16, ENDD, burnt ? 'rgba(12,3,0,.30)' : 'rgba(74,32,6,.22)'); side(-1, 14, 6, -16, ENDD, burnt ? 'rgba(12,3,0,.34)' : 'rgba(74,32,6,.26)'); side(1, 14.5, 5, -16, ENDD, burnt ? 'rgba(12,3,0,.30)' : 'rgba(74,32,6,.22)');   // 坑壁的影子落在他身上
  // 钻头尖埋在土里：前面一坨土盖住尖，被钻得一直在翻
  const C = capAt(), ang = Math.atan2(C.fy, C.fx), ph = calm.matches ? 0 : S.t * 9, L = [], A = 1.42; for (let k = 0; k <= 22; k++) { const u = k / 11 - 1, a = ang + u * A, r = 27.5 + 1.5 * Math.sin(u * 8 + ph) + 1.2 * Math.sin(u * 13 - ph * 1.3); L.push([C.x + Math.cos(a) * r, C.y + Math.sin(a) * r]); } for (let k = 22; k >= 0; k--) { const u = k / 11 - 1, a = ang + u * A, r = 7 + 18.5 * Math.abs(u) ** 1.5 + 1.1 * Math.sin(u * 9 - ph * 1.6); L.push([C.x + Math.cos(a) * r, C.y + Math.sin(a) * r]); }
  const lump = (dx, dy) => { g.beginPath(); const m = (a, b) => [(a[0] + b[0]) / 2 + dx, (a[1] + b[1]) / 2 + dy]; g.moveTo(...m(L[L.length - 1], L[0])); for (let k = 0; k < L.length; k++) g.quadraticCurveTo(L[k][0] + dx, L[k][1] + dy, ...m(L[k], L[(k + 1) % L.length])); g.closePath(); g.fill(); };
  g.fillStyle = burnt ? 'rgba(10,2,0,.35)' : 'rgba(80,38,8,.30)'; lump(-C.fx * 3, -C.fy * 3); const q = g.createRadialGradient(C.x, C.y, 7, C.x, C.y, 29); for (const [o, c_] of burnt ? [[0, '#3c1a0c'], [.55, '#5e3018'], [1, '#7a4626']] : [[0, '#c08a48'], [.4, '#e6c081'], [.75, '#f4dca4'], [1, '#f8e6b6']]) q.addColorStop(o, c_); g.fillStyle = q; lump(0, 0);
  for (let k = 0; k < 8; k++) { const v = ((k / 8 + ph * .045) % 1) * 2 - 1, w = Math.abs(v), a = ang + v * 1.35, r0 = 15 + 8 * w + (k % 3) * 2.4, z = (3 + (k * 7 % 5) * .55) * Math.min(1, (1 - w) * 4), x = C.x + Math.cos(a) * r0, y = C.y + Math.sin(a) * r0; if (z < .6) continue; g.fillStyle = burnt ? 'rgba(20,6,2,.45)' : 'rgba(150,92,36,.34)'; g.beginPath(); g.arc(x + 1, y + 1.5, z, 0, 7); g.fill(); g.fillStyle = burnt ? '#7e4a2a' : '#fbeac0'; g.beginPath(); g.arc(x, y, z, 0, 7); g.fill(); }   // 小土块往两边翻
}
function burrow(c, live) {
  if (live) spine(lastReal);""")
# 坑宽一点，装得下他；坑一直挖到钻头尖
s=s.replace("p => 27 * wob(p) * shut(p), 3, 5)","p => 30 * wob(p) * shut(p), 3, 5)").replace("p => 25.5 * wob(p) * shut(p), 0, 0)","p => 28 * wob(p) * shut(p), 0, 0)").replace("p => 18.5 * wob(p) * shut(p), 0, 0)","p => 21.5 * wob(p) * shut(p), 0, 0)").replace("p => 14.6 * wob(p) * shut(p), 2.2, 3)","p => 17 * wob(p) * shut(p), 2.2, 3)").replace("p => 9.5 * wob(p) * shut(p), 3.6, 4.6)","p => 10.5 * wob(p) * shut(p), 3.6, 4.6)").replace("w = 15.5 * k,","w = 18 * k,").replace("ribbon(open, p => 25 * wob(p) * shut(p), 0, 0); g.restore(); }","ribbon(open, p => 27.5 * wob(p) * shut(p), 0, 0); g.restore(); }")
R("if (tip && run && run[run.length - 1] === last) run.push(tip);","if (tip && run && run[run.length - 1] === last) { run.push(tip); const F = S.bone.filter(p => p.d < 0 && p.d >= capAt().d - .1).reverse(); for (let i = 1; i < F.length; i++) run.push({...tip, x: F[i].x, y: F[i].y, s: tip.s - F[i].d}); const C = capAt(); for (let k = 1; k <= 12; k++) { const u = k / 12.2, e = Math.sin(u * Math.PI / 2); run.push({...tip, x: C.x + C.fx * 25 * e, y: C.y + C.fy * 25 * e, s: tip.s - C.d + 25 * e, cap: Math.sqrt(1 - e * e)}); } }")
i=s.index("    const dn = S.mode === 'down' ? 1 : -1, a = clamp((S.vx || 0) * .0012, -.5, .5) * dn; g.save();"); j=s.index("    if (!calm.matches && S.stop <= 0 || S.stop === undefined)",i)
s=s[:i]+"""    const dn = S.mode === 'down' ? 1 : -1, T0 = S.bone[0], h = g.createRadialGradient(T0.x, T0.y, 6, T0.x, T0.y, 44); h.addColorStop(0, 'rgba(96,50,16,.40)'); h.addColorStop(1, 'rgba(96,50,16,0)'); g.fillStyle = h; g.fillRect(T0.x - 46, T0.y - 46, 92, 92);   // 前面的土被顶得暗一圈
"""+s[j:]
R("{x: S.x + sd * rnd(12, 20), y: S.y + dn * rnd(4, 18),","{x: S.x + S.bone[0].fx * 14 + sd * rnd(14, 22), y: S.y + dn * rnd(8, 22),")
i=s.index("    g.save(); g.translate(S.x + jig, S.y); g.rotate((dn ? Math.PI : 0)"); j=s.index("    if (hot > .45 && !calm.matches && Math.random()",i)
s=s[:i]+"""    const hot = clamp((S.heat || 0) / BAL.热度.烧红要几度, 0, 1), fl = calm.matches ? 1 : .9 + .1 * Math.sin(S.t * 23), T1 = S.bone[4];
    if (hot > .02) { const r = 26 + 34 * hot, h = g.createRadialGradient(T1.x, T1.y, 2, T1.x, T1.y, r); h.addColorStop(0, `rgba(255,84,14,${.95 * hot * fl})`); h.addColorStop(.5, `rgba(255,110,30,${.42 * hot * fl})`); h.addColorStop(1, 'rgba(255,80,20,0)'); g.fillStyle = h; g.fillRect(T1.x - r, T1.y - r, r * 2, r * 2); }
    g.save(); g.translate(jig * .5, 0); inBody(hot, fl); g.restore(); lips(real);
    if (S.chill > 0) { g.globalAlpha = S.chill * .7; g.fillStyle = '#bfeeff'; g.beginPath(); g.arc(S.x, S.y, 34 * (1.5 - S.chill * .5), 0, 7); g.fill(); g.globalAlpha = 1; }
"""+s[j:]
R("g.beginPath(); g.moveTo(S.x, S.y); for (const p of S.tail) g.lineTo(p.x, p.y); g.stroke(); }","g.beginPath(); { const e = S.bone[S.bone.length - 3]; g.moveTo(e.x, e.y); } for (const p of S.tail) g.lineTo(p.x, p.y); g.stroke(); }")
R("const shut = p => { const u","const shut = p => { if (p.cap !== undefined) return p.cap; const u")
