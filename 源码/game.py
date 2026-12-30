import json,base64,io,math,re
from PIL import Image, ImageFilter, ImageChops
import faces as F, taste as T, art2 as A
import hashlib,os
def uri(im,q=84): # 压过的图存在 .cache 里，没改过就直接用
    os.makedirs('.cache',exist_ok=True); p='.cache/'+hashlib.sha1(f'{im.mode}{im.size}{q}'.encode()+im.tobytes()).hexdigest()+'.webp'
    if not os.path.exists(p): b=io.BytesIO(); im.save(b,'WEBP',quality=q,method=6); open(p,'wb').write(b.getvalue())
    return 'data:image/webp;base64,'+base64.b64encode(open(p,'rb').read()).decode()
def small(n,k=2): i=Image.open(n+'.png').convert('RGBA'); return i.resize((round(i.width*k/4),round(i.height*k/4)),Image.LANCZOS)
def halo(im,r,c=(255,248,232)): # 奶油色柔边
    p=Image.new('RGBA',(im.width+r*4,im.height+r*4)); p.paste(im,(r*2,r*2)); a=p.split()[3].filter(ImageFilter.MaxFilter(r*2+1)).filter(ImageFilter.GaussianBlur(1)); b=Image.new('RGBA',p.size,c+(0,)); b.putalpha(a); b.alpha_composite(p); return b
ART,FACE,SPR={}, {}, {}
F.lem=lambda *a:''
df='<defs><filter id="b2" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="2"/></filter></defs>'
for n,(im,box,f,q) in F.CAST.items():
    ART[n]=uri(small(im)); ART[n+'?']=uri(small(im+'_sil'),80); SPR[n+'-dark']=[n+'?','',*box]
    FACE[n+'-watch']=df+re.sub(r'(\d\.\d\d)\d+',r'\1',F.watch(n)); FACE[n+'-peek']=df+re.sub(r'(\d\.\d\d)\d+',r'\1',F.watch(n,True)); SPR[n+'-darkwatch']=[n+'?',n+'-peek',*box]
    SPR[n+'-watch']=['schnitzel-idle' if n=='schnitzel' else n,n+'-watch',*box]
    for st in('sleep','shock','idle')+(('glare',) if n in('thu','nur') else ()):
        s=f(st); a=n
        if n=='schnitzel': # 柠檬片直接贴进图里
            b=small(im); L=small('f_lemon')
            for x,y,z,r in dict(sleep=[(-27,-14,.84,14),(30,-16,.84,40)],shock=[(66,-56,.8,14)],idle=[(32,-20,1.02,14)])[st]:
                l=L.resize((round(L.width*z),)*2,Image.LANCZOS).rotate(-r,Image.BICUBIC,expand=True); px,py=round((x-box[0])*2-l.width/2),round((y-box[1])*2-l.height/2); t=Image.new('RGBA',b.size); t.paste(l,(px,py)); b=Image.alpha_composite(b,t)
            a=f'schnitzel-{st}'; ART[a]=uri(b)
        s=re.sub(r'(\d\.\d\d)\d+',r'\1',s); FACE[f'{n}-{st}']=df+s; SPR[f'{n}-{st}']=[a,f'{n}-{st}',*box]
