import numpy as np, subprocess, math
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile
SR=44100; R=np.random.default_rng(3)
T=lambda d:np.arange(int(d*SR))/SR
def bp(x,lo,hi,o=2):
    if lo<=20: return sosfilt(butter(o,hi/(SR/2),'low',output='sos'),x)
    if hi>=20000: return sosfilt(butter(o,lo/(SR/2),'high',output='sos'),x)
    return sosfilt(butter(o,[lo/(SR/2),hi/(SR/2)],'band',output='sos'),x)
class Mix:
    def __init__(s,d): s.b=np.zeros((int(d*SR),2))
    def add(s,x,at=0,g=1,pan=0):
        i=int(at*SR); n=min(len(x),len(s.b)-i)
        if n>0: s.b[i:i+n,0]+=x[:n]*g*math.cos((pan+1)*math.pi/4)*1.25; s.b[i:i+n,1]+=x[:n]*g*math.sin((pan+1)*math.pi/4)*1.25
    def room(s,wet=.2,d=.9,bright=6500):
        n=int(d*SR); ir=np.stack([bp(R.standard_normal(n),250,bright)*np.exp(-np.arange(n)/SR*6.2/d) for _ in(0,1)],1); ir/=np.sqrt((ir**2).sum(0))
        s.b=s.b+wet*np.stack([fftconvolve(s.b[:,c],ir[:,c])[:len(s.b)] for c in(0,1)],1); return s
    def save(s,n,peak=.9,drive=1.2):
        x=s.b/np.abs(s.b).max(); x=np.tanh(x*drive)/math.tanh(drive)*peak; f=int(.02*SR); x[-f:]*=np.linspace(1,0,f)[:,None]
        wavfile.write(f'snd/{n}.wav',SR,(x*32767).astype(np.int16)); subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'snd/{n}.wav','-codec:a','libmp3lame','-b:a','112k',f'snd/{n}.mp3'],check=True)
        m=x.mean(1); F=np.abs(np.fft.rfft(m)); fr=np.fft.rfftfreq(len(m),1/SR); print(f'{n:8s} {len(x)/SR:.2f}s rms {20*np.log10(np.sqrt((x**2).mean())):.1f}dB centroid {int((F*fr).sum()/F.sum())}Hz low<250 {100*(F[fr<250]**2).sum()/(F**2).sum():.0f}%')
def noise(d): return R.standard_normal(int(d*SR))
def env(d,a,dec): t=T(d); return np.minimum(1,t/a)*np.exp(-t/dec)
def coin(f=3000,h=1.,d=.5): # 圆形薄片的振动模态，每个模态有一点点分裂，所以会颤
    t=T(d); x=np.zeros_like(t)
    for m,a,dc in((1,1,.17),(1.73,.55,.10),(2.33,.8,.12),(3.91,.35,.06),(4.11,.4,.06),(6.3,.18,.03)):
        q=f*m*R.uniform(.992,1.008)
        if q<17000: x+=a*h**(m*.25)*np.exp(-t/(dc*R.uniform(.7,1.3)))*(np.sin(2*np.pi*q*t+R.uniform(0,6))+.7*np.sin(2*np.pi*q*1.0035*t+R.uniform(0,6)))
    n=noise(d); return x*np.minimum(1,t/.0006)*.32+bp(n,2500,11000)*np.exp(-t/.0035)*.5*h
def chink(f=2900): # 一枚硬币落在钱堆上：主撞击加几下弹跳，再带一点沉甸甸的闷响
    m=np.zeros(int(.6*SR)); at=0; g=1
    for k in range(R.integers(2,5)):
        c=coin(f*R.uniform(.82,1.25),.6+.5*g); i=int(at*SR); n=min(len(c),len(m)-i); m[i:i+n]+=c[:n]*g; at+=R.uniform(.018,.055); g*=R.uniform(.35,.6)
    t=T(.6); return m+bp(noise(.6),350,1100)*np.exp(-t/.014)*.9
def boom(f0=120,f1=42,d=.6,dec=.18): t=T(d); f=f1+(f0-f1)*np.exp(-t/.035); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1,t/.002)*np.exp(-t/dec)
def bell(f,d=2.,dec=.7,b=1.): 
    t=T(d); return sum(a*np.sin(2*np.pi*f*m*t+R.uniform(0,6))*np.exp(-t/(dec*c)) for m,a,c in((.5,.25,1.4),(1,1,1),(1.0025,.6,.9),(2.0,.55*b,.55),(2.76,.45*b,.4),(3.01,.25*b,.35),(5.4,.25*b,.16),(8.9,.1*b,.08)))*np.minimum(1,t/.0008)*.4
