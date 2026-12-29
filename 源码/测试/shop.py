# 餐厅样品：煎、切、上菜、滑动、研发机、去挖矿；价格表和传说编号
from playwright.sync_api import sync_playwright
from PIL import Image
import os
n=0
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':460,'height':800});e=[];g.on('pageerror',lambda x:e.append(str(x)[:300]));g.goto('file:///'+os.path.abspath('game.html').replace(chr(92),'/'));g.wait_for_timeout(3500)
    r=g.evaluate("(()=>{const r=document.getElementById('c').getBoundingClientRect();return [r.left,r.top,r.width/400]})()");P=lambda x,y:(r[0]+x*r[2],r[1]+y*r[2]);E=g.evaluate
    def shot():
        global n; g.screenshot(path=f'/tmp/h{n}.png');n+=1
    def tap(x,y,w=250): g.mouse.click(*P(x,y));g.wait_for_timeout(w)
    def pick(name): # 点冰窖里的食材
        i=E("n=>{const m=new Map();for(const f of dig.shop.stock)m.set(f.n,f.v);return [...m].sort((a,b)=>a[1]-b[1]).findIndex(q=>q[0]===n)}",name); E("i=>{dig.shop.tray=Math.max(0,i*64-150)}",i);g.wait_for_timeout(80);t=E("dig.shop.tray");tap(44+i*64-t,650)
    shot();g.click('#home');g.wait_for_timeout(400);g.wait_for_function("dig.shop&&dig.shop.line.length===3&&dig.shop.line.every(c=>!c.walk)",timeout=20000);g.wait_for_timeout(600);shot()
    E("()=>{const q=dig.shop,s=n=>q.stock.find(f=>f.n===n);q.line[0].f=s('培根');q.line[1].f=s('酸黄瓜');q.line[2].f=s('图林根香肠')}");g.wait_for_timeout(200)
    pick('培根');pick('图林根香肠');g.wait_for_timeout(900);shot();g.wait_for_function("dig.shop.pans[0].t>3.6");shot();tap(112,490);g.wait_for_timeout(500);print('盘子',E("dig.shop.plates.map(p=>p&&[p.f.n,p.q])"));g.wait_for_function("dig.shop.pans[1].t>6.8",timeout=20000);shot();tap(290,490,600);print('糊的',E("dig.shop.plates.map(p=>p&&[p.f.n,p.q])"))
    tap(128,360,650);shot();print('上菜后金币',E("[dig.shop.coins,dig.shop.served]"));g.wait_for_timeout(2500)
    pick('酸黄瓜');g.wait_for_timeout(500);tap(170,500);tap(170,500);shot();tap(170,500);tap(170,500);g.wait_for_timeout(600);print('切好',E("dig.shop.plates.map(p=>p&&[p.f.n,p.how])"));shot()
    # 手指滑：往右一段一段
    for _ in range(2):
        g.mouse.move(*P(300,520));g.mouse.down();g.mouse.move(*P(200,520),steps=4);g.mouse.move(*P(120,520),steps=4);g.mouse.up();g.wait_for_timeout(600)
    print('滑到',E("Math.round(dig.shop.cam)"));pick('培根');pick('扭结面包');g.wait_for_timeout(300);shot();tap(100,530,900);shot();g.wait_for_timeout(2600);print('研发完还给你',E("[dig.shop.lab,dig.shop.slot]"));shot()
    # 拖着放
    E("dig.shop.to=1");g.wait_for_timeout(700);E("dig.shop.tray=0");k=E("dig.shop.stock.length");i=E("(()=>{const m=new Map();for(const f of dig.shop.stock)m.set(f.n,f.v);return [...m].sort((a,b)=>a[1]-b[1]).findIndex(q=>q[0]==='培根')})()");g.mouse.move(*P(44+i*64,650));g.mouse.down();g.mouse.move(*P(44+i*64,600),steps=4);g.mouse.move(*P(290,490),steps=5);shot();g.mouse.up();g.wait_for_timeout(300);print('拖进右边的锅',E("dig.shop.pans.map(p=>p&&p.f.n)"))
    g.wait_for_timeout(300);tap(50,30,500);print('去挖矿',E("[dig.shop,dig.s.mode]"));E("(()=>{let f=new Map();return 1})()")
    # 价钱
    print(E("(()=>{const f={};for(const [n,[lo,hi]] of Object.entries(dig.LEG)){const a=Array.from({length:4000},(_,i)=>dig.legPrice(n,i*23+1)).sort((x,y)=>x-y);f[n]=[lo,hi,a[0],a[2000],a[3999],(a.filter(v=>v<=2000).length/40).toFixed(0)+'%'];if(a[0]<lo||a[3999]>hi)f[n].push('越界')}return JSON.stringify(f)})()"))
    print(e);b.close()
o=Image.new('RGB',(2760,1600))
for i in range(min(n,12)):o.paste(Image.open(f'/tmp/h{i}.png').convert('RGB'),(i%6*460,i//6*800))
o.save('/tmp/h.png')
