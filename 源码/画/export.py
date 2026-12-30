import sys,os; sys.path.insert(0,'.')
from wash import *
G='/home/claude/edible-planet/源码/'
def png(a,n): cv2.imwrite(G+n,a)
what=sys.argv[1:]
if 'mash' in what:
    for z in range(5):
        if not os.path.exists(f'mash{z}.exr'): continue
        c=np.clip(srgb(load(f'mash{z}')['Combined'][...,:3]),0,1).astype(np.float32)
        if z<4: L=c.mean(-1,keepdims=True); c=np.clip((c**1.16)*np.array([.985,.965,.93],np.float32),0,1); m=c.mean((0,1)); c=m+(c-m)*[.92,.95,.95,.90][z]
        else: m=c.mean((0,1)); c=m*1.02+(c-m)*.80
        ov=int(c.shape[0]*.16); h_=c.shape[0]-ov; w=np.linspace(0,1,ov,dtype=np.float32)[:,None,None]; w=w*w*(3-2*w); c=np.concatenate([c[:ov]*w+c[h_:]*(1-w),c[ov:h_]]); c=cv2.resize(c,(c.shape[1],h_+ov)) # 上下接得上
        if z in(1,3): # 扁平的浅色图形：一眼看得出不是东西
            h,w_=c.shape[:2]; rn=np.random.default_rng(z); M=np.zeros((h,w_),np.float32)
            for i in range(9):
                x,y=(rn.uniform(-.02,.24) if i%2 else rn.uniform(.76,1.02))*w_,(i+rn.uniform(.1,.9))/9*h; R=rn.uniform(.05,.09)*w_; t=np.linspace(0,2*np.pi,60); a=rn.uniform(0,3); k=1+.10*np.sin(t*2+i)+.05*np.sin(t*3+a); e=.74 if z==1 else .95; p=np.stack([x+R*k*(np.cos(t)*np.cos(a)-e*np.sin(t)*np.sin(a)),y+R*k*(np.cos(t)*np.sin(a)+e*np.sin(t)*np.cos(a))],-1)
                for d in(-h,0,h):
                    q=(p+[0,d]).astype(np.int32)
                    if z==1: cv2.fillPoly(M,[q],1.); cv2.ellipse(M,(int(x-R*.3),int(y-R*.15+d)),(int(R*.10),int(R*.07)),0,0,360,.45,-1); cv2.ellipse(M,(int(x+R*.28),int(y+R*.2+d)),(int(R*.09),int(R*.06)),0,0,360,.45,-1)
                    else: cv2.polylines(M,[q],True,1.,int(R*.24)); cv2.polylines(M,[((p-[x,y])*.55+[x,y+d]).astype(np.int32)],True,.8,int(R*.14))
            M=cv2.GaussianBlur(M,(0,0),1.6)[...,None]; c=c*(1-M*np.array([.085,.115,.16],np.float32))
        cv2.imwrite(G+f'e_mash{z}.jpg',(cv2.resize(np.clip(c,0,1).astype(np.float32),(1000,1706),interpolation=cv2.INTER_AREA)[...,::-1]*255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,82])
if 'land' in what:
    for a,b,w in(('lfar','e_far',1070),('lmid','e_mid',1050),('lnear','e_near',1040)):
        if not os.path.exists(a+'.exr'): continue
        d=load(a)['Combined']; al=np.clip(d[...,3:],0,1); c=np.clip(srgb(d[...,:3]/np.maximum(al,1e-3)),0,1)
        if a=='lfar': c=c*.86+np.array([.93,.93,.86])*.14
        if a=='lnear': h=al.shape[0]; c=np.clip(c**1.10,0,1); y=np.linspace(0,1,h)[:,None,None]; al=al*np.clip((1.0-y)/.34,0,1)
        q=(np.dstack([c[...,::-1],al])*255).astype(np.uint8); png(cv2.resize(q,(w,round(q.shape[0]*w/q.shape[1])),interpolation=cv2.INTER_AREA),b+'.png')
