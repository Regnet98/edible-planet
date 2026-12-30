# 五颗新星球。每颗：自己的食材、地层、障碍、走法、收工页。换星球就把全局的那几样东西换掉
import faces as F, moods as MD
P_IDS=['sweet','pot','soda','fruit','burger']
P_CONF=dict(
 sweet=dict(n='甜品星球',flag='fr',kind='岩石行星',tip='饼干板只留一个缺口，对准了再钻。果冻会把你弹开',bare='一口没尝到',lay=['饼干','海绵蛋糕','果冻','巧克力','焦糖，烤焦了'],soil=['#dba461','#f2cf86','#f07a9a','#7c4226','#6a2e0a'],sky=['#f5a9c8','#fdeee6'],slip=-.05,ink='#fff1cf',shade='#4a200a',zones=dict(choco=dict(n='巧克力层',tex='z_choco',c='#6a3822'),candy=dict(n='糖果层',tex='z_candy',c='#ffb0cc'))),
 pot=dict(n='火锅星球',flag='cn',kind='熔岩行星',tip='左边清汤慢，右边红油快。筷子会从两边夹过来',bare='捞了个空',lay=['鸳鸯锅','番茄锅','菌菇锅','麻辣锅','牛油锅，烧焦了'],soil=['#efd9a4','#ea7444','#c79c64','#c23a1c','#5a140a'],sky=['#eda274','#fbe8c8'],slip=.1,ink='#ffd98a',shade='#4a0c06',zones=dict(dimsum=dict(n='点心层',tex='z_dimsum',c='#d9ae62'),spicy=dict(n='麻辣层',tex='z_spicy',c='#d42c18'),veg=dict(n='蔬菜层',tex='z_veg',c='#6cb044'))),
 soda=dict(n='气泡星球',flag='gb',kind='海洋行星',tip='气泡往上浮，撞上会把你顶起来。吸管会吸人',bare='只喝到气泡',lay=['橙汁','汽水','绿茶','奶茶','可乐，好黑'],soil=['#ffab38','#7cc8e4','#a9c65c','#d3a273','#5a2814'],sky=['#6cc8e4','#e8f8f0'],slip=.4,ink='#123c58',shade='#f0fbff',zones=dict(milk=dict(n='珍珠层',tex='z_milk',c='#dcb48a'),ice=dict(n='冰沙层',tex='z_ice',c='#a9dcf0'))),
 fruit=dict(n='果园星球',flag='es',kind='有壳有核的行星',tip='果肉走廊弯弯的，跟着拐。小心两边射出来的籽',bare='篮子空空',lay=['青皮','西瓜瓤','橙子瓣','猕猴桃','果核，硬得很'],soil=['#7fb84a','#f2635c','#ffa02c','#93cc3e','#5a3018'],sky=['#8ad2e2','#f2f6d2'],slip=.05,ink='#fffaf0',shade='#5a0c10',zones=dict(tropic=dict(n='热带层',tex='z_tropic',c='#ffbf3a'),berry=dict(n='莓果层',tex='z_berry',c='#7a4cb4'))),
 burger=dict(n='汉堡星球',flag='us',kind='气态巨行星',tip='一条条风带，左右轮着吹。风里还飘着薯条',bare='连根薯条都没有',lay=['面包','生菜','芝士番茄','肉饼','焦底，烤过头了'],soil=['#eebb6c','#96cc52','#ffc444','#8a4a2a','#4a2010'],sky=['#f5c06a','#fdf0d6'],slip=.2,ink='#4a2010',shade='#fff0d0',zones=dict(breakfast=dict(n='早餐层',tex='z_break',c='#e2a64c'),sushi=dict(n='寿司层',tex='z_sushi',c='#f4ecdc'))))
P_ZF=dict(choco='choco truffle brownie',candy='gummy lolly candy',dimsum='shaomai hargow eggtart',spicy='chili lotus fishball',veg='corn carrot broccoli',milk='pearls taroball cheesetea',ice='shake lemonade popsicle',tropic='mango dragon durian',berry='blueberry raspberry cherry',breakfast='friedegg pancake waffle',sushi='sushi onigiri maki')
P_BOSS=['tower','duck','punch','melon','burger']
import pfood as PF
PART,PF_,PSK,PDEX,PNAT,PPR,PLEG={}, [], {}, {}, {}, {}, {}
XQ=['圣诞那天太忙，他忘了我。','帽子是我自己戴的。','礼物拆完了，没人看我。','他唱完歌，把我留在桌上。','雪下得很大，他没回来吃。','他拍了合照，没吃我。']
z2={f:z for z,v in P_ZF.items() for f in v.split()}
def small3(p,w,q=80): i=Image.open(p).convert('RGBA'); return uri(i.resize((w,round(i.height*w/i.width)),Image.LANCZOS),q)
cur=None; idx=0
for l in open('planets.txt'):
    l=l.strip()
    if not l or l[0]=='#': continue
    if l[0]=='@': cur=l[1:]; idx=0; continue
    i_,n,pr,fc,sty,ts,quip,moan,fact,cn,cf,bn,bf,nat=l.split('|'); cx,cy,dx,r=map(float,fc.split()); box=PF.F[i_][1]; bw,bh=box[2]-box[0],box[3]-box[1]; boss=i_ in P_BOSS; zone=z2.get(i_,'')
    im=Image.open(f'pf/{i_}.png').convert('RGBA'); a=np.asarray(im.split()[3]); ys,xs=np.where(a>60); kx=bw/im.width; vw,vh=(xs.max()-xs.min())*kx,(ys.max()-ys.min())*kx; k=(70 if boss else 46)/math.sqrt(vw*vh); px=np.asarray(im)[a>200][:,:3]; col='#%02x%02x%02x'%tuple(int(v) for v in np.median(px,0)*.86)
    top=ys.min()*kx+box[1]; near=[x for y,x in zip(ys,xs) if y*kx+box[1]<top+14]; hx=float(np.mean(near)*kx+box[0])
    PF_.append(dict(n=n,s=i_,p=cur,z=zone,boss=boss,k=round(k,3),w=round(vw*k*.92),h=round(vh*k*.92),d=60 if zone else 300 if boss else [0,0,12,30,70,150,230][idx],b=[*box],e=[cx,cy,round(r/15,3)],t=sty,c=col,hat=[round(hx,1),round(top+6,1),round(min(1.25,vw/120),2)],cv=[cn.rsplit(' ',1)[0],int(cn.rsplit(' ',1)[1])],i=idx))
    PART[i_]=(cur,small3(f'pf/{i_}.png',round(bw*2),80)); PART['d_'+i_]=(cur,small3(f'pw/d_{i_}.png',230,72)); cn=cn.rsplit(' ',1)[0]; bn,lo,hi=bn.rsplit(' ',2); idx+=1
    PSK[i_+'_c']=cn; PSK[i_+'_b']=bn; PSK[i_+'_x']='圣诞'+n; PPR[n]=int(pr); PPR[cn]=30+int(pr); PPR['圣诞'+n]=min(100,60+int(pr)*2); PLEG[bn]=[int(lo),int(hi)]
    PDEX[n]=[moan,fact]; PDEX[cn]=[moan,cf]; PDEX[bn]=[moan,bf]; PDEX['圣诞'+n]=[XQ[(idx+len(PF_))%6],'十二月才看得到，戴着一顶红帽子。'+fact]
    for q in(n,cn,bn,'圣诞'+n): PNAT[q]=nat
    TASTE['口味'][n]=[float(v) if '.' in v else int(v) for v in ts.split()]; TASTE['脾气'][n]=quip
