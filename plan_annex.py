"""Select supplemental entrance bays using the previous campus collision and route data."""
from shapely.geometry import Polygon,LineString,Point,MultiLineString
from shapely.geometry.polygon import orient
from walk import World
import survey as sv,numpy as np,json
from math import *
w=World()
def read(n):return json.load(open(n+'.json',encoding='utf8'))
d=read('footprints')
lanes=MultiLineString([l for l,b in d['lanes'] if b<6.8])
drives=[LineString(l).buffer(b/2+.3) for l,b in d['lanes'] if b>=6.8]
allEntrances=read('entrypoints')+read('labaccess')+read('sideaccess')
taken=[Point(p) for t,p,q in allEntrances]+[Point(x,y) for x,y in [(221,-129.5),(-274,177),(285,583),(-10,391)]]
trees=np.load('data/world.npz')['trees'][:,:2]
out=[]
for i in [3,4,8,11,12,14,15,36,37,39,50,1,71,*range(17,34),41,42,43]:
 name,b,_=sv.blocks[i]
 if i==43:b=Polygon([(293,-20.9),(420,-24),(421,-11.2),(440.6,-11.8),(441.4,-47.2),(292,-41)])
 if i==42:b=Polygon([(289.6,35.7),(411.9,31),(412.2,47.5),(427.6,46.9),(428.5,10.6),(289.1,15.7)])
 if i in (36,37):name='综合实验楼'+('西区' if i==36 else '东区')
 if i==39:name='基础实验楼'
 if i==8:name='校医院'
 vs=np.array(orient(b.simplify(.4),1).exterior.coords)
 options=[]
 for a,c in zip(vs,vs[1:]):
  L=np.linalg.norm(c-a)
  if L<14:continue
  t=(c-a)/L;n=np.array([t[1],-t[0]])
  m=round(L/(3.55 if i>=41 and i<=43 else 3.67))
  for k in range(1,m-1):
   u=(k+.5)/m
   p=a+(c-a)*u
   if i in (36,37) and any(abs(p[0]-cx)<8.6 for cx in ((-282,-241) if i==36 else (-169,))):continue
   if i==3 and p[1]<201:continue
   def pt(h,x=0):return p+n*h+x*t
   near=min(s.distance(Point(p)) for s in taken)
   if near<15:continue
   if any(r.intersects(LineString([pt(1.55),pt(3.3)]).buffer(1.79)) for r in drives):continue
   if np.min(np.linalg.norm(trees-pt(3.5),axis=1))<2.35:continue
   if any(w.surface(*pt(h,x))>1.2 for h in np.arange(1.68,7.85,.36) for x in (-.55,0,.55)):continue
   if any(w.surface(*pt(h,x))>1.2 for h in (1.8,2.65,3.32) for x in (-1.75,1.75)):continue
   dis=lanes.distance(Point(pt(4.5)))
   score=dis+.048*abs(u-.5)*L-min(near,55)*.061-min(L,78)*.024
   if k in (m//4,3*m//4) and 17<=i<=33 and m>=14:score-=3.3
   options.append((score,p,n,dis))
 if not options:print('NO',i,name);continue
 _,p,n,dist=min(options,key=lambda x:x[0])
 taken.append(Point(p))
 print(i,name,*p.round(1),*n.round(2),round(dist,1))
 out.append([i,name,p.tolist(),n.tolist()])
json.dump(out,open('annex_plan.json','w',encoding='utf8'),ensure_ascii=False,indent=1)

