# 每个食材的表情，睡觉 / 平时 / 被钩住 / 互瞪
from taste import *
import math
S_=K.shut; Y_=K.yell
def zz2(x,y,z=1): return zz(x,y,z)
def thu(st):
    if st=='glare': return eye(48,-37,14,15,k_,.40,.62,.15,.46,-4,'#c2511f')+eye(81,-35,12.5,14,k_,.36,.55,.15,.46,6,'#c2511f')+p('M28 -58 L62 -47M100 -52 L72 -47',s=INK,w=7)+p('M54 -4 Q72 -16 92 -9',s=INK,w=4.8)+p('M62 -9 l3 8 l6 -10 l5 9 l5 -8','none',INK,2.6)
    return fs(st)
k_=INK
def nur(st):
    if st=='sleep': return S_(18,-6,9,k_)+S_(42,-9,8,k_)+p('M26 9 Q32 12 38 8',s=k_,w=3.8)
    if st=='shock': return eye(16,-12,12,14,k_,0,.1,.1,.25,-6)+eye(43,-14,10.5,13,k_,0,-.1,.1,.25,8)+Y_(31,13,10,8,k_)
    if st=='glare': return eye(18,-8,10.5,11,k_,.36,.6,.15,.48,-4,'#c98a45')+eye(43,-11,9.5,10.5,k_,.34,.55,.15,.48,6,'#c98a45')+p('M2 -26 L27 -16M58 -27 L36 -18',s=k_,w=6)+p('M20 13 Q32 4 46 9',s=k_,w=4.4)
    return eye(18,-8,10.5,11.5,k_,.18,.2,-.1,.46,-4,'#c98a45')+eye(43,-11,9.5,11,k_,.18,.1,-.1,.46,6,'#c98a45')+p('M4 -25 L26 -19M57 -27 L37 -21',s=k_,w=5)+p('M22 10 Q34 16 45 7',s=k_,w=4.2)
def pea(st):
    if st=='sleep': return S_(-18,-2,17,k_,-4,10)+S_(24,-8,11,k_,6,7)+ell(6,28,6,4.6,k_)
    if st=='shock': return eye(-18,-12,26,29,k_,0,.05,.05,.2,-6)+eye(28,-16,16,19,k_,0,-.05,.05,.22,8)+Y_(8,33,12,11,k_)
    return eye(-17,-6,24,26,k_,0,.3,.1,.44,-6)+eye(26,-12,14,15,k_,0,.3,.15,.46,8)+p('M-4 35 Q12 42 28 28',s=k_,w=4.6)+p('M8 38L12 48L19 35Z','#fffdf4',k_,2.6)
def bacon(st):
    if st=='sleep': return S_(-41,14,13,k_,-20)+S_(-9,22,12,k_,14)+p('M-34 40 Q-22 48 -8 42',s=k_,w=4.6)
    if st=='shock': return eye(-46,2,17,20,k_,0,.1,0,.22,-18)+eye(-4,12,15,18,k_,0,-.1,0,.22,16)+Y_(-24,42,13,12,k_)
    return eye(-40,14,14,16,k_,.56,-.1,.5,.48,-24,'#a8351f')+eye(-8,24,13,13,k_,.5,-.3,.5,.48,14,'#a8351f')+p('M-38 40 Q-22 54 -4 44',s=k_,w=5)+p('M-26 47 C-30 66 -12 70 -12 49Z','#ff9a92',k_,3.2)
def pretzel(st):
    y=-78
    if st=='sleep': return S_(-23,y+2,14,k_)+S_(21,y+2,14,k_)+p(f'M-42 {y-14}L-14 {y-11}M40 {y-14}L12 {y-11}',s=k_,w=7)+p(f'M-7 {y+23}L8 {y+23}',s=k_,w=5)
    if st=='shock': return eye(-26,y,18,21,k_,0,.05,.05,.22)+eye(24,y,18,21,k_,0,-.05,.05,.22)+Y_(0,y+28,12,9,k_)
    return eye(-23,y,16,16,k_,.34,.25,.2,.42,0,'#a8561c')+eye(21,y,16,16,k_,.34,-.1,.2,.42,0,'#a8561c')+p(f'M-46 {y-22}L-9 {y-9}M46 {y-23}L8 {y-9}',s=k_,w=8.4)+p(f'M-12 {y+25} Q0 {y+16} 14 {y+26}',s=k_,w=5)
