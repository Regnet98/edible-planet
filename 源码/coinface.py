# 图鉴封面上会动的金币老头：金币底、眼珠、眉毛、胡子、嘴、背面，都是同一种金子的浮雕
from ui import *
from heroes import P,Point,band
import shapely.affinity as AF
T=lambda ge:AF.translate(AF.scale(ge,1.08,1.08,origin=(0,0)),0,17)
hat=P('M-38 -34 C-50 -47 -31 -56 -20 -63 C-10 -70 -6 -76 -2 -83 Q0 -86 2 -83 C6 -76 10 -70 20 -63 C31 -56 50 -47 38 -34Z')
face=P('M-43 14 C-45 -16 -24 -26 0 -26 C24 -26 45 -16 43 14 C43 44 22 58 0 58 C-22 58 -43 44 -43 14Z')
tash=P('M0 30 C-8 22 -20 24 -28 32 C-34 38 -42 36 -44 30 C-44 46 -26 50 -14 45 C-6 42 -2 38 0 36 C2 38 6 42 14 45 C26 50 44 46 44 30 C42 36 34 38 28 32 C20 24 8 22 0 30Z')
def make(parts):
    s=Pan(-100,-100,100,100,41); r=np.hypot(s.X,s.Y); m=np.clip((94-r)*S/1.5+.5,0,1); h=6.5*np.sqrt(np.clip(1-((r-87)/7.5)**2,0,1)); M={}
    def add(ge,hi,rnd,base=0,groove=1.4,n=None):
        nonlocal h
        a=s.mask(T(ge)); e=edt(a>.5)/S; b=hi*np.sqrt(np.clip(1-(1-np.clip(e/rnd,0,1))**2,0,1)); ring=np.clip(edt(a<.5)/S,0,9); h=np.where(a>.5,base+b,h-groove*np.exp(-(ring/1.3)**2)*(a<=.5))
        if n: M[n]=np.maximum(M.get(n,0),np.clip(1-(ring-.6)/2.2,0,1))
    add(face,6.5,11); add(hat,7,10); hm=s.mask(T(hat)); u=((s.Y-17)/1.08+.42*s.X/1.08)/15; h-=hm*2.6*np.clip(1-np.abs(u-np.round(u))/.12,0,1); add(band(-28,41,8.5),4.2,5,5.5)
    if 'back' in parts:   # 后脑勺：秃顶，底下一圈卷毛
        for y,n,w in((20,8,38),(31,8,37),(42,7,31),(51,5,20)):
            for i,x in enumerate(np.linspace(-w,w,n)): add(Point(x,y-abs(x)*.10).buffer(6.6),4.2,5,6,1.5)
    else:
        for q in(-1,1):
            add(Point(q*16.5,3).buffer(9.5),1.6,3,6.0,1.8)
            if 'eye' in parts: c=Point(q*16.5,3).buffer(4.8); a=s.mask(T(c)); h-=a*4.6; M['eye%d'%q]=np.clip(1-(np.clip(edt(a<.5)/S,0,9)-.5)/1.3,0,1)
            if 'brow' in parts: add(LineString([(q*28,-15),(q*8,-10)]).buffer(3.4),3.2,3,6.2,1.2,'brow%d'%q)
        if 'mouth' in parts: o=P('M-17 38 C-10 33 10 33 17 38 C19 51 9 54 0 54 C-9 54 -19 51 -17 38Z'); a=s.mask(T(o)); h=np.where(a>.5,-1.5,h); M['mouth']=np.clip(1-(np.clip(edt(a<.5)/S,0,9)-.5)/1.6,0,1); teeth=[LineString([(x,38.5),(x,41.5)]).buffer(2.9) for x in(-9.6,-3.2,3.2,9.6)]; [add(q,4,2,1,.3) for q in teeth]; DK.append(cv2_(a*(1-np.max([s.mask(T(q)) for q in teeth],0))))
        if 'tash' in parts: add(tash,5.2,5.5,6.2,1.8,'tash'); add(Point(0,24).buffer(10),6,9,7.2,1.6,'tash')
    h=G(h,1.5); ao=np.clip(1-.085*np.clip(G(h,9)-h,0,None),.42,1)
    s.lay(m,h,GOLD,.9,1.0,mul=(1-.17*(np.clip((79-r)/3,0,1)*np.clip(1.2-h/2.2,0,1))[...,None]*np.array([.55,1,1.5]))*ao[...,None]*np.array([1,.97,.9])+(1-ao[...,None])*np.array([.25,.12,.02]),ink='#5a2a04',iw=.9,shadow=0,warm='#ffb040',wr=.18); s.save('/tmp/cf'); return Image.open('/tmp/cf.png').convert('RGBA'),M
B={}; DK=[]
def cut(im,m,n,q=.6): # 挖出一块，边上柔柔地淡掉，可以在脸上挪
    a=np.asarray(im).copy(); m=cv2_(m); a[...,3]=(a[...,3]*m).astype(np.uint8); ys,xs=np.where(m>.01); b=(xs.min()-2,ys.min()-2,xs.max()+3,ys.max()+3); o=Image.fromarray(a).crop(b); k=a.shape[0]/200; o.resize((round(o.width*q),round(o.height*q)),Image.LANCZOS).save(n+'.png',optimize=True); B[n]=[round(v,2) for v in((b[0]/k-100),(b[1]/k-100),(b[2]-b[0])/k,(b[3]-b[1])/k)]
def cv2_(m): import cv2; return np.clip(cv2.GaussianBlur(np.asarray(m,np.float32),(0,0),1.6),0,1)
if __name__=='__main__':
    import json
    im,_=make([]); im.resize((480,480),Image.LANCZOS).save('cf_base.png',optimize=True); im,_=make(['back']); im.resize((480,480),Image.LANCZOS).save('cf_back.png',optimize=True)
    im,M=make(['eye']); cut(im,M['eye1'],'cf_eye'); im,M=make(['brow']); cut(im,M['brow-1'],'cf_browl'); cut(im,M['brow1'],'cf_browr'); im,M=make(['tash']); cut(im,M['tash'],'cf_tash'); im,M=make(['mouth']); a=np.asarray(im,np.float32).copy(); a[...,:3]*=(1-DK[0][...,None]*np.array([.50,.66,.80])); cut(Image.fromarray(a.astype(np.uint8)),M['mouth'],'cf_mouth')
    json.dump(B,open('coinface.json','w')); print(B)
