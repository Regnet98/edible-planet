# 备选音效（目前只有食材破土和撞啤酒杯用它：thump→burst，swing→burstair；啤酒杯：clank→mug）：全部从真实录音剪出来（FSD50K 里的 CC0 录音，用 sfx-skill 找的），再叠层、对齐、压到一样响
import numpy as np, subprocess, os, sys
from scipy.signal import butter, sosfilt, resample_poly
from scipy.io import wavfile
SR=44100; LIB='录音/'; U={}
def rec(i,at=0,n=None,g=1,hp=0,lp=0,rate=1,fade=.02,peak=True):   # 取一段录音：起点、长度、音量、滤波、变速
    i=str(i); p=LIB+i+'.wav'; U[i]=1
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'f4').astype(float); a=a[int(at*SR):]
    if n: a=a[:int(n*SR)]
    if rate!=1: a=np.interp(np.arange(0,len(a)-1,rate),np.arange(len(a)),a)
    if hp: a=sosfilt(butter(2,hp,'hp',fs=SR,output='sos'),a)
    if lp: a=sosfilt(butter(2,lp,'lp',fs=SR,output='sos'),a)
    k=min(int(fade*SR),len(a)//2); a=a.copy(); a[-k:]*=np.linspace(1,0,k); e=min(60,len(a)); a[:e]*=np.linspace(0,1,e)
    return a/np.abs(a).max()*g
def onset(i,th=.12): a=rec(i); return max(0,np.argmax(np.abs(a)>th)/SR-.003)
def mix(n,*L):
    o=np.zeros(int(n*SR))
    for t,a in L: j=int(t*SR); b=a[:max(0,len(o)-j)]; o[j:j+len(b)]+=b
    return o
def room(a,g=.10,s=.35):          # 很轻的厨房回声，让各种录音像在同一间屋里
    r=np.random.default_rng(3); n=int(s*SR); ir=r.standard_normal(n)*np.exp(-np.arange(n)/SR*18); ir=sosfilt(butter(2,[400,5200],'bp',fs=SR,output='sos'),ir); ir/=np.sqrt((ir**2).sum())
    m=len(a)+n; w=np.fft.irfft(np.fft.rfft(a,m)*np.fft.rfft(ir,m),m); return np.pad(a,(0,n))+w*g
def out(k,a,db,q=4):
    a=sosfilt(butter(2,38,'hp',fs=SR,output='sos'),a); w=int(.05*SR); e=np.sqrt(np.convolve(a*a,np.ones(w)/w,'same')); a=a*(10**(db/20)/e.max()); a=np.tanh(a*1.05)/1.05; pk=np.abs(a).max(); a*=min(1,.93/pk)
    t=np.nonzero(np.abs(a)>.0015)[0][-1]; a=a[:t+1]; f=min(400,len(a)); a[-f:]*=np.linspace(1,0,f); wavfile.write('/tmp/s.wav',SR,(a*32767).astype('i2')); subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/s.wav','-c:a','libmp3lame','-q:a',str(q),f'snd_real/{k}.mp3'],check=True); print(f'{k:9s}{len(a)/SR:5.2f}s 峰{np.abs(a).max():.2f} 响{20*np.log10(np.sqrt(np.convolve(a*a,np.ones(w)/w,"same")).max()):.0f} {os.path.getsize(f"snd_real/{k}.mp3")//1024}KB')
GL={'E4':255617,'Eb5':255662,'F#5':255652,'G#5':255650,'A5':255651,'C6':255654,'D6':255648,'F6':255668}
HZ=dict(zip(['C5','E5','G5','A5','C6','D6','E6','G6','C7'],[523.25,659.26,783.99,880,1046.5,1174.66,1318.5,1568,2093]))
def pitch(i):                     # 量出这只酒杯真正的音高
    a=rec(i,.03,.8); S_=np.abs(np.fft.rfft(a*np.hanning(len(a)),2**18)); f=np.fft.rfftfreq(2**18,1/SR); q=(f>300)&(f<2300); return f[q][S_[q].argmax()]
G0=255654; P0=None
def glass(note,n=1.6,g=1):       # 用 C6 那只杯子变调，保证每个音都准
    global P0
    if P0 is None: P0=pitch(G0); print('C6 酒杯实测',round(P0,1),'Hz')
    return rec(G0,onset(G0),n*max(.6,HZ[note]/P0)+.1,g,rate=HZ[note]/P0,fade=.4,hp=300)
r=np.random.default_rng(11)
C=[349275,349277,349279,349281,213987]; T=[onset(i) for i in C]
if __name__=='__main__':
    for i in range(5): out(f'coin{i}',room(rec(C[i],T[i],.55,lp=11000,fade=.15),.06),-15)
    # 倒金币：越倒越密，2.3 秒到顶
    hits=[(t,rec(C[j],T[j],.4,g,lp=10000,rate=q,fade=.12)) for t,j,g,q in((2.28*(1-(1-u)**1.0)**.72,r.integers(5),r.uniform(.25,.55)*(.5+.6*u),r.uniform(.88,1.22)) for u in np.sort(r.uniform(0,1,58)))]
    d=rec(334969,2.75,1.75,.95,lp=10500,fade=.5); d*=np.clip(np.arange(len(d))/SR/.7,0,1)**1.3
    out('pour',room(mix(3.1,(1.42,d),*hits),.08),-13)
    a=rec(351304,.08,2.6,1,fade=.5); out('cash',room(mix(3.0,(0,a),(.44,rec(378270,.62,1.4,.35,fade=.3))),.06),-11)
    dr=rec(13215,1.2,2.05,1,fade=.02); dr=dr[-int(1.06*SR):]; dr*=np.linspace(.18,1,len(dr))**1.4; k=int(.012*SR); dr[-k:]*=np.linspace(1,0,k); out('roll',mix(1.1,(0,dr),(0,rec(153401,0,1.05,.22,fade=.05))),-14)
    out('tada',room(mix(2.6,(.02,glass('C6',1.2,.45)),(.10,glass('E6',1.2,.5)),(.18,glass('G6',1.3,.55)),(.28,glass('C7',1.8,.6)),(.28,glass('G5',1.9,.6)),(.28,glass('C6',1.9,.6)),(.28,rec(261413,0,1.6,.38,fade=.6)),(.28,rec(332661,0,.4,.6))),.14),-12)
    b=rec(256128,onset(256128),3.0,1,fade=.6); out('tadaBig',room(mix(3.9,(.10,b),(.46,rec(213943,0,3.0,.45,fade=1.2)),(.46,rec(332661,0,.4,.8)),(.9,rec(162395,.1,1.7,.42,hp=250,fade=.6))),.10),-10)
    out('perfect',room(mix(2.4,*[(i*.075,glass(n,1.2,.5)) for i,n in enumerate(['C5','E5','G5','C6','E6','G6'])],(.45,glass('C7',1.6,.6)),(.42,rec(162395,.1,1.7,.55,hp=250,fade=.7)),(.45,rec(261413,0,1.2,.25,fade=.5))),.10),-11)
    out('pop',mix(.55,(0,rec(130533,0,.5,.8,fade=.2)),(0,rec(148972,.14,.22,.35,fade=.08))),-14)
    out('clank',room(mix(.9,(0,rec(378852,onset(378852),.55,1,fade=.15)),(.03,rec(322406,.04,.3,.5,fade=.1)),(.09,rec(322404,0,.4,.4))),.08),-12)
    out('thump',mix(.6,(0,rec(405705,0,.45,.9,lp=1500,fade=.2)),(0,rec(360942,0,.4,.38,lp=5000,fade=.15))),-13)
    out('swing',mix(.6,(0,rec(402262,.05,.4,1,hp=120,fade=.1)),(.0,rec(402260,.03,.4,.4,fade=.1))),-15)
    out('fall',mix(1.0,(0,rec(325261,.62,.5,1,fade=.15)),(.12,rec(402262,.05,.4,.25))),-16)
    out('splat',rec(361030,0,.4,1,lp=6000,fade=.15),-18); out('tap',mix(.35,(0,rec(319610,0,.3,1,fade=.1)),(0,rec(332661,0,.2,.3))),-15)
