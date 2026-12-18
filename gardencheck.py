from walk import *
from shapely.geometry import Polygon,LineString,Point
from shapely.ops import unary_union
from shapely import contains_xy
import json
from collections import Counter
f=json.load(open('footprints.json',encoding='utf8'))
tr=np.load('data/world.npz')['trees']
stalls=unary_union([Polygon(q)for q in f['parking']])
assert not contains_xy(stalls.buffer(2.6),tr[:,0],tr[:,1]).any()
ends=Counter(tuple(t) for q in f['fence'] for t in q)
print(len(f['parking']),'parking spaces',len(f['machines']),'machines',sum(i==1 for i in ends.values())//2,'openings')
assert sum(i==1 for i in ends.values())==12
world=World()
for x,h in [(436,-90),(285,90)]:
 p=Player(world);p.goto(19);p.x=x;p.y=1.7;p.z=world.surface(p.x,p.y);p.yaw=radians(h)
 heights=[]
 for i in range(1390):
  p.step(1/60,1,0,True,False);heights.append(p.z)
 print('ramp',x,round(p.x,2),min(heights),max(heights),np.max(np.abs(np.diff(heights))))
 assert abs(p.x-x)>151 and max(heights)>1.65 and heights[-1]<.3
for x in [351,358.38,383.75,410.5]:
 print('access',x,max(world.surface(x,y)for y in np.arange(-9.5,1.7,.1)))
 assert max(world.surface(x,y)for y in np.arange(-9.5,1.7,.1))<2
for x in (310,365,405,425):
 line=LineString([(x,-28),(x,25)])
 parts=sorted([line.intersection(Polygon(b)).bounds for b in f['buildings']if line.intersects(Polygon(b))])
 print('gap',x,round(parts[1][1]-parts[0][3],2))

