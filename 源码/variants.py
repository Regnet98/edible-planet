# 特殊食材：身体（换色 / 加长）× 脸（墨镜 / 花痴 / 委屈 / 暴躁），用到时才合成
import moods as MD
SPB={}
XB=json.load(open('boxes.json'))
for n,(im,box,f,q) in F.CAST.items():
  for t in 'cbx':
    if not os.path.exists(f'{im}_{t}.png'): continue
    bx=XB[im+'_x'] if t=='x' else XB.get(im+'_'+t,box) if t=='b' else box; b0=small(f'{im}_{t}'); ART[f'{n}_{t}']=uri(b0,82); SPB[f'{n}_{t}']=dict(a=f'{n}_{t}',box=list(bx),d=[0,0])
    if n=='schnitzel':
        for st,L in dict(sleep=[(-27,-14,.84,14),(30,-16,.84,40)],shock=[(66,-56,.8,14)],idle=[(32,-20,1.02,14)]).items():
            b=b0; l0=small('f_lemon')
            for x,y,z,r in L: l=l0.resize((round(l0.width*z),)*2,Image.LANCZOS).rotate(-r,Image.BICUBIC,expand=True); w=Image.new('RGBA',b.size); w.paste(l,(round((x-bx[0])*2-l.width/2),round((y-bx[1])*2-l.height/2))); b=Image.alpha_composite(b,w)
            ART[f'schnitzel_{t}-{st}']=uri(b,82)
for k,(im,box,d) in MD.BOX2.items(): ART[k]=uri(small(im)); ART[k+'?']=uri(small(im+'_sil'),80); SPB[k]=dict(a=k,box=box,d=[-d[0],-d[1]],sil=1)
for n in MD.MO:
    for m,fn in MD.MOODS.items():
        for st in('sleep','idle','shock','watch'):
            if m in('cool','love') and st=='watch': continue
            FACE[f'{n}-{m}-{st}']=df+re.sub(r'(\d\.\d\d)\d+',r'\1',fn(n,st))
R("const open_ = src","const BODY = "+json.dumps(SPB)+";\nconst open_ = src")
# 合成一张图的步骤单独拿出来，平时的和特殊的共用
i=s.index("  await Promise.all(Object.entries(SPR).map("); j=s.index("})();\nconst QM",i)
s=s[:i]+"""  await Promise.all(Object.keys(SPR).map(k => cook(k, art)));
"""+s[j:]
R("const load = (async () => {","""async function cook(key, art) {
  const [a, face, x, y, w, h, d = [0, 0]] = SPR[key], Z = 2, pad = 34, c = document.createElement('canvas'), q = c.getContext('2d');
  c.width = (w + pad * 2) * Z; c.height = (h + pad * 2) * Z;
  if (art[a]) { q.shadowColor = 'rgba(90,40,18,.55)'; q.shadowBlur = 22; q.shadowOffsetX = 10; q.shadowOffsetY = 22; q.drawImage(art[a], pad * Z, pad * Z, w * Z, h * Z); q.shadowColor = 'transparent'; }
  const f = face && await open_('data:image/svg+xml;charset=utf-8,' + encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" width="${c.width}" height="${c.height}" viewBox="${x - pad} ${y - pad} ${w + pad * 2} ${h + pad * 2}">${FACE[face]}</svg>`));
  if (f) q.drawImage(f, 0, 0);
  img[key] = {c, x: x - pad + d[0], y: y - pad + d[1], w: w + pad * 2, h: h + pad * 2};
}
const load = (async () => {""")
R("function sprite(key, x, y, k","""// 皮肤：c 换颜色、l 加长，各算一个新物种，有自己的名字，没抓过就是黑影
const SKINS = {pea_c: '黄豌豆', bacon_c: '粉培根', nur_c: '慕尼黑白香肠', thu_c: '血肠', pretzel_c: '巧克力扭结', schnitzel_c: '辣味肉排', cake_c: '草莓蛋糕', bacon_l: '加长培根', nur_l: '加长纽伦堡', thu_l: '加长图林根', cake_l: '双层蛋糕', knuckle_c: '黄金猪肘'};
const ALL = [...FOODS, BOSS].map(f => f.n).concat(Object.values(SKINS));   // 图鉴
// 表情：墨镜、花痴、委屈、暴躁，随机出现，不算新物种
const SKIN = .18, MOOD = .13, MOODS = ['cool', 'love', 'cry', 'mad'], made = new Map();
function special(f, body = '', mood = '') {
  const bk = f.s + '_' + body, B = BODY[bk]; if (body && !B) body = '';
  const s = f.s + (body && '_' + body) + (mood && '~' + mood);
  if (made.has(s) || s === f.s) return made.get(s) || f;
  const base = SPR[f.s + '-idle'], box = body ? B.box : base.slice(2, 6), d = body ? B.d : [0, 0], long = body === 'l', tall = f.s === 'cake';
  const o = {...f, s, n: body ? SKINS[bk] : f.n, body, mood, base: f, k: f.k * (long ? .86 : 1), w: f.w * (long && !tall ? 1.36 : 1), h: f.h * (long && tall ? 1.12 : 1), v: f.v * (body ? 2 : 1) * (mood === 'cool' ? 3 : mood ? 2 : 1)};
  made.set(s, o); EYES[s] = mood === 'cool' || mood === 'love' ? [] : EYES[f.s].map(([x, y, a, b, r]) => [x + d[0], y + d[1], a, b, r]); QM[s] = [QM[f.s][0] + d[0], QM[f.s][1] + d[1]];
  const lemon = f.s === 'schnitzel', skin = (st, m) => lemon && (m || st !== 'watch') ? (body ? 'schnitzel_c-' : 'schnitzel-') + (st === 'watch' ? 'idle' : st) : lemon ? body ? 'schnitzel_c-idle' : 'schnitzel-idle' : body ? B.a : f.s;
  for (const st of ['sleep', 'idle', 'shock', 'watch']) {
    const calmly = st === 'watch' && (mood === 'cool' || mood === 'love');
    SPR[s + '-' + st] = [skin(st, mood), mood ? f.s + '-' + mood + '-' + (calmly ? 'idle' : st) : f.s + '-' + st, ...box, d];
  }
  SPR[s + '-dark'] = [long ? bk + '?' : f.s + '?', '', ...box, d]; SPR[s + '-darkwatch'] = [long ? bk + '?' : f.s + '?', f.s + '-peek', ...box, d];
  for (const st of ['sleep', 'idle', 'shock', 'watch', 'dark', 'darkwatch']) cook(s + '-' + st, raw);
  return o;
}
function dress(f) {
  const any = a => a[Math.floor(Math.random() * a.length)];
  return special(f, Math.random() < SKIN ? any(BODY[f.s + '_l'] ? ['c', 'l'] : ['c']) : '', Math.random() < MOOD ? any(MOODS) : '');
}
function sprite(key, x, y, k""")
R("const f = pool[Math.floor(Math.pow(Math.random(), .75) * pool.length)];","const f = dress(pool[Math.floor(Math.pow(Math.random(), .75) * pool.length)]);")
R("window.dig = {get s() { return S; },","window.dig = {FOODS, KEY, ALL, special, img, EYES, get s() { return S; },")
