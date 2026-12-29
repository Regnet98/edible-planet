# 一局的流程：更深的星球、五种厨具障碍、一局一个新食材、果冻黑影、音乐
KIT=dict(stein=('o_stein',F.OB['o_stein']),pot=('o_pot',F.OB['o_pot']),pin=('o_pin',(-116,-30,232,60)),fork=('o_fork',(-330,-40,400,80)),whisk=('o_whisk',(-112,-44,216,88)))
for k,(im,b) in KIT.items(): ART[k]=uri(small(im)); SPR[k]=[k,'',*b]
for n,(im,*_) in F.CAST.items(): ART[n+'?']=uri(small(im+'_jel'),86)
for k,(im,*_) in MD.BOX2.items(): ART[k+'?']=uri(small(im+'_jel'),86)
ART['u_new']=small2('u_new',.7,92)
LEN=json.load(open('loop/len.json')); LOOP={k:base64.b64encode(open(f'loop/{k}.mp3','rb').read()).decode() for k in LEN}
# ---------- 星球更深，食材按新的深度分布 ----------
R("const MAX_M = 80, GROUND = 610;            // 本趟最深、接东西时的地面高度","const GROUND = 610;                         // 接东西时的地面高度")
for q in(1,2,3): ART[f'mash{q}']='data:image/jpeg;base64,'+base64.b64encode(open(f'mash{q}.jpg','rb').read()).decode()
R("k: .50, w: 108, h: 124,","k: .30, w: 64, h: 74,")
for a,b in(("v: 15, d: 4}","v: 15, d: 12}"),("v: 20, d: 8}","v: 20, d: 30}"),("v: 35, d: 24}","v: 35, d: 70}"),("v: 50, d: 40}","v: 50, d: 150}"),("v: 90, d: 56}","v: 90, d: 230}"),("v: 300, d: MAX_M}","v: 300, d: 300}")): R(a,b)
R("let save = {seen: [], best: 0};","const START = ['豌豆', '培根'];             // 家常菜，一开始就认识\nlet save = {seen: START.slice(), best: 0, deep: 0};")
R("save.seen = []; store();","save.seen = START.slice(); save.deep = 0; store();")
i=s.index("function build() {"); j=s.index("// 输入：手指/鼠标给目标位置",i)
s=s[:i]+"""// 障碍物：w、h 是碰撞大小，d 是最浅出现的深度
const KIT = {
  stein: {k: .34, w: 62, h: 34, d: 0},                      // 啤酒杯：不动
  pot: {k: .40, w: 66, h: 40, d: 25},                       // 铁锅：不动，又大又稳
  pin: {k: .40, w: 24, h: 78, d: 60, room: 2},              // 擀面杖：左右来回滚
  fork: {k: .56, w: 60, h: 34, d: 110, wall: true},         // 叉子：从墙边戳出来
  whisk: {k: .40, w: 48, h: 48, d: 190},                    // 打蛋器：原地转圈
};
const hard = (key, m) => { const d = BAL.难度[key]; return d.浅 + (d.深 - d.浅) * clamp(m / BAL.难度.多深算深, 0, 1); }, gapAt = m => hard('行距', m);      // 两排之间隔多远
const FULL = [...FOODS, BOSS], DEEP = {pretzel_c: 150, bacon_l: 60, nur_l: 100, thu_l: 150, cake_c: 300, cake_l: 450, knuckle_c: 900};   // 有些皮肤只在深处
const skinD = q => Math.max(DEEP[q] || 0, FULL.find(f => f.s === q.slice(0, -2)).d);
// 每种食材：从某个深度开始有，匀速变多到最旺，之后慢慢变少（数都在 balance.json）
function share(f, m) {
  const q = BAL.食材[f.n]; if (!q || m < q.从) return 0;
  return q.份 * (m < q.最旺 ? .15 + .85 * (m - q.从) / (q.最旺 - q.从) : q.之后 + (1 - q.之后) * Math.exp(-(m - q.最旺) / 300));
}
function knuckleOdds(m) {                    // 大肘子单独掷，带保底
  const K = BAL.大肘子; if (m < K.从 || !save.seen.includes(BOSS.n)) return 0;
  const base = K.起步占比 + (K.最高占比 - K.起步占比) * clamp((m - K.从) / (K.最旺 - K.从), 0, 1), dry = m - Math.max(K.必见, S.gen.boss || 0);
  return Math.min(.6, base * K.保底倍 ** Math.max(0, Math.floor(dry / K.保底)));
}
function pickFood(m) {
  if (Math.random() < knuckleOdds(m)) { S.gen.boss = m; return BOSS; }
  const pool = FOODS.map(f => [f, save.seen.includes(f.n) ? share(f, m) : 0]);
  let r = Math.random() * pool.reduce((a, q) => a + q[1], 0); for (const [f, w] of pool) if (w && (r -= w) <= 0) return f; return FOODS[0];
}
function build() {
  const mine = FULL.filter(f => save.seen.includes(f.n)), far = Math.max(45, save.deep * .8);
  S.gen = {y: 8 * M, lane: 2}; S.lanes = []; S.fresh = null;
  // 这一局唯一的新食材：放在他差不多够得到的地方
  const un = FULL.filter(f => !save.seen.includes(f.n) && f.d < far - 8), skins = Object.keys(SKINS).filter(q => !save.seen.includes(SKINS[q]) && mine.some(f => f.s === q.slice(0, -2)) && skinD(q) < far - 8);
  const skin = skins[Math.floor(Math.random() * skins.length)], pick = un.length && (!skin || Math.random() < .65) ? un[0] : skin ? special(mine.find(f => f.s === skin.slice(0, -2)), skin.slice(-1)) : null;
  if (pick) S.fresh = {f: pick, at: rnd(Math.max((pick.base ? skinD(skin) : pick.d) + 6, far * .4), far) * M};
  grow(3000);
}
function grow(to) {                          // 没有底：钻到哪，铺到哪
  // 每一排都留一条走得通的空道，空道每排最多挪一格
  const dense = +$('dense').value, thing = (o, s, y, dy = 12) => S.things.push({x: 40 + s * 80, x0: 40 + s * 80, y: y + rnd(-dy, dy), move: 0, ph: rnd(0, 6), ...o});
  let {y, lane} = S.gen;
  while (y < to) {
    const m = y / M, k = clamp(m / BAL.难度.多深算深, 0, 1);
    if (Math.random() < .45 + .25 * k) lane = clamp(lane + (Math.random() < .5 ? -1 : 1), 0, 4);
    const free = new Set([0, 1, 2, 3, 4].filter(s => s !== lane)), n = m < 40 ? 1 : 1 + (Math.random() < hard('多一个', m)) + (Math.random() < hard('再多一个', m));
    S.lanes.push([y, 40 + lane * 80]);
    if (S.fresh && S.fresh.f === BOSS) S.gen.met = true;
    if (!S.gen.met && m >= BAL.大肘子.必见 && !save.seen.includes(BOSS.n)) {   // 还没抓过大肘子：第一次到这么深，一定碰到
      S.gen.met = true; const s = [...free][Math.floor(Math.random() * free.size)]; thing({f: BOSS, w: BOSS.w, h: BOSS.h}, s, y, 4); y += gapAt(m) / dense; continue;
    }
    if (S.fresh && y >= S.fresh.at) {        // 新食材独占一排，好看清楚
      const s = [...free][Math.floor(Math.random() * free.size)]; thing({f: S.fresh.f, w: S.fresh.f.w, h: S.fresh.f.h}, s, y, 4); S.fresh = null; y += gapAt(m) / dense; continue;
    }
    if (m > 30 && Math.random() < .10 && save.seen.includes(NUR.n) && save.seen.includes(THU.n)) {   // 两根香肠做邻居，互相瞪
      const near = [0, 1, 2, 3].filter(i => i !== lane && i + 1 !== lane), i = near[Math.floor(Math.random() * near.length)], swap = Math.random() < .5;
      [i, i + 1].forEach((s, j) => { const f = (j === 1) === swap ? THU : NUR; thing({f, w: f.w, h: f.h}, s, y, 6); }); y += gapAt(m) / dense; continue;
    }
    for (let i = 0; i < n && free.size; i++) {
      const spots = [...free], s = spots[Math.floor(Math.random() * spots.length)];
      if (Math.random() < hard('厨具', m)) {   // 越深，厨具越多
        const can = Object.keys(KIT).filter(q => m >= KIT[q].d), name = Math.random() < .3 ? can[can.length - 1] : can[Math.floor(Math.random() * can.length)], q = KIT[name];
        if (q.wall) {                        // 叉子最远只戳到空道边上
          const left = lane >= 2 && (lane > 2 || Math.random() < .5), reach = left ? lane * 80 - 10 : (4 - lane) * 80 - 10;
          if (reach < 70 || free.size < 4) continue;
          thing({hard: name, side: left ? -1 : 1, reach, w: 0, h: q.h}, 0, y, 4); for (const z of spots) if (left ? z < lane : z > lane) free.delete(z); continue;
        }
        if (q.room) {                        // 擀面杖要两格以上才滚得开
          const lo = spots.filter(z => z < lane), hi = spots.filter(z => z > lane), side = lo.length >= hi.length ? lo : hi;
          if (side.length < 2 || Math.max(...side) - Math.min(...side) !== side.length - 1) { thing({hard: 'stein', w: KIT.stein.w, h: KIT.stein.h}, s, y); free.delete(s); continue; }
          const a = Math.min(...side) * 80 + 18, b = Math.max(...side) * 80 + 62;
          S.things.push({hard: name, w: q.w, h: q.h, x: a, x0: (a + b) / 2, y, move: (b - a) / 2, ph: rnd(0, 6), roll: 1.3 + .5 * k}); for (const z of side) free.delete(z); continue;
        }
        thing({hard: name, w: q.w, h: q.h}, s, y); free.delete(s);
      } else {
        const f = dress(pickFood(m), m); thing({f, w: f.w, h: f.h, move: m > 90 && f.base !== BOSS && f !== BOSS && Math.random() < .3 ? rnd(12, 24) : 0}, s, y); free.delete(s);
      }
    }
    y += gapAt(m) / dense;
  }
  S.gen = {y, lane};
}
// 会动的厨具
function stir(t) {
  if (t.hard === 'pin') t.x = t.x0 + Math.sin(S.t * t.roll + t.ph) * t.move;
  else if (t.hard === 'fork') {              // 先抖一抖打个招呼，再戳出来，停一下，缩回去
    const c = 3, u = ((S.t + t.ph) % c) / c, out = u < .42 ? 0 : u < .50 ? ease((u - .42) / .08) : u < .74 ? 1 : 1 - ease((u - .74) / .2);
    t.tip = 34 + (t.reach - 34) * out; t.shy = u > .27 && u < .42; t.w = t.tip; t.x = t.side < 0 ? t.tip / 2 : W - t.tip / 2;
  } else if (t.move) t.x = t.x0 + Math.sin(S.t * 2 + t.ph) * t.move;
}
function kitchen(t) {
  const q = KIT[t.hard], shy = t.shy && !calm.matches ? Math.sin(S.t * 60) * 2.5 : 0;
  if (t.hard === 'pin') sprite('pin', t.x, t.y, q.k, Math.PI / 2 + Math.sin(t.x * .05) * .10);
  else if (t.hard === 'fork') sprite('fork', t.side < 0 ? t.tip - 66 * q.k + shy : W - t.tip + 66 * q.k - shy, t.y, q.k, 0, -t.side, 1);
  else if (t.hard === 'whisk') sprite('whisk', t.x, t.y, q.k, S.t * 3.4 * (t.y % 2 < 1 ? 1 : -1) + t.ph);
  else sprite(t.hard, t.x, t.y, q.k, Math.sin(t.y) * .16, t.y % 2 < 1 ? 1 : -1);
}

"""+s[j:]
R("for (const t of S.things) if (t.move) t.x = t.x0 + Math.sin(S.t * 2 + t.ph) * t.move;","for (const t of S.things) if (Math.abs(t.y - S.y) < 900) stir(t);")
R("if (t.hard) { sprite('stein', t.x, t.y, .34, Math.sin(t.y) * .2, t.y % 2 < 1 ? 1 : -1); continue; }","if (t.hard) { kitchen(t); continue; }")
# ---------- 速度：越深越快 ----------
R("const sp = +$('speed').value, down = S.mode === 'down', k = clamp(S.y / (MAX_M * M), 0, 1);\n  const top = down ? (250 + 130 * k) * sp : 300 * sp;","""const sp = +$('speed').value, down = S.mode === 'down', lv = Math.max(0, Math.floor(S.y / (100 * M)));
  if (down && S.y + 2400 > S.gen.y) grow(S.y + 4000);
  // 每 100 米换一档：先往前窜一下，再稳在新的速度上
  if (down && lv > (S.lv || 0)) { S.lv = lv; S.kick = 1; play('burstair', .32, {rate: 1.15}); for (let i = 0; i < 14; i++) S.bits.push({x: rnd(10, W - 10), y: S.cam + H + rnd(0, 200), vx: 0, vy: rnd(-1500, -900), s: 3, life: .6, c: 'rgba(255,250,235,.8)', long: true}); }
  S.kick = Math.max(0, (S.kick || 0) - dt * 1.4);
  const pace = Math.min(620, 225 + 26 * (1 - .96 ** lv) / .04), top = (down ? pace * (1 + .22 * S.kick) : Math.max(310, pace)) * sp;""")
