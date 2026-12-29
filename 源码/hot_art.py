# 铁锅拆成锅身和锅盖、蒸汽、烧红的钻头
from tools import *
IR=[(0,'#0e0f12'),(.28,'#26282e'),(.52,'#474a52'),(.75,'#80848c'),(1,'#d2d4d4')]
def pot():
    s=Pan(-96,-56,96,60,20)
    for q in(-1,1): put(s,LineString([(q*58,-14),(q*80,-16),(q*82,4),(q*60,6)]).buffer(6.5),IR,1)
    put(s,P('M-62 -24 L62 -24 C64 14 52 50 26 52 L-26 52 C-52 50 -64 14 -62 -24Z'),IR,.85,gloss=.8,tight=.5,detail=s.n(1.6)*.22); el=lambda w,h,y:P(f'M{-w} {y} C{-w} {y-h*1.33} {w} {y-h*1.33} {w} {y} C{w} {y+h*1.33} {-w} {y+h*1.33} {-w} {y}Z')
    put(s,el(66,9,-27),IR,1); put(s,el(57,5.6,-28),[(0,'#3a1606'),(.5,'#a4501a'),(1,'#f0a040')],.5,gloss=.8,shadow=0); s.save('o_potb')
    s=Pan(-70,-34,70,18,21); put(s,P('M-60 4 C-52 -20 52 -20 60 4 C40 13 -40 13 -60 4Z'),IR,.85,gloss=1,tight=.7); put(s,Point(0,-19).buffer(7),BRASS,1.1); s.save('o_potl')
def puff(): # 一团有体积的白汽，底下带点灰紫，在浅色土豆泥上也看得见
    n=256; y,x=np.mgrid[0:n,0:n].astype(np.float32); x=(x-n/2)/(n/2); y=(y-n/2)/(n/2); a=np.zeros((n,n),np.float32); h=a.copy()
    for cx,cy,r in((0,.10,.50),(-.34,.16,.36),(.35,.14,.38),(-.17,-.24,.40),(.21,-.22,.42)): d=np.hypot(x-cx,y-cy)/r; a=np.maximum(a,np.clip((1-d)/.30,0,1)); h=np.maximum(h,np.sqrt(np.clip(1-d*d,0,1))*r)
    a=G(a,5); h=G(h,7); gy,gx=np.gradient(h,2/n); l=np.clip(.80-.34*gx-.42*gy,0,1); c=ramp(l,[(0,'#9a86a0'),(.45,'#cfc2d2'),(.72,'#fbf6fb'),(1,'#ffffff')]); Image.fromarray((np.clip(np.dstack([c,a*.96]),0,1)*255).astype(np.uint8)).save('o_puff.png')
def hot():
    a=np.asarray(Image.open('chef.png').convert('RGBA'),np.float32)/255; H,W=a.shape[:2]; Y=np.arange(H)[:,None]/4-128; c=a[...,:3]; l=np.clip((c@np.array([.3,.55,.15])-.15)*1.15,0,1); t=np.clip((-40-Y)/70,0,1)
    n=ramp(l,[(0,'#5a0402'),(.3,'#a81004'),(.55,'#e42a08'),(.80,'#ff5a14'),(1,'#ffb347')]); Image.fromarray((np.clip(np.dstack([n,a[...,3]*np.clip(t*1.6,0,1)]),0,1)*255).astype(np.uint8)).save('chef_hot.png')
if __name__=='__main__':
    pot(); puff(); hot(); o=Image.new('RGB',(1300,400),'#ead7b6')
    for i,n in enumerate(['o_potb','o_potl','chef','chef_hot','o_puff']): b=Image.open(n+'.png').convert('RGBA'); b.thumbnail((210,380)); o.paste(b,(i*215+4,6),b)
    b=Image.open('o_potb.png');d=Image.open('o_potl.png');o.save('/tmp/h.png')
