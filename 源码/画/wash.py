# 三维底稿 → 水彩加钢笔线：抹成笔触、一层层罩色、水渍边、颜料颗粒、断断续续的墨线、纸纹
import numpy as np, cv2, sys
from look import load, srgb
B=lambda a,s:cv2.GaussianBlur(a.astype(np.float32),(0,0),s) if s>0 else a.astype(np.float32)
def fbm(h,w,s,seed,oct=4):
    r=np.random.default_rng(seed); o=np.zeros((h,w),np.float32); a=1
    for k in range(oct): g=r.standard_normal((max(3,int(h/s*2**k)+3),max(3,int(w/s*2**k)+3))).astype(np.float32); o+=a*cv2.resize(g,(w,h),interpolation=cv2.INTER_CUBIC); a*=.55
    return o/o.std()
def akf(I,rad,sharp=8,alpha=1.,iters=1): # 顺着形状走的笔触（各向异性 Kuwahara）
    for _ in range(iters):
        h,w=I.shape[:2]; g=B(I.mean(-1),1); gx=cv2.Sobel(g,5,1,0); gy=cv2.Sobel(g,5,0,1); E,F,G=[B(x,rad*.8) for x in(gx*gx,gx*gy,gy*gy)]; l=np.sqrt((E-G)**2+4*F*F); l1=(E+G+l)/2; l2=(E+G-l)/2; th=np.arctan2(l1-E,F+1e-12)+0; tx,ty=-F,l1-E; th=np.arctan2(F,l1-G+1e-12); th=np.arctan2(l1-E,-F+1e-12)*0+np.arctan2(-(l1-G),F+1e-12)*0+.5*np.arctan2(2*F,E-G)+np.pi/2; A=(l1-l2)/(l1+l2+1e-9); a=rad*(1+A*alpha); b=rad/(1+A*alpha*.6); X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)); num=np.zeros_like(I); den=np.zeros((h,w),np.float32); c,s=np.cos(th).astype(np.float32),np.sin(th).astype(np.float32)
        for k in range(8):
            m=np.zeros_like(I); q=np.zeros((h,w),np.float32); W=0
            for t in(.0,.3,.6,.9):
                for d in((0,) if t==0 else (-.33,0,.33)):
                    an=k*np.pi/4+d; ww=math.exp(-t*t*1.6); u,v=t*math.cos(an)*a,t*math.sin(an)*b; mx=(X+u*c-v*s).astype(np.float32); my=(Y+u*s+v*c).astype(np.float32); z=cv2.remap(I,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); m+=z*ww; q+=(z*z).sum(-1)*ww; W+=ww
            m/=W; var=np.clip(q/W-(m*m).sum(-1),0,None); wt=1/(1+(255*np.sqrt(var)*.35)**sharp); num+=m*wt[...,None]; den+=wt
        I=num/np.maximum(den,1e-12)[...,None]
    return I.astype(np.float32)
