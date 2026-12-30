# 把得意黑的字形拍成黑白图，给 type.py 当模子
from playwright.sync_api import sync_playwright
import os; F=os.path.abspath('fonts')+'/'
L={**{f'd{c}':c for c in '0123456789'},'dplus':'+','t_new':'新食材！','t_boss':'镇星之宝！','t_perfect':'完美！','t_record':'新纪录','t_title':'能吃的星球','new1':'新','fen':'分'}
h=f'<meta charset=utf-8><link rel=stylesheet href="file://{F}smiley-sans/index.css"><style>body{{margin:0;background:#000;color:#fff}}span{{display:inline-block;padding:44px 60px;line-height:1;font:italic 400 240px/1 "Smiley Sans";paint-order:stroke;stroke-linejoin:round;white-space:nowrap}}</style>'+''.join(f'<div><span id="{k}" style="-webkit-text-stroke:{17 if k[0]=="d" else 6}px #fff">{c}</span></div>' for k,c in L.items())
open('masks/m.html','w',encoding='utf8').write(h)
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1700,'height':900}); g.goto('file://'+os.path.abspath('masks/m.html')); g.evaluate("document.fonts.load('italic 400 40px \"Smiley Sans\"','新0')"); g.wait_for_timeout(900)
    for k in L: g.locator('#'+k).screenshot(path=f'masks/{k}.png')
os.remove('masks/m.html')