r=8; c=halo(small('chef'),r); ART['chef']=uri(c); FACE['chef']=df+F.chef(); SPR['chef']=['chef','chef',-84-r,-128-r,168+2*r,228+2*r]
ART['chefin']=uri(small('chef')); SPR['chefin']=['chefin','chef',-84,-128,168,228]   # 没有白边的，钻在土里用
ART['stein']=uri(small('o_stein')); SPR['stein']=['stein','',*F.OB['o_stein']]; ART['bag']=uri(small('bag')); SPR['bag']=['bag','',-80,-62,160,124]
_m=Image.open('mash_tile.jpg'); _w=_m.width; Image.blend(_m,Image.new('RGB',_m.size,(255,243,220)),.36).save('mash_soft.jpg',quality=86)
ART['mash']='data:image/jpeg;base64,'+base64.b64encode(open('mash_soft.jpg','rb').read()).decode()
s=open('src.html').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
i=s.index("  {n: '豌豆'"); j=s.index("function sprite(key")
s=s[:i]+"""  {n: '豌豆', s: 'pea', k: .30, w: 26, h: 26, v: 5, d: 0},
  {n: '培根', s: 'bacon', k: .26, w: 52, h: 24, v: 10, d: 0},
  {n: '纽伦堡香肠', s: 'nur', k: .36, w: 42, h: 20, v: 15, d: 4},
  {n: '图林根香肠', s: 'thu', k: .29, w: 66, h: 26, v: 20, d: 8},
  {n: '扭结面包', s: 'pretzel', k: .25, w: 54, h: 40, v: 35, d: 24},
  {n: '肉排', s: 'schnitzel', k: .30, w: 62, h: 38, v: 50, d: 40},
  {n: '黑森林蛋糕', s: 'cake', k: .28, w: 46, h: 58, v: 90, d: 56},
];
const BOSS = {n: '巨型猪肘', s: 'knuckle', k: .50, w: 108, h: 124, v: 300, d: MAX_M};
const NUR = FOODS[2], THU = FOODS[3];

// 图是用代码渲染的，表情是矢量图，开始时合成好，画起来才快
const ART = /*ART*/, FACE = /*FACE*/, SPR = /*SPR*/, img = {};
const open_ = src => new Promise(done => { const im = new Image(); im.onload = () => done(im); im.onerror = () => done(null); im.src = src; });
const load = (async () => {
  const art = Object.fromEntries(await Promise.all(Object.entries(ART).map(async ([k, v]) => [k, await open_(v)])));
  img.mash = {c: art.mash};
  await Promise.all(Object.entries(SPR).map(async ([key, [a, face, x, y, w, h]]) => {
    const Z = 2, pad = 34, c = document.createElement('canvas'), q = c.getContext('2d');
    c.width = (w + pad * 2) * Z; c.height = (h + pad * 2) * Z;
    if (art[a]) { q.shadowColor = 'rgba(90,40,18,.55)'; q.shadowBlur = 22; q.shadowOffsetX = 10; q.shadowOffsetY = 22; q.drawImage(art[a], pad * Z, pad * Z, w * Z, h * Z); q.shadowColor = 'transparent'; }
    const f = face && await open_('data:image/svg+xml;charset=utf-8,' + encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" width="${w * Z}" height="${h * Z}" viewBox="${x} ${y} ${w} ${h}">${FACE[face]}</svg>`));
    if (f) q.drawImage(f, pad * Z, pad * Z, w * Z, h * Z);
    img[key] = {c, x: x - pad, y: y - pad, w: w + pad * 2, h: h + pad * 2};
  }));
})();
const QM = """+json.dumps({n:v[3] for n,v in F.CAST.items()})+""";       // 剪影上问号的位置
const EYES = """+json.dumps(F.EYES)+""";   // 眼白的位置和大小，眼珠实时画
"""+s[j:]
R("const food = (f, mood, x, y, a = 0, z = 1, sx = 1, sy = 1) => sprite(f.s + '-' + (known(f) ? mood : 'dark'), x, y, f.k * z, a, sx, sy);","""function food(f, mood, x, y, a = 0, z = 1, sx = 1, sy = 1) {
  const k = f.k * z;
  if (known(f)) return sprite(f.s + '-' + mood, x, y, k, a, sx, sy);
  sprite(f.s + '-dark', x, y, k, a, sx, sy);
  g.save(); g.translate(x, y); g.rotate(a); g.fillStyle = '#ffe9d0'; g.font = '800 15px system-ui,sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle';
  g.fillText('?', QM[f.s][0] * k, (QM[f.s][1] - 16) * k); g.restore();
}
function peek(t, a, sx, sy) {             // 睁眼盯着小厨师，眼珠跟着他转
  const f = t.f, k = f.k, tx = t.x + (t.fear || 0); sprite(f.s + (known(f) ? '-watch' : '-darkwatch'), tx, t.y, k, a, sx, sy);
  g.save(); g.translate(tx, t.y); g.rotate(a); g.scale(k * sx, k * sy);
  for (const [x, y, rx, ry] of EYES[f.s]) {
    const c = Math.cos(a), s = Math.sin(a), wx = S.x - t.x - (x * c - y * s) * k, wy = S.y - t.y - (x * s + y * c) * k, d = Math.hypot(wx, wy) || 1;
    const lx = (wx * c + wy * s) / d, ly = (-wx * s + wy * c) / d, q = Math.min(rx, ry) * .40, px = x + lx * rx * .46, py = y + ly * ry * .46;
    g.fillStyle = '#33100c'; g.beginPath(); g.ellipse(px, py, q, q * 1.1, 0, 0, 7); g.fill();
    g.fillStyle = '#fff'; g.beginPath(); g.arc(px - q * .3, py - q * .4, q * .32, 0, 7); g.fill();
  }
  g.restore();
}
// 图林根和纽伦堡：挨得近就互相瞪。返回对方在左(-1)还是右(1)，没有就是 0
function foe(o, list, far = 118) {
  if (o.f !== NUR && o.f !== THU || !known(NUR) || !known(THU)) return 0;
  const want = o.f === NUR ? THU : NUR; let best = null, bd = far;
  for (const q of list) if (q.f === want && !q.gone) { const d = Math.hypot(q.x - o.x, q.y - o.y); if (d < bd) { bd = d; best = q; } }
  o.rival = best; return best ? (best.x >= o.x ? 1 : -1) : 0;
}
function sparks(list) {                    // 两根香肠中间噼里啪啦的火花
  for (const o of list) if (o.f === NUR && o.rival) {
    const r = o.rival, mx = (o.x + r.x) / 2, my = (o.y + r.y) / 2, t = calm.matches ? 0 : Math.floor(S.t * 14);
    g.lineJoin = 'round';
    for (const [c, w] of [['#6a2412', 5], ['#ffd24a', 2.4]]) {
      g.strokeStyle = c; g.lineWidth = w; g.beginPath();
      for (let i = -2; i <= 2; i++) { const px = mx + ((i + t) % 2 ? 5 : -5), py = my - 8 + i * 5; i === -2 ? g.moveTo(px, py) : g.lineTo(px, py); }
      g.stroke();
    }
  }
}""")
R("'dig-v1'","'dig-v2'",2)
R("    for (const s of slots.slice(0, n)) {","""    // 时不时让两种香肠做邻居，好戏就来了
    if (m > 8 && Math.random() < .2) {
      const near = [0, 1, 2, 3].filter(i => i !== lane && i + 1 !== lane), i = near[Math.floor(Math.random() * near.length)], swap = Math.random() < .5;
      [i, i + 1].forEach((s, j) => { const f = (j === 1) === swap ? THU : NUR, cx = 40 + s * 80; S.things.push({f, x: cx, x0: cx, y: y + rnd(-8, 8), w: f.w, h: f.h, move: 0, ph: 0}); });
      y += (118 - 14 * k) / dense; continue;
    }
    for (const s of slots.slice(0, n)) {""")