def lem(x,y,z,r=14): return g(f'<image href="{U["f_lemon"]}" x="-38" y="-38" width="76" height="76"/>',x,y,z,r)
def schnitzel(st):
    y=-10
    if st=='sleep': return lem(-27,y-4,.84)+lem(30,y-6,.84,40)+p('M-10 31 Q2 37 14 30',s=k_,w=5)
    if st=='shock': return lem(66,y-46,.8)+eye(-28,y-4,22,24,k_,0,.1,0,.2)+eye(22,y-2,17,19,k_,0,-.1,0,.24)+Y_(-2,31,17,12,k_)
    return lem(32,y-10,1.02)+eye(-28,y,21,18,k_,.52,.25,.45,.42,-5,'#d98a22')+p('M-22 28 Q4 40 34 28',s=k_,w=5)+p('M20 33 C30 36 30 54 23 54 C16 54 16 42 20 33Z','#fff6de',k_,2.4)
def cake(st):
    y=26; lash=lambda x,yy,q:p(f'M{x} {yy} l{q*9} -7 M{x-q*3} {yy-6} l{q*7} -9',s=k_,w=3.6)
    if st=='sleep': return S_(-36,y+2,13,k_,-5,9)+S_(8,y-3,13,k_,-5,9)+p(f'M-46 {y+8}l-6 5M-36 {y+11}l-1 7M18 {y+1}l7 4M8 {y+6}l1 7',s=k_,w=3.4)+ell(-13,y+22,4.4,3.6,k_)
    if st=='shock': return eye(-38,y-3,17,21,k_,0,.05,0,.22,-4)+eye(8,y-8,17,21,k_,0,-.05,0,.22,-4)+lash(-54,y-14,-1)+lash(24,y-20,1)+Y_(-14,y+27,11,11,k_)
    return eye(-36,y,14,17,k_,.36,.42,.1,.48,-4,'#e8a0a4')+eye(8,y-5,14,17,k_,.36,.42,.1,.48,-4,'#e8a0a4')+lash(-49,y-8,-1)+lash(21,y-14,1)+p(f'M-22 {y+24} Q-12 {y+30} 0 {y+20}',s=k_,w=4.6)
def kraut(st): # 酸得眯眼
    if st=='sleep': return S_(-25,-6,14,k_,-6,9)+S_(25,-8,14,k_,6,9)+p('M-9 24 Q0 30 10 23',s=k_,w=4.8)
    if st=='shock': return eye(-26,-10,19,21,k_,0,.05,.05,.2,-6)+eye(26,-12,17,19,k_,0,-.05,.05,.22,6)+Y_(0,30,13,11,k_)
    return eye(-25,-8,17,18,k_,.26,.3,.1,.44,-6,'#b9b04a')+p('M12 -14 L36 -8 L13 -2',s=k_,w=5.4)+p('M-46 -34 Q-28 -40 -12 -30M12 -32 L40 -26',s=k_,w=6)+p('M-14 26 q4 -7 8 0 q4 7 8 0 q4 -7 8 0 q3 5 6 1',s=k_,w=4.8)
def gurke(st): # 戴着莳萝的绅士，嘴一撇
    if st=='sleep': return S_(24,10,11,k_)+S_(58,1,10,k_)+p('M36 34 Q43 38 51 31',s=k_,w=4.4)
    if st=='shock': return eye(22,6,14,16,k_,0,.1,.05,.22,-8)+eye(58,-3,12.5,14.5,k_,0,-.1,.05,.22,-8)+Y_(43,33,10,8.5,k_)
    return eye(23,8,12.5,13.5,k_,.44,.3,.1,.46,-10,'#6d9a30')+eye(57,-1,11.5,12.5,k_,.44,.2,.1,.46,-10,'#6d9a30')+p('M6 -8 L34 -10M44 -18 L72 -18',s=k_,w=5)+p('M32 34 Q44 40 60 24',s=k_,w=4.6)
def brot(st): # 老面包，眉毛很重
    if st=='sleep': return S_(-27,-8,15,k_)+S_(27,-8,15,k_)+p('M-50 -26 L-12 -20M50 -26 L12 -20',s='#f0dcc0',w=8.5)+p('M-12 26 L14 26',s='#120805',w=5.4)
    if st=='shock': return eye(-28,-14,20,23,k_,0,.05,.05,.2)+eye(28,-14,20,23,k_,0,-.05,.05,.2)+p('M-50 -46 Q-30 -56 -12 -46M50 -46 Q30 -56 12 -46',s='#f0dcc0',w=8.5)+Y_(0,30,15,11,k_)
    return eye(-27,-8,18,18,k_,.40,.2,.2,.42,0,'#8a5a3c')+eye(27,-8,18,18,k_,.40,-.1,.2,.42,0,'#8a5a3c')+p('M-52 -30 L-10 -18M52 -30 L10 -18',s='#f0dcc0',w=9)+p('M-16 32 Q0 20 18 32',s='#120805',w=5.6)
