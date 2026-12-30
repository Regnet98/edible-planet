# 新增的三首小样。旋律都是老曲子（公版），编配是我们自己的；音色是 FluidR3 采样（MIT 授权）
# 采样文件从 github.com/gleitz/midi-js-soundfonts 下载到 /tmp/sf
import re,base64,subprocess,json,numpy as np
import importlib.util as iu, sys
sp=iu.spec_from_file_location('music','music.py'); MU=iu.module_from_spec(sp); sp.loader.exec_module(MU); SR=44100
rr=np.random.default_rng(11); BANK={}; FLAT={1:'Db',3:'Eb',6:'Gb',8:'Ab',10:'Bb'}; NAT={0:'C',2:'D',4:'E',5:'F',7:'G',9:'A',11:'B'}
def mid(n): return MU.NM[n[0]]+(1 if '#' in n else 0)+12*(int(n[-1])+1)
def note(ins,m):
    if ins not in BANK: BANK[ins]=dict(re.findall(r'"([A-G]b?\d)":\s*"data:audio/mp3;base64,([^"]+)"',open(f'/tmp/sf/{ins}.js').read()))
    k=(ins,m)
    if k not in BANK:
        q=subprocess.run(['ffmpeg','-v','error','-i','-','-ac','1','-ar',str(SR),'-f','f32le','-'],input=base64.b64decode(BANK[ins][{**FLAT,**NAT}[m%12]+str(m//12-1)]),capture_output=True,check=True).stdout; a=np.frombuffer(q,'f4').astype(float); i=np.argmax(abs(a)>.004); BANK[k]=a[max(0,i-60):]
    return BANK[k]
class Tr:
    def __init__(s,sec): s.n=round(sec*SR); s.b=np.zeros(s.n+SR*6)
    def put(s,t,ins,n,g,l=None,rel=.25):
        m=n if isinstance(n,int) else mid(n); a=note(ins,m).copy(); t=max(0,t+rr.normal(0,.007)); g*=1+rr.normal(0,.06)
        if l: k=min(len(a),int((l+rel)*SR)); a=a[:k]; r=min(k,int(rel*SR)); a[-r:]*=np.linspace(1,0,r)**1.5
        j=int(t*SR); a=a[:max(0,len(s.b)-j)]; s.b[j:j+len(a)]+=a*g
    def done(s): o=s.b[:s.n].copy(); x=s.b[s.n:]; o[:len(x)]+=x; return o
def line(t,L,ins,g,u,oct=0,legato=1.0,t0=0):          # "E4:2 -:1"，单位是八分音符
    p=t0
    for w in L.split():
        n,l=w.split(':'); l=float(l)
        if n!='-': t.put(p*u,ins,mid(n)+12*oct,g*(1.12 if abs(p%4)<.01 else 1),l*u*legato)
        p+=l
    return p
def lullaby():                                        # 勃拉姆斯《摇篮曲》，1868：八音盒加竖琴
    u=.31; mel='G5:3 E5:1 E5:2|G5:4 E5:1 G5:1|C6:2 B5:3 A5:1|A5:2 G5:2 D5:1 E5:1|F5:2 D5:2 D5:1 E5:1|F5:4 D5:1 F5:1|B5:1 A5:1 G5:2 B5:2|C6:4 C5:1 C5:1|C6:4 A5:1 F5:1|G5:4 E5:1 C5:1|F5:2 G5:2 A5:2|G5:4 C5:1 C5:1|C6:4 A5:1 F5:1|G5:4 E5:1 C5:1|F5:2 E5:2 D5:2|C5:4'.replace('|',' ')
    ch='C C C C G G G C F C G C F C G C'.split(); C=dict(C=('C3','G3','C4','E4'),G=('G2','D3','G3','B3'),F=('F2','C3','F3','A3')); t=Tr(32*6*u)
    for r in(0,1):

        p=r*96
        for q in(-2,-1): t.put(((p+q)%192)*u,'music_box' if r==0 else 'celesta','E5',.42)
        line(t,mel,'music_box' if r==0 else 'celesta',.50 if r==0 else .46,u,0,1.8,p)
        if r: line(t,mel,'flute',.17,u,-1,.96,p)
        for b,c in enumerate(ch):
            for i,(n,q) in enumerate(zip([C[c][0],C[c][1],C[c][2],C[c][3],C[c][2],C[c][1]],range(6))):
                if b==15 and i>3: continue
                t.put((p+b*6+q)*u,'orchestral_harp',n,.42 if i==0 else .24)
    return t
def jasmine():                                        # 江苏民歌《茉莉花》：长笛和古筝味的拨弦
    u=.30; mel='E5:2 E5:1 G5:1 A5:1 C6:1 C6:1 A5:1|G5:2 G5:1 A5:1 G5:4|E5:2 E5:1 G5:1 A5:1 C6:1 C6:1 A5:1|G5:2 G5:1 A5:1 G5:4|G5:2 G5:2 G5:2 E5:1 G5:1|A5:2 A5:2 G5:4|E5:2 D5:1 E5:1 G5:2 E5:1 D5:1|C5:2 C5:1 D5:1 C5:4|E5:1 D5:1 C5:1 E5:1 D5:3 E5:1|G5:2 A5:1 C6:1 G5:4|D5:2 E5:1 G5:1 D5:1 E5:1 C5:1 A4:1|G4:4 A4:2 C5:2|D5:3 E5:1 C5:1 D5:1 C5:1 A4:1|G4:8'.split('|'); ch='C C C C G A C C C G G G G G'.split(); C=dict(C=('C3','G3','C4','E4'),G=('G2','D3','G3','D4'),A=('A2','E3','A3','E4')); B=len(mel)+1; t=Tr(2*B*8*u)
    for r in(0,1):
        p=r*B*8
        for b,m in enumerate(mel):
            line(t,m,'koto' if r==0 else 'flute',.50 if r==0 else .33,u,0,1.5 if r==0 else .97,p+b*8)
            if r: line(t,' '.join(w for w in m.split()),'koto',.13,u,-1,1.3,p+b*8)
        for b,c in enumerate(ch+['G']):
            q=C[c]; pat=[q[0],q[1],q[2],q[3],q[2],q[1],q[2],q[3]] if b<14 else [q[0],q[1],q[2],'G4','A4','G4','D4','C4']
            for i,n in enumerate(pat): t.put((p+b*8+i)*u,'orchestral_harp' if r else 'acoustic_guitar_nylon',n,.36 if i==0 else .20)
    return t
def canon():                                          # 帕赫贝尔《D 大调卡农》：吉他、马林巴、弦乐
    c_=1.14; q=c_/2; CH=[('D3','A3','D4','F#4'),('A2','E3','A3','C#4'),('B2','F#3','B3','D4'),('F#2','C#3','F#3','A3'),('G2','D3','G3','B3'),('D3','A3','D4','F#4'),('G2','D3','G3','B3'),('A2','E3','A3','C#4')]
    v1='F#5 E5 D5 C#5 B4 A4 B4 C#5'.split(); v2='D5 C#5 B4 A4 G4 F#4 G4 E4'.split(); v3='D4 F#4 A4 G4 F#4 D4 F#4 E4 D4 B3 D4 A4 G4 B4 A4 G4'.split(); v4='F#4 D4 E4 C#5 D5 F#5 A5 A4 B4 G4 A4 F#4 D4 D5 D5 C#5'.split()
    run='A5:2 F#5:1 G5:1 A5:2 F#5:1 G5:1 A5:1 A4:1 B4:1 C#5:1 D5:1 E5:1 F#5:1 G5:1 F#5:2 D5:1 E5:1 F#5:2 F#4:1 G4:1 A4:1 B4:1 A4:1 G4:1 A4:1 F#4:1 G4:1 A4:1 G4:2 B4:1 A4:1 G4:2 F#4:1 E4:1 F#4:1 E4:1 D4:1 E4:1 F#4:1 G4:1 A4:1 B4:1 G4:2 B4:1 A4:1 B4:2 C#5:1 D5:1 A4:1 B4:1 C#5:1 D5:1 E5:1 F#5:1 G5:1 A5:1'; t=Tr(48*c_)
    for r in range(6):
        p=r*8
        for i,c in enumerate(CH):
            for k,n in enumerate((c[0],c[2],c[3],c[2])): t.put((p+i+k/4)*c_,'acoustic_guitar_nylon',n,(.40 if k==0 else .2))
            if r in(1,4,5): 
                for n in c[2:]: t.put((p+i)*c_,'string_ensemble_1',n,.085,c_,.5)
        if r in(0,1,5):
            for i,n in enumerate(v1): t.put((p+i)*c_,'celesta' if r==0 else 'flute',n,.42 if r==0 else .27,c_*.98)
        if r in(1,5):
            for i,n in enumerate(v2): t.put((p+i)*c_,'marimba',n,.40)
        if r==2:
            for i,n in enumerate(v3): t.put((p*2+i)*q,'marimba',mid(n)+12,.42)
        if r==3:
            for i,n in enumerate(v4): t.put((p*2+i)*q,'flute',n,.30,q*.96)
            for i,n in enumerate(v2): t.put((p+i)*c_,'pizzicato_strings',n,.25)
        if r==4: line(t,run,'marimba',.44,c_/8,0,3,p*8)
    return t
if __name__=='__main__':
    L=json.load(open('loop/len.json'))
    for k,f in(('lull',lullaby),('jas',jasmine),('canon',canon)):
        L[k]=MU.out(k,MU.hall(f().done(),.16),-20,'72k'); print(k,L[k])
    json.dump(L,open('loop/len.json','w'))