s=s.replace("'#a9dcf0'","'#fff3d8'")
R("上来：见到食材就钩，冰块别碰","上来：见到食材就钩，啤酒杯别碰")
R("w: 62, h: 30, move: 0, ph: 0}","w: 62, h: 34, move: 0, ph: 0}")
R("g.fillStyle = '#bfe6ef'; g.fillRect(-20, c - 20, W + 40, Math.max(0, -c + 40));","const sky = g.createLinearGradient(0, c, 0, Math.max(c + 1, 0)); sky.addColorStop(0, '#8fcbe0'); sky.addColorStop(1, '#f3efdc'); g.fillStyle = sky; g.fillRect(-20, c - 20, W + 40, Math.max(0, -c + 40));")
i=s.index("  if (img.mash) for (let y"); j=s.index("  const deep = clamp(")
s=s[:i]+"""  if (img.mash) {
    g.save();
    if (c < 40) {                          // 地表是一坨一坨的，土豆泥纹路一直铺到边上
      const hump = d => { g.beginPath(); for (let x = -10, i = 0; x < W + 40; x += 34, i++) { const q = 22 + (i % 3) * 3; g.moveTo(x + q, 8 + d); g.arc(x, 8 + d, q, 0, 7); } g.rect(-30, 8 + d, W + 60, c + H + 40); };
      g.fillStyle = '#b98a62'; hump(-5); g.fill(); g.fillStyle = '#fffaf0'; hump(-3); g.fill(); hump(2); g.clip();
    }
    for (let y = Math.floor((c - 20) / 696) * 696; y < c + H + 20; y += 696) if (y >= -696) g.drawImage(img.mash.c, -4, y, W + 8, 697);
    g.restore();
  }
"""+s[j:]
R("rgba(150,70,20,${deep * .28})","rgba(120,56,24,${deep * .30})")
i=s.index("  for (const [col, dr, dy] of [['#fff3c4'"); j=s.index("  if (under) {\n    for (const t of S.things)")
s=s[:i]+"""  // 勺子挖过的槽：槽底还是土豆泥，只在低处积一小汪一小汪肉汁
  g.lineCap = g.lineJoin = 'round';
  const track = (col, w, dx, dy, a = 1, pick = null) => {
    g.globalAlpha = a; g.strokeStyle = col; g.lineWidth = w; g.beginPath(); let on = false;
    for (let i = 0; i < seen.length; i++) {
      const p = seen[i], q = seen[i - 1];
      if (pick && !pick(p) || q && Math.hypot(p.x - q.x, p.y - q.y) > 60) { on = false; if (pick) continue; }
      on ? g.lineTo(p.x + dx, p.y + dy) : (g.moveTo(p.x + dx, p.y + dy), g.lineTo(p.x + dx, p.y + dy + .1)); on = true;
    }
    g.stroke(); g.globalAlpha = 1;
  };
  track('#a8754e', 50, 2, 3, .35); track('#fffaf0', 46, 0, 0); track('#a26a45', 37, 0, 0); track('#d3a176', 32, 2, 2.5); track('#ecc9a0', 25, 4, 4.5);
  const wet = p => p.wet && S.t - p.t > .12;
  track('#8a4218', 15, 2, 4, 1, wet); track('#b9621f', 12, 2.6, 4.8, 1, wet); track('#e0943f', 4, 5, 6.5, .75, wet); track('#fff0d4', 1.8, -1.5, 1.5, .8, wet);
"""+s[j:]
R("len: rnd(16, 34)}","len: rnd(16, 34), wet: Math.sin(i * .3) > .25}")
R("sprite('ice', t.x, t.y, .33); continue;","sprite('stein', t.x, t.y, .34, Math.sin(t.y) * .2, t.y % 2 < 1 ? 1 : -1); continue;")
R("      food(t.f, 'sleep', t.x, t.y, Math.sin(t.y) * .14, 1, 1 - br, 1 + br);\n      if (known(t.f)) {","""      const near = Math.hypot(t.x - S.x, t.y - S.y) - Math.max(t.w, t.h) / 2;
      if (!t.awake && near < WAKE) { t.awake = true; t.woke = S.t; } else if (t.awake && near > WAKE + 70) t.awake = false;
      if (t.awake) {                       // 惊醒时弹一下，然后一直盯着
        const w = calm.matches ? 0 : boing(.7 - (S.t - t.woke)); t.fear = calm.matches ? 0 : Math.sin(S.t * 58 + t.x0) * clamp(1.5 - near / 80, .25, 1.3); peek(t, Math.sin(t.y) * .14, 1 - w, 1 + w); continue;
      }
      const vs = foe(t, S.things);
      food(t.f, vs ? 'glare' : 'sleep', t.x + (vs && !calm.matches ? Math.sin(S.t * 40) * .7 : 0), t.y, vs ? 0 : Math.sin(t.y) * .14, 1, (1 - br) * (vs || 1), 1 + br);
      if (known(t.f) && !vs) {""")
