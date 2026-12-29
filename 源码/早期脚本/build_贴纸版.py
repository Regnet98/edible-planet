import sys,json,random,re
sys.path.insert(0,'/home/claude/art')
import os; os.chdir('/home/claude/art'); import gen as A; os.chdir('/home/claude/dig')
sp={}
def add(k,inner,x,y,w,h): sp[k]=[re.sub(r'(\d+\.\d\d)\d+',r'\1',inner),x,y,w,h]
box=dict(pea=(-85,-105,170,190),bacon=(-130,-85,260,160),sausage=(-145,-85,290,170),pretzel=(-150,-90,300,220),schnitzel=(-125,-100,250,190),cake=(-105,-145,210,235),knuckle=(-145,-195,290,335))
for n in A.ALL:
    for st in('sleep','shock','meh','dark'): add(n+'-'+st,A.food(n,st),*box[n])
add('drill',A.G(A.flat(A.drill(),'#fff6d8',16)+A.drill()),-65,-115,130,195)
P,F=A.P,A.F
ice=P('M-93 -40 Q-93 -50 -83 -50 H83 Q93 -50 93 -40 V40 Q93 50 83 50 H-83 Q-93 50 -93 40Z','#a9dcf0')+F('M-89 26 H68 V-46 H82 Q89 -46 89 -40 V40 Q89 46 82 46 H-82 Q-89 46 -89 40Z','#74b6d8')+P('M-74 -12 V-32 H-50',s='#fff',w=9)+P('M-34 14 L-14 -4 L-2 12 L20 -12 L34 0',s='#fff',w=5)
add('ice',A.flat(ice,'#fff6d8',14)+ice,-110,-68,220,136)
bag=P('M-62 -34 L-50 -44 L-38 -34 L-25 -44 L-12 -34 L0 -44 L12 -34 L25 -44 L38 -34 L50 -44 L62 -34 L56 46 H-56Z','#d9a565')+F('M36 -33 L50 -40 L58 -33 L53 42 H28Z','#b9803f')
add('bag',A.flat(bag,'#fff6d8',14)+bag,-80,-62,160,124)
add('zzz',A.zzz(0,0),-8,-30,46,54)
# 土豆泥：上下能无缝接起来的一块
R=random.Random(7); T=696; W=400; s=f'<rect width="{W}" height="{T}" fill="#f8dd8c"/>'
def wrap(fn,y): return ''.join(fn(y+d) for d in((0,-T) if y>T/2 else (0,T)))
for i in range(12):
    for x in range(-30,W+60,96):
        a=x+(48 if i%2 else 0)+R.randint(-14,14); y0=i*58+R.randint(-10,10)
        s+=wrap(lambda y:P(f'M{a-34} {y} q17 -24 36 -6 q16 -16 32 4',s='#fff0bd',w=9)+P(f'M{a-30} {y+11} q17 -20 34 -4',s='#e9c468',w=5),y0)
for i in range(34):
    x,y,a=R.randint(6,W-6),R.randint(8,T-8),R.randint(0,180)
    s+=f'<rect x="{x-6}" y="{y-2}" width="11" height="4.5" rx="2" transform="rotate({a} {x} {y})" fill="#5f9a35"/>'
for x,y in((338,96),(52,590)): s+=A.E_(x,y,32,14,'#ffc21f')+A.E_(x-7,y-4,13,4.5,'#fff0a0')
sp['mash']=[s,0,0,W,T]
t=open('src.html').read(); assert t.count('/*SPRITES*/')==1
open('index.html','w').write(t.replace('/*SPRITES*/',json.dumps(sp,ensure_ascii=False).replace('</','<\\/')))
