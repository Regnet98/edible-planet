# 数值表、热度、冰啤酒、冒汽的铁锅、会逃跑的食材
BAL=json.load(open('balance.json'))
assert len({len(v['等级']) for v in BAL['升级'].values()})==1
for k,(im,b) in dict(potb=('o_potb',(-96,-56,192,116)),potl=('o_potl',(-70,-34,140,52)),hot=('chef_hot',(-84,-128,168,228))).items(): ART[k]=uri(small(im)); SPR[k]=[k,'',*b]
ART['puff']=uri(Image.open('o_puff.png').resize((128,128),Image.LANCZOS),80)
strip=lambda o:{k:(strip(v) if isinstance(v,dict) else v) for k,v in o.items() if k!='说明'}
R("let save = {seen: START.slice(), best: 0, deep: 0};","""// ---- 数值表（来自 balance.json）。升级只改 save.up 里的等级，每一项互不影响 ----
const BAL = """+json.dumps(strip(BAL),ensure_ascii=False)+""";
const stat = k => { const L = BAL.升级[k].等级; return L[Math.max(0, Math.min(L.length - 1, save.up[k] | 0))]; };
let save = {seen: START.slice(), best: 0, deep: 0, up: {}};""")
R("save.deep = 0; store();","save.deep = 0; save.up = {}; store(); for (const i of document.querySelectorAll('[data-up]')) i.value = 0;")
# ---- 抄网三项、钻头声音：原来写死的数全部改成查表 ----
R("const NET_LEN = 270, NET_TIME = .5, NET_R = 30, NET_COOL = .65;","const NET_TIME = .5;")
R("const WAKE = 120;                         // 钻头离多近，食材会醒\n","const rare = f => !known(f) || !!f.body || (f.base || f) === BOSS || (f.base || f).s === 'cake';   // 稀有的：耳朵灵，会一直逃\nconst earshot = f => stat('noise') * BAL.耳朵[rare(f) ? '稀有' : '普通'];   // 离多近会被发现\n")
import re as _r
for a,b in(('NET_LEN',"stat('netLen')"),('NET_R',"stat('netR')"),('NET_COOL',"stat('netCool')")): s=_r.sub(r'\b'+a+r'\b',b,s)
R("      if (!t.awake && near < WAKE) { t.awake = true; t.woke = S.t; } else if (t.awake && near > WAKE + 70) t.awake = false;\n","")
# ---- 逃跑 ----
R("// 会动的厨具\n","""// 逃跑：下去时往左、右、下，不会跑进空道；上来时往左、右、上
function flee(t, dt) {
  if (t.gone || !t.f) return;
  const near = Math.hypot(t.x - S.x, t.y - S.y) - Math.max(t.w, t.h) / 2, ear = earshot(t.f);
  if (!t.awake && near < ear) { t.awake = true; t.woke = S.t; t.dodge = Math.random() < BAL.逃跑.普通躲的概率; } else if (t.awake && near > ear + 70) t.awake = false;
  if (!t.awake) return;
  const F = BAL.逃跑, down = S.mode === 'down', r = rare(t.f); if (!r && !t.dodge) return;
  if (!t.pen || t.pen.down !== down) {       // 能活动的范围：左右不撞到同一排的东西，下去时不碰空道
    let lo = t.w / 2 + 2, hi = W - t.w / 2 - 2; const shut = (a, b) => { if ((a + b) / 2 < t.x) lo = Math.max(lo, b + t.w / 2 + 4); else hi = Math.min(hi, a - t.w / 2 - 4); };
    if (down && t.lane !== undefined) shut(t.lane * 80, t.lane * 80 + 80);
    for (const o of S.things) if (o !== t && !o.gone && Math.abs(o.y - t.y) < (o.h + t.h) / 2 + 14) o.move ? shut(o.x0 - o.move - o.w / 2, o.x0 + o.move + o.w / 2) : shut(o.x - o.w / 2, o.x + o.w / 2);
    t.pen = {down, lo: Math.min(lo, t.x), hi: Math.max(hi, t.x), y: t.y, x: t.x}; if (t.move) { t.move = 0; t.x0 = t.x; }
  }
  const side = Math.sign(t.x - S.x) || (t.ph > 3 ? 1 : -1), v = (r ? down ? F.稀有速度_下去 : F.稀有速度_上来 : 130) * dt;
  if (!r && Math.abs(t.x - t.pen.x) >= F.普通躲多远) return;
  const nx = clamp(t.x + side * v, t.pen.lo, t.pen.hi); t.run = side;
  if (Math.abs(nx - t.x) > .001) { t.x = t.x0 = nx; return; }
  if (r) t.y = clamp(t.y + (down ? 1 : -1) * v, t.pen.y - F.稀有上下最远, t.pen.y + F.稀有上下最远);   // 左右没路了，就往前钻
}
// 会动的厨具
""")
R("if (Math.abs(t.y - S.y) < 900) stir(t);","if (Math.abs(t.y - S.y) < 900) { stir(t); flee(t, dt); if (t.hard === 'pot') boil(t, dt); }")
R("peek(t, Math.sin(t.y) * .14, 1 - w, 1 + w); continue;","const trot = t.pen && (rare(t.f) || t.dodge) && !calm.matches ? Math.abs(Math.sin(S.t * 13 + t.ph)) : 0; t.y -= trot * 4; peek(t, trot ? (t.run || 0) * .16 : Math.sin(t.y) * .14, 1 - w, 1 + w); t.y += trot * 4; continue;")
# ---- 冰啤酒：啤酒杯不再是障碍 ----
R("  stein: {k: .34, w: 62, h: 34, d: 0},                      // 啤酒杯：不动\n","")
R("  pot: {k: .40, w: 66, h: 40, d: 25},                       // 铁锅：不动，又大又稳","  pot: {k: .40, w: 66, h: 40, d: 0},                        // 铁锅：不动，经过时会冒汽")
R("d: 60, room: 2}","d: 45, room: 2}")
R("thing({hard: 'stein', w: KIT.stein.w, h: KIT.stein.h}, s, y);","thing({hard: 'pot', w: KIT.pot.w, h: KIT.pot.h}, s, y);")
R("y: y + rnd(-dy, dy), move: 0, ph: rnd(0, 6), ...o});\n  let {y, lane} = S.gen;","y: y + rnd(-dy, dy), move: 0, ph: rnd(0, 6), lane, ...o});\n  let {y, lane, beer = BAL.冰啤酒.从 * M} = S.gen;")
R("    if (m > 30 && Math.random() < .10 && save.seen.includes(NUR.n)","""    if (y >= beer) {                         // 冰啤酒放在空道旁边，要拐一下才够得到
      const near = [lane - 1, lane + 1].filter(s => free.has(s)), s = near[Math.floor(Math.random() * near.length)]; thing({beer: true, w: 58, h: 34}, s, y); free.delete(s);
      beer = y + rnd(BAL.冰啤酒.最少隔, BAL.冰啤酒.最多隔) * M;
    }
    if (m > 30 && free.size > 3 && Math.random() < .10 && save.seen.includes(NUR.n)""")
