import sys; sys.path.insert(0,'.')
from wash import paint
TV=dict(levels=8,detail=.82,rad=2.6,vivid=1.0,line=.82,scale=.72,wob=.7,band=.30,gamma=.74,grain=.45,hiw=0.,bloom=.55,paper=(1.,.985,.94))
if __name__=='__main__':
    if 'd' in sys.argv[1]: paint('dish','dish_paint.png',warmflat=(1.0,.85,.63))
    if 't' in sys.argv[1]: paint(sys.argv[2],sys.argv[3],**TV)
