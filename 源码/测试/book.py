# 图鉴：翻开、进星球、翻四页、点开一张、合上；存档不丢；旧存档接得上
from playwright.sync_api import sync_playwright
from PIL import Image
import os
n=[0]
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':460,'height':800});e=[];g.on('pageerror',lambda x:e.append(str(x)[:300]));U='file:///'+os.path.abspath('game.html').replace(chr(92),'/');g.goto(U);g.wait_for_timeout(1500)
    g.evaluate("()=>{localStorage.clear();localStorage.setItem('dig-0a1b2c3d',JSON.stringify({seen:[...dig.ALL.filter((_,i)=>i%2===0),'黄金猪肘'],best:77}))}");g.reload();g.wait_for_timeout(3500);print('旧存档接上',g.evaluate("[dig.save.seen.length,dig.save.best,Object.keys(localStorage)]"))
    def shot(): g.screenshot(path=f'/tmp/k{n[0]}.png');n[0]+=1
    def tap(x,y,w=700): r=g.evaluate("(()=>{const r=document.getElementById('c').getBoundingClientRect();return [r.left,r.top,r.width/400]})()");g.mouse.click(r[0]+x*r[2],r[1]+y*r[2]);g.wait_for_timeout(w)
    shot();g.click('#book');g.wait_for_timeout(190);shot();g.wait_for_timeout(700);shot();tap(200,250);shot();print('页',g.evaluate("dig.book.page"))
    tap(26+14+82+37,76,190);shot();g.wait_for_timeout(500);shot();g.keyboard.press('ArrowRight');g.wait_for_timeout(600);shot();g.keyboard.press('ArrowRight');g.wait_for_timeout(600);shot()
    c=g.evaluate("(()=>{const l=dig.pageOf(3),i=l.findIndex(q=>dig.save.seen.includes(q.n));return dig.cell(i)})()");tap(*c,900);shot();print('点开',g.evaluate("dig.book.card&&dig.book.card.rev.n"));tap(200,650,300);print('合上卡片',g.evaluate("dig.book.card"))
    c=g.evaluate("(()=>{const l=dig.pageOf(3),i=l.findIndex(q=>!dig.save.seen.includes(q.n));return dig.cell(i)})()");tap(*c,200);print('没解锁的点不开',g.evaluate("dig.book.card"))
    tap(50,34);print('回星球',g.evaluate("dig.book.page"));tap(50,34);print('合上',g.evaluate("[dig.book,document.getElementById('panel').hidden]"))
    g.click('#go');g.wait_for_timeout(300);g.evaluate("()=>{const s=dig.s;s.things=[];s.gen.y=1e9;s.mode='up';s.y=5;s.tail=[{f:dig.FOODS[0],x:200,y:40,tilt:0,safe:9,pop:0}]}");g.wait_for_function("dig.s.show&&dig.s.show.open",timeout=30000);g.wait_for_timeout(400);shot();g.click('#book');g.wait_for_timeout(700);tap(50,34);print('从结算打开再回来',g.evaluate("[dig.s.mode,document.getElementById('panel').className]"))
    g.reload();g.wait_for_timeout(1500);print('刷新还在',g.evaluate("dig.save.seen.length"),e);b.close()
o=Image.new('RGB',(2300,1600))
for i in range(n[0]):o.paste(Image.open(f'/tmp/k{i}.png').convert('RGB'),(i%5*460,i//5*800))
o.save('/tmp/k.png')
