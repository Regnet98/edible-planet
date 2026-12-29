# 结算演出：网兜落下 → 食材一个个掉进来 → 新食材郑重登场 → 数钱
R("const known = f => save.seen.includes(f.n);","const known = f => save.seen.includes(f.n) && !(S.hide && S.hide.has(f.n));   // 新食材在结算登场之前，一直是黑影")
R("air: [], got: [],","air: [], hide: new Set(), show: null, got: [],")
R("p.safe < 0 && hit(t, p.x, p.y, p.f.w * .6, p.f.h * .6)","p.safe < 0 && p.y < S.cam + H - 12 && t.y < S.cam + H && hit(t, p.x, p.y, p.f.w * .6, p.f.h * .6)")
R("save.seen.push(h.f.n); fresh.push(h.f.n);","save.seen.push(h.f.n); S.hide.add(h.f.n); fresh.push(h.f.n);")
i=s.index("  fresh.forEach((s, i) => { pop(W / 2"); j=s.index("\n",i)
s=s[:i]+"  if (fresh.length) { pop(W / 2, py + 34, '兜到没见过的了！', true); [660, 880].forEach((f, i) => setTimeout(() => beep(f, .16, 'triangle', .1), 120 + i * 90)); }"+s[j:]
R("else if (S.mode === 'air') fly(dt);","else if (S.mode === 'air') fly(dt);\n  else if (S.mode === 'end' && S.show) showStep(dt);")
R("S.mode === 'air' || S.mode === 'end' ? Math.round(S.disp) + ' 金币' : ''","S.mode === 'air' ? Math.round(S.disp) + ' 金币' : ''")
# finish 的后半段
i=s.index("  const sum = S.coins, record = sum > save.best;"); j=s.index("\n}",i)
s=s[:i]+"""  const sum = S.coins, record = sum > save.best && sum > 0;
  if (record) { save.best = sum; store(); }
  const base = S.got.reduce((v, f) => v + f.v, 0), items = S.got.slice().sort((a, b) => a.v - b.v), area = items.reduce((v, f) => v + ((f.w + f.h) * .3) ** 2 * Math.PI, 0);
  S.show = {stage: 'wait', t: 0, wait: perfect ? 1.35 : .3, items, i: 0, next: 0, z: Math.min(1.3, Math.sqrt(35000 / Math.max(area, 1))), body: [], coins: [], net: -520, sag: 0, sagV: 0, shown: 0, total: sum, p: 0, tick: 0, record, lines: [['食材', base], ['一网多兜', sum - bonus - base], ['完美', bonus]].filter(l => l[1] > 0)};
  $('title').textContent = sum ? record ? '新纪录！' : '收工！' : '空手而归';
  $('text').textContent = [
    '最深 ' + Math.min(MAX_M, Math.round(S.deepest / M)) + ' 米' + (S.missed ? '，漏掉 ' + S.missed + ' 个' : '') + (S.bestNet > 1 ? '，最大一网 ' + S.bestNet + ' 个' : ''),
    (record ? '' : '最好成绩 ' + save.best + '，') + '图鉴 ' + save.seen.length + ' / ' + ALL.length
  ].join('\\n');
  $('go').textContent = '再来一次';"""+s[j:]