for p in P_IDS:
    for i in range(5): PART[f'{p}{i}']=(p,jpg(f'pw/{p}{i}.jpg'))
    for k_,w in(('far',1000),('mid',940),('near',940)): PART[f'{p}_{k_}']=(p,small3(f'pw/{p}_{k_}.png',w,78))
    for k_,w in(('board',620),('go',400),('home',330)): PART[f'{p}_{k_}']=(p,small3(f'pw/{p}_{k_}.png',w,82))
    for k_ in('static','roll','wall','spin'): PART[f'{p}_{k_}']=(p,small3(f'pw/{p}_{k_}.png',round(Image.open(f'pw/{p}_{k_}.png').width*.5),82))
    ART[p+'_globe']=small3(f'pw/{p}_globe.png',330 if p!='burger' else 420,84)
PART['pot_r']=('pot',jpg('pw/pot_r.jpg'))
for z in P_ZF: q=next(c['zones'][z]['tex'] for c in P_CONF.values() if z in c['zones']); PART[q]=(next(p for p,c in P_CONF.items() if z in c['zones']),jpg(f'pw/{q}.jpg'))
from pfood import Pan as _Pan, hat as _hat
_s=_Pan(-50,-80,80,20,9); _hat(_s,0,0,1,0); _s.save('/tmp/_hat'); ART['u_hat']=small3('/tmp/_hat.png',260)
# 表情模板：眼睛在 (±23,0)，嘴在 (0,32)，每种食材只挪位置和大小
FT={}; keepN,keepE,keepP=F.NF['roll'],F.EYES['roll'],MD.PAIR.get('roll'); F.EYES['roll']=[(-23,0,15,17,0),(23,0,15,17,0)]; MD.PAIR['roll']=F.EYES['roll']; num=lambda t:re.sub(r'(\d\.\d)\d+',r'\1',t)
for st_ in('happy','oh','snob','shy','mad','smirk','dizzy'):
    F.NF['roll']=((-23,0,15,17),(23,0,15,17),(0,32),st_); FT[st_+'-idle']=num(F.newface('roll')('idle'))
for st in('sleep','shock'): FT[st]=num(F.newface('roll')(st))
FT['watch']=num(F.watch('roll')); FT['peek']=num(F.watch('roll',True))
for m,fn in MD.MOODS.items():
    for st in('sleep','idle','shock','watch'):
        if m in('cool','love') and st=='watch': continue
        FT[f'{m}-{st}']=num(fn('roll',st))
F.NF['roll'],F.EYES['roll']=keepN,keepE; MD.PAIR['roll']=keepP
FT={k:v.replace('#c8843a','@L') for k,v in FT.items()}
OBOX={'static':dict(sweet=(-90,-56,180,116),pot=(-92,-60,184,118),soda=(-88,-58,176,116),fruit=(-88,-56,176,112),burger=(-98,-46,196,92)),'roll':dict(sweet=(-116,-30,232,60),pot=(-116,-34,232,68),soda=(-116,-40,232,80),fruit=(-116,-30,232,60),burger=(-116,-32,232,64)),'wall':dict(sweet=(-330,-46,400,92),pot=(-330,-40,400,80),soda=(-330,-40,400,80),fruit=(-330,-40,400,80),burger=(-330,-46,400,92)),'spin':dict(sweet=(-66,-66,132,132),pot=(-112,-50,172,100),soda=(-66,-66,132,132),fruit=(-66,-66,132,132),burger=(-112,-48,174,96))}
for t_,v in OBOX.items():
    for p,b in v.items(): SPR[f'{p}_{t_}']=[f'{p}_{t_}','',*b]
# ---------------- 数据接进去 ----------------
def addobj(name,d):
    global s
    m=re.search(r'const '+name+r' = \{',s) or re.search(r', '+name+r' = \{',s); assert m,name; i=m.end(); body=json.dumps(d,ensure_ascii=False)[1:-1]; s=s[:i]+body+', '+s[i:]