# z 字
R("sprite('zzz', t.x + t.w * .42 + q * 5, t.y - t.h * .5 - 4 - q * 12, .42); g.globalAlpha = 1;","""g.font = '900 12px system-ui,sans-serif'; g.textAlign = 'center'; g.lineWidth = 3; g.strokeStyle = '#fff6e2'; g.fillStyle = '#7a3a20';
        g.strokeText('z', t.x + t.w * .42 + q * 6, t.y - t.h * .5 - 6 - q * 13); g.fillText('z', t.x + t.w * .42 + q * 6, t.y - t.h * .5 - 6 - q * 13); g.globalAlpha = 1;""")
R("    g.strokeStyle = '#3d1a10'; g.lineWidth = 2.5; g.beginPath(); g.moveTo(S.x, S.y);\n    for (const p of S.tail) g.lineTo(p.x, p.y);\n    g.stroke();","""    sparks(S.things.filter(t => !t.gone && t.y > c - 60 && t.y < c + H + 60));
    for (const [col, wd] of [['#5a2814', 4], ['#e0b070', 2]]) { g.strokeStyle = col; g.lineWidth = wd; g.lineJoin = 'round'; g.beginPath(); g.moveTo(S.x, S.y); for (const p of S.tail) g.lineTo(p.x, p.y); g.stroke(); }""")
