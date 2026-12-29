import sys, numpy as np, math
from cook import *
from cook import Pan
STEEL=[(0,'#4a3a3a'),(.3,'#8d817d'),(.55,'#c9beb4'),(.8,'#f3ebdf'),(1,'#fffdf7')]
BRASS=[(0,'#7a3a08'),(.4,'#c67a1a'),(.7,'#efb446'),(1,'#ffeeb0')]
CREAM=[(0,'#a87a5a'),(.3,'#d9b893'),(.55,'#f3e0c4'),(.8,'#fff6e6'),(1,'#fffefa')]
RED=[(0,'#4a0c0c'),(.28,'#961a18'),(.52,'#d03a26'),(.74,'#ee6a42'),(.9,'#ffa27a'),(1,'#ffdcc0')]
P=lambda d,n=16: geo(d) if False else Polygon(pts(d,n)).buffer(0)
def new(seed): return Pan(-84,-128,84,100,seed)
def put(s,ge,rp,k=.9,**kw):
    m=s.mask(ge); a=dict(gloss=.9,tight=1.1,shadow=.55); a.update(kw); d=a.pop('detail',0); s.lay(m,s.puff(m,k),rp,a.pop('gloss'),a.pop('tight'),d,**a); return m
def spiral(s,ge,rp,step=17,sl=.42,dark=(.55,.6,.6),**kw):
    w=(s.Y-s.X*sl)/step; g=np.abs(w-np.round(w)); return put(s,ge,rp,1.1,detail=np.clip(g*2,0,1)*3.4,mul=1-np.clip(1-g/.15,0,1)[...,None]*np.array(dark),**kw)
band=lambda y,w,h:P(f'M{-w} {y-h} L{w} {y-h} Q{w+h} {y-h} {w+h} {y} Q{w+h} {y+h} {w} {y+h} L{-w} {y+h} Q{-w-h} {y+h} {-w-h} {y} Q{-w-h} {y-h} {-w} {y-h}Z')
def pot():
    s=new(1)
    for q in(-1,1): put(s,LineString([(q*40,-4),(q*60,-6),(q*62,16),(q*41,18)]).buffer(6,join_style='round'),[(0,'#1c0d0c'),(.5,'#4a2a24'),(.8,'#8a5a4a'),(1,'#d8b09a')],1)
    spiral(s,P('M-31 -28 L-3 -112 Q0 -119 3 -112 L31 -28Z'),STEEL,18)
    put(s,P('M-46 -24 L46 -24 L45 34 Q43 74 0 74 Q-43 74 -45 34Z'),RED,.85,detail=s.n(10)*.3); put(s,band(-27,46,6.5),BRASS,1)
    s.save('h1')
def chef():
    s=new(2)
    put(s,P('M-28 50 C-40 58 -42 74 -34 84 C-24 96 24 96 34 84 C42 74 40 58 28 50Z'),CREAM,.8)
    put(s,P('M-43 14 C-45 -16 -24 -26 0 -26 C24 -26 45 -16 43 14 C43 44 22 58 0 58 C-22 58 -43 44 -43 14Z'),[(0,'#7a3420'),(.28,'#c06a42'),(.52,'#eba070'),(.75,'#ffc89c'),(1,'#fff0dc')],.8,gloss=.55,tight=.4)
    put(s,P('M-38 50 C-18 62 18 62 38 50 L40 60 C26 68 18 70 12 70 L20 90 L2 76 L-16 92 L-12 70 C-22 70 -32 66 -40 60Z'),RED,.8,gloss=.4,tight=.3)
    spiral(s,P('M-38 -34 C-50 -56 -30 -70 -20 -82 C-10 -94 -6 -106 -2 -120 Q0 -124 2 -120 C6 -106 10 -94 20 -82 C30 -70 50 -56 38 -34Z'),CREAM,19,.5,(.28,.40,.52),gloss=.5,tight=.35)
    put(s,band(-28,37,8.5),CREAM,.9,gloss=.4,tight=.3)
    put(s,P('M0 30 C-8 22 -20 24 -28 32 C-34 38 -42 36 -44 30 C-44 46 -26 50 -14 45 C-6 42 -2 38 0 36 C2 38 6 42 14 45 C26 50 44 46 44 30 C42 36 34 38 28 32 C20 24 8 22 0 30Z'),[(0,'#1e0c08'),(.5,'#54260f'),(.8,'#9a5426'),(1,'#d99a5c')],1,gloss=.7,tight=.5)
    put(s,Point(0,24).buffer(9.5),[(0,'#8a3220'),(.4,'#e07a54'),(.7,'#ffb08a'),(1,'#fff0e0')],1.1,gloss=.8,tight=.8,shadow=.35)
    s.save('h2')
