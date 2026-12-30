import sys; sys.path.insert(0,'.')
from look import load,srgb
import numpy as np,cv2
bg=np.full((560,500,3),(.62,.82,.90)); 
for n,y in(('lfar',60),('lmid',330)):
    d=load(n)['Combined']; a=d[...,3:]; c=np.clip(srgb(d[...,:3]/np.maximum(a,1e-3)),0,1); h=min(d.shape[0],560-y); bg[y:y+h]=bg[y:y+h]*(1-a[:h])+c[:h]*a[:h]
cv2.imwrite('/tmp/v.png',(bg[...,::-1]*255).astype(np.uint8))