# 声音
R("let S;                                     // 这一趟的全部状态","""// 声音：真实录音剪出来的，解码后直接放
const SND = /*SND*/, wave = {}; let bus = null;
function rig() {
  if (bus || !ac) return;
  bus = ac.createDynamicsCompressor(); bus.threshold.value = -10; bus.ratio.value = 4; bus.attack.value = .004; bus.release.value = .16; bus.connect(ac.destination);
  for (const [k, v] of Object.entries(SND)) { const s = atob(v), a = new Uint8Array(s.length); for (let i = 0; i < s.length; i++) a[i] = s.charCodeAt(i); ac.decodeAudioData(a.buffer, d => { wave[k] = d; }, () => {}); }
}
function play(k, vol = 1, {rate = 1, at = 0, from = 0} = {}) {
  if (muted || !ac || !wave[k]) return null;
  const s = ac.createBufferSource(), a = ac.createGain(); s.buffer = wave[k]; s.playbackRate.value = rate; a.gain.value = vol; s.connect(a).connect(bus); s.start(ac.currentTime + at, from); s.fade = () => { a.gain.setTargetAtTime(.0001, ac.currentTime, .03); };
  return s;
}
const SCALE = [0, 2, 4, 7, 9, 12, 14, 16, 19, 21, 24], step = i => 2 ** (SCALE[Math.min(i, SCALE.length - 1)] / 12);   // 越往后音越高，而且永远在调上
const clink = (vol, rate = 1) => play('coin' + Math.floor(Math.random() * 5), vol, {rate});

let S;                                     // 这一趟的全部状态""")
# 演出本体
R("function update(dt) {","""const grand = f => (f.base || f) === BOSS;   // 大肘子，揭晓要隆重
const openAt = q => q.nr > 2 && !grand(q.rev) ? .55 : OPEN;   // 头两个慢慢揭晓，后面的利索一点
const LINE = {豌豆: '什么都盯着看', 培根: '没骨头，随便吧', 纽伦堡香肠: '小，但不服', 图林根香肠: '大，更不服', 扭结面包: '抱着胳膊生气', 肉排: '拿柠檬当眼罩', 黑森林蛋糕: '看不起你', 巨型猪肘: '不好惹',
  黄豌豆: '晒黄的，还在盯', 粉培根: '刚做完美容', 慕尼黑白香肠: '过了中午就不见人', 血肠: '看着凶，其实很甜', 巧克力扭结: '甜的，也还是生气', 辣味肉排: '别舔，会后悔', 草莓蛋糕: '粉的，更看不起你',
  加长培根: '多扭了一下', 加长纽伦堡: '终于不矮了', 加长图林根: '转身要半分钟', 双层蛋糕: '站得高，看不起得更远', 黄金猪肘: '镇星之宝里的镇星之宝'};
const NX = W / 2, NY = 236, NRX = 132, NRY = 232, OPEN = 1.05;   // 网兜口的位置和大小；黑影转亮的时刻
const to = stage => { S.show.stage = stage; S.show.t = 0; };
function toss(f) {
  const q = S.show; q.body.push({f, x: NX + rnd(-34, 34), y: -70, vx: rnd(-30, 30), vy: 260, r: (f.w + f.h) * .29 * q.z, a: rnd(-.5, .5), va: rnd(-2, 2)}); q.i++;
}
const coinAt = (x, y, up = 1) => S.show.coins.length < 150 && S.show.coins.push({x, y, vx: rnd(-190, 190), vy: -rnd(260, 620) * up, ph: rnd(0, 6), w: rnd(9, 17), r: rnd(7, 11), life: rnd(1.1, 1.9)});
function showStep(dt) {
  const q = S.show; q.t += dt;
  q.sagV += (-q.sag * 260 - q.sagV * 13) * dt; q.sag += q.sagV * dt;
  if (q.stage === 'wait' && q.t > q.wait) { to('net'); play('fall', .8); }
  if (q.stage === 'net') {
    const k = clamp(q.t / .5, 0, 1), b = 1 + 2.2 * (k - 1) ** 3 + 1.2 * (k - 1) ** 2; q.net = -520 * (1 - b);
    if (k >= 1) { q.net = 0; q.next = .12; if (q.items.length) to('drop'); else { to('done'); play('thump', .6, {rate: .8}); } }
  }
  if (q.stage === 'drop' && (q.next -= dt) <= 0) {
    const f = q.items[q.i];
    if (f && S.hide.has(f.n)) { q.rev = f; q.nr = (q.nr || 0) + 1; S.pops = []; to('reveal'); play('roll', .95, {from: OPEN - openAt(q)}); }
    else if (f) { toss(f); q.next = q.hurry ? .07 : clamp(2.5 / q.items.length, .11, .28); }
    else if (q.next < -.45 && q.body.every(b => b.landed) || q.next < -2) { to('count'); q.D = clamp(1.1 + q.total / 900, 1.2, 2.2); q.pour = play('pour', 1, {from: 2.3 - q.D}); }
  }
  if (q.stage === 'reveal') {
    if (S.hide.has(q.rev.n) && q.t >= openAt(q)) {
      S.hide.delete(q.rev.n); play(grand(q.rev) ? 'tadaBig' : 'tada', 1); S.shake = grand(q.rev) ? 22 : 13; q.party = Array.from({length: 46}, () => ({x: NX, y: 300, vx: rnd(-420, 420), vy: rnd(-560, 120), c: ['#fff1dc', '#e2463a', '#f2a48c', '#fff1dc', '#ffc85a'][Math.floor(rnd(0, 5))], s: rnd(4, 9), a: rnd(0, 6)}));
    }
    for (const c of q.party || []) { c.vy += 620 * dt; c.x += c.vx * dt; c.y += c.vy * dt; c.a += 7 * dt; c.vx *= .995; }
    if (q.t > (grand(q.rev) ? 4.6 : openAt(q) < 1 ? 2.1 : 3.4) || q.skip && q.t > openAt(q) + .35) { toss(q.rev); q.next = .45; q.party = null; to('drop'); }
    q.skip = q.skip && q.t < openAt(q) + .35 && q.t > openAt(q) ? true : false;
  }
  if (q.stage === 'count') {
    q.p = clamp(q.t / q.D, 0, 1); if (q.hurry2) q.p = 1;
    const e = q.p < .5 ? 2 * q.p * q.p : 1 - (2 - 2 * q.p) ** 2 / 2; q.shown = Math.round(q.total * e);
    if ((q.tick -= dt) <= 0 && q.p < 1) { q.tick = .062 - .026 * Math.sin(q.p * Math.PI); coinAt(NX + rnd(-90, 90), 250); if (q.p > .25) coinAt(NX + rnd(-90, 90), 250); q.sagV += 26; }
    if (q.p >= 1) { q.shown = q.total; to('done'); if (q.pour) q.pour.fade(); play('cash', 1.1); if (q.record) play('tadaBig', .75, {at: .75}); S.shake = 16; q.sagV += 260; for (let i = 0; i < 46; i++) coinAt(NX + rnd(-70, 70), 240, 1.25); }
  }
  if (q.stage === 'done' && !q.open && q.t > (q.total ? .75 : .3)) {
    q.open = true; $('panel').classList.add('sheet'); $('panel').hidden = false; $('go').focus({preventScroll: true});
  }
  for (const c of q.coins) { c.vy += 1250 * dt; c.x += c.vx * dt; c.y += c.vy * dt; c.life -= dt; if (c.y > GROUND + 40 && c.vy > 0) { c.y = GROUND + 40; c.vy *= -.42; c.vx *= .7; } }
  q.coins = q.coins.filter(c => c.life > 0);
  // 掉进网里：圆球互相挤，网底兜住
  for (const b of q.body) { b.vy += 1700 * dt; b.vx *= .996; b.ox = b.x; b.oy = b.y; b.x += b.vx * dt; b.y += b.vy * dt; b.a += b.va * dt; }
  for (let n = 0; n < 4; n++) {
    for (let i = 0; i < q.body.length; i++) for (let j = i + 1; j < q.body.length; j++) {
      const a = q.body[i], b = q.body[j], dx = b.x - a.x, dy = b.y - a.y, d = Math.hypot(dx, dy) || .01, o = a.r + b.r - d;
      if (o > 0) { const ma = b.r * b.r / (a.r * a.r + b.r * b.r), mx = dx / d * o, my = dy / d * o; a.x -= mx * ma; a.y -= my * ma; b.x += mx * (1 - ma); b.y += my * (1 - ma); a.hit = b.hit = true; }
    }
    for (const b of q.body) {
      const rx = NRX - b.r * .86, ry = NRY - b.r * .86;
      if (b.landed) b.y = Math.max(b.y, NY + b.r * .25);          // 进了网就别想再蹦出去
      if (b.y <= NY) { b.x = clamp(b.x, NX - rx, NX + rx); continue; }
      const u = (b.x - NX) / rx, v = (b.y - NY) / ry, l = Math.hypot(u, v); if (l > 1) { b.x = NX + u / l * rx; b.y = NY + v / l * ry; b.hit = true; }
    }
  }
  for (const b of q.body) {
    b.vx = clamp((b.x - b.ox) / dt * .97, -320, 320); b.vy = clamp((b.y - b.oy) / dt * .97, -130, 1500); b.va = b.va * .97 + b.vx * .0016; b.a = clamp(b.a, -1.1, 1.1);
    if (b.hit && !b.landed && b.y > NY - 10) { b.landed = true; const big = clamp(b.r / 34, .5, 1.8); play('thump', .5 + .35 * big, {rate: 1.25 - .3 * big}); clink(.75, .8 * step(q.n = (q.n ?? -1) + 1)); q.sagV += 150 * big; if (q.stage !== 'reveal') pop(b.x, Math.max(150, b.y - b.r - 14), '+' + b.f.v); }
    b.hit = false;
  }
}
function tapShow() {                       // 点一下加快，不想等的人不用等
  const q = S.show; if (!q) return;
  if (q.stage === 'reveal') { if (q.t > openAt(q)) q.skip = true; } else if (q.stage === 'drop' || q.stage === 'net') q.hurry = true; else if (q.stage === 'count' && q.t > .2) q.hurry2 = true;
}
cv.addEventListener('pointerdown', () => { if (S.mode === 'end') tapShow(); });
addEventListener('keydown', e => { if (S.mode === 'end' && $('panel').hidden && (e.key === ' ' || e.key === 'Enter') && !e.repeat) { e.preventDefault(); tapShow(); } });
function coinDraw(x, y, r) { const m = raw.u_coin; if (m) g.drawImage(m, x - r * 1.07, y - r * 1.07, r * 2.14, r * 2.14); }   // 静止的金币，正面是小厨师
const pic = (k, x, y, h, a = 1) => { const m = raw[k]; if (!m) return; const w = h * m.width / m.height; g.globalAlpha = a; g.drawImage(m, x - w / 2, y - h / 2, w, h); g.globalAlpha = 1; };
function digits(s, x, y, h) {              // 立体金字
  const k = h / DIG.h, ws = [...s].map(c => DIG.w[c] * k); let q = x - ws.reduce((a, b) => a + b, 0) / 2;
  [...s].forEach((c, i) => { const m = raw['u_d' + (c === '+' ? 'plus' : c)]; if (m) g.drawImage(m, q + ws[i] / 2 - m.width * k / 2, y - m.height * k / 2, m.width * k, m.height * k); q += ws[i]; });
  return ws.reduce((a, b) => a + b, 0);
}
function label(s, x, y, size, col = '#4a1424', glow = 'rgba(255,246,228,.9)') { g.font = `${size}px system-ui,sans-serif`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.shadowColor = glow; g.shadowBlur = 9; g.fillStyle = col; g.fillText(s, x, y); g.shadowBlur = 0; }
function drawShow() {
  const q = S.show; if (!q || q.stage === 'wait') return;
  g.save(); g.translate(0, q.net);
  const sy = (NRY + q.sag) / NRY, part = (k, b, sc = 1) => { const m = raw[k]; if (m) g.drawImage(m, NX + b[0], NY + b[1] * sc, b[2] - b[0], (b[3] - b[1]) * sc); };
  part('u_handle', [NX * 0 + 118, -150, 324, 18]); part('u_netback', [-150, -36, 150, 248], sy); part('u_rimback', [-150, -36, 150, 40]);
  for (const b of q.body) {
    const vs = b.landed ? foe(b, q.body, 100) : 0;
    food(b.f, vs ? 'glare' : b.landed ? 'idle' : 'shock', b.x, b.y + (b.landed ? q.sag * clamp((b.y - NY) / NRY, 0, 1) : 0), b.a, q.z, vs || 1, 1);
  }
  g.globalAlpha = .82; part('u_netfront', [-150, -36, 150, 248], sy); g.globalAlpha = 1; part('u_rimfront', [-150, -36, 150, 40]);
  g.restore();
  for (const c of q.coins) { g.globalAlpha = Math.min(1, c.life * 3); coinDraw(c.x, c.y, c.r); } g.globalAlpha = 1;
  if (q.stage === 'count' || q.stage === 'done' && q.total) {
    const beat = q.stage === 'done' ? 1 + .35 * Math.exp(-q.t * 7) : 1 + .03 * Math.sin(S.t * 60), n = String(q.shown);
    const DW = [...n].reduce((v, c) => v + DIG.w[c], 0) * 74 / DIG.h; g.save(); g.translate(NX, 88); g.scale(beat, beat); coinDraw(-DW / 2 - 14, 0, 33); digits(n, 28, 0, 74); g.restore();
    const vis = q.lines.filter((_, i) => q.stage === 'done' || q.p >= i / q.lines.length * .8);
    if (q.lines.length > 1) label(vis.map((l, i) => l[0] + (i ? ' +' : ' ') + l[1]).join('   '), NX, 146, 19);
    if (q.stage === 'done' && q.record) { const k = clamp(q.t / .25, 0, 1); g.save(); g.translate(200, 191); g.rotate(-.05); g.scale(2.4 - 1.4 * k, 2.4 - 1.4 * k); pic('u_t_record', 0, 0, 58, k); g.restore(); }
  }
  if (q.stage === 'reveal') drawReveal(q);
}
function drawReveal(q) {
  const f = q.rev, boss = grand(f), lit = q.t >= openAt(q), u = q.t - openAt(q), inn = clamp(q.t / .25, 0, 1), cy = 312;
  g.globalAlpha = inn; g.fillStyle = 'rgba(44,12,28,.93)'; g.fillRect(-30, -30, W + 60, H + 60);
  g.save(); g.translate(NX, cy); g.rotate(calm.matches ? 0 : S.t * .35);   // 背后的光芒
  for (let i = 0; i < 16; i++) { g.rotate(Math.PI / 8); g.fillStyle = lit ? i % 2 ? 'rgba(226,70,58,.30)' : 'rgba(226,70,58,.12)' : 'rgba(190,120,150,.10)'; g.beginPath(); g.moveTo(0, 0); g.lineTo(-62, -520); g.lineTo(62, -520); g.fill(); }
  g.restore(); const glow = g.createRadialGradient(NX, cy, 20, NX, cy, 210); glow.addColorStop(0, lit ? 'rgba(255,214,176,.85)' : 'rgba(255,214,190,.28)'); glow.addColorStop(1, 'rgba(226,90,70,0)'); g.fillStyle = glow; g.fillRect(-20, cy - 230, W + 40, 460);
  const b = SPR[f.s + '-idle'], fit = Math.min(262 / b[4], 262 / b[5]) / f.k, mx = b[2] + b[4] / 2, my = b[3] + b[5] / 2, grow = lit ? 1 + .38 * Math.exp(-u * 5) * Math.cos(u * 15) : .55 + .3 * (q.t / openAt(q)), jit = lit || calm.matches ? 0 : Math.sin(q.t * 70) * 5 * (q.t / openAt(q)) ** 2, z = fit * grow;
  food(f, 'idle', NX - mx * f.k * z + jit, cy - my * f.k * z + (lit && !calm.matches ? Math.sin(u * 2.6) * 5 : 0), 0, z);
  if (lit) {
    for (const c of q.party || []) { g.save(); g.translate(c.x, c.y); g.rotate(c.a); g.fillStyle = c.c; g.fillRect(-c.s / 2, -c.s / 3, c.s, c.s * .66); g.restore(); }
    const k = clamp(u / .22, 0, 1), s = 1.7 - .7 * k; g.globalAlpha = k;
    g.save(); g.translate(NX, 92); g.scale(s, s); pic(boss ? 'u_t_boss' : 'u_t_new', 0, 0, boss ? 92 : 88); g.restore();
    label(f.n, NX, 508, 46, '#fff6e6', 'rgba(30,6,16,.7)'); label(LINE[f.n], NX, 554, 21, '#f3cfc0', 'rgba(30,6,16,.7)');
    const have = ALL.filter(n => known({n})).length; label('图鉴 ' + have + ' / ' + ALL.length, NX, 592, 17, '#d9a3a0', 'rgba(30,6,16,.7)');
    if (u > 1) { g.globalAlpha = .55 + .4 * Math.sin(u * 5); label('点一下继续', NX, 652, 16, '#fff6e6', 'rgba(30,6,16,.7)'); }
    g.globalAlpha = clamp(1 - u / .3, 0, 1); g.fillStyle = '#fffdf2'; g.fillRect(-30, -30, W + 60, H + 60);   // 亮相那一下的闪光
  } else label('……这是？', NX, 506, 27, '#f0c9d4', 'rgba(30,6,16,.7)');
  g.globalAlpha = 1;
}
function update(dt) {""")
# 画面里接上：结算时不画纸袋，画网兜
R("    // 刚进袋的三个从袋口探出头，一脸认命","    if (S.mode === 'end') drawShow(); else {\n    // 刚进袋的三个从袋口探出头，一脸认命")
R("    g.fillText(inBag.length, W / 2 - 4, 674);","    g.fillText(inBag.length, W / 2 - 4, 674);\n    }")
R("  $('panel').hidden = true;\n","  $('panel').hidden = true; $('panel').classList.remove('sheet');\n")
R("#panel[hidden]{display:none}","#panel[hidden]{display:none}\n#panel.sheet{inset:auto 0 0;max-height:100%;justify-content:flex-end;padding:44px 20px 14px;gap:8px;background:linear-gradient(#f9ead200,#f9ead2f5 36px)}\n#panel.sheet h1{font-size:24px}\n#panel.sheet p{font-size:15px}\n#panel.sheet summary{min-height:44px}")