if 'food' in what:
    for f in sorted(os.listdir('.')):
        if not(f.startswith('f_') and f.endswith('.exr')): continue
        n=f[2:-4]; w=load(f[:-4])['Combined'].shape[1]; big=n=='plate'
        paint(f[:-4],'/tmp/q.png',rgba=(.96,.94,.89),scale=(1.30*1000/w*.48) if not big else 1.1,detail=.62,line=.95,vivid=1.10,levels=7,rad=2.9 if not big else 2.,grain=.7,hiw=.6)
        q=cv2.imread('/tmp/q.png',-1); png(q if big else cv2.resize(q,(440,440),interpolation=cv2.INTER_AREA),'d_'+n+'.png'); print(n,q.shape)
if 'room' in what:
    if os.path.exists('front.exr') and load('front')['Combined'].shape[0]>1500: paint('front',G+'k_front.png',levels=8,detail=.82,rad=3.4,vivid=1.0,line=.85,scale=.78,wob=.8,band=.30,gamma=.78,grain=.5,hiw=0.,bloom=.4,paper=(1.,.985,.94)); q=cv2.imread(G+'k_front.png'); os.remove(G+'k_front.png'); cv2.imwrite(G+'k_front.jpg',q,[cv2.IMWRITE_JPEG_QUALITY,86])
    if os.path.exists('desk.exr'): paint('desk','/tmp/q.png',levels=8,detail=.8,rad=3.4,line=.8,scale=.8,wob=.8,band=.3,gamma=.86,grain=.5,hiw=0.); cv2.imwrite(G+'k_desk.jpg',cv2.imread('/tmp/q.png'),[cv2.IMWRITE_JPEG_QUALITY,84])
    for i,(a,b) in enumerate((('sh_pan','k_pan'),('sh_wok','k_wok'),('sh_fryer','k_fry'),('sh_steamer','k_steam'))): # 锅也换成水彩
        q=cv2.imread(G+a+'.png',-1).astype(np.float32)/255; h,w=q.shape[:2]; al=np.clip((q[...,3]-.55)*2.2,0,1); C=(q[...,2::-1]*al[...,None]+.93*(1-al[...,None])).astype(np.float32); P=akf(C,3.2); L=P.max(-1); t=L*7+fbm(h,w,30,i+3)*.3; f=t-np.floor(t); Lq=(np.floor(t)+np.clip((f-.4)/.2,0,1))/7; P=P*((L*.5+Lq*.5)/np.maximum(L,1e-3))[...,None]*(1+fbm(h,w,40,i+9)[...,None]*.05); P=np.clip(P*1.08+.02,0,1)*np.array([1,.97,.92],np.float32); e=np.clip(B((cv2.morphologyEx((al>.5).astype(np.uint8),cv2.MORPH_GRADIENT,np.ones((3,3)))>0).astype(np.float32),1.)*2.0,0,1)*np.clip(1+.4*fbm(h,w,40,i+20),.3,1); P=P*(1-e[...,None])+np.array([.17,.085,.05],np.float32)*e[...,None]; png((np.dstack([np.clip(P,0,1)[...,::-1],np.maximum(al,e)])*255).astype(np.uint8),b+'.png')
    for n in('opa','oma','student','tourist','boss'): q=cv2.imread(f'p_{n}.png',-1); png(cv2.resize(q,(480,615),interpolation=cv2.INTER_AREA),'p_'+n+'.png')
    import shutil; shutil.copy('folk.json',G+'folk.json')
