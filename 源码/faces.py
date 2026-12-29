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
def chef(up=True): return eyes_(16,2,8.5,10)+p('M-27 -13 L-8 -9M27 -13 L8 -9',s='#3f1c0c',w=6)
def eyes_(x,y,a,b): return eye(-x,y,a,b,k_,.18,.05,-.15,.52,0,'#d98a5e')+eye(x,y,a,b,k_,.18,-.05,-.15,.52,0,'#d98a5e')
#            图, 框, 表情函数, 剪影问号位置
CAST=dict(thu=('f_sausage',(-150,-96,282,168),thu,(58,-14)),nur=('f_nurn',(-78,-46,156,96),nur,(26,14)),pea=('f_pea',(-68,-100,136,166),pea,(2,18)),bacon=('f_bacon',(-142,-92,272,170),bacon,(-24,36)),
 pretzel=('f_pretzel',(-152,-130,304,210),pretzel,(0,-60)),schnitzel=('f_schnitzel',(-122,-82,244,162),schnitzel,(0,16)),cake=('f_cake',(-110,-184,226,268),cake,(-12,46)),knuckle=('f_knuckle',(-158,-204,316,340),fk,(0,66)))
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
 pretzel=[(-24,-78,16.5,18,0),(22,-78,16.5,18,0)],schnitzel=[(-28,-12,21,22,-5)],cake=[(-37,25,15.5,19,-4),(8,20,15.5,19,-4)],knuckle=[(-42,35,16,16,0),(42,35,16,16,0)])
def watch(n,dark=False): # 吓到了：眼睛瞪大、眉毛飞起、张着嘴、冒冷汗
    s=''.join(eye(x,y,a*1.08,b*1.1,k_,0,0,0,0,r) for x,y,a,b,r in EYES[n])
    mo=dict(thu=(66,-4,10.5,11,-4),nur=(31,13,8.5,8.5,0),pea=(8,35,11.5,11.5,0),bacon=(-23,43,12,12,0),pretzel=(-1,-50,11.5,9.5,0),schnitzel=(2,32,15,12,0),cake=(-13,53,11,11.5,-4),knuckle=(1,86,30,17,0))[n]
    s+=Y_(*mo[:4],k_,mo[4])
    br=dict(thu='M33 -62 Q42 -69 52 -66M74 -65 Q84 -69 93 -62',nur='M4 -27 Q12 -33 21 -30M37 -30 Q45 -34 53 -28',pea='M-38 -40 Q-26 -48 -12 -43M18 -35 Q28 -40 39 -34',bacon='M-66 -12 Q-58 -22 -47 -20M-6 -9 Q6 -13 14 -4',pretzel='M-45 -109 Q-34 -115 -20 -112M18 -112 Q32 -115 43 -109',schnitzel='M-52 -39 Q-38 -47 -20 -42',cake='M-54 -4 Q-42 -11 -30 -7M0 -10 Q12 -15 24 -8',knuckle='')[n]
    if br and not dark: s+=p(br,s=k_,w=5)
    if n=='knuckle' : s+=p('M-24 100 L-19 84 L-10 101Z','#fff0d2',k_,2.6)+p('M26 100 L21 84 L12 101Z','#fff0d2',k_,2.6)
    x,y,z=dict(thu=(108,-46,.7),nur=(62,-22,.6),pea=(50,-34,.85),bacon=(24,2,.8),pretzel=(60,-92,.9),schnitzel=(-66,-22,.9),cake=(38,4,.8),knuckle=(82,34,1.1))[n]
    return s+g(p('M0 -13 C8 -2 10 4 8 9 C5 16 -5 16 -8 9 C-10 4 -8 -2 0 -13Z','#c9ecf7','#2f6f8c',2.6)+p('M-4 6 Q-3 11 1 11',s='#fff',w=2.4),x,y,z)
