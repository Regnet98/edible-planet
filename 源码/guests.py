# 餐厅的客人：和小厨师同一种捏法，眼睛和嘴在游戏里画，会看、会眨、会高兴
from heroes import *
sk=lambda a,b,c,d,e:[(0,a),(.28,b),(.52,c),(.75,d),(1,e)]
SKIN=dict(a=sk('#7a3420','#c67a56','#f0b08a','#ffd6b4','#fff4e6'),b=sk('#5a2612','#a8643a','#d8955f','#f4c08c','#ffe9cc'),c=sk('#2a120a','#5e3018','#8e5230','#bd8052','#ecc49c'))
C=lambda h,l=1.: (lambda c:[(0,'#%02x%02x%02x'%tuple(int(v*.30*255) for v in c)),(.3,'#%02x%02x%02x'%tuple(int(v*.66*255) for v in c)),(.55,h),(.78,'#%02x%02x%02x'%tuple(int((v+(1-v)*.34*l)*255) for v in c)),(1,'#%02x%02x%02x'%tuple(int((v+(1-v)*.82*l)*255) for v in c))])([int(h[i:i+2],16)/255 for i in(1,3,5)])
FACE='M-43 14 C-45 -18 -26 -32 0 -32 C26 -32 45 -18 43 14 C43 42 24 56 0 56 C-24 56 -43 42 -43 14Z'
SHO='M-24 46 C-46 50 -68 56 -74 78 L-77 104 L77 104 L74 78 C68 56 46 50 24 46Z'
def hair(s,ge,h,a=.42,k=.9,st=.16,**kw): # 一缕一缕的头发
    f=np.sin((s.X*math.cos(a)+s.Y*math.sin(a))*1.05+1.3*np.sin(s.Y*.09+s.X*.03)); return put(s,ge,C(h),k,gloss=.55,tight=.35,detail=f*.55,mul=1-(np.clip(-f,0,1)*st)[...,None]*np.ones(3),**kw)
def base(seed,skin,cloth,ears=True):
    s=new(seed); put(s,P(SHO),cloth,.5,gloss=.35,tight=.25,shadow=.3)
    put(s,P('M-15 40 L15 40 L18 62 Q0 72 -18 62Z'),skin,.7,gloss=.3,tight=.3)
    if ears:
        for q in(-1,1): put(s,P(f'M{q*38} 2 C{q*50} -4 {q*55} 6 {q*52} 16 C{q*50} 24 {q*42} 24 {q*38} 18Z'),skin,.9,gloss=.4,tight=.4)
    return s
def face(s,skin,nose=8.5):
    put(s,P(FACE),skin,.75,gloss=.5,tight=.35)
    for q in(-1,1): k=np.exp(-(((s.X-q*28)/11)**2+((s.Y-26)/8)**2)); s.c=s.c*(1-(k*.32)[...,None]*np.array([.05,.75,.75]))
    put(s,Point(0,20).buffer(nose),skin,1.1,gloss=.8,tight=.8,shadow=.4)
def oma():
    s=base(61,SKIN['a'],C('#8a6fb0')); G_='#d9d3cc'; back=Pan(-84,-128,84,100,1)
    hair(s,Point(0,-62).buffer(22),G_,.9); hair(s,P('M-49 14 C-58 -34 -30 -56 0 -56 C30 -56 58 -34 49 14 C46 0 40 -8 34 -12 L-34 -12 C-40 -8 -46 0 -49 14Z'),G_)
    face(s,SKIN['a']); hair(s,P('M-46 6 C-52 -30 -28 -50 0 -50 C28 -50 52 -30 46 6 C40 -12 24 -24 0 -27 C-24 -24 -40 -12 -46 6Z'),G_,1.2)
    put(s,P('M-24 50 C-10 64 10 64 24 50 L34 58 C16 80 -16 80 -34 58Z'),C('#f3ead8'),.8,gloss=.3,tight=.3); put(s,Point(0,72).buffer(6),RED,1.1,gloss=.9); s.save('g_oma')
def student():
    s=base(62,SKIN['b'],C('#2f8f8a')); 
    for q in(-1,1): put(s,P(f'M{q*34} 52 L{q*50} 56 L{q*46} 104 L{q*30} 104Z'),C('#c8582a'),.7,gloss=.4,tight=.3)
    hair(s,P('M-47 20 C-54 -20 -40 -40 0 -40 C40 -40 54 -20 47 20 C44 6 40 0 36 -4 L-36 -4 C-40 0 -44 6 -47 20Z'),'#4a2a18'); face(s,SKIN['b'],8)
    put(s,P('M-49 -14 C-54 -66 -24 -82 0 -82 C24 -82 54 -66 49 -14Z'),C('#f0a22c'),.8,gloss=.25,tight=.2,detail=np.sin(s.X*.8)*.9,mul=1-(np.clip(np.cos(s.X*.8),0,1)*.10)[...,None]*np.ones(3)); put(s,band(-18,43,9),C('#e08a18'),.9,gloss=.25,tight=.2,detail=np.sin(s.X*1.0)*.9)
    put(s,Point(0,-88).buffer(12),C('#fff2dc'),1,gloss=.2,tight=.2,detail=s.n(1.1)*1.0)
    for x,y in((-24,14),(-18,20),(-30,20),(24,14),(18,20),(30,20)): k=np.exp(-((s.X-x)**2+(s.Y-y)**2)/1.8); s.c=s.c*(1-(k*.42)[...,None]*np.array([.5,.8,1]))
    s.save('g_student')
