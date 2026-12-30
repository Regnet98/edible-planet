# 界面换皮：字体、按钮、数字、挥网、声音
import glob,subprocess,os,re as _re
def small2(n,k=.5,q=88): i=Image.open(n+'.png').convert('RGBA'); return uri(i.resize((round(i.width*k),round(i.height*k)),Image.LANCZOS),q)
DW={}
bb=[Image.open(f'u_d{c}.png').convert('RGBA') for c in '0123456789']; H0=bb[0].height; _y=[i.split()[3].point(lambda v:255 if v>12 else 0).getbbox() for i in bb]; top,bot=min(b[1] for b in _y),max(b[3] for b in _y)
for c in '0123456789+':
    n='u_d'+('plus' if c=='+' else c); i=Image.open(n+'.png').convert('RGBA'); b=i.split()[3].point(lambda v:255 if v>200 else 0).getbbox(); cx=(b[0]+b[2])/2; hw=max(cx-b[0],b[2]-cx)+22; i2=i.crop((int(cx-hw),0,int(cx+hw),i.height));  i2=i2.crop((0,top,i2.width,bot)); ART[n]=uri(i2,90); DW[c]=(b[2]-b[0])+(4 if c=='1' else 2)
DIGH=bot-top
for n in('u_t_new','u_t_boss','u_t_perfect','u_t_record','u_t_title'):
    i=Image.open(n+'.png').convert('RGBA'); i=i.crop(i.split()[3].point(lambda v:255 if v>20 else 0).getbbox()); i=i.resize((round(i.width*.8),round(i.height*.8)),Image.LANCZOS); ART[n]=uri(i,88)
c=Image.open('u_coin.png').convert('RGBA'); ART['u_coin']=uri(c.resize((200,200),Image.LANCZOS),92)
exec(open('variants.py').read())
def warm(n):
    a=np.asarray(Image.open(n+'.png').convert('RGBA'),np.float32); l=a[...,:3].mean(-1,keepdims=True)/255; sat=(a[...,:3].max(-1,keepdims=True)-a[...,:3].min(-1,keepdims=True))/255; k=np.clip(1-sat*3,0,1)
    a[...,:3]=a[...,:3]*(1-k)+k*(np.array([[255,150,60]])*(.62+l)); return Image.fromarray(a.clip(0,255).astype('uint8'),'RGBA').save(n+'_w.png')
