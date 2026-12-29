# 热度相关的三个声音：冒汽、锅盖落回去、喝到冰啤酒
import sfx_real as X, os
os.makedirs('snd_real',exist_ok=True); r=X.rec; o=X.onset
X.out('steam',X.mix(1.9,(0,r(153290,o(153290),1.7,.8,hp=500,lp=6500,fade=.7)),(0,r(234782,o(234782),.5,.35,hp=700,lp=6000,fade=.3))),-21)
X.out('lid',X.room(X.mix(1.0,(0,r(33926,o(33926),.8,1,lp=7000,fade=.3))),.05),-17)
X.out('ice',X.mix(1.2,(0,r(380273,o(380273),.5,.8,fade=.2)),(.04,r(405754,o(405754),.9,.7,hp=400,lp=8000,fade=.5))),-14)
for k in('steam','lid','ice'): os.replace(f'snd_real/{k}.mp3',f'snd/{k}.mp3')
