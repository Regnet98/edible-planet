# 一局的流程：更深的星球、五种厨具障碍、一局一个新食材、果冻黑影、音乐
KIT=dict(stein=('o_stein',F.OB['o_stein']),pot=('o_pot',F.OB['o_pot']),pin=('o_pin',(-116,-30,232,60)),fork=('o_fork',(-330,-40,400,80)),whisk=('o_whisk',(-112,-44,216,88)))
for k,(im,b) in KIT.items(): ART[k]=uri(small(im)); SPR[k]=[k,'',*b]
for n,(im,*_) in F.CAST.items(): ART[n+'?']=uri(small(im+'_jel'),86)
for k,(im,*_) in MD.BOX2.items(): ART[k+'?']=uri(small(im+'_jel'),86)
ART['u_new']=small2('u_new',.7,92)
LEN=json.load(open('loop/len.json')); LOOP={k:base64.b64encode(open(f'loop/{k}.mp3','rb').read()).decode() for k in LEN}
# ---------- 星球更深，食材按新的深度分布 ----------
R("const MAX_M = 80,","const MAX_M = 900,")
for a,b in(("v: 15, d: 4}","v: 15, d: 12}"),("v: 20, d: 8}","v: 20, d: 30}"),("v: 35, d: 24}","v: 35, d: 70}"),("v: 50, d: 40}","v: 50, d: 150}"),("v: 90, d: 56}","v: 90, d: 280}"),("v: 300, d: MAX_M}","v: 1500, d: MAX_M}")): R(a,b)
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
const gapAt = m => m < 40 ? 250 : 236 - 60 * clamp(m / 600, 0, 1);      // 两排之间隔多远
function build() {
  // 每一行都留一条走得通的空道，空道每行最多挪一格
  const dense = +$('dense').value, thing = (o, s, y, dy = 12) => S.things.push({x: 40 + s * 80, x0: 40 + s * 80, y: y + rnd(-dy, dy), move: 0, ph: rnd(0, 6), ...o});
  const mine = FOODS.filter(f => save.seen.includes(f.n));
  let lane = 2, y = 8 * M; S.lanes = [];
  while (y < (MAX_M - 6) * M) {
    const m = y / M, k = clamp(m / 600, 0, 1);
    if (Math.random() < .45 + .25 * k) lane = clamp(lane + (Math.random() < .5 ? -1 : 1), 0, 4);
    const free = new Set([0, 1, 2, 3, 4].filter(s => s !== lane)), n = m < 40 ? 1 : 1 + (Math.random() < .25 + k * .45) + (Math.random() < k * .4);
    S.lanes.push([y, 40 + lane * 80]);
    for (let i = 0; i < n && free.size; i++) {
      const spots = [...free], s = spots[Math.floor(Math.random() * spots.length)];
      if (Math.random() < .34 + k * .26) {   // 越深，厨具越多
        const can = Object.keys(KIT).filter(q => m >= KIT[q].d), name = Math.random() < .3 ? can[can.length - 1] : can[Math.floor(Math.random() * can.length)], q = KIT[name];
        if (q.wall) {                        // 叉子最远只戳到空道边上
          const left = lane >= 2 && (lane > 2 || Math.random() < .5), reach = left ? lane * 80 - 10 : (4 - lane) * 80 - 10;
          if (reach < 70 || [...free].length < 4) continue;
          thing({hard: name, side: left ? -1 : 1, reach, w: 0, h: q.h}, 0, y, 4); for (const z of spots) if (left ? z < lane : z > lane) free.delete(z); continue;
        }
        if (q.room) {                        // 擀面杖要两格以上才滚得开
          const side = spots.filter(z => z < lane).length >= spots.filter(z => z > lane).length ? spots.filter(z => z < lane) : spots.filter(z => z > lane);
          if (side.length < 2) { thing({hard: 'stein', w: KIT.stein.w, h: KIT.stein.h}, s, y); free.delete(s); continue; }
          const a = Math.min(...side) * 80 + 18, b = Math.max(...side) * 80 + 62;
          S.things.push({hard: name, w: q.w, h: q.h, x: a, x0: (a + b) / 2, y, move: (b - a) / 2, ph: rnd(0, 6), roll: 1.3 + .5 * k}); for (const z of side) free.delete(z); continue;
        }
        thing({hard: name, w: q.w, h: q.h}, s, y); free.delete(s);
      } else {
        const pool = mine.filter(f => m >= f.d).slice(-5); if (!pool.length) continue;
        const f = dress(pool[Math.floor(Math.random() * pool.length)]);
        thing({f, w: f.w, h: f.h, move: m > 90 && Math.random() < .3 ? rnd(12, 24) : 0}, s, y); free.delete(s);
      }
    }
    y += gapAt(m) / dense;
  }
  // 这一局唯一的新食材：放在他差不多够得到的地方
  const far = clamp(save.deep * .8, 45, MAX_M - 60), un = FOODS.filter(f => !save.seen.includes(f.n) && f.d < far - 8);
  const skins = Object.keys(SKINS).filter(q => !save.seen.includes(SKINS[q])).map(q => [mine.find(f => f.s === q.slice(0, -2)), q.slice(-1)]).filter(([f]) => f && f.d < far - 8);
  const pick = un.length && (!skins.length || Math.random() < .65) ? un[0] : skins.length ? special(...skins[Math.floor(Math.random() * skins.length)]) : null;
  if (pick) {
    const at = rnd(Math.max(pick.d + 6, far * .4), far) * M, food_ = S.things.filter(t => t.f), t = food_.reduce((a, b) => Math.abs(b.y - at) < Math.abs(a.y - at) ? b : a);
    Object.assign(t, {f: pick, w: pick.w, h: pick.h, move: 0, x: t.x0});
  }
  S.things.push({f: BOSS, x: W / 2, x0: W / 2, y: MAX_M * M + 30, w: BOSS.w, h: BOSS.h, move: 0, ph: 0});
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
R("const sp = +$('speed').value, down = S.mode === 'down', k = clamp(S.y / (MAX_M * M), 0, 1);\n  const top = down ? (250 + 130 * k) * sp : 300 * sp;","const sp = +$('speed').value, down = S.mode === 'down', k = clamp(S.y / (400 * M), 0, 1);\n  const top = (down ? 225 + 185 * k : 300 + 140 * k) * sp;")
R("  const sum = S.coins, record = sum > save.best && sum > 0;","  save.deep = Math.max(save.deep || 0, S.deepest / M); store();\n  const sum = S.coins, record = sum > save.best && sum > 0;")
R("const all = S.tail, n = all.length, count = Math.max(1, Math.min(3, Math.ceil(n / 8)));","const all = S.tail, n = all.length, count = Math.max(1, Math.min(6, Math.ceil(n / 8)));")
# ---------- 出现概率：75% 普通，15% 别的表情，10% 特殊皮肤（只出抓到过的） ----------
R("const SKIN = .18, MOOD = .13, ","const SKIN = .10, MOOD = .15, ")
i=s.index("function dress(f) {"); j=s.index("function sprite(key",i)
s=s[:i]+"""function dress(f) {
  const r = Math.random(), any = a => a[Math.floor(Math.random() * a.length)], got = ['c', 'l'].filter(b => save.seen.includes(SKINS[f.s + '_' + b]));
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
# ---------- 地层：越往下颜色越不一样 ----------
i=s.index("  const deep = clamp((c + 350) / (MAX_M * M), 0, 1);"); j=s.index("  // 深度刻度",i)
s=s[:i]+"""  const LAYER = [[0, 120, 56, 24, 0], [90, 130, 62, 20, .14], [220, 150, 60, 16, .30], [380, 132, 26, 60, .34], [600, 84, 18, 74, .44], [900, 44, 10, 22, .60]], dm = clamp((c + 350) / M, 0, 899.9), li = LAYER.findIndex((q, n) => dm < LAYER[n + 1][0]), l0 = LAYER[li], l1 = LAYER[li + 1], lk = (dm - l0[0]) / (l1[0] - l0[0]), lc = l0.map((v, n) => v + (l1[n] - v) * lk);   // 焦黄 → 肉汁 → 紫甘蓝 → 巧克力
  g.fillStyle = `rgba(${lc[1] | 0},${lc[2] | 0},${lc[3] | 0},${lc[4]})`; g.fillRect(-20, Math.max(0, c - 20), W + 40, H + 40);
"""+s[j:]
R("g.fillStyle = '#6b3a12'; g.font = '15px StarCN,system-ui'","g.fillStyle = dm > 300 ? '#ffe9d0' : '#6b3a12'; g.font = '15px StarCN,system-ui'")
R("for (const p of [...S.tail].reverse()) {","for (const p of [...S.tail].reverse()) { if (p.y > c + H + 90) continue;")
R("上来：见到食材就钩，啤酒杯别碰","上来：见到食材就钩，厨具都别碰")
R("下去：别吵醒食材，左右躲开，越深越好","下去：什么都别碰，左右躲开，越深越好")
# ---------- 声音：钻土豆泥 + 音乐 ----------
R("const wave = {}" if "const wave = {}" in s else "wave = {}; let bus = null;","wave = {}; let bus = null;\nconst LOOP = "+json.dumps(LOOP)+", LEN = "+json.dumps(LEN)+", loops = {};\n"+"""function hum() {                           // 每一帧看一眼：钻头声和音乐该多响
  if (!ac || !bus) return;
  if (!loops.on && Object.keys(LOOP).every(k => wave[k])) {
    loops.on = true; const t0 = ac.currentTime + .06;
    for (const k of Object.keys(LOOP)) { const o = ac.createBufferSource(), a = ac.createGain(); o.buffer = wave[k]; o.loop = true; o.loopStart = .2; o.loopEnd = .2 + LEN[k]; a.gain.value = 0; o.connect(a).connect(bus); o.start(t0, .2); loops[k] = {o, a}; }
  }
  if (!loops.on) return;
  const dig_ = S.mode === 'down' || S.mode === 'up', set = (k, v, t = .5) => loops[k].a.gain.setTargetAtTime(v, ac.currentTime, t), end = S.mode === 'end';
  set('bed', end ? .28 : .52); set('party', end ? .10 : S.mode === 'down' ? .10 + .34 * clamp(S.y / (200 * M), 0, 1) : .52);
  set('drill', dig_ && S.y > 0 && S.stop <= 0 ? .56 + Math.min(.24, Math.abs(S.vx) * .0006) : 0, .07);
  if (dig_) loops.drill.o.playbackRate.setTargetAtTime(.82 + .34 * clamp(S.speed / 420, 0, 1) + Math.min(.12, Math.abs(S.vx) * .0003), ac.currentTime, .12);
}
document.addEventListener('visibilitychange', () => { if (ac) document.hidden ? ac.suspend() : ac.resume(); });""")
R("for (const [k, v] of Object.entries(SND)) {","for (const [k, v] of Object.entries({...SND, ...LOOP})) {")
R("  draw(real);\n","  draw(real); hum();\n")
R("window.dig = {FOODS,","window.dig = {update, build, reset, start, KIT, loops, save, FOODS,")