if 'meal' in what:
    pl=load('f_plate'); 
    for f in sorted(os.listdir('.')):
        if not(f.startswith('m_') and f.endswith('.exr')): continue
        n=f[2:-4]; paint(f[:-4],'/tmp/q.png',rgba=(.96,.94,.89),scale=.9,detail=.7,line=.95,vivid=1.10,levels=7,rad=2.4,grain=.6,hiw=.5); q=cv2.imread('/tmp/q.png',-1); png(cv2.resize(q,(600,600),interpolation=cv2.INTER_AREA),'m_'+n+'.png')
        d=load(f[:-4])['Diffuse Color'][...,:3]; p=cv2.resize(pl['Diffuse Color'][...,:3].astype(np.float32),d.shape[1::-1]); m=(np.abs(d-p).max(-1)>.06).astype(np.uint8); m=cv2.morphologyEx(cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5))),cv2.MORPH_CLOSE,np.ones((9,9))); a=cv2.resize(cv2.GaussianBlur(m.astype(np.float32),(0,0),1.5),(200,200),interpolation=cv2.INTER_AREA); s=np.zeros((200,200,4),np.uint8); s[...,:3]=(30,16,26); s[...,3]=(np.clip(a,0,1)*255).astype(np.uint8); png(s,'q_'+n+'.png'); print(n)
if 'hall' in what:
    F=dict(levels=8,detail=.82,vivid=1.0,line=.80,wob=.8,band=.30,gamma=.80,grain=.5,hiw=0.,bloom=.3,paper=(1.,.985,.94))
    for a,b,w in(('hall','h_hall',1200),('kit','h_kit',1000)):
        if not os.path.exists(a+'.exr') or load(a)['Combined'].shape[1]<w: continue
        paint(a,'/tmp/q.png',rad=2.8,scale=.72,**(F if a=='hall' else {**F,'gamma':.95})); cv2.imwrite(G+b+'.jpg',cv2.imread('/tmp/q.png'),[cv2.IMWRITE_JPEG_QUALITY,85]); print(b)
    for a in('t_table','t_chair','t_bar'): 
        paint(a,'/tmp/q.png',rgba=(.80,.62,.40),rad=2.4 if a!='t_bar' else 3.,scale=.9 if a!='t_bar' else .75,levels=8,detail=.8,line=.85,grain=.5,gamma=.85,hiw=.2); png(cv2.imread('/tmp/q.png',-1),a+'.png'); print(a)
if 'stove' in what:
    paint('kit2','/tmp/q2.png',rad=2.8,scale=.72,levels=8,detail=.82,vivid=1.05,line=.85,wob=.8,band=.30,gamma=.92,grain=.5,hiw=0.,bloom=.3,paper=(1.,.985,.94)); q=cv2.imread('/tmp/q2.png'); q[888:1140,1098:1144]=q[888:1140,648:694][:,::-1]; cv2.imwrite(G+'h_kit.jpg',q,[cv2.IMWRITE_JPEG_QUALITY,85]) # 炸锅右边那条被画成黄的，用左边的补
    for a,b,k in(('dr_tray','k_tray',1180),('dr_glass','k_glass',390),('dr_mini','k_mini',200),('grid','k_grid',240),('bot0','k_b0',200),('bot1','k_b1',200),('bot2','k_b2',200),('bot3','k_b3',200)):
        paint(a,'/tmp/q2.png',rgba=(.86,.88,.88),rad=2.,scale=.85,levels=8,detail=.8,line=.95,grain=.5,gamma=.92,hiw=.3); q=cv2.imread('/tmp/q2.png',-1); png(cv2.resize(q,(k,round(q.shape[0]*k/q.shape[1])),interpolation=cv2.INTER_AREA),b+'.png')
if 'reg' in what:
    for a,b,k in(('reg','k_reg',1000),('till','k_till',1000)):
        paint(a,'/tmp/q3.png',rgba=(.80,.66,.42),rad=2.6,scale=.8,levels=8,detail=.8,line=.9,grain=.5,gamma=.9,hiw=.25); q=cv2.imread('/tmp/q3.png',-1); q=cv2.resize(q,(k,round(q.shape[0]*k/q.shape[1])),interpolation=cv2.INTER_AREA)
        if b=='k_till': y=np.where(q[...,3].max(1)>8)[0]; print('till rows',y[0]/q.shape[0],y[-1]/q.shape[0]); q=q[y[0]:y[-1]+1]
        png(q,b+'.png')