R("g.fillStyle = b.c; g.fillRect(b.x - b.s / 2, b.y - (S.mode === 'air' || S.mode === 'end' ? GROUND : 0) - b.s / 2, b.s, b.s);","g.fillStyle = b.c; g.fillRect(b.x - b.s / 2, b.y - (S.mode === 'air' || S.mode === 'end' ? GROUND : 0) - b.s / 2, b.long ? 2.5 : b.s, b.long ? 60 : b.s);")
R("turn(t.f === BOSS ? '到底了！全带走！' : '碰到了，往回走！');","turn('碰到了，往回走！');")
R("  if (down && S.y > (MAX_M + 1) * M) turn('到底了！');\n","")
R("Math.min(MAX_M, Math.round(S.deepest / M))","Math.round(S.deepest / M)")
R("  const sum = S.coins, record = sum > save.best && sum > 0;","  save.deep = Math.max(save.deep || 0, S.deepest / M); store();\n  const sum = S.coins, record = sum > save.best && sum > 0;")
R("const all = S.tail, n = all.length, count = Math.max(1, Math.min(3, Math.ceil(n / 8)));","const all = S.tail, n = all.length, count = Math.max(1, Math.min(6, Math.ceil(n / 8)));")
# ---------- 出现概率：75% 普通，15% 别的表情，10% 特殊皮肤（只出抓到过的） ----------
R("const SKIN = .18, MOOD = .13, ","const MOOD = .15, ")
i=s.index("function dress(f) {"); j=s.index("function sprite(key",i)
s=s[:i]+"""function dress(f, m) {                      // 特殊皮肤一开始 10%，每深一层多一点
  const r = Math.random(), SKIN = Math.min(.22, .10 + .04 * Math.floor(m / 300)), any = a => a[Math.floor(Math.random() * a.length)], got = ['c', 'l'].filter(b => save.seen.includes(SKINS[f.s + '_' + b]) && m >= skinD(f.s + '_' + b));
  return r < SKIN ? got.length ? special(f, any(got)) : f : r < SKIN + MOOD ? special(f, '', any(MOODS)) : f;
}
"""+s[j:]
# ---------- 没见过的：黑果冻，弹个不停，旁边挂个“新” ----------
i=s.index("  sprite(f.s + '-dark', x, y, k, a, sx, sy);"); j=s.index("\n}\n",i)
s=s[:i]+"""  jelly(f, '-dark', x, y, k, a, sx, sy);"""+s[j:]
R("function peek(t, a, sx, sy) {","""function jelly(f, kind, x, y, k, a, sx, sy) {   // 果冻：压扁、拉长、左右晃，一阵一阵的
  const t = S.t + x * .01, still = calm.matches, beat = (t * .85) % 1, amp = still ? 0 : .20 * Math.exp(-beat * 2.6) + .035, w = Math.sin(beat * 26) * amp, lean = still ? 0 : Math.cos(beat * 26 - .6) * amp * .8, hop = still ? 0 : Math.max(0, Math.sin(Math.min(beat * 5, 1) * Math.PI)) * 7, b = SPR[f.s + '-idle'];
  g.save(); g.translate(x, y - hop); g.rotate(a); g.transform(1, 0, lean, 1, 0, 0); sprite(f.s + kind, 0, 0, k * 1.12, 0, sx * (1 + w), sy * (1 - w)); g.fillStyle = '#ffe9d0'; g.font = '19px StarCN,system-ui,sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle';
  if (kind === '-dark') g.fillText('?', QM[f.s][0] * k * 1.12, (QM[f.s][1] - 10) * k * 1.12); g.restore();
  const d = b[6] || [0, 0], bx = x + (b[2] + d[0] + b[4]) * k * .92 + 8, by = y + (b[3] + d[1]) * k * .8 - 8, z = 30 * (still ? 1 : 1 + .10 * Math.sin(t * 6.2)); if (raw.u_new) { g.save(); g.translate(clamp(bx, 16, W - 16), by - hop * .5); g.rotate(still ? .12 : .12 + Math.sin(t * 4.1) * .14); g.drawImage(raw.u_new, -z / 2, -z / 2, z, z); g.restore(); }
}
function peek(t, a, sx, sy) {""")
R("sprite(f.s + (known(f) ? '-watch' : '-darkwatch'), tx, t.y, k, a, sx, sy);","if (!known(f)) return jelly(f, '-darkwatch', tx, t.y, k, a, sx, sy); sprite(f.s + '-watch', tx, t.y, k, a, sx, sy);")
R("sprite(f.s + '-dark', NX","sprite(f.s + '-dark', NX",s.count("sprite(f.s + '-dark', NX"))
# ---------- 地层：每 300 米换一层，土豆越来越没捣碎，中间一道土豆皮 ----------
R("    for (let y = Math.floor((c - 20) / 696) * 696; y < c + H + 20; y += 696) if (y >= -696) g.drawImage(img.mash.c, -4, y, W + 8, 697);\n","""    const ZONE = 300 * M, edge = (z, up) => { g.beginPath(); for (let x = -12; x <= W + 12; x += 8) { const y = z * ZONE + Math.sin(x * .021 + z * 2) * 9 + Math.sin(x * .057 + z) * 4 + up; x < -8 ? g.moveTo(x, y) : g.lineTo(x, y); } };
    for (let z = Math.max(0, Math.floor((c - 40) / ZONE)); z * ZONE < c + H + 40; z++) {
      const pic_ = z ? raw['mash' + Math.min(z, 3)] : img.mash.c; g.save();
      if (z) { edge(z, 0); g.lineTo(W + 20, c + H + 60); g.lineTo(-20, c + H + 60); g.closePath(); g.clip(); }
      for (let y = Math.floor((c - 20) / 696) * 696; y < c + H + 20; y += 696) if (y >= -696) g.drawImage(pic_, -4, y, W + 8, 697);
      if (z > 3) { g.fillStyle = `rgba(92,52,20,${Math.min(.34, (z - 3) * .09)})`; g.fillRect(-20, c - 20, W + 40, H + 40); }
      g.restore();
      if (z && z * ZONE > c - 40) {
        g.lineJoin = g.lineCap = 'round'; for (const [col, w, up] of [['rgba(70,32,10,.30)', 20, 9], ['#6a3c18', 15, 1], ['#a8692e', 10, 0], ['#d79a55', 3.5, -2.6]]) { g.strokeStyle = col; g.lineWidth = w; edge(z, up); g.stroke(); }
        g.font = '30px StarCN,system-ui,sans-serif'; g.textAlign = 'left'; g.textBaseline = 'middle'; g.shadowColor = 'rgba(255,246,228,.95)'; g.shadowBlur = 8; g.fillStyle = '#4a1424'; g.fillText(z * 300 + ' 米', 14, z * ZONE - 34); g.shadowBlur = 0;
      }
    }
""")
i=s.index("  const deep = clamp((c + 350) / (MAX_M * M), 0, 1);"); j=s.index("  // 深度刻度",i); s=s[:i]+s[j:]
R("    g.fillRect(W - 58, m * M, 58, 2); g.fillText(m + ' 米', W - 8, m * M - 10);","    if (m % 300 === 0) continue;\n    if (m % 100 === 0) { g.globalAlpha = .5; for (let x = 4; x < W; x += 18) g.fillRect(x, m * M, 9, 3); g.globalAlpha = 1; } else g.fillRect(W - 58, m * M, 58, 2);\n    g.fillText(m + ' 米', W - 8, m * M - 10);")
R("for (const p of [...S.tail].reverse()) {","for (const p of [...S.tail].reverse()) { if (p.y > c + H + 90) continue;")
R("上来：见到食材就钩，啤酒杯别碰","上来：见到食材就钩，厨具都别碰")
R("下去：别吵醒食材，左右躲开，越深越好","下去：什么都别碰，左右躲开，越深越快")
# ---------- 声音：钻土豆泥 + 音乐 ----------
R("const wave = {}" if "const wave = {}" in s else "wave = {}; let bus = null;","wave = {}; let bus = null;\nconst LOOP = "+json.dumps(LOOP)+", LEN = "+json.dumps(LEN)+", loops = {};\n"+"""function hum() {                           // 每一帧看一眼：钻头声和音乐该多响
  if (!ac || !bus) return;
  if (!loops.on && Object.keys(LOOP).every(k => wave[k])) {
    loops.on = true; const t0 = ac.currentTime + .06;
    for (const k of Object.keys(LOOP)) { const o = ac.createBufferSource(), a = ac.createGain(); o.buffer = wave[k]; o.loop = true; o.loopStart = .2; o.loopEnd = .2 + LEN[k]; a.gain.value = 0; o.connect(a).connect(bus); o.start(t0, .2); loops[k] = {o, a}; }
  }
  if (!loops.on) return;
  const dig_ = S.mode === 'down' || S.mode === 'up', set = (k, v, t = .5) => loops[k].a.gain.setTargetAtTime(v, ac.currentTime, t), end = S.mode === 'end';
  const lift = 1 + (dig_ ? Math.min(.14, .016 * Math.floor(S.y / (100 * M))) : 0); for (const k of ['bed', 'party']) loops[k].o.playbackRate.setTargetAtTime(lift, ac.currentTime, .5);   // 每深 100 米，音乐也快一点点
  set('bed', end ? .28 : .52); set('party', end ? .10 : S.mode === 'down' ? .10 + .34 * clamp(S.y / (200 * M), 0, 1) : .52);
  set('drill', dig_ && S.y > 0 && S.stop <= 0 ? .56 + Math.min(.24, Math.abs(S.vx) * .0006) : 0, .07);
  if (dig_) loops.drill.o.playbackRate.setTargetAtTime(.82 + .34 * clamp(S.speed / 420, 0, 1) + Math.min(.12, Math.abs(S.vx) * .0003), ac.currentTime, .12);
}
document.addEventListener('visibilitychange', () => { if (ac) document.hidden ? ac.suspend() : ac.resume(); });""")
R("for (const [k, v] of Object.entries(SND)) {","for (const [k, v] of Object.entries({...SND, ...LOOP})) {")
R("  draw(real);\n","  draw(real); hum();\n")
R("window.dig = {FOODS,","window.dig = {update, build, reset, start, KIT, FULL, loops, save, FOODS,")
