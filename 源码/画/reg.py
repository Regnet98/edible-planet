# 老式收银机：大屏幕，一排大按键，下面是钱箱。316×262 个画面单位，正着看
from stove import *
K=.01
def X(x): return (x-158)*K
def Z(y): return (131-y)*K
def bx(x0,x1,y0,y1,yy,d,m,b=.02,idc=None): return box(((X(x0)+X(x1))/2,yy,(Z(y0)+Z(y1))/2),((x1-x0)*K,d,(y1-y0)*K),m,b,idc)
def reg():
    M(); g=mat('grn','#2f7a72',rough=.35,coat=.4,bump=.15,bscale=14); g2=mat('grn2','#256059',rough=.4,coat=.3); br=mat('brs','#d2a040',rough=.3,metal=.7); dk=mat('scr','#12332c',rough=.25,coat=.2); wd=wood('#7a4526',0,.6)
    bx(4,312,14,214,.20,.5,g,.09); bx(12,304,4,40,.24,.4,g,.10)                                      # 身子
    bx(0,316,206,262,.16,.6,wd,.04); bx(12,304,212,258,-.12,.06,mat('hol','#2a160c',rough=.9),.01)    # 钱箱的洞
    bx(16,300,14,164,-.08,.08,br,.05); bx(22,294,19,159,-.12,.05,mat('bez','#3a2418',rough=.5),.04); bx(26,290,22,156,-.15,.03,dk,.03)  # 屏幕
    bx(14,302,168,206,-.10,.10,g2,.04); [bx(14,302,y-1.5,y+1.5,-.16,.02,br,.004) for y in(168,206)]
    bx(212,280,2,12,.02,.10,mat('slot','#1a1210',rough=.8),.01); bx(206,286,10,14,-.02,.06,br,.01)     # 出小票的口
    bx(40,150,0,9,.05,.16,br,.03); 
    for x in(8,308):
        for y in(30,150): at(blob((0,0,0),(.05,.04,.05),'#d2a040',1,1,rough=.3,res=20,n=.0),(X(x),-.08,Z(y)))
    [bx(q,q+4,46,140,-.07,.03,br,.01) for q in(6,306)]
    world('#fff2dc',.75); light('AREA',(-2.2,-3.4,2.6),(0,0,0),120,'#fff0d8',1.6); light('AREA',(2.4,-2.6,.4),(0,0,-.4),22,'#ffd8a0',1.4)
def till():
    M(); g=mat('grn','#2f7a72',rough=.35,coat=.4,bump=.15,bscale=14); br=mat('brs','#d2a040',rough=.3,metal=.7); wd=wood('#9a5e34',0,.6)
    bx(13,303,106,156,0,.12,wd,.03); bx(22,294,112,150,-.07,.03,g,.03); bx(22,294,112,114.5,-.09,.02,br,.004); bx(22,294,147.5,150,-.09,.02,br,.004)
    tubeat([(X(118),-.10,Z(130)),(X(122),-.24,Z(133)),(X(158),-.27,Z(134)),(X(194),-.24,Z(133)),(X(198),-.10,Z(130))],.035,br,60); at(lathe([(0,0),(.07,0),(.07,.02),(0,.03)],30,mat=br),(X(256),-.09,Z(131))).rotation_euler=(math.pi/2,0,0); bx(255,257,127,135,-.13,.02,mat('kh','#1a1210'),.002)
    world('#fff2dc',.75); light('AREA',(-2.2,-3.4,2.6),(0,0,0),120,'#fff0d8',1.6)
if __name__=='__main__':
    n=sys.argv[1]; px,sp=int(sys.argv[2]),int(sys.argv[3]); reset(); (reg if n=='reg' else till)(); th=math.radians(10); cam((0,-20*math.cos(th),20*math.sin(th)),(0,0,0),ortho=3.24); bpy.context.scene.render.film_transparent=True; render(n,px,round(px*270/324),sp,bounces=4)