addobj('SKINS',PSK); addobj('PRICE',PPR); addobj('LEG',PLEG); addobj('DEX',PDEX); addobj('NAT',PNAT)
i=s.index('const TASTE = {'); j=s.index(', FOLK = ',i); s=s[:i]+'const TASTE = '+json.dumps(TASTE,ensure_ascii=False)+s[j:]
R("const BOSS = {","let BOSS = {"); R("const NUR = FOODS[2], THU = FOODS[3];","""let NUR = FOODS[2], THU = FOODS[3];
// ---- 星球 ----
const PCONF = /*PCONF*/, PFOOD = /*PFOOD*/, PART = /*PART*/, FTPL = /*FTPL*/;
let PL = 'mash';                             // 现在在哪颗星球
const here = f => ((f.base || f).p || 'mash') === PL, HOME_ = {FOODS: [...FOODS], BOSS, NUR, THU, ZONES: {...ZONES}}, NOBODY = {n: '—', s: '—'}, SHELF = {}, PORDER = ['mash', 'sweet', 'pot', 'soda', 'fruit', 'burger'];
for (const f of PFOOD) { f.v = 10; f.base0 = true; }
for (const p of Object.keys(PCONF)) { const L = PFOOD.filter(f => f.p === p), Z = {}; for (const [k, z] of Object.entries(PCONF[p].zones)) { const [r, g_, b] = [1, 3, 5].map(i => parseInt(z.c.slice(i, i + 2), 16)), t = (k_, w) => `rgb(${[r, g_, b].map(v => Math.round(v * (1 - w) * k_ + 255 * w)).join()})`; Z[k] = {n: z.n, tex: z.tex, foods: L.filter(f => f.z === k), edge: ['rgba(40,16,10,.35)', t(.45, 0), t(.95, .05), t(1, .6)], ink: r * .3 + g_ * .6 + b * .1 > 130 ? t(.28, 0) : '#fff4d8', c: z.c}; } SHELF[p] = {FOODS: L.filter(f => !f.z && !f.boss), BOSS: L.find(f => f.boss), NUR: NOBODY, THU: NOBODY, ZONES: Z}; }""")
R("ONLY = [...SOUR, ...CHEESE, ...BREAD];","ONLY = [...SOUR, ...CHEESE, ...BREAD];")
R("const zoneOf = f => SOUR","const zoneOf = f => f.z !== undefined ? f.z : SOUR")
R("const ALL = [...FOODS, BOSS, ...SOUR, BALL, ...CHEESE, ...BREAD].map","ONLY.push(...PFOOD.filter(f => f.z));\nconst ALL = [...FOODS, BOSS, ...SOUR, BALL, ...CHEESE, ...BREAD, ...PFOOD].map")
R("const FULL = [...FOODS, BOSS, ...SOUR, BALL, ...CHEESE, ...BREAD],","const FULL = [...FOODS, BOSS, ...SOUR, BALL, ...CHEESE, ...BREAD, ...PFOOD],")
# 图：要用到才解码。换色版、传说版、圣诞版、黑影都从原图算出来
R("const raw = {}, DIG","""const need_ = new Map(), raw = new Proxy({}, {get(t, k) { if (!(k in t) && typeof k === 'string') want_(k, t); return t[k]; }}), DIG""")
R("const open_ = src =>","""const DERIV = {};                            // cookie_c -> [cookie, 'c', 食材]
for (const f of PFOOD) for (const b of ['c', 'b', 'x', '?']) DERIV[b === '?' ? f.s + '?' : f.s + '_' + b] = [f.s, b, f];
function want_(k, t = null) { if (!(k in PART) && !(k in DERIV)) return null; if (need_.has(k)) return need_.get(k); const p = (async () => { let v; if (k in PART) v = await open_(PART[k][1]); else { const [s_, b, f] = DERIV[k]; v = dye(await want_(s_) || raw[s_], b, f); } raw[k] = v; for (const q of minis.keys()) if (q.startsWith(k.replace(/[?]$|_.$/, ''))) minis.delete(q); return v; })(); need_.set(k, p); return p; }
function dye(im, b, f) {                     // 换色、镀金、戴帽子、变黑影
  const up = b === 'x' ? 46 : 0, z = im.width / (f.b[2] - f.b[0]), c = document.createElement('canvas'), q = c.getContext('2d'); c.width = im.width; c.height = im.height + Math.round(up * z); q.drawImage(im, 0, up * z);
  if (b === 'x') { const [hx, hy, k] = f.hat, w = 130 * k * z, h = raw.u_hat; if (h) { q.translate((hx - f.b[0]) * z, (hy - f.b[1] + up) * z); q.rotate(.10); q.drawImage(h, -50 * k * z, -80 * k * z, w, w * h.height / h.width); } return c; }
  if (b === '?') { q.globalCompositeOperation = 'source-in'; const g_ = q.createLinearGradient(0, 0, c.width * .6, c.height); g_.addColorStop(0, '#5a3d78'); g_.addColorStop(.28, '#24132f'); g_.addColorStop(1, '#0a0410'); q.fillStyle = g_; q.fillRect(0, 0, c.width, c.height); return c; }
  const D = q.getImageData(0, 0, c.width, c.height), d = D.data, [nm_, hue] = f.cv, pale = b === 'c' && /白|雪/.test(nm_), dark = b === 'c' && /黑|墨|巧克力/.test(nm_), H_ = ((hue % 360) + 360) % 360;
  for (let i = 0; i < d.length; i += 4) { if (d[i + 3] < 8) continue; let r = d[i] / 255, g_ = d[i + 1] / 255, l_ = d[i + 2] / 255; const mx = Math.max(r, g_, l_), mn = Math.min(r, g_, l_), L = (mx + mn) / 2, C_ = mx - mn; let h = 0, s_ = C_ ? C_ / (1 - Math.abs(2 * L - 1) + 1e-6) : 0; if (C_) h = mx === r ? ((g_ - l_) / C_ + 6) % 6 : mx === g_ ? (l_ - r) / C_ + 2 : (r - g_) / C_ + 4; h *= 60; let y = L;
    if (b === 'b') { const w = .55 + .25 * Math.sin((i / 4 % c.width) * .06 + Math.floor(i / 4 / c.width) * .04); h = h + ((44 - h + 540) % 360 - 180) * w; s_ = Math.min(1, s_ * .5 + .55); y = Math.min(1, L * 1.06 + .03); }
    else if (pale) { s_ *= .35; y = L + (1 - L) * .55; h += hue; } else if (dark) { s_ = Math.max(.25, s_ * .8); y = L * L * .62 + .04; h = C_ < .12 ? 20 : h * .3 + 14; } else if (s_ < .32 || C_ < .13) { h = H_; s_ = Math.max(s_, .5) * (L > .96 ? .5 : 1); y = L * .86; } else h += hue;
    h = ((h % 360) + 360) % 360; const a = Math.min(1, s_) * Math.min(y, 1 - y), F_ = n => { const k = (n + h / 30) % 12; return y - a * Math.max(-1, Math.min(k - 3, 9 - k, 1)); }; d[i] = F_(0) * 255; d[i + 1] = F_(8) * 255; d[i + 2] = F_(4) * 255; }
  q.putImageData(D, 0, 0); if (b === 'b') { q.globalCompositeOperation = 'source-atop'; for (let i = 0; i < 26; i++) { const x = dice(f.n, i) * c.width, y = dice(f.n, i + 50) * c.height, r = (2 + 5 * dice(f.n, i + 90)) * z; q.fillStyle = i % 3 ? 'rgba(255,214,90,.85)' : 'rgba(255,250,214,.95)'; q.beginPath(); for (let j = 0; j < 5; j++) q.lineTo(x + Math.cos(j * 1.26 + i) * r * (.6 + .5 * dice(f.n, i * 7 + j)), y + Math.sin(j * 1.26 + i) * r * (.6 + .5 * dice(f.n, i * 9 + j))); q.fill(); } }
  return c;
}
for (const f of PFOOD) {                     // 表情、框、皮肤都登记上，真正合成要等到第一次画
  const [x, y, k] = f.e, B_ = [f.b[0], f.b[1], f.b[2] - f.b[0], f.b[3] - f.b[1]], put = (st, t) => { FACE[f.s + '-' + st] = `<g transform="translate(${x} ${y}) scale(${k})">${t.replaceAll('@L', f.c)}</g>`; };
  put('idle', FTPL[f.t + '-idle']); for (const st of ['sleep', 'shock', 'watch', 'peek']) put(st, FTPL[st]); for (const [q, t] of Object.entries(FTPL)) if (/^(cool|love|cry|mad)-/.test(q)) put(q, t);
  for (const st of ['idle', 'sleep', 'shock', 'watch']) SPR[f.s + '-' + st] = [f.s, f.s + '-' + st, ...B_]; SPR[f.s + '-dark'] = [f.s + '?', '', ...B_]; SPR[f.s + '-darkwatch'] = [f.s + '?', f.s + '-peek', ...B_];
  for (const b of ['c', 'b', 'x']) BODY[f.s + '_' + b] = {a: f.s + '_' + b, box: b === 'x' ? [B_[0], B_[1] - 46, B_[2], B_[3] + 46] : B_, d: [0, 0]};
}
const open_ = src =>""")
R("  const [a, face, x, y, w, h, d = [0, 0]] = SPR[key], Z = 2, pad = 34,","  const a0 = SPR[key][0]; if (!(a0 in art) && (a0 in PART || a0 in DERIV)) await want_(a0);\n  const [a, face, x, y, w, h, d = [0, 0]] = SPR[key], Z = 2, pad = 34,")
R("Object.keys(SPR).map(k => cook(k, art))","Object.keys(SPR).filter(k => !(SPR[k][0] in PART) && !(SPR[k][0] in DERIV)).map(k => cook(k, art))"); R("  Object.assign(raw, art);","  for (const k in art) raw[k] = art[k]; for (const k in raw_late) raw[k] = raw_late[k];")
R("const load = (async () => {","const raw_late = {}, cooking = new Set();\nconst load = (async () => {")
R("  const i = img[key]; if (!i) return;\n  g.save(); g.translate(x, y); g.rotate(a); g.scale(k * sx, k * sy); g.drawImage(i.c, i.x","  const i = img[key]; if (!i) { if (SPR[key] && !cooking.has(key)) { cooking.add(key); cook(key, raw); } return; }\n  g.save(); g.translate(x, y); g.rotate(a); g.scale(k * sx, k * sy); g.drawImage(i.c, i.x")
s=s.replace("  const i = img[key]; if (!i) return; const w = RB.width","  const i = img[key]; if (!i) return sprite(key, x, y, k, a, sx, sy); const w = RB.width")
i=s.index("const QM = {"); j=s.index("};",i); k_=s.index("const EYES = {"); 
s=s.replace("// 皮肤：c 换颜色、l 加长，各算一个新物种","for (const f of PFOOD) { const [x, y, k] = f.e; QM[f.s] = [x, y + 14]; EYES[f.s] = [[x - 23 * k, y, 15 * k, 17 * k, 0], [x + 23 * k, y, 15 * k, 17 * k, 0]]; }\n// 皮肤：c 换颜色、l 加长，各算一个新物种",1)
s=s.replace("for (const st of ['sleep', 'idle', 'shock', 'watch', 'dark', 'darkwatch']) cook(s + '-' + st, raw);","if (!f.p) for (const st of ['sleep', 'idle', 'shock', 'watch', 'dark', 'darkwatch']) cook(s + '-' + st, raw);",1)
# 只用这颗星球的食材
R("const pool = [...FOODS, BALL].map(","const pool = [...FOODS, BALL].filter(here).map(")
R("const todo = [...FULL.filter(f => !ONLY","const todo = [...FULL.filter(f => here(f) && !ONLY"); R("...Object.keys(SKINS).filter(q => !q.endsWith('_b') && !ONLY","...Object.keys(SKINS).filter(q => here(FULL.find(f => f.s === q.slice(0, -2))) && !q.endsWith('_b') && !ONLY")
R(".filter(f => zoneOf(f) ? true : save.seen.includes(f.n) &&",".filter(here).filter(f => zoneOf(f) ? true : save.seen.includes(f.n) &&"); R("t: kinds[i % 3],","t: kinds[i % kinds.length],")
R("  const q = BAL.食材[f.n]; if (!q || m < q.从) return 0;","  const q = f.p && !f.z && !f.boss ? PSHARE[f.i] : BAL.食材[f.n]; if (!q || m < q.从) return 0;"); R("function share(f, m) {","const PSHARE = [[0, 0, 10, .12], [0, 40, 10, .12], [12, 70, 9, .15], [30, 110, 9, .2], [70, 180, 8, .3], [150, 270, 7, .4], [230, 360, 6, .6]].map(([a, b, c, d]) => ({从: a, 最旺: b, 份: c, 之后: d}));\nfunction share(f, m) {")
# ---------------- 换星球 ----------------
R("function start() {","""// 泥土的颜色：土豆泥的配色按明暗换成这颗星球这一层的配色
const TONE = new Map(); let TZ = 0, TC_ = '';
const soilNow = () => { const m = Math.max(0, S.cam + 350) / M, z = (S.myst || []).find(q => q.open && m >= q.a && m < q.b); return z && ZONES[z.t] && ZONES[z.t].c || PCONF[PL].soil[Math.min(4, Math.floor(m / BAL.地层.每几米))]; };
function T_o(c) {
  if (PL === 'mash') return c; const key = TC_ + c; let v = TONE.get(key); if (v) return v; let r, g_, b, a = 1; if (c[0] === '#') { if (c.length < 7) c = '#' + [...c.slice(1)].map(x => x + x).join(''); [r, g_, b] = [1, 3, 5].map(i => parseInt(c.slice(i, i + 2), 16)); } else { const q = c.match(/[\\d.]+/g).map(Number); [r, g_, b] = q; a = q[3] ?? 1; }
  const L = (r * .3 + g_ * .59 + b * .11) / 255, [R_, G_, B_] = [1, 3, 5].map(i => parseInt(TC_.slice(i, i + 2), 16)), base = .72, mix = L < base ? q => q * (.14 + .86 * L / base) : q => q + (255 - q) * (L - base) / (1 - base) * .85; v = `rgba(${[R_, G_, B_].map(q => Math.round(mix(q))).join()},${a})`; if (TONE.size > 4000) TONE.clear(); TONE.set(key, v); return v;
}
let going = 0;
async function setPlanet(p) {                // 把这颗星球的东西都换上
  if (!PORDER.includes(p)) p = 'mash'; const me = ++going; await load; const Q = p === 'mash' ? HOME_ : SHELF[p], names = p === 'mash' ? [] : [...[0, 1, 2, 3, 4].map(i => p + i), ...['far', 'mid', 'near', 'board', 'go', 'home', 'static', 'roll', 'wall', 'spin'].map(k => p + '_' + k), ...Object.values(Q.ZONES).map(z => z.tex), ...(p === 'pot' ? ['pot_r'] : [])]; await Promise.all(names.map(k => want_(k))); if (me !== going) return;
  PL = p; save.planet = p; FOODS.splice(0, 99, ...Q.FOODS); BOSS = Q.BOSS; NUR = Q.NUR; THU = Q.THU; for (const k of Object.keys(ZONES)) delete ZONES[k]; Object.assign(ZONES, Q.ZONES); if (p !== 'mash') for (const f of Q.FOODS.slice(0, 2)) if (!save.seen.includes(f.n)) save.seen.push(f.n); store();
  const W_ = {mash1: 1, mash2: 2, mash3: 3, mash_b: 4}; MASH0.mash ??= Object.fromEntries(['mash', 'mash1', 'mash2', 'mash3', 'mash_b', 'e_far', 'e_mid', 'e_near', 'bk_globe'].map(k => [k, raw[k]])); for (const k in MASH0.mash) raw[k] = p === 'mash' ? MASH0.mash[k] : k === 'mash' ? raw[p + 0] : W_[k] ? raw[p + W_[k]] : k === 'bk_globe' ? raw[p + '_globe'] : raw[p + k.slice(1)]; img.mash = {c: raw.mash}; grit = null; KIT.pot.keys = null; buildPG();
  const st = $('stage').style, C = PCONF[p]; const set = (k, v) => { document.documentElement.style.setProperty(k, `url(${v})`); }; set('--board', p === 'mash' ? ART.k_board : PART[p + '_board'][1]); set('--homeb', p === 'mash' ? ART.k_home : PART[p + '_home'][1]); set('--bun', p === 'mash' ? ART.u_button : PART[p + '_go'][1]); $('stage').dataset.p = p; st.setProperty('--ink', C ? C.ink : '#fff1cf'); st.setProperty('--shade', C ? C.shade : '#4a200a'); $('pname').textContent = C ? C.n : '土豆泥星球'; $('ptip').textContent = C ? C.kind + '。' + C.tip : '柔软的行星。别吵醒食材，躲开厨具';
}
const MASH0 = {};
function start() {""")
R("reset();\nrequestAnimationFrame(frame);","reset();\nrequestAnimationFrame(frame);\nload.then(() => setPlanet(save.planet || 'mash'));")
# 画坑、翻土、墙的颜色都走一遍 T_o
for fn in('function lips(','function burrow(','function clods(','function pit(c) {'):
    i=s.index(fn); j=s.index("\n}\n",i); b=s[i:j]; b=re.sub(r"'(#[0-9a-f]{3,6}|rgba\([\d., ]+\))'",r"T_o('\1')",b); b=b.replace("`rgba(74,34,8,${a})`","T_o(`rgba(74,34,8,${a})`)"); s=s[:i]+b+s[j:]
