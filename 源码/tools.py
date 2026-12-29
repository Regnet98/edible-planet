# 新障碍物（厨具）+ 果冻黑影 + “新”字牌
from ui import *
from heroes import STEEL
from shapely.geometry import box
STL=[(0,'#23262e'),(.25,'#5b6470'),(.48,'#98a4b0'),(.7,'#d3dbe0'),(.88,'#f6fafb'),(1,'#ffffff')]
WD=[(0,'#3a1a08'),(.28,'#8a4e1e'),(.5,'#c98a46'),(.72,'#eebb78'),(.9,'#ffe2b0'),(1,'#fff6e0')]
def pin():
    s=Pan(-116,-30,116,30,51); gr=s.n(1.1); X,Y=s.X,s.Y; w=1-np.clip(.10*np.sin(Y*1.5+s.n(26)*3.2+X*.015)+.03,0,.16)[...,None]*np.array([.6,1,1.2])
    for q in(-1,1): put(s,LineString([(q*74,0),(q*104,0)]).buffer(8.5),RED_,.95,gloss=.9,tight=.7); put(s,LineString([(q*70,0),(q*77,0)]).buffer(5.5,cap_style='flat'),STL,1)
    put(s,box(-71,-22,71,22).buffer(4,join_style='round'),WD,1.05,detail=gr*.12,mul=w,gloss=.7,tight=.35); s.save('o_pin')
RED_=[(0,'#4a0c0c'),(.28,'#961a18'),(.52,'#cf3324'),(.74,'#ee6a42'),(.9,'#ffa27a'),(1,'#ffdcc0')]
def fork(): # 叉尖朝右，柄一直伸到画面外
    s=Pan(-330,-40,70,40,52); T=unary_union([LineString([(-2,y*.72),(14,y),(62,y)]).buffer(4.3) for y in(-25.5,-8.5,8.5,25.5)]); hd=P('M-46 -7 C-30 -8 -26 -30 -4 -30 L8 -30 L8 30 L-4 30 C-26 30 -30 8 -46 7Z')
    put(s,unary_union([box(-340,-9,-70,9),P('M-72 -9 C-60 -9 -56 -6 -40 -6 L-40 6 C-56 6 -60 9 -72 9Z').buffer(.5),hd,T]).buffer(1.5).buffer(-1.5),STL,.9,gloss=1.2,tight=1.1,detail=s.n(16)*.6); s.save('o_fork')
def whisk():
    s=Pan(-112,-44,104,44,53); put(s,LineString([(-98,0),(-24,0)]).buffer(10.5),RED_,.95,gloss=.9,tight=.7); put(s,LineString([(-26,0),(-10,0)]).buffer(8.5,cap_style='flat'),STL,1)
    for h in(39,25,10): 
        L=pts(f'M-10 -3 C10 -{h*.7} 40 -{h} 64 -{h} C98 -{h} 98 {h} 64 {h} C40 {h} 10 {h*.7} -10 3',50); 
        for a,b in((len(L)//2-1,len(L)),(0,len(L)//2+1)): put(s,LineString(L[a:b]).buffer(3.3),STL,1.1,gloss=1.2,tight=1,shadow=0,iw=.7)
    s.save('o_whisk')
JEL=[(0,'#050208'),(.35,'#0e0615'),(.6,'#1c0f28'),(.8,'#3a2350'),(.93,'#8a6aa8'),(1,'#efe0ff')]
def jelly(n): # 没见过的食材：亮晶晶的黑果冻
    a=np.asarray(Image.open(n+'.png').convert('RGBA'),np.float32)[...,3]/255; H,W=a.shape; p=lambda k:(-k)%4; a=np.pad(a,((0,p(H)),(0,p(W)))); m=np.clip((G(a,1.6)-.5)*2+.5,0,1); s=Flat(a.shape[1],a.shape[0],5); h=s.puff(m,1.05)
    s.lay(m,G(h,2.4),JEL,1.15,1.35,ink='#0a0310',iw=1.1,shadow=0,warm='#c0408a',wr=.38,ao=.18,spec=(1,.94,1)); e=edt(m>.5)/S; s.c+=(np.clip(1-np.abs(e-3.4)/2.2,0,1)*.16)[...,None]*np.array([.85,.6,1]); s.c=s.c[:H,:W]; s.a=a[:H,:W]; s.save(n+'_jel')
def badge():
    s=Pan(-34,-34,34,34,55); put(s,Point(0,0).buffer(28,quad_segs=30),[(0,'#6a0a0a'),(.3,'#a81814'),(.52,'#dc2c1c'),(.74,'#f4512f'),(.9,'#ff9672'),(1,'#ffe0d0')],.6,gloss=.8,tight=.8,ink='#6a0a0a',iw=.8)
    im=Image.open('masks/new1.png').convert('L'); b=im.getbbox(); im=im.crop(b); k=33*S/im.height; im=im.resize((round(im.width*k),round(im.height*k)),Image.LANCZOS); c=Image.new('L',(s.w,s.h)); c.paste(im,((s.w-im.width)//2,(s.h-im.height)//2)); m=np.asarray(c,np.float32)/255; s.lay(m,s.puff(m,.6),[(0,'#d8b49c'),(.5,'#fff3e2'),(1,'#ffffff')],.3,.2,ink='#8a1a10',iw=.2,shadow=.5); s.save('u_new')
if __name__=='__main__':
    pin(); fork(); whisk(); badge(); N=['f_pea','f_bacon','f_nurn','f_sausage','f_pretzel','f_schnitzel','f_cake','f_knuckle','f_nurn_l','f_sausage_l','f_bacon_l','f_cake_l']
    for n in N: jelly(n)
    o=Image.new('RGB',(1700,900),'#ecd9ba')
    for i,n in enumerate(['o_pin','o_fork','o_whisk','u_new']+[x+'_jel' for x in N]): a=Image.open(n+'.png').convert('RGBA'); a.thumbnail((400,210)); o.paste(a,(i%4*420+8,i//4*222+8),a)
    o.save('/tmp/t.png')
