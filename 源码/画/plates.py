# 十六道有名字的菜：两样食材一起摆在盘子上渲染，影子和遮挡都是真的
import sys; sys.argv=[sys.argv[0]]+sys.argv[1:]
from foods import *
import foods, math, bpy
def put(name,x,y,s=1.,rz=0,z=0,tx=0,ty=0):
    old=set(bpy.data.objects); ALL[name](); new=[o for o in bpy.data.objects if o not in old]; e=bpy.data.objects.new('g',None); bpy.context.collection.objects.link(e)
    for o in new:
        if o.parent is None: o.parent=e
    e.scale=(s,)*3; e.rotation_euler=(tx,ty,rz); e.location=(x,y,z); bpy.context.view_layer.update()
P=.22
D={ # 盘子半径约 6，食材半径约 2.3
 'knuckle_kraut':[('kraut',-1.7,.5,1.45,.4),('knuckle',1.0,-.5,1.45,.1)],
 'nur_kraut':[('kraut',-1.5,.9,1.45,1.2),('nur',1.3,-.8,1.35,-.35)],
 'thu_kraut':[('kraut',1.6,1.0,1.35,2.),('thu',-.7,-.7,1.45,.12)],
 'schnitzel_gurke':[('gurke',2.0,1.5,1.05,-.5),('schnitzel',-.6,-.5,1.6,.15)],
 'bacon_pea':[('pea',0,.2,1.5,0),('bacon',.3,-.5,1.05,.35,1.25,.10)],
 'emm_pretzel':[('pretzel',-.5,.3,1.55,.1),('emm',1.7,-1.1,1.15,.3)],
 'brie_bagu':[('bagu',-.5,.4,1.6,.1),('brie',1.6,-1.2,1.1,.2)],
 'gurke_brot':[('brot',-.3,.4,1.55,.1),('gurke',.8,-.9,1.05,.2,.75,.12)],
 'emm_brot':[('brot',-.4,.4,1.55,-.1),('emm',1.0,-.7,1.15,.2,.60,.10)],
 'ball_gurke':[('ball',-.6,.2,1.5,0),('gurke',2.0,-1.0,1.0,-.7)],
 'bacon_crois':[('crois',0,.6,1.6,0),('bacon',.1,-.8,1.05,.1,.10)],
 'emm_crois':[('crois',-.2,.6,1.6,.1),('emm',1.1,-1.3,1.1,.1)],
 'roll_cake':[('cake',-1.4,.6,1.35,.2),('roll',1.5,-.6,1.15,0)],
 'bacon_bagel':[('bagel',-.4,.4,1.55,.2),('bacon',.9,-1.0,.95,-.2,.30,.08)],
 'mozz_bagu':[('bagu',-.7,.5,1.5,.2),('mozz',1.4,-.9,1.2,0)],
 'knuckle_pea':[('pea',1.9,1.1,1.1,0),('knuckle',-.8,-.5,1.5,.2)]}
if __name__=='__main__':
    W,sp=int(sys.argv[2]),int(sys.argv[3]); L=D if sys.argv[1]=='all' else sys.argv[1].split(',')
    for n in L:
        try:
            reset(); foods.I_[0]=10; plate()
            for q in D[n]: a=list(q)+[0]*(8-len(q)); put(a[0],a[1],a[2],a[3],a[4],P+a[5],a[6],a[7])
            set_(True); bpy.context.scene.render.film_transparent=True; render('m_'+n,W,W,sp); print('OK',n,flush=True)
        except Exception as e: import traceback; print('FAIL',n,traceback.format_exc()[-400:],flush=True)