R("K = INK[burnt ? 1 : 0], wob =","K = INK[burnt ? 1 : 0].map(T_o), wob ="); R("  if (live) spine(lastReal);","  if (PL !== 'mash') TC_ = soilNow(); if (live) spine(lastReal);")
R("s: rnd(2, 5), life: .35, c: '#fff0bd'});","s: rnd(2, 5), life: .35, c: T_o('#fff0bd')});")
R("sky.addColorStop(0, '#8fcbe0'); sky.addColorStop(1, '#f3efdc');","{ const Q = PL === 'mash' ? ['#8fcbe0', '#f3efdc'] : PCONF[PL].sky; sky.addColorStop(0, Q[0]); sky.addColorStop(1, Q[1]); }")
R("m([143, 203, 224], [27, 23, 64])","m(PL === 'mash' ? [143, 203, 224] : hex3(PCONF[PL].sky[0]), [27, 23, 64])"); R("m([243, 239, 220], [64, 40, 104])","m(PL === 'mash' ? [243, 239, 220] : hex3(PCONF[PL].sky[1]), [64, 40, 104])")
R("function skyline(","const hex3 = c => [1, 3, 5].map(i => parseInt(c.slice(i, i + 2), 16));\nfunction skyline(")
i=s.index("function vista("); j=s.index("\n}\n",i); b=s[i:j].replace("'rgba(246,236,208,0)'","PL === 'mash' ? 'rgba(246,236,208,0)' : PCONF[PL].sky[1] + '00'").replace("'rgba(246,232,196,.85)'","PL === 'mash' ? 'rgba(246,232,196,.85)' : PCONF[PL].sky[1] + 'b0'").replace("for (const [x, yy] of [[84, -248], [306, -290], [204, -206]])","if (PL === 'mash' || PL === 'pot') for (const [x, yy] of [[84, -248], [306, -290], [204, -206]])"); s=s[:i]+b+s[j:]
R("' 米' + (z === 4 ? '  烤焦了' : '')","' 米' + (PL !== 'mash' ? '  ' + PCONF[PL].lay[Math.min(4, z)] : z === 4 ? '  烤焦了' : '')")
R("for (const [col, w, up] of [['rgba(70,32,10,.30)', 20, 9], ['#6a3c18', 15, 1], ['#a8692e', 10, 0], ['#d79a55', 3.5, -2.6]]) { g.strokeStyle = col;","const T0_ = TC_; if (PL !== 'mash') TC_ = PCONF[PL].soil[Math.min(4, z)]; for (const [col, w, up] of [['rgba(70,32,10,.30)', 20, 9], ['#6a3c18', 15, 1], ['#a8692e', 10, 0], ['#d79a55', 3.5, -2.6]]) { g.strokeStyle = T_o(col);"); R("edge(z, up); g.stroke(); }\n","edge(z, up); g.stroke(); } TC_ = T0_;\n")
R("? '#ffe2b8' : '#6b3a12';","|| PL !== 'mash' && [3, 4].includes(Math.min(4, Math.floor(m / 200))) && PL !== 'fruit' && PL !== 'soda' ? '#ffe2b8' : '#6b3a12';")
# 障碍物换皮
R("  if (t.hard === 'pot') return potDraw(t);","  if (t.hard === 'slab') return slabDraw(t); if (t.hard === 'seed') return seedDraw(t); if (t.hard === 'fry') return fryDraw(t);\n  if (t.hard === 'pot') return PL === 'mash' ? potDraw(t) : stillDraw(t);")
R("sprite('pin', t.x, t.y,","sprite(KS('roll', 'pin'), t.x, t.y,"); R("sprite('fork', t.side < 0","sprite(KS('wall', 'fork'), t.side < 0"); R("sprite('whisk', t.x, t.y,","sprite(KS('spin', 'whisk'), t.x, t.y,")
R("smash(t, ['potb', 'potl']);","smash(t, PL === 'mash' ? ['potb', 'potl'] : [PL + '_static']);")
R("function kitchen(t) {",open('planetplay.js').read()+"\nfunction kitchen(t) {")
R("  if (t.hard === 'pin') t.x = ","  if (t.hard === 'slab') return; if (t.hard === 'seed' || t.hard === 'fry' || t.bub) return drift(t);\n  if (t.hard === 'pin') t.x = ")
R("    const free = new Set([0, 1, 2, 3, 4].filter(s => s !== lane)),","    if (PL !== 'mash' && !inMyst(m) && ROWS[PL]) { const o = ROWS[PL](m, y, lane, thing, k); if (o) { if (o.lane !== undefined) lane = o.lane; S.lanes.push(...(o.lanes || [[y, 40 + lane * 80]])); y += o.dy; continue; } }\n    const free = new Set([0, 1, 2, 3, 4].filter(s => s !== lane)),")
R("  const slip = +$('slip').value;","  const slip = clamp(+$('slip').value + (PL === 'mash' ? 0 : PCONF[PL].slip), 0, 1.2);")
R("  S.x += S.vx * dt;\n","  S.x += (S.vx + force(dt)) * dt;\n")
R("Math.max(Q.回程最慢, pace)) * sp;","Math.max(Q.回程最慢, pace)) * sp * flow_();")
R("    if (hit(t, S.x, S.y, down ? t.legend","    if (t.bub || t.jel || t.hard === 'seed' || t.hard === 'fry') { if (Math.hypot(t.x - S.x, (t.y - S.y) * .9) < (t.r || 13) + 10) bump(t, down); continue; }\n    if (hit(t, S.x, S.y, down ? t.legend")
R("      if (t.hard) { kitchen(t); continue; }","      if (t.bub) { bubDraw(t); continue; } if (t.jel) { jelDraw(t); continue; }\n      if (t.hard) { kitchen(t); continue; }")
R("  pit(c); burrow(c, under);","  if (PL !== 'mash') sceneOwn(c, real); pit(c); burrow(c, under);")
R("function flee(t, dt) {\n  if (t.gone || !t.f) return;","function flee(t, dt) {\n  if (t.gone || !t.f) return;")
R("sum ? '收工！' : '空手而归'","sum ? '收工！' : PL === 'mash' ? '空手而归' : PCONF[PL].bare"); R("'图鉴 ' + save.seen.length + ' / ' + ALL.length","'图鉴 ' + ownNames().filter(n => save.seen.includes(n)).length + ' / ' + ownNames().length")
# ---------------- 图鉴按星球分开 ----------------
R("const kindOf = lv => FULL.flatMap(","const ownNames = () => FULL.filter(here).flatMap(f => [f.n, ...['c', 'l', 'x', 'b'].map(b => SKINS[f.s + '_' + b]).filter(Boolean)]), kindOf = lv => FULL.filter(here).flatMap(")
R("const PG = [0, 1, 2, 3].flatMap(lv","const makePG = () => [0, 1, 2, 3].flatMap(lv"); R("return o; }), pageOf = n =>","return o; }), PG = [], buildPG = () => PG.splice(0, 99, ...makePG()), pageOf = n =>")
R("    banner(x + 26, y - 78, 54);","    banner(x + 26, y - 78, 54, FLAG3[PL]);"); R("label('土豆泥星球', x, 402, 29, ink, no); const have = ALL.filter(q => save.seen.includes(q)).length;","label(PNAME(PL), x, 402, 29, ink, no); const own_ = ownNames(), have = own_.filter(q => save.seen.includes(q)).length;")
s=s.replace("178 * have / ALL.length","178 * have / own_.length",1).replace("'食材 ' + have + ' / ' + ALL.length + '，点开看看'","'食材 ' + have + ' / ' + own_.length + '，点开看看'",1)
i=s.index("    LOCKED.forEach(([a, b, r]) => {"); j=s.index("    label('还没发现的星球'",i); s=s[:i]+"    PORDER.forEach((p, i) => { const [a, b] = pdot(i), on = p === PL, r = on ? 24 : 20, m = p === 'mash' ? (MASH0.mash || raw).bk_globe : raw[p + '_globe']; if (on) { g.fillStyle = 'rgba(200,72,47,.30)'; g.beginPath(); g.arc(a, b, 28, 0, 7); g.fill(); } if (m) { const w = r * 2.46, h = w * m.height / m.width; g.drawImage(m, a - w / 2, b - h / 2, w, h); } });\n"+s[j:]
R("label('还没发现的星球', x, 622, 18, sub, no);","label('点一颗，看它的食材', x, 622, 18, sub, no);")
R("const LOCKED = [[108, 530, 36], [207, 552, 42], [306, 530, 36]];","const pdot = i => [NX + 7 - 125 + i * 50, 548], PNAME = p => p === 'mash' ? '土豆泥星球' : PCONF[p].n;")
R("if (LOCKED.some(([a, b, r]) => Math.hypot(x - a, y - b) < r + 6)) beep(160, .12, 'sine', .06, 110); return; }","const i = PORDER.findIndex((_, i) => Math.hypot(x - pdot(i)[0], y - pdot(i)[1]) < 27); if (i >= 0) { play('pop', .6); setPlanet(PORDER[i]); } return; }")
i=s.index("if (raw.bk_globe) g.drawImage(raw.bk_globe, x - 125, y - 143, 250, 267);"); s=s.replace("if (raw.bk_globe) g.drawImage(raw.bk_globe, x - 125, y - 143, 250, 267);","globe(PL, x, y - 4, PL === 'mash' ? 102 : 90);",1); s=s.replace("g.drawImage(raw.bk_globe, px - pr * 1.23, py - pr * 1.31, pr * 2.46, pr * 2.62);","globe(PL, px, py, pr);",1)
# 国旗
R("function banner(x, y, h) {","const FLAG3 = {mash: ['#26201f', '#cf2a22', '#f6bf34'], sweet: ['#1f3f94', '#f6f2ea', '#d8303a', 1], pot: ['#d8281e', '#d8281e', '#d8281e', 0, 'cn'], soda: ['#26357a', '#e02838', '#26357a', 0, 'gb'], fruit: ['#c8181e', '#fbc21a', '#c8181e'], burger: ['#c22a3c', '#f6f2ea', '#c22a3c', 0, 'us']};\nfunction banner(x, y, h, F3 = FLAG3[PL]) {")
i=s.index("function banner("); j=s.index("\n}\n",i); b=s[i:j]; a="['#26201f', '#cf2a22', '#f6bf34'].forEach((c, i) => {"; assert a in b; b=b.replace(a,"F3[3] ? [0, 1, 2].forEach(i => { g.fillStyle = F3[i]; g.beginPath(); const v0 = i / 3, v1 = (i + 1) / 3; for (let k = 0; k <= 4; k++) { const u = v0 + (v1 - v0) * k / 4; g.lineTo(x + 3 + u * w, y - h + 3 + wave(u)); } for (let k = 4; k >= 0; k--) { const u = v0 + (v1 - v0) * k / 4; g.lineTo(x + 3.4 + u * w, y - h + 3.6 + 3 * H3 + wave(u)); } g.fill(); }) : F3.slice(0, 3).forEach((c, i) => {"); b+="\n  if (F3[4] === 'cn') { g.fillStyle = '#ffde28'; const st = (a, d, r) => { g.beginPath(); for (let i = 0; i < 10; i++) { const q = -Math.PI / 2 + i * Math.PI / 5, z = i % 2 ? r * .4 : r; g.lineTo(x + 3 + a * w + Math.cos(q) * z, y - h + 3 + d * H3 * 3 + wave(a) + Math.sin(q) * z); } g.fill(); }; st(.24, .36, H3 * .72); for (const [a, d] of [[.46, .14], [.54, .32], [.54, .54], [.46, .72]]) st(a, d, H3 * .24); }\n  if (F3[4] === 'us') { g.fillStyle = '#33397a'; g.fillRect(x + 3, y - h + 3 + wave(.15), w * .42, H3 * 1.7); } if (F3[4] === 'gb') { g.strokeStyle = '#fff'; g.lineWidth = H3 * .5; g.beginPath(); g.moveTo(x + 3 + w * .5, y - h + 3 + wave(.5)); g.lineTo(x + 3 + w * .5, y - h + 3 + H3 * 3 + wave(.5)); g.stroke(); g.strokeStyle = '#e02838'; g.lineWidth = H3 * .3; g.stroke(); }"; s=s[:i]+b+s[j:]
# ---------------- 星空里选星球 ----------------
i=s.index("const SKY = [{x: 200"); j=s.index("FLY = {go",i); s=s[:i]+"const SKY = PORDER.map((p, i) => ({p, x: i % 2 ? 292 : 108, y: 178 + Math.floor(i / 2) * 172, r: 50, n: PNAME(p), open: true})), "+s[j:]
i=s.index("function planets(q, dy, ex) {"); j=s.index("function starry(",i)
s=s[:i]+"""const globeOf = p => p === 'mash' ? (MASH0.mash || raw).bk_globe : raw[p + '_globe'];
function globe(p, x, y, r) { const m = globeOf(p); if (!m) return; const w = r * 2.46 * (p === 'burger' ? 1.24 : 1), h = w * m.height / m.width; g.drawImage(m, x - w / 2, y - h / 2, w, h); }
function planets(q, dy, ex) {                // ex：飞过去的时候别的星球往外散
  const still = calm.matches; q.no += lastReal; SKY.forEach((p, i) => {
    if (ex && p.p === PL) return; const bob = still ? 0 : Math.sin(S.t * 1.1 + i * 2) * 4, out = 1 + ex * 1.6, x = 200 + (p.x - 200) * out, y = 350 + (p.y - 350) * out + dy + bob; if (y > H + 200 || y < -200) return; const on = p.p === PL;
    const h = g.createRadialGradient(x, y, p.r * .7, x, y, p.r * 1.8); h.addColorStop(0, `rgba(255,220,130,${(on ? .5 : .2) + (still ? 0 : .10 * Math.sin(S.t * 2.6 + i))})`); h.addColorStop(1, 'rgba(255,200,110,0)'); g.fillStyle = h; g.fillRect(x - p.r * 2, y - p.r * 2, p.r * 4, p.r * 4); banner(x + p.r * .2, y - p.r * .75, p.r * .5, FLAG3[p.p]); globe(p.p, x, y, p.r); label(p.n, x, y + p.r + 22, 20, on ? '#ffd98a' : '#fff3d4', 'rgba(20,8,44,.95)'); label(p.p === 'mash' ? '柔软的行星' : PCONF[p.p].kind, x, y + p.r + 41, 13, '#c8b8ec', 'rgba(20,8,44,.95)');
  });
}
"""+s[j:]
R("const r = 82 + 28 * ease(A); banner(200 + r * .2, 318 - r * .62, r * .5); if (raw.bk_globe) g.drawImage(raw.bk_globe, 200 - r * 1.23, 318 - r * 1.31, r * 2.46, r * 2.62);","const o_ = SKY.find(p => p.p === PL), e_ = ease(Math.min(1, A * 1.6)), r = mix(50, 110, e_), X_ = mix(o_.x, 200, e_), Y_ = mix(o_.y, 318, e_); banner(X_ + r * .2, Y_ - r * .75, r * .5); globe(PL, X_, Y_, r);")
R("const i = SKY.findIndex(p => Math.hypot(x - p.x, y - p.y) < p.r + 12 || p.open && Math.abs(x - p.x) < 90 && y > p.y && y < p.y + p.r + 72); if (i < 0) return; if (SKY[i].open) { q.st = 'fly'; q.t = 0; return; } q.on = i; q.no = 0; beep(160, .12, 'sine', .06, 110);","const i = SKY.findIndex(p => Math.abs(x - p.x) < 78 && y > p.y - p.r - 26 && y < p.y + p.r + 50); if (i < 0 || q.wait) return; q.wait = true; play('pop', .8); setPlanet(SKY[i].p).then(() => { if (LV === q) { q.st = 'fly'; q.t = 0; q.wait = false; } });")
s=s.replace("label('去哪颗星球？', 200, 62, 27,","label('去哪颗星球？', 214, 62, 27,",1)
s=s.replace("g.drawImage(raw.bk_globe, W2 - r * 1.23, y - r * 1.31, r * 2.46, r * 2.62);","globe(PL, W2, y, r);",1)
# ---------------- 开始页、暂停、收工页的样子 ----------------
R('<button id="go">开始</button>','<div id="pick"><button id="pprev" aria-label="上一颗星球">‹</button><div><b id="pname">土豆泥星球</b><span id="ptip"></span></div><button id="pnext" aria-label="下一颗星球">›</button></div>\n    <button id="go">开始</button>')
R("$('go').addEventListener('click', () => load.then(start));","$('go').addEventListener('click', () => load.then(start));\nfor (const [k, d] of [['pprev', -1], ['pnext', 1]]) $(k).addEventListener('click', () => { play('pop', .5); setPlanet(PORDER[(PORDER.indexOf(PL) + d + PORDER.length) % PORDER.length]); });")
i=s.index("</style>",s.index("#stage{")); s=s[:i]+"""#pick{display:flex;align-items:center;gap:8px;margin:2px 0 8px;width:100%;justify-content:center}#pick>div{width:228px;text-align:center}#pick b{display:block;font-weight:400;font-size:25px;line-height:1.25}#pick span{display:block;font-size:14.5px;line-height:1.4;min-height:41px}#pick button{width:44px;height:44px;border:0;border-radius:50%;background:#fff8ecdd;color:#4a1424;font-size:27px;line-height:1;padding:0 0 4px}
#panel.sheet #pick{display:none}
#panel.sheet{color:var(--ink,#fff1cf)}#panel.sheet h1{text-shadow:0 2px 0 var(--shade),0 0 6px var(--shade)}#panel.sheet p{text-shadow:0 1.5px 0 var(--shade),0 0 5px var(--shade)}
[data-p=burger] #panel.sheet h1,[data-p=burger] #panel.sheet p,[data-p=soda] #panel.sheet h1,[data-p=soda] #panel.sheet p{text-shadow:0 0 6px #fff8e8,0 0 3px #fff8e8}
#panel.sheet #go:focus-visible{outline:2px dashed #fff9;outline-offset:-6px}
[data-p]:not([data-p=mash]) #home{color:#fff8e8;padding-left:62px}[data-p]:not([data-p=mash]) #panel.sheet #home{padding:1.6cqh 0 0 15cqw}
"""+s[i:]
R("/*PCONF*/",json.dumps(P_CONF,ensure_ascii=False)); R("/*PFOOD*/",json.dumps(PF_,ensure_ascii=False)); R("/*PART*/",json.dumps(PART)); R("/*FTPL*/",json.dumps(FT,ensure_ascii=False))
R("window.dig = {putIn,","window.dig = {setPlanet, get planet() { return PL; }, PORDER, PFOOD, PCONF, ownNames, putIn,")
# ---------------- 餐厅认识新食材 ----------------
def crate(name,add): 
    global s
    i=s.index("['"+name+"', ["); j=s.index("]",i+len(name)+5); s=s[:j]+''.join(f", '{x}'" for x in add.split())+s[j:]
crate('肉','beefroll shrimp fishball duck nugget drumstick hotdog sushi'); crate('面包','jiaozi baozi shaomai hargow springroll pizza taco burger pancake waffle onigiri maki'); crate('蔬菜','tofu corn carrot broccoli lotus chili fries onionring'); crate('芝士','friedegg'); crate('甜点','cookie macaron donut marsh pudding icecream cupcake tower choco truffle brownie gummy lolly candy tangyuan eggtart'); s=s.replace("['空着', [], '#7a868c']","['果饮', ["+', '.join(f"'{f['s']}'" for f in PF_ if f['p'] in('soda','fruit'))+"], '#3a8ab0']",1); s=s.replace("['芝士', [","['蛋奶', [",1).replace("'以后放新食材'","'空的'")