R("  S.gen = {y, lane};","  Object.assign(S.gen, {y, lane, beer});")
R("""    if (hit(t, S.x, S.y, down || t.hard ? 16 : 46, 22)) {
""","""    if (t.beer) {                            // 冰啤酒：真撞上才算，撞碎，降一度
      if (hit(t, S.x, S.y, BAL.难度.碰撞 + 4, 22)) { S.heat = Math.max(0, S.heat - BAL.热度.冰啤酒减); S.chill = 1; S.kick = 0; play('ice', 1); play('mug', .6); S.shake = Math.max(S.shake, 9); S.stop = .05; smash(t, ['stein']); bits(t.x, t.y, 16, '#fffdf4', 230); bits(t.x, t.y, 14, '#a9e4fa', 280); }
      continue;
    }
    if (hit(t, S.x, S.y, down || t.hard ? 16 : 46, 22)) {
""")
R("      if (t.hard) { kitchen(t); continue; }","      if (t.beer) { mug(t); continue; }\n      if (t.hard) { kitchen(t); continue; }")
R("if (hit(t, S.x, S.y, down || t.hard ? 16 : 46, 22)) {","if (hit(t, S.x, S.y, down ? BAL.难度.碰撞 : t.hard ? 14 : 46, 22)) {")
# 下去时撞锅：撞飞，热一度，往前窜；上来时锅还是会撞掉尾巴
R("        if (t.hard) { t.gone = true; bits(t.x, t.y, 14, '#fff3d8'); turn('撞上了，往回走！'); }","        if (t.hard === 'pot') { S.heat += BAL.热度.撞锅加; S.kick = 1; S.chill = 0; S.shake = 13; S.stop = .05; play('mug', 1); play('burst', .8); play('steam', 1, {rate: 1.25}); smash(t, ['potb', 'potl']); bits(t.x, t.y - 8, 20, '#d9822b', 280); bits(t.x, t.y, 10, '#fff3d8', 240); continue; }\n        if (t.hard) { t.gone = true; bits(t.x, t.y, 14, '#fff3d8'); turn('撞上了，往回走！'); }")
R("function turn(why) {","""// 被撞飞的东西：打着转飞出去
function smash(t, parts) {
  t.gone = true; const side = Math.sign(t.x - S.x) || (Math.random() < .5 ? -1 : 1);
  parts.forEach((k, i) => (S.flung = S.flung || []).push({k, x: t.x, y: t.y - i * 14, z: k === 'stein' ? .36 : KIT.pot.k, vx: side * rnd(240, 380) * (i ? -.5 : 1), vy: S.speed + rnd(-260, -120) - i * 160, a: 0, va: side * rnd(7, 12) * (i ? -1.4 : 1), life: 1}));
}
function debris(dt) {
  for (const f of S.flung || []) { f.life -= dt * 1.1; f.x += f.vx * dt; f.y += f.vy * dt; f.vy += 700 * dt; f.a += f.va * dt; if (f.life > 0) { g.globalAlpha = Math.min(1, f.life * 2.5); sprite(f.k, f.x, f.y, f.z, f.a); g.globalAlpha = 1; } }
  if (S.flung) S.flung = S.flung.filter(f => f.life > 0);
}
function turn(why) {""")
R("    for (const p of [...S.tail].reverse()) {","    debris(real);\n    for (const p of [...S.tail].reverse()) {")
# 空中散得更开
R("rad = w.length > 1 ? 10 + 30 * Math.sqrt(i / (w.length - 1)) : 0;","AIR = BAL.空中, rad = w.length > 1 ? AIR.中心 + AIR.散开 * Math.sqrt(i / (w.length - 1)) : 0;")
R("t: -i * .03,","t: -i * AIR.错开,"); R("tight: Math.cos(ang) * rad * 1.15,","tight: Math.cos(ang) * rad * AIR.横向,")
# ---- 铁锅冒汽 ----
R("function kitchen(t) {","""function boil(t, dt) {
  const B = BAL.铁锅, dy = t.y - S.y;
  if (t.boil === undefined && Math.abs(dy) < B.多近) { t.boil = 0; t.lidx = 0; play('steam', .7); }
  if (t.boil === undefined) return;
  const was = t.boil; t.boil += dt; if (was < B.几秒 && t.boil >= B.几秒) play('lid', .6);
}
function lidUp(t) {                          // 锅盖现在抬多高，0 到 1
  const n = BAL.铁锅.几秒, u = t.boil; if (u === undefined || u >= n + .35) return 0;
  return u < .28 ? ease(u / .28) : u < n - .16 ? 1 : u < n ? 1 - ease((u - n + .16) / .16) : .10 * Math.sin((u - n) / .35 * Math.PI);
}
function potDraw(t) {
  const k = KIT.pot.k, up = lidUp(t), T = S.t * 5 + t.ph, sway = calm.matches ? 0 : Math.sin(T) * up, tall = BAL.铁锅.汽高;
  sprite('potb', t.x, t.y, k);
  const live = t.boil !== undefined ? clamp(t.boil / .3, 0, 1) * clamp((BAL.铁锅.几秒 + .5 - t.boil) / .7, 0, 1) : 0;
  if (live > 0 && raw.puff) for (let i = 0; i < 9; i++) {
    const q = calm.matches ? i / 9 : (S.t * .9 + i / 9) % 1, z = (18 + 34 * q) * (.7 + .3 * up); g.globalAlpha = live * Math.min(1, q * 6) * Math.min(1, (1 - q) * 2.2); g.drawImage(raw.puff, t.x + Math.sin(i * 2.4 + S.t * 3) * (5 + 13 * q) - z / 2, t.y - 12 - q * tall - z / 2, z, z);
  }
  g.globalAlpha = 1; sprite('potl', t.x + sway * 8, t.y - 12.5 - up * (30 + (calm.matches ? 0 : Math.sin(T * 1.7) * 4)), k, sway * .30 + (calm.matches ? 0 : Math.sin(T * 2.3) * .06 * up));
}
function mug(t) {                            // 冰啤酒：一圈凉气，轻轻浮着
  const b = calm.matches ? 0 : Math.sin(S.t * 3 + t.ph) * 3, r = 44 + (calm.matches ? 0 : Math.sin(S.t * 4 + t.ph) * 3), h = g.createRadialGradient(t.x, t.y + b, 8, t.x, t.y + b, r); h.addColorStop(0, 'rgba(150,226,255,.95)'); h.addColorStop(.55, 'rgba(150,226,255,.45)'); h.addColorStop(1, 'rgba(150,226,255,0)');
  g.fillStyle = h; g.fillRect(t.x - r, t.y + b - r, r * 2, r * 2); sprite('stein', t.x, t.y + b, .36, Math.sin(t.ph) * .1);
  g.strokeStyle = '#fff'; g.lineCap = 'round'; g.lineWidth = 2; for (let i = 0; i < 3; i++) { const q = calm.matches ? .6 : (S.t * .5 + i / 3 + t.ph) % 1, x = t.x + [-30, 26, 4][i], y = t.y + b + [-14, 16, -26][i], z = 5 * Math.sin(q * Math.PI); if (z > .6) { g.beginPath(); for (let n = 0; n < 3; n++) { const a = n * Math.PI / 3 + q; g.moveTo(x - Math.cos(a) * z, y - Math.sin(a) * z); g.lineTo(x + Math.cos(a) * z, y + Math.sin(a) * z); } g.stroke(); } }
}
function kitchen(t) {
  if (t.hard === 'pot') return potDraw(t);""")
