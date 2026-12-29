# 特殊食材的脸：墨镜、花痴、委屈、暴躁。平时 / 偷看 / 睡觉，被钩住时另算
from faces import *
import faces as F
MO=dict(thu=(66,-4,10.5,11,-4),nur=(31,13,8.5,8.5,0),pea=(8,35,11.5,11.5,0),bacon=(-23,43,12,12,0),pretzel=(-1,-50,11.5,9.5,0),schnitzel=(2,32,15,12,0),cake=(-13,53,11,11.5,-4),knuckle=(1,84,21,14,0),kraut=(0,28,12,10,0),gurke=(43,33,9.5,8,0),brot=(0,30,14,10.5,0))
MO.update({n:(*F.NF[n][2],F.NF[n][0][2]*.8,F.NF[n][0][2]*.72,0) for n in F.NF})
PAIR={**{n:EYES[n] for n in MO},'schnitzel':[(-28,-12,21,22,-5),(32,-20,21,22,5)]}
def glasses(n,dy=0,rot=0): # 一副墨镜：黑镜片，一道反光
    (x1,y1,a1,b1,_),(x2,y2,a2,b2,_)=PAIR[n]; r=max(a1,a2)*.35+min(a1,a2)*.65; r=max(r,12.5)*1.24; cx,cy=(x1+x2)/2,(y1+y2)/2; d=max(math.hypot(x2-x1,y2-y1)/2,r*1.02); an=math.degrees(math.atan2(y2-y1,x2-x1)); i=uid('g')
    L=lambda q:f'<path d="M{q*d-r:.1f} {-r*.72:.1f} H{q*d+r:.1f} Q{q*d+r*1.04:.1f} {r*.95:.1f} {q*d+q*r*.12:.1f} {r*.95:.1f} Q{q*d-r*1.02:.1f} {r*.95:.1f} {q*d-r:.1f} {-r*.72:.1f}Z" fill="url(#{i})" stroke="#140608" stroke-width="{r*.17:.1f}" stroke-linejoin="round"/><path d="M{q*d-r*.62:.1f} {r*.12:.1f} L{q*d-r*.12:.1f} {-r*.46:.1f} h{r*.26:.1f} L{q*d-r*.42:.1f} {r*.38:.1f}Z" fill="#fff" opacity=".85"/>'
    s=f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b0c1c"/><stop offset=".6" stop-color="#4a2350"/><stop offset="1" stop-color="#c2527a"/></linearGradient><path d="M{-d-r*1.3:.1f} {-r*.8:.1f} L{d+r*1.3:.1f} {-r*.8:.1f}" stroke="#140608" stroke-width="{r*.30:.1f}" stroke-linecap="round"/>'+L(-1)+L(1)
    return f'<g transform="translate({cx:.1f} {cy+dy:.1f}) rotate({an+rot:.1f})">{s}</g>'
heart=lambda x,y,r:f'<path transform="translate({x:.1f} {y:.1f}) scale({r/10:.2f})" d="M0 9 C-14 -1 -10 -11 -4.6 -10 C-1.6 -9.6 0 -7 0 -5.4 C0 -7 1.6 -9.6 4.6 -10 C10 -11 14 -1 0 9Z" fill="#ec2f4b" stroke="#6a0f1e" stroke-width="2.4" stroke-linejoin="round"/><path transform="translate({x:.1f} {y:.1f}) scale({r/10:.2f})" d="M-5.6 -6.4 Q-7.4 -4.6 -6.4 -1.6" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round" opacity=".9"/>'
smirk=lambda x,y,r:p(f'M{x-r:.0f} {y:.0f} Q{x+r*.2:.0f} {y+r*.75:.0f} {x+r*1.1:.0f} {y-r*.45:.0f}',s=k_,w=4.8)
def eyes(n): return PAIR[n] if n!='schnitzel' else EYES[n]
def cool(n,st):
    x,y,a,b,_=MO[n]
    if st=='shock': return CAST[n][2]('shock')+glasses(n,-1.9*PAIR[n][0][3],-16)          # 墨镜被吓飞了
    if st=='sleep': return glasses(n)+p(f'M{x-a*.6:.0f} {y:.0f} Q{x:.0f} {y+5:.0f} {x+a*.6:.0f} {y:.0f}',s=k_,w=4.4)
    return glasses(n)+smirk(x,y-2,a)                                                       # 醒着也不慌
def love(n,st):
    x,y,a,b,_=MO[n]; E=eyes(n); bl=''.join(ell(ex+(-1 if i==0 else 1)*ea*.55,ey+eb*1.45,ea*.55,ea*.32,'#ff5a7a',0,'opacity=".55"') for i,(ex,ey,ea,eb,_) in enumerate(E))
    if st=='sleep': return CAST[n][2]('sleep')+bl
    if st=='shock': return CAST[n][2]('shock')+bl
    return bl+''.join(heart(ex,ey,max(ea,eb)*1.12) for ex,ey,ea,eb,_ in E)+p(f'M{x-a:.0f} {y-5:.0f} Q{x:.0f} {y+b*1.9:.0f} {x+a:.0f} {y-5:.0f}Z','#7a1420',k_,4.2)+p(f'M{x-a*.45:.0f} {y+b*.45:.0f} Q{x:.0f} {y+b*.05:.0f} {x+a*.45:.0f} {y+b*.45:.0f} Q{x:.0f} {y+b*.95:.0f} {x-a*.45:.0f} {y+b*.45:.0f}Z','#ff8a94')
