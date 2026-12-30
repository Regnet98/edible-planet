# 挖矿得分数和食材；金币只在餐厅赚。食材真的存下来，用一个少一个。收工页：木箱和木牌
for k in('k_board','k_boxb','k_boxf','k_book1','k_book2','u_fen'): ART[k]=uri(Image.open(k+'.png').convert('RGBA'),86)
R("if (save.pv !== 2) { save.pv = 2; save.best = 0; }","if (save.pv !== 3) { Object.assign(save, {pv: 3, best: 0, gold: 0, stock: {'pea||': 3, 'bacon||': 3, 'nur||': 2, 'kraut||': 2, 'gurke||': 2, 'pretzel||': 2}, cook: {}, rev: {}, met2: false}); }")
R("function launch() {","""// 分数：越贵的食材分越高，传说一律五百。食材按 样子|品级|编号 存
const points = f => f.body === 'b' ? 500 : 10 + 3 * (f.v || 1);
const skey = f => [(f.base || f).s, f.body || '', f.no || ''].join('|');
function unpack(k) { const [s, b, no] = k.split('|'), f0 = FULL.find(f => f.s === s), f = b ? special(f0, b) : f0; return no ? {...f, no: +no, v: legPrice(f.n, +no)} : f; }
function bank(list) { save.stock ??= {}; for (const f of list) { const k = skey(f); save.stock[k] = (save.stock[k] || 0) + 1; } store(); }
function launch() {""")
i=s.index("  const mul = c >= 5 ? 2 : c >= 3 ? 1.5 : 1, sum = "); j=s.index("\n",i); s=s[:i]+"  const mul = c >= 5 ? 2 : c >= 3 ? 1.5 : 1, sum = Math.round(hits.reduce((v, h) => v + points(h.f), 0) * mul);"+s[j:]
R("h.f = mint(h.f); S.rich = (S.rich || 0) + h.f.v; }","h.f = mint(h.f); }")
R("'+' + sum + (mul > 1 ?","'+' + sum + ' 分' + (mul > 1 ?")
R("bonus = perfect ? Math.round((S.coins - (S.rich || 0)) * PERFECT_RATE) : 0;","bonus = perfect ? Math.round(S.coins * PERFECT_RATE) : 0, deep_ = S.got.length ? Math.round(S.deepest / M) : 0; bank(S.got);")
i=s.index("    S.coins += bonus; S.stop = .12;"); j=s.index("    play('perfect', 1);\n",i); s=s[:i]+"    S.coins += bonus; S.stop = .06; S.shake = 22; S.pops = []; S.perf = {t: 0, bonus};\n    for (const c of ['#ff6a1f', '#ffc83a', '#fff6d8']) bits(W / 2, 650, 26, c, 620);\n"+s[j:]
R("  const sum = S.coins, record = sum > save.best && sum > 0;","  S.coins += deep_; const sum = S.coins, record = sum > save.best && sum > 0;")
R("const base = S.got.reduce((v, f) => v + f.v, 0)","const base = S.got.reduce((v, f) => v + points(f), 0)")
R("wait: perfect ? 1.35 : .3","wait: perfect ? 2.1 : .3")
R("['一网多兜', sum - bonus - base]","['深度', deep_], ['一网多兜', sum - bonus - base - deep_]")
R("'最好成绩 ' + save.best + '，')","'最好成绩 ' + save.best + ' 分，')")
R("Math.round(S.disp) + ' 金币'","Math.round(S.disp) + ' 分'")
# 数字后面跟一个“分”，不再是金币
R("coinDraw(-DW / 2 - 14, 0, 33); digits(n, 28, 0, 74);","digits(n, -27, 0, 74); pic('u_fen', DW / 2 + 9, 4, 92);")
R("for (const c of q.coins) { g.globalAlpha = Math.min(1, c.life * 3); coinDraw(c.x, c.y, c.r); } g.globalAlpha = 1;\n","for (const c of q.coins) { g.globalAlpha = Math.min(1, c.life * 3); spark(c.x, c.y, c.r * .95, c.ph + c.life * 3); } g.globalAlpha = 1;\n")
R("function drawShow() {","""function spark(x, y, r, a) {               // 数分数时蹦出来的小金星
  g.save(); g.translate(x, y); g.rotate(a); g.beginPath(); for (let i = 0; i < 10; i++) { const q = i % 2 ? r * .48 : r, b = i * Math.PI / 5; g.lineTo(Math.sin(b) * q, -Math.cos(b) * q); } g.closePath(); g.lineJoin = 'round'; g.strokeStyle = '#9a5208'; g.lineWidth = 2.4; g.stroke(); g.fillStyle = '#ffc52e'; g.fill(); g.fillStyle = 'rgba(255,250,214,.85)'; g.beginPath(); g.arc(-r * .22, -r * .26, r * .2, 0, 7); g.fill(); g.restore();
}
const perfC = document.createElement('canvas'), perfG = perfC.getContext('2d');
function drawPerfect(real) {                 // 完美！和最后的分数一样：砸下来、震一下、扫过一道光
  const p = S.perf; if (!p) return; const was = p.t; p.t += real; const u = p.t - .10, m = raw.u_t_perfect; if (u < 0 || !m) return; if (was < .19 && p.t >= .19) { S.shake = Math.max(S.shake, 20); play('thump', 1, {rate: .8}); }
  const slow = calm.matches, h = 132, w = h * m.width / m.height, beat = slow ? 1.1 : 1.1 + (u < .09 ? .8 * ease(u / .09) : .8 * Math.exp(-(u - .09) * 6) * Math.cos((u - .09) * 17)), hot = slow ? 0 : Math.exp(-u * 3), out = clamp((2.0 - u) * 4, 0, 1), Y = 292; if (out <= 0) { S.perf = null; return; }
  if (perfC.width !== m.width) { perfC.width = m.width; perfC.height = m.height; } perfG.globalCompositeOperation = 'source-over'; perfG.clearRect(0, 0, m.width, m.height); perfG.drawImage(m, 0, 0); perfG.globalCompositeOperation = 'source-atop'; if (!slow) { perfG.fillStyle = `rgba(255,252,226,${Math.min(.85, hot)})`; perfG.fillRect(0, 0, m.width, m.height); for (const t0 of [.25, 1.2]) { const v = (u - t0) / .5; if (v > 0 && v < 1) { const x = -60 + (m.width + 120) * v, b = perfG.createLinearGradient(x - 50, -18, x + 50, 18); b.addColorStop(0, 'rgba(255,255,244,0)'); b.addColorStop(.5, 'rgba(255,255,244,.95)'); b.addColorStop(1, 'rgba(255,255,244,0)'); perfG.fillStyle = b; perfG.fillRect(0, 0, m.width, m.height); } } }
  g.save(); g.globalAlpha = out; const r = 210 + 80 * hot, l = g.createRadialGradient(200, Y, 10, 200, Y, r); l.addColorStop(0, `rgba(255,240,170,${.5 + .45 * hot})`); l.addColorStop(.5, `rgba(255,214,110,${.24 + .2 * hot})`); l.addColorStop(1, 'rgba(255,200,90,0)'); g.fillStyle = l; g.fillRect(-20, Y - 300, W + 40, 600); const v = u / .42; if (v < 1 && !slow) { g.strokeStyle = `rgba(255,246,204,${.9 * (1 - v)})`; g.lineWidth = 14 * (1 - v); g.beginPath(); g.ellipse(200, Y, 110 + 190 * ease(v), 44 + 120 * ease(v), 0, 0, 7); g.stroke(); }
  const j = hot > .12 ? Math.sin(u * 95) * 6 * hot : 0; g.translate(200 + j, Y); g.rotate(-.04 + j * .006); g.scale(beat, beat); g.drawImage(perfC, -w / 2, -h / 2, w, h); g.restore(); if (u > .25) { g.globalAlpha = Math.min(1, (u - .25) * 5) * out; label('一个没漏，+' + p.bonus + ' 分', 200, Y + 82, 25); g.globalAlpha = 1; }
}
function drawShow() {""")
# 收工：网兜里的食材装进木箱，摆在土豆泥地上，下面是木牌
R("  g.save(); g.translate(0, q.net);\n  const sy","  const bx = q.stage === 'done' && q.open ? (q.box = calm.matches ? 1 : Math.min(1, (q.box || 0) + lastReal / .55)) : 0, be = ease(bx), by = 262 * (1 - be); if (bx && q.box0 !== 1 && bx >= 1) { q.box0 = 1; S.shake = 8; play('thump', .8, {rate: .75}); }\n  if (bx && raw.k_boxb) g.drawImage(raw.k_boxb, 46, 302 + by, 308, 90);\n  g.save(); g.translate(0, q.net - 98 * be); g.globalAlpha = 1 - be;\n  const sy")
R("  for (const b of q.body) {\n    const vs","  g.globalAlpha = 1;\n  for (const b of q.body) {\n    const vs")
R("  g.globalAlpha = .82; part('u_netfront', [-150, -36, 150, 248], sy); g.globalAlpha = 1; part('u_rimfront', [-150, -36, 150, 40]);\n  g.restore();","  g.globalAlpha = .82 * (1 - be); part('u_netfront', [-150, -36, 150, 248], sy); g.globalAlpha = 1 - be; part('u_rimfront', [-150, -36, 150, 40]); g.globalAlpha = 1;\n  g.restore(); if (bx && raw.k_boxf) { g.fillStyle = `rgba(80,40,10,${.28 * be})`; g.beginPath(); g.ellipse(208, 452 + by, 166, 12, 0, 0, 7); g.fill(); g.drawImage(raw.k_boxf, 40, 342 + by, 320, 112); label('食材 ×' + q.items.length, 201, 399 + by, 15, '#4a2416', 'rgba(0,0,0,0)'); }")
R("(S.mode === 'menu' ? -260 : -GROUND)","(S.mode === 'menu' ? -260 : S.show && S.show.open ? S.cam + (-416 - S.cam) * Math.min(1, real * 5) : -GROUND)")
R("function draw(real) {","let lastReal = 0;\nfunction draw(real) {\n  lastReal = real;")
R("  if (SH) drawShop(real); if (TR) drawTrip(real);","  drawPerfect(real);\n  if (SH) drawShop(real); if (TR) drawTrip(real); if (LV) drawLeave(real);")
R("cv.style.cursor = B || SH ?","cv.style.cursor = B || SH || LV ?")
# 木牌：标题、说明、按钮
i=s.index("#panel.sheet{background:none;padding:32px 34px 8px"); j=s.index("@media (prefers-reduced-motion:reduce){#go{transition:none}}",i)
s=s[:i]+"""#stage{container-type:size}
#panel.sheet{background:none;inset:auto 0 0;top:auto;height:36.5cqh;max-height:none;padding:4.6cqh 9cqw 0;gap:0;justify-content:flex-start;isolation:isolate;overflow:visible;color:#fff1cf}
#panel.sheet::before{content:"";position:absolute;left:4cqw;right:4cqw;top:0;height:27cqh;z-index:-1;background:var(--board) center top/100% 100% no-repeat;filter:drop-shadow(0 5px 5px #5a220855)}
#panel.sheet h1{font-size:4.1cqh;line-height:5.2cqh;text-shadow:0 2px 0 #4a200a,0 0 6px #4a200a}
#panel.sheet p{font-size:2.35cqh;line-height:4.5cqh;margin:.9cqh 0 0;text-shadow:0 1.5px 0 #4a200a,0 0 5px #4a200acc}
#panel.sheet #row{position:absolute;left:0;right:0;top:21.6cqh;justify-content:center;gap:2cqw}
#panel.sheet #go,#panel.sheet #home:not([hidden])+#go{height:10cqh;width:44cqw;font-size:3.5cqh}
#panel.sheet #home{width:37cqw;height:10.2cqh;font-size:2.8cqh;padding:1.4cqh 0 0 13cqw}
#panel.sheet #book{position:absolute;right:auto;left:2.5cqw;top:-62cqh;width:27cqw;height:5.9cqh;min-height:0;font-size:2.3cqh;padding:0 0 1.2cqh 8.4cqw}
#panel.sheet details{position:absolute;bottom:0;left:50%;translate:-50% 0;max-height:60cqh;overflow:auto;color:#4a1424}#panel.sheet details[open]{background:#fffaf0f2;border-radius:16px;padding:0 14px 10px;z-index:3}
#panel.sheet summary{min-height:3.6cqh;font-size:1.9cqh}
"""+s[j:]
R("document.documentElement.style.setProperty('--homeb',","document.documentElement.style.setProperty('--board', 'url(' + ART.k_board + ')'); document.documentElement.style.setProperty('--homeb',")

R("play('cash', 1.1); play('thump', .9, {rate: .75});","play('tada', .9); play('thump', .9, {rate: .75});")
R("sum ? record ? '新纪录！' : '收工！' : ","sum ? '收工！' : ")
