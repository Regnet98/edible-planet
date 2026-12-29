# 一笔划过去（换掉抄网）、尾巴走钻头的路、叉子变慢、玻璃杯啤酒、烧红的锅、每局三个新食材
def cut(a,b,new): # 从 a 开始到 b 之前，整段换掉
    global s
    assert s.count(a)==1,a; i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[j:]
for k,(n,b) in dict(stein=('o_beer',(-66,-84,156,164)),potb=('o_potr',(-96,-56,192,116))).items(): ART[k]=uri(small(n)); SPR[k]=[k,'',*b]
# ---- 一笔 ----
R("const NET_TIME = .5;\n","")
R("(e.clientY - r.top) / r.height * H - (e.pointerType === 'touch' ? 60 : 0)]","(e.clientY - r.top) / r.height * H]")
R("// 手指会挡住网，所以触屏时网画在手指上方\n","")
R("// 挥网：按下开始，划出去的长度和时间都有限，松手就收网","// 一笔：按下开始划，长度和时间都有限，松手就结束，一趟只有一次")
R("// 网现在在哪，不挥的时候也一直显示","// 手现在在哪")
R("if (S.mode !== 'air' || S.net || S.cool > 0) return;","if (S.mode !== 'air' || S.net || S.used || !S.air.length) return;")
R("len: 0, t: 0, hits: [], close: false};\n  play('swing', .8);","len: 0, t: 0, from: 0, hits: [], close: false};\n  play('swing', .8);")
R("stat('netLen')","stat('stroke')")
cut("  // 分一到三波喷出来","  S.tail = []; S.hole = S.x;","  const n = S.tail.length; S.waves.push(S.tail);   // 一次全喷出来，一笔划完\n")
R("'等它们聚拢，按住划一网！'","'只有一笔，全划到！'")
R("const LIFE = 2.7; ","const life = () => stat('hang'); ")
s=s.replace("LIFE * .8","life() * .8").replace("a.t / LIFE","a.t / life()")
R("top = rnd(190, 290), spin","top = rnd(215, 270), ring = BAL.空中.每多一个推开 * clamp(w.length - 8, 0, 20), late = Math.min(BAL.空中.错开, BAL.空中.最多错开 / w.length), spin")
R("AIR.中心 + AIR.散开 * Math.sqrt(","AIR.中心 + ring + AIR.散开 * Math.sqrt("); R("t: -i * AIR.错开,","t: -i * late,")
R("cx = rnd(130, W - 130)","cx = rnd(165, W - 165)")
cut("  const n = S.net, c = n.hits.length, [x, y] = n.pts[n.pts.length - 1];","  const mul = c >= 5","""  const n = S.net, c = n.hits.length, [x, y] = n.pts[n.pts.length - 1];
  S.net = null; S.ghost = {pts: n.pts, life: 1};
  if (!c && n.len < BAL.划一笔.太短) return;      // 手滑点了一下，不算
  S.used = true;
  if (!c) { beep(180, .12, 'sine', .05, 90); return pop(x, y - 20, '划空了'); }
""")
R("  for (const h of n.hits) {\n    h.state = 'bag'; h.k = 0;","  for (const [i, h] of n.hits.entries()) {\n    h.state = 'bag'; h.k = -i * Math.min(.12, 1.2 / c);")
R("a.k += dt / .4; const k","a.k += dt / .4; if (a.k < 0) continue; const k")
R("(c > 1 ? '一网 ' + c + ' 个 ' : '')","(c > 1 ? '一笔 ' + c + ' 个 ' : '')")
R("'兜到没见过的了！'","'划到没见过的了！'"); R("  // 文字放在袋子上方，不盖住网和天上的食材","  // 文字放在袋子上方，不盖住天上的食材")
R("  S.cool -= dt; S.slow -= dt;","  S.slow -= dt;")
cut("    const tip = n.pts[n.pts.length - 1];\n","  for (const a of S.air) if (a.state === 'bag')","""    for (const a of flying) {               // 只看刚划过去的那一小段
      if (a.state !== 'fly' || a.t < .1) continue;
      const reach = stat('blade') + (a.f.w + a.f.h) / 5; let on = false;
      for (let i = Math.max(1, n.from); i < n.pts.length && !on; i++) on = distSeg(a.x, a.y, n.pts[i - 1], n.pts[i]) < reach;
      if (!on) continue;
      a.state = 'net'; n.hits.push(a); a.pop = .7; const c = n.hits.length, q = n.pts[n.pts.length - 1], o = n.pts[Math.max(0, n.pts.length - 4)];
      S.cuts.push({x: a.x, y: a.y, a: Math.atan2(q[1] - o[1], q[0] - o[0]), life: 1});
      bits(a.x, a.y, 9, '#fff6d8', 240); bits(a.x, a.y, 7, '#e2463a', 200); S.shake = Math.max(S.shake, 4); play('pop', .8, {rate: step(c - 1)});
    }
    n.from = n.pts.length - 1;
    if (n.close || n.t > BAL.划一笔.最久 * BAL.划一笔.变慢) closeNet();
  }
  for (const a of S.air) if (a.state === 'net') a.pop -= dt * 2;
""")
R("S.t - S.t0 > .9 && !S.net","S.t - S.t0 > .9 && !S.net && S.air.length + S.waves.length * 0 >= 0")
R("S.net: null","S.net: null") if False else None
R("waves: [], net: null, cool: 0,","waves: [], net: null, used: false, cuts: [],")
R("acc += real * (S.slow > 0 ? .25 : 1)","acc += real * (S.slow > 0 ? .25 : S.net ? BAL.划一笔.变慢 : 1)")
cut("      const trail = (pts, alpha) => {","    // 袋子：掉进去一个就弹一下","""      if (S.ghost && (S.ghost.life -= real * 3.5) <= 0) S.ghost = null;
      if (S.ghost) blade(S.ghost.pts, S.ghost.life); if (S.net) blade(S.net.pts, 1);
      for (const c of S.cuts) {              // 划到时闪一道白光
        c.life -= real * 4; if (c.life <= 0) continue; const L = 58 * (1.3 - c.life * .5), w = 7 * c.life;
        g.save(); g.translate(c.x, c.y); g.rotate(c.a); g.fillStyle = '#fff'; g.beginPath(); g.moveTo(-L, 0); g.quadraticCurveTo(0, -w, L, 0); g.quadraticCurveTo(0, w, -L, 0); g.fill(); g.restore();
      }
      S.cuts = S.cuts.filter(c => c.life > 0);
      if (!S.used) {                         // 手的位置：一颗小亮点，外面一圈是还能划多长
        const [x, y] = S.net ? S.net.pts[S.net.pts.length - 1] : ptr, left = S.net ? 1 - S.net.len / stat('stroke') : 1; g.lineCap = 'round';
        g.fillStyle = '#4a1424'; g.beginPath(); g.arc(x, y, 7.5, 0, 7); g.fill(); g.fillStyle = '#fffaf0'; g.beginPath(); g.arc(x, y, 5, 0, 7); g.fill();
        for (const [c, w] of [['#fff6e4', 7], ['#d02c1c', 4]]) { g.strokeStyle = c; g.lineWidth = w; g.beginPath(); g.arc(x, y, 17, -Math.PI / 2, -Math.PI / 2 + Math.max(.01, left) * Math.PI * 2); g.stroke(); }
      }
    }
""")
R("a.state === 'net' ? .75 : .75 - .4 * clamp(a.k, 0, 1)","a.state === 'net' ? 1.08 : 1 - .65 * clamp(a.k, 0, 1)")
R("let last = 0, acc = 0;","""// 刀光：整笔留一道淡影，最近一段两头尖、中间宽
function blade(pts, life) {
  if (pts.length < 2) return;
  g.save(); g.lineCap = g.lineJoin = 'round'; g.beginPath(); pts.forEach((q, i) => i ? g.lineTo(...q) : g.moveTo(...q));
  g.globalAlpha = .45 * life; g.strokeStyle = '#fffaf0'; g.lineWidth = 5; g.stroke();
  let i = pts.length - 1, len = 0; while (i > 0 && len < 230) { len += Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); i--; }
  const seg = pts.slice(i), n = seg.length;
  for (const [c, w, al] of [['#e2463a', 11, .55], ['#ffd9b0', 8, .9], ['#ffffff', 5, 1]]) {
    g.globalAlpha = al * life; g.fillStyle = c; const a = [], b = [];
    seg.forEach(([x, y], k) => { const p = seg[Math.max(0, k - 1)], q = seg[Math.min(n - 1, k + 1)], d = Math.hypot(q[0] - p[0], q[1] - p[1]) || 1, u = k / (n - 1), z = w * Math.min(1, u * 1.15) * Math.min(1, (1 - u) * 7 + .25), nx = -(q[1] - p[1]) / d * z, ny = (q[0] - p[0]) / d * z; a.push([x + nx, y + ny]); b.unshift([x - nx, y - ny]); });
    g.beginPath(); [...a, ...b].forEach((q, k) => k ? g.lineTo(...q) : g.moveTo(...q)); g.fill();
  }
  g.restore();
}
let last = 0, acc = 0;""")
R("'，最大一网 ' + S.bestNet + ' 个'","'，一笔划到 ' + S.bestNet + ' 个'"); R("['一网多兜',","['一笔多个',")
R("出来：等食材聚成一团，按住划一网，一个不漏有奖励","出来：按住滑一圈，只有一次，全划到有奖"); R("挥网要用鼠标或手指</p>","最后一笔要用鼠标或手指</p>")
R(" && S.air.length + S.waves.length * 0 >= 0","")
# ---- 尾巴：每一节都走钻头刚走过的路 ----
cut("function moveTail(dt, moved) {","function dig(dt) {","""function moveTail(dt, moved) {
  const T = S.trail = S.trail || [{x: S.x, y: S.y + 4000}, {x: S.x, y: S.y}], e = T[T.length - 1], Q = BAL.尾巴;   // 钻头走过的路，新的在后面
  if (Math.hypot(S.x - e.x, S.y - e.y) > 3) T.push({x: S.x, y: S.y}); if (T.length > 2400) T.splice(1, 400);
  const n = S.tail.length, pack = clamp(9 / n, .72, 1), k = 1 - Math.exp(-dt * (Q.最慢 + (Q.最快 - Q.最慢) * +$('tail').value)), half = f => f.h * .54 + f.w * .13;
  let ax = S.x, ay = S.y, gap = 38, i = T.length - 1, cx = S.x, cy = S.y;
  for (const p of S.tail) {
    const len = (gap + half(p.f)) * pack + 3; let d0 = Math.hypot(cx - ax, cy - ay);
    while (i >= 0) {                         // 沿着路往回找，直到离前一节够远
      const q = T[i], d = Math.hypot(q.x - ax, q.y - ay);
      if (d >= len) { let lo = 0, hi = 1; for (let z = 0; z < 9; z++) { const m = (lo + hi) / 2; Math.hypot(cx + (q.x - cx) * m - ax, cy + (q.y - cy) * m - ay) < len ? lo = m : hi = m; } cx += (q.x - cx) * hi; cy += (q.y - cy) * hi; break; }
      cx = q.x; cy = q.y; i--;
    }
    p.y += moved; p.x += (clamp(cx, p.f.w / 2, W - p.f.w / 2) - p.x) * k; p.y += (cy - p.y) * k;
    p.tilt += (clamp((ax - cx) / len, -.6, .6) * .8 - p.tilt) * (1 - Math.exp(-dt * 9));
    p.safe -= dt; p.pop -= dt; ax = cx; ay = cy; gap = half(p.f);
  }
}

""")
R(" let d0 = Math.hypot(cx - ax, cy - ay);","")
R("S.mode = 'up'; S.safe = .6;","S.mode = 'up'; S.trail = null; S.safe = .6;")
R("  moveTail(dt, moved);","  if (!down) moveTail(dt, moved);")
R("hit(t, p.x, p.y, p.f.w * .6, p.f.h * .6)","hit(t, p.x, p.y, p.f.w * BAL.尾巴.碰撞, p.f.h * BAL.尾巴.碰撞)")
# ---- 叉子 ----
cut("    const c = 3, u = ((S.t + t.ph) % c) / c,","    t.tip = 34","""    const F = BAL.叉子, u = (S.t + t.ph) % F.一轮 - (F.一轮 - F.伸出 - F.停 - F.缩回), out = u < 0 ? 0 : u < F.伸出 ? ease(u / F.伸出) : u < F.伸出 + F.停 ? 1 : 1 - ease((u - F.伸出 - F.停) / F.缩回);
""")
R("t.shy = u > .27 && u < .42;","t.shy = u > -F.抖 && u < 0;")
# ---- 每局三个新食材 ----
cut("  const mine = FULL.filter(f => save.seen.includes(f.n)), far","  grow(3000);","""  S.gen = {y: 8 * M, lane: 2}; S.lanes = []; S.fresh = [];
  const N = BAL.新食材, last3 = save.recent && save.recent.length ? [...save.recent].sort((a, b) => a - b) : [N.没玩过时按几米算], low = clamp(last3[0], 35, 400), usual = Math.max(low, last3[Math.floor(last3.length / 2)]);
  const todo = [...FULL.filter(f => !save.seen.includes(f.n)).map(f => ({f, d: f.d, base: true})),
    ...Object.keys(SKINS).filter(q => !save.seen.includes(SKINS[q]) && save.seen.includes(FULL.find(f => f.s === q.slice(0, -2)).n)).map(q => ({f: special(FULL.find(f => f.s === q.slice(0, -2)), q.slice(-1)), d: skinD(q)}))].sort((a, b) => a.d - b.d);
  const big = q => (q.f.base || q.f) === BOSS;
  let first = null;
  for (const at of [low * rnd(...N.第一个), usual * rnd(...N.第二个), usual * rnd(...N.第三个)]) {
    const can = todo.filter(q => big(q) ? at >= q.d : q.d <= at * 1.8), next = can.find(q => q.base && !big(q)), small_ = todo.find(q => !big(q));
    // 家常的先来，再是皮肤；都太深了，就把最浅的那个提前放上来
    const pick = next && (can.length < 2 || Math.random() < .65) ? next : can[Math.floor(Math.random() * can.length)] || (first ? null : small_);
    if (pick) todo.splice(todo.indexOf(pick), 1);
    const q = pick || first; if (!q) continue; first = first || q; S.fresh.push({f: q.f, at: Math.max(12, at) * M});
  }
""")
R("  S.gen = {y: 8 * M, lane: 2}; S.lanes = []; S.fresh = null;\n  // 这一局唯一的新食材：放在他差不多够得到的地方\n","") if "S.fresh = null;\n  // 这一局唯一" in s else None
R("if (S.fresh && S.fresh.f === BOSS) S.gen.met = true;","if (S.fresh.some(q => q.f === BOSS)) S.gen.met = true;")
R("if (S.fresh && y >= S.fresh.at) {","if (S.fresh.length && y >= S.fresh[0].at) {")
R("thing({f: S.fresh.f, w: S.fresh.f.w, h: S.fresh.f.h}, s, y, 4); S.fresh = null;","const f = S.fresh.shift().f; thing({f, w: f.w, h: f.h}, s, y, 4);")
R("save.deep = Math.max(save.deep || 0, S.deepest / M);","save.deep = Math.max(save.deep || 0, S.deepest / M); save.recent = [...(save.recent || []), S.deepest / M].slice(-3);")
R("save.deep = 0; save.up = {};","save.deep = 0; save.recent = []; save.up = {};")
# ---- 啤酒杯立起来，锅底烧红 ----
R("thing({beer: true, w: 58, h: 34}, s, y);","thing({beer: true, w: 46, h: 54}, s, y);")
R("z: k === 'stein' ? .36 :","z: k === 'stein' ? .42 :"); R("sprite('stein', t.x, t.y + b, .36, Math.sin(t.ph) * .1);","sprite('stein', t.x, t.y + b, .42, Math.sin(t.ph) * .1);")
R("bits(t.x, t.y, 14, '#a9e4fa', 280); }","bits(t.x, t.y, 16, '#ffc21f', 300); bits(t.x, t.y, 8, '#c9f0ff', 280); }")
R("[-30, 26, 4][i]","[-32, 36, 4][i]")
R("  sprite('potb', t.x, t.y, k);\n","""  // 烧红的锅底：底下一团火光，忽明忽暗，偶尔蹦火星
  const fl = calm.matches ? 1 : .86 + .14 * Math.sin(S.t * 9 + t.ph) * Math.sin(S.t * 5.3), r = 58, h = g.createRadialGradient(t.x, t.y + 10, 6, t.x, t.y + 10, r); h.addColorStop(0, `rgba(255,60,10,${.95 * fl})`); h.addColorStop(.55, `rgba(255,84,20,${.55 * fl})`); h.addColorStop(1, 'rgba(255,90,20,0)');
  g.fillStyle = h; g.fillRect(t.x - r, t.y + 10 - r, r * 2, r * 2); sprite('potb', t.x, t.y, k);
  if (!calm.matches && Math.random() < .07) S.bits.push({x: t.x + rnd(-20, 20), y: t.y + 16, vx: rnd(-50, 50), vy: rnd(-90, -20), s: rnd(2, 4), life: .5, c: Math.random() < .5 ? '#ff5a14' : '#ffb03a'});
""")
import re as _r2
assert not _r2.search(r"netR|netLen|netCool|S\.cool|NET_",s),_r2.findall(r".{40}(?:netR|netLen|netCool|S\.cool|NET_).{20}",s)
