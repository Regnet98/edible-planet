# 游戏中的暂停键、选音乐
i=s.index('<div id="pick">'); j=s.index('</div>\n    <button id="go">',i); pk=s[i:j+6]; s=s[:i]+s[j+6:].lstrip(); R('<div id="row"><button id="home">',pk+'\n    <div id="row"><button id="home">')
R('<button id="mute"','<button id="pause" aria-label="暂停" hidden><svg viewBox="0 0 24 24" width="24" height="24" fill="currentColor" aria-hidden="true"><rect x="5.5" y="4.5" width="4.6" height="15" rx="1.6"/><rect x="13.9" y="4.5" width="4.6" height="15" rx="1.6"/></svg></button><button id="mute"')
i=s.index('<div id="panel">'); s=s[:i]+'''<div id="pmenu" role="dialog" aria-modal="true" aria-label="暂停" hidden><div id="pcard"><h2>暂停</h2><p id="pwhere"></p><button id="pgo">继续</button><button id="pre">重新开始</button><button id="pbook">图鉴</button><button id="pquit">退出</button><button id="ptune"></button></div></div>
  '''+s[i:]
i=s.index("</style>",s.index("#panel.sheet #pick")); s=s[:i]+"""[data-p=soda] #panel.sheet p,[data-p=sweet] #panel.sheet p{line-height:3.1cqh;margin-top:1.7cqh}
#pause{flex:none;width:44px;height:44px;border:0;border-radius:50%;background:#fff8ecdd;color:#4a1424;display:grid;place-items:center;padding:0;margin-left:auto;margin-right:8px;pointer-events:auto;cursor:pointer}#pause[hidden]{display:none}
#pmenu{position:absolute;inset:0;z-index:6;display:flex;align-items:center;justify-content:center;background:#2a0f12a8}#pmenu[hidden]{display:none}
#pcard{width:80cqw;display:flex;flex-direction:column;align-items:center;gap:1.5cqh;padding:3.4cqh 5cqw 3.2cqh;background:var(--board) center/100% 100% no-repeat;color:var(--ink,#fff1cf);text-shadow:0 1.5px 0 var(--shade,#4a200a),0 0 6px var(--shade,#4a200a)}
#pcard h2{margin:0;font-weight:400;font-size:4.6cqh;line-height:1.15}#pcard p{margin:0;font-size:2.2cqh;line-height:1.3}
#pcard button{text-shadow:none;width:56cqw;min-height:44px;height:7cqh;border:0;border-radius:3.5cqh;font-size:3cqh;cursor:pointer;background:#fff6e4;color:#4a1424;box-shadow:0 .5cqh 0 #0004}#pcard button:active{transform:translateY(2px)}
#pcard #pgo{background:var(--bun) center/100% 100% no-repeat;box-shadow:none;height:9.6cqh;font-size:3.7cqh;color:#fffaf0;text-shadow:0 2px 5px #4a140ccc,0 0 10px #4a140c}#pcard #ptune{background:#ffeec4;color:#6a2c14;font-size:2.4cqh;height:5.6cqh}
"""+s[i:]
R("function hum() {","""// 音乐：原来那首照旧，另外三首是老曲子重新编的。自动就是跟着星球走
const TUNES = {auto: '跟着星球', old: '原来的', lull: '摇篮曲', jas: '茉莉花', canon: '卡农'}, OF = {sweet: 'lull', pot: 'jas', soda: 'canon', fruit: 'canon'};
const tuneNow = () => { const t = save.tune || 'auto'; return t !== 'auto' ? t : SH || LV && LV.st !== 'fly' ? 'old' : OF[PL] || 'old'; };
let PAUSE = false;
function hum() {""")
R("  set('bed', end ? .28 : .52); set('party', end ?","  const tn = tuneNow(), old = tn === 'old', q_ = PAUSE ? .55 : 1; for (const k of ['lull', 'jas', 'canon']) set(k, k === tn ? (end ? .5 : .72) * q_ : 0, .7);\n  set('bed', !old ? 0 : (end ? .28 : .52) * q_); set('party', !old ? 0 : PAUSE ? .1 : end ?")
R("set('drill', dig_ && S.y > 0","set('drill', dig_ && !PAUSE && S.y > 0")
R("  if (S.stop > 0) S.stop -= real; ","  $('pause').hidden = PAUSE || !!B || !['down', 'up', 'air'].includes(S.mode); if (PAUSE) { draw(B ? real : 0); hum(); return requestAnimationFrame(frame); }\n  if (S.stop > 0) S.stop -= real; ")
R("function openBook() { if (B) return;","""const TITLE0 = [$('title').textContent, $('text').textContent, $('go').textContent];
function pause() { if (PAUSE || B || !['down', 'up', 'air'].includes(S.mode)) return; PAUSE = true; showPause(); play('thump', .4); }
function showPause() { $('pwhere').textContent = PNAME(PL) + (S.mode === 'air' ? '，正在兜' : '，' + Math.max(0, Math.round(S.y / M)) + ' 米'); $('ptune').textContent = '音乐：' + TUNES[save.tune || 'auto']; $('pmenu').hidden = false; $('pgo').focus({preventScroll: true}); }
function unpause() { PAUSE = false; acc = 0; $('pmenu').hidden = true; document.activeElement?.blur(); }
function quit() { unpause(); reset(); $('title').classList.add('logo'); $('title').textContent = TITLE0[0]; $('text').textContent = TITLE0[1]; $('go').textContent = TITLE0[2]; $('panel').classList.remove('sheet'); $('home').hidden = false; $('panel').hidden = false; }
$('pause').addEventListener('click', pause); $('pgo').addEventListener('click', unpause); $('pre').addEventListener('click', () => { unpause(); start(); }); $('pquit').addEventListener('click', quit); $('pbook').addEventListener('click', () => { $('pmenu').hidden = true; openBook(); });
$('ptune').addEventListener('click', () => { const k = Object.keys(TUNES); save.tune = k[(k.indexOf(save.tune || 'auto') + 1) % k.length]; store(); $('ptune').textContent = '音乐：' + TUNES[save.tune]; });
addEventListener('keydown', e => { if (e.repeat || B || !(e.key === 'Escape' || e.key === 'p')) return; if (PAUSE) unpause(); else pause(); });
document.addEventListener('visibilitychange', () => { if (document.hidden) pause(); });
function openBook() { if (B) return;""")
R("B = null; $('panel').hidden = false; $('book').focus({preventScroll: true}); play('thump', .5); }","B = null; if (PAUSE) { showPause(); play('thump', .5); return; } $('panel').hidden = false; $('book').focus({preventScroll: true}); play('thump', .5); }")
# 暂停时在图鉴里换星球会打乱这一局，先不让换
R("if (i >= 0) { play('pop', .6); setPlanet(PORDER[i]); } return; }","if (i >= 0) { if (PAUSE) { beep(160, .12, 'sine', .06, 110); return; } play('pop', .6); setPlanet(PORDER[i]); } return; }")
R("label('点一颗，看它的食材'","label(PAUSE ? '挖完这一趟再换星球' : '点一颗，看它的食材'")
R("window.dig = {setPlanet,","window.dig = {tuneNow, get paused() { return PAUSE; }, setPlanet,")

R('下去：撞锅会加速','下去：撞发红光的会加速')
