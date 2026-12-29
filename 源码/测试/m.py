from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);g=b.new_page(viewport={'width':460,'height':800});e=[];g.on('pageerror',lambda x:e.append(str(x)))
    g.add_init_script("window.P=[];window.D=0;const d=AudioContext.prototype.decodeAudioData;AudioContext.prototype.decodeAudioData=function(a,f,h){return d.call(this,a,x=>{D++;f(x)},h)};const s=AudioBufferSourceNode.prototype.start;AudioBufferSourceNode.prototype.start=function(...a){P.push(+this.buffer.duration.toFixed(2));return s.apply(this,a)}")
    g.goto('file:///'+__import__('os').path.abspath('game.html').replace(chr(92),'/')+'');g.wait_for_timeout(2000);g.click('#go');g.wait_for_timeout(900)
    g.evaluate("()=>{const s=dig.s;s.things=[{hard:'whisk',x:s.x,x0:s.x,y:s.y+20,w:62,h:34,move:0,ph:0}];P.length=0}");g.wait_for_timeout(500)
    print('解码',g.evaluate('D'),'撞杯掉头',g.evaluate("[dig.s.mode,P]"))
    g.evaluate("()=>{const s=dig.s;s.y=1500;s.safe=0;s.things=[{hard:'pot',x:s.x,x0:s.x,y:1480,w:62,h:34,move:0,ph:0}];P.length=0}");g.wait_for_timeout(500);print('上来撞杯',g.evaluate("P"),e);b.close()