# ---- 热度 = 速度 ----
i=s.index("  // 每 100 米换一档：先往前窜一下"); j=s.index("top = (down ? pace",i); j=s.index("\n",j)
s=s[:i]+"""  // 每下 100 米升一次温，越热越快；升温时先往前窜一下。回去时慢慢凉下来
  const Q = BAL.热度; S.heat = S.heat || 0;
  if (down && lv > (S.lv || 0)) { S.lv = lv; S.heat += stat('heatUp'); S.kick = 1; play('swing', .4, {rate: 1.25}); for (let i = 0; i < 14; i++) S.bits.push({x: rnd(10, W - 10), y: S.cam + H + rnd(0, 200), vx: 0, vy: rnd(-1500, -900), s: 3, life: .6, c: 'rgba(255,250,235,.8)', long: true}); }
  if (!down) S.heat = Math.max(0, S.heat - S.speed * dt / (100 * M) * stat('heatUp'));
  S.kick = Math.max(0, (S.kick || 0) - dt * 1.4); S.chill = Math.max(0, (S.chill || 0) - dt * 1.6);
  const pace = Math.min(Q.最快, Q.起步 + Q.每度 * (1 - Q.递减 ** S.heat) / (1 - Q.递减)), top = (down ? pace * (1 + .22 * S.kick - .25 * S.chill) : Math.max(Q.回程最慢, pace)) * sp;"""+s[j:]
