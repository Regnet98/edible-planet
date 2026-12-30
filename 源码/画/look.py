import OpenEXR,numpy as np,sys,cv2
def load(n):
    f=OpenEXR.File(n+'.exr'); d={}
    for p in f.parts:
        for k,c in p.channels.items(): d[k.replace('ViewLayer.','')]=np.asarray(c.pixels)
    return d
srgb=lambda c:np.where(c<.0031308,c*12.92,1.055*np.clip(c,0,None)**(1/2.4)-.055)
if __name__=='__main__': d=load(sys.argv[1]); print({k:v.shape for k,v in d.items()}); cv2.imwrite('/tmp/v.png',(np.clip(srgb(d['Combined'][...,:3]),0,1)[...,::-1]*255).astype(np.uint8))
