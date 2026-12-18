from walk import *
from shapely.geometry import Polygon,LineString,Point,box
from shapely.ops import unary_union
from collections import Counter
import json
f=json.load(open('footprints.json',encoding='utf8'))
roads=unary_union([LineString(p).buffer(w/2,cap_style='flat')for p,w in f['lanes']])
blocks=unary_union([Polygon(b)for b in f['buildings']])
lots=unary_union([Polygon(p)for p in f['parking']])
assert not lots.intersects(box(280,-112,451,40))
print('parking',len(f['parking']),'machines',len(f['machines']))
for n in dict.fromkeys(a[0]for a in f['training']):
 pads=unary_union([box(*q)for name,*q in f['training'] if name==n])
 typ=Counter(k for x,y,k in f['machines']if pads.contains(Point(x,y)))
 print(n,sum(typ.values()),len(typ),'path overlap',round(pads.intersection(roads).area,2),'building overlap',pads.intersection(blocks).area)
 assert not pads.intersects(roads) and not pads.intersects(blocks)
w=World();p=Player(w)
def start(x,y):
 p.x=x;p.y=y;p.z=w.surface(x,y);p.eye=p.z+1.65
 assert p.z<2
def go(x,y):
 for j in range(800):
  dx=x-p.x;dy=y-p.y
  if hypot(dx,dy)<.085:break
  p.yaw=atan2(dx,dy);p.step(1/60,1,0,False,False)
 p.vx=p.vy=0
 print('want',x,y,'actual',round(p.x,2),round(p.y,2),round(p.z,2))
 assert hypot(dx,dy)<.085
for speed in [1]:
 start(264.03,22.6)
 go(264.04,37.9);go(260.02,37.9);go(260.02,29.6);assert p.z>5.57
 go(260.02,37.9);go(264.04,37.9);go(264.04,22.6);assert p.z<.2
 go(276.33,25.46);go(285,25.46)
start(383.75,1.7);go(383.75,-13.9)
print('PASSED')