def brass(f,d,vib=1,br=1.): # 一组铜管：多把略微走音的锯齿波，起音时变亮
    t=T(d); x=np.zeros_like(t); v=1+vib*.0045*np.sin(2*np.pi*5.4*t)*np.clip((t-.18)/.25,0,1)
    for c in(-9,-4,0,5,10):
        ph=np.cumsum(f*2**(c/1200)*v*(1-.02*np.exp(-t/.018)))/SR+R.uniform(0,1); 
        for k in range(1,26):
            if f*k<14000: x+=np.sin(2*np.pi*k*ph)/k*np.clip(1.25*br*(1-np.exp(-t/.03))*(1.15-.35*np.clip(t/.5,0,1))-(k/26)*.95,0,1)
    return x*np.minimum(1,t/.014)*np.clip((d-t)/.09,0,1)*.16
def cymbal(d=2.2,dec=.55): t=T(d); x=sum(np.sign(np.sin(2*np.pi*f*t)) for f in(2070,3130,4180,5290,6130,7411,8230)); return (bp(x*.12,4500,20000)+bp(noise(d),5200,20000)*.55)*np.exp(-t/dec)*np.minimum(1,t/.001)
def timp(f=98,d=1.2): t=T(d); return sum(a*np.sin(2*np.pi*f*m*t*(1+.02*np.exp(-t/.03)))*np.exp(-t/c) for m,a,c in((1,1,.42),(1.5,.55,.28),(1.99,.35,.2),(2.44,.2,.12)))*np.minimum(1,t/.002)+bp(noise(d),80,900)*np.exp(-t/.02)*.7
def whoosh(d,lo,hi): t=T(d); x=np.zeros(len(t)); k=8
    # 分段扫频