NF={'ball': ((-22, -8, 15, 17), (22, -8, 15, 17), (0, 24), 'happy'), 'emm': ((-15, 8, 13, 14), (25, 3, 13, 14), (6, 33), 'oh'), 'brie': ((-14, 5, 12, 12), (20, 0, 12, 12), (5, 26), 'snob'), 'mozz': ((-23, 0, 16, 18), (21, 0, 16, 18), (-1, 30), 'shy'), 'crois': ((-18, -42, 14, 15), (18, -42, 14, 15), (0, -14), 'snob'), 'bagu': ((34, -16, 11, 12), (64, -22, 11, 12), (50, 4), 'mad'), 'bagel': ((-22, 6, 14, 15), (22, 6, 14, 15), (0, 36), 'smirk'), 'roll': ((-21, -2, 15, 17), (21, -2, 15, 17), (0, 28), 'dizzy')}
def newface(n):
    (ax,ay,a,b),(bx,by,c,d),(mx,my),st_=NF[n]; r=(a+c)/2; t=math.degrees(math.atan2(by-ay,bx-ax))
    def f(st):
        if st=='sleep': return S_(ax,ay+1,a,k_)+S_(bx,by+1,c,k_)+p(f'M{mx-r*.6:.0f} {my} Q{mx} {my+r*.5:.0f} {mx+r*.6:.0f} {my}',s=k_,w=4.6)
        if st=='shock': return eye(ax,ay-2,a*1.12,b*1.18,k_,0,.05,.05,.2)+eye(bx,by-2,c*1.12,d*1.18,k_,0,-.05,.05,.2)+Y_(mx,my+2,r*.82,r*.72,k_)
        lid,look=dict(happy=(0,0),oh=(0,0),snob=(.50,.3),shy=(.14,-.3),mad=(.34,.1),smirk=(.40,.25),dizzy=(.30,-.2))[st_]; lc=dict(ball='#a8582c',emm='#e0a82a',brie='#e8dcc0',mozz='#ece4d4',crois='#d08a34',bagu='#d08a34',bagel='#dc9a40',roll='#c8843a')[n]
        e=eye(ax,ay,a,b,k_,lid,look,.1,.44,t,lc)+eye(bx,by,c,d,k_,lid,look,.1,.44,t,lc); br=lambda u,v:p(f'M{ax-a:.0f} {ay-b*u:.0f} L{ax+a*.9:.0f} {ay-b*v:.0f}M{bx+c:.0f} {by-d*u:.0f} L{bx-c*.9:.0f} {by-d*v:.0f}',s=k_,w=5.6)
        q=r*.9
        if st_=='happy': return e+p(f'M{mx-q:.0f} {my-3} Q{mx} {my+q*1.5:.0f} {mx+q:.0f} {my-3}Z','#7a1420',k_,4.2)+p(f'M{mx-q*.4:.0f} {my+q*.45:.0f} Q{mx} {my+q*.1:.0f} {mx+q*.4:.0f} {my+q*.45:.0f} Q{mx} {my+q*.75:.0f} {mx-q*.4:.0f} {my+q*.45:.0f}Z','#ff8a94')
        if st_=='oh': return e+ell(mx,my+1,q*.42,q*.5,k_)
        if st_=='snob': return e+br(1.5,1.5)+p(f'M{mx-q*.7:.0f} {my+2} Q{mx} {my-3} {mx+q*.8:.0f} {my-4}',s=k_,w=4.8)
        if st_=='shy': return e+ell(ax-3,ay+b*1.35,a*.6,b*.3,'#ff9a9a',0,'opacity=".6"')+ell(bx+3,by+d*1.35,c*.6,d*.3,'#ff9a9a',0,'opacity=".6"')+p(f'M{mx-q*.5:.0f} {my-1} q{q*.25:.1f} {q*.4:.1f} {q*.5:.1f} 0 q{q*.25:.1f} {q*.4:.1f} {q*.5:.1f} 0',s=k_,w=4.4)
        if st_=='mad': return e+br(1.55,.85)+p(f'M{mx-q*.8:.0f} {my+4} Q{mx} {my-q*.6:.0f} {mx+q*.8:.0f} {my+2}',s=k_,w=5)
        if st_=='smirk': return e+br(1.45,1.2)+p(f'M{mx-q*.8:.0f} {my} Q{mx+q*.2:.0f} {my+q*.6:.0f} {mx+q:.0f} {my-q*.45:.0f}',s=k_,w=5)
        return e+p(f'M{mx-q*.9:.0f} {my} q{q*.3:.1f} -7 {q*.6:.1f} 0 q{q*.3:.1f} 7 {q*.6:.1f} 0 q{q*.3:.1f} -7 {q*.6:.1f} 0',s=k_,w=4.8)
    return f
