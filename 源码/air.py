# 点一下出网、尾巴走钻头的路、叉子变慢、玻璃杯啤酒、烧红的锅、每局三个新食材
def cut(a,b,new): # 从 a 开始到 b 之前，整段换掉
    global s
    assert s.count(a)==1,a; i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[j:]
for k,(n,b) in dict(stein=('o_beer',(-66,-84,156,164)),potb=('o_potr',(-96,-56,192,116))).items(): ART[k]=uri(small(n)); SPR[k]=[k,'',*b]
# ---- 点一下出网：平时看不见网，点哪网就在哪闪一下，马上变淡消失 ----
R("const NET_TIME = .5;\n","")
cut("// 手指会挡住网，所以触屏时网画在手指上方","let ptr = ","const at = e => { const r = cv.getBoundingClientRect(); return [(e.clientX - r.left) / r.width * W, (e.clientY - r.top) / r.height * H]; };\n")
R("// 网现在在哪，不挥的时候也一直显示","// 手现在在哪")
R("ptr = [clamp(x, 0, W), clamp(y, 0, H)];","ptr = [clamp(x, 0, W), clamp(y, 0, H)]; ptr.touch = e.pointerType === 'touch';")
cut("cv.addEventListener('pointerdown', e => {\n  if (S.mode !== 'air'","addEventListener('keydown'","""cv.addEventListener('pointerdown', e => {
  if (S.mode !== 'air' || S.cool > 0) return;
  const [x, y] = at(e), hits = [];
  for (const a of S.air) if (a.state === 'fly' && a.t > .1 && Math.hypot(a.x - x, a.y - y) < stat('netR') + (a.f.w + a.f.h) / 5) { hits.push(a); bits(a.x, a.y, 5); }
  hits.sort((a, b) => a.f.v - b.f.v).forEach((a, i) => i < 8 && play('pop', .6, {rate: step(i), at: i * .03}));
  play('swing', .8, {rate: 1.2}); S.nets.push({x, y, t: 0}); closeNet(x, y, hits);
});
""")
R("// 挥网：按下开始，划出去的长度和时间都有限，松手就收网\n","")
cut("function closeNet() {","  const mul = c >= 5","""function closeNet(x, y, hits) {
  const c = hits.length; S.cool = stat('netCool');
  if (!c) { beep(180, .12, 'sine', .05, 90); return pop(x, y - 20, '空网'); }
""")
R("n.hits.reduce(","hits.reduce(")
R("  for (const h of n.hits) {\n    h.state","  for (const h of hits) {\n    h.state")
R("'等它们聚拢，按住划一网！'","'等它们聚拢，点一下就是一网！'")
R("const LIFE = 2.7; ","const life = () => stat('hang'); ")
s=s.replace("LIFE * .8","life() * .8").replace("a.t / LIFE","a.t / life()")
cut("  const n = S.net;\n  if (n) {","  for (const a of S.air) if (a.state === 'bag')","")
R("&& !S.net && ","&& ")
R("waves: [], net: null, cool: 0,","waves: [], nets: [], cool: 0,")
cut("      const trail = (pts, alpha) => {","    // 袋子：掉进去一个就弹一下","""      for (const n of S.nets) {              // 网：弹出来，马上变淡
        n.t += real; const u = n.t / BAL.出网.几秒消失, k = calm.matches ? 1 : 1 + .22 * Math.exp(-n.t * 38), D = stat('netR') * 84 / 33 * k; if (u >= 1 || !raw.u_hoop) continue;
        g.globalAlpha = Math.min(1, (1 - u) * 1.35); g.drawImage(raw.u_hoop, n.x - D / 2, n.y - D / 2, D, D); g.globalAlpha = 1;
      }
      S.nets = S.nets.filter(n => n.t < BAL.出网.几秒消失);
      if (!ptr.touch) { const [x, y] = ptr; g.globalAlpha = S.cool > 0 ? .4 : 1; g.fillStyle = '#4a1424'; g.beginPath(); g.arc(x, y, 6.5, 0, 7); g.fill(); g.fillStyle = '#fffaf0'; g.beginPath(); g.arc(x, y, 4, 0, 7); g.fill(); g.globalAlpha = 1; }   // 鼠标在哪：一个小点
    }
""")
R("出来：等食材聚成一团，按住划一网，一个不漏有奖励","出来：食材聚成一团时点一下，一网兜住，不漏有奖"); R("挥网要用鼠标或手指</p>","出网要用鼠标或手指点</p>")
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
assert "S.net" not in s.replace("S.nets",""),"还有旧的挥网"
assert "netLen" not in s
# ---- 每 200 米换一层 ----
R("const ZONE = 300 * M","const ZONE = BAL.地层.每几米 * M"); R("g.fillText(z * 300 + ' 米'","g.fillText(z * BAL.地层.每几米 + ' 米'"); R("if (m % 300 === 0) continue;","if (m % BAL.地层.每几米 === 0) continue;")