def opa():
    s=base(63,SKIN['a'],C('#f4ecdc'))
    for q in(-1,1): put(s,P(f'M{q*26} 52 L{q*40} 54 L{q*36} 104 L{q*22} 104Z'),C('#6a4a2a'),.8,gloss=.5,tight=.4)
    face(s,SKIN['a'],10.5); hair(s,P('M-48 8 C-46 22 -34 26 -22 25 C-10 24 10 24 22 25 C34 26 46 22 48 8 C56 40 46 80 0 88 C-46 80 -56 40 -48 8Z'),'#b8622c',.1,.9)
    m=P('M-15 41 C-8 36 8 36 15 41 C12 50 -12 50 -15 41Z'); k=s.mask(m); s.c=s.c*(1-k[...,None])+np.array([.30,.09,.08])*k[...,None]
    hair(s,P('M0 26 C-10 22 -26 26 -36 40 C-24 42 -8 42 0 35 C8 42 24 42 36 40 C26 26 10 22 0 26Z'),'#c8703a',.3,1.1); put(s,Point(0,20).buffer(10.5),SKIN['a'],1.1,gloss=.8,tight=.8)
    put(s,P('M-40 -28 C-38 -70 -20 -84 -6 -76 C0 -72 8 -72 12 -76 C28 -84 38 -66 40 -28Z'),C('#4a7a42'),.8,gloss=.25,tight=.2,detail=s.n(1.2)*.4); put(s,P('M-60 -20 C-40 -34 40 -34 60 -20 C64 -12 40 -14 0 -14 C-40 -14 -64 -12 -60 -20Z'),C('#4a7a42'),.8,gloss=.25,tight=.2,detail=s.n(1.2)*.4); put(s,band(-35,37,5),C('#c23a24'),.9,gloss=.4,tight=.3)
    put(s,P('M30 -34 C40 -60 52 -84 66 -96 C68 -76 58 -52 38 -34Z'),C('#fff2dc'),.7,gloss=.4,tight=.3,detail=np.sin((s.X+s.Y)*1.3)*.5); s.save('g_opa')
def tourist():
    s=base(64,SKIN['a'],C('#e2553a')); H='#eab84a'
    for x,y in((-46,64),(-20,78),(6,86),(32,76),(54,68),(-30,96),(24,98),(-58,86),(60,90)): k=np.clip((5-np.hypot(s.X-x,s.Y-y))*1.5,0,1)*(s.a>.5); s.c=s.c*(1-k[...,None])+np.array([1,.95,.86])*(k*s.c.max(-1)**.3)[...,None]
    for q in(-1,1):
        for i in range(5): hair(s,Point(q*(47+i*1.6),18+i*13).buffer(10.5-i*.5),H,.5*q)
        put(s,band(80,3,4).buffer(1) if False else Point(q*54,80).buffer(5.5),C('#2f8f8a'),1)
    face(s,SKIN['a'],7.5); hair(s,P('M-46 14 C-52 -28 -28 -44 0 -44 C28 -44 52 -28 46 14 C44 -6 30 -20 4 -26 C-10 -14 -36 -10 -46 14Z'),H,.5,1.1)
    st=dict(gloss=.25,tight=.2,detail=np.sin(s.Y*1.5)*.6+np.sin(s.X*1.2)*.4); put(s,P('M-78 -26 C-60 -44 60 -44 78 -26 C82 -14 50 -20 0 -20 C-50 -20 -82 -14 -78 -26Z'),C('#f2d9a0'),.8,**st); put(s,P('M-38 -32 C-40 -78 -20 -84 0 -84 C20 -84 40 -78 38 -32Z'),C('#f2d9a0'),.8,**st); put(s,band(-39,34,5.5),C('#e2553a'),.9,gloss=.5); s.save('g_tourist')
def boss():
    s=base(65,SKIN['c'],C('#39456a')); put(s,P('M-17 50 L17 50 L0 104Z'),C('#f6efe2'),.6,gloss=.3,tight=.3); put(s,P('M-6 60 L6 60 L9 92 L0 104 L-9 92Z'),RED,.9,gloss=.6,tight=.5); put(s,P('M-8 52 L8 52 L5 63 L-5 63Z'),RED,1,gloss=.6)
    for q in(-1,1): put(s,P(f'M{q*20} 47 L{q*38} 54 L{q*30} 80 L{q*4} 104 L{q*12} 74Z'),C('#2c3654'),.6,gloss=.35,tight=.3)
    face(s,SKIN['c'],9); hair(s,P('M-46 8 C-54 -36 -26 -58 6 -56 C38 -54 52 -30 46 8 C44 -10 38 -18 30 -22 C6 -20 -18 -26 -30 -22 C-40 -16 -44 -8 -46 8Z'),'#2a1a18',1.2,1.1); s.save('g_boss')
if __name__=='__main__':
    L=(oma,student,opa,tourist,boss)
    for f in L: f()
    o=Image.new('RGB',(1750,480),'#f3dcb4')
    for i,n in enumerate(('oma','student','opa','tourist','boss')): a=Image.open(f'g_{n}.png').resize((350,475)); o.paste(a,(i*350,4),a)
    o.save('/tmp/v.png')
