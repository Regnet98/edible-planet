# 食材总表：每颗星球一张图，每种食材四个品级的图都是游戏里真的那张
from playwright.sync_api import sync_playwright
import os,html,json
os.makedirs('/mnt/user-data/outputs',exist_ok=True)
t=open('game.html').read().replace('window.dig = {','window.dig = {mini, kindOf, PNAME, globeOf, ',1); open('/tmp/chart_game.html','w').write(t)
JS="""async p=>{await dig.setPlanet(p);dig.save.seen=dig.ALL.slice();const out={},g=dig.globeOf(p);const L=[0,1,2,3].flatMap(l=>dig.kindOf(l).map(e=>[l,e]));
for(let k=0;k<3;k++){for(const [l,e] of L)dig.mini(e);await new Promise(r=>setTimeout(r,2200))}
const row=new Map();for(const [l,e] of L){const f=e.f,z=dig.zoneOf(f);if(!row.has(f.s))row.set(f.s,{z:z?dig.ZONES[z].n:'',boss:!!dig.knuckleOdds&&f.d>=300&&!z,d:f.d|0,c:[[],[],[],[]]});const pr=dig.LEG[e.n]?dig.LEG[e.n].join(' 到 '):dig.PRICE[e.n];row.get(f.s).c[l].push([e.n,pr,dig.mini(e).toDataURL()])}
const c=document.createElement('canvas');c.width=g.width;c.height=g.height;c.getContext('2d').drawImage(g,0,0);return {n:dig.PNAME(p),globe:c.toDataURL(),rows:[...row.values()]}}"""
COL=dict(mash='#c98a2c',sweet='#d8608c',pot='#c23a1c',soda='#2f8ab4',fruit='#4a9a34',burger='#c07a1c')
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page();pg.goto('file:///tmp/chart_game.html');pg.wait_for_timeout(3500);v=b.new_page(viewport={'width':1180,'height':900},device_scale_factor=1.5)
    for i,k in enumerate(COL):
        d=pg.evaluate(JS,k);rows=sorted(d['rows'],key=lambda r:(bool(r['z']),r['z'],r['d']));h='';last=None
        for r in rows:
            if r['z']!=last: h+=f"<tr class=z><td colspan=4>{'只在神秘层：'+r['z'] if r['z'] else '到处都有'}</td></tr>"; last=r['z']
            h+='<tr>'+''.join('<td class=k%d>'%j+'<div class=f>'+''.join(f"<figure><img src='{im}' {'class=s' if len(c)>1 else ''}><b>{html.escape(n)}</b><i>{pr if pr is not None else ''} 金币</i></figure>" for n,pr,im in c)+'</div></td>' for j,c in enumerate(r['c']))+'</tr>'
            if any(not c for c in r['c']) or any(x[1] is None for c in r['c'] for x in c): print('缺',k,[[x[:2] for x in c] for c in r['c']])
        v.set_content(f"""<style>body{{margin:0;padding:34px;width:1112px;background:#fdf3e0;font-family:'Noto Sans CJK SC';color:#4a1f14}}header{{display:flex;align-items:center;gap:22px;margin-bottom:18px}}header img{{height:120px}}h1{{margin:0;font-size:44px}}p{{margin:4px 0 0;font-size:20px}}table{{border-collapse:separate;border-spacing:8px;width:100%;table-layout:fixed}}th{{font-size:24px;color:#fff;padding:9px;border-radius:12px}}td{{border-radius:14px;padding:8px 4px 10px;text-align:center;vertical-align:middle}}.z td{{background:{COL[k]};color:#fff;font-size:21px;font-weight:700;padding:6px}}.k0{{background:#fffaf0}}.k1{{background:#ffe3c6}}.k2{{background:#dcefd0}}.k3{{background:#4a2d78;color:#ffe9a8}}.f{{display:flex;justify-content:center}}figure{{margin:0;flex:1}}img{{height:124px}}img.s{{height:96px}}b{{display:block;font-size:19px;line-height:1.3}}i{{font-style:normal;font-size:15px;opacity:.8}}</style>
<header><img src='{d['globe']}'><div><h1>{d['n']}</h1><p>{len(rows)} 种食材，四个等级一共 {sum(len(c) for r in rows for c in r['c'])} 张</p></div></header><table><tr><th style='background:#b98a52'>普通</th><th style='background:#c8482f'>稀有</th><th style='background:#2c6e47'>圣诞</th><th style='background:#6a3a94'>传说</th></tr>{h}</table>""");v.wait_for_timeout(700)
        v.locator('body').screenshot(path=f"/mnt/user-data/outputs/食材表{i+1}-{d['n']}.png"); print(d['n'],len(rows))
    b.close()
