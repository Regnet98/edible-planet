from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1900,'height':1500});e=[];g.on('pageerror',lambda x:e.append(str(x)));g.on('console',lambda m:m.type=='error' and e.append(m.text))
    g.goto('file:///'+__import__('os').path.abspath('game.html').replace(chr(92),'/')+'');g.wait_for_timeout(2500)
    u=g.evaluate("""async()=>{const D=dig,c=document.createElement('canvas');c.width=1900;c.height=1500;const q=c.getContext('2d');q.fillStyle='#ead7b6';q.fillRect(0,0,1900,1500);
     const rows=[['','','idle'],['','cool','idle'],['','cool','shock'],['','love','idle'],['','cry','idle'],['','mad','idle'],['c','','idle'],['c','cool','sleep'],['l','','idle'],['l','cool','idle']];
     const fs=D.FULL.map(f=>rows.map(r=>[D.special(f,r[0],r[1]),r[2]]));await new Promise(r=>setTimeout(r,3500));
     fs.forEach((L,i)=>L.forEach(([f,st],j)=>{if(rows[j][0]==='l'&&f.body!=='l')return;const m=D.img[f.s+'-'+st];if(!m)return console.error('缺 '+f.s+'-'+st);const k=.62;q.save();q.translate(120+i*236,95+j*147);q.scale(k*(f.s.startsWith('cake')?.72:1),k*(f.s.startsWith('cake')?.72:1));q.drawImage(m.c,m.x,m.y,m.w,m.h);q.restore()}));return c.toDataURL()}""")
    import base64;open('/tmp/spx.png','wb').write(base64.b64decode(u.split(',')[1]));print(e[:5]);b.close()