R("Math.min(.14, .016 * Math.floor(S.y / (100 * M)))","Math.min(.14, .016 * (S.heat || 0))")
R("    sprite('chef', 0, 20, .35); g.restore();","""    const hot = clamp((S.heat || 0) / BAL.热度.烧红要几度, 0, 1), fl = calm.matches ? 1 : .9 + .1 * Math.sin(S.t * 23);
    if (hot > .02) { const r = 26 + 34 * hot, h = g.createRadialGradient(0, -18, 2, 0, -18, r); h.addColorStop(0, `rgba(255,84,14,${.95 * hot * fl})`); h.addColorStop(.5, `rgba(255,110,30,${.42 * hot * fl})`); h.addColorStop(1, 'rgba(255,80,20,0)'); g.fillStyle = h; g.fillRect(-r, -18 - r, r * 2, r * 2); }
    sprite('chef', 0, 20, .35); if (hot > .02) { g.globalAlpha = Math.min(1, hot * 1.5) * fl; sprite('hot', 0, 20, .35); g.globalAlpha = 1; }
    if (S.chill > 0) { g.globalAlpha = S.chill * .7; g.fillStyle = '#bfeeff'; g.beginPath(); g.arc(0, 8, 34 * (1.5 - S.chill * .5), 0, 7); g.fill(); g.globalAlpha = 1; }
    g.restore();
    if (hot > .45 && !calm.matches && Math.random() < hot * .35) S.bits.push({x: S.x + rnd(-8, 8), y: S.y, vx: rnd(-60, 60), vy: dn ? rnd(-260, -120) : rnd(120, 260), s: rnd(2, 4), life: .4, c: Math.random() < .5 ? '#ffb03a' : '#ff5a1c'});""")
R("下去：什么都别碰，左右躲开，越深越快","下去：撞锅会加速，撞冰啤酒会减速，其他都躲开")
# ---- 开始页“调手感”里可以试各项升级 ----
R("$('mute').addEventListener('click'","""for (const [k, u] of Object.entries(BAL.升级)) {
  const l = document.createElement('label'), i = document.createElement('input'); l.append('升级：' + u.名字 + ' ', i); Object.assign(i, {type: 'range', min: 0, max: u.等级.length - 1, step: 1, value: save.up[k] | 0}); i.dataset.up = k;
  i.addEventListener('input', () => { save.up[k] = +i.value; store(); }); $('wipe').before(l);
}
$('mute').addEventListener('click'""")
R("window.dig = {update,","window.dig = {BAL, knuckleOdds, stat, rare, earshot, flee, update,")