R("const q = boing(p.pop); food(p.f, 'shock', p.x, p.y, clamp((p.x - p.px) * .09, -.5, .5), 1.08, 1 + q, 1 - q); }","const q = boing(p.pop), vs = p.pop > 0 ? 0 : foe(p, S.tail, 84); food(p.f, vs ? 'glare' : 'shock', p.x, p.y, clamp((p.x - p.px) * .09, -.5, .5), 1.08, (1 + q) * (vs || 1), 1 - q); }\n    sparks(S.tail.filter(p => p.pop <= 0));")
R("sprite('drill', 0, 16, .36); g.restore();","sprite('chef', 0, 20, .35); g.restore();")
R("known_ = a.state === 'bag' ? 'meh' : 'shock';","known_ = a.state === 'bag' ? 'idle' : 'shock';")
R("food(a.f, 'meh', W / 2","food(a.f, vs[i] ? 'glare' : 'idle', W / 2")
R("+ S.bagHit * 5, (i - (l.length - 1) / 2) * .16, .95));","+ S.bagHit * 5, (i - (l.length - 1) / 2) * .16, .95, vs[i] || 1));")
R("    inBag.slice(-3).forEach(","    const top = inBag.slice(-3), vs = top.map((a, i) => known(NUR) && known(THU) && (a.f === NUR || a.f === THU) ? (top.findIndex(b => b.f === (a.f === NUR ? THU : NUR)) + 1 || 0) && Math.sign(top.findIndex(b => b.f === (a.f === NUR ? THU : NUR)) - i) : 0);\n    top.forEach(")
R("sprite('bag', W / 2, 668, .72, 0, 1 + k, 1 - k);","sprite('bag', W / 2, 670, .72, 0, 1 + k, 1 - k);")
R("background:#e9c468;","background:#d9b48a;"); R("background:#f8dd8c;overflow","background:#f4e0c0;overflow"); R("background:#f8dd8ceb","background:#f9ead2ee")
s=re.sub(r"'data:image/svg\+xml;charset=utf-8,' \+ encodeURIComponent\(`<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"\$\{w \* z\}.*","",s)
# ---- 尾巴：慢半拍地跟，前后排开，不抱团 ----
i=s.index("function moveTail(dt, up) {"); j=s.index("function dig(dt) {")
s=s[:i]+"""const WAKE = 120;                         // 钻头离多近，食材会醒
function moveTail(dt, moved) {
  // 每一节只追前一节，慢慢追；前后必须隔开，最多歪到一定角度
  const n = S.tail.length, pack = clamp(9 / n, .72, 1), rate = 1.6 + 9 * +$('tail').value, half = f => f.h * .54 + f.w * .13;
  let ax = S.x, ay = S.y, gap = 38;
  for (const p of S.tail) {
    const len = (gap + half(p.f)) * pack + 3, side = len * .6;
    p.y += moved;                          // 整串跟着钻头一起升降
    p.x += (ax - p.x) * (1 - Math.exp(-dt * rate));
    p.x = clamp(clamp(p.x, ax - side, ax + side), p.f.w / 2, W - p.f.w / 2);
    const dx = clamp(p.x - ax, -side, side), ty = ay + Math.sqrt(len * len - dx * dx);
    p.y += (ty - p.y) * (1 - Math.exp(-dt * 11));
    p.tilt += (clamp(-dx / len, -.6, .6) * .8 - p.tilt) * (1 - Math.exp(-dt * 7));
    p.safe -= dt; p.pop -= dt; ax = p.x; ay = p.y; gap = half(p.f);
  }
}

"""+s[j:]
R("S.tail.push({f: t.f, x: t.x, y: t.y, px: t.x, py: t.y, safe: .5, pop: .7});","S.tail.unshift({f: t.f, x: t.x, y: t.y, tilt: 0, safe: .5, pop: .7});   // 新抓的排在最前面，后面的顺次往下让")
R("  S.y += (down ? 1 : -1) * S.speed * dt;","  const moved = (down ? 1 : -1) * S.speed * dt; S.y += moved;")
R("moveTail(dt, !down);","moveTail(dt, moved);")
R("if (S.tail.length) drop(S.tail.length - 1);","if (S.tail.length) drop(0);")
R("const all = S.tail.reverse(), n","const all = S.tail, n")
R("clamp((p.x - p.px) * .09, -.5, .5)","p.tilt")
R('      <label>食材密度','      <label>尾巴灵敏度 <input id="tail" type="range" min="0" max="1" step="0.05" value="0.45"></label>\n      <label>食材密度')
exec(open('show.py').read())
exec(open('skin.py').read())
for k,v in(('ART',ART),('FACE',FACE),('SPR',SPR)): R(f'/*{k}*/',json.dumps(v,ensure_ascii=False).replace('</','<\\/'))
open('game.html','w').write(s); print(len(s)//1024,'KB')
