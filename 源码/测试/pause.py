# 暂停键、选音乐、暂停里看图鉴
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);pg=b.new_page(viewport={'width':412,'height':760});e=[];pg.on('pageerror',lambda x:e.append(str(x)[:300]))
    pg.goto('file://'+os.path.abspath('game.html'));pg.wait_for_timeout(3000);q=pg.evaluate
    pg.screenshot(path='p0.png');q("dig.setPlanet('sweet')");pg.wait_for_timeout(500);pg.click('#go');pg.wait_for_timeout(1500);pg.click('#pause');y=q("dig.s.y");pg.wait_for_timeout(700);assert q("dig.s.y")==y and q("dig.paused");pg.screenshot(path='p1.png')
    pg.click('#pbook');pg.wait_for_timeout(900);assert q("!!dig.book");pg.keyboard.press('Escape');pg.wait_for_timeout(900)
    if q("!!dig.book"): pg.keyboard.press('Escape');pg.wait_for_timeout(600)
    assert q("dig.paused&&!document.getElementById('pmenu').hidden"),'图鉴关上要回到暂停'
    n=[]
    for _ in range(5): pg.click('#ptune');n.append(q("dig.tuneNow()"))
    print('音乐',n);pg.click('#pgo');pg.wait_for_timeout(500);assert q("dig.s.y")>y;pg.keyboard.press('p');assert q("dig.paused");pg.click('#pre');pg.wait_for_timeout(200);assert q("dig.s.y")<200 and not q("dig.paused")
    pg.keyboard.press('Escape');pg.click('#pquit');pg.wait_for_timeout(400);assert q("dig.s.mode")=='menu';pg.screenshot(path='p2.png');pg.click('#go');pg.wait_for_timeout(400);assert q("dig.s.mode")=='down'
    for i,k in enumerate(('pot','soda','fruit','burger','mash')): q("k=>dig.setPlanet(k)",k);pg.wait_for_timeout(500);q("dig.start()");pg.wait_for_timeout(900);pg.click('#pause');pg.wait_for_timeout(200);pg.screenshot(path=f'p{3+i}.png');pg.click('#pgo')
    print('错误',e);b.close()
