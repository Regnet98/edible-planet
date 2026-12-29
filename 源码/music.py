# 背景音乐（自己写的曲子）和钻土豆泥的声音。木琴用的是 CC0 录音，其他是合成的
import numpy as np, subprocess, os
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
SR=44100; BPM=122; E8=60/BPM/2; BARS=32; N=round(BARS*8*E8*SR); r=np.random.default_rng(4)
NM={c:i for i,c in zip((0,2,4,5,7,9,11),'CDEFGAB')}
def hz(n): return 440*2**((NM[n[0]]+(1 if '#' in n else 0)+12*(int(n[-1])+1)-69)/12)
def flt(a,f,t='lp',o=2): return sosfilt(butter(o,f,t,fs=SR,output='sos'),a)
def at(bar,e8): i=int(e8); sw=.16 if i%2 else 0; return (bar*8+e8+sw)*E8            # 轻轻的摇摆感
class Mix:
    def __init__(s): s.b=np.zeros(N+SR*3)
    def add(s,t,a,g=1): j=int(t*SR); s.b[j:j+len(a)]+=a[:len(s.b)-j]*g
    def done(s): o=s.b[:N].copy(); o[:len(s.b)-N]+=s.b[N:]; return o            # 尾音绕回开头，循环没有缝
_m=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','录音/130533.wav','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'f4').astype(float); _m/=abs(_m).max()
_S=np.abs(np.fft.rfft(_m[2000:22000]*np.hanning(20000),2**18)); _f=np.fft.rfftfreq(2**18,1/SR); MF=_f[(_f>300)&(_f<520)][_S[(_f>300)&(_f<520)].argmax()]
def marimba(n,g=1): k=hz(n)/MF; a=np.interp(np.arange(0,len(_m)-1,k),np.arange(len(_m)),_m); return flt(a,min(9000,hz(n)*7))*g
def env(n,a,d): t=np.arange(n)/SR; return np.minimum(1,t/a)*np.exp(-t/d)
def bass(n,l): m=int(l*SR); t=np.arange(m)/SR; f=hz(n); a=np.sin(2*np.pi*f*t)+.42*np.sin(4*np.pi*f*t)*np.exp(-t*9)+.16*np.sin(6*np.pi*f*t)*np.exp(-t*16); e=env(m,.012,.30); e[-400:]*=np.linspace(1,0,400); return a*e
def pluck(n,l=.55,br=.45): # 尤克里里：拨弦
    f=hz(n); p=SR/f; k=int(p); x=r.uniform(-1,1,k+1); x=np.convolve(x,np.ones(3)/3,'same'); m=int(l*SR); y=np.zeros(m); y[:k+1]=x[:min(k+1,m)]
    for i in range(k+1,m): y[i]=.4965*(y[i-k]+y[i-k-1])
    y*=np.exp(-np.arange(m)/SR*3.2); return flt(flt(y,170,'hp'),5200)
_pc={}
def uke(n): 
    if n not in _pc: _pc[n]=pluck(n)
    return _pc[n]
def whistle(n,l): m=int(l*SR); t=np.arange(m)/SR; f=hz(n)*(1+.006*np.sin(2*np.pi*5.4*t)*np.clip(t*5-.4,0,1))*(1-.03*np.exp(-t*45)); a=np.sin(2*np.pi*np.cumsum(f)/SR)+.05*np.sin(4*np.pi*np.cumsum(f)/SR); e=np.minimum(1,t/.045)*np.minimum(1,(l-t)/.09); return (a+.03*flt(r.standard_normal(m),[1500,5000],'bp'))*e
def accordion(ns,l): 
    m=int(l*SR); t=np.arange(m)/SR; o=np.zeros(m)
    for n in ns:
        for d in(-.0022,.0022): f=hz(n)*(1+d); o+=sum(np.sin(2*np.pi*f*h*t)/h**1.25 for h in(1,2,3,4,5,6))
    return flt(o*np.minimum(1,t/.02)*np.minimum(1,np.clip((l-t)/.05,0,1)),2600)/len(ns)