def chef(up=True): return eyes_(16,2,8.5,10)+p('M-27 -13 L-8 -9M27 -13 L8 -9',s='#3f1c0c',w=6)
def eyes_(x,y,a,b): return eye(-x,y,a,b,k_,.18,.05,-.15,.52,0,'#d98a5e')+eye(x,y,a,b,k_,.18,-.05,-.15,.52,0,'#d98a5e')
#            图, 框, 表情函数, 剪影问号位置
CAST=dict(thu=('f_sausage',(-150,-96,282,168),thu,(58,-14)),nur=('f_nurn',(-78,-46,156,96),nur,(26,14)),pea=('f_pea',(-68,-100,136,166),pea,(2,18)),bacon=('f_bacon',(-142,-92,272,170),bacon,(-24,36)),
 pretzel=('f_pretzel',(-152,-130,304,210),pretzel,(0,-60)),schnitzel=('f_schnitzel',(-122,-82,244,162),schnitzel,(0,16)),cake=('f_cake',(-110,-184,226,268),cake,(-12,46)),knuckle=('f_knuckle',(-158,-204,316,340),fk,(0,66)),
 kraut=('f_kraut',(-96,-92,192,180),kraut,(0,18)),gurke=('f_gurke',(-140,-70,280,142),gurke,(30,30)),brot=('f_brot',(-104,-88,216,176),brot,(0,16)))