def sweep(d,f0,f1,q=.6):
    n=int(d*SR); x=noise(d); o=np.zeros(n); s=1024; w=np.hanning(s*2)
    for i in range(0,n-s*2,s//1):
        f=f0*(f1/f0)**(i/n); o[i:i+s*2]+=bp(x[i:i+s*2],max(60,f*(1-q)),min(19000,f*(1+q)))*w
    return o
# ---- 单枚硬币 5 种 ----
for i,f in enumerate((2500,2800,3050,2650,3300)): m=Mix(.62); m.add(chink(f),0,1,R.uniform(-.2,.2)); m.add(boom(190,90,.12,.03),0,.35); m.room(.14,.5).save(f'coin{i}',.8)
# ---- 倒钱：越来越密、越来越亮，最后一刻最满 ----
D=2.3; m=Mix(D+.25); t0=0
while t0<D:
    u=t0/D; m.add(chink(2300+1500*u*R.uniform(.5,1.2)),t0,(.35+.65*u)*R.uniform(.45,1),R.uniform(-.85,.85)); t0+=R.exponential(1/(22+70*u**1.4))
bed=bp(noise(D),3200,12000)*np.repeat(np.abs(R.standard_normal(int(D*90)+1)),SR//90+1)[:int(D*SR)]; tt=T(D); m.add(bed*(tt/D)**1.6,0,.20)
low=bp(noise(D),180,700)*np.repeat(np.abs(R.standard_normal(int(D*45)+1)),SR//45+1)[:int(D*SR)]; m.add(low*(.3+.7*tt/D),0,.55)
notes=[523,587,659,784,880,1047,1175,1319,1568,1760,2093,2349,2637,3136]; a=0; k=0
while a<D-.05: u=a/D; m.add(bell(notes[min(13,int(u*14))]*(1 if k%2==0 else 1.5),.5,.13,.8),a,.42+.3*u,.4*(-1)**k); k+=1; a+=.125-.062*u
m.add(np.sin(2*np.pi*np.cumsum(55+70*(tt/D)**2)/SR)*(tt/D)**2,0,.7); m.room(.16,.7).save('pour',.92,1.8)
# ---- 收银机：咔嗒、叮叮、抽屉弹开、一大把硬币 ----
m=Mix(2.7)
for at,g in((0,1),(.05,.7)): m.add(bp(noise(.06),700,5200)*env(.06,.0005,.007),at,1.6*g); m.add(boom(260,130,.08,.02),at,1.*g)
m.add(bell(2093,2.4,.62,1.),.085,1.5,-.25); m.add(bell(2794,2.4,.70,1.),.19,1.5,.25)
for f in(1047,1319,1568): m.add(bell(f,2.,.5,.5),.19,.5)
m.add(sweep(.17,900,2600)*env(.17,.02,.12),.17,.6); m.add(boom(170,46,.7,.2),.30,2.4); m.add(bp(noise(.12),200,2400)*env(.12,.0006,.02),.30,1.8)
for i in range(46): m.add(chink(R.uniform(2300,3900)),.30+abs(R.normal(0,.30)),R.uniform(.25,.7),R.uniform(-.9,.9))
m.add(cymbal(2.,.5),.30,.28); m.room(.24,1.2).save('cash',.95,1.8)
# ---- 鼓点渐强，一口气吸到顶 ----
D=1.05; m=Mix(D+.08); a=0
while a<D: u=a/D; g=.12+.88*u**2; t=T(.09); m.add((bp(noise(.09),900,7500)*np.exp(-t/.02)*.8+np.sin(2*np.pi*185*t)*np.exp(-t/.025)),a,g*.55,R.uniform(-.25,.25)); a+=1/(24+6*u)
a=0
while a<D: u=a/D; m.add(timp(82,.3),a,.55*u**2+.05); a+=.075
tt=T(D); m.add(cymbal(D,9)[:len(tt)]*(tt/D)**3.2,0,1.1); m.room(.18,.8).save('roll',.85,1.5)
# ---- 登场号角 ----
def tada(big):
    m=Mix(3.6 if big else 2.7); seq=[(0,.13),(.15,.13),(.30,.13)] if big else [(0,.12),(.14,.12)]; hit=.46 if big else .28; k=2**(0/12)
    for a,d in seq: [m.add(brass(f*k,d,0),a,.8,p) for f,p in((392,-.3),(523,.3),(196,0))]; [m.add(timp(98,.4),a,.5) for a,_ in seq[:1]]
    L=1.9 if big else 1.25
    for f,p,g in((131,0,1),(196,-.2,.8),(262,.1,.9),(330,-.5,.8),(392,.5,.8),(523,-.35,.9),(659,.35,.8),(784,0,.7))+(((1047,.2,.6),(65.4,0,1.1)) if big else ()): m.add(brass(f*k,L,1,1.05),hit,g*.85,p)
    m.add(boom(150,44,.9,.28),hit,2.2); m.add(timp(65.4 if big else 131,1.4),hit,1.5); m.add(cymbal(2.6,.75 if big else .5),hit,.85)
    for i in range(16): m.add(bell([1047,1319,1568,2093,2637,3136][i%6]*(1+(i//6)*.0),.8,.22,.7),hit+.06+i*.042,.30,.7*math.sin(i))
    m.room(.30,1.6,7500).save('tadaBig' if big else 'tada',.95,1.7)
tada(False); tada(True)
# ---- 完美 ----
m=Mix(1.8)
for i,f in enumerate((784,988,1175,1568,1976,2349)): m.add(bell(f,1.2,.36,.8),i*.062,.9,.5*(-1)**i)
for f in(392,494,587,784): m.add(brass(f,.75,1),.38,.8)
m.add(boom(150,50,.6,.2),.38,1.7); m.add(cymbal(1.4,.4),.38,.7); m.room(.25,1.1).save('perfect',.92,1.6)
# ---- 小动作 ----
t=T(.16); m=Mix(.26); m.add(np.sin(2*np.pi*np.cumsum(260+760*np.clip(t/.055,0,1)**1.6)/SR)*np.exp(-np.clip(t-.03,0,1)/.022)*np.minimum(1,t/.003),0,1); m.add(boom(210,90,.12,.03),0,.9); m.add(bp(noise(.03),1500,7000)*env(.03,.0005,.004),.045,.5); m.save('pop',.85)
m=Mix(.7); t=T(.6)
for f,a,c in((742,1,.07),(1180,.8,.055),(1905,.7,.045),(2710,.5,.03),(3890,.3,.02)): m.add(np.sin(2*np.pi*f*t)*np.exp(-t/c),0,a*.6)
m.add(bp(noise(.6),500,6000)*np.exp(-t/.008),0,1.3); m.add(boom(180,55,.5,.10),0,.75); m.room(.15,.5).save('clank',.92,1.7)
m=Mix(.5); m.add(boom(150,48,.45,.12),0,2.); m.add(bp(noise(.2),120,1400)*env(.2,.001,.03),0,1.2); m.add(bp(noise(.3),1800,5200)*env(.3,.01,.05),.01,.16); m.save('thump',.9,1.5)
m=Mix(.42); x=sweep(.4,500,3600,.7); t=T(.4); m.add(x*np.sin(np.pi*np.clip(t/.34,0,1))**1.4,0,1); m.save('swing',.6)
m=Mix(.75); x=sweep(.7,2600,260,.7); t=T(.7); m.add(x*np.sin(np.pi*np.clip(t/.62,0,1))**1.2,0,1); m.add(boom(90,40,.6,.2),.36,1.4); m.save('fall',.75)