def cry(n,st):
    x,y,a,b,_=MO[n]; E=eyes(n); T=''.join(p(f'M{ex-ea*.42:.0f} {ey+eb*.75:.0f} C{ex-ea*.7:.0f} {ey+eb*1.6:.0f} {ex-ea*.6:.0f} {ey+eb*2.3:.0f} {ex-ea*.1:.0f} {ey+eb*2.35:.0f} C{ex+ea*.5:.0f} {ey+eb*2.3:.0f} {ex+ea*.5:.0f} {ey+eb*1.5:.0f} {ex+ea*.42:.0f} {ey+eb*.75:.0f}Z','#a9e4fa','#2f7f9f',2.4)+p(f'M{ex-ea*.2:.0f} {ey+eb*1.3:.0f} Q{ex-ea*.34:.0f} {ey+eb*1.8:.0f} {ex-ea*.14:.0f} {ey+eb*2.05:.0f}',s='#fff',w=2.4) for ex,ey,ea,eb,_ in E)
    if st in('sleep','shock'): return T+CAST[n][2](st)
    br=''.join(p(f'M{ex+(1 if i==0 and len(E)>1 else -1)*ea*.9:.0f} {ey-eb*1.65:.0f} L{ex-(1 if i==0 and len(E)>1 else -1)*ea*.8:.0f} {ey-eb*1.2:.0f}',s=k_,w=5) for i,(ex,ey,ea,eb,_) in enumerate(E))
    ey_=''.join(eye(ex,ey,ea*1.05,eb*1.05,k_,0,0,0,0 if st=='watch' else .6,r) for ex,ey,ea,eb,r in E)
    return T+ey_+br+p(f'M{x-a:.0f} {y+7:.0f} q{a*.33:.1f} -{b*.9:.1f} {a*.66:.1f} -{b*.35:.1f} q{a*.33:.1f} {b*.4:.1f} {a*.66:.1f} -{b*.05:.1f} q{a*.33:.1f} -{b*.3:.1f} {a*.66:.1f} {b*.4:.1f}',s=k_,w=4.8)
def mad(n,st):
    x,y,a,b,_=MO[n]; E=eyes(n); br=lambda:''.join(p(f'M{ex-(1 if i==0 else -1)*ea*1.15:.0f} {ey-eb*1.25:.0f} L{ex+(1 if i==0 else -1)*ea*.95:.0f} {ey-eb*.42:.0f}',s=k_,w=7) for i,(ex,ey,ea,eb,_) in enumerate(E)); ex,ey,ea,eb,_=E[-1]
    v=g(p('M-9 -2 Q-3 -3 -3 -9M3 -9 Q3 -3 9 -2M9 4 Q3 5 3 11M-3 11 Q-3 5 -9 4',s='#d8201c',w=4.2),ex+ea*1.25,ey-eb*1.75,.9)       # 青筋
    if st=='sleep': return CAST[n][2]('sleep')+br()+v
    if st=='shock': return CAST[n][2]('shock')+v
    return ''.join(eye(ex,ey,ea,eb*.92,k_,.18,0,0,0 if st=='watch' else .4,r,'#c2321c') for ex,ey,ea,eb,r in E)+br()+v+p(f'M{x-a*1.1:.0f} {y-b*.3:.0f} Q{x:.0f} {y-b*.75:.0f} {x+a*1.1:.0f} {y-b*.3:.0f} L{x+a*1.0:.0f} {y+b*.75:.0f} Q{x:.0f} {y+b*.35:.0f} {x-a*1.0:.0f} {y+b*.75:.0f}Z','#fffaf0',k_,4)+p(f'M{x-a*.5:.0f} {y-b*.45:.0f} V{y+b*.5:.0f}M{x:.0f} {y-b*.5:.0f} V{y+b*.45:.0f}M{x+a*.5:.0f} {y-b*.45:.0f} V{y+b*.5:.0f}M{x-a:.0f} {y+b*.1:.0f} Q{x:.0f} {y-b*.2:.0f} {x+a:.0f} {y+b*.1:.0f}',s=k_,w=2.4)
MOODS=dict(cool=cool,love=love,cry=cry,mad=mad)
BOX2={'nur_l':('f_nurn_l',(-162,-52,240,102),(-42,0)),'thu_l':('f_sausage_l',(-290,-96,422,176),(-79,0)),'bacon_l':('f_bacon_l',(-262,-92,392,170),(-66,0)),'cake_l':('f_cake_l',(-110,-184,226,328),(0,30))}