NB={'ball': (-84, -80, 168, 160), 'emm': (-118, -84, 236, 168), 'brie': (-112, -76, 224, 152), 'mozz': (-86, -82, 172, 166), 'crois': (-140, -90, 280, 182), 'bagu': (-142, -56, 284, 116), 'bagel': (-90, -84, 180, 168), 'roll': (-90, -82, 180, 166)}
for _n in NB: CAST[_n]=('f_'+_n,NB[_n],newface(_n),(NF[_n][2][0],(NF[_n][0][1]+NF[_n][2][1])//2+4))
def fig(n,st,x,y,k,r=0,flip=1,sh=.5):
    im_,(a,b,w,h),f,(qx,qy)=CAST[n]; im=lambda u,e='':f'<image href="{U[u]}" x="{a}" y="{b}" width="{w}" height="{h}" {e}/>'
    q=math.radians(-r); d=9/k*.55; dx,dy=(.6*d*math.cos(q)-1.5*d*math.sin(q))*flip,.6*d*math.sin(q)+1.5*d*math.cos(q)
    s=g(im(im_,'filter="url(#sh)"'),dx,dy,1,0,f'opacity="{.8 if st=="dark" else sh}"')
    s+=im(im_+'_sil')+f'<text x="{qx}" y="{qy}" text-anchor="middle" font-family="Noto Sans SC, sans-serif" font-weight="700" font-size="{50 if n!="nur" else 36}" fill="#ffe9d0">?</text>' if st=='dark' else im(im_)+f(st)
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({r}) scale({k*flip:.4f} {k})">{s}</g>'
def cook_(x,y,z,r=0):
    im=lambda f='':f'<image href="{U["chef"]}" x="-84" y="-128" width="168" height="228" {f}/>'
    return g(g(im('filter="url(#sh)"'),6,12,1,0,'opacity=".6"')+im('filter="url(#halo)"')+im()+chef(),x,y,z,r)
OB=dict(o_stein=(-112,-66,224,136),o_spud=(-84,-60,168,120),o_pot=(-96,-56,192,116))
def ob(n,x,y,z,r=0): a,b,w,h=OB[n]; im=lambda f='':f'<image href="{U[n]}" x="{a}" y="{b}" width="{w}" height="{h}" {f}/>'; return g(g(im('filter="url(#sh)"'),7,13,1,0,'opacity=".5"')+im(),x,y,z,r)
# ---- 偷看：睁开眼，眼珠由游戏实时画，跟着小厨师转 ----
EYES=dict(thu=[(50,-37,15,17,-5),(82,-36,12.5,15,6)],nur=[(17,-9,11,12.5,-4),(43,-12,9.5,11.5,6)],pea=[(-17,-6,24,26,-6),(26,-12,14,15,8)],bacon=[(-43,8,15,18,-18),(-6,17,13.5,16,14)],
 pretzel=[(-24,-78,16.5,18,0),(22,-78,16.5,18,0)],schnitzel=[(-28,-12,21,22,-5)],cake=[(-37,25,15.5,19,-4),(8,20,15.5,19,-4)],knuckle=[(-42,35,16,16,0),(42,35,16,16,0)],kraut=[(-25,-9,17,19,-6),(25,-11,16,18,6)],gurke=[(23,7,13,15,-8),(57,-2,12,13.5,-8)],brot=[(-27,-11,18,20,0),(27,-11,18,20,0)])
for _n,(_a,_b,_m,_) in NF.items(): EYES[_n]=[(*_a,0),(*_b,0)]
def watch(n,dark=False): # 吓到了：眼睛瞪大、眉毛飞起、张着嘴、冒冷汗
    s=''.join(eye(x,y,a*1.08,b*1.1,k_,0,0,0,0,r) for x,y,a,b,r in EYES[n])
    mo=dict(thu=(66,-4,10.5,11,-4),nur=(31,13,8.5,8.5,0),pea=(8,35,11.5,11.5,0),bacon=(-23,43,12,12,0),pretzel=(-1,-50,11.5,9.5,0),schnitzel=(2,32,15,12,0),cake=(-13,53,11,11.5,-4),knuckle=(1,86,30,17,0),kraut=(0,30,12,10,0),gurke=(43,33,9.5,8,0),brot=(0,30,14,10.5,0)).get(n) or (*NF[n][2],NF[n][0][2]*.78,NF[n][0][2]*.68,0)
    s+=Y_(*mo[:4],k_,mo[4])
    br=dict(thu='M33 -62 Q42 -69 52 -66M74 -65 Q84 -69 93 -62',nur='M4 -27 Q12 -33 21 -30M37 -30 Q45 -34 53 -28',pea='M-38 -40 Q-26 -48 -12 -43M18 -35 Q28 -40 39 -34',bacon='M-66 -12 Q-58 -22 -47 -20M-6 -9 Q6 -13 14 -4',pretzel='M-45 -109 Q-34 -115 -20 -112M18 -112 Q32 -115 43 -109',schnitzel='M-52 -39 Q-38 -47 -20 -42',cake='M-54 -4 Q-42 -11 -30 -7M0 -10 Q12 -15 24 -8',knuckle='',kraut='M-46 -36 Q-30 -44 -14 -38M14 -40 Q28 -45 42 -38',gurke='M6 -18 Q16 -24 28 -20M46 -27 Q58 -31 68 -24',brot='M-46 -42 Q-30 -49 -14 -44M14 -44 Q30 -49 46 -42').get(n)
    if br is None: br=''.join(f'M{x-a:.0f} {y-b*1.75:.0f} Q{x:.0f} {y-b*2.05:.0f} {x+a:.0f} {y-b*1.75:.0f}' for x,y,a,b in NF[n][:2])
    if br and not dark: s+=p(br,s=k_,w=5)
    if n=='knuckle' : s+=p('M-24 100 L-19 84 L-10 101Z','#fff0d2',k_,2.6)+p('M26 100 L21 84 L12 101Z','#fff0d2',k_,2.6)
    x,y,z=dict(thu=(108,-46,.7),nur=(62,-22,.6),pea=(50,-34,.85),bacon=(24,2,.8),pretzel=(60,-92,.9),schnitzel=(-66,-22,.9),cake=(38,4,.8),knuckle=(82,34,1.1),kraut=(56,-20,.9),gurke=(84,-8,.75),brot=(62,-20,.95)).get(n) or (NF[n][1][0]+NF[n][1][2]*2.1,NF[n][1][1]-6,.8)
    return s+g(p('M0 -13 C8 -2 10 4 8 9 C5 16 -5 16 -8 9 C-10 4 -8 -2 0 -13Z','#c9ecf7','#2f6f8c',2.6)+p('M-4 6 Q-3 11 1 11',s='#fff',w=2.4),x,y,z)