import math
def paint(n,out,scale=1.,wob=1.,band=.58,bg=None,line=1.,detail=.55,rad=None,levels=7,vivid=1.12,paper=(1.,.985,.95),keepbg=False,ink=(.17,.085,.05),lift=0.,gamma=1.,grain=1.,hiw=.75,bloom=0.,warmflat=None,rgba=None):
    d=load(n); Q=d['Combined']; al=np.clip(Q[...,3:],0,1); C=np.clip(srgb(Q[...,:3]/np.maximum(al,1e-3)),0,1).astype(np.float32) if rgba is not None else np.clip(srgb(Q[...,:3]),0,1).astype(np.float32); C=(C*al+np.array(rgba,np.float32)*(1-al)).astype(np.float32) if rgba is not None else C; h,w=C.shape[:2]; K=w/1000*scale
    if gamma!=1: l_=C.max(-1,keepdims=True); C=C*np.power(np.maximum(l_,1e-3),gamma-1)
    if bloom: b_=np.clip(C-.80,0,1)*np.array([1,.9,.6],np.float32); C=1-(1-C)*(1-np.clip(B(b_,16*K)*1.6+B(b_,55*K)*3.0,0,1)*bloom)
    C=C.astype(np.float32); rad=rad or 5.5*K
    idx=np.round(d['Object Index.X']).astype(np.int32); Z=np.minimum(d['Depth.Z'],1e4).astype(np.float32); N=np.stack([d['Normal.'+k] for k in 'XYZ'],-1).astype(np.float32); alb=np.clip(srgb(d['Diffuse Color']),0,1).astype(np.float32)
    # 手抖：整张图轻轻扭一下，边就不是电脑画的
    X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)); dx,dy=fbm(h,w,60*K,1)*1.3*K*wob,fbm(h,w,60*K,2)*1.3*K*wob; dx2,dy2=dx+fbm(h,w,22*K,3)*.8*K*wob,dy+fbm(h,w,22*K,4)*.8*K*wob; wp=lambda a,ux,uy,i=cv2.INTER_LINEAR:cv2.remap(a,(X+ux).astype(np.float32),(Y+uy).astype(np.float32),i,borderMode=cv2.BORDER_REFLECT)
    S=wp(C,dx2,dy2); big=akf(S,rad*1.7); mid=akf(S,rad*.8,iters=1); flat=(wp(idx.astype(np.float32),0,0,cv2.INTER_NEAREST)==2)[...,None]; flat=B(flat.astype(np.float32)[...,0],2*K)[...,None]; big=big*(1-flat)+cv2.GaussianBlur(S,(0,0),4*K)*flat; P=big*(1-detail)+mid*detail
    # 罩色：亮度分成几层，层的边是晃的，软硬不一
    L=P.max(-1); L=np.clip(L,1e-3,1); t=L*levels+fbm(h,w,45*K,5)*.28+fbm(h,w,12*K,6)*.14; f=t-np.floor(t); st=np.clip((f-.5)/(.16+.10*np.clip(fbm(h,w,90*K,7),-1,1.5))+.5,0,1); st=st*st*(3-2*st); Lq=(np.floor(t)+st)/levels; kq=band*(1-flat[...,0]*.72)*np.clip((L-.12)/.25,.12,1); Lq=L*(1-kq)+Lq*kq; P=P*(np.clip(Lq,0,1.05)/L)[...,None]
    m=P.mean(-1,keepdims=True); P=np.clip(m+(P-m)*vivid,0,1.1)
    # 水渍：每一层颜色的边上积一圈深色
    e=np.abs(cv2.Laplacian(B(Lq,1.1*K),5)); edge=np.clip(B(Lq,2.6*K)-Lq,0,.2)*1.5; g=np.zeros((h,w),np.float32)
    ID=wp(idx.astype(np.float32),dx,dy,cv2.INTER_NEAREST); di=(cv2.morphologyEx(ID,cv2.MORPH_GRADIENT,np.ones((3,3)))>0).astype(np.float32); halo=np.clip(B(di,2.4*K)*2.6*K,0,1); P=P*(1-(edge*.9+halo*.10)[...,None]*np.array([.65,.85,1.],np.float32))
    # 颜料颗粒和晕染：深的地方颗粒多
    dens=1-P.mean(-1); gr=fbm(h,w,3.2*K,8,2)*.5+fbm(h,w,1.7,9,1)*.5; bl=fbm(h,w,130*K,10,3); P=P*(1+(gr*.055*grain*np.clip(dens*1.6,.12,1)+bl*.035)[...,None]*np.array([.8,1,1.2],np.float32))
    # 留白：最亮的高光留成纸
    hi=np.clip((B(S.min(-1),.7*K)-.80)/.10,0,1); P=P+(1-P)*(hi*hiw)[...,None]
    pp=np.array(paper,np.float32)*(1+fbm(h,w,2.2,11,2)*.012+fbm(h,w,7*K,12,3)*.010)[...,None]; P=np.clip(P+lift,0,1)*pp
    if warmflat is not None: l_=np.clip(P.mean(-1,keepdims=True)*1.22,0,1.1); P=P*(1-flat)+np.clip(l_*np.array(warmflat,np.float32),0,1)*flat
    lm=B((np.isin(idx,(81,381))).astype(np.float32),.8*K)[...,None]; P=P*(1-lm*.75)+np.array([1.,.93,.62],np.float32)*lm*.75
    # 墨线
    Zs=B(Z,.6*K); zz=np.abs(cv2.Laplacian(Zs,5,ksize=3))/np.maximum(Zs,1)*60/K**.5; Ns=B(N,.8*K); nn=np.sqrt(sum(cv2.Sobel(Ns[...,i],5,1,0)**2+cv2.Sobel(Ns[...,i],5,0,1)**2 for i in range(3)))*.34*K; aa=B(alb,.8*K); an=np.sqrt(sum(cv2.Sobel(aa[...,i],5,1,0)**2+cv2.Sobel(aa[...,i],5,0,1)**2 for i in range(3)))*.30*K; idg=(cv2.morphologyEx(idx.astype(np.float32),cv2.MORPH_GRADIENT,np.ones((3,3)))>0).astype(np.float32); idg=B(idg,.55*K)*1.35
    l1=np.clip(idg*.92+np.clip(zz-.42,0,1)*1.1,0,1); l2=np.clip((nn-.42)*1.2,0,1)*.62+np.clip((an-.50),0,1)*.30; prs=np.clip(.72+.42*fbm(h,w,85*K,13),.10,1.25); brk=np.clip(1.35+fbm(h,w,26*K,14)*.9,0,1); l1=wp(l1,dx-.9*K,dy+.5*K); l2=wp(l2,dx,dy); lin=np.clip(l1*prs*brk+l2*prs*.8*np.clip(.9+fbm(h,w,20*K,15),0,1),0,1)*line; lin=np.clip(lin*1.15,0,.93)*(1-hi*.6); dry=np.clip(1.15+gr*.35,0,1); lin*=dry
    P=P*(1-lin[...,None])+np.array(ink,np.float32)*lin[...,None]
    if rgba is not None: A=np.clip(np.maximum(wp(al[...,0].astype(np.float32),dx,dy),lin),0,1); cv2.imwrite(out,(np.dstack([np.clip(P,0,1)[...,::-1],A])*255).astype(np.uint8)); return P
    cv2.imwrite(out,(np.clip(P,0,1)[...,::-1]*255).astype(np.uint8)); return P
if __name__=='__main__': paint(sys.argv[1],sys.argv[2])
