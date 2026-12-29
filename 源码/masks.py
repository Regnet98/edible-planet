from playwright.sync_api import sync_playwright
import os; F=os.path.abspath('fonts')+'/'
L={**{f'd{c}':(c,'Titan One',400) for c in '0123456789'},'dplus':('+','Titan One',400),'t_new':('新食材！','Noto Sans SC',900),'t_boss':('镇星之宝！','Noto Sans SC',900),'t_perfect':('完美！','Noto Sans SC',900),'t_record':('新纪录','Noto Sans SC',900),'t_title':('能吃的星球','Noto Sans SC',900)}
h=f'<meta charset=utf-8><link rel=stylesheet href="file://{F}noto-sans-sc/900.css"><link rel=stylesheet href="file://{F}titan-one/index.css"><style>body{{margin:0;background:#000;color:#fff}}span{{display:inline-block;padding:44px;line-height:1;font-size:240px;white-space:nowrap}}</style>'+''.join(f'<div><span id="{k}" style="font-family:\'{f}\';font-weight:{w}">{c}</span></div>' for k,(c,f,w) in L.items())
open('/tmp/m.html','w').write(h)
import json
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1500,'height':900});pg.goto('file:///tmp/m.html');pg.wait_for_timeout(1500)
    for k in L: pg.locator('#'+k).screenshot(path=f'masks/{k}.png')