def glock(n): m=int(.9*SR); t=np.arange(m)/SR; f=hz(n); return (np.sin(2*np.pi*f*t)*np.exp(-t*6)+.35*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*14))*np.minimum(1,t/.002)
def shaker(g): m=int(.07*SR); return flt(r.standard_normal(m),[5000,11000],'bp')*np.minimum(1,np.arange(m)/SR/.012)*np.exp(-np.arange(m)/SR*45)*g
def kick(): m=int(.22*SR); t=np.arange(m)/SR; return np.sin(2*np.pi*(52*t+(1-np.exp(-t*38))*2.0))*np.exp(-t*17)
def clap(): 
    m=int(.16*SR); t=np.arange(m)/SR; e=sum(np.where(t>=d,np.exp(-(t-d)*(95 if d<.02 else 32)),0) for d in(0,.009,.021)); return flt(r.standard_normal(m),[900,4200],'bp')*e
def wood(f): m=int(.09*SR); t=np.arange(m)/SR; return np.sin(2*np.pi*f*t)*np.exp(-t*55)
CH=dict(C=('C2','G2',('G4','C5','E5')),F=('F2','C3',('A4','C5','F5')),G=('G2','D2',('G4','B4','D5')),Am=('A2','E2',('A4','C5','E5')),Dm=('D2','A2',('A4','D5','F5')),D7=('D2','A2',('F#4','C5','D5')),Em=('E2','B2',('G4','B4','E5')))
A=['C','C','F','G','C','Am','Dm|G','C']; B=['F','C','G','Am','F','C','D7','G']; FORM=A+A+B+A
# 旋律：音名:几个八分音符，- 是休止
MA=['E5:1 G5:1 -:1 E5:1 G5:1 A5:1 G5:2','E5:1 C5:1 -:1 D5:1 E5:2 -:2','F5:1 A5:1 -:1 F5:1 A5:1 C6:1 A5:2','G5:1 F5:1 E5:1 D5:1 B4:2 D5:2','E5:1 G5:1 -:1 E5:1 G5:1 A5:1 C6:2','B5:1 A5:1 G5:1 E5:1 C5:2 E5:2','F5:1 E5:1 D5:1 F5:1 E5:1 D5:1 B4:1 D5:1','C5:2 E5:1 G5:1 C6:2 -:2']
MA2=MA[:4]+['E5:1 G5:1 C6:1 G5:1 A5:1 G5:1 E5:2','A5:1 C6:1 B5:1 A5:1 G5:2 E5:2','F5:2 A5:1 F5:1 D5:1 E5:1 F5:1 D5:1','C5:1 G5:1 E5:1 G5:1 C5:2 -:2']
MB=['A5:3 C6:1 A5:2 F5:2','G5:3 A5:1 G5:2 E5:2','D5:1 E5:1 F5:1 G5:1 B5:2 G5:2','A5:3 G5:1 E5:4','A5:3 C6:1 D6:2 C6:2','G5:1 E5:1 G5:1 C6:1 G5:4','F#5:1 A5:1 D6:1 C6:1 A5:2 F#5:2','G5:2 B5:2 D6:1 B5:1 G5:2']
MEL=MA+MA2+MB+MA
def notes(b): 
    p=0
    for w in b.split():
        n,l=w.split(':'); l=int(l)
        if n!='-': yield p,n,l
        p+=l
def third(n,ch): # 和弦里往下找一个音，做二声部
    c=[x for x in CH[ch][2]]; f=hz(n); L=sorted((hz(x[:-1]+str(o)),x[:-1]+str(o)) for x in c for o in(4,5,6)); L=[x for x in L if x[0]<f*.92]; return L[-1][1]
