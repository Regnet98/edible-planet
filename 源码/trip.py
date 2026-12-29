# 新图鉴（硬卡纸封面、木桌、柔光、活页环、卷着翻的纸）和回餐厅的过场
def jpg(n): return 'data:image/jpeg;base64,'+base64.b64encode(open(n,'rb').read()).decode()
for k in('bk_table','bk_paper','tr_bg'): ART[k]=jpg(k+'.jpg')
for k in('bk_cover','bk_shell','bk_card','bk_slot','bk_ring','bk_globe','bk_btn','tr_door'): ART[k]=uri(Image.open(k+'.png').convert('RGBA'),86)
def swap(a,b,new):
    global s
    assert s.count(a)==1,(s.count(a),a); i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[j:]
R("const PX = 26, PY = 94, PW = 348, PH = 590,","const PX = 43, PY = 74, PW = 326, PH = 590,")
R("const PAPER = [['#fff3dc', '#f3dfb8'], ['#ffe4c4', '#f8c79a'], ['#e2f1d6', '#bcdcb4'], ['#3a1450', '#160a34']], TABC = ['#c29a68', '#e2553a', '#1f7a48', '#8a3ac0'];","const TINT = [null, '#ffdcb8', '#d6ecc8', '#3a2168'], TABC = ['#b98a52', '#c8482f', '#2c6e47', '#6a3a94'];")
swap("let globe = null;","const LOCKED =","")
s=s.replace("德国星球","土豆泥星球")
swap("const LOCKED =","function openBook() {","""const LOCKED = [[108, 530, 36], [207, 552, 42], [306, 530, 36]];
// 书页：每个品级十二个一页，放不下就接着下一页
const PG = [0, 1, 2, 3].flatMap(lv => { const l = kindOf(lv), o = []; for (let i = 0; i < l.length; i += 12) o.push({lv, list: l.slice(i, i + 12), all: l, no: i / 12 + 1, of: Math.ceil(l.length / 12)}); return o; }), pageOf = n => PG[n].list, lvOf = n => n < 0 ? n : PG[n].lv;
const NAT = /*NAT*/, NN = {de: '德国', es: '西班牙', fr: '法国', it: '意大利', at: '奥地利', ch: '瑞士', se: '瑞典', us: '美国', jp: '日本', gb: '英国', cn: '中国'};
const natOf = n => NAT[n] || 'de';
function flag(c, x, y, w) {                  // 小国旗，左上角在 x, y
  const h = c === 'ch' ? w * .82 : w * .66, R = (a, b, p, q, col) => { g.fillStyle = col; g.fillRect(x + a * w, y + b * h, p * w + .2, q * h + .2); }; g.save(); g.shadowColor = 'rgba(60,24,8,.5)'; g.shadowBlur = 3 * SC; g.shadowOffsetY = 1.2 * SC; g.fillStyle = '#fff'; g.beginPath(); g.roundRect(x - .8, y - .8, w + 1.6, h + 1.6, 2.4); g.fill(); g.restore(); g.save(); g.beginPath(); g.roundRect(x, y, w, h, 1.8); g.clip();
  const H3 = (a, b, c_) => { R(0, 0, 1, .334, a); R(0, .333, 1, .334, b); R(0, .666, 1, .334, c_); }, V3 = (a, b, c_) => { R(0, 0, .334, 1, a); R(.333, 0, .334, 1, b); R(.666, 0, .334, 1, c_); };
  if (c === 'de') H3('#231f20', '#d5231c', '#f8c62c'); else if (c === 'at') H3('#d8242c', '#ffffff', '#d8242c'); else if (c === 'es') { R(0, 0, 1, 1, '#c8181e'); R(0, .25, 1, .5, '#fbc21a'); R(.24, .38, .11, .24, '#b0381c'); } else if (c === 'fr') V3('#1f3f94', '#ffffff', '#e02a34'); else if (c === 'it') V3('#12904a', '#ffffff', '#d42c38');
  else if (c === 'se') { R(0, 0, 1, 1, '#1668ac'); R(.28, 0, .15, 1, '#fccb1a'); R(0, .39, 1, .22, '#fccb1a'); } else if (c === 'ch') { R(0, 0, 1, 1, '#d8202a'); R(.42, .18, .16, .64, '#fff'); R(.24, .40, .52, .20, '#fff'); } else if (c === 'jp') { R(0, 0, 1, 1, '#fff'); g.fillStyle = '#c41a3a'; g.beginPath(); g.arc(x + w / 2, y + h / 2, h * .31, 0, 7); g.fill(); }
  else if (c === 'us') { for (let i = 0; i < 7; i++) R(0, i / 7, 1, 1 / 7, i % 2 ? '#fff' : '#c22a3c'); R(0, 0, .44, .572, '#33397a'); g.fillStyle = '#fff'; for (let i = 0; i < 9; i++) g.fillRect(x + w * (.07 + (i % 3) * .13), y + h * (.09 + Math.floor(i / 3) * .16), w * .045, w * .045); }
  else if (c === 'cn') { R(0, 0, 1, 1, '#de2a1e'); g.fillStyle = '#ffde28'; const st = (a, b, r) => { g.beginPath(); for (let i = 0; i < 10; i++) { const t = -Math.PI / 2 + i * Math.PI / 5, q = i % 2 ? r * .4 : r; g.lineTo(x + a * w + Math.cos(t) * q, y + b * h + Math.sin(t) * q); } g.fill(); }; st(.2, .3, h * .21); for (const [a, b] of [[.38, .12], [.45, .25], [.45, .42], [.38, .55]]) st(a, b, h * .08); }
  else if (c === 'gb') { R(0, 0, 1, 1, '#26357a'); const L = (a, b, p, q, lw, col) => { g.strokeStyle = col; g.lineWidth = lw * h; g.beginPath(); g.moveTo(x + a * w, y + b * h); g.lineTo(x + p * w, y + q * h); g.stroke(); }; L(0, 0, 1, 1, .22, '#fff'); L(1, 0, 0, 1, .22, '#fff'); L(0, 0, 1, 1, .08, '#d02030'); L(1, 0, 0, 1, .08, '#d02030'); L(.5, 0, .5, 1, .34, '#fff'); L(0, .5, 1, .5, .34, '#fff'); L(.5, 0, .5, 1, .2, '#d02030'); L(0, .5, 1, .5, .2, '#d02030'); }
  g.restore();
}
function leftPage(a = 1) {                   // 摊开时左边那一页：和右边连在一起，露出一条边
  g.save(); g.globalAlpha = a; g.fillStyle = '#8c2c22'; g.fillRect(-20, PY - 8, PX + 24, PH + 16); g.fillStyle = 'rgba(255,220,190,.14)'; g.fillRect(-20, PY - 8, PX + 24, 1.5);
  g.save(); g.beginPath(); g.rect(-20, PY, PX + 20, PH); g.clip(); if (raw.bk_paper) { g.translate(PX - 6, 0); g.scale(-1, 1); g.drawImage(raw.bk_paper, 0, PY, PW, PH); } g.restore();
  for (let i = 0; i < 6; i++) { g.fillStyle = 'rgba(60,24,10,.62)'; g.beginPath(); g.arc(PX - 20, PY + 52 + i * 97, 3.6, 0, 7); g.fill(); } g.restore();
}
function gutter(a = 1) {                     // 中缝往里凹
  g.save(); g.globalAlpha = a; const q = g.createLinearGradient(PX - 32, 0, PX + 26, 0); q.addColorStop(0, 'rgba(70,26,8,0)'); q.addColorStop(.44, 'rgba(70,26,8,.30)'); q.addColorStop(.53, 'rgba(60,20,6,.55)'); q.addColorStop(.60, 'rgba(70,26,8,.28)'); q.addColorStop(1, 'rgba(70,26,8,0)'); g.fillStyle = q; g.fillRect(PX - 32, PY, 58, PH); g.restore();
}
function banner(x, y, h) {                   // 插在星球上的德国旗，轻轻飘
  g.strokeStyle = '#4a2a16'; g.lineWidth = 4.4; g.lineCap = 'round'; g.beginPath(); g.moveTo(x, y); g.lineTo(x + 2, y - h); g.stroke(); g.strokeStyle = '#d8a468'; g.lineWidth = 2; g.beginPath(); g.moveTo(x - .6, y); g.lineTo(x + 1.4, y - h); g.stroke();
  const w = h * .86, H3 = h * .17, t = calm.matches ? 0 : S.t * 3.4, wave = u => Math.sin(u * 5.5 - t) * 3.4 * u;
  ['#26201f', '#cf2a22', '#f6bf34'].forEach((c, i) => { g.fillStyle = c; g.beginPath(); for (let k = 0; k <= 12; k++) { const u = k / 12; g.lineTo(x + 3 + u * w, y - h + 3 + i * H3 + wave(u)); } for (let k = 12; k >= 0; k--) { const u = k / 12; g.lineTo(x + 3 + u * w, y - h + 3.6 + (i + 1) * H3 + wave(u)); } g.fill(); });
  for (let k = 0; k < 12; k++) { const u = k / 12, l = Math.cos(u * 5.5 - t); g.fillStyle = l > 0 ? `rgba(255,255,255,${l * .16 * u})` : `rgba(30,0,10,${-l * .24 * u})`; g.fillRect(x + 3 + u * w, y - h + 3 + wave(u + .04), w / 12 + .6, H3 * 3); }
  g.fillStyle = '#f2c45a'; g.beginPath(); g.arc(x + 2, y - h - 2, 3.4, 0, 7); g.fill();
}
const leaf = () => { g.beginPath(); g.roundRect(PX, PY, PW, PH, [3, 13, 13, 3]); };
function drawPage(n) {
  const lv = lvOf(n), dark = lv === 3, ink = dark ? '#ffe9b8' : '#4a2416', sub = dark ? '#c4a8e0' : '#8a5a42', no = 'rgba(0,0,0,0)';
  g.save(); leaf(); g.clip(); if (raw.bk_paper) g.drawImage(raw.bk_paper, PX, PY, PW, PH);
  if (TINT[lv]) { g.globalCompositeOperation = 'multiply'; g.fillStyle = TINT[lv]; g.fillRect(PX, PY, PW, PH); g.globalCompositeOperation = 'source-over'; }
  if (dark) { const h = g.createRadialGradient(PX + 90, PY + 60, 20, PX + 120, PY + 160, 460); h.addColorStop(0, 'rgba(190,130,255,.30)'); h.addColorStop(1, 'rgba(20,4,50,.35)'); g.fillStyle = h; g.fillRect(PX, PY, PW, PH); g.globalAlpha = .07; g.fillStyle = hues(PX, PY, PX + PW, PY + PH, calm.matches ? 0 : S.t * 30); g.fillRect(PX, PY, PW, PH); g.globalAlpha = 1; }
  for (let i = 0; i < 6; i++) { const y = PY + 52 + i * 97; g.fillStyle = 'rgba(60,24,10,.62)'; g.beginPath(); g.arc(PX + 11, y, 3.6, 0, 7); g.fill(); g.strokeStyle = 'rgba(255,255,255,.55)'; g.lineWidth = 1; g.beginPath(); g.arc(PX + 11.4, y + .7, 4, .3, 2); g.stroke(); }   // 打的孔
  if (n < 0) {
    label('星球', NX + 7, PY + 36, 31, ink, no); const bob = calm.matches ? 0 : Math.sin(S.t * 1.5) * 4, y = 252 + bob, x = NX + 7;
    g.save(); g.globalAlpha = .34; g.filter = 'none'; const sh = g.createRadialGradient(x + 10, 372, 6, x + 10, 372, 96); sh.addColorStop(0, 'rgba(70,30,10,.9)'); sh.addColorStop(1, 'rgba(70,30,10,0)'); g.translate(0, 372 * .8); g.scale(1, .2); g.fillStyle = sh; g.fillRect(x - 110, 372 - 110, 230, 220); g.restore();
    banner(x + 26, y - 78, 54); if (raw.bk_globe) g.drawImage(raw.bk_globe, x - 125, y - 143, 250, 267);
    label('土豆泥星球', x, 402, 29, ink, no); const have = ALL.filter(q => save.seen.includes(q)).length; box(x - 90, 422, 180, 12, 6); g.fillStyle = 'rgba(90,40,16,.22)'; g.fill(); box(x - 89, 423, Math.max(10, 178 * have / ALL.length), 10, 5); g.fillStyle = '#c8482f'; g.fill(); label('食材 ' + have + ' / ' + ALL.length + '，点开看看', x, 453, 18, sub, no);
    LOCKED.forEach(([a, b, r]) => { const s_ = g.createRadialGradient(a + 5, b + 9, r * .6, a + 5, b + 9, r * 1.25); s_.addColorStop(0, 'rgba(60,24,10,.4)'); s_.addColorStop(1, 'rgba(60,24,10,0)'); g.fillStyle = s_; g.fillRect(a - r * 1.4, b - r * 1.4, r * 3, r * 3); const q = g.createRadialGradient(a - r * .4, b - r * .5, 2, a, b, r); q.addColorStop(0, '#7a5a86'); q.addColorStop(.35, '#35203f'); q.addColorStop(1, '#140a1a'); g.fillStyle = q; g.beginPath(); g.arc(a, b, r, 0, 7); g.fill(); label('?', a, b + 1, r * 1.05, '#ffe9d0', no); });
    label('还没发现的星球', x, 622, 18, sub, no);
  } else {
    const list = pageOf(n), P = PG[n], got = P.all.filter(e => save.seen.includes(e.n)).length; label(TIER[lv].n + '  ' + got + ' / ' + P.all.length, NX + 7, PY + 28, 25, ink, no); if (P.of > 1) label('第 ' + P.no + ' 页，共 ' + P.of + ' 页', NX + 7, PY + PH - 14, 14, sub, no);
    list.forEach((e, i) => {
      const [x, y] = cell(i), on = save.seen.includes(e.n), c = mini(e), z = 86; if (dark && on) g.globalAlpha = .92; const bg = raw[on ? 'bk_card' : 'bk_slot']; if (bg) g.drawImage(bg, x - 57, y - 55, 116, 112); g.globalAlpha = 1;
      if (on) { g.save(); g.shadowColor = 'rgba(80,34,10,.45)'; g.shadowBlur = 7 * SC; g.shadowOffsetX = 2 * SC; g.shadowOffsetY = 4 * SC; g.drawImage(c, x - z / 2, y - z / 2, z, z); g.restore(); if (dark) twinkle(x, y, 38, 3); flag(natOf(e.n), x + 25, y - 41, 18); }
      else if (dark) { prism(c, x, y, z * .92, i); label('?', x, y, 36, '#fff', 'rgba(40,0,50,.9)'); }
      else { g.globalAlpha = .9; g.drawImage(c, x - z * .45, y - z * .45, z * .9, z * .9); g.globalAlpha = 1; label('?', x, y + 2, 34, '#fff3e0', 'rgba(8,2,14,1)'); }
      const nm = on ? e.n : '？？？'; let fs = 17; g.font = fs + 'px StarCN,system-ui,sans-serif'; fs = Math.min(fs, fs * 100 / g.measureText(nm).width); label(nm, x, y + 60, fs, on ? ink : sub, no);
    });
  }
  g.restore();
}
const cell = i => [PX + 67 + (i % 3) * 101, PY + 100 + Math.floor(i / 3) * 127];
let SC = 1; const sheet = document.createElement('canvas'), sg = sheet.getContext('2d');
function rings(back) {                       // 六个活页环
  if (raw.bk_ring) for (let i = 0; i < 6; i++) g.drawImage(raw.bk_ring, PX - 25, PY + 52 + i * 97 - 14, 42, 20);
}
function tabs(only) {                        // 右边露出来的标签
  for (let i = 0; i < 4; i++) { const on = i === lvOf(B.page); if (only !== undefined && on !== only) continue; const y = PY + 54 + i * 96, w = on ? 30 : 24, x = PX + PW - 5; g.save(); g.shadowColor = 'rgba(50,18,6,.45)'; g.shadowBlur = 6 * SC; g.shadowOffsetX = 2 * SC; g.shadowOffsetY = 3 * SC; g.fillStyle = TABC[i]; g.beginPath(); g.roundRect(x, y, w, 80, [0, 9, 9, 0]); g.fill(); g.restore(); const q = g.createLinearGradient(x, 0, x + w, 0); q.addColorStop(0, 'rgba(0,0,0,.28)'); q.addColorStop(.35, 'rgba(255,255,255,.14)'); q.addColorStop(1, 'rgba(0,0,0,.08)'); g.fillStyle = q; g.beginPath(); g.roundRect(x, y, w, 80, [0, 9, 9, 0]); g.fill(); [...TIER[i].n].forEach((c, k) => label(c, x + 5 + (w - 5) / 2, y + 28 + k * 23, 19, '#fff3dc', 'rgba(0,0,0,0)')); }
}
function curl(paint, e, stiff) {             // 把一页卷着翻过去：切成一条一条，按弯度投影，再打光
  const th = e * Math.PI * (stiff ? .98 : 1.02), N = stiff ? 14 : 30, bend = stiff ? 0 : 1.15 * Math.sin(e * Math.PI), pad = 12, sw = (PW + pad) * SC, sh = (PH + pad * 2) * SC, cy = PY + PH * .42;
  if (sheet.width !== Math.ceil(sw) || sheet.height !== Math.ceil(sh)) { sheet.width = Math.ceil(sw); sheet.height = Math.ceil(sh); } else sg.clearRect(0, 0, sw, sh);
  const keep = g; g = sg; g.setTransform(SC, 0, 0, SC, -PX * SC, (-PY + pad) * SC); paint(); g.setTransform(1, 0, 0, 1, 0, 0); g = keep;
  let x = PX, z = 0; const dx = (PW + pad) / N, P = [[x, 0, th]];
  for (let i = 0; i < N; i++) { const u = (i + .5) / N, a = clamp(th - bend * (1 - u) * (1 - u * .3) + bend * .16 * u, 0, Math.PI * 1.02); x += Math.cos(a) * dx; z += Math.sin(a) * dx; P.push([x, z, a]); }
  // 影子落在下面那页上
  const far = P[N][0], lift = P[N][1]; g.save(); leaf(); g.clip(); const q = g.createLinearGradient(Math.max(PX, far) - 6, 0, Math.max(PX, far) + 40 + lift * .34, 0); q.addColorStop(0, `rgba(50,18,6,${.42 * (1 - e * .5)})`); q.addColorStop(1, 'rgba(50,18,6,0)'); g.fillStyle = q; g.fillRect(Math.max(PX, far) - 6, PY, 400, PH); if (far > PX) { g.fillStyle = `rgba(50,18,6,${.20 * (1 - e)})`; g.fillRect(PX, PY, far - PX, PH); } g.restore();
  const K = v => 1 + v * .00085;
  for (let i = 0; i < N; i++) {
    const [x0, z0] = P[i], [x1, z1, a] = P[i + 1], k0 = K(z0), k1 = K(z1), X0 = PX + (x0 - PX) * k0, X1 = PX + (x1 - PX) * k1, w = X1 - X0; if (Math.abs(w) < .05) continue; const k = (k0 + k1) / 2, h = sh / SC * k, top = cy + (PY - pad - cy) * k, front = w > 0;
    const l = Math.min(X0, X1) - .35, ww = Math.abs(w) + .7;
    // 上半截和下半截各斜着画，边就是顺的，不会有台阶
    const t0 = cy + (PY - pad - cy) * k0, t1 = cy + (PY - pad - cy) * k1, b0 = cy + (PY + PH + pad - cy) * k0, b1 = cy + (PY + PH + pad - cy) * k1, tl = front ? t0 : t1, tr = front ? t1 : t0, bl = front ? b0 : b1, br = front ? b1 : b0, up = (cy - PY + pad) * SC;
    const quad = q => { g.beginPath(); g.moveTo(l, tl + q); g.lineTo(l + ww, tr + q); g.lineTo(l + ww, br - q); g.lineTo(l, bl - q); g.closePath(); g.fill(); };
    if (front) { const sx = i * sw / N, sn = Math.min(sw / N + 1, sheet.width - sx); for (const [s0, s1, e0, e1, m0, m1] of [[0, up, tl, tr, cy, cy], [up, sh, cy, cy, bl, br]]) { g.save(); const H1 = (m0 - e0 + m1 - e1) / 2; g.transform(1, ((e1 + m1) - (e0 + m0)) / 2 / ww, 0, 1, l, (e0 + e1 + m0 + m1) / 4 - ((e1 + m1) - (e0 + m0)) / 4); g.drawImage(sheet, sx, s0, sn, s1 - s0, 0, -H1 / 2 - (s0 ? .6 : 0), ww, H1 + 1.2); g.restore(); } }
    else { g.fillStyle = stiff ? '#eedcb6' : '#fbf0d8'; quad(pad * k); }
    const lit = Math.sin(a) * .5 - Math.cos(a) * -.0, d = front ? .34 * Math.max(0, Math.sin(a)) ** 1.4 : .03 + .17 * Math.max(0, Math.sin(a)); g.fillStyle = `rgba(90,44,14,${d})`; quad(pad * k);
    const s_ = Math.exp(-(((a - .62) / .3) ** 2)) * .28; if (front && s_ > .02 && !stiff) { g.fillStyle = `rgba(255,250,232,${s_})`; quad(pad * k); }   // 弯起来的地方反一道柔光
  }
}
const shade = (x, y, w, h, r, a) => { g.save(); g.shadowColor = `rgba(58,22,6,${a})`; g.shadowBlur = r * SC; g.shadowOffsetX = r * .42 * SC; g.shadowOffsetY = r * .55 * SC; g.fillStyle = '#6a2018'; g.beginPath(); g.roundRect(x, y, w, h, 10); g.fill(); g.restore(); };
function cover() { if (raw.bk_cover) g.drawImage(raw.bk_cover, PX - 11, PY - 12, PW + 24, PH + 24); }
const stiffNow = () => B.from === -2 || B.page === -2;
function drawBook(real) {
  B.t += real; B.f = Math.min(1, B.f + real / (B.page === -2 || B.from === -2 ? .85 : .62)); const e = calm.matches ? 1 : ease(B.f), closed = B.page === -2; SC = cv.width / W;
  if (raw.bk_table) g.drawImage(raw.bk_table, 0, 0, W, H);
  const inn = calm.matches ? 1 : ease(B.t / .45); g.save(); if (inn < 1) { g.translate(0, (1 - inn) * -26); g.translate(NX, 360); g.scale(1 + .10 * (1 - inn), 1 + .10 * (1 - inn)); g.translate(-NX, -360); }   // 书轻轻放到桌上
  shade(PX - 8, PY - 7, PW + 16, PH + 15, 9, .5); shade(PX - 8, PY - 7, PW + 16, PH + 15, 30 + 30 * (1 - inn), .55);
  const body = () => { if (raw.bk_shell) g.drawImage(raw.bk_shell, PX - 11, PY - 12, PW + 24, PH + 24); for (let i = 4; i > 0; i--) { g.fillStyle = i % 2 ? '#d8c29a' : '#f4e6c8'; g.beginPath(); g.roundRect(PX + 2, PY + i * .8, PW + i * 1.3, PH - i * .4, [3, 13, 13, 3]); g.fill(); } };
  if (closed && B.f >= 1) cover();
  else {
    const kk = B.from !== -2 && !closed || B.f >= 1 ? 1 : clamp(((B.dir > 0 ? e : 1 - e) - .86) / .1, 0, 1); body(); if (kk > 0) leftPage(kk); const lo = B.dir > 0 ? B.page : B.from; if (lo >= -1 || B.f < 1) { if (B.page >= 0 || B.from >= 0) tabs(false); }
    if (B.f >= 1) drawPage(B.page);
    else { const stiff = B.from === -2 || B.page === -2, under_ = B.dir > 0 ? B.page : B.from, top = B.dir > 0 ? B.from : B.page; drawPage(under_); if (!stiff || (B.dir > 0 ? e : 1 - e) > .5) rings(); curl(top === -2 ? cover : () => drawPage(top), B.dir > 0 ? e : 1 - e, stiff); }
    if (kk > 0) { gutter(kk); if (B.f >= 1 || !stiffNow()) rings(); } if (B.page >= 0) tabs(true);
  }
  // 窗光也洒在书上，四周暗一点点
  const l = g.createLinearGradient(20, 60, 330, 640); l.addColorStop(0, 'rgba(255,246,220,.20)'); l.addColorStop(.45, 'rgba(255,240,205,.05)'); l.addColorStop(1, 'rgba(60,20,8,.16)'); g.fillStyle = l; g.beginPath(); g.roundRect(PX - 7, PY - 8, PW + 14, PH + 16, 11); g.fill(); g.restore();
  g.save(); g.globalCompositeOperation = 'soft-light'; const sun = g.createLinearGradient(-150, 550, 550, -150); for (const [a, b] of [[0, 0], [.10, 0], [.15, .75], [.29, .75], [.34, .05], [.37, .05], [.42, .85], [.60, .85], [.65, .05], [.68, .05], [.73, .7], [.86, .7], [.92, 0], [1, 0]]) sun.addColorStop(a, `rgba(255,248,214,${b * .44})`); g.fillStyle = sun; g.fillRect(-10, -10, W + 20, H + 20); g.restore();   // 阳光从左上角 45 度照下来
  const v = g.createRadialGradient(120, 180, 300, 170, 300, 640); v.addColorStop(0, 'rgba(50,20,6,0)'); v.addColorStop(1, 'rgba(50,20,6,.30)'); g.fillStyle = v; g.fillRect(-10, -10, W + 20, H + 20);
  g.save(); g.shadowColor = 'rgba(58,22,6,.4)'; g.shadowBlur = 6 * SC; g.shadowOffsetY = 3 * SC; box(12, 12, 84, 42, 12); g.fillStyle = '#fbf0d8'; g.fill(); g.restore(); label(closed ? '返回' : B.page < 0 ? '合上' : '星球', 54, 33, 19, '#4a2416', 'rgba(0,0,0,0)');
  if (closed && B.t > .7) { g.globalAlpha = calm.matches ? 1 : .66 + .3 * Math.sin(B.t * 3); label('点一下翻开', NX, 688, 18, '#fff6e2', 'rgba(50,18,6,.95)'); g.globalAlpha = 1; }
  if (B.card) { B.card.t += real; drawReveal(B.card); }
}
""")
R("B = {page: -1, from: 'cover', dir: 1, f: 0, t: 0, card: null};","B = {page: -2, from: -2, dir: 1, f: 1, t: 0, card: null};"); R("play('swing', .7, {rate: .8}); minis.clear(); }","play('thump', .5, {rate: .9}); minis.clear(); }")
R("if (to < -1) return closeBook();","if (to < -2) return closeBook();"); R("to > 3) return;","to >= PG.length) return;")
R("const pageOf = lv =>","const kindOf = lv =>")
R("/*NAT*/",json.dumps(json.load(open('nat.json')),ensure_ascii=False))
R("B.f = 0; play('swing', .6, {rate: 1.1}); }","B.f = 0; play('swing', .6, {rate: to === -2 || B.from === -2 ? .75 : 1.1}); if (to === -2) setTimeout(() => play('thump', .6, {rate: .8}), 700); }")
R("return flip(B.page < 0 ? -2 : -1);\n  if (B.page < 0) { if (Math.hypot(x - NX, y - 264) < 112 || Math.abs(x - NX) < 110 && y > 365 && y < 455)","return flip(B.page === -2 ? -3 : B.page < 0 ? -2 : -1);\n  if (B.page === -2) return x > PX - 10 && x < PX + PW + 14 && y > PY - 12 && y < H ? flip(-1) : undefined;\n  if (B.page < 0) { if (Math.hypot(x - NX - 7, y - 252) < 122 || Math.abs(x - NX) < 110 && y > 375 && y < 468)")
R("if (y > PY - 40 && y < PY + 10) { const i = Math.floor((x - PX - 10) / 82); if (i >= 0 && i < 4) flip(i); return; }","if (x > PX + PW - 12) { const i = Math.floor((y - PY - 46) / 96); if (i >= 0 && i < 4) flip(PG.findIndex(p => p.lv === i)); return; }")
R("if (B.page - Math.sign(dx) >= -1)","if (B.page - Math.sign(dx) >= -2)")
R("B.card ? B.card = null : flip(B.page < 0 ? -2 : -1);","B.card ? B.card = null : flip(B.page === -2 ? -3 : B.page < 0 ? -2 : -1);"); R("&& !B.card && B.page >= 0) flip(B.page - 1);","&& !B.card && B.page >= -1) flip(B.page - 1);")
R("const cv = $('c'), g = cv.getContext('2d');","const cv = $('c'); let g = cv.getContext('2d');")
# 介绍卡上也标国旗
R("label(K.n, NX, Y + 26, 19, K.tagInk || '#fffaf0', no);","label(K.n, NX, Y + 26, 19, K.tagInk || '#fffaf0', no); SC = cv.width / W; flag(natOf(f.n), X + 22, Y + 17, 27); g.textAlign = 'left'; g.textBaseline = 'middle'; g.font = '15px StarCN,system-ui,sans-serif'; g.fillStyle = K.sub; g.fillText(NN[natOf(f.n)], X + 55, Y + 27);")
# “图鉴”按钮：一本小书
s=re.sub(r"#book\{min-width:132px;.*?#panel\.sheet #book\{[^}]*\}","#book{width:168px;height:66px;border:0;background:var(--btn) center/100% 100% no-repeat;color:#fff3dc;font-size:22px;letter-spacing:.08em;padding:0 0 13px 52px;text-shadow:0 1px 0 #5a0f0c,0 2px 5px #4a0a08aa;transition:transform .12s,filter .12s}\n#book:hover{transform:translateY(-3px) rotate(-1.2deg);filter:brightness(1.07)}\n#book:active{transform:translateY(2px) scale(.97)}\n#panel.sheet #book{position:absolute;right:24px;top:20px;width:112px;height:44px;min-height:0;font-size:16px;padding:0 0 9px 33px}",s,count=1,flags=re.S)
R("window.dig = {goHome,","document.documentElement.style.setProperty('--btn', 'url(' + ART.bk_btn + ')');\nwindow.dig = {goHome,") if False else None
# ---- 回餐厅的过场 ----
R("function draw(real) {","""let TR = null;                               // 过场。t：第几秒
const T_ = {jump: .75, fly: 2.35, land: 3.25, open: 3.9, pour: 5.3, end: 5.9}, DOOR = [173.6, 482, 54.9];   // 门洞：左边、上边、宽
function goHome() {
  if (TR || S.mode !== 'end') return; const list = (S.show ? S.show.items : S.got).slice(-14); list.forEach(f => food(f, 'idle', -999, -999));
  TR = {t: calm.matches ? 99 : 0, list, puff: [], fall: [], n: 0, x0: clamp(S.hole || 200, 60, 340)}; $('panel').hidden = true; S.pops = []; if (S.show) S.show.coins = []; play('burst', .7, {rate: 1.2}); play('swing', .9, {rate: .7});
}
function sack(x, y, k, a, list, open) {      // 收了口的网兜，食材挤在里面
  g.save(); g.translate(x, y); g.rotate(a); g.scale(k, k); const m = (n, b) => raw[n] && g.drawImage(raw[n], b[0], b[1], b[2] - b[0], b[3] - b[1]);
  g.save(); g.scale(.86, 1); m('u_netback', [-150, -36, 150, 248]); g.restore();
  list.forEach((f, i) => { if (i < TR.n) return; const r = i % 4, q = Math.floor(i / 4); food(f, 'idle', (r - 1.5) * 52 + (q % 2 ? 16 : -10), 184 - q * 52 - (r === 0 || r === 3 ? 26 : 0), (r - 1.5) * .25, 1.35); });
  g.save(); g.scale(.86, 1); g.globalAlpha = .82; m('u_netfront', [-150, -36, 150, 248]); g.globalAlpha = 1; m('u_rimback', [-150, -36, 150, 40]); m('u_rimfront', [-150, -36, 150, 40]); g.restore(); g.restore();
}
let puffy = null;
function clouds(y0, dens, a) {               // 一层一层的软云，往下退。云只画一次，之后贴图
  if (!puffy) { puffy = document.createElement('canvas'); puffy.width = 420; puffy.height = 260; const q = puffy.getContext('2d'); for (const [x, y, r] of [[210, 150, 100], [110, 170, 74], [315, 172, 78], [160, 105, 70], [262, 100, 74]]) { const h = q.createRadialGradient(x - r * .25, y - r * .3, r * .1, x, y, r); h.addColorStop(0, 'rgba(255,254,248,1)'); h.addColorStop(.55, 'rgba(255,242,228,.92)'); h.addColorStop(1, 'rgba(255,226,206,0)'); q.fillStyle = h; q.fillRect(x - r, y - r, r * 2, r * 2); } }
  g.save(); g.globalAlpha *= a; for (let i = 0; i < dens; i++) { const x = (i * 137.5) % 460 - 30, y = y0 + (i * 71) % 300, w = 200 + (i * 58) % 190; g.drawImage(puffy, x - w / 2, y - w * .31, w, w * .62); } g.restore();
}
function hero(x, y, a, k = 1, flame = 0) {   // 小厨师，钻头朝上当火箭
  if (flame > 0) { for (const [c, l, w] of [['rgba(255,120,40,.5)', 74, 15], ['rgba(255,196,80,.8)', 50, 10], ['#fff6d0', 28, 5]]) { const h = l * flame * (.85 + .15 * Math.sin(TR.t * 60)); g.save(); g.translate(x, y); g.rotate(a); g.fillStyle = c; g.beginPath(); g.moveTo(-w, 26); g.quadraticCurveTo(-w * .7, 26 + h * .6, 0, 26 + h); g.quadraticCurveTo(w * .7, 26 + h * .6, w, 26); g.fill(); g.restore(); } }
  g.save(); g.translate(x, y); g.rotate(a); sprite('chef', 0, 20 * k, .35 * k); g.restore();
}
function drawTrip(real) {
  const q = TR, was = q.t, L = q.list; q.t = Math.min(T_.end, q.t + real); const t = q.t, hit = v => was < v && t >= v, mix = (a, b, k) => a + (b - a) * k, W2 = W / 2;
  if (t < T_.fly) {                          // 起跳，穿过云，飞进星空
    const u = clamp((t - .28) / (T_.fly - .28), 0, 1), up = u * u * (3 - 2 * u) * 3000, sky = clamp(up / 2100, 0, 1);
    const c = g.createLinearGradient(0, 0, 0, H), m = (a, b) => a.map((v, i) => Math.round(mix(v, b[i], sky))).join(); c.addColorStop(0, `rgb(${m([143, 203, 224], [27, 23, 64])})`); c.addColorStop(1, `rgb(${m([243, 239, 220], [64, 40, 104])})`); g.fillStyle = c; g.fillRect(-20, -20, W + 40, H + 40);
    if (sky > .5) for (let i = 0; i < 70; i++) { g.globalAlpha = (sky - .5) * 2 * (.35 + .65 * ((i * 37) % 10) / 10); g.fillStyle = '#fff6e0'; const y = ((i * 97.3) % 720 + up * .03 * (1 + i % 3)) % 720; g.fillRect((i * 61.7) % 400, y, 1 + i % 2, 1 + i % 2 + sky * 3); } g.globalAlpha = 1;
    // 星球：先是脚下的地面，越飞越小，最后是一颗插着旗子的球
    const k = clamp((up - 260) / 1900, 0, 1); if (up < 900) { g.save(); g.translate(0, up * 1.15); const y = GROUND; g.fillStyle = '#fffaf0'; g.beginPath(); for (let x = -10, i = 0; x < W + 40; x += 34, i++) { const r = 22 + (i % 3) * 3; g.moveTo(x + r, y + 8); g.arc(x, y + 8, r, 0, 7); } g.rect(-30, y + 8, W + 60, 900); g.save(); g.clip(); g.fillRect(-30, y - 40, W + 60, 900); if (img.mash) g.drawImage(img.mash.c, -4, y - 20, W + 8, 697); g.restore(); g.restore(); }
    if (k > .02 && raw.bk_globe) { const r = mix(560, 46, 1 - (1 - k) ** 2.4), y = mix(1180, 612, 1 - (1 - k) ** 1.6); g.globalAlpha = clamp((k - .02) * 6, 0, 1); if (r < 260) banner(W2 + r * .2, y - r * .62, r * .5); g.drawImage(raw.bk_globe, W2 - r * 1.23, y - r * 1.31, r * 2.46, r * 2.62); g.globalAlpha = 1; }
    const cl = up - 420; if (cl > -500 && cl < 1300) { clouds(-420 + cl * .9, 9, .55 * clamp((1300 - cl) / 500, 0, 1)); }
    const j = clamp(t / .28, 0, 1), y = t < .28 ? GROUND + 40 - 70 * ease(j) : mix(GROUND - 30, 300, ease(u * 1.6)), x = mix(q.x0, W2, ease(u * 1.5)) + Math.sin(t * 9) * 4, a = Math.sin(t * 9 + 1) * .05, g2 = clamp(t / .5, 0, 1), nx = mix(NX, x, ease(g2)), ny = mix(NY, y + 66, ease(g2));
    g.strokeStyle = '#8a5a30'; g.lineWidth = 3; if (g2 > .5) { g.beginPath(); g.moveTo(x, y + 24); g.lineTo(nx, ny - 4); g.stroke(); }
    hero(x, y, a, 1.12, clamp((t - .3) * 3, 0, 1)); sack(nx, ny, mix(1, .36, ease(g2)), Math.sin(t * 7) * .10 * g2, L); hero(x, y, a, 1.12);
    if (cl > 100 && cl < 1500) clouds(-900 + cl * 1.7, 6, .8 * clamp((1500 - cl) / 500, 0, 1));
    if (hit(.28)) { play('burst', .9, {rate: .9}); S.shake = 12; }
  } else {                                   // 落到餐厅门口
    const d = clamp((t - T_.fly) / (T_.land - T_.fly), 0, 1), e = 1 - (1 - d) ** 3, z = 1 + .62 * ease((t - T_.pour) / (T_.end - T_.pour)); g.save(); g.translate(W2, mix(545, 345, (z - 1) / .62)); g.scale(z, z); g.translate(-W2, -545); g.translate(0, (1 - e) * 430);
    g.fillStyle = '#1b1740'; g.fillRect(-60, -700, W + 120, 1800); if (raw.tr_bg) g.drawImage(raw.tr_bg, 0, 0, W, H); if (raw.tr_bg) { const m = raw.tr_bg, q = m.height / H; g.save(); g.translate(0, H * 2 - .5); g.scale(1, -1); g.drawImage(m, 0, 590 * q, m.width, 110 * q, 0, 590, W, 110); g.restore(); }
    // 烟囱冒烟
    if (raw.puff) for (let i = 0; i < 6; i++) { const u = (S.t * .16 + i / 6) % 1, r = 14 + 34 * u; g.globalAlpha = .55 * Math.min(1, u * 5) * (1 - u); g.drawImage(raw.puff, 268 + 26 * u + Math.sin(S.t + i) * 5 - r / 2, 162 - 110 * u - r / 2, r, r); } g.globalAlpha = 1;
    // 门：两扇往里开
    const o = ease((t - T_.land - .1) / .5), [dx, dy, dw] = DOOR, h = 101, dg = raw.tr_door; if (dg) for (const s_ of [1, -1]) { const w = dw / 2 * (1 - o * .84); g.save(); g.translate(s_ > 0 ? dx : dx + dw, dy); g.transform(s_, s_ * 0 + o * .10, 0, 1, 0, 0); g.drawImage(dg, 0, 0, w + .6, h); g.fillStyle = `rgba(40,10,4,${o * .42})`; g.globalCompositeOperation = 'source-atop'; g.globalCompositeOperation = 'source-over'; g.restore(); }
    if (o > 0) { const l = g.createRadialGradient(W2, 560, 10, W2, 580, 150); l.addColorStop(0, `rgba(255,214,120,${.62 * o})`); l.addColorStop(1, 'rgba(255,190,90,0)'); g.fillStyle = l; g.fillRect(20, 440, 360, 280); }
    if (hit(T_.land + .1)) play('lid', .8, {rate: .7}); if (hit(T_.land)) { play('thump', 1, {rate: .8}); S.shake = 12; for (let i = 0; i < 16; i++) q.puff.push({x: W2 + rnd(-34, 34), y: 624, vx: rnd(-130, 130), vy: rnd(-70, -10), r: rnd(12, 26), life: 1}); }
    const y = d < 1 ? mix(300, 588, d * d) - (1 - e) * 430 : 588 - Math.abs(Math.sin(clamp((t - T_.land) / .34, 0, 1) * Math.PI)) * 12, goin = ease((t - T_.pour + .35) / .55), hx = W2 - 58 + goin * 58, hy = y - goin * 34;
    // 食材一个个蹦进门
    const each = (T_.pour - T_.open - .45) / Math.max(1, L.length); while (q.n < L.length && t > T_.open + q.n * each) { q.fall.push({f: L[q.n], t: 0, x: W2 + 46, a: rnd(-1, 1)}); play('pop', .55, {rate: step(q.n % 9)}); q.n++; }
    for (const f of q.fall) { f.t += real / .46; const u = clamp(f.t, 0, 1); if (u >= 1) continue; food(f.f, 'shock', mix(f.x, W2, u), mix(600, 562, u) - Math.sin(u * Math.PI) * 74, f.a + u * 5, 1.05 * (1 - .62 * u)); }
    if (goin < 1) { g.globalAlpha = 1 - clamp((goin - .7) / .3, 0, 1); hero(hx, hy, 0, 1.15 * (1 - .32 * goin), d < 1 ? 1 - d : 0); g.globalAlpha = 1; }
    if (t < T_.pour + .2) sack(W2 + 52, y + 2, .34, t > T_.open - .25 && q.n < L.length ? -.35 : 0, L);
    for (const p of q.puff) { p.life -= real * 1.7; p.x += p.vx * real; p.y += p.vy * real; if (p.life > 0 && raw.puff) { g.globalAlpha = p.life * .8; g.drawImage(raw.puff, p.x - p.r, p.y - p.r, p.r * 2, p.r * 2); } } g.globalAlpha = 1; g.restore();
    if (d < .35) { g.globalAlpha = 1 - d / .35; clouds(-160 + d * 900, 8, .9); g.globalAlpha = 1; }
  }
  const fade = clamp((t - T_.pour - .2) / .3, 0, 1); if (fade > 0 && !q.done) { g.globalAlpha = 0; }  g.globalAlpha = 1;
  if (t >= T_.end && !q.done) { q.done = true; const p = $('panel'); $('title').classList.remove('logo'); $('title').textContent = '餐厅到了！'; $('text').textContent = '厨房还在装修，食材先放进冰窖。\\n装好以后，就在这里做菜。'; $('go').textContent = '回去挖矿'; $('home').hidden = true; p.classList.add('sheet'); p.hidden = false; $('go').focus({preventScroll: true}); }
  if (!q.done && t > .6) { g.globalAlpha = .75; label('点一下跳过', W2, 676, 16, '#fff6e2', 'rgba(30,10,20,.9)'); g.globalAlpha = 1; }
}
cv.addEventListener('pointerdown', () => { if (TR && !TR.done && TR.t > .3) { TR.t = T_.end - .001; TR.n = TR.list.length; } });
addEventListener('keydown', e => { if (TR && !TR.done && TR.t > .3 && (e.key === ' ' || e.key === 'Enter' || e.key === 'Escape')) { e.preventDefault(); TR.t = T_.end - .001; TR.n = TR.list.length; } });
function draw(real) {""")
R("  if (B) drawBook(real);\n","  if (TR) drawTrip(real); if (B) drawBook(real);\n")
R("  reset(); build();\n","  TR = null; $('home').hidden = true; reset(); build();\n")
R("  $('go').textContent = '再来一次';","  $('go').textContent = '再来一次'; $('home').hidden = false;")
R('    <button id="go">开始</button>\n','    <div id="row"><button id="home" hidden>回餐厅</button><button id="go">开始</button></div>\n')
R("#book{width:168px;","#row{display:flex;align-items:center;gap:8px}\n#home{height:62px;padding:0 15px;border:0;border-radius:20px;background:linear-gradient(#8a3a22,#6a2615);color:#fff1d8;font-size:21px;box-shadow:0 4px 8px #5a220850,inset 0 1px 0 #ffffff40}\n#home:hover{filter:brightness(1.08)}\n#home:active{transform:translateY(2px)}\n#home[hidden]{display:none}\n#panel.sheet #home:not([hidden])+#go{width:188px;font-size:27px}\n#book{width:168px;")
R("$('book').addEventListener('click', () => load.then(openBook));","$('book').addEventListener('click', () => load.then(openBook));\n$('home').addEventListener('click', goHome);")
R("window.dig = {get book()","document.documentElement.style.setProperty('--btn', 'url(' + ART.bk_btn + ')');\nwindow.dig = {goHome, PG, get trip() { return TR; }, get book()")