def spoon():
    s=new(3); h=unary_union([LineString([(0,30),(0,60)]).buffer(6.5),P('M-6 54 C-8 70 -13 78 -12 88 Q-10 98 0 98 Q10 98 12 88 C13 78 8 70 6 54Z')]).buffer(2).buffer(-2); put(s,h,STEEL,1)
    b=P('M0 -120 C26 -112 47 -72 47 -30 C47 4 28 34 0 38 C-28 34 -47 4 -47 -30 C-47 -72 -26 -112 0 -120Z',24); put(s,b,STEEL,1,ink='#4a2c22',warm='#ffc070',wr=.5)
    m=s.mask(b.buffer(-7)); s.lay(m,s.puff(m,.62),[(0,'#5a4038'),(.3,'#a08a7c'),(.52,'#d3c3b0'),(.76,'#f8efdd'),(1,'#ffffff')],1,1.3,ink='#8d817d',iw=.8,shadow=0,warm='#ffb860',wr=.42)
    put(s,P('M-22 30 C-8 40 8 40 22 30 L25 41 C16 48 12 49 8 50 L30 74 L14 72 L8 82 L-2 52 C-12 51 -20 48 -25 41Z'),RED,.9,gloss=.4,tight=.3); put(s,Point(4,46).buffer(8),RED,1,gloss=.4,tight=.3)
    s.save('h3')
def mill():
    s=new(4); wood=[(0,'#2c1007'),(.28,'#6a3013'),(.52,'#a85a25'),(.75,'#d98f46'),(1,'#ffd898')]
    put(s,LineString([(26,2),(56,-6),(62,-30)]).buffer(4.2),STEEL,1); put(s,Point(62,-36).buffer(10),wood,1.1)
    gr=G(s.r.standard_normal(s.X.shape).astype(np.float32),(S*14,S*.9)); gr/=gr.std()
    spiral(s,P('M-27 -34 L-3 -114 Q0 -121 3 -114 L27 -34Z'),STEEL,17)
    put(s,Point(0,90).buffer(9),BRASS,1.1)
    put(s,P('M-31 -30 C-35 -14 -23 -8 -22 2 C-22 10 -42 20 -43 48 C-43 74 -30 84 -22 85 L22 85 C30 84 43 74 43 48 C42 20 22 10 22 2 C23 -8 35 -14 31 -30Z'),wood,.95,mul=1-np.clip(gr*.07,-.08,.2)[...,None]*np.array([.7,1,1.1])); put(s,band(-31,30,7),STEEL,1); put(s,band(3,20,3.4),BRASS,1)
    s.save('h4')
def mole():
    s=new(5); fur=[(0,'#1d1418'),(.28,'#43343a'),(.52,'#6f5a60'),(.75,'#a28b8c'),(1,'#dccac4')]; pink=[(0,'#8a3a34'),(.35,'#d9807a'),(.65,'#ffb6a8'),(1,'#ffe8de')]
    f=G(s.r.standard_normal(s.X.shape).astype(np.float32),(S*2.4,S*.5)); f/=f.std()
    for q in(-1,1):
        for a in(-1,0,1): put(s,P(f'M{q*(44+a*2)} {14+a*9} L{q*(74-abs(a)*5)} {-2+a*13} L{q*(46+a*2)} {27+a*9}Z'),CREAM,.8,shadow=0)
    put(s,P('M-47 32 C-51 -8 -30 -32 0 -32 C30 -32 51 -8 47 32 C45 70 26 92 0 92 C-26 92 -45 70 -47 32Z'),fur,.75,gloss=.35,tight=.15,detail=f*.13)
    for q in(-1,1): put(s,P(f'M{q*36} 6 C{q*54} 2 {q*60} 14 {q*56} 26 C{q*52} 36 {q*38} 34 {q*34} 26 C{q*31} 18 {q*31} 10 {q*36} 6Z'),pink,.9,gloss=.5,tight=.4)
    put(s,P('M-24 48 C-10 54 10 54 24 48 C30 66 22 82 0 92 C-22 82 -30 66 -24 48Z'),CREAM,.55,gloss=.3,tight=.2)
    put(s,P('M-17 28 C-17 18 -8 14 0 14 C8 14 17 18 17 28 C17 38 8 43 0 43 C-8 43 -17 38 -17 28Z'),[(0,'#6a4a48'),(.4,'#b8968e'),(.7,'#e2c8bc'),(1,'#fff2e8')],.9,gloss=.4,tight=.3); put(s,P('M-8 21 C-8 15 8 15 8 21 C8 28 3 30 0 30 C-3 30 -8 28 -8 21Z'),pink,1.1,shadow=.4)
    cop=[(0,'#4a1a0a'),(.28,'#98421c'),(.52,'#d27236'),(.75,'#f5a964'),(1,'#ffe6c6')]
    spiral(s,P('M-37 -26 L-10 -74 Q-7 -82 -6 -92 L-3 -116 Q0 -122 3 -116 L6 -92 Q7 -82 10 -74 L37 -26Z'),cop,16); put(s,band(-24,38,6),cop,1)
    s.save('h5')
if __name__=='__main__':
    for f in(pot,chef,spoon,mill,mole): f()
    o=Image.new('RGB',(1750,620),'#f3dcb4')
    for i in range(5): a=Image.open(f'h{i+1}.png').resize((350,475)); o.paste(a,(i*350,60),a)
    o.save('/tmp/h.png')
