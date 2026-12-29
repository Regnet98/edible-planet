# 神秘层、烤焦层、传说食材的追逐、四种品级的弹窗
from playwright.sync_api import sync_playwright
from PIL import Image
import os
U='file:///'+os.path.abspath('game.html').replace(chr(92),'/'); n=[0]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);g=b.new_page(viewport={'width':460,'height':800});e=[];g.on('pageerror',lambda x:e.append(str(x)[:300]));g.on('console',lambda m:m.type=='error' and e.append(m.text[:200]));g.goto(U);g.wait_for_timeout(5000)
    def shot(): g.screenshot(path=f'/tmp/d{n[0]}.png');n[0]+=1
    print('图鉴',g.evaluate("dig.ALL.length"))
    g.click('#go');g.wait_for_timeout(300)
    # 走到神秘层前面、刚进去、亮开以后
    g.evaluate("""()=>{const s=dig.s;s.gen.leg=1e9;s.things=s.things.filter(t=>!t.legend);const z=s.myst[0];window.Z=z;s.mode='down';s.path=[];s.y=(z.a-9)*40;s.cam=s.y-190;window.iv=setInterval(()=>{for(const t of dig.s.things)if(Math.abs(t.y-dig.s.y)<60)t.gone=true},4)}""")
    g.wait_for_timeout(700);shot();g.wait_for_function("Z.open");g.wait_for_timeout(230);shot();g.wait_for_timeout(1100);shot()
    # 烤焦层
    g.evaluate("()=>{const s=dig.s;s.path=[];s.y=806*40;s.cam=s.y-190;s.lv=99;s.heat=8}");g.wait_for_timeout(1300);shot()
    # 传说食材：先看到，再冒感叹号，再逃
    g.evaluate("()=>{clearInterval(iv);const D=dig,s=D.s;s.mode='down';s.tail=[];s.things=[];s.path=[];s.gen.y=1e9;s.y=30*40;s.lv=0;s.heat=0;s.cam=s.y-190;s.myst=[];s.speed=230;s.lanes=[[0,200],[1e9,200]];s.things.push({f:D.special(D.FOODS[1],'b'),legend:true,x:200,x0:200,y:s.y+640,w:52,h:24,move:0,ph:1,lane:2})}")
    g.wait_for_function("dig.s.things[0].alert===undefined&&dig.s.things[0].y-dig.s.y<520");shot();g.wait_for_function("dig.s.things[0].alert!==undefined");g.wait_for_timeout(260);shot();g.wait_for_timeout(1900);shot()
    g.wait_for_function("dig.s.mode==='up'",timeout=40000);print('追了',g.evaluate("Math.round(dig.s.y/40-30)"),'米附近抓到');g.wait_for_timeout(250);shot()
    # 四种弹窗
    for f in ("D.FOODS[4]","D.special(D.FOODS[4],'c')","D.special(D.FULL[7],'x')","D.special(D.FOODS[1],'b')","D.special(D.SOUR[1],'b')","D.SOUR[2]","D.special(D.SOUR[0],'x')","D.special(D.FULL[7],'b')"):
        g.evaluate("""f=>{const D=dig,F=eval(f);D.reset();D.build();const s=D.s;s.things=[];s.gen.y=1e9;s.mode='up';s.y=5;s.tail=[{f:F,x:200,y:45,tilt:0,safe:9,pop:0}];D.save.seen=D.save.seen.filter(n=>n!==F.n)}""",f)
        g.wait_for_function("dig.s.mode==='air'&&dig.s.air.some(a=>a.t>1.2)",timeout=9000)
        q=g.evaluate("(()=>{const r=document.getElementById('c').getBoundingClientRect(),a=dig.s.air[0],k=r.width/400;return [r.left+k*a.x,r.top+k*a.y]})()");g.mouse.click(*q)
        g.wait_for_function("dig.s.show&&dig.s.show.stage==='reveal'&&dig.s.show.t>2.4",timeout=20000);shot()
        g.mouse.click(230,650);g.wait_for_timeout(200);assert g.evaluate("dig.s.show.stage")!='reveal'
    print(e[:4]);b.close()
o=Image.new('RGB',(1840,3200))
for i in range(n[0]):o.paste(Image.open(f'/tmp/d{i}.png').convert('RGB'),(i%4*460,i//4*800))
o.crop((0,0,1840,1600)).save('/tmp/da.png');o.crop((0,1600,1840,3200)).save('/tmp/db.png')
