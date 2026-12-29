# 立体字：番茄酱（浅底用）和奶油（深底用）。结算的数字用和金币一样的金
from ui import *
SAUCE=[(0,'#5c0a0a'),(.3,'#9c1512'),(.52,'#cf2a1b'),(.74,'#ea4a2c'),(.9,'#ff8a62'),(1,'#ffd9c4')]
MILK=[(0,'#b98f78'),(.3,'#e2c8b2'),(.52,'#f6e8d6'),(.75,'#fff7ea'),(1,'#ffffff')]
def word(k,out,st,scale,milk=False,gold=False):
    im=Image.open(f'masks/{k}.png').convert('L'); im=im.resize((int(im.width*scale)//4*4,int(im.height*scale)//4*4),Image.LANCZOS); m=np.pad(np.asarray(im,np.float32)/255,24); m=np.clip((G(m,2.2 if k[0]=='d' else 1.2)-.5)*2.4+.5,0,1)   # 尖角磨圆，像挤出来的
    s=Flat(m.shape[1],m.shape[0],7); h=s.puff(m,.92); s.lay(m,G(h,1.6),st,.55 if milk else .95,.35 if milk else 1.25,s.n(5)*(.22 if milk else .3),ink='#caa68e' if milk else '#7a0f0c',iw=.35,shadow=0,ao=.22,warm='#ffd9b0' if milk else '#ff9a5a',wr=.12 if milk else .3)
    if gold: # 和金币一样：外面一圈圆滚滚的边，中间鼓起来
        s=Flat(m.shape[1],m.shape[0],7); big=np.clip(G(dil(m,2.6*S),1.1)*1.0,0,1); h=np.maximum(s.puff(big,.75)*.62,0)+s.puff(m,.95)*.75; s.lay(big,G(h,1.7),GOLD,.9,1.1,ink='#5a2a04',iw=.8,shadow=0,ao=.35,warm='#ffb040',wr=.18)
    a=s.a; sh=np.roll(G(a,7),9,0)*(.55 if milk else .62 if gold else .34); al=a+sh*(1-a); c=(s.c*a[...,None]+np.array([.20,.05,.06])*(sh*(1-a))[...,None])/np.maximum(al,1e-4)[...,None]
    Image.fromarray((np.clip(np.dstack([c,al]),0,1)*255).astype(np.uint8)).save(out+'.png')
for c in list('0123456789')+['plus']: word('d'+c,'u_d'+c,GOLD,.5,gold=True)
for k in('t_perfect','t_record','t_title'): word(k,'u_'+k,SAUCE,.62)
for k in('t_new','t_boss'): word(k,'u_'+k,MILK,.62,True)
if __name__=='__main__':
    o=Image.new('RGB',(1500,900),'#9ccfe4'); q=ImageDraw.Draw(o); q.rectangle((0,480,1500,900),fill='#3a1c26'); x=0
    for c in '1605938247': a=Image.open(f'u_d{c}.png'); o.paste(a,(x,0),a); x+=a.width-70
    y=190
    for i,k in enumerate(('t_title','t_perfect','t_record')): a=Image.open(f'u_{k}.png'); a=a.resize((a.width*3//5,a.height*3//5)); o.paste(a,((0,560,860)[i],y),a)
    for i,k in enumerate(('t_new','t_boss')): a=Image.open(f'u_{k}.png'); o.paste(a,(0 if not i else 640,560),a)
    o.save('/tmp/l.png')
