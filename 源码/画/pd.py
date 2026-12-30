# 新食材端上桌的样子：转成水彩
import sys,os; sys.path.insert(0,'.')
from wash import *
G='/home/claude/edible-planet/源码/'
for i,f in enumerate(sorted(os.listdir(G+'pf'))):
    if not f.endswith('.png') or f.startswith('d_'): continue
    q=cv2.imread(G+'pf/'+f,-1); h,w=q.shape[:2]; z=max(h,w)+16; c=np.zeros((z,z,4),np.uint8); c[(z-h)//2:(z-h)//2+h,(z-w)//2:(z-w)//2+w]=q; q=cv2.resize(c,(420,420),interpolation=cv2.INTER_AREA).astype(np.float32)/255; al=q[...,3]
    C=(q[...,2::-1]*al[...,None]+.93*(1-al[...,None])).astype(np.float32); P=akf(C,3.); L=P.max(-1); t=L*7+fbm(420,420,30,i+3)*.3; u=t-np.floor(t); Lq=(np.floor(t)+np.clip((u-.4)/.2,0,1))/7; P=P*((L*.5+Lq*.5)/np.maximum(L,1e-3))[...,None]*(1+fbm(420,420,40,i+9)[...,None]*.05); P=np.clip(P*1.02,0,1)*np.array([1,.97,.92],np.float32)
    e=np.clip(B((cv2.morphologyEx((al>.5).astype(np.uint8),cv2.MORPH_GRADIENT,np.ones((3,3)))>0).astype(np.float32),1.)*1.8,0,1)*np.clip(1+.4*fbm(420,420,40,i+20),.3,1); P=P*(1-e[...,None])+np.array([.17,.085,.05],np.float32)*e[...,None]
    cv2.imwrite(G+'pw/d_'+f,cv2.resize((np.dstack([np.clip(P,0,1)[...,::-1],np.maximum(al,e)])*255).astype(np.uint8),(230,230),interpolation=cv2.INTER_AREA))
