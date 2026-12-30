# 客人：绘本里的人。先画平的色块和墨线，再晕成水彩
import numpy as np, cv2, sys, math, os
from playwright.sync_api import sync_playwright
from wash import fbm, B
W,H=640,820
class Fig:
    def y(s,d): return f'@{s.oy}@'+d if s.oy else d
    def __init__(s): s.L=[]; s.oy=0
    def r(s,d,c,sh=1.): s.L.append(('r',s.y(d),c,sh)); return s        # 一块颜色
    def l(s,d,w=4.5,c='#2b150c'): s.L.append(('l',s.y(d),w,c)); return s  # 一笔墨线
    def t(s,d,c,w): s.L.append(('t',s.y(d),c,w)); return s                # 一笔颜色，不勾边
def E(x,y,a,b=None,rot=0): b=b or a; return f'M{x-a} {y}A{a} {b} {rot} 1 0 {x+a} {y}A{a} {b} {rot} 1 0 {x-a} {y}Z'
def svgs(f):
    import re
    f.L=[(q[0],*[re.sub(r'^@(-?\d+)@(.*)$',r'\2" transform="translate(0 \1)',v) if isinstance(v,str) else v for v in q[1:]]) for q in f.L]
    col,ink,idm='','',''
    for i,q in enumerate(f.L):
        if q[0]=='r': col+=f'<path d="{q[1]}" fill="{q[2]}"/>'; ink+=f'<path d="{q[1]}" fill="#fff"/>'; k=i+1; idm+=f'<path d="{q[1]}" fill="rgb({(k*47)%256},{(k*91)%256},{k%256})"/>'
        elif q[0]=='l': ink+=f'<path d="{q[1]}" fill="none" stroke="#000" stroke-width="{q[2]}" stroke-linecap="round" stroke-linejoin="round"/>'
        else: col+=f'<path d="{q[1]}" fill="none" stroke="{q[2]}" stroke-width="{q[3]}" stroke-linecap="round" stroke-linejoin="round"/>'
    w=lambda b,bg,ex='':f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" {ex}><rect width="{W}" height="{H}" fill="{bg}"/>{b}</svg>'
    return w(col,'#ffffff'),w(ink,'#ffffff'),w(idm,'#000000','shape-rendering="crispEdges"')
def shoot(F):
    out={}
    with sync_playwright() as p:
        b=p.chromium.launch(); g=b.new_page(viewport={'width':W,'height':H})
        for n,f in F.items():
            o=[]
            for s in svgs(f): g.set_content('<style>body{margin:0}</style>'+s); o.append(cv2.imdecode(np.frombuffer(g.screenshot(),np.uint8),1)[...,::-1].astype(np.float32)/255)
            out[n]=o
        b.close()
    return out
def water(o,seed,out):
    C,I,D=o; h,w=C.shape[:2]; ID=(D[...,0]*255*65536+D[...,1]*255*256+D[...,2]*255); al=(D.sum(-1)>0).astype(np.float32); X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)); dx,dy=fbm(h,w,48,seed)*1.25,fbm(h,w,48,seed+1)*1.25; wp=lambda a,k=1.,i=cv2.INTER_LINEAR:cv2.remap(a,X+dx*k,Y+dy*k,i,borderMode=cv2.BORDER_REPLICATE)
    C=wp(C); IDw=wp(ID,1,cv2.INTER_NEAREST); A=wp(al)
    # 每块颜色自己的明暗：光从左上来，右下一道水渍边的影子
    P=C.copy(); sh=np.zeros((h,w),np.float32); li=np.zeros((h,w),np.float32); ed=np.zeros((h,w),np.float32)
    for k in np.unique(IDw):
        if k==0: continue
        m=(IDw==k).astype(np.float32); ar=m.sum()
        if ar<260: continue
        s=min(34,max(5,math.sqrt(ar)*.13)); M=np.float32([[1,0,-s*.85],[0,1,-s]]); off=cv2.warpAffine(m,M,(w,h)); q=np.clip(m-B(off,s*.30),0,1); n=fbm(h,w,30,int(k)%97+3); q=np.clip((q-.40+n*.07)*4,0,1)*.7+np.clip((q-.12+n*.05)*1.6,0,1)*.3; sh=np.maximum(sh,q*m); M=np.float32([[1,0,s*.8],[0,1,s*.9]]); off=cv2.warpAffine(m,M,(w,h)); li=np.maximum(li,np.clip(m-B(off,s*.5),0,1)*m); e=np.clip(1-cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,3)/4.5,0,1)*m; ed=np.maximum(ed,e)
    P=P*(1-(sh*.30)[...,None]*np.array([.75,1.02,1.0],np.float32)); P=P+(1-P)*(li*.20)[...,None]; P=P*(1-(ed*.16)[...,None]*np.array([.7,1,1.1],np.float32))
    bl=fbm(h,w,95,seed+4,3); P=P*(1+(bl*.050+fbm(h,w,26,seed+5,3)*.028+fbm(h,w,2.4,seed+6,2)*.022)[...,None]*np.array([.8,1,1.25],np.float32)); P=np.clip(P,0,1)*np.array([1.,.985,.95],np.float32)
    # 墨线：色块的边，加上自己画的几笔，轻重不匀
    e=(cv2.morphologyEx(IDw,cv2.MORPH_GRADIENT,np.ones((3,3)))>0).astype(np.float32); e=np.clip(B(e,.9)*1.75,0,1); ln=1-wp(I.mean(-1)); pr=np.clip(.86+.34*fbm(h,w,70,seed+8),.25,1.2); br=np.clip(1.45+fbm(h,w,20,seed+9)*.8,0,1); K=np.clip(np.maximum(e*pr*.95,ln*np.clip(pr+.15,0,1))*br,0,.95); P=P*(1-K[...,None])+np.array([.17,.085,.05],np.float32)*K[...,None]; A=np.clip(np.maximum(A,K),0,1); A=np.where(Y>h-3,A,A)
    cv2.imwrite(out,(np.dstack([np.clip(P,0,1)[...,::-1],A])*255).astype(np.uint8))
SK=dict(a='#f3c3a0',b='#e2a67c',c='#8a5636'); BL='#e8856c'
def eyes(f,x1,x2,y,r=6.5): f.L.append(('eye',x1,x2,y,r)); return f