def song():
    bed,pty=Mix(),Mix()
    for b,c in enumerate(FORM):
        cc=c.split('|'); inB=16<=b<24
        for h in range(2):
            k=CH[cc[min(h,len(cc)-1)]]; e=h*4; bed.add(at(b,e),bass(k[0] if h==0 or len(cc)>1 else k[1],.42),.50)
            for q in(2,): 
                for i,n in enumerate(k[2]): bed.add(at(b,e+q)+i*.011,uke(n),.27)
                for i,n in enumerate(k[2][::-1]): bed.add(at(b,e+q+1)+i*.009,uke(n),.13)
            pty.add(at(b,e),kick(),.50); pty.add(at(b,e+2),clap(),.20)
            for q in(0,2): pty.add(at(b,e+q)+.0,accordion(k[2],.15 if q else .10),.13 if q else .07)
        for q in range(8): bed.add(at(b,q),shaker(.05 if q%2 else .10)); 
        for q in(3,6): pty.add(at(b,q),wood(1180 if q==3 else 940),.07)
        for p,n,l in notes(MEL[b]):
            if inB: bed.add(at(b,p),whistle(n,l*E8*.94),.155); pty.add(at(b,p),marimba(third(n,cc[0]),.8),.28)
            else: bed.add(at(b,p),marimba(n),.46); pty.add(at(b,p),glock(n[:-1]+str(int(n[-1])+1)),.055); pty.add(at(b,p),marimba(third(n,cc[0 if p<4 else -1])),.20)
        if b%8==7:
            for i,n in enumerate(('G5','A5','B5','D6')): pty.add(at(b,6)+i*E8*.5,marimba(n),.22)
    return bed.done(),pty.done()
def hall(a,g): # 小房间的回声，也绕圈
    n=int(.7*SR); ir=np.random.default_rng(8).standard_normal(n)*np.exp(-np.arange(n)/SR*7.5); ir=flt(ir,[300,4200],'bp'); ir/=np.sqrt((ir**2).sum()); return a+g*np.fft.irfft(np.fft.rfft(a)*np.fft.rfft(ir,len(a)),len(a))
def drill(): # 钻土豆泥：闷闷的、糯糯的，像勺子慢慢搅，加一点小气泡
    n=round(4.8*SR); R=np.random.default_rng(12); t=np.arange(n)/SR; cyc=lambda a,lo,hi:np.fft.irfft(np.fft.rfft(a)*np.exp(-(np.maximum(0,np.log2(np.maximum(np.fft.rfftfreq(n,1/SR),1)/hi)))**2*2.4-(np.maximum(0,np.log2(lo/np.maximum(np.fft.rfftfreq(n,1/SR),1))))**2*2.4),n)
    base=cyc(R.standard_normal(n),160,420); base/=base.std(); w=.62+.38*np.sin(2*np.pi*(29/4.8)*t+1.2*np.sin(2*np.pi*(4/4.8)*t)); sq=cyc(R.standard_normal(n),500,900); sq/=sq.std(); w2=np.clip(np.sin(2*np.pi*(29/4.8)*t+1.2*np.sin(2*np.pi*(4/4.8)*t)-.9),0,1)**2.4
    o=base*w*.11+sq*w2*.042+.05*np.sin(2*np.pi*(round(82*4.8)/4.8)*t)*w
    for _ in range(26):
        l=R.uniform(.05,.11); m=int(l*SR); u=np.arange(m)/m; f0=R.uniform(210,430); a=np.sin(2*np.pi*np.cumsum(f0*(1+.9*u**1.6))/SR)*np.sin(np.pi*u)**1.3*R.uniform(.05,.13); j=R.integers(n); ix=(j+np.arange(m))%n; o[ix]+=a
    return o
def out(k,a,db,q): # 前后各多录 0.2 秒，循环点落在中间，压缩格式的空隙就听不见了
    p=int(.2*SR); a=a-a.mean(); a=a*10**(db/20)/np.sqrt((a**2).mean()); a=np.tanh(a*1.1)/1.1; x=np.concatenate([a[-p:],a,a[:p]]); wavfile.write('/tmp/l.wav',SR,(np.clip(x,-1,1)*32767).astype('i2')); subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/l.wav','-c:a','libmp3lame','-b:a',q,f'loop/{k}.mp3'],check=True); print(k,f'{len(a)/SR:.4f}s 峰 {np.abs(a).max():.2f}',os.path.getsize(f'loop/{k}.mp3')//1024,'KB'); return len(a)/SR
if __name__=='__main__':
    import json; os.makedirs('loop',exist_ok=True); b,p=song(); L=dict(bed=out('bed',hall(b,.10),-19,'80k'),party=out('party',hall(p,.10),-21,'72k'),drill=out('drill',drill(),-22,'64k')); json.dump(L,open('loop/len.json','w')); wavfile.write('/tmp/full.wav',SR,((hall(b,.1)+hall(p,.1))*.5*20000).astype('i2')); print('木琴原音',round(MF,1))