import numpy as np
warm('u_netback')
for n in('u_netback','u_netfront','u_rimback','u_rimfront','u_handle'): ART[n]=small2(n)
ART['u_netback']=small2('u_netback_w')
ART['u_hoop']=small2('u_hoop',1); ART['u_button']=small2('u_button',.6)
R("const open_ = src","const raw = {}, DIG = "+json.dumps(dict(h=DIGH,w=DW))+";\nconst open_ = src")
R("  img.mash = {c: art.mash};","  Object.assign(raw, art); img.mash = {c: art.mash};\n  await Promise.all([document.fonts.load('20px StarCN', '能吃的星球0123')]).catch(() => {});")
# 字体
s=_re.sub(r"system-ui,\"PingFang SC\",sans-serif|system-ui,sans-serif","StarCN,system-ui,sans-serif",s)
s=s.replace("font = '700 13px system-ui'","font = '15px StarCN,system-ui'")
R("g.lineWidth = p.size > 40 ? 10 : 5; g.strokeStyle = '#fff6d8'; g.strokeText(p.s, x, y);\n    g.fillStyle = '#3d1a10'","if (p.img) { const k = 1 + .5 * Math.exp(-(1.8 - p.life) * 9); pic(p.img, x, y, 104 * k, Math.min(1, p.life * 3)); continue; }\n    g.shadowColor = 'rgba(255,246,228,.95)'; g.shadowBlur = 10; g.fillStyle = p.s[0] === '+' ? '#d02c1c' : '#4a1424'; g.fillText(p.s, x, y); g.fillText(p.s, x, y); g.shadowBlur = 0")
R("s: '完美！', size: 64, life: 1.8}","s: '完美！', img: 'u_t_perfect', size: 64, life: 1.8}")
R("[392, 494, 587, 784].forEach((f, i) => setTimeout(() => beep(f, i === 3 ? .5 : .14, 'square', .07), i * 95));","play('perfect', 1);")
# 挥网：换成黄铜圈
i=s.index("      g.save(); g.translate(x, y); g.lineCap = 'butt';"); j=s.index("      g.restore();\n    }\n",i)
s=s[:i]+"""      g.save(); g.translate(x, y); g.lineCap = 'round';
      const D = (NET_R + 12) * 2 * (S.net ? 1.06 : 1); g.globalAlpha = ready ? 1 : .5; if (raw.u_hoop) g.drawImage(raw.u_hoop, -D / 2, -D / 2, D, D); g.globalAlpha = 1;
      if (!ready) for (const [c, w] of [['#fff6e4', 8], ['#d02c1c', 4]]) { g.strokeStyle = c; g.lineWidth = w; g.beginPath(); g.arc(0, 0, NET_R + 3.6, -Math.PI / 2, -Math.PI / 2 + (1 - S.cool / NET_COOL) * Math.PI * 2); g.stroke(); }   // 转满一圈就能再挥
"""+s[j:]
R("g.strokeStyle = '#ff5a00'; g.lineWidth = NET_R * 2; g.stroke(); g.restore();","g.strokeStyle = '#ffe9b8'; g.lineWidth = NET_R * 2; g.stroke(); g.restore();")
# 声音换掉
R("  beep(500, .16, 'sine', .06, 1100);","  play('swing', .8);")
R("beep(330 * Math.pow(1.12, Math.min(c, 14)), .09, 'triangle', .12);","play('pop', .8, {rate: step(c - 1)});")
R("  beep(220 * Math.pow(1.06, Math.min(S.combo, 22)), .1, 'square', .06);","  play('pop', .75, {rate: .85 * step(S.combo - 1)}); play('thump', .3, {rate: 1.3});")
R("  beep(90, .3, 'sawtooth', .08, 240);","  if (why[0] === '撞') { play('mug', .9); play('burst', .9); } else play('thump', .9);")
R("bits(t.x, t.y, 16, '#fff3d8'); beep(70, .2, 'sawtooth', .1, 40);","bits(t.x, t.y, 16, '#fff3d8'); play('mug', 1); play('burst', .7);")
R("beep(140, .16, 'sawtooth', .08, 50); drop(i);","play('mug', .8, {rate: 1.2}); drop(i);")
R("  beep(160, .4, 'sawtooth', .09, 700);","  play('burst', 1, {rate: .8}); play('burstair', .9, {rate: .7});   // 食材破土：真实录音")
R("beep(200, .25, 'square', .06, 640);","play('burst', .8); play('burstair', .7, {rate: .9});")
R("  if (c >= 5) { beep(90, .5, 'sawtooth', .12, 45); beep(440, .4, 'square', .06, 880); }\n  else beep(300 + c * 60, .16, 'triangle', .14);","  play('thump', Math.min(1, .5 + c * .1)); for (let i = 0; i < Math.min(c, 6); i++) play('coin' + i % 5, .6, {rate: step(i), at: .05 + i * .055}); if (c >= 5) play('perfect', .7, {at: .1});")
R("[660, 880].forEach((f, i) => setTimeout(() => beep(f, .16, 'triangle', .1), 120 + i * 90));","play('coin2', .9, {rate: 1.5, at: .2}); play('coin2', .9, {rate: 2, at: .3});")
R("  beep(120, .25, 'sawtooth', .05, 60);","  rig(); play('swing', .7, {rate: .7});")
R("/*SND*/",json.dumps({os.path.basename(f)[:-4]:base64.b64encode(open(f,'rb').read()).decode() for f in sorted(glob.glob('snd/*.mp3'))}))
# 静音按钮、开始按钮、小票
R('<button id="mute" aria-pressed="false">声音：开</button>','<button id="mute" aria-label="声音" aria-pressed="true"><svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 9.5v5h3.5L12 18.5v-13L7.5 9.5Z" fill="currentColor"/><path class="on" d="M15.5 9a4.2 4.2 0 0 1 0 6M18.3 6.4a8 8 0 0 1 0 11.2"/><path class="off" d="m16 9.5 5 5m0-5-5 5"/></svg></button>')
R("muted = !muted; e.currentTarget.textContent = '声音：' + (muted ? '关' : '开'); e.currentTarget.setAttribute('aria-pressed', muted);","muted = !muted; e.currentTarget.setAttribute('aria-pressed', !muted); if (bus) bus.disconnect(), muted || bus.connect(ac.destination);")
R('<h1 id="title">能吃的星球</h1>','<h1 id="title" class="logo">能吃的星球</h1>')
R("  $('title').textContent = sum ?","  $('title').classList.remove('logo'); $('title').textContent = sum ?")
R("reset();\nrequestAnimationFrame(frame);","document.documentElement.style.setProperty('--logo', `url(${ART.u_t_title})`); document.documentElement.style.setProperty('--bun', `url(${ART.u_button})`);\nreset();\nrequestAnimationFrame(frame);")
i=s.index("</style>",s.index("#stage{")); pass
s=s[:i]+f"""/*FONT*/
body,button,input{{font-family:StarCN,system-ui,sans-serif;font-synthesis:none;font-weight:400}}
#hud>div{{background:none;color:#4a1424;border:0;padding:4px 6px;font-size:25px;line-height:1.2;text-shadow:0 0 8px #fff6e4,0 0 3px #fff6e4}}
#hud button{{background:#fff8eccc;color:#4a1424;border:0;border-radius:50%;width:44px;height:44px;padding:0;display:grid;place-items:center}}
#mute[aria-pressed=true] .off,#mute[aria-pressed=false] .on{{display:none}}
#panel{{color:#4a1424;background:#fbefdadb}}
#panel p{{font-size:18px;line-height:1.7}}
#panel h1{{font-weight:400}}
#panel summary{{font-size:15px;opacity:1}}
.logo{{width:min(330px,88%);height:92px;background:var(--logo) center/contain no-repeat;font-size:0!important}}
#go{{width:236px;height:82px;padding:0 0 4px;border:0;border-radius:36px;background:var(--bun) center/100% 100% no-repeat;color:#fffaf0;font-size:33px;letter-spacing:.06em;text-shadow:0 2px 5px #4a140ccc,0 0 14px #6a2408;filter:drop-shadow(0 6px 7px #5a220855);transition:transform .09s,filter .09s}}
#go:hover{{filter:drop-shadow(0 8px 9px #5a220880) brightness(1.06)}}
#go:active{{transform:translateY(4px) scale(.965);filter:drop-shadow(0 2px 2px #5a220880)}}
#panel.sheet{{background:none;padding:32px 34px 8px;gap:2px;isolation:isolate;filter:drop-shadow(0 -3px 9px #5a22084d)}}
#panel.sheet::before{{content:"";position:absolute;inset:14px 20px -4px;z-index:-1;background:#fffaf0;border-radius:26px 26px 0 0}}
#panel.sheet h1{{font-size:30px;line-height:1.2}}
#panel.sheet #go{{height:76px;width:220px;font-size:31px}}
#panel.sheet p{{font-size:17px;line-height:25px;margin-bottom:4px}}
@media (prefers-reduced-motion:reduce){{#go{{transition:none}}}}
"""+s[i:]
# 只嵌入用得到的字
exec(open('flow.py').read())
exec(open('heat.py').read())
exec(open('air.py').read())
exec(open('dex.py').read())
exec(open('book.py').read())
exec(open('trip.py').read())
exec(open('price.py').read())
exec(open('earth.py').read())
exec(open('shop.py').read())
exec(open('score.py').read())
exec(open('cookbook.py').read())
exec(open('leave.py').read())
exec(open('diner.py').read())
exec(open('stove.py').read())
exec(open('till.py').read())
exec(open('dug.py').read())
exec(open('planets.py').read())
exec(open('pause.py').read())
txt=set(_re.sub(r'data:[^"\']+','',s))|set('0123456789+/×'); faces=''; miss=set(txt)
from fontTools.ttLib import TTFont
from fontTools import subset
for m in sorted(glob.glob('fonts/smiley-sans/files/*.woff2'),key=lambda f:('latin' not in f,f)):
    f=TTFont(m); cm=f.getBestCmap(); w=sorted(c for c in miss if ord(c) in cm and ord(c)>31)
    if not w: continue
    miss-=set(w); o=subset.Options(); o.flavor='woff2'; o.layout_features=['kern']; o.hinting=False; q=subset.Subsetter(o); q.populate(text=''.join(w)); q.subset(f); f.flavor='woff2'; b=io.BytesIO(); f.save(b)
    faces+=f"@font-face{{font-family:StarCN;font-weight:100 900;src:url(data:font/woff2;base64,{base64.b64encode(b.getvalue()).decode()}) format('woff2');unicode-range:{','.join('U+%X'%ord(c) for c in w)}}}\n"
R('/*FONT*/',faces); print('字体',len(faces)//1024,'KB 缺字',''.join(sorted(c for c in miss if ord(c)>127)))
s=s.replace("'#ff5a00'","'#e2463a'")
# 存档
import hashlib; KEY='dig-save'   # 德国星球定稿了：存档名字从此固定，更新不再清空图鉴
R("let save = {seen:","const KEY = '"+KEY+"';\ntry { if (!localStorage.getItem(KEY)) { const old = Object.keys(localStorage).find(k => /^dig-[0-9a-f]{8}$/.test(k)); if (old) localStorage.setItem(KEY, localStorage.getItem(old)); } } catch {}   // 上一版的图鉴接着用\nlet save = {seen:")
R("'dig-v2'","KEY",2)
R("const store = () =>","save.seen = save.seen.filter(n => ALL.includes(n)); try { for (const k of Object.keys(localStorage)) if (k.startsWith('dig-') && k !== KEY) localStorage.removeItem(k); } catch {}   // 旧版本的存档不要了\nconst store = () =>")
